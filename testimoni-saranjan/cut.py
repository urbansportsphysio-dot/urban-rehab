import subprocess, re, json, sys
DRY=len(sys.argv)>1
SRC='/home/user/urban-rehab/.media-in12/VID-20261231-WA0030.mp4'
SEG=[(20.70,22.86,'hook a'),(50.52,55.80,'hook b'),(0.88,5.05,'intro'),(14.70,18.75,'injury'),(19.40,20.74,'shoulder'),(23.55,29.12,'4 years'),
     (29.95,44.40,'pain'),(56.55,61.98,'seek help'),(62.70,67.58,'found urban'),(68.00,72.50,'dr yamuna'),(73.25,77.85,'consult'),
     (78.45,81.00,'plan'),(84.90,85.86,'work with'),(86.56,87.45,'feel better'),(87.48,93.95,'7 days'),(94.80,103.96,'surprisingly'),
     (105.00,106.52,'so much better'),(106.60,113.92,'control strength'),(114.58,122.12,'intact'),(124.56,127.12,'confident'),
     (127.20,132.45,'thanks'),(133.00,141.50,'anyone')]
if len(sys.argv)>2: exec(open(sys.argv[2]).read())
o=subprocess.run(['ffmpeg','-hide_banner','-i',SRC,'-af','silencedetect=n=-38dB:d=0.28','-f','null','-'],capture_output=True,text=True).stderr
SIL=list(zip([float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)],[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]))
# never clip a last word: extend each segment end to the start of the next silence when it is close
KEEP_END={'surprisingly','feel better','intact'}  # ends set by ear: no auto-extend
fixed=[]
for a,b,lab in SEG:
    nxt=[st for st,en in SIL if st>=b-0.02 and st<=b+0.45]
    inside=[(st,en) for st,en in SIL if st<b<en]
    # a start or end that falls inside a silence keeps only a short pad of it
    for st,en in SIL:
        if st<a<en-0.07: print(f'trim lead {lab}: {a:.2f} -> {en-0.07:.2f}'); a=en-0.07
    if lab in KEEP_END: b2=b
    elif inside: b2=min(b,inside[0][0]+0.07)
    elif nxt: b2=min(nxt)+0.06
    else: b2=b
    if abs(b2-b)>0.01: print(f'extend {lab}: {b:.2f} -> {b2:.2f}')
    fixed.append((a,b2,lab))
SEG=fixed
pieces=[]
for a,b,lab in SEG:
    cur=a
    for s,e in SIL:
        if s>a+0.05 and e<b-0.05:
            pieces.append((cur,s+0.07,lab)); cur=e-0.07
    pieces.append((cur,b,lab))
args=[];fc='';t=0;rows=[]
for n,(a,b,lab) in enumerate(pieces):
    args+=['-ss',f'{a:.3f}','-to',f'{b:.3f}','-i',SRC]
    fc+=f'[{n}:v]scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p[v{n}];[{n}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.025,afade=t=out:st={b-a-0.035:.3f}:d=0.035[a{n}];'
    rows.append({'t':round(t,3),'src':(round(a,3),round(b,3)),'label':lab}); t+=b-a
fc+=''.join(f'[v{i}][a{i}]' for i in range(len(pieces)))+f'concat=n={len(pieces)}:v=1:a=1[v][a]'
if not DRY: subprocess.run(['ffmpeg','-loglevel','error','-y',*args,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-preset','medium','-g','30','-c:a','pcm_s16le','talk_raw.mov'],check=True)
json.dump({'pieces':rows,'total':round(t,3)},open(sys.argv[1] if DRY else 'cut.json','w'),indent=1)
last=None
for r in rows:
    if r['label']!=last: print(f"{r['t']:7.2f}  {r['label']}"); last=r['label']
print('pieces',len(rows),'total',round(t,2))

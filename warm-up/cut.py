import subprocess, re, json
I='/home/user/urban-rehab/.media-in10/VID-20261230-'
SEG=[('WA0017',6.30,8.62),('WA0012',2.20,17.12),('WA0015',3.10,27.98),('WA0016',3.98,9.34),('WA0016',15.44,27.44)]
def sil(f):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',I+f+'.mp4','-af','silencedetect=n=-40dB:d=0.28','-f','null','-'],capture_output=True,text=True).stderr
    s=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',o)]; e=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',o)]
    return list(zip(s,e))
pieces=[]
for f,a,b in SEG:
    cur=a
    for s,e in sil(f):
        if s>a+0.05 and e<b-0.05:
            pieces.append((f,cur,s+0.07)); cur=e-0.07
    pieces.append((f,cur,b))
args=[];fc='';t=0;cuts=[]
for n,(f,a,b) in enumerate(pieces):
    args+=['-ss',f'{a:.3f}','-to',f'{b:.3f}','-i',I+f+'.mp4']
    st=b-a-0.035
    fc+=f'[{n}:v]scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p[v{n}];[{n}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.025,afade=t=out:st={st:.3f}:d=0.035[a{n}];'
    cuts.append(round(t,3)); t+=b-a
fc+=''.join(f'[v{i}][a{i}]' for i in range(len(pieces)))+f'concat=n={len(pieces)}:v=1:a=1[v][a]'
subprocess.run(['ffmpeg','-loglevel','error','-y',*args,'-filter_complex',fc,'-map','[v]','-map','[a]','-c:v','libx264','-crf','17','-preset','medium','-g','30','-c:a','pcm_s16le','talk_raw.mov'],check=True)
json.dump({'pieces':pieces,'cuts':cuts,'total':t},open('cut.json','w'),indent=1)
for p,c in zip(pieces,cuts): print(f'{c:7.2f}  {p[0]} {p[1]:.2f}-{p[2]:.2f} ({p[2]-p[1]:.2f})')
print('total',round(t,2))

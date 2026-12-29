# Reference only: the exact script that built sakit-bahu/compositions (it writes there). For a new video copy it,
# switch to kit/scripts/minimal.py (scene / captions / make_index) and rewrite the beats for the new script.
import json, html as H
OUT='/home/user/urban-rehab/sakit-bahu/compositions/'
Y='#ffc83d'
HEAD='''<template>
  <style>
    @font-face { font-family: "Manrope"; font-weight: 800; src: url("assets/fonts/manrope-800.woff2") format("woff2"); }
    @font-face { font-family: "Manrope"; font-weight: 600; src: url("assets/fonts/manrope-600.woff2") format("woff2"); }
    #root { position: absolute; inset: 0; pointer-events: none; font-family: "Manrope", sans-serif; color: #ffffff; }
    .t { position: absolute; left: 120px; white-space: nowrap; line-height: 1.04; letter-spacing: -0.02em; font-weight: 800;
      text-shadow: 0 4px 18px rgba(0, 0, 0, 0.45); }
    .k { position: absolute; left: 120px; white-space: nowrap; font-weight: 600; font-size: 34px; letter-spacing: 0.14em; text-transform: uppercase;
      color: rgba(255, 255, 255, 0.82); text-shadow: 0 3px 12px rgba(0, 0, 0, 0.5); }
    .y { color: #ffc83d; }
    .bar { position: absolute; left: 120px; height: 8px; border-radius: 4px; background: #ffc83d; transform-origin: 0 50%; }
    .ic { position: absolute; left: 120px; overflow: visible; }
    .ic path, .ic rect, .ic circle, .ic line { fill: none; stroke: #ffffff; stroke-width: 7; stroke-linecap: round; stroke-linejoin: round; }
%CSS%
  </style>
  <div id="root" data-composition-id="%ID%" data-width="1080" data-height="1920">
%HTML%
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    const up = (sel, t) => tl.fromTo(sel, { opacity: 0, y: 34 }, { opacity: 1, y: 0, duration: 0.42, ease: "expo.out" }, t);
    const out = (sels, t) => tl.to(sels, { opacity: 0, y: -24, duration: 0.24, ease: "power2.in" }, t);
    const line = (sel, t) => tl.fromTo(sel, { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: "expo.out" }, t);
    const draw = (sel, t, d) => tl.fromTo(sel, { strokeDasharray: 1, strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: d || 0.45, ease: "power2.out" }, t);
%JS%
    window.__timelines["%ID%"] = tl;
  </script>
</template>
'''
def scene(id, css, body, js):
    open(OUT+id+'.html','w').write(HEAD.replace('%ID%',id).replace('%CSS%',css).replace('%HTML%',body).replace('%JS%',js))

# 1) HOOK 0-3.73
scene('hook','''    #h1 { top: 300px; font-size: 60px; }
    #h2 { top: 372px; font-size: 116px; }
    #hb { top: 500px; width: 560px; }''',
'''    <div id="h1" class="t">Angkat tangan je,</div>
    <div id="h2" class="t y">bahu sakit?</div>
    <div id="hb" class="bar"></div>''',
'''    tl.set("#h1", { opacity: 1 }, 0);
    up("#h2", 0.05);
    line("#hb", 2.62);
    out(["#h1", "#h2", "#hb"], 3.45);''')

# 2) ACTIVITIES 3.73-9.58 (local) — one at a time, a line icon over each label
comb='<path pathLength="1" d="M10 40 L130 40 L130 62 L10 62 Z" /><path pathLength="1" d="M22 62 L22 92 M40 62 L40 92 M58 62 L58 92 M76 62 L76 92 M94 62 L94 92 M112 62 L112 92" />'
box='<path pathLength="1" d="M20 50 L70 26 L120 50 L120 104 L70 128 L20 104 Z" /><path pathLength="1" d="M20 50 L70 74 L120 50 M70 74 L70 128" />'
shelf='<path pathLength="1" d="M8 30 L132 30 M8 76 L132 76" /><path pathLength="1" d="M70 136 L70 92 M52 110 L70 92 L88 110" /><path pathLength="1" d="M92 30 L92 6 L122 6 L122 30" />'
acts=[('a1','01',comb,'sikat rambut',0.79),('a2','02',box,'angkat barang',1.73),('a3','03',shelf,'ambil barang<br>di tempat tinggi',2.99)]
css='\n'.join(f'''    #{i}i {{ top: 290px; width: 140px; height: 140px; }}
    #{i}n {{ top: 300px; left: 290px; }}
    #{i}t {{ top: 446px; font-size: {72 if len(t)<16 else 62}px; }}''' for i,n,ic,t,s in acts)
body='\n'.join(f'''    <svg id="{i}i" class="ic" viewBox="0 0 140 140" data-layout-ignore>{ic}</svg>
    <div id="{i}n" class="k">{n} / 03</div>
    <div id="{i}t" class="t">{t}</div>''' for i,n,ic,t,s in acts)
js=[]
for k,(i,n,ic,t,s) in enumerate(acts):
    js.append(f'    up("#{i}n", {s}); draw("#{i}i path", {s}, 0.5); up("#{i}t", {s+0.06});')
    if k<2: js.append(f'    out(["#{i}i", "#{i}n", "#{i}t"], {acts[k+1][4]-0.22});')
js.append('    out(["#a3i", "#a3n", "#a3t"], 5.6);')
scene('acts',css,body,'\n'.join(js))

# 3) IGNORE + CAUSES 9.58-17.97 (local)
scene('cause','''    #c0 { top: 330px; font-size: 112px; }
    #c0k { top: 290px; }
    #ck { top: 290px; }
    #c1 { top: 340px; font-size: 64px; }
    #c2 { top: 424px; font-size: 64px; }
    #c3 { top: 508px; font-size: 64px; }
    .dot { display: inline-block; width: 16px; height: 16px; border-radius: 50%; background: #ffc83d; margin-right: 22px; vertical-align: 10px; }''',
'''    <div id="c0k" class="k">sakit macam ni?</div>
    <div id="c0" class="t y">Jangan abaikan.</div>
    <div id="ck" class="k">kemungkinan</div>
    <div id="c1" class="t"><span class="dot"></span>Rotator cuff</div>
    <div id="c2" class="t"><span class="dot"></span>Frozen shoulder</div>
    <div id="c3" class="t"><span class="dot"></span>Masalah sendi bahu</div>''',
'''    up("#c0k", 0.6);
    up("#c0", 1.58);
    out(["#c0k", "#c0"], 2.3);
    up("#ck", 2.46);
    up("#c1", 4.54);
    up("#c2", 5.66);
    up("#c3", 6.9);
    out(["#ck", "#c1", "#c2", "#c3"], 8.1);''')

# 4) CTA 17.97-30.44 (local)
scene('cta','''    #u1 { top: 300px; font-size: 76px; }
    #u2 { top: 384px; font-size: 76px; }
    #u0 { top: 492px; color: #ffc83d; }
    #v1 { top: 300px; font-size: 64px; }
    #v2 { top: 376px; font-size: 104px; }
    #vb { top: 498px; width: 520px; }
    #w1 { top: 330px; font-size: 76px; }
    #w2 { top: 420px; font-size: 76px; }
    #wa { position: absolute; left: 470px; top: 420px; width: 90px; height: 90px; overflow: visible; }
    #wa path { fill: none; stroke: #ffc83d; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }''',
'''    <div id="u0" class="k">bantu kurangkan sakit</div>
    <div id="u1" class="t">Urban Sports &amp;</div>
    <div id="u2" class="t">Rehab Centre</div>
    <div id="v1" class="t">kembali aktif</div>
    <div id="v2" class="t y">macam biasa.</div>
    <div id="vb" class="bar"></div>
    <div id="w1" class="t">Link di <span class="y">bio</span></div>
    <div id="w2" class="t">Follow untuk tips</div>''',
'''    up("#u1", 0.31);
    up("#u2", 0.87);
    up("#u0", 2.6);
    out(["#u0", "#u1", "#u2"], 4.6);
    up("#v1", 5.49);
    up("#v2", 6.15);
    line("#vb", 7.1);
    out(["#v1", "#v2", "#vb"], 7.75);
    up("#w1", 8.15);
    up("#w2", 9.47);
    out(["#w1", "#w2"], 12.2);''')

# top scrim so white type reads over the bright gym
open(OUT+'scrim.html','w').write('''<template>
  <style>
    #root { position: absolute; inset: 0; pointer-events: none; }
    #sc { position: absolute; left: 0; top: 0; width: 1080px; height: 760px;
      background: linear-gradient(180deg, rgba(8, 10, 14, 0.62) 0%, rgba(8, 10, 14, 0.42) 45%, rgba(8, 10, 14, 0) 100%); }
    #sb { position: absolute; left: 0; top: 1000px; width: 1080px; height: 400px;
      background: linear-gradient(180deg, rgba(8, 10, 14, 0) 0%, rgba(8, 10, 14, 0.28) 50%, rgba(8, 10, 14, 0) 100%); }
  </style>
  <div id="root" data-composition-id="scrim" data-width="1080" data-height="1920">
    <div id="sc" data-layout-ignore></div>
    <div id="sb" data-layout-ignore></div>
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    tl.fromTo(["#sc", "#sb"], { opacity: 1 }, { opacity: 1, duration: 0.01 }, 0);
    window.__timelines["scrim"] = tl;
  </script>
</template>
''')

# captions — plain white words, no box; the key word turns yellow
D=json.load(open('/home/user/urban-rehab/.work/v9/raw16.json'))
W=[{'text':w['word'].strip(),'start':w['start'],'end':w['end']} for s in D['segments'] for w in s['words']]
fix={'bagian':'bahagian','turun':'terus','Centre':'Centre','tu,':'tu,'}
for w in W: w['text']=fix.get(w['text'],w['text'])
# the tail is re-timed from the source take (whisper skipped "kita page" in the cut)
k=[i for i,w in enumerate(W) if w['text']=='juga'][0]
tail=[('juga',27.63),('kita',27.79),('punya',27.97),('page',28.12),('untuk',28.27),('lebih',28.47),('banyak',28.65),('tips',28.87),('yang',29.09),('lebih',29.23),('menarik',29.33),('daripada',29.65),('kita.',29.99)]
W=W[:k]+[{'text':t,'start':s,'end':(tail[j+1][1] if j+1<len(tail) else 30.3)} for j,(t,s) in enumerate(tail)]
emph={'angkat','sakit','bahu','sikat','barang,','tinggi,','abaikan.','rotator','cuff,','frozen','shoulder,','sendi','Urban','Sports','kurangkan','hilangkan','normal','bio,','follow'}
groups=[];cur=[]
for w in W:
    if cur:
        txt=' '.join(x['text'] for x in cur+[w]); gap=w['start']-cur[-1]['end']
        if len(cur)>=3 or len(txt)>18 or gap>=0.25 or cur[-1]['text'][-1:] in '.?!,': groups.append(cur);cur=[]
    cur.append(w)
groups.append(cur)
mk=[];data=[];wid=0
for gi,g in enumerate(groups):
    nxt=groups[gi+1][0]['start'] if gi+1<len(groups) else 30.42
    gs=g[0]['start']; ge=min(g[-1]['end']+0.12,nxt-0.02)
    sp=[];ws=[]
    for w in g:
        x=w['text'].strip('.,?!') in {e.strip('.,') for e in emph}
        sp.append(f'<span id="cw{wid}" class="w{" x" if x else ""}">{H.escape(w["text"])}</span>'); ws.append({'id':f'cw{wid}','s':w['start']}); wid+=1
    mk.append(f'      <div id="cg{gi}" class="cg">{" ".join(sp)}</div>')
    data.append({'id':f'cg{gi}','s':round(gs,2),'e':round(ge,2),'w':ws})
open(OUT+'captions.html','w').write(f'''<template>
  <style>
    @font-face {{ font-family: "Manrope"; font-weight: 800; src: url("assets/fonts/manrope-800.woff2") format("woff2"); }}
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    #cap-box {{ position: absolute; left: 120px; width: 660px; top: 1085px; height: 130px; }}
    .cg {{ position: absolute; left: 0; bottom: 0; width: 100%; text-align: center; opacity: 0;
      font-family: "Manrope", sans-serif; font-weight: 800; font-size: 54px; line-height: 1.1; letter-spacing: -0.01em; color: #ffffff;
      text-shadow: 0 3px 0 rgba(0, 0, 0, 0.35), 0 6px 22px rgba(0, 0, 0, 0.55); }}
    .w {{ display: inline-block; }}
    .x {{ color: #ffc83d; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
    <div id="cap-box">
{chr(10).join(mk)}
    </div>
  </div>
  <script>
    const groups = {json.dumps(data)};
    const tl = gsap.timeline({{ paused: true }});
    groups.forEach((g) => {{
      const el = "#" + g.id;
      tl.fromTo(el, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.05, ease: "none" }}, g.s);
      g.w.forEach((w) => tl.fromTo("#" + w.id, {{ opacity: 0.45, y: 6 }}, {{ opacity: 1, y: 0, duration: 0.12, ease: "power2.out" }}, w.s));
      tl.to(el, {{ opacity: 0, duration: 0.05, ease: "none" }}, g.e - 0.05);
      tl.set(el, {{ opacity: 0, visibility: "hidden" }}, g.e);
    }});
    window.__timelines["captions"] = tl;
  </script>
</template>
''')
print('ok',len(groups))

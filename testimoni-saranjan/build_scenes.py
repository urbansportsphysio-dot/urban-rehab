import json, html as H
P='/home/user/urban-rehab/testimoni-saranjan'; OUT=P+'/compositions/'
BLUE='#2f6bff'; NAVY='#0f1b3d'; GOLD='#f6b40e'; CORAL='#ef5b4b'; GREEN='#17a05d'; GREY='#6b7591'; SOFT='#eaf0ff'
E=95.16
HEAD='''<template>
  <style>
    @font-face { font-family: "Nunito"; font-weight: 800; src: url("assets/fonts/nunito-800.woff2") format("woff2"); }
    @font-face { font-family: "Nunito"; font-weight: 900; src: url("assets/fonts/nunito-900.woff2") format("woff2"); }
    #root { position: absolute; inset: 0; pointer-events: none; font-family: "Nunito", sans-serif; color: %NAVY%; }
    .card { position: absolute; left: 120px; background: #ffffff; border-radius: 30px; box-shadow: 0 16px 38px rgba(10, 20, 50, 0.30); }
    .chip { position: absolute; left: 120px; border-radius: 999px; padding: 10px 26px 11px; font-weight: 900; white-space: nowrap; line-height: 1.1;
      box-shadow: 0 10px 24px rgba(10, 20, 50, 0.26); }
    .av { position: absolute; border-radius: 50%; color: #ffffff; font-weight: 900; text-align: center; }
    .t { position: absolute; white-space: nowrap; line-height: 1.1; }
    .ib { position: absolute; border-radius: 34px; }
    .ib svg { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
%CSS%
  </style>
  <div id="root" data-composition-id="%ID%" data-width="1080" data-height="1920">
%HTML%
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    const slideIn = (sel, t) => tl.fromTo(sel, { opacity: 0, x: -80 }, { opacity: 1, x: 0, duration: 0.42, ease: "expo.out" }, t);
    const popIn = (sel, t) => tl.fromTo(sel, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.34, ease: "back.out(2.2)" }, t);
    const rise = (sel, t) => tl.fromTo(sel, { opacity: 0, y: 22 }, { opacity: 1, y: 0, duration: 0.34, ease: "power3.out" }, t);
    const out = (sels, t) => tl.to(sels, { opacity: 0, y: 14, duration: 0.22, ease: "power2.in" }, t);
    const draw = (sel, t, d) => tl.fromTo(sel, { strokeDasharray: 1, strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: d || 0.35, ease: "power2.out" }, t);
%JS%
    window.__timelines["%ID%"] = tl;
  </script>
</template>
'''
def scene(id, css, body, js):
    open(OUT+id+'.html','w').write(HEAD.replace('%NAVY%',NAVY).replace('%ID%',id).replace('%CSS%',css).replace('%HTML%',body).replace('%JS%',js))
STAR='M0 -30 L8.8 -12 L28.5 -9.3 L14.3 4.6 L17.6 24.3 L0 15 L-17.6 24.3 L-14.3 4.6 L-28.5 -9.3 L-8.8 -12 Z'
def tick(c, sw=7): return f'<path pathLength="1" d="M-12 1 L-4 9 L13 -9" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" />'
smallstars=''.join(f'<path d="{STAR}" transform="translate({18+i*34} 18) scale(0.52)" fill="{GOLD}" />' for i in range(5))
BEATS=[('hook',0),('intro',7.82),('injury',10.7),('help',31.88),('plan',45.61),('seven',53.8),('gains',67.44),('rec',82.56)]
def L(b,t): return round(t-dict(BEATS)[b],2)
def end(b):
    i=[x[0] for x in BEATS].index(b); return BEATS[i+1][1] if i+1<len(BEATS) else E

# 1) hook 0-7.2: chip + "shoulder dislocated ... even in my sleep"
scene('hook',f'''    #hk-chip {{ top: 300px; background: {BLUE}; color: #ffffff; font-size: 30px; letter-spacing: 0.06em; padding-left: 22px; }}
    #hk-chip svg {{ width: 176px; height: 36px; vertical-align: -6px; margin-right: 12px; }}
    #hk-card {{ top: 380px; width: 780px; height: 196px; }}
    #hk-ib {{ left: 24px; top: 24px; width: 148px; height: 148px; background: #ffe9e6; }}
    #hk-t1 {{ left: 200px; top: 34px; font-size: 30px; font-weight: 800; color: {GREY}; }}
    #hk-t2 {{ left: 200px; top: 70px; font-size: 50px; font-weight: 900; }}
    #hk-t3 {{ left: 200px; top: 132px; font-size: 34px; font-weight: 900; color: {CORAL}; }}''',
f'''    <div id="hk-chip" class="chip"><svg viewBox="0 0 176 36" data-layout-ignore>{smallstars}</svg>TESTIMONI PESAKIT</div>
    <div id="hk-card" class="card">
      <div id="hk-ib" class="ib"><svg viewBox="0 0 148 148" data-layout-ignore>
        <path id="hk-zap" pathLength="1" d="M84 22 L52 76 L78 76 L64 126 L100 64 L74 64 Z" fill="none" stroke="{CORAL}" stroke-width="8" stroke-linejoin="round" />
        <path id="hk-moon" d="M92 34 A44 44 0 1 0 116 102 A36 36 0 1 1 92 34 Z" fill="{NAVY}" opacity="0" />
        <g id="hk-z" opacity="0" fill="{CORAL}" font-family="Nunito" font-weight="900"><text x="96" y="46" font-size="26">z</text><text x="110" y="30" font-size="20">z</text></g></svg></div>
      <div id="hk-t1" class="t">kecederaan bahu</div>
      <div id="hk-t2" class="t">bahu kanan terkehel</div>
      <div id="hk-t3" class="t">&hellip; sampai masa tidur pun!</div>
    </div>''',
f'''    popIn("#hk-chip", 0.0);
    slideIn("#hk-card", 0.3);
    draw("#hk-zap", 0.5, 0.4);
    tl.fromTo("#hk-card", {{ x: 0 }}, {{ x: 7, duration: 0.05, repeat: 5, yoyo: true, ease: "none" }}, {L('hook',4.94)});
    tl.to("#hk-zap", {{ opacity: 0, duration: 0.15 }}, {L('hook',6.3)});
    popIn("#hk-moon", {L('hook',6.38)}); rise("#hk-z", {L('hook',6.6)});
    rise("#hk-t3", {L('hook',6.38)});
    out(["#hk-chip", "#hk-card"], {end('hook')-0.26});''')

# 2) intro 7.2-11.1: name card
scene('intro',f'''    #in-card {{ top: 380px; width: 780px; height: 196px; }}
    #in-av {{ left: 26px; top: 26px; width: 144px; height: 144px; line-height: 144px; font-size: 56px; background: {BLUE}; }}
    #in-n {{ left: 200px; top: 40px; font-size: 52px; font-weight: 900; }}
    #in-s {{ left: 200px; top: 110px; font-size: 32px; font-weight: 800; color: {GREY}; }}
    #in-b {{ position: absolute; left: 200px; top: 154px; width: 210px; height: 14px; border-radius: 7px; background: {NAVY}; transform-origin: 0 50%; }}''',
'''    <div id="in-card" class="card">
      <div id="in-av" class="av">SR</div>
      <div id="in-n" class="t">Saranjan Rajindran</div>
      <div id="in-s" class="t">atlet taekwondo</div>
      <div id="in-b"></div>
    </div>''',
f'''    slideIn("#in-card", {L('intro',8.06)});
    popIn("#in-av", {L('intro',8.12)});
    rise("#in-s", {L('intro',10.06)});
    tl.fromTo("#in-b", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.4, ease: "expo.out" }}, {L('intro',10.2)});
    out(["#in-card"], {end('intro')-0.26});''')

# 3) injury 11.1-27.0: 4 years of pain, strength drops
scene('injury',f'''    #ij-card {{ top: 380px; width: 780px; height: 206px; }}
    #ij-l {{ left: 34px; top: 30px; font-size: 30px; font-weight: 800; color: {GREY}; }}
    #ij-num {{ left: 34px; top: 66px; font-size: 92px; font-weight: 900; color: {CORAL}; }}
    #ij-yr {{ left: 120px; top: 100px; font-size: 52px; font-weight: 900; }}
    #ij-r {{ left: 400px; top: 30px; font-size: 30px; font-weight: 800; color: {GREY}; }}
    #ij-g {{ position: absolute; left: 400px; top: 76px; width: 340px; height: 104px; overflow: visible; }}''',
f'''    <div id="ij-card" class="card">
      <div id="ij-l" class="t">sakit selama</div>
      <div id="ij-num" class="t">1</div><div id="ij-yr" class="t">tahun</div>
      <div id="ij-r" class="t">kekuatan badan atas</div>
      <svg id="ij-g" viewBox="0 0 340 104" data-layout-ignore>
        <rect x="0" y="0" width="340" height="104" rx="18" fill="#fff4f2" />
        <path id="ij-line" pathLength="1" d="M20 22 L110 34 L190 56 L260 70 L318 88" fill="none" stroke="{CORAL}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" />
        <path id="ij-ah" d="M300 74 L322 90 L296 96" fill="none" stroke="{CORAL}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" opacity="0" /></svg>
    </div>''',
f'''    slideIn("#ij-card", {L('injury',14.08)});
    ["1", "2", "3", "4"].forEach((n, i) => tl.set("#ij-num", {{ textContent: n }}, {L('injury',18.74)} + i * 0.14));
    tl.fromTo("#ij-num", {{ scale: 1.25 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2)" }}, {L('injury',19.16)});
    tl.fromTo(["#ij-r", "#ij-g"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {L('injury',25)});
    draw("#ij-line", {L('injury',25.86)}, 0.9);
    tl.to("#ij-ah", {{ opacity: 1, duration: 0.12 }}, {L('injury',26.66)});
    out(["#ij-card"], {end('injury')-0.26});''')

# 4) help 27.0-42.0: seek help → found Urban → Dr. Yamuna
scene('help',f'''    #hp-chip {{ top: 380px; background: {NAVY}; color: #ffffff; font-size: 40px; }}
    #hp-card {{ top: 380px; width: 780px; height: 176px; }}
    #hp-pin {{ left: 24px; top: 22px; width: 132px; height: 132px; background: {SOFT}; }}
    #hp-k {{ left: 182px; top: 34px; font-size: 30px; font-weight: 800; color: {GREY}; }}
    #hp-n {{ left: 182px; top: 72px; font-size: 48px; font-weight: 900; color: {BLUE}; }}
    #dr-card {{ top: 380px; width: 780px; height: 196px; }}
    #dr-av {{ left: 26px; top: 26px; width: 144px; height: 144px; line-height: 144px; font-size: 54px; background: {GREEN}; }}
    #dr-n {{ left: 200px; top: 40px; font-size: 52px; font-weight: 900; }}
    #dr-v {{ position: absolute; left: 500px; top: 46px; width: 50px; height: 50px; overflow: visible; }}
    #dr-s {{ left: 200px; top: 112px; font-size: 32px; font-weight: 800; color: {GREY}; }}''',
f'''    <div id="hp-chip" class="chip">cari bantuan profesional</div>
    <div id="hp-card" class="card">
      <div id="hp-pin" class="ib"><svg viewBox="0 0 132 132" data-layout-ignore><path id="hp-pp" pathLength="1" d="M66 112 C40 80 34 66 34 52 A32 32 0 1 1 98 52 C98 66 92 80 66 112 Z" fill="none" stroke="{BLUE}" stroke-width="8" stroke-linejoin="round" /><circle cx="66" cy="52" r="11" fill="{BLUE}" /></svg></div>
      <div id="hp-k" class="t">jumpa tempat ni</div>
      <div id="hp-n" class="t">Urban Sports &amp; Rehab</div>
    </div>
    <div id="dr-card" class="card">
      <div id="dr-av" class="av">MY</div>
      <div id="dr-n" class="t">Ms. Yamuna</div>
      <svg id="dr-v" viewBox="-25 -25 50 50" data-layout-ignore><circle r="23" fill="{BLUE}" /><g transform="scale(0.95)">{tick('#ffffff', 6)}</g></svg>
      <div id="dr-s" class="t">fisioterapis, Urban Sports</div>
    </div>''',
f'''    popIn("#hp-chip", {L('help',36.16)});
    out(["#hp-chip"], {L('help',39.74)});
    slideIn("#hp-card", {L('help',40.14)}); draw("#hp-pp", {L('help',40.2)}, 0.5);
    out(["#hp-card"], {L('help',42.3)});
    slideIn("#dr-card", {L('help',42.6)}); popIn("#dr-av", {L('help',42.7)}); popIn("#dr-v", {L('help',44.08)});
    out(["#dr-card"], {end('help')-0.26});''')

# 5) plan 42.0-51.3 (over the first rehab clip): consult → diagnosis → plan, ticked off
rows=[('pl1','konsultasi',45.78),('pl2','diagnosis',47.18),('pl3','pelan rawatan',50.94)]
css=f'''    #pl-card {{ top: 300px; width: 600px; height: 236px; }}
    .pl-r {{ position: absolute; left: 30px; height: 60px; }}
    .pl-r svg {{ position: absolute; left: 0; top: 4px; width: 52px; height: 52px; overflow: visible; }}
    .pl-r .t {{ left: 72px; top: 6px; font-size: 40px; font-weight: 900; }}'''
body='    <div id="pl-card" class="card">\n'+'\n'.join(f'      <div id="{i}" class="pl-r" style="top: {28+n*66}px;"><svg viewBox="-26 -26 52 52" data-layout-ignore><circle r="24" fill="{SOFT}" /><g id="{i}k">{tick(BLUE)}</g></svg><div class="t">{t}</div></div>' for n,(i,t,_) in enumerate(rows))+'\n    </div>'
js=[f'    slideIn("#pl-card", {L("plan",45.44)});']
for i,t,at in rows: js.append(f'    rise("#{i}", {L("plan",at)}); draw("#{i}k path", {L("plan",at)+0.15}, 0.3);')
js.append(f'    out(["#pl-card"], {end("plan")-0.26});')
scene('plan',css,body,'\n'.join(js))

# 6) seven 51.3-64.62: only 7 days → 7 dots fill → "jauh lebih baik!"
dots=''.join(f'<circle cx="{30+i*62}" cy="30" r="24" fill="#e3e9f7" /><circle id="sd{i}" cx="{30+i*62}" cy="30" r="24" fill="{BLUE}" />' for i in range(7))
scene('seven',f'''    #sv-card {{ top: 380px; width: 780px; height: 206px; }}
    #sv-l {{ left: 34px; top: 30px; font-size: 30px; font-weight: 800; color: {GREY}; }}
    #sv-n {{ left: 34px; top: 66px; font-size: 64px; font-weight: 900; }}
    #sv-d {{ position: absolute; left: 34px; top: 146px; width: 430px; height: 60px; overflow: visible; }}
    #sv-chip {{ top: 610px; background: {GREEN}; color: #ffffff; font-size: 40px; }}''',
f'''    <div id="sv-card" class="card">
      <div id="sv-l" class="t">datang rawatan baru</div>
      <div id="sv-n" class="t">7 hari</div>
      <svg id="sv-d" viewBox="0 0 430 60" data-layout-ignore>{dots}</svg>
    </div>
    <div id="sv-chip" class="chip">&#10004; rasa jauh lebih baik!</div>''',
f'''    slideIn("#sv-card", {L('seven',54.06)});
    tl.fromTo("#sv-n", {{ scale: 1.2 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2)" }}, {L('seven',56.22)});
    for (let i = 0; i < 7; i++) popIn("#sd" + i, {L('seven',56.26)} + i * 0.09);
    popIn("#sv-chip", {L('seven',65.72)});
    out(["#sv-card", "#sv-chip"], {end('seven')-0.24});''')

# 7) gains 64.62-80.1: checklist grows as he lists them
gl=[('g1','kawalan pergerakan',67.96),('g2','lebih kuat',71.16),('g3','bahu lebih stabil',77.16),('g4','lebih yakin',81.9)]
css=f'''    #gn-card {{ top: 300px; width: 640px; height: 330px; }}
    #gn-k {{ left: 30px; top: 24px; font-size: 30px; font-weight: 800; color: {GREY}; }}
    .gn-r {{ position: absolute; left: 30px; height: 60px; }}
    .gn-r svg {{ position: absolute; left: 0; top: 4px; width: 52px; height: 52px; overflow: visible; }}
    .gn-r .t {{ left: 72px; top: 6px; font-size: 40px; font-weight: 900; }}'''
body='    <div id="gn-card" class="card">\n      <div id="gn-k" class="t">selepas 7 hari</div>\n'+'\n'.join(f'      <div id="{i}" class="gn-r" style="top: {70+n*64}px;"><svg viewBox="-26 -26 52 52" data-layout-ignore><circle r="24" fill="{GREEN}" /><g id="{i}k">{tick("#ffffff")}</g></svg><div class="t">{t}</div></div>' for n,(i,t,_) in enumerate(gl))+'\n    </div>'
js=[f'    slideIn("#gn-card", {L("gains",67.56)});']+[f'    rise("#{i}", {L("gains",at)}); draw("#{i}k path", {L("gains",at)+0.15}, 0.3);' for i,t,at in gl]+[f'    out(["#gn-card"], {end("gains")-0.26});']
scene('gains',css,'\n'.join([body]),'\n'.join(js))

# 8) recommend 80.1-92.73: seal card + 5 stars, then "ada injury? datang ke sini"
bigstars=''.join(f'<path id="rs{i}" d="{STAR}" transform="translate({34+i*70} 34)" fill="{GOLD}" />' for i in range(5))
scene('rec',f'''    #rc-card {{ top: 380px; width: 780px; height: 236px; }}
    #rc-k {{ left: 34px; top: 30px; font-size: 30px; font-weight: 800; color: {GREY}; }}
    #rc-n {{ left: 34px; top: 66px; font-size: 52px; font-weight: 900; color: {BLUE}; }}
    #rc-s {{ position: absolute; left: 34px; top: 150px; width: 340px; height: 68px; overflow: visible; }}
    #rc-v {{ left: 400px; top: 158px; font-size: 46px; font-weight: 900; }}
    #rc-chip {{ top: 300px; background: {NAVY}; color: #ffffff; font-size: 36px; }}''',
f'''    <div id="rc-chip" class="chip">ada injury? datang ke sini</div>
    <div id="rc-card" class="card">
      <div id="rc-k" class="t">terima kasih</div>
      <div id="rc-n" class="t">Urban Sports &amp; Rehab</div>
      <svg id="rc-s" viewBox="0 0 340 68" data-layout-ignore>{bigstars}</svg>
      <div id="rc-v" class="t">5.0</div>
    </div>''',
f'''    slideIn("#rc-card", {L('rec',84.16)});
    for (let i = 0; i < 5; i++) tl.fromTo("#rs" + i, {{ opacity: 0, scale: 0.3, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, {L('rec',86.7)} + i * 0.12);
    rise("#rc-v", {L('rec',87.38)});
    popIn("#rc-chip", {L('rec',89.48)});
    out(["#rc-card", "#rc-chip"], {end('rec')-0.24});''')

# captions: his English words, white pill, words darken as he says them, key words in blue
D=json.load(open('/home/user/urban-rehab/testimoni-saranjan/talk_words.json'))
W=[{'text':w['word'].strip(),'start':w['start'],'end':w['end']} for s in D['segments'] for w in s['words']]
for w in W:
    if w['text'] in ('Clinic.','Clinic'): w['text']='Centre.'
    if w['text']=='Dr.': w['text']='Ms.'
# this transcript lost most sentence marks: put them back so caption groups end with the sentence
KEEP={'I',"I'm","I've",'Saranjan','Rajindran','Taekwondo','Urban','Sports','Rehab','Centre.','Ms.','Yamuna,','Yamuna'}
for i,w in enumerate(W[:-1]):
    if W[i+1]['text'][:1].isupper() and W[i+1]['text'] not in KEEP and w['text'][-1] not in '.,?!': w['text']+='.'
FIX={('athlete',0):'athlete.',('here',0):'here.',('days',0):'days.',('training',0):'training,',('better',1):'better.',('better',2):'better',('better',3):'better,',('now',0):'now.',
     ('loose',0):'loose.',('well',0):'well.',('guys',0):'guys.',('4',0):'four',('7',0):'seven',('7',1):'seven',('years',0):'years'}
seen={}
for w in W:
    b=w['text'].rstrip('.,?!'); k=(b,seen.get(b,0)); seen[b]=k[1]+1
    if k in FIX: w['text']=FIX[k]
EM={'dislocated','shoulder','sleep.','Saranjan','Rajindran','Taekwondo','athlete.','injury','four','years','pain,','strength','professional','help.','Urban','Sports','Rehab','Centre.','Ms.','Yamuna,','plan','seven','days.','better.','control','intact','loose.','confident','recommend','best'}
groups=[];cur=[]
for w in W:
    if cur:
        txt=' '.join(x['text'] for x in cur+[w])
        if len(txt)>24 or (cur[-1]['text'][-1:] in '.?!,' and cur[-1]['text']!='Ms.') or w['start']-cur[-1]['end']>0.5: groups.append(cur);cur=[]
    cur.append(w)
groups.append(cur)
mk=[];data=[];wid=0
for gi,g in enumerate(groups):
    nxt=groups[gi+1][0]['start'] if gi+1<len(groups) else E-0.01
    gs=g[0]['start']; ge=min(max(g[-1]['end']+0.3, gs+0.8), nxt-0.02)
    sp=[];ws=[]
    for w in g:
        x=w['text'] in EM
        sp.append(f'<span id="cw{wid}" class="w">{H.escape(w["text"])}</span>'); ws.append({'id':f'cw{wid}','s':w['start'],'x':x}); wid+=1
    mk.append(f'      <div id="cg{gi}" class="cg"><span class="cg-pill">{" ".join(sp)}</span></div>')
    data.append({'id':f'cg{gi}','s':round(gs,2),'e':round(ge,2),'w':ws})
open(OUT+'captions.html','w').write(f'''<template>
  <style>
    @font-face {{ font-family: "Nunito"; font-weight: 900; src: url("assets/fonts/nunito-900.woff2") format("woff2"); }}
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    #cap-box {{ position: absolute; left: 120px; width: 660px; top: 1100px; height: 130px; overflow: visible; }}
    .cg {{ position: absolute; left: 0; bottom: 0; width: 100%; text-align: center; opacity: 0; overflow: visible; }}
    .cg-pill {{ display: inline-block; max-width: 660px; padding: 14px 26px 15px; background: rgba(255, 255, 255, 0.94); border-radius: 22px;
      box-shadow: 0 10px 26px rgba(10, 20, 50, 0.28);
      font-family: "Nunito", sans-serif; font-weight: 900; font-size: 46px; line-height: 1.12; color: rgba(15, 27, 61, 0.38); }}
    .w {{ display: inline; }}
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
      tl.fromTo(el, {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: Math.min(0.16, (g.e - g.s) / 3), ease: "power3.out" }}, g.s);
      g.w.forEach((w) => tl.fromTo("#" + w.id, {{ color: "rgba(15,27,61,0.38)" }}, {{ color: w.x ? "{BLUE}" : "{NAVY}", duration: 0.08, ease: "none" }}, w.s));
      tl.to(el, {{ opacity: 0, duration: Math.min(0.08, (g.e - g.s) / 4), ease: "power2.in" }}, g.e - Math.min(0.08, (g.e - g.s) / 4));
      tl.set(el, {{ opacity: 0, visibility: "hidden" }}, g.e);
    }});
    window.__timelines["captions"] = tl;
  </script>
</template>
''')
print('caption groups',len(groups))

# brand wipes between chapters (blue/navy), like the testimonial family
WIPES=[(10.7,BLUE,'l'),(31.88,NAVY,'r'),(53.8,BLUE,'l'),(82.56,NAVY,'r')]
wcss='\n'.join(f'    #wp{i} {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: {c}; }}' for i,(t,c,d) in enumerate(WIPES))
wbody='\n'.join(f'    <div id="wp{i}" data-layout-ignore></div>' for i in range(len(WIPES)))
wjs=[]
for i,(t,c,d) in enumerate(WIPES):
    a,b=('100% 0 0 0','0 0 0 100%') if d=='l' else ('0 0 0 100%','100% 0 0 0')
    a='inset(0 100% 0 0)' if d=='l' else 'inset(0 0 0 100%)'; m='inset(0 0 0 0)'; z='inset(0 0 0 100%)' if d=='l' else 'inset(0 100% 0 0)'
    wjs.append(f'    tl.fromTo("#wp{i}", {{ clipPath: "{a}" }}, {{ clipPath: "{m}", duration: 0.2, ease: "power3.in" }}, {t-0.2:.2f}).to("#wp{i}", {{ clipPath: "{z}", duration: 0.24, ease: "power3.out" }}, {t:.2f});')
open(OUT+'wipes.html','w').write(f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
{wcss}
  </style>
  <div id="root" data-composition-id="wipes" data-width="1080" data-height="1920">
{wbody}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join(f'tl.set("#wp{i}", {{ clipPath: "inset(0 100% 0 0)" }}, 0);' for i in range(len(WIPES)))}
{chr(10).join(wjs)}
    window.__timelines["wipes"] = tl;
  </script>
</template>
''')

# index
BROLL=[('br1','WA0034',0.3,45.61,53.8),('br2','WA0035',1.0,58.9,66.62),('br3','WA0036',0.2,66.62,73.14)]
hosts='\n'.join(f'      <div id="{b}" data-composition-id="{b}" data-composition-src="compositions/{b}.html" data-start="{s}" data-duration="{end(b)-s:.2f}" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920"></div>' for b,s in BEATS)
brolls='\n'.join(f'        <video id="{i}" class="clip" src="assets/{f.lower()}.mp4" data-start="{a}" data-duration="{b-a:.2f}" data-media-start="{ms}" data-track-index="1" muted playsinline></video>' for i,f,ms,a,b in BROLL)
SFX=[('chip','pop-ui',0,0.72,0.3),('hk','whoosh-short',0.25,0.57,0.24),('zap','click-soft',0.5,0.37,0.3),('shake','pop',4.94,0.7,0.3),('moon','sparkle',6.38,1.8,0.26),
 ('in','whoosh-short',8,0.57,0.24),('in-av','pop-ui',8.12,0.72,0.26),('ij','whoosh-short',14.04,0.57,0.24)]
SFX+=[(f'ij{i}','click-soft',18.74+i*0.14,0.37,0.3) for i in range(4)]
SFX+=[('ijd','whoosh-short',25.78,0.57,0.2),('hp','pop-ui',36.16,0.72,0.3),('pin','whoosh-short',40.09,0.57,0.24),('dr','whoosh-short',42.55,0.57,0.24),('drv','ping',44.08,1.32,0.28),
 ('pl','whoosh-short',45.39,0.57,0.22)]+[(f'pl{n}','click-soft',at+0.12,0.37,0.32) for n,at in enumerate([45.78,47.18,50.94])]
SFX+=[('sv','whoosh-short',54.01,0.57,0.24)]+[(f'sd{i}','click-soft',56.26+i*0.09,0.37,0.26) for i in range(7)]+[('svc','sparkle',65.72,1.8,0.3),
 ('gn','whoosh-short',67.49,0.57,0.22)]+[(f'gn{n}','pop-ui',at,0.72,0.28) for n,at in enumerate([67.96,71.16,77.16,81.9])]
SFX+=[('rc','whoosh-short',84.11,0.57,0.24)]+[(f'rs{i}','click-soft',86.7+i*0.12,0.37,0.3) for i in range(5)]+[('rsp','sparkle',87.38,1.8,0.3),('rcc','notification',89.48,2.46,0.24),
 ('end','whoosh-short',E+0.05,0.57,0.4),('wa','pop',E+1.36,0.7,0.42)]
SFX+=[(f'wp{i}','whoosh-short',t-0.24,0.57,0.38) for i,(t,c,d) in enumerate(WIPES)]
lanes={};rows=[]
for sid,f,st,du,vo in SFX:
    for ln in range(7,20):
        if all(st>=e+0.01 or st+du<=s for s,e in lanes.get(ln,[])): lanes.setdefault(ln,[]).append((st,st+du)); break
    rows.append(f'      <audio id="sfx-{sid}" src="assets/sfx/{f}.mp3" data-start="{st:.2f}" data-duration="{du}" data-track-index="{ln}" data-volume="{vo}"></audio>')
TAKES=[(0,1),(7.82,1.06),(10.7,1),(20.6,1.06),(31.88,1),(37.58,1.06),(41.82,1),(53.8,1.06),(73.14,1),(78.6,1.06),(82.56,1),(87.8,1.06)]
cam=[]
for i,(t,s) in enumerate(TAKES):
    nx=TAKES[i+1][0] if i+1<len(TAKES) else E
    cam.append(f'      tl.set("#cam", {{ transformOrigin: "536px 924px", scale: {s} }}, {t}).to("#cam", {{ scale: {s+0.03:.2f}, duration: {int((nx-t)*100-1)/100:.2f}, ease: "none" }}, {t});')
END=round(E+3.9,2)
ids=', '.join('#'+b for b,_ in BEATS)
open(P+'/index.html','w').write(f'''<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0f1b3d; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      #cam, #broll {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
      #cam {{ z-index: 1; }}
      #broll {{ z-index: 2; }}
      #cam video, #cam img, #broll video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      {ids} {{ z-index: 4; }}
      #captions {{ z-index: 5; }}
      #wipes {{ z-index: 6; }}
      #endcard {{ z-index: 8; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="cam">
        <video id="talk" class="clip" src="assets/talk.mp4" data-start="0" data-duration="{E}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
        <img id="still" class="clip" src="assets/end-still.jpg" data-start="{E}" data-duration="0.7" data-track-index="0" alt="" />
      </div>
      <!-- rehab sessions cut in over his voice -->
      <div id="broll">
{brolls}
      </div>

{hosts}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{E}" data-track-index="4" data-track-kind="captions" data-width="1080" data-height="1920"></div>
      <div id="wipes" data-composition-id="wipes" data-composition-src="compositions/wipes.html" data-start="0" data-duration="{E}" data-track-index="5" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
      <div id="endcard" data-composition-id="endcard" data-composition-src="compositions/endcard.html" data-start="{E}" data-duration="3.9" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920"></div>

      <audio id="bgm" src="assets/bgm.mp3" data-start="0" data-duration="{END}" data-track-index="6" data-volume="1" data-fade-out="1.5"
        data-automation="{{&quot;version&quot;:1,&quot;lanes&quot;:[{{&quot;target&quot;:&quot;volume&quot;,&quot;points&quot;:[{{&quot;t&quot;:0,&quot;v&quot;:0.16}},{{&quot;t&quot;:{E},&quot;v&quot;:0.16}},{{&quot;t&quot;:{E+0.4:.2f},&quot;v&quot;:0.38}}]}}]}}"></audio>

{chr(10).join(rows)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      // alternate wide / close on each chapter, slow push, centred on his face
{chr(10).join(cam)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
print('END',END)

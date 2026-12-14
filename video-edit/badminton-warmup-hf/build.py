"""HyperFrames project generator: "4 warm up sebelum main badminton (guna resistance band)" (Urban Sports & Rehab Centre).

Source: six 720x1280 30 fps phone clips (Drive folder 1-x1Q0R9XyKKuEe-rhxddBU3_joSZu9dg):
- WA0033: physio in blue scrubs, intro. "Untuk anda yang selalu main badminton, anda boleh cuba 4 warm up ni sebelum anda
  start main badminton. Guna resistance band je pun boleh."
- WA0030, WA0031, WA0032, WA0034: four silent demos with a yellow band. Whisper's "Terima kasih" / "Okey" on these is
  invented on room tone.
- WA0035: CTA. "So kalau anda nak lebih banyak tips tentang exercise, anda boleh follow kita punya account. Kalau nak datang
  untuk appointment, boleh tekan dia dekat bio sekarang."
  It opens with a 0.7 s mumbled false start (0.85-1.55 s), which is cut.

Edit: hook (intro), the four demos (1.1-1.9 s of standing still trimmed off each), CTA, end card. Under 40 s.

Look (new, unlike every earlier video): "Papan Skor Badminton", a TV badminton score bug.
- A scoreboard in the top band, with a court-green score block and the warm-up number flipping 1/4 > 4/4.
- A shuttlecock smashes into the board at every new move.
- A lower info panel with the reps, "bagus untuk" and a net-line progress bar where a shuttle travels for the length
  of the move.
- Talk captions in the same lower band.
- End card on a top-view court.
Palette: court green #0B7A4B / #0B5E3C, scoreboard black #0D1117, shuttle white, band yellow #FFD60A.
Fonts (not used before): Big Shoulders Display (score and titles), Manrope (body).

Faces: the head boxes come from track_WA00xx.json (HeadSeg every 0.1 s). The unions over the used ranges are:
- talk: x 297-745, y 436-1047
- demos: x 173-636, y 442-922 (hands included)
Graphics live in the top band (y 300-424) and the lower band (y 1072-1244, x 120-780), inside the TikTok/IG zone.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
EDIT = [("T1", "WA0033", 0.68, 6.50), ("X1", "WA0030", 1.40, 6.90), ("X2", "WA0031", 1.10, 6.70),
        ("X3", "WA0032", 1.20, 6.15), ("X4", "WA0034", 1.90, 7.10), ("T2", "WA0035", 1.86, 8.20)]
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b in EDIT:
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(b - a)); t += b - a; ORDER.append(k)
BODY = r(t)
END = 3.2
TOTAL = r(BODY + END)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}


def film(k, src):
    return r(S[k] + src - SEG[k]["src"])


EX = {  # name, English, good for, reps
    "X1": ("Tarik Serong", "Diagonal pull-apart", "Smash &amp; clear", "10x"),
    "X2": ("Tarik ke Sisi", "Band pull-apart", "Bahu lebih stabil", "10x"),
    "X3": ("Pusing Pergelangan", "Wrist twist", "Kawalan raket", "10x"),
    "X4": ("Angkat Atas Kepala", "Overhead raise", "Pukulan overhead", "10x"),
}

# captions: chunks of the trimmed-clip transcript (words_trim.json, clip seconds); keywords in yellow
WT = json.load(open(os.path.join(HERE, "words_trim.json")))
CAPS = {
    "T1": ("b33.wav", [(0, 6, "Untuk anda yang selalu<br>main <em>badminton</em>,"), (6, 13, "anda boleh cuba<br><em>4 warm up</em> ni"),
                       (13, 18, "sebelum anda start<br>main <em>badminton</em>."), (18, 24, "Guna <em>resistance band</em><br>je pun boleh!")]),
    "T2": ("b35.wav", [(0, 7, "So, kalau anda nak<br>lebih banyak <em>tips</em>"), (7, 15, "tentang exercise, anda boleh<br><em>follow</em> kita punya account."),
                       (15, 20, "Kalau nak datang<br>untuk <em>appointment</em>,"), (20, 26, "boleh tekan dia<br>dekat <em>bio</em> sekarang!")]),
}
VOICE_LAG = {"T1": 0.25, "T2": 0.05}   # Whisper word starts run early on these clips (energy onset vs word start)


def word_t(k, i):
    f, _ = CAPS[k]
    return r(max(S[k], film(k, WT[f][i]["s"] + VOICE_LAG[k])))


T_FOUR = word_t("T1", 9)            # "4 warm up"
T_FOLLOW = word_t("T2", 10)         # "boleh follow"
T_BIO = word_t("T2", 18)            # "untuk appointment"

# ------------------------------------------------------------------ look
ROOT_CSS = "--court: #0B7A4B; --court2: #0B5E3C; --board: #0D1117; --ink: #0D1117; --yellow: #FFD60A; --line: #F4F7F5; --mint: #9FE2BF; --grey: #A7B4C2;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("BigS", "big-shoulders-display", (700, 800, 900)), ("Man", "manrope", (700, 800))) for w in ws)
BASE_CSS = """
    .big { font-family: 'BigS', sans-serif; font-weight: 900; line-height: 0.92; text-transform: uppercase; }
    .man { font-family: 'Man', sans-serif; font-weight: 800; }
"""


def shuttle(w, rot=0, cls="", sid=""):
    """Shuttlecock pointing right (cork on the right), w px wide."""
    h = round(w * 0.6)
    ids = f' id="{sid}"' if sid else ""
    return (f'<svg{ids} class="{cls}" width="{w}" height="{h}" viewBox="0 0 100 60" style="transform: rotate({rot}deg); overflow: visible;">'
            '<path d="M70 19 L8 3 Q3 30 8 57 L70 41 Z" fill="#FFFFFF" stroke="#C9D2DA" stroke-width="1.5"/>'
            '<path d="M70 24 L10 12 M70 30 L6 30 M70 36 L10 48 M30 9 Q26 30 30 51 M48 14 Q45 30 48 46" stroke="#C9D2DA" stroke-width="1.6" fill="none"/>'
            '<rect x="64" y="18" width="8" height="24" rx="2" fill="#FFD60A"/>'
            '<circle cx="80" cy="30" r="13" fill="#F4F1EA" stroke="#C9D2DA" stroke-width="1.5"/></svg>')


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} color: var(--line); }}
{BASE_CSS}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-duration="{dur}">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


SC = []


def add(name, a, b, css, body, js, z=5):
    SC.append((name, r(a), r(b - a), z))
    p = os.path.join(PROJ, "compositions", f"{name}.html"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(scene(name, r(b - a), css, body, js))


# ================================================================== 1. SCOREBOARD (top band y 300-424, whole body)
CHECK = '<svg width="78" height="78" viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#FFD60A" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLUS = '<svg width="70" height="70" viewBox="0 0 24 24"><path d="M12 4v16M4 12h16" stroke="#FFD60A" stroke-width="3.6" stroke-linecap="round"/></svg>'
ARROW = '<svg width="74" height="74" viewBox="0 0 24 24"><path d="M7 17L17 7M9 7h8v8" fill="none" stroke="#FFD60A" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
STATES = [  # (id, t_in, t_out, left, right)
    ("sA", 0.0, T_FOUR, shuttle(120, -28), '<div class="nm" style="font-size: 70px;">Main badminton?</div><div class="sb man">Jangan terus smash dulu</div>'),
    ("sB", T_FOUR, S["X1"], '<div class="dg big">4</div>', '<div class="nm">Warm up</div><div class="sb man">sebelum mula main &middot; resistance band</div>'),
]
for i, k in enumerate(("X1", "X2", "X3", "X4")):
    nm, en, _, _ = EX[k]
    STATES.append((f"s{k}", S[k], E_[k], f'<div class="dg big">{i + 1}<small>/4</small></div>',
                   f'<div class="nm"><i class="srv"></i>{nm}</div><div class="sb man">{en}</div>'))
STATES += [
    ("sC", S["T2"], T_FOLLOW, CHECK, '<div class="nm">4/4 siap!</div><div class="sb man">Badan dah panas, jom main</div>'),
    ("sE", T_FOLLOW, T_BIO, PLUS, '<div class="nm"><span class="btn">Follow</span> kami</div><div class="sb man">Lagi tips exercise</div>'),
    ("sF", T_BIO, BODY, ARROW, '<div class="nm">Link di bio</div><div class="sb man">Tempah appointment</div>'),
]
st_body, st_js = [], []
for sid, a, b, left, right in STATES:
    st_body.append(f'    <div class="st" id="{sid}"><div class="lb">{left}</div><div class="rb">{right}</div></div>')
    st_js += [f'    tl.set("#{sid}", {{ opacity: 1 }}, {r(a)});',
              f'    tl.fromTo("#{sid} .lb > *", {{ rotationX: -90, opacity: 0 }}, {{ rotationX: 0, opacity: 1, duration: 0.28, ease: "back.out(2)" }}, {r(a + 0.02)});',
              f'    tl.fromTo("#{sid} .rb > *", {{ y: 26, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.24, stagger: 0.06, ease: "power3.out" }}, {r(a + 0.06)});']
    if b < BODY:
        st_js.append(f'    tl.set("#{sid}", {{ opacity: 0 }}, {r(b)});')
st_js.append('    tl.fromTo("#bd", { y: -40, scale: 1.25, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: 0.32, ease: "back.out(1.8)" }, 0);')
for k in ("X1", "X2", "X3", "X4"):     # impact of the shuttle
    st_js.append(f'    tl.fromTo("#bd", {{ x: 0 }}, {{ x: 10, duration: 0.05, yoyo: true, repeat: 3, ease: "none", immediateRender: false }}, {r(S[k])});')
    st_js.append(f'    tl.fromTo("#flash", {{ opacity: 0.9, scale: 0.4 }}, {{ opacity: 0, scale: 1.6, duration: 0.35, ease: "power2.out", immediateRender: false }}, {r(S[k])});')
st_js.append(f'    tl.to("#sE .btn", {{ scale: 0.88, duration: 0.09, yoyo: true, repeat: 1, ease: "power2.inOut" }}, {r(T_FOLLOW + 0.5)});')
st_js.append(f'    tl.to("#sF .lb svg", {{ x: 8, y: -8, duration: 0.25, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {r(T_BIO + 0.3)});')
add("board", 0, BODY, """
    #bd { position: absolute; left: 120px; top: 300px; width: 768px; height: 124px; border-radius: 18px; overflow: hidden;
          background: linear-gradient(180deg, #1A212B 0%, #0D1117 55%); border: 3px solid rgba(244,247,245,0.85);
          box-shadow: 0 14px 34px rgba(0,0,0,0.5); transform-origin: 50% 0%; }
    .st { position: absolute; inset: 0; opacity: 0; }
    .lb { position: absolute; left: 0; top: 0; width: 196px; height: 100%; display: flex; align-items: center; justify-content: center;
          background: linear-gradient(180deg, #11A063, #0B7A4B 60%, #0A6A41); perspective: 400px; }
    .lb::after { content: ''; position: absolute; inset: 10px; border: 3px solid rgba(244,247,245,0.55); border-radius: 6px; }
    .dg { font-size: 98px; color: var(--yellow); text-shadow: 0 4px 0 rgba(0,0,0,0.35); }
    .dg small { font-size: 42px; color: var(--line); margin-left: 2px; }
    .rb { position: absolute; left: 196px; right: 0; top: 0; bottom: 0; padding-left: 28px; display: flex; flex-direction: column; justify-content: center; }
    .nm { font-family: 'BigS', sans-serif; font-weight: 800; font-size: 64px; line-height: 0.95; text-transform: uppercase; color: var(--line); white-space: nowrap; }
    .sb { margin-top: 6px; font-size: 28px; color: var(--grey); white-space: nowrap; }
    .srv { display: inline-block; width: 18px; height: 18px; border-radius: 50%; background: var(--yellow); margin-right: 14px; vertical-align: 12px;
           box-shadow: 0 0 12px rgba(255,214,10,0.9); }
    .btn { display: inline-block; padding: 0 16px; border-radius: 10px; background: var(--yellow); color: var(--ink); }
    #flash { position: absolute; left: 140px; top: 284px; width: 156px; height: 156px; border-radius: 50%; opacity: 0;
             background: radial-gradient(circle, rgba(255,214,10,0.95) 0%, rgba(255,214,10,0.0) 70%); }
""", '    <div id="bd">\n' + "\n".join(st_body) + '\n    </div>\n    <div id="flash"></div>', "\n".join(st_js), z=7)

# ================================================================== 2. SHUTTLE SMASH into the board at each move (stays in y < 430)
sh_body, sh_js = [], []
for i, k in enumerate(("X1", "X2", "X3", "X4")):
    a = r(S[k] - 0.42)
    sh_body.append(f'    <div class="fly" id="f{k}">{shuttle(150, 180)}</div>')
    sh_js += [f'    tl.set("#f{k}", {{ opacity: 1 }}, {r(a - (S["X1"] - 0.5))});',
              f'    tl.fromTo("#f{k}", {{ x: 1120, y: 236, rotation: -12, scale: 1.25 }}, {{ x: 150, y: 300, rotation: 8, scale: 0.7, duration: 0.42, ease: "power2.in" }}, {r(a - (S["X1"] - 0.5))});',
              f'    tl.set("#f{k}", {{ opacity: 0 }}, {r(S[k] - (S["X1"] - 0.5) + 0.02)});']
add("smash", S["X1"] - 0.5, E_["X4"], """
    .fly { position: absolute; left: 0; top: 0; opacity: 0; }
    .fly::before { content: ''; position: absolute; left: 120px; top: 34px; width: 260px; height: 22px; border-radius: 11px;
                   background: linear-gradient(90deg, rgba(255,255,255,0.75), rgba(255,255,255,0)); }
""", "\n".join(sh_body), "\n".join(sh_js), z=8)

# ================================================================== 3. INFO PANEL (lower band y 1072-1244, x 120-780) per move
ip_body, ip_js = [], []
base = S["X1"]
for k in ("X1", "X2", "X3", "X4"):
    nm, en, good, reps = EX[k]
    a, b = r(S[k] - base), r(E_[k] - base)
    ip_body.append(f'''    <div class="ip" id="i{k}">
      <div class="r1"><span class="rp big">{reps}</span><div class="gd"><span class="man k">BAGUS UNTUK</span><span class="man v">{good}</span></div></div>
      <div class="net"><div class="mesh"></div><div class="tape"></div><div class="fill" id="p{k}"></div>
        <div class="sh" id="q{k}">{shuttle(70, 0)}</div><div class="ok" id="o{k}">{CHECK}</div></div>
    </div>''')
    ip_js += [f'    tl.set("#i{k}", {{ opacity: 1 }}, {a});',
              f'    tl.fromTo("#i{k}", {{ y: 60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "back.out(1.6)" }}, {r(a + 0.25)});',
              f'    tl.fromTo("#i{k} .rp", {{ scale: 0.4 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {r(a + 0.4)});',
              f'    tl.fromTo("#p{k}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: {r(b - a - 0.75)}, ease: "none" }}, {r(a + 0.45)});',
              f'    tl.fromTo("#q{k}", {{ x: 0 }}, {{ x: 530, duration: {r(b - a - 0.75)}, ease: "none" }}, {r(a + 0.45)});',
              f'    tl.fromTo("#o{k}", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "back.out(3)" }}, {r(b - 0.3)});',
              f'    tl.set("#i{k}", {{ opacity: 0 }}, {b});']
add("info", base, E_["X4"], """
    .ip { position: absolute; left: 120px; top: 1072px; width: 660px; height: 172px; border-radius: 22px; opacity: 0;
          background: rgba(13,17,23,0.88); border: 2px solid rgba(244,247,245,0.25); box-shadow: 0 14px 34px rgba(0,0,0,0.45); }
    .r1 { position: absolute; left: 22px; top: 18px; right: 22px; display: flex; align-items: center; gap: 20px; }
    .rp { display: inline-block; padding: 4px 18px 0; border-radius: 12px; background: var(--yellow); color: var(--ink); font-size: 62px; }
    .gd { display: flex; flex-direction: column; }
    .gd .k { font-size: 28px; letter-spacing: 0.12em; color: var(--mint); }
    .gd .v { font-size: 40px; color: var(--line); white-space: nowrap; line-height: 1.1; }
    .net { position: absolute; left: 24px; right: 24px; bottom: 22px; height: 44px; }
    .mesh { position: absolute; left: 0; right: 0; top: 4px; height: 26px; opacity: 0.35;
            background: repeating-linear-gradient(90deg, #F4F7F5 0 2px, transparent 2px 14px), repeating-linear-gradient(0deg, #F4F7F5 0 2px, transparent 2px 9px); }
    .tape { position: absolute; left: 0; right: 0; top: 0; height: 6px; border-radius: 3px; background: rgba(244,247,245,0.85); }
    .fill { position: absolute; left: 0; right: 0; top: 34px; height: 8px; border-radius: 4px; background: var(--yellow); transform-origin: 0 50%; }
    .sh { position: absolute; left: -8px; top: -10px; }
    .ok { position: absolute; right: -20px; top: -24px; width: 78px; height: 78px; border-radius: 50%; background: #0B7A4B; opacity: 0;
          display: flex; align-items: center; justify-content: center; border: 3px solid #F4F7F5; }
    .ok svg { width: 54px; height: 54px; }
""", "\n".join(ip_body), "\n".join(ip_js), z=7)

# ================================================================== 4. CAPTIONS (lower band, talk clips)
for k in ("T1", "T2"):
    f, chunks = CAPS[k]
    times = [word_t(k, a) for a, _, _ in chunks] + [E_[k]]
    body, js = [], []
    for j, (_, _, txt) in enumerate(chunks):
        a, b = r(times[j] - S[k]), r(times[j + 1] - S[k])
        body.append(f'    <div class="cp man" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ scale: 0.86, y: 12 }}, {{ scale: 1, y: 0, duration: 0.14, ease: "back.out(2.5)" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps{k}", S[k], E_[k], """
    .cp { position: absolute; left: 120px; top: 1092px; width: 660px; text-align: center; opacity: 0; }
    .cp span { display: inline-block; padding: 10px 26px 12px; border-radius: 18px; background: rgba(13,17,23,0.84);
               border-bottom: 6px solid #0B7A4B; font-size: 46px; line-height: 1.15; color: #F4F7F5; white-space: nowrap; }
    .cp em { font-style: normal; color: var(--yellow); }
""", "\n".join(body), "\n".join(js), z=7)

# ================================================================== 5. END CARD (top-view court)
CL = "rgba(244,247,245,0.22)"
add("endcard", BODY, TOTAL, f"""
    #ec {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 40%, #0F8A55 0%, #0B5E3C 70%, #08452C 100%); }}
    #court {{ position: absolute; left: 0; top: 0; }}
    .ctr {{ position: absolute; left: 120px; width: 768px; text-align: center; }}
    #e-sh {{ top: 330px; }}
    #e-t1 {{ top: 470px; font-size: 104px; color: #F4F7F5; }}
    #e-t2 {{ top: 568px; font-size: 132px; color: var(--yellow); text-shadow: 0 6px 0 rgba(0,0,0,0.3); }}
    #e-s {{ top: 716px; font-size: 34px; color: #CDEBD9; }}
    .lo {{ left: 120px; width: 660px; }}
    #e-brand {{ top: 806px; }}
    #e-brand span {{ display: inline-flex; align-items: center; gap: 16px; padding: 10px 26px 10px 12px; border-radius: 18px; background: #F4F7F5;
                     color: var(--ink); font-size: 34px; box-shadow: 0 10px 26px rgba(0,0,0,0.35); }}
    #e-brand img {{ width: 58px; height: 58px; }}
    #e-wa {{ top: 930px; }}
    #e-wa span {{ display: inline-block; padding: 8px 30px 10px; border-radius: 40px; background: var(--yellow); color: var(--ink); font-size: 46px;
                  box-shadow: 0 10px 0 #B58F00, 0 18px 30px rgba(0,0,0,0.35); }}
    #e-loc {{ top: 1056px; font-size: 30px; line-height: 1.25; letter-spacing: 0.08em; color: #F4F7F5; }}
""", f"""
    <div id="ec">
      <svg id="court" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none" stroke="{CL}" stroke-width="6">
        <rect x="60" y="120" width="960" height="1680"/><path d="M110 120V1800M970 120V1800M60 960H1020M60 760H1020M60 1160H1020M540 120V760M540 1160V1800M60 220H1020M60 1700H1020"/>
      </svg>
      <div class="ctr" id="e-sh">{shuttle(160, -28)}</div>
      <div class="ctr big" id="e-t1">Warm up dulu,</div>
      <div class="ctr big" id="e-t2">baru smash!</div>
      <div class="ctr man" id="e-s">4 gerakan &middot; resistance band je</div>
      <div class="ctr lo man" id="e-brand"><span><img src="assets/logo_urban.png" alt="">Urban Sports &amp; Rehab Centre</span></div>
      <div class="ctr lo man" id="e-wa"><span>WhatsApp 017-800 8083</span></div>
      <div class="ctr lo man" id="e-loc">TAMAN MOUNT AUSTIN<br>JOHOR BAHRU</div>
    </div>
""", """
    tl.fromTo("#ec", { clipPath: "circle(0% at 50% 20%)" }, { clipPath: "circle(150% at 50% 20%)", duration: 0.45, ease: "power2.inOut" }, 0);
    tl.fromTo("#court path, #court rect", { opacity: 0 }, { opacity: 1, duration: 0.4, stagger: 0.03 }, 0.2);
    tl.fromTo("#e-sh svg", { x: 500, y: -200, rotation: 40, opacity: 0 }, { x: 0, y: 0, rotation: -28, opacity: 1, duration: 0.4, ease: "power3.out" }, 0.25);
    tl.fromTo("#e-t1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.28, ease: "power3.out" }, 0.4);
    tl.fromTo("#e-t2", { opacity: 0, scale: 1.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)" }, 0.55);
    tl.fromTo("#e-s", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.8);
    tl.fromTo("#e-brand", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, 0.9);
    tl.fromTo("#e-wa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 1.0);
    tl.fromTo("#e-loc", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 1.1);
    tl.to("#e-wa span", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.2);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("shit", 0.02, 0.5), ("flip", 0.06, 0.3), ("swish", 0.0, 0.2),
        ("flip", T_FOUR, 0.4), ("pop", T_FOUR + 0.08, 0.25)]
for k in ("X1", "X2", "X3", "X4"):
    CUES += [("sswing", S[k] - 0.3, 0.45), ("wswish", S[k] - 0.38, 0.25), ("shit", S[k], 0.55), ("flip", S[k] + 0.05, 0.35),
             ("pop", S[k] + 0.42, 0.25), ("ping", E_[k] - 0.3, 0.22)]
CUES += [("fwhistle", S["X1"] + 0.15, 0.22),
         ("confirm", S["T2"] + 0.02, 0.3), ("applause", S["T2"] - 0.1, 0.18), ("flip", T_FOLLOW, 0.3), ("click", T_FOLLOW + 0.5, 0.4), ("flip", T_BIO, 0.3), ("notif", T_BIO + 0.25, 0.3),
         ("whoosh_a", BODY - 0.05, 0.3), ("sswing", BODY + 0.25, 0.35), ("shit", BODY + 0.62, 0.45), ("pop", BODY + 1.0, 0.25),
         ("applause", BODY + 0.55, 0.2), ("twinkle", BODY + 2.2, 0.22)]
sfx_tags, lanes_end = [], []
for n, (f, t_pic, vol) in enumerate(sorted(CUES, key=lambda c: c[1])):
    start = r(max(0.0, t_pic + 1 / FPS - info[f]["peak"]))
    dur = r(min(info[f]["dur"], TOTAL - start))
    lane = next((i for i, e in enumerate(lanes_end) if e <= start), None)
    if lane is None:
        lanes_end.append(0); lane = len(lanes_end) - 1
    lanes_end[lane] = start + dur
    sfx_tags.append(f'      <audio id="sfx{n:02d}" class="clip" src="assets/sfx/{f}.wav" data-start="{start}" data-duration="{dur}" data-volume="{vol}" '
                    f'data-track-index="{20 + lane}" data-audio-group="sfx"></audio>')

# ================================================================== ROOT
TR = {c: json.load(open(os.path.join(HERE, f"track_{c}.json"))) for c in {s["clip"] for s in SEG.values()}}


def head_c(clip, src):
    tr = TR[clip]
    k = min(range(len(tr)), key=lambda i: abs(tr[i]["t"] - src))
    bs = [h["box"] for h in tr[k]["heads"] if h["box"][2] - h["box"][0] > 100] or [[440, 500, 640, 800]]
    b = max(bs, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
    return int((b[0] + b[2]) / 2), int((b[1] + b[3]) / 2)


vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    talk = k.startswith("T")
    ox, oy = head_c(s["clip"], s["src"] + s["dur"] / 2)
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="{'true' if talk else 'false'}" data-volume="{1 if talk else 0}" data-audio-group="voice"{'' if talk else ' muted'} playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#w{i}", {{ scale: 1 }}, {{ scale: {1.04 if talk else 1.03}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')

QUIET, LOUD = 0.12, 0.5
pts = [{"t": 0, "v": 0.35}, {"t": 0.5, "v": QUIET}, {"t": r(S["X1"] - 0.3), "v": QUIET}, {"t": r(S["X1"] + 0.1), "v": LOUD},
       {"t": r(S["T2"] - 0.25), "v": LOUD}, {"t": r(S["T2"] + 0.1), "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET},
       {"t": r(BODY + 0.3), "v": 0.6}, {"t": r(TOTAL - 0.9), "v": 0.6}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/werq.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0.5"
             data-volume="1" data-track-index="15" data-audio-group="music" data-fade-in="0.1"
             data-automation="{json.dumps(mus_auto).replace('"', '&quot;')}"></audio>
{chr(10).join(sfx_tags)}"""
if PREVIEW and not CLEAN:
    OVER += f'\n      <div id="wm" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="16" data-layout-ignore>PREVIEW</div>'

index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      {FONT_FACE}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0B5E3C; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 230px; width: 62px; height: 62px; z-index: 7; border-radius: 12px; background: #fff; border: 3px solid #FFD60A; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 10; font: 800 44px Man, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{chr(10).join(vids)}
{OVER}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join('      ' + j for j in js)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
open(os.path.join(PROJ, "index_clean.html" if CLEAN else "index.html"), "w").write(index)
print("wrote project:", TOTAL, "s,", len(CUES), "sfx on", len(lanes_end), "lanes")
print("segs", [(k, SEG[k]["start"], SEG[k]["dur"]) for k in ORDER], "four", T_FOUR, "follow", T_FOLLOW, "bio", T_BIO)

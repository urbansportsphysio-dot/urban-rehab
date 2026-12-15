"""HyperFrames project generator: skit "Jangan buat" / sakit betis (Urban Sports & Rehab Centre).

Source: Drive folder 1XLZhAOaeiZJZWhjapqQBmiWD5_y8iWMU, 1080x1920 phone clips.
- WA0025: the physio (blue scrubs, by the brown door) asks the question.
- WA0026: the patient sits on the couch, holds the calf, says the complaint and points at the calf.
- WA0027: the physio asks how it happened, then stands deadpan.
- WA0028: the patient in the gym, "only when I do this", then a hop, floor and toe-touch stretch.
- WA0030: reference reel (Instagram screen recording, music only): "so what brings you in today?" / "my knee hurts" /
  "but only when I do this" + movement / "so don't do that" / loops back to the first line.

Transcript (faster-whisper large-v3; unsure words marked with ?):
- WA0025: "Cik datang sebab sakit apa ni?" (Whisper: "sikit")
- WA0026: "Calf(? 'Kau') saya sakit." The first word is a short burst at 0.9-1.1 s. On screen: "Betis saya sakit."
- WA0027: "Macam mana cik boleh sakit kat calf(? 'kau') tu?"
- WA0028: speech only 1.2-2.5 s, unclear (Whisper: "Bilis saja, tunggu-tunggu panggil"). Read as "Bila saya buat ni
  je". Whisper's "Tak" / "Tak payah" after 2.6 s is invented on room tone.
- No clip has the "jangan buat" punchline, so it is delivered as text: the physio's deadpan look plus the form's
  "RAWATAN" row and a red stamp.

Edit (follows the reference structure; about 13 s so it loops on TikTok):
A WA0025 question -> B WA0026 complaint (jump cut over the pause) -> C WA0027 "macam mana" -> D WA0028 the move
(talk at 1x, then the hop / floor / stretch at 2x, muted) -> E WA0027 deadpan tail + freeze, stamp "JANGAN BUAT!".

Look (new): "Borang Penilaian Fisio", a clinic intake form on a clipboard.
- Top band: paper speech slips with a typewriter speaker tag (FISIO / PESAKIT) and the line in handwriting, written on
  as it is spoken.
- Lower band: the clipboard form, its rows filled in by hand (ADUAN, BILA, RAWATAN), and the stamp.
Palette: paper #FBF7EC, ink blue #1D3FAF, stamp red #D7263D, clipboard brown #8B5A2B, metal #B8BCC4.
Fonts (not used before): Patrick Hand (handwriting), Courier Prime (typewriter), Black Ops One (stamp).

Faces (track_*.json, HeadSeg every 0.1 s): talk shots y 415-995, so the slips stay above y 400 and the form below
y 1012. WA0028 goes to the floor after 2.6 s (head down to y 1372), so the form hides for D.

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
EDIT = [("A", "WA0025", 0.45, 2.10, 1), ("B1", "WA0026", 0.80, 1.25, 1), ("B2", "WA0026", 1.95, 4.30, 1),
        ("C", "WA0027", 0.62, 2.40, 1), ("D1", "WA0028", 1.05, 2.60, 1), ("D2", "WA0028", 2.60, 7.90, 2),
        ("E", "WA0027", 2.40, 3.10, 1)]
FREEZE = 3.0                       # WA0027 @ 3.10 s held as a still (assets/freeze27.jpg)
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b, rate in EDIT:
    d = (b - a) / rate
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(d), rate=rate); t += d; ORDER.append(k)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}
T_FRZ = r(t)
TOTAL = r(t + FREEZE)


def film(k, src):
    return r(S[k] + (src - SEG[k]["src"]) / SEG[k]["rate"])


T_SAKIT_B = film("B2", 2.55)          # "sakit" in "saya sakit"
T_BILA = film("D1", 1.30)             # patient starts the line
T_STAMP = r(T_FRZ + 0.55)

# ------------------------------------------------------------------ look
ROOT_CSS = "--pp: #FBF7EC; --ink: #1D3FAF; --red: #D7263D; --brn: #8B5A2B; --mt: #B8BCC4; --dk: #1B1A17;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("PH", "patrick-hand", (400,)), ("CR", "courier-prime", (400, 700)), ("BO", "black-ops-one", (400,))) for w in ws)
BASE_CSS = """
    .ph { font-family: 'PH', cursive; font-weight: 400; }
    .cr { font-family: 'CR', monospace; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase; }
    .paper { background: var(--pp); background-image: repeating-linear-gradient(0deg, rgba(29,63,175,0.08) 0 2px, transparent 2px 46px);
             box-shadow: 0 6px 0 rgba(0,0,0,0.12), 0 10px 22px rgba(0,0,0,0.35); }
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} color: var(--dk); }}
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


# ================================================================== 1. SPEECH SLIPS (top band y 300-~470)
# (id, who, lines, film start, film end, write-on start, write-on duration, rotation, font px)
SLIPS = [("s0", "FISIO", ["&ldquo;Cik datang sebab", "sakit apa ni?&rdquo;"], 0, S["B1"], film("A", 0.66), 1.25, -1.2, 60),
         ("s1", "PESAKIT", ["&ldquo;Betis saya sakit&hellip;&rdquo;"], S["B1"], S["C"], film("B1", 0.88), 0.9, 1.0, 60),
         ("s2", "FISIO", ["&ldquo;Macam mana boleh", "sakit kat betis tu?&rdquo;"], S["C"], S["D1"], film("C", 0.82), 1.35, -1.0, 60),
         ("s3", "PESAKIT", ["&ldquo;Bila saya buat ni je&hellip;&rdquo;"], S["D1"], T_FRZ, T_BILA, 1.1, 1.2, 56),
         ("s4", "FISIO", ["&ldquo;Jadi&hellip;", "jangan buat la.&rdquo;"], T_FRZ, TOTAL, r(T_FRZ + 0.1), 0.6, -1.4, 60)]
sb, sj = [], []
for i, (sid, who, lines, a, b, wa, wd, rot, fs) in enumerate(SLIPS):
    tag = "fis" if who == "FISIO" else "pes"
    ls = "".join(f'<span class="ln" id="{sid}l{j}">{ln}</span>' for j, ln in enumerate(lines))
    sb.append(f'    <div class="slip paper" id="{sid}" style="transform: rotate({rot}deg);"><span class="tag cr {tag}">{who}</span>'
              f'<div class="q ph" style="font-size: {fs}px;">{ls}</div></div>')
    if i == 0:
        sj.append(f'    tl.set("#{sid}", {{ opacity: 1 }}, 0);')
    else:
        sj.append(f'    tl.fromTo("#{sid}", {{ opacity: 0, scale: 1.08, rotation: {rot * 3} }}, {{ opacity: 1, scale: 1, rotation: {rot}, duration: 0.2, ease: "back.out(1.8)" }}, {r(a)});')
    n = [len(ln.replace("&ldquo;", "x").replace("&rdquo;", "x").replace("&hellip;", "x")) for ln in lines]
    t0 = max(0, wa)
    for j, ln in enumerate(lines):
        d = r(wd * n[j] / sum(n))
        sj.append(f'    tl.fromTo("#{sid}l{j}", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: {d}, ease: "none" }}, {r(t0)});')
        t0 += d
    if i < len(SLIPS) - 1:
        sj.append(f'    tl.set("#{sid}", {{ opacity: 0 }}, {r(b)});')
add("slips", 0, TOTAL, """
    .slip { position: absolute; left: 132px; top: 300px; max-width: 744px; padding: 12px 24px 14px; border-radius: 6px; opacity: 0;
            display: flex; align-items: flex-start; gap: 16px; transform-origin: 30% 0%; }
    .slip::before { content: ""; position: absolute; left: 50%; top: -12px; width: 120px; height: 28px; margin-left: -60px;
                    background: rgba(255,236,170,0.82); transform: rotate(-3deg); box-shadow: 0 2px 4px rgba(0,0,0,0.15); }
    .tag { flex: none; margin-top: 12px; padding: 4px 10px; border-radius: 4px; font-size: 28px; line-height: 1.1; color: #fff; }
    .tag.fis { background: var(--ink); }
    .tag.pes { background: var(--brn); }
    .q { line-height: 1.12; color: var(--dk); white-space: nowrap; }
    .ln { display: block; padding-bottom: 10px; margin-bottom: -10px; }
""", "\n".join(sb), "\n".join(sj), z=7)

# ================================================================== 2. FORM on a clipboard (lower band y 1012-1248, x 120-780)
T_HIDE = film("D1", 2.42)
ROWS = [("r0", "Aduan", "Sakit betis", T_SAKIT_B, 0.55),
        ("r1", "Bila", "Bila buat ni je", film("D1", 1.62), 0.6),
        ("r2", "Rawatan", "", 0, 0)]
rb, rj = [], []
for rid, lab, val, wa, wd in ROWS:
    rb.append(f'      <div class="row" id="{rid}"><span class="lb cr">{lab}:</span><span class="vl ph">{val or '&nbsp;'}</span></div>')
    if val: rj.append(f'    tl.fromTo("#{rid} .vl", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: {wd}, ease: "power1.inOut" }}, {wa});')
add("form", 0, TOTAL, f"""
    #cb {{ position: absolute; left: 120px; top: 1012px; width: 660px; height: 236px; border-radius: 22px; background: var(--brn);
           box-shadow: 0 10px 22px rgba(0,0,0,0.4); background-image: linear-gradient(160deg, #9C6A38 0%, #7A4C22 100%); }}
    #pg {{ position: absolute; left: 14px; right: 14px; top: 18px; bottom: 12px; border-radius: 6px; padding: 18px 22px 0; }}
    #clip {{ position: absolute; left: 240px; top: -6px; width: 180px; height: 38px; border-radius: 10px; background: linear-gradient(180deg, #D9DCE2, #9DA2AC);
             box-shadow: 0 3px 5px rgba(0,0,0,0.35); z-index: 2; }}
    #hd {{ display: flex; justify-content: space-between; font-size: 28px; color: var(--ink); border-bottom: 3px solid var(--ink); padding-bottom: 2px; }}
    .row {{ display: flex; align-items: baseline; gap: 14px; height: 46px; border-bottom: 2px dashed rgba(29,63,175,0.35); }}
    .row .lb {{ flex: none; width: 166px; font-size: 28px; color: #5A5650; }}
    .row .vl {{ font-size: 46px; line-height: 1.1; padding-bottom: 8px; margin-bottom: -8px; color: var(--ink); white-space: nowrap; }}
    #r2 .vl {{ color: var(--red); }}
    #stamp {{ position: absolute; left: 140px; top: 1070px; width: 620px; height: 140px; opacity: 0; transform: rotate(-5deg);
              border: 9px solid var(--red); border-radius: 14px; outline: 4px solid var(--red); outline-offset: -20px;
              display: flex; align-items: center; justify-content: center; font-family: 'BO'; font-size: 66px; line-height: 1; white-space: nowrap;
              color: var(--red); background: rgba(251,247,236,0.6); }}
    #stamp span {{ filter: url(#grit); }}
""", f"""
    <svg width="0" height="0" style="position:absolute"><filter id="grit"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7"/>
      <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 1.6"/><feComposite in="SourceGraphic" operator="in"/></filter></svg>
    <div id="cb"><div id="clip"></div>
      <div id="pg" class="paper"><div id="hd" class="cr"><span>Borang Penilaian</span><span>No. 0815</span></div>
{chr(10).join(rb)}
      </div></div>
    <div id="stamp" data-layout-allow-overlap><span>JANGAN BUAT!</span></div>
""", f"""
    tl.fromTo("#cb", {{ opacity: 0, y: 40, rotation: 3 }}, {{ opacity: 1, y: 0, rotation: 0, duration: 0.3, ease: "back.out(1.6)" }}, 0.0);
{chr(10).join(rj)}
    tl.fromTo("#r1 .lb", {{ color: "#5A5650" }}, {{ color: "#D7263D", duration: 0.12, yoyo: true, repeat: 5, ease: "steps(1)" }}, {r(S['C'] + 0.6)});
    tl.to("#cb", {{ opacity: 0, scale: 0.94, duration: 0.18, ease: "power2.in" }}, {T_HIDE});
    tl.to("#cb", {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(1.8)" }}, {r(T_FRZ - 0.05)});
    tl.fromTo("#stamp", {{ opacity: 0, scale: 2.2, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -5, duration: 0.14, ease: "power4.in" }}, {r(T_STAMP - 0.14)});
    tl.to("#hd, .row", {{ opacity: 0.35, duration: 0.1 }}, {T_STAMP});
    tl.to("#cb", {{ y: 6, duration: 0.05, yoyo: true, repeat: 3, ease: "none" }}, {T_STAMP});
    tl.to("#cb, #stamp", {{ opacity: 0, rotationX: 70, duration: 0.3, ease: "power2.in" }}, {r(TOTAL - 0.35)});
""", z=7)

# ================================================================== 3. FAST-FORWARD chip on the montage (y 418-470, left)
add("ff", S["D2"], E_["D2"], """
    #ffc { position: absolute; left: 132px; top: 424px; display: inline-flex; align-items: center; gap: 10px; padding: 6px 16px; border-radius: 8px;
           background: var(--dk); color: var(--pp); font-size: 30px; box-shadow: 0 6px 14px rgba(0,0,0,0.35); }
    #ffc i { font-style: normal; color: #FFD34D; }
""", """
    <div id="ffc" class="cr"><i>&#9654;&#9654;</i>2&times; laju</div>
""", """
    tl.fromTo("#ffc", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.18, ease: "power3.out" }, 0.05);
    tl.to("#ffc i", { opacity: 0.25, duration: 0.2, yoyo: true, repeat: 5, ease: "steps(1)" }, 0.3);
    tl.to("#ffc", { opacity: 0, duration: 0.12 }, 2.45);
""", z=7)

# ================================================================== SFX (Sonniss GDC premium + house set)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("pslide", 0.0, 0.22),
        ("pturn", S["B1"], 0.18), ("write1", T_SAKIT_B, 0.32),
        ("pturn", S["C"], 0.18),
        ("pturn", S["D1"], 0.18), ("write2", film("D1", 1.62), 0.3),
        ("whoosh_a", S["D2"], 0.18),
        ("pslide", T_FRZ, 0.22), ("thud", T_STAMP, 0.55),
        ("pturn", r(TOTAL - 0.32), 0.2)]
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
TRK = {c: json.load(open(os.path.join(HERE, f"track_{c}.json"))) for c in {s["clip"] for s in SEG.values()}}


def head_c(clip, src):
    tr = TRK[clip]
    k = min(range(len(tr)), key=lambda i: abs(tr[i]["t"] - src))
    bs = [h["box"] for h in tr[k]["heads"] if h["box"][2] - h["box"][0] > 120] or [[440, 600, 640, 900]]
    b = max(bs, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
    return int((b[0] + b[2]) / 2), int((b[1] + b[3]) / 2)


vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    voice = k != "D2"
    ox, oy = head_c(s["clip"], s["src"] + s["dur"] / 2)
    rate = f' data-playback-rate="{s["rate"]}"' if s["rate"] != 1 else ""
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"{rate}
               data-track-index="0" data-has-audio="{'true' if voice else 'false'}" data-volume="{1 if voice else 0}" data-audio-group="voice"{'' if voice else ' muted'} playsinline></video>
      </div>''')
    if i == 0:
        js.append(f'tl.fromTo("#w0", {{ scale: 1.0 }}, {{ scale: 1.04, duration: {s["dur"]}, ease: "none" }}, 0);')
    else:
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.07 }}, {{ scale: 1.0, duration: 0.2, ease: "power2.out" }}, {s["start"]});')
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.0 }}, {{ scale: 1.03, duration: {r(s["dur"] - 0.2)}, ease: "none", immediateRender: false }}, {r(s["start"] + 0.2)});')
fx, fy = head_c("WA0027", 3.1)
vids.append(f'''      <div id="wf" class="vw" style="transform-origin: {fx}px {fy}px;">
        <img id="frz" class="clip" src="assets/freeze27.jpg" alt="" data-start="{T_FRZ}" data-duration="{FREEZE}" data-track-index="1">
      </div>''')
js.append(f'tl.fromTo("#wf", {{ scale: 1.0 }}, {{ scale: 1.08, duration: {r(T_STAMP - T_FRZ)}, ease: "power2.inOut" }}, {T_FRZ});')
js.append(f'tl.fromTo("#wf", {{ x: 0 }}, {{ x: 10, duration: 0.04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }}, {T_STAMP});')

QUIET, UP = 0.12, 0.42
pts = [{"t": 0, "v": QUIET}, {"t": r(S["D2"] - 0.1), "v": QUIET}, {"t": r(S["D2"] + 0.15), "v": UP},
       {"t": r(T_FRZ - 0.1), "v": UP}, {"t": r(T_FRZ + 0.1), "v": 0.3}, {"t": r(TOTAL - 0.4), "v": 0.3}, {"t": r(TOTAL - 0.02), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{TOTAL}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/Daily_Beetle.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="1.0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #1B1A17; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video, .vw img {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid #8B5A2B; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 10; font: 700 44px CR, monospace; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("segs", [(k, SEG[k]["start"], SEG[k]["dur"]) for k in ORDER], "freeze", T_FRZ, "stamp", T_STAMP)

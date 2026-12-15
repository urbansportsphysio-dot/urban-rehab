"""HyperFrames project generator: skit "POV: Bagitahu pesakit senaman ni 'functional'" (Urban Sports & Rehab).

Source: Drive folder 1mf9iakgvq-dsHfkGX4VWwSLxmszL_j_X.
- WA0079 (720x1280 rotated, 8.0 s): a patient mops the floor around cones (the "agility drill").
- WA0080 (720x1280, 15.9 s): filmed into a wall mirror. One patient steps up onto an aerobic step and wipes the
  mirror high with two cloths (the "step-up + overhead reach"). The second figure is her reflection, not a coach.
- WA0081: reference reel (Instagram screen recording, "POV: Telling my client these exercises are functional", a
  client mopping and wiping in a clinic).

Transcript: no clip has real speech. Whisper's "Terima kasih (kerana menonton)" is invented on room tone (-37 LUFS),
so the clip audio is muted and the video runs on music + SFX.

Edit (14.5 s): S1 WA0079 0.0-6.0 at 1.25x, S2 WA0080 2.6-11.0 at 1.25x (two step-ups, overhead mirror wipes), then a
3.0 s end card.

Look (new): "Resit Senaman", a thermal receipt that prints a line for each "exercise":
MOP SLALOM 3 SET, STEP-UP 12 REP, OVERHEAD 2 KAIN, LAP CERMIN BERKILAT, then TOTAL: KLINIK BERSIH! and a
FUNCTIONAL stamp (cash-register ding). The end card turns the joke into the real point: functional exercise copies
daily movement.
Palette: paper #FBF8F1, ink #1B1B1B, receipt red #D7263D, mint #2EC4B6, highlight yellow #FFE45C.
Fonts (not used before): Space Mono (receipt), Bricolage Grotesque (titles).

Faces (track_WA00xx.json, HeadSeg on tiles):
- S1: head x 510-896, y 320-625. The hook goes on the left (x 120-490), the receipt in the lower left
  (x 120-510, y 900-1150).
- S2: her face in the mirror x 620-880, y 283-765. Her own hijab (back to the camera) is at x 130-525,
  y 585-880, and her cheek edge shows. At the cut the receipt jumps (fade out/in) to the top left (x 120-510, y 292-542), above both heads. A pink foam
  roller (x 180-270, y 870-1110) reads as skin, so nothing sits there.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920


def r(x):
    return round(x, 3)


EDIT = [("S1", "WA0079", 0.0, 6.0, 1.25), ("S2", "WA0080", 2.6, 11.0, 1.25)]
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b, rate in EDIT:
    d = (b - a) / rate
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(d), rate=rate); t += d; ORDER.append(k)
T_END = r(t)
END_DUR = 3.0
TOTAL = r(T_END + END_DUR)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}


def film(k, src):
    s = SEG[k]
    return r(s["start"] + (src - s["src"]) / s["rate"])


T_REC = 1.2                              # receipt appears
LINES = [  # (left, right, film time)
    ("MOP SLALOM", "3 SET", 1.8),
    ("STEP-UP", "12 REP", film("S2", 3.40)),
    ("OVERHEAD", "2 KAIN", film("S2", 4.40)),
    ("LAP CERMIN", "BERKILAT", film("S2", 8.30)),
]
T_TOTAL = film("S2", 9.10)
T_STAMP = film("S2", 9.60)
T_WIPES = [film("S2", 3.90), film("S2", 8.70)]

ROOT_CSS = "--pp: #FBF8F1; --ik: #1B1B1B; --rd: #D7263D; --mt: #2EC4B6; --yl: #FFE45C;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("SM", "space-mono", (400, 700)), ("BG", "bricolage-grotesque", (700, 800))) for w in ws)
BASE_CSS = """
    .sm { font-family: 'SM', monospace; }
    .bg { font-family: 'BG', sans-serif; }
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} color: var(--ik); }}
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


def add(name, a, b, css, body, js, z=6):
    SC.append((name, r(a), r(b - a), z))
    p = os.path.join(PROJ, "compositions", f"{name}.html"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(scene(name, r(b - a), css, body, js))


# ================================================================== 1. HOOK (left column, S1)
add("hook", 0, E_["S1"], """
    #hk { position: absolute; left: 120px; top: 300px; width: 372px; }
    #hk .pv { display: inline-block; padding: 6px 18px 8px; border-radius: 12px; background: var(--rd); color: #fff; font: 800 40px/1 'BG'; transform: rotate(-3deg); }
    #hk .tx { margin-top: 12px; display: inline-block; padding: 14px 22px 18px; border-radius: 20px; background: rgba(27,27,27,0.9); font: 800 52px/1.04 'BG';
              color: #fff; letter-spacing: -0.01em; box-shadow: 0 12px 28px rgba(0,0,0,0.35); }
    #hk .hl { display: inline-block; margin-top: -10px; margin-left: 18px; padding: 4px 14px 8px; border-radius: 10px; background: var(--yl); color: var(--ik);
              font: 800 46px/1.05 'BG'; text-shadow: none; transform: rotate(-2deg); white-space: nowrap; }
""", """
    <div id="hk"><span class="pv">POV:</span>
      <div class="tx" id="ht">Bagitahu<br>pesakit,<br>senaman ni</div>
      <span class="hl" id="hh">&ldquo;functional&rdquo;</span></div>
""", f"""
    tl.fromTo("#hk .pv", {{ opacity: 0, scale: 1.8 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.5)" }}, 0.0);
    tl.fromTo("#ht", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, 0.1);
    tl.fromTo("#hh", {{ opacity: 0, scale: 0.4, rotation: -12 }}, {{ opacity: 1, scale: 1, rotation: -2, duration: 0.3, ease: "back.out(2.6)" }}, 0.45);
    tl.to("#hh", {{ scale: 1.06, duration: 0.2, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 2.0);
    tl.to("#hk", {{ opacity: 0, duration: 0.15 }}, {r(E_['S1'] - 0.15)});
""", z=8)

# ================================================================== 2. RECEIPT (left, y 800-1240, S1+S2)
rows, rj = [], []
for i, (a, b, tt) in enumerate(LINES):
    rows.append(f'      <div class="ln" id="l{i}"><span class="a">{a}</span><span class="b">{b}</span></div>')
    rel = r(tt - T_REC)
    rj += [f'tl.fromTo("#l{i}", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.32, ease: "steps(8)" }}, {rel});',
           f'tl.fromTo("#pp", {{ x: 0 }}, {{ x: 4, duration: 0.05, yoyo: true, repeat: 3, ease: "none", immediateRender: false }}, {rel});']
rel_t, rel_s = r(T_TOTAL - T_REC), r(T_STAMP - T_REC)
RC_DY = 608   # S1: receipt in the lower left (y 900-1170); S2: top left (y 292-562), above both heads
add("receipt", T_REC, T_END, f"""
    #rc {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
    #pp {{ position: absolute; left: 120px; top: 292px; width: 390px; padding: 12px 20px 22px; background: var(--pp);
          box-shadow: 0 16px 34px rgba(0,0,0,0.45); transform-origin: 50% 0%;
          -webkit-mask: linear-gradient(#000, #000) top/100% calc(100% - 12px) no-repeat, conic-gradient(from -45deg at bottom, #0000, #000 1deg 89deg, #0000 90deg) bottom/24px 12px repeat-x; }}
    #pp .hd {{ text-align: center; font: 700 28px/1.2 'SM'; }}
    #pp .sb {{ text-align: center; font: 400 28px/1.25 'SM'; color: #555; }}
    #pp .dv {{ margin: 5px 0; border-top: 3px dashed #9A9A9A; }}
    .ln {{ display: flex; justify-content: space-between; gap: 10px; font: 700 28px/1.25 'SM'; white-space: nowrap; clip-path: inset(0 100% 0 0); }}
    .ln .b {{ color: var(--rd); }}
    #tt {{ margin-top: 4px; display: flex; justify-content: space-between; font: 700 28px/1.3 'SM'; white-space: nowrap; clip-path: inset(0 100% 0 0); }}
    #tt .b {{ padding: 0 8px; background: var(--ik); color: var(--yl); }}
    #st {{ position: absolute; left: 150px; top: 380px; padding: 6px 16px 4px; border: 6px solid var(--rd); border-radius: 12px; color: var(--rd);
          background: rgba(251,248,241,0.6); font: 800 52px/1 'BG'; letter-spacing: 0.04em; opacity: 0; }}
""", f"""
    <div id="rc" data-layout-allow-overlap><div id="pp" data-layout-allow-overlap>
      <div class="hd">RESIT SENAMAN #1225</div><div class="dv"></div>
{chr(10).join(rows)}
      <div class="dv"></div>
      <div id="tt"><span>TOTAL</span><span class="b">KLINIK BERSIH!</span></div>
    </div>
    <div id="st" data-layout-allow-overlap>FUNCTIONAL&#10003;</div></div>
""", "\n".join("    " + j for j in [
    f'tl.set("#rc", {{ y: {RC_DY} }}, 0.0);',
    'tl.fromTo("#pp", { opacity: 0, scaleY: 0.2 }, { opacity: 1, scaleY: 1, duration: 0.35, ease: "power3.out" }, 0.0);',
    f'tl.to("#rc", {{ opacity: 0, duration: 0.12 }}, {r(S["S2"] - T_REC - 0.22)});',
    f'tl.set("#rc", {{ y: 0 }}, {r(S["S2"] - T_REC - 0.08)});',
    f'tl.to("#rc", {{ opacity: 1, duration: 0.15 }}, {r(S["S2"] - T_REC + 0.02)});',
    *rj,
    f'tl.fromTo("#tt", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.32, ease: "steps(8)" }}, {rel_t});',
    f'tl.fromTo("#st", {{ opacity: 0, scale: 2.2, rotation: -4 }}, {{ opacity: 1, scale: 1, rotation: -12, duration: 0.2, ease: "power4.in" }}, {rel_s});',
    f'tl.to("#pp", {{ x: 6, duration: 0.04, yoyo: true, repeat: 3, ease: "none" }}, {r(rel_s + 0.2)});',
    f'tl.to(["#pp", "#st"], {{ opacity: 0, duration: 0.15 }}, {r(T_END - T_REC - 0.15)});',
]), z=7)

# ================================================================== 3. END CARD (blurred step frame)
add("end", T_END, TOTAL, """
    .ctr { position: absolute; left: 148px; width: 740px; text-align: center; }
    #e1 { top: 330px; }
    #e1 .pl { display: inline-block; padding: 22px 34px 26px; border-radius: 30px; background: var(--pp); color: var(--ik); box-shadow: 0 18px 40px rgba(0,0,0,0.4); }
    #e1 .a { font: 700 34px/1.2 'SM'; color: var(--rd); letter-spacing: 0.02em; }
    #e1 .b { margin-top: 8px; font: 800 64px/1.05 'BG'; }
    #e1 .b u { text-decoration: none; background: linear-gradient(transparent 58%, var(--yl) 58%); }
    #e1 .c { margin-top: 12px; font: 700 34px/1.25 'BG'; color: #444; }
    .lo { left: 120px; width: 660px; }
    #e2 { top: 790px; }
    #e2 span { display: inline-block; padding: 14px 32px 14px; border-radius: 999px; background: var(--mt); color: #06231F; font: 800 48px/1.1 'BG';
               white-space: nowrap; box-shadow: 0 12px 28px rgba(0,0,0,0.35); }
    #e3 { top: 900px; }
    #e3 span { display: inline-flex; align-items: center; gap: 12px; padding: 8px 24px 8px 10px; border-radius: 999px; background: #fff; color: var(--ik);
               font: 700 34px/1.2 'BG'; white-space: nowrap; }
    #e3 img { width: 50px; height: 50px; }
""", """
    <div class="ctr" id="e1"><div class="pl"><div class="a">FAKTA FISIO</div>
      <div class="b">Senaman fungsional<br>= <u>gerakan harian</u></div>
      <div class="c">Kami bina program ikut<br>aktiviti harian anda</div></div></div>
    <div class="ctr lo" id="e2"><span>WhatsApp 017-800 8083</span></div>
    <div class="ctr lo" id="e3"><span><img src="assets/logo_urban.png" alt="">Urban Sports &amp; Rehab Centre</span></div>
""", """
    tl.fromTo("#e1", { opacity: 0, y: 30, rotation: -2 }, { opacity: 1, y: 0, rotation: 0, duration: 0.3, ease: "back.out(1.8)" }, 0.0);
    tl.fromTo("#e2", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.6)" }, 0.15);
    tl.fromTo("#e3", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.24, ease: "back.out(2)" }, 0.24);
    tl.to("#e2 span", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 1.4);
""", z=8)

# ================================================================== SFX (Sonniss GDC premium + house set)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("whistle", 0.05, 0.3), ("print", T_REC + 0.05, 0.3)]
CUES += [("print", tt, 0.28) for _, _, tt in LINES]
CUES += [("squeak", tw, 0.3) for tw in T_WIPES]
CUES += [("swipe", S["S2"], 0.2), ("print", T_TOTAL, 0.28), ("impact", T_STAMP + 0.2, 0.25), ("register", T_STAMP + 0.25, 0.4),
         ("whoosh_a", T_END, 0.25), ("pop", T_END + 0.15, 0.25)]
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
vids, js = [], []
ORIG = {"S1": (700, 480), "S2": (700, 600)}
for i, k in enumerate(ORDER):
    s = SEG[k]; ox, oy = ORIG[k]
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}" data-playback-rate="{s['rate']}"
               data-track-index="0" data-has-audio="false" data-volume="0" muted playsinline></video>
      </div>''')
js.append(f'tl.fromTo("#w0", {{ scale: 1.0 }}, {{ scale: 1.05, duration: {SEG["S1"]["dur"]}, ease: "none" }}, 0);')
js.append(f'tl.fromTo("#w1", {{ scale: 1.06 }}, {{ scale: 1.0, duration: 0.35, ease: "power2.out" }}, {S["S2"]});')
js.append(f'tl.fromTo("#w1", {{ x: 0 }}, {{ x: 8, duration: 0.04, yoyo: true, repeat: 3, ease: "none", immediateRender: false }}, {r(T_STAMP + 0.2)});')
vids.append(f'      <img id="endbg" class="clip" src="assets/end_bg.jpg" alt="" data-start="{T_END}" data-duration="{END_DUR}" data-track-index="1">')
js.append(f'tl.fromTo("#endbg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, immediateRender: false }}, {T_END});')

MUS = 0.8
pts = [{"t": 0, "v": MUS}, {"t": r(TOTAL - 0.8), "v": MUS}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{TOTAL}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/Funky_Chunk.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0.0"
             data-volume="1" data-track-index="15" data-audio-group="music" data-fade-in="0.05"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #1B1B1B; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #endbg {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 2; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid #fff;
               box-shadow: 0 4px 12px rgba(0,0,0,0.25); }}
      #wm {{ position: absolute; left: 650px; top: 130px; z-index: 10; font: 800 48px BG, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("segs", [(k, SEG[k]["start"], SEG[k]["dur"]) for k in ORDER])
print("lines", [l[2] for l in LINES], "total", T_TOTAL, "stamp", T_STAMP, "wipes", T_WIPES, "end", T_END)

"""HyperFrames project generator: meme skit "Bila jadi villain tapi mobiliti pinggul teruk" (Malay).

Reference: client's reel (VID-20261208-WA0025, "When you're a villain but have poor hip mobility": dramatic villain
monologue "well well well... it appears... but you fell right into my trap" while struggling to cross one leg).
Our footage (WA0027) has no speech, so the villain monologue is on-screen text in Malay, with a dark trailer bed and SFX.
Look ("villain movie"): black / blood red #C8102E / bone #EFE6D2, League Gothic + Oswald, cinema subtitles,
letterbox bars on the punchline, a red "MOBILITI PINGGUL" HUD meter that fails then succeeds.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
SEGS = [(0.00, 0.70), (2.70, 9.50), (13.00, 3.80)]     # (media in, duration) on WA0027
STARTS, t = [], 0.0
for _, d in SEGS:
    STARTS.append(round(t, 3)); t += d
BODY = round(t, 3)          # 14.0
END = 3.8
TOTAL = round(BODY + END, 3)


def A(src):  # film time of a WA0027 source time
    for (m0, d), st in zip(SEGS, STARTS):
        if m0 <= src <= m0 + d:
            return round(st + src - m0, 3)
    raise ValueError(src)


T_SPIN, T_FACE, T_TRY, T_HAND, T_LIFT, T_CROSS, T_POSE = A(2.95), A(3.95), A(5.0), A(6.6), A(8.4), A(9.9), STARTS[2]
# head (MediaPipe, 1080x1920 proxy): y 570..981 the whole clip -> text bands: top 300..560, bottom 1020..1248
LINES = [  # villain monologue (cinema subtitles), with the reference's beats
    ("Wah, wah, wah...", T_SPIN - 0.1, T_FACE + 0.55, "calm"),
    ("Nampaknya...", T_TRY - 0.15, T_HAND - 0.1, "calm"),
    ("...nampaknya...", T_HAND + 0.15, T_LIFT + 0.6, "strain"),
    ("Kau dah masuk", T_POSE + 0.35, BODY, "trap"),
]
ROOT_CSS = "--ink: #0B0B0D; --red: #C8102E; --bone: #EFE6D2; --ash: rgba(239,230,210,0.7);"


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'Oswald', sans-serif; color: var(--bone); }}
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


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)


# ================================================================== TITLE (meme caption, whole body) + HUD meter
title = scene("title", BODY, """
    #tt { position: absolute; left: 120px; top: 300px; width: 760px; }
    #tt-tag { display: inline-block; padding: 6px 16px; background: var(--red); color: var(--bone); font-size: 30px; font-weight: 700; letter-spacing: 0.18em; }
    #tt-l1 { margin-top: 10px; font-family: 'League Gothic', sans-serif; font-size: 80px; line-height: 0.95; letter-spacing: 0.01em; color: var(--bone);
             text-shadow: 0 6px 22px rgba(0,0,0,0.85); }
    #tt-l1 b { color: var(--bone); background: var(--red); padding: 0 10px; font-weight: 400; }
    #hud { position: absolute; left: 120px; top: 528px; width: 560px; height: 56px; opacity: 0; }
    #hud-lab { position: absolute; left: 0; top: -2px; font-size: 28px; font-weight: 700; letter-spacing: 0.14em; color: var(--bone);
               text-shadow: 0 2px 8px rgba(0,0,0,0.9); }
    #hud-bar { position: absolute; left: 0; top: 40px; width: 420px; height: 16px; border: 3px solid var(--bone); background: rgba(11,11,13,0.6); }
    #hud-fill { position: absolute; left: 3px; top: 43px; width: 414px; height: 10px; background: var(--red); transform-origin: 0 50%; }
    #hud-pct { position: absolute; left: 436px; top: 26px; white-space: nowrap; padding: 0 10px; background: var(--red); font-size: 40px; font-weight: 700; color: var(--bone); text-shadow: 0 2px 8px rgba(0,0,0,0.9); }
    #hud-ok { position: absolute; left: 436px; top: 26px; white-space: nowrap; padding: 0 10px; background: #0B0B0D; font-size: 40px; font-weight: 700; color: var(--bone); opacity: 0; text-shadow: 0 2px 8px rgba(0,0,0,0.9); }
""", """
    <div id="tt"><div id="tt-tag">EPISOD VILLAIN</div>
      <div id="tt-l1">BILA JADI VILLAIN TAPI<br><b>MOBILITI PINGGUL</b> TERUK</div></div>
    <div id="hud"><div id="hud-lab">MOBILITI PINGGUL</div><div id="hud-bar"></div><div id="hud-fill"></div>
      <div id="hud-pct">12%</div><div id="hud-ok">100% ✓</div></div>
""", f"""
    tl.fromTo("#tt-tag", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, 0.0);
    tl.fromTo("#tt-l1", {{ opacity: 0, y: 18, scale: 1.08 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.6, ease: "power3.out", transformOrigin: "0% 50%" }}, 0.05);
    tl.fromTo("#hud", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {round(T_TRY + 0.2, 3)});
    tl.fromTo("#hud-fill", {{ scaleX: 0.02 }}, {{ scaleX: 0.12, duration: 1.2, ease: "steps(6)" }}, {round(T_TRY + 0.3, 3)});
    tl.to("#hud-pct", {{ opacity: 0.25, duration: 0.12, yoyo: true, repeat: 9, ease: "none" }}, {round(T_TRY + 0.5, 3)});
    tl.to("#hud-fill", {{ scaleX: 0.06, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {round(T_HAND, 3)});
    tl.to("#hud-fill", {{ scaleX: 1, duration: {round(T_CROSS - T_LIFT, 2)}, ease: "power2.in" }}, {round(T_LIFT, 3)});
    tl.to("#hud-fill", {{ backgroundColor: "#EFE6D2", duration: 0.1 }}, {round(T_CROSS, 3)});
    tl.to("#hud-pct", {{ opacity: 0, duration: 0.05 }}, {round(T_CROSS, 3)});
    tl.fromTo("#hud-ok", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.5)" }}, {round(T_CROSS, 3)});
    tl.to("#hud", {{ opacity: 0, duration: 0.25 }}, {round(T_POSE - 0.3, 3)});
""")

# ================================================================== MONOLOGUE (cinema subtitles)
sub_html, sub_js = [], []
for k, (txt, a, b, mood) in enumerate(LINES):
    if mood == "trap":
        sub_html.append(f'    <div id="sb{k}" class="sb trap">{txt}<br><span id="sb-trap">PERANGKAP AKU.</span></div>')
    else:
        sub_html.append(f'    <div id="sb{k}" class="sb {mood}">{txt}</div>')
    sub_js.append(f'tl.fromTo("#sb{k}", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out" }}, {round(a, 3)});')
    if mood == "strain":
        sub_js.append(f'tl.to("#sb{k}", {{ x: 6, duration: 0.05, yoyo: true, repeat: 13, ease: "none" }}, {round(a + 0.25, 3)});')
    if mood == "trap":
        sub_js.append(f'tl.fromTo("#sb-trap", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.out" }}, {round(a + 0.9, 3)});')
    if b < BODY:
        sub_js.append(f'tl.to("#sb{k}", {{ opacity: 0, duration: 0.15 }}, {round(b - 0.15, 3)});')
        sub_js.append(f'tl.set("#sb{k}", {{ opacity: 0, visibility: "hidden" }}, {round(b, 3)});')
subs = scene("subs", BODY, """
    .sb { position: absolute; left: 120px; width: 660px; bottom: 690px; text-align: center; opacity: 0; font-size: 56px; font-weight: 600;
          font-style: italic; letter-spacing: 0.02em; color: var(--bone); text-shadow: 0 3px 0 rgba(0,0,0,0.9), 0 0 18px rgba(0,0,0,0.85); }
    .sb.strain { color: #FFD7DC; }
    .sb.trap { font-style: normal; font-weight: 700; font-size: 52px; line-height: 1.05; }
    #sb-trap { display: inline-block; font-family: 'League Gothic', sans-serif; font-size: 118px; font-weight: 400; letter-spacing: 0.02em; color: var(--red);
               -webkit-text-stroke: 4px #000; paint-order: stroke fill; text-shadow: 0 4px 0 #000, 0 0 30px rgba(0,0,0,0.6); }
""", "\n".join(sub_html), "\n".join("    " + j for j in sub_js))

# ================================================================== FX layer: red flash on the spin, letterbox on the punchline
fx = scene("fx", BODY, """
    #flash { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: #C8102E; opacity: 0; mix-blend-mode: multiply; }
    #barT, #barB { position: absolute; left: 0; width: 1080px; height: 220px; background: #000; }
    #barT { top: 0; } #barB { top: 1700px; }
""", """
    <div id="flash"></div><div id="barT"></div><div id="barB"></div>
""", f"""
    tl.fromTo("#flash", {{ opacity: 0 }}, {{ opacity: 0.55, duration: 0.06 }}, {round(T_FACE - 0.05, 3)});
    tl.to("#flash", {{ opacity: 0, duration: 0.45, ease: "power2.out" }}, {round(T_FACE + 0.02, 3)});
    tl.fromTo("#barT", {{ yPercent: -100 }}, {{ yPercent: 0, duration: 0.5, ease: "power3.out" }}, {round(T_POSE, 3)});
    tl.fromTo("#barB", {{ yPercent: 100 }}, {{ yPercent: 0, duration: 0.5, ease: "power3.out" }}, {round(T_POSE, 3)});
""")

# ================================================================== END CARD
endcard = scene("endcard", END, """
    #ec-bg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: radial-gradient(circle at 48% 32%, #3A0910, #0B0B0D 62%); }
    #ec-k { position: absolute; left: 120px; top: 330px; width: 660px; font-size: 30px; font-weight: 700; letter-spacing: 0.2em; color: var(--red); }
    #ec-l { position: absolute; left: 120px; top: 380px; width: 680px; font-family: 'League Gothic', sans-serif; font-size: 120px; line-height: 0.92; color: var(--bone); }
    #ec-l b { color: var(--red); font-weight: 400; }
    #ec-s { position: absolute; left: 120px; top: 640px; width: 640px; font-size: 36px; font-weight: 500; line-height: 1.25; color: var(--ash); }
    #ec-brand { position: absolute; left: 120px; top: 780px; display: flex; align-items: center; gap: 20px; }
    #ec-brand img { width: 104px; height: 99px; border-radius: 20px; }
    #ec-brand span { font-size: 36px; font-weight: 700; line-height: 1.1; }
    #ec-wa { position: absolute; left: 120px; top: 930px; width: 640px; height: 100px; border: 3px solid var(--bone); display: flex; align-items: center;
             justify-content: center; gap: 14px; font-size: 40px; font-weight: 700; letter-spacing: 0.04em; }
    #ec-wa b { color: var(--red); }
    #ec-loc { position: absolute; left: 120px; top: 1060px; width: 640px; text-align: center; font-size: 28px; font-weight: 500; color: var(--ash); letter-spacing: 0.08em; }
""", """
    <div id="ec-bg"></div>
    <div id="ec-k">PLOT TWIST</div>
    <div id="ec-l">VILLAIN PUN<br>PERLU <b>FISIO.</b></div>
    <div id="ec-s">Pinggul keras? Kami bantu baiki mobiliti anda.</div>
    <div id="ec-brand"><img src="assets/logo_urban.png" alt=""><span>Urban Sports &amp;<br>Rehab Centre</span></div>
    <div id="ec-wa"><b>WhatsApp</b> 017-800 8083</div>
    <div id="ec-loc">TAMAN MOUNT AUSTIN, JOHOR BAHRU</div>
""", """
    tl.fromTo("#ec-bg", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0);
    tl.fromTo("#ec-k", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.2);
    tl.fromTo("#ec-l", { opacity: 0, scale: 1.25 }, { opacity: 1, scale: 1, duration: 0.35, ease: "power4.out", transformOrigin: "0% 50%" }, 0.3);
    tl.fromTo("#ec-s", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.75);
    tl.fromTo("#ec-brand", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 0.95);
    tl.fromTo("#ec-wa", { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, 1.15);
    tl.fromTo("#ec-loc", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 1.35);
""")

for name, txt in [("title", title), ("subs", subs), ("fx", fx), ("endcard", endcard)]:
    write(os.path.join(PROJ, "compositions", f"{name}.html"), txt)

# ================================================================== SFX
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("hf_impact-bass-1", 0.02, 0.45), ("thunder", 0.05, 0.30),
        ("hf_whoosh-cinematic", T_FACE - 0.05, 0.40), ("squeak", T_SPIN + 0.25, 0.50), ("sting", T_FACE, 0.55),
        ("tick", T_TRY + 0.3, 0.30), ("tick", T_TRY + 0.5, 0.30), ("tick", T_TRY + 0.7, 0.30),
        ("strain", T_HAND + 0.2, 0.45), ("squeak", T_HAND + 0.9, 0.45), ("strain", T_LIFT - 0.1, 0.40),
        ("hf_glitch-3", T_HAND + 0.4, 0.20),
        ("pop", T_CROSS, 0.45), ("hf_impact-bass-2", T_POSE + 1.25, 0.50), ("thunder", T_POSE + 1.3, 0.45),
        ("whoosh1", BODY, 0.45), ("hf_impact-bass-1", BODY + 0.33, 0.35)]
sfx_tags, lanes_end = [], []
for n, (f, t_pic, vol) in enumerate(CUES):
    start = round(max(0.0, t_pic + 1 / FPS - info[f]["peak"]), 3)
    dur = round(min(info[f]["dur"], TOTAL - start), 3)
    lane = next((i for i, e in enumerate(lanes_end) if e <= start), None)
    if lane is None:
        lanes_end.append(0); lane = len(lanes_end) - 1
    lanes_end[lane] = start + dur
    sfx_tags.append(f'      <audio id="sfx{n:02d}" class="clip" src="assets/sfx/{f}.wav" data-start="{start}" data-duration="{dur}" data-volume="{vol}" '
                    f'data-track-index="{20 + lane}" data-audio-group="sfx"></audio>')

# ================================================================== ROOT
vids, js = [], []
for i, (m0, d) in enumerate(SEGS):
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: 640px 780px;">
        <video id="v{i}" class="clip" src="assets/footage/WA0027.mp4" data-start="{STARTS[i]}" data-duration="{d}" data-media-start="{m0}"
               data-track-index="0" muted playsinline></video>
      </div>''')
js.append(f'tl.fromTo("#w0", {{ scale: 1.06 }}, {{ scale: 1.0, duration: {SEGS[0][1]}, ease: "none" }}, 0);')
js.append(f'tl.fromTo("#w1", {{ scale: 1.0 }}, {{ scale: 1.1, duration: 0.18, ease: "power4.out" }}, {T_FACE});')        # villain reveal punch-in
js.append(f'tl.to("#w1", {{ scale: 1.0, duration: 0.6, ease: "power2.inOut" }}, {round(T_FACE + 0.7, 3)});')
js.append(f'tl.to("#w1", {{ x: 7, duration: 0.05, yoyo: true, repeat: 11, ease: "none" }}, {round(T_HAND + 0.2, 3)});')  # strain shake
js.append(f'tl.fromTo("#w2", {{ scale: 1.0 }}, {{ scale: 1.12, duration: {SEGS[2][1]}, ease: "power1.inOut" }}, {T_POSE});')  # slow villain push-in

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.55}, {"t": round(T_POSE + 1.1, 2), "v": 0.55}, {"t": round(T_POSE + 1.22, 2), "v": 0.0},
    {"t": round(BODY, 2), "v": 0.0}, {"t": round(BODY + 0.3, 2), "v": 0.6}, {"t": round(TOTAL - 0.9, 2), "v": 0.6}, {"t": round(TOTAL - 0.05, 2), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{tr}" data-track-kind="{kind}" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for n, s, d, tr, kind, z in [("fx", 0, BODY, 2, "graphics", 3), ("title", 0, BODY, 3, "graphics", 4), ("subs", 0, BODY, 5, "captions", 5),
                                      ("endcard", BODY, END, 2, "graphics", 6)]]
OVER = "" if CLEAN else f"""      <div id="shade"></div>
      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="4">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/dark_moment.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0.9"
             data-volume="1" data-track-index="10" data-audio-group="music" data-fade-in="0.2"
             data-automation="{json.dumps(mus_auto).replace('"', '&quot;')}"></audio>
{chr(10).join(sfx_tags)}"""
if PREVIEW and not CLEAN:
    OVER += f'\n      <div id="wm" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="6" data-layout-ignore>PREVIEW</div>'

index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0B0B0D; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #shade {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 2; pointer-events: none;
               background: linear-gradient(180deg, rgba(0,0,0,0.72) 0%, rgba(0,0,0,0.6) 25%, rgba(0,0,0,0.0) 33%, rgba(0,0,0,0.0) 50%, rgba(0,0,0,0.55) 57%, rgba(0,0,0,0.0) 68%); }}
      #logo {{ position: absolute; left: 120px; top: 228px; width: 64px; height: 61px; z-index: 7; border-radius: 14px; }}
      #wm {{ position: absolute; left: 560px; top: 1640px; z-index: 9; font: 700 44px Oswald, sans-serif; color: rgba(255,255,255,0.45); letter-spacing: 0.2em; }}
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
write(os.path.join(PROJ, "index_clean.html" if CLEAN else "index.html"), index)
print("wrote project:", TOTAL, "s; beats", dict(spin=T_SPIN, face=T_FACE, tryy=T_TRY, hand=T_HAND, lift=T_LIFT, cross=T_CROSS, pose=T_POSE))

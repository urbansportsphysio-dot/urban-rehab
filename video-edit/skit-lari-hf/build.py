"""HyperFrames project generator: skit "Tak siap, tak boleh balik" (Urban Sports & Rehab Centre).

Follows the client's reference reel (Movewell "Muscle Release: Ga tuntas, ga pulang"): a patient keeps escaping mid-treatment
and the physio keeps pulling him back, each escape further away (table -> table edge -> floor -> glass door -> motorbike),
with a fixed two-line title on top. No dialogue in the takes (Whisper only hallucinated), so all text is on-screen BM.

Hook: a 1.2 s flash-forward of the motorbike scene, freeze, VHS rewind "5 MINIT SEBELUM", then the escapes in order.

Look (new, unlike every earlier video): "CCTV escape footage". REC dot, running time code and CAM 0x labels in VT323,
yellow/black caution-tape chips "PERCUBAAN LARI #n" and a red rubber-stamp GAGAL on each pull-back; title in Bowlby One.

Faces: every element sits outside the segment's union head box (heads.json); safe zone y 240-1248, x 120-960 above
y 840 and x 120-780 below it (HyperFrames TikTok/Reels/Shorts clear areas), centre x 518.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, re, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920
CX = 518


def r(x):
    return round(x, 3)


EDL = json.load(open(os.path.join(HERE, "edl.json")))
HEADS = json.load(open(os.path.join(HERE, "heads.json")))
FREEZE = 0.9                                  # freeze-frame + rewind after the teaser
SEG, t = [], 0.0
for i, s in enumerate(EDL):
    SEG.append(dict(clip=s["clip"], src=s["in"], out=s["out"], start=r(t), dur=r(s["out"] - s["in"]))); t += s["out"] - s["in"]
    if i == 0:
        T_FRZ = r(t); t += FREEZE
BODY = r(t)
END = 3.4
TOTAL = r(BODY + END)
T1 = SEG[1]["start"]

ROOT_CSS = "--ink: #0A0A0A; --tape: #FFD60A; --rec: #FF3B30; --white: #FFFFFF; --mute: #C9CED6;"
FONT_FACE = ("@font-face { font-family: 'VT'; src: url('assets/fonts/vt323-latin-400-normal.woff2') format('woff2'); font-display: block; }"
             " @font-face { font-family: 'Bowlby'; src: url('assets/fonts/bowlby-one-latin-400-normal.woff2') format('woff2'); font-display: block; }"
             " @font-face { font-family: 'SG'; src: url('assets/fonts/space-grotesk-latin-700-normal.woff2') format('woff2'); font-weight: 700; font-display: block; }")
TAPE = "repeating-linear-gradient(-45deg, #FFD60A 0 22px, #0A0A0A 22px 44px)"
BASE_CSS = f"""
    .ctr {{ position: absolute; left: {CX - 400}px; width: 800px; text-align: center; }}
    .vt {{ font-family: 'VT', monospace; }}
    .bw {{ font-family: 'Bowlby', sans-serif; }}
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'SG', sans-serif; color: var(--white); }}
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
FX_ONLY = ("rewind",)


def add(name, a, b, css, body, js, z=5):
    SC.append((name, r(a), r(b - a), z))
    p = os.path.join(PROJ, "compositions", f"{name}.html"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(scene(name, r(b - a), css, body, js))
    if name in FX_ONLY:
        hide = "\n    .vt, .bw, .txt { visibility: hidden !important; }"
        open(p.replace(".html", "_fx.html"), "w").write(scene(name, r(b - a), css + hide, body, js))


# ================================================================== 1. CCTV HUD (REC, time code, CAM label) for the whole body
CAMS = ["CAM 05 · PARKING", "CAM 01 · RAWATAN", "CAM 02 · RAWATAN", "CAM 03 · LANTAI GYM", "CAM 04 · PINTU KELUAR", "CAM 05 · PARKING"]
CLOCK0 = [14 * 3600 + 37 * 60 + 52, 14 * 3600 + 32 * 60 + 7, 14 * 3600 + 33 * 60 + 41, 14 * 3600 + 35 * 60 + 2, 14 * 3600 + 36 * 60 + 18,
          14 * 3600 + 37 * 60 + 50]


def hms(x):
    return f"{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}"


hud_js = []
for i, s in enumerate(SEG):
    hud_js.append(f'    tl.set("#cam", {{ textContent: "{CAMS[i]}" }}, {s["start"]});')
    hud_js.append(f'    tl.fromTo("#cam", {{ opacity: 0.2 }}, {{ opacity: 1, duration: 0.08, repeat: 2, yoyo: true }}, {s["start"]});')
    n = int(s["dur"]) + 1
    for k in range(n):
        hud_js.append(f'    tl.set("#tc", {{ textContent: "{hms(CLOCK0[i] + k)}" }}, {r(s["start"] + k)});')
hud_js.append(f'    tl.set("#cam", {{ textContent: "◼ REWIND" }}, {T_FRZ});')
hud_js.append(f'    tl.to("#dot", {{ opacity: 0.15, duration: 0.5, repeat: {int(BODY / 1.0)}, yoyo: true, ease: "steps(1)" }}, 0);')
add("hud", 0, BODY, """
    #bar { position: absolute; left: 196px; top: 292px; width: 660px; display: flex; align-items: center; gap: 14px; }
    #rec { display: flex; align-items: center; gap: 10px; padding: 2px 14px 0; background: rgba(10,10,10,0.72); font: 44px 'VT', monospace; color: var(--white); }
    #dot { width: 20px; height: 20px; border-radius: 50%; background: var(--rec); box-shadow: 0 0 12px var(--rec); }
    #cam { margin-left: auto; padding: 2px 14px 0; background: rgba(10,10,10,0.72); font: 40px 'VT', monospace; color: var(--tape); letter-spacing: 0.02em; }
    .cb { position: absolute; width: 46px; height: 46px; border: 0 solid rgba(255,255,255,0.85); }
""", """
    <div id="bar"><div id="rec"><i id="dot"></i>REC <span id="tc">14:37:52</span></div><div id="cam">CAM 05</div></div>
    <i class="cb" style="left: 124px; top: 1192px; border-left-width: 5px; border-bottom-width: 5px;"></i>
    <i class="cb" style="left: 730px; top: 1192px; border-right-width: 5px; border-bottom-width: 5px;"></i>
""", "\n".join(hud_js), z=6)

# ================================================================== 2. TITLE (fixed two-line title like the reference) from the rewind on
add("title", T1 - 0.1, BODY, """
    #t1 { position: absolute; left: 0; right: 0; top: 0; padding: 2px 0 0; background: var(--ink); color: var(--white); font: 700 28px 'SG', sans-serif; line-height: 34px; }
    #t2 { position: relative; display: inline-block; padding: 38px 26px 6px; background: var(--white); color: var(--ink); font: 44px 'Bowlby', sans-serif;
          line-height: 1.05; box-shadow: 8px 8px 0 var(--tape); opacity: 0; transform: rotate(-1.5deg); }
""", """
    <div class="ctr" style="top: 344px;"><div id="t2"><span id="t1">Muscle release di Urban:</span>&ldquo;Tak siap,<br>tak boleh balik&rdquo;</div></div>
""", """
    tl.fromTo("#t2", { opacity: 0, scale: 1.5, rotation: -6 }, { opacity: 1, scale: 1, rotation: -1.5, duration: 0.3, ease: "back.out(2.2)" }, 0.22);
""", z=7)

# ================================================================== 3. TEASER text + freeze/rewind (0 -> T1)
add("teaser", 0, T1, """
    #q1 { display: inline-block; padding: 8px 26px 12px; background: var(--ink); font: 64px 'Bowlby', sans-serif; line-height: 1.02; opacity: 0; }
    #q1 b { color: var(--tape); font-weight: 400; }
    #fz { display: inline-block; padding: 4px 22px 0; background: var(--white); color: var(--ink); font: 56px 'VT', monospace; opacity: 0; }
""", """
    <div class="ctr" style="top: 336px;"><div id="q1">DAH NAIK MOTOR<br><b>PUN KENA TARIK?!</b></div></div>
    <div class="ctr" style="top: 560px;"><div id="fz">&#9664;&#9664; 5 MINIT SEBELUM...</div></div>
""", f"""
    tl.fromTo("#q1", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.4)" }}, 0.08);
    tl.to("#q1", {{ x: 8, duration: 0.04, yoyo: true, repeat: 5 }}, {r(T_FRZ)});
    tl.to("#q1", {{ opacity: 0, duration: 0.12 }}, {r(T_FRZ + 0.3)});
    tl.fromTo("#fz", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.08 }}, {r(T_FRZ + 0.1)});
    tl.to("#fz", {{ opacity: 0, duration: 0.08 }}, {r(T1 - 0.08)});
""", z=8)

# full-frame VHS rewind lines over the freeze (kept in the clean audit render)
add("rewind", T_FRZ, T1 + 0.1, """
    .ln { position: absolute; left: 0; right: 0; height: 14px; background: rgba(255,255,255,0.55); opacity: 0; }
    #tint { position: absolute; inset: 0; background: rgba(20,30,60,0.35); opacity: 0; }
""", '    <div id="tint"></div>' + "".join(f'<div class="ln" id="l{k}" style="top: {200 + 330 * k}px;"></div>' for k in range(5)),
    f"""
    tl.fromTo("#tint", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.06 }}, 0.18);
    tl.to("#tint", {{ opacity: 0, duration: 0.1 }}, {r(FREEZE)});
""" + "\n".join(f'    tl.fromTo("#l{k}", {{ opacity: 1, y: 0 }}, {{ opacity: 1, y: -340, duration: 0.18, repeat: 2, ease: "none", immediateRender: false }}, {r(0.2 + 0.03 * k)});\n'
                f'    tl.set("#l{k}", {{ opacity: 0 }}, {r(0.2 + 0.03 * k + 0.54)});' for k in range(5)), z=9)

# ================================================================== 4. ESCAPE ATTEMPTS: caution-tape chip + GAGAL stamp per segment
# (x, y, w) of the chip/stamp block per segment, chosen outside that segment's head box
def stamp_t(a, e):
    """GAGAL stamp time: 0.95 s before the cut, but give the chip at least 1.5 s on screen (short takes)."""
    return min(max(e - 0.95, a + 1.58), e - 0.6)


SPOT = {1: (150, 960, 560), 2: (124, 1104, 560), 3: (170, 980, 560), 4: (190, 520, 560), 5: (420, 560, 500)}
LINE = {1: "Lari atas katil", 2: "Turun dari katil", 3: "Merangkak ke pintu", 4: "Dah sampai pintu!", 5: "Dah naik motor!"}
blocks, bjs = [], []
for n in range(1, 6):
    s = SEG[n]; x, y, w = SPOT[n]; a = s["start"]; e = a + s["dur"]
    t_st = r(stamp_t(a, e))
    blocks.append(f'''    <div class="blk" id="b{n}" style="left: {x}px; top: {y}px; width: {w}px;">
      <div class="chip"><span class="no">#{n}</span><span class="tx"><small>PERCUBAAN LARI</small>{LINE[n]}</span></div>
      <div class="stp" id="s{n}">GAGAL</div>
    </div>''')
    bjs += [f'    tl.fromTo("#b{n} .chip", {{ opacity: 0, x: -60, rotation: -4 }}, {{ opacity: 1, x: 0, rotation: -2, duration: 0.25, ease: "back.out(2)" }}, {r(a + 0.08)});',
            f'    tl.fromTo("#s{n}", {{ opacity: 0, scale: 2.6, rotation: 4 }}, {{ opacity: 1, scale: 1, rotation: -9, duration: 0.16, ease: "power4.in" }}, {t_st});',
            f'    tl.to("#b{n} .chip", {{ opacity: 0, duration: 0.08 }}, {t_st});',
            f'    tl.to("#b{n}", {{ x: 10, duration: 0.04, yoyo: true, repeat: 3 }}, {r(t_st + 0.16)});',
            f'    tl.to("#b{n}", {{ opacity: 0, duration: 0.1 }}, {r(e - 0.1)});']
add("attempts", 0, BODY, """
    .blk { position: absolute; height: 150px; }
    .chip { position: relative; display: inline-flex; align-items: stretch; background: var(--ink); border: 6px solid transparent;
            border-image: repeating-linear-gradient(-45deg, #FFD60A 0 16px, #0A0A0A 16px 32px) 6; opacity: 0; }
    .chip .no { display: flex; align-items: center; padding: 0 16px; background: var(--tape); color: var(--ink); font: 64px 'Bowlby', sans-serif; line-height: 1; }
    .chip .tx { display: flex; flex-direction: column; justify-content: center; padding: 6px 18px 8px; font: 700 40px 'SG', sans-serif; line-height: 1.02; white-space: nowrap; }
    .chip .tx small { font: 34px 'VT', monospace; color: var(--tape); letter-spacing: 0.04em; }
    .stp { position: absolute; left: 40px; top: 10px; padding: 0 22px; border: 8px solid var(--rec); border-radius: 12px; color: var(--rec);
           font: 92px 'Bowlby', sans-serif; line-height: 1.05; background: rgba(255,255,255,0.88); opacity: 0;
           box-shadow: 0 10px 26px rgba(0,0,0,0.35); }
""", "\n".join(blocks), "\n".join(bjs), z=7)

# ================================================================== 5. PUNCHLINE on the last attempt
T_P = r(BODY - 1.25)
add("punch", T_P - 0.05, BODY, """
    #pl { display: inline-block; padding: 8px 26px 10px; background: var(--tape); color: var(--ink); font: 44px 'Bowlby', sans-serif; line-height: 1.05; white-space: nowrap;
          box-shadow: 8px 8px 0 var(--ink); opacity: 0; transform: rotate(2deg); }
""", '    <div class="ctr" style="top: 1064px; left: 150px; width: 620px;"><div id="pl">REHAB MESTI HABIS.</div></div>',
    """
    tl.fromTo("#pl", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2.6)" }, 0.05);
""", z=8)

# ================================================================== 6. END CARD
add("endcard", BODY, TOTAL, f"""
    #ebg {{ position: absolute; inset: 0; background: #0A0A0A; opacity: 0; }}
    #etp {{ position: absolute; left: 0; right: 0; height: 64px; background: {TAPE}; opacity: 0; }}
    #elogo {{ width: 150px; height: 150px; border-radius: 28px; background: #fff; border: 6px solid var(--tape); display: inline-block; opacity: 0; }}
    #e1 {{ display: inline-block; font: 76px 'Bowlby', sans-serif; line-height: 1.02; opacity: 0; }}
    #e1 b {{ color: var(--tape); font-weight: 400; }}
    #ewa {{ display: inline-block; padding: 4px 30px 8px; background: var(--tape); color: var(--ink); font: 54px 'Bowlby', sans-serif; line-height: 1.0; white-space: nowrap; opacity: 0; }}
    #ewa small {{ display: block; font: 36px 'VT', monospace; }}
    #eloc {{ display: inline-block; padding: 4px 12px 2px; background: #0A0A0A; font: 38px 'VT', monospace; color: var(--mute); letter-spacing: 0.04em; line-height: 1.05; opacity: 0; }}
""", f"""
    <div id="ebg"></div>
    <div id="etp" style="top: 252px; transform: rotate(-3deg);"></div>
    <div class="ctr" style="top: 360px;"><img id="elogo" src="assets/logo_urban.png" alt=""></div>
    <div class="ctr" style="top: 548px;"><div id="e1">Sakit otot?<br><b>Kami settle<br>sampai habis.</b></div></div>
    <div class="ctr" style="top: 880px; left: 150px; width: 620px;"><div id="ewa"><small>WHATSAPP</small>017-800 8083</div></div>
    <div class="ctr" style="top: 1030px; left: 150px; width: 620px;"><div id="eloc">URBAN SPORTS &amp; REHAB CENTRE<br>TAMAN MOUNT AUSTIN, JB</div></div>
""", """
    tl.fromTo("#ebg", { opacity: 0 }, { opacity: 1, duration: 0.15 }, 0);
    tl.fromTo("#etp", { opacity: 1, x: -1200 }, { opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }, 0.05);
    tl.fromTo("#elogo", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, 0.2);
    tl.fromTo("#e1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.4);
    tl.fromTo("#ewa", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2.6)" }, 0.75);
    tl.fromTo("#eloc", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.95);
    tl.to("#ewa", { scale: 1.05, duration: 0.22, yoyo: true, repeat: 1 }, 2.2);
""", z=9)

# ================================================================== SFX
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("swish", 0.05, 0.22, None), ("boing", 0.12, 0.2, 0.9), ("glitch", T_FRZ, 0.16, 0.5), ("rewind", T_FRZ + 0.18, 0.3, None),
        ("whistle", T1 + 0.02, 0.12, 1.0), ("pop", T1 + 0.3, 0.26, None)]
for n in range(1, 6):
    a = SEG[n]["start"]; e = a + SEG[n]["dur"]
    CUES += [("alert" if n == 4 else "beep", a + 0.08, 0.16 if n == 4 else 0.22, 0.9), ("swipe", a + 0.06, 0.24, None),
             ("punch", stamp_t(a, e) + 0.16, 0.34, 1.2), ("boing", e - 0.6, 0.18, 0.8)]
CUES += [("impact", T_P, 0.22, 1.2), ("whoosh_a", BODY - 0.05, 0.22, None), ("pop", BODY + 0.25, 0.26, None),
         ("punch", BODY + 0.45, 0.2, 0.8), ("pop", BODY + 0.8, 0.26, None), ("click", BODY + 2.2, 0.2, None)]
sfx_tags, lanes_end = [], []
for n, (f, t_pic, vol, dmax) in enumerate(sorted(CUES, key=lambda c: c[1])):
    start = r(max(0.0, t_pic + 1 / FPS - info[f]["peak"]))
    dur = r(min(info[f]["dur"], dmax or 99, TOTAL - start))
    lane = next((i for i, e in enumerate(lanes_end) if e <= start), None)
    if lane is None:
        lanes_end.append(0); lane = len(lanes_end) - 1
    lanes_end[lane] = start + dur
    sfx_tags.append(f'      <audio id="sfx{n:02d}" class="clip" src="assets/sfx/{f}.wav" data-start="{start}" data-duration="{dur}" data-volume="{vol}" '
                    f'data-track-index="{20 + lane}" data-audio-group="sfx"></audio>')

# ================================================================== ROOT
vids, js = [], []
for i, s in enumerate(SEG):
    hb_ = HEADS[i]; ox, oy = (hb_[0] + hb_[2]) // 2, (hb_[1] + hb_[3]) // 2
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#w{i}", {{ scale: 1.0 }}, {{ scale: {r(1.0 + 0.012 * s["dur"])}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
vids.append(f'''      <div id="wf" class="vw" style="z-index: 2; transform-origin: {(HEADS[0][0] + HEADS[0][2]) // 2}px {(HEADS[0][1] + HEADS[0][3]) // 2}px;">
        <img id="frz" class="clip" src="assets/freeze.jpg" alt="" data-start="{T_FRZ}" data-duration="{FREEZE}" data-track-index="1">
      </div>''')
js.append(f'tl.fromTo("#wf", {{ scale: {r(1.0 + 0.012 * SEG[0]["dur"])}, filter: "saturate(1) contrast(1)" }}, '
          f'{{ scale: 1.1, filter: "saturate(0.15) contrast(1.25)", duration: 0.2, ease: "power3.out" }}, {T_FRZ});')

MUS_AT = 66.0          # Hall of the Mountain King, building section
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.32}, {"t": r(T_FRZ - 0.05), "v": 0.32}, {"t": r(T_FRZ + 0.1), "v": 0.08}, {"t": r(T1 - 0.05), "v": 0.08}, {"t": r(T1 + 0.05), "v": 0.3},
    {"t": r(BODY - 0.15), "v": 0.3}, {"t": r(BODY + 0.2), "v": 0.5}, {"t": r(TOTAL - 0.8), "v": 0.5}, {"t": r(TOTAL - 0.05), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
fx_hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}_fx.html" data-start="{s}" data-duration="{d}" '
            f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
            for k, (n, s, d, z) in enumerate(SC) if n in FX_ONLY]
OVER = "\n".join(fx_hosts) if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/mountainking.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="{MUS_AT}"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0A0A0A; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video, .vw img {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 120px; top: 240px; width: 62px; height: 62px; z-index: 7; border-radius: 10px; background: #fff; border: 3px solid #FFD60A; }}
      #wm {{ position: absolute; left: 380px; top: 1700px; z-index: 12; font: 60px 'VT', monospace; color: rgba(255,255,255,0.55); letter-spacing: 0.2em; }}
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
print("wrote project:", TOTAL, "s,", len(CUES), "sfx on", len(lanes_end), "lanes; T_FRZ", T_FRZ, "T1", T1, "BODY", BODY,
      "segs", [s["start"] for s in SEG])

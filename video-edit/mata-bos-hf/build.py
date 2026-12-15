"""HyperFrames project generator: skit "POV: 24 jam kena pantau dengan bos" (Urban Sports & Rehab).

Source: Drive folder 1QgfU9oAdqgLBMrQemDwGIXcMKHF8LpJG.
- Four takes of the same gag. Each is 720x1280 (rotated) and scaled to a 1080x1920 proxy. In each, the physio is on
  his phone, glances at the camera (the boss), hides the phone and suddenly works hard.
  - WA0071: treating a patient
  - WA0072: reception computer
  - WA0070: resistance-band rack
  - WA0069: drinking at the water dispenser, then rushes off into the gym
- WA0064: reference reel (TikTok screen recording, "POV: 24 kau kene pantau dengan bos").

Transcript: no clip has real speech. Whisper's "Terima kasih (kerana menonton)" on each is invented on room tone
(-40 to -53 LUFS), so the clip audio is muted and the video runs on music + SFX.

Edit (21.4 s): S1 WA0071 1.4-6.6, S2 WA0072 1.7-5.3, S3 WA0070 1.9-6.1, S4 WA0069 4.3-9.7, end card 3.0 s.
The most outrageous take (phone during treatment) is the hook; the dramatic run-off is the last scene.

Look (new): "Mata Bos", an iOS-style focus widget.
- Notification-style hook card: "POV: 24 jam kena pantau dengan bos".
- Per scene, a frosted widget: eye icon, MATA BOS, KANTOI n/4 counter, and a toggle MOD SANTAI -> MOD RAJIN with a
  caption. At each glance: camera-shutter SFX, a punch-in on the footage, "BOS NAMPAK!", the toggle flips and the
  counter ticks.
- End card on a blurred gym frame: "Tenang... depan pesakit, kami 100% fokus!", WhatsApp and brand.
Palette: iOS white #FFFFFF at 0.94, ink #111318, grey #6B7280, red #FF3B30, green #34C759.
Fonts (not used before): Figtree (UI), Archivo Black (alerts).

Faces (track_WA00xx.json, HeadSeg on tiles):
- S1 head y >= 666, so the top band y 300-600 is free.
- S2 head y >= 650, top band free. The anatomy poster in the window can read as a "face" at x >= 578, y 175-550.
- S3 head y 480-930: widget in the lower band y 960-1220, x 120-780.
- S4 head y 180-707 while drinking (widget lower band); it sweeps the whole frame while bending (src 6.4-7.9, no
  widget); small at y 300-700 while walking (widget lower band again).

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920


def r(x):
    return round(x, 3)


EDIT = [("S1", "WA0071", 1.4, 6.6), ("S2", "WA0072", 1.7, 5.3), ("S3", "WA0070", 1.9, 6.1), ("S4", "WA0069", 4.3, 9.7)]
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b in EDIT:
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(b - a)); t += b - a; ORDER.append(k)
T_END = r(t)
END_DUR = 3.0
TOTAL = r(T_END + END_DUR)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}


def film(k, src):
    return r(S[k] + src - SEG[k]["src"])


GLANCE = {"S1": film("S1", 4.20), "S2": film("S2", 3.35), "S3": film("S3", 3.30), "S4": film("S4", 6.45)}
T_S4_HIDE = film("S4", 5.80)       # widget leaves before he tips his head back / bends
T_S4_BACK = film("S4", 7.95)       # walking away, head small and high
T_RUN = film("S4", 7.45)           # starts to rush off
PUNCH = {"S1": (340, 860), "S2": (340, 900), "S3": (360, 700), "S4": (500, 560)}   # punch-in origins (head centres)

ROOT_CSS = "--wt: #FFFFFF; --ik: #111318; --gr: #6B7280; --rd: #FF3B30; --gn: #34C759; --of: #D1D5DB;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("FT", "figtree", (600, 700, 800, 900)), ("AB", "archivo-black", (400,))) for w in ws)
BASE_CSS = """
    .ft { font-family: 'FT', sans-serif; }
    .ab { font-family: 'AB', sans-serif; font-weight: 400; }
    .glass { background: rgba(255,255,255,0.94); color: var(--ik); box-shadow: 0 18px 40px rgba(0,0,0,0.28), 0 0 0 2px rgba(255,255,255,0.6) inset; }
"""
EYE = ('<svg width="{s}" height="{s}" viewBox="0 0 48 48"><path d="M3 24C10 12 38 12 45 24C38 36 10 36 3 24Z" fill="#fff"/>'
       '<g class="pu"><circle cx="24" cy="24" r="8.5" fill="#111318"/><circle cx="27" cy="21" r="2.6" fill="#fff"/></g></svg>')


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


# ================================================================== 1. HOOK: notification card (top band, S1)
T_HOOK_OUT = GLANCE["S1"]
add("hook", 0, T_HOOK_OUT + 0.05, """
    #nt { position: absolute; left: 120px; top: 300px; width: 768px; border-radius: 40px; padding: 22px 30px 28px; }
    #nt .hd { display: flex; align-items: center; gap: 14px; font-size: 30px; line-height: 1.2; font-weight: 800; letter-spacing: 0.06em; color: var(--gr); }
    #nt .ic { flex: none; width: 58px; height: 58px; border-radius: 15px; background: var(--rd); display: flex; align-items: center; justify-content: center; }
    #nt .nw { margin-left: auto; font-weight: 700; letter-spacing: 0; }
    #nt .tx { margin-top: 12px; font-size: 72px; line-height: 1.04; font-weight: 900; letter-spacing: -0.01em; }
    #nt .tx b { color: var(--rd); font-weight: 900; }
""", f"""
    <div id="nt" class="glass ft"><div class="hd"><span class="ic">{EYE.format(s=46)}</span><span>MATA BOS</span><span class="nw">sekarang</span></div>
      <div class="tx">POV: <b>24 jam</b> kena<br>pantau dengan bos</div></div>
""", f"""
    tl.fromTo("#nt", {{ opacity: 0, y: -60, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.32, ease: "back.out(1.7)" }}, 0.0);
    tl.to("#nt .pu", {{ x: -5, duration: 0.3, ease: "power2.inOut" }}, 0.5);
    tl.to("#nt .pu", {{ x: 5, duration: 0.45, ease: "power2.inOut" }}, 0.95);
    tl.to("#nt .pu", {{ x: 0, duration: 0.3, ease: "power2.inOut" }}, 1.6);
    tl.to("#nt", {{ opacity: 0, y: -30, duration: 0.15, ease: "power2.in" }}, {r(T_HOOK_OUT - 0.12)});
""", z=8)

# ================================================================== 2. MATA BOS widgets


def widget(name, a, b, pos, n, cap0, cap1, glance=None, alert_start=False):
    """pos 'top' (x 120, y 300, w 768) or 'low' (x 120, y 960, w 660). glance: film time of the kantoi (None when the
    widget starts already in the alert state)."""
    left, top, width = (120, 300, 768) if pos == "top" else (120, 960, 660)
    big = 64 if pos == "top" else 58
    alfs = 40 if pos == "top" else 35
    g = None if glance is None else r(glance - a)
    if alert_start:
        g = 0.0
    css = f"""
    #wg {{ position: absolute; left: {left}px; top: {top}px; width: {width}px; border-radius: 38px; padding: 20px 28px 24px; }}
    #wg .r1 {{ display: flex; align-items: center; gap: 14px; height: 60px; }}
    #wg .r1 .kt {{ gap: 2px; }}
    #wg .ic {{ flex: none; width: 60px; height: 60px; border-radius: 16px; background: var(--ik); display: flex; align-items: center; justify-content: center; }}
    #wg .lw {{ position: relative; flex: 1; height: 60px; }}
    #wg .lw span {{ position: absolute; left: 0; top: 0; height: 60px; display: flex; align-items: center; white-space: nowrap; }}
    #lb {{ font-family: 'FT'; font-weight: 800; font-size: 30px; letter-spacing: 0.08em; color: var(--gr); }}
    #al {{ font-family: 'AB'; font-size: {alfs}px; color: var(--rd); opacity: 0; }}
    #wg .kt {{ flex: none; display: flex; align-items: center; gap: 8px; padding: 6px 18px; border-radius: 999px; background: #F1F2F4;
              font-family: 'FT'; font-weight: 800; font-size: 30px; line-height: 1.2; color: var(--ik); }}
    #wg .kn {{ position: relative; width: 20px; height: 36px; margin-left: 6px; }}
    #wg .kn i {{ position: absolute; left: 0; top: 0; font-style: normal; font-weight: 900; }}
    #k1 {{ color: var(--rd); opacity: 0; }}
    #wg .r2 {{ margin-top: 16px; display: flex; align-items: center; gap: 22px; }}
    #sw {{ flex: none; position: relative; width: 132px; height: 76px; border-radius: 38px; background: var(--of); }}
    #kb {{ position: absolute; left: 6px; top: 6px; width: 64px; height: 64px; border-radius: 50%; background: #fff; box-shadow: 0 3px 8px rgba(0,0,0,0.25); }}
    #wg .mw {{ position: relative; flex: 1; height: {round(big * 1.15)}px; }}
    #wg .mw span {{ position: absolute; left: 0; top: 0; white-space: nowrap; font-family: 'FT'; font-weight: 900; font-size: {big}px; line-height: 1.15; }}
    #m1 {{ color: var(--gr); }}
    #m2 {{ color: #1E9A45; opacity: 0; }}
    #wg .cw {{ position: relative; margin-top: 10px; height: 56px; }}
    #wg .cw span {{ position: absolute; left: 0; top: 0; white-space: nowrap; font-family: 'FT'; font-weight: 700; font-size: 42px; line-height: 1.3; color: #2B2F36; }}
    #c2 {{ opacity: 0; }}
""" + ("    #m1, #c1 { opacity: 0; }\n" if alert_start else "")
    body = f"""
    <div id="wg" class="glass" data-layout-allow-overlap>
      <div class="r1"><span class="ic" id="ic">{EYE.format(s=48)}</span><div class="lw"><span id="lb">MATA BOS</span><span id="al">BOS NAMPAK!</span></div>
        <span class="kt">KANTOI <span class="kn"><i id="k0">{n - 1}</i><i id="k1">{n}</i></span>/4</span></div>
      <div class="r2"><span id="sw"><i id="kb"></i></span><div class="mw"><span id="m1">MOD SANTAI</span><span id="m2">MOD RAJIN</span></div></div>
      <div class="cw"><span id="c1">{cap0}</span><span id="c2">{cap1}</span></div>
    </div>
"""
    js = [f'tl.fromTo("#wg", {{ opacity: 0, y: {-30 if pos == "top" else 30}, scale: 0.95 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(1.7)" }}, 0.0);']
    if g is not None and g > 0.6:
        js += [f'tl.to("#ic .pu", {{ x: -5, duration: 0.3, ease: "power2.inOut" }}, 0.35);',
               f'tl.to("#ic .pu", {{ x: 5, duration: 0.4, ease: "power2.inOut" }}, {r(min(0.7, g - 0.3))});']
    if g is not None:
        flip = [
            f'tl.set("#ic .pu", {{ x: 0 }}, {g});',
            f'tl.to("#ic", {{ backgroundColor: "#FF3B30", duration: 0.08 }}, {g});',
            f'tl.fromTo("#ic", {{ scale: 1.35 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)", immediateRender: false }}, {g});',
            f'tl.set("#lb", {{ opacity: 0 }}, {g});',
            f'tl.fromTo("#al", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2.5)" }}, {g});',
            f'tl.to("#wg", {{ x: 9, duration: 0.04, yoyo: true, repeat: 5, ease: "none" }}, {g});',
            f'tl.to("#wg", {{ boxShadow: "0 18px 40px rgba(0,0,0,0.28), 0 0 0 6px rgba(255,59,48,0.95) inset", duration: 0.1 }}, {g});',
            f'tl.set("#k0", {{ opacity: 0 }}, {r(g + 0.1)});',
            f'tl.fromTo("#k1", {{ opacity: 0, y: -14 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "back.out(3)" }}, {r(g + 0.1)});',
            f'tl.to("#sw", {{ backgroundColor: "#34C759", duration: 0.18 }}, {r(g + 0.35)});',
            f'tl.to("#kb", {{ x: 56, duration: 0.22, ease: "back.out(1.6)" }}, {r(g + 0.35)});',
            f'tl.fromTo("#m2", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "back.out(2)" }}, {r(g + 0.4)});',
            f'tl.fromTo("#c2", {{ opacity: 0, x: 18 }}, {{ opacity: 1, x: 0, duration: 0.2, ease: "power3.out" }}, {r(g + 0.5)});',
            f'tl.to("#wg", {{ boxShadow: "0 18px 40px rgba(0,0,0,0.28), 0 0 0 3px rgba(52,199,89,0.9) inset", duration: 0.25 }}, {r(g + 0.6)});',
        ]
        if not alert_start:
            flip += [f'tl.to("#m1", {{ opacity: 0, y: -12, duration: 0.12 }}, {r(g + 0.35)});', f'tl.to("#c1", {{ opacity: 0, duration: 0.1 }}, {r(g + 0.45)});']
        js += flip
    js.append(f'tl.to("#wg", {{ opacity: 0, duration: 0.15 }}, {r(b - a - 0.15)});')
    add(name, a, b, css, body, "\n".join("    " + j for j in js), z=7)


widget("w1", GLANCE["S1"], E_["S1"], "top", 1, "Rawat pesakit + scroll", "Terus fokus 200%!", alert_start=True)
widget("w2", S["S2"], E_["S2"], "top", 2, "Admin&hellip; sambil scroll", "Tiba-tiba laju menaip!", glance=GLANCE["S2"])
widget("w3", S["S3"], E_["S3"], "low", 3, "Susun band sebelah tangan", "Dua tangan terus!", glance=GLANCE["S3"])
add("w4a", S["S4"], T_S4_HIDE, """
    #wa { position: absolute; left: 120px; top: 960px; width: 660px; border-radius: 38px; padding: 20px 28px 24px; }
    #wa .r1 { display: flex; align-items: center; gap: 14px; height: 60px; }
    #wa .ic { flex: none; width: 60px; height: 60px; border-radius: 16px; background: var(--ik); display: flex; align-items: center; justify-content: center; }
    #wa .lb { flex: 1; font-family: 'FT'; font-weight: 800; font-size: 30px; letter-spacing: 0.08em; color: var(--gr); }
    #wa .kt { flex: none; padding: 6px 18px; border-radius: 999px; background: #F1F2F4; font-family: 'FT'; font-weight: 800; font-size: 30px; line-height: 1.2; }
    #wa .md { margin-top: 16px; display: flex; align-items: center; gap: 22px; font-family: 'FT'; font-weight: 900; font-size: 58px; line-height: 1.15; color: var(--gr); }
    #wa .sw { flex: none; position: relative; width: 132px; height: 76px; border-radius: 38px; background: var(--of); }
    #wa .sw i { position: absolute; left: 6px; top: 6px; width: 64px; height: 64px; border-radius: 50%; background: #fff; box-shadow: 0 3px 8px rgba(0,0,0,0.25); }
    #wa .cp { margin-top: 10px; font-family: 'FT'; font-weight: 700; font-size: 42px; line-height: 1.3; color: #2B2F36; white-space: nowrap; }
""", f"""
    <div id="wa" class="glass"><div class="r1"><span class="ic">{EYE.format(s=48)}</span><span class="lb">MATA BOS</span><span class="kt">KANTOI 3/4</span></div>
      <div class="md"><span class="sw"><i></i></span>MOD SANTAI</div><div class="cp">Rehat minum air&hellip; lama</div></div>
""", f"""
    tl.fromTo("#wa", {{ opacity: 0, y: 30, scale: 0.95 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(1.7)" }}, 0.0);
    tl.to("#wa .pu", {{ x: 5, duration: 0.35, ease: "power2.inOut" }}, 0.4);
    tl.to("#wa .pu", {{ x: -5, duration: 0.4, ease: "power2.inOut" }}, 0.85);
    tl.to("#wa", {{ opacity: 0, duration: 0.15 }}, {r(T_S4_HIDE - S['S4'] - 0.15)});
""", z=7)
widget("w4b", T_S4_BACK, E_["S4"], "low", 4, "", "Lari cari kerja!", alert_start=True)

# ================================================================== 3. END CARD (blurred gym frame)
add("end", T_END, TOTAL, """
    .ctr { position: absolute; left: 148px; width: 740px; text-align: center; }
    #e0 { top: 300px; }
    #e0 .ic { display: inline-flex; width: 132px; height: 132px; border-radius: 36px; background: var(--rd); align-items: center; justify-content: center;
              box-shadow: 0 16px 36px rgba(0,0,0,0.4); }
    #e1 { top: 456px; }
    #e1 .pl { display: inline-block; padding: 18px 34px 22px; border-radius: 36px; background: rgba(17,19,24,0.78); font-family: 'FT'; font-weight: 900; font-size: 62px;
              line-height: 1.06; color: #fff; box-shadow: 0 16px 36px rgba(0,0,0,0.35); }
    #e1 b { display: inline-block; margin-top: 6px; font-family: 'AB'; font-weight: 400; font-size: 76px; color: var(--gn); }
    .lo { left: 120px; width: 660px; }
    #e2 { top: 800px; }
    #e2 span { display: inline-block; padding: 14px 32px 12px; border-radius: 999px; background: var(--gn); color: #0B1F10; font-family: 'FT'; font-weight: 900;
               font-size: 48px; line-height: 1.1; white-space: nowrap; box-shadow: 0 12px 28px rgba(0,0,0,0.35); }
    #e3 { top: 904px; }
    #e3 span { display: inline-flex; align-items: center; gap: 12px; padding: 8px 24px 8px 10px; border-radius: 999px; background: rgba(255,255,255,0.95);
               color: var(--ik); font-family: 'FT'; font-weight: 800; font-size: 34px; line-height: 1.2; white-space: nowrap; }
    #e3 img { width: 50px; height: 50px; }
""", f"""
    <div class="ctr" id="e0"><span class="ic">{EYE.format(s=104)}</span></div>
    <div class="ctr" id="e1"><span class="pl">Tenang&hellip;<br>depan pesakit, kami<br><b>100% FOKUS!</b></span></div>
    <div class="ctr lo" id="e2"><span>WhatsApp 017-800 8083</span></div>
    <div class="ctr lo" id="e3"><span><img src="assets/logo_urban.png" alt="">Urban Sports &amp; Rehab Centre</span></div>
""", """
    tl.fromTo("#e0", { opacity: 0, scale: 0.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }, 0.0);
    tl.to("#e0 .pu", { x: -6, duration: 0.3, ease: "power2.inOut" }, 0.5);
    tl.to("#e0 .pu", { x: 6, duration: 0.45, ease: "power2.inOut" }, 0.9);
    tl.to("#e0 .pu", { x: 0, duration: 0.3, ease: "power2.inOut" }, 1.5);
    tl.fromTo("#e1", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.28, ease: "power3.out" }, 0.08);
    tl.fromTo("#e2", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.6)" }, 0.16);
    tl.fromTo("#e3", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.24, ease: "back.out(2)" }, 0.24);
    tl.to("#e2 span", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 1.3);
""", z=8)

# ================================================================== SFX (Sonniss GDC premium + house set)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("notif", 0.05, 0.35)]
for k in ORDER:
    CUES += [("shutter", GLANCE[k], 0.5), ("marimba", GLANCE[k] + 0.35, 0.28)]
CUES += [("fswipe", S["S2"], 0.3), ("fswipe", S["S3"], 0.3), ("fswipe", S["S4"], 0.3), ("wee", T_RUN + 0.1, 0.3),
         ("fswipe", T_S4_BACK, 0.25), ("whoosh_a", T_END, 0.25), ("pop", T_END + 0.2, 0.25)]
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
for i, k in enumerate(ORDER):
    s = SEG[k]; ox, oy = PUNCH[k]
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="false" data-volume="0" muted playsinline></video>
      </div>''')
    g = GLANCE[k]
    js.append(f'tl.fromTo("#w{i}", {{ scale: 1.0 }}, {{ scale: 1.1, duration: 0.14, ease: "power3.out", immediateRender: false }}, {g});')
    js.append(f'tl.to("#w{i}", {{ scale: 1.0, duration: 0.5, ease: "power2.inOut" }}, {r(min(g + 0.9, E_[k] - 0.5))});')
js.append(f'tl.to("#logo", {{ opacity: 0, duration: 0.12 }}, {r(T_RUN - 0.1)});')
js.append(f'tl.to("#logo", {{ opacity: 1, duration: 0.2 }}, {T_S4_BACK});')
vids.append(f'      <img id="endbg" class="clip" src="assets/end_bg.jpg" alt="" data-start="{T_END}" data-duration="{END_DUR}" data-track-index="1">')
js.append(f'tl.fromTo("#endbg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, immediateRender: false }}, {T_END});')

MUS = 0.85
pts = [{"t": 0, "v": MUS}, {"t": r(TOTAL - 0.8), "v": MUS}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{TOTAL}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/Spy_Glass.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="142.0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #111318; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #endbg {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 2; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid #fff;
               box-shadow: 0 4px 12px rgba(0,0,0,0.25); }}
      #wm {{ position: absolute; left: 650px; top: 130px; z-index: 10; font: 900 48px FT, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("glance", GLANCE, "s4 hide", T_S4_HIDE, "back", T_S4_BACK, "run", T_RUN, "end", T_END)

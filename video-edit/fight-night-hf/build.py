"""HyperFrames project generator: skit "Fisio bulan Disember: appointment back-to-back be like..." (Urban Sports & Rehab).

Source: Drive folder 1KAURPIxaDH3WiKGYIyidkO9hDaMfBmVO.
- WA0057 (720x1280, 17.4 s, scaled to a 1080x1920 proxy): the physio comes out of the treatment room with a red
  clipboard, flings it, collapses on a stool; the team works on him like a boxer's corner (towel, shoulder rub, water,
  fanning with the clipboard); he stands up and goes back in; the door closes.
- WA0059: reference reel (Instagram screen recording): "You're in the beauty industry in December... / Appointments be
  like..." over the same boxer's-corner gag, set to a copyrighted song (not used).

Transcript: WA0057 has no real speech. Whisper's "Terima kasih kerana menonton" / "Thank you" on it are invented on
room tone and off-camera noise, so the clip audio is muted.

Edit (one continuous take, about 14.9 s):
A+B src 1.15-5.45 at 1x (door opens, walks out, flings the clipboard, collapses), C src 5.45-11.65 at 1.25x (the
corner), D+E src 11.65-17.30 at 1x (back into the room, door closes, CTA on the closed door). The 1.15 s of closed door
at the start is cut so the door opens on frame 1.

Look (new): "Fight Night", a boxing broadcast.
- Hook card: "POV: Jadi fisio bulan Disember..." with a ROUND 9 / TAMAT tag and the bell.
- "Appointment back-to-back be like..."
- Corner: a broadcast bar (red corner FISIO URBAN / REHAT timer 0:30 -> 0:00 / PESAKIT 9/18) and a CORNER CREW
  checklist (TUALA, URUT BAHU, AIR, KIPAS) ticked as each happens.
- Back in: ROUND 10 / FIGHT! with the bell and a crowd cheer.
- CTA on the closed door: "Slot Disember cepat penuh!", WhatsApp, brand.
Palette: fight black #0B0B0D, gold #F5B700, corner red #E1062C, white #F7F7F7.
Fonts (not used before): Alfa Slab One (poster), Teko (broadcast).

Faces (track_WA0057.json, HeadSeg every 0.1 s): physio standing y 584-1062, collapsing y up to 1349, seated x 194-600
y 740-1220; crew x -50-246 y 537-953. So all text sits in the top band (y 300-540) or the right column (x 636-884,
y 560-850) during the corner; nothing goes in the lower band.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920


def r(x):
    return round(x, 3)


EDIT = [("AB", "WA0057", 1.15, 5.45, 1), ("C", "WA0057", 5.45, 11.65, 1.25), ("DE", "WA0057", 11.65, 17.30, 1)]
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b, rate in EDIT:
    d = (b - a) / rate
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(d), rate=rate); t += d; ORDER.append(k)
TOTAL = r(t)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}


def film(src):
    for k in ORDER:
        s = SEG[k]
        if src <= s["src"] + s["dur"] * s["rate"] + 1e-6:
            return r(s["start"] + (src - s["src"]) / s["rate"])
    return TOTAL


T_BELL1 = film(1.25)          # door opens
T_FLING = film(2.95)          # clipboard flung
T_LINE2 = film(3.45)          # "Appointment back-to-back be like..."
T_SIT = film(5.00)            # drops onto the stool
T_CREW = [film(5.70), film(6.20), film(7.00), film(8.00)]   # towel, shoulder rub, water, fan
T_UP = film(11.70)            # stands up: bell
T_DOOR = film(14.40)          # door closes
T_CTA = film(15.10)           # no face in frame from here

ROOT_CSS = "--bk: #0B0B0D; --gd: #F5B700; --rd: #E1062C; --wt: #F7F7F7; --gr: #A7A7AE;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("AS", "alfa-slab-one", (400,)), ("TK", "teko", (500, 600, 700))) for w in ws)
BASE_CSS = """
    .as { font-family: 'AS', serif; font-weight: 400; }
    .tk { font-family: 'TK', sans-serif; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; }
    .plate { background: linear-gradient(180deg, #17171B 0%, #0B0B0D 100%); border: 3px solid var(--gd); box-shadow: 0 12px 28px rgba(0,0,0,0.5); }
"""
BELL = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 3a6 6 0 0 0-6 6v4l-2 3h16l-2-3V9a6 6 0 0 0-6-6z" fill="{c}"/>'
        '<circle cx="12" cy="19.5" r="2" fill="{c}"/></svg>')
GLOVE = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M7 4h7a5 5 0 0 1 5 5v5a5 5 0 0 1-5 5H9l-3-3V9a2 2 0 0 1 1-2z" fill="{c}"/>'
         '<path d="M6 12h4" stroke="{k}" stroke-width="2" stroke-linecap="round"/><rect x="8" y="19" width="8" height="3" rx="1" fill="{c}"/></svg>')
CHECK = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M4.5 12.5l5 5L19.5 7" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} color: var(--wt); }}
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


# ================================================================== 1. HOOK + LINE 2 (top band y 300-~530)
T_BAR = r(film(6.60))         # broadcast bar replaces the line-2 card
add("hook", 0, T_BAR, """
    .hc { position: absolute; left: 120px; top: 300px; width: 768px; border-radius: 22px; padding: 14px 26px 20px; opacity: 0; }
    .hc .hd { display: flex; align-items: center; justify-content: space-between; font-size: 38px; line-height: 1.25; color: var(--gd); }
    .hc .hd .rn { display: flex; align-items: center; gap: 8px; padding: 2px 12px 0; border-radius: 8px; background: var(--rd); color: #fff; }
    .hc .tx { margin-top: 10px; font-size: 62px; line-height: 1.06; color: #fff; }
    .hc .tx b { font-weight: 400; color: var(--gd); }
""", f"""
    <div class="hc plate" id="h1"><div class="hd tk"><span>POV</span><span class="rn" id="rn">{BELL.format(s=30, c='#fff')}Round 9 &middot; Tamat</span></div>
      <div class="tx as">Jadi fisio<br>bulan <b>Disember</b>&hellip;</div></div>
    <div class="hc plate" id="h2"><div class="hd tk"><span>Urban Fight Night</span><span>{GLOVE.format(s=36, c='#E1062C', k='#0B0B0D')}</span></div>
      <div class="tx as">Appointment<br><b>back-to-back</b><br>be like&hellip;</div></div>
""", f"""
    tl.fromTo("#h1", {{ opacity: 0, y: -24, scale: 0.92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.24, ease: "back.out(1.8)" }}, 0.0);
    tl.fromTo("#rn", {{ scale: 1.5 }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)", immediateRender: false }}, {T_BELL1});
    tl.to("#rn", {{ opacity: 0.45, duration: 0.12, yoyo: true, repeat: 3, ease: "steps(1)" }}, {r(T_BELL1 + 0.3)});
    tl.set("#h1", {{ opacity: 0 }}, {T_LINE2});
    tl.fromTo("#h2", {{ opacity: 0, rotationX: -80 }}, {{ opacity: 1, rotationX: 0, duration: 0.26, ease: "back.out(1.6)" }}, {T_LINE2});
    tl.to("#h2", {{ opacity: 0, duration: 0.15 }}, {r(T_BAR - 0.15)});
""", z=7)

# ================================================================== 2. CORNER: broadcast bar (top) + crew checklist (right column)
c0 = T_BAR
CREW = ["Tuala", "Urut bahu", "Air", "Kipas"]
cb, cj = [], []
for i, name in enumerate(CREW):
    cb.append(f'      <div class="it" id="i{i}"><span class="bx"><i>{CHECK.format(s=26, c="#0B0B0D")}</i></span>{name}</div>')
    a = r(max(T_CREW[i], S["C"] + 0.2) - S["C"])
    cj += [f'    tl.fromTo("#i{i}", {{ opacity: 0.35, x: 14 }}, {{ opacity: 1, x: 0, duration: 0.2, ease: "power3.out" }}, {a});',
           f'    tl.fromTo("#i{i} i", {{ scale: 0 }}, {{ scale: 1, duration: 0.22, ease: "back.out(3)" }}, {a});',
           f'    tl.to("#i{i} .bx", {{ backgroundColor: "#F5B700", duration: 0.1 }}, {a});']
add("crew", S["C"], E_["C"], f"""
    #cc {{ position: absolute; left: 636px; top: 566px; width: 248px; border-radius: 20px; padding: 12px 16px 14px; }}
    #cc .h {{ font-size: 30px; line-height: 1.25; color: var(--gd); padding-bottom: 6px; border-bottom: 2px solid rgba(245,183,0,0.4); }}
    .it {{ margin-top: 10px; display: flex; align-items: center; gap: 12px; font-family: 'TK'; font-weight: 600; font-size: 38px; line-height: 1; color: #fff; opacity: 0.35; }}
    .bx {{ flex: none; width: 34px; height: 34px; border-radius: 8px; border: 3px solid var(--gd); display: flex; align-items: center; justify-content: center; }}
    .bx i {{ display: block; transform: scale(0); }}
""", f"""
    <div id="cc" class="plate"><div class="h tk">Corner crew</div>
{chr(10).join(cb)}
    </div>
""", f"""
    tl.fromTo("#cc", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "back.out(1.6)" }}, 0.05);
{chr(10).join(cj)}
    tl.to("#cc", {{ opacity: 0, duration: 0.15 }}, {r(E_['C'] - S['C'] - 0.15)});
""", z=7)

add("bar", T_BAR, E_["C"], f"""
    #br {{ position: absolute; left: 120px; top: 300px; width: 768px; height: 150px; border-radius: 22px; overflow: hidden; display: flex; }}
    #br .cn {{ flex: none; width: 250px; background: var(--rd); padding: 14px 18px; display: flex; flex-direction: column; justify-content: center; }}
    #br .cn .a {{ font-size: 30px; line-height: 1; color: rgba(255,255,255,0.85); }}
    #br .cn .b {{ margin-top: 6px; font-size: 44px; line-height: 0.95; color: #fff; }}
    #br .tm {{ flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; background: #0B0B0D; }}
    #br .tm .a {{ font-size: 32px; line-height: 1; color: var(--gd); }}
    #tmr {{ font-family: 'TK'; font-weight: 700; font-size: 96px; line-height: 0.9; color: #fff; }}
    #br .pc {{ flex: none; width: 170px; background: #1C1C21; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
    #br .pc .a {{ font-size: 30px; line-height: 1; color: var(--gr); }}
    #br .pc .b {{ font-family: 'TK'; font-weight: 700; font-size: 66px; line-height: 0.95; color: #fff; }}
""", f"""
    <div id="br" class="plate"><div class="cn tk"><span class="a">Sudut merah</span><span class="b as">Fisio<br>Urban</span></div>
      <div class="tm tk"><span class="a">Rehat</span><span id="tmr">0:30</span></div>
      <div class="pc tk"><span class="a">Pesakit</span><span class="b">9/18</span></div></div>
""", f"""
    tl.fromTo("#br", {{ opacity: 0, scaleX: 0.6 }}, {{ opacity: 1, scaleX: 1, duration: 0.25, ease: "back.out(1.6)" }}, 0.0);
    tl.fromTo("#tmr", {{ innerText: 30 }}, {{ innerText: 0, duration: {r(E_['C'] - T_BAR - 0.35)}, ease: "none", snap: {{ innerText: 1 }},
      onUpdate: function () {{ const el = this.targets()[0]; const v = Math.round(+String(el.innerText).replace("0:", "")); el.innerText = "0:" + String(v).padStart(2, "0"); }} }}, 0.1);
    tl.to("#tmr", {{ color: "#E1062C", duration: 0.1 }}, {r(E_['C'] - T_BAR - 1.2)});
    tl.to("#br", {{ opacity: 0, duration: 0.15 }}, {r(E_['C'] - T_BAR - 0.15)});
""", z=7)

# ================================================================== 3. ROUND 10 / FIGHT! (top band)
add("round", E_["C"], T_CTA - 0.2, f"""
    #r1 {{ position: absolute; left: 120px; top: 300px; width: 768px; text-align: center; }}
    #r1 .a {{ display: inline-flex; align-items: center; gap: 12px; padding: 4px 22px 0; border-radius: 12px; background: var(--gd); color: var(--bk); font-size: 56px; line-height: 1.05; }}
    #r1 .b {{ margin-top: 10px; font-size: 150px; line-height: 0.95; color: #fff; text-shadow: 0 6px 0 var(--rd), 0 14px 30px rgba(0,0,0,0.55); }}
""", f"""
    <div id="r1" data-layout-allow-overlap><div class="a tk" id="ra">{BELL.format(s=46, c='#0B0B0D')}Round 10</div><div class="b as" id="rb">FIGHT!</div></div>
""", f"""
    tl.fromTo("#ra", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(2)" }}, {r(T_UP - E_['C'])});
    tl.fromTo("#rb", {{ opacity: 0, scale: 2.4 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.in" }}, {r(T_UP - E_['C'] + 0.3)});
    tl.to("#rb", {{ x: 8, duration: 0.04, yoyo: true, repeat: 5, ease: "none" }}, {r(T_UP - E_['C'] + 0.52)});
    tl.to("#r1", {{ opacity: 0, duration: 0.15 }}, {r(T_CTA - 0.2 - E_['C'] - 0.15)});
""", z=7)

# ================================================================== 4. CTA on the closed door, above the URBAN poster in the door glass
# (poster x 524-656, y 730-1040: HF's face check reads its figures as a face, and it is good branding to keep clear)
add("cta", T_CTA - 0.2, TOTAL, f"""
    .ctr {{ position: absolute; left: 148px; width: 740px; text-align: center; }}
    #k1 {{ top: 300px; }}
    #k1 span {{ display: inline-block; padding: 6px 20px 2px; border-radius: 10px; background: var(--rd); color: #fff; font-size: 48px; line-height: 1; }}
    #k2 {{ top: 366px; }}
    #k2 span {{ display: inline-block; padding: 10px 30px 14px; border-radius: 22px; background: #0B0B0D; border: 3px solid var(--gd); font-size: 84px; line-height: 1.0; color: #fff;
                box-shadow: 0 12px 28px rgba(0,0,0,0.45); white-space: nowrap; }}
    #k2 b {{ font-weight: 400; color: var(--gd); }}
    .lo {{ left: 120px; width: 660px; }}
    #k3 {{ top: 510px; }}
    #k3 span {{ display: inline-block; padding: 12px 30px 8px; border-radius: 40px; background: var(--gd); color: var(--bk); font-size: 54px; line-height: 1;
                box-shadow: 0 8px 0 #A87D00, 0 16px 30px rgba(0,0,0,0.45); white-space: nowrap; }}
    #k4 {{ top: 616px; }}
    #k4 span {{ display: inline-flex; align-items: center; gap: 12px; padding: 8px 22px 8px 10px; border-radius: 16px; background: var(--wt); color: var(--bk);
                font-family: 'TK'; font-weight: 600; font-size: 38px; line-height: 1; box-shadow: 0 10px 24px rgba(0,0,0,0.35); white-space: nowrap; }}
    #k4 img {{ width: 50px; height: 50px; }}
""", f"""
    <div class="ctr tk" id="k1"><span>Slot Disember</span></div>
    <div class="ctr as" id="k2"><span>cepat <b>PENUH!</b></span></div>
    <div class="ctr lo tk" id="k3"><span>WhatsApp 017-800 8083</span></div>
    <div class="ctr lo" id="k4"><span><img src="assets/logo_urban.png" alt="">Urban Sports &amp; Rehab Centre</span></div>
""", """
    tl.fromTo("#k1", { opacity: 0, y: -16 }, { opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }, 0.05);
    tl.fromTo("#k2", { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2)" }, 0.12);
    tl.fromTo("#k3", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.6)" }, 0.2);
    tl.fromTo("#k4", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.24, ease: "back.out(2)" }, 0.28);
    tl.to("#k3 span", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 1.4);
""", z=8)

# ================================================================== SFX (Sonniss GDC premium + house set)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("bell", T_BELL1, 0.45), ("whoosh_a", T_FLING, 0.3), ("swipe", T_LINE2, 0.2), ("thud", T_SIT, 0.45),
        ("crowd", S["C"] + 0.1, 0.16)]
CUES += [("pop", max(t_, S["C"] + 0.2), 0.2) for t_ in T_CREW]
CUES += [("bell", T_UP, 0.5), ("crowd", T_UP + 0.25, 0.3), ("punch", T_UP + 0.52, 0.4), ("impact", T_DOOR, 0.2),
         ("whoosh_a", T_CTA - 0.05, 0.2)]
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
ORIG = {"AB": (480, 900), "C": (400, 980), "DE": (540, 900)}
for i, k in enumerate(ORDER):
    s = SEG[k]
    rate = f' data-playback-rate="{s["rate"]}"' if s["rate"] != 1 else ""
    ox, oy = ORIG[k]
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"{rate}
               data-track-index="0" data-has-audio="false" data-volume="0" muted playsinline></video>
      </div>''')
js.append(f'tl.fromTo("#w0", {{ x: 0 }}, {{ x: 12, duration: 0.04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }}, {T_SIT});')
js.append(f'tl.fromTo("#w1", {{ scale: 1.0 }}, {{ scale: 1.06, duration: {SEG["C"]["dur"]}, ease: "none" }}, {S["C"]});')
js.append(f'tl.fromTo("#w2", {{ scale: 1.06 }}, {{ scale: 1.0, duration: 0.3, ease: "power2.out" }}, {S["DE"]});')
js.append(f'tl.fromTo("#w2", {{ x: 0 }}, {{ x: 10, duration: 0.04, yoyo: true, repeat: 3, ease: "none", immediateRender: false }}, {T_DOOR});')

MUS = 0.5
pts = [{"t": 0, "v": MUS}, {"t": r(TOTAL - 0.7), "v": MUS}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{TOTAL}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/Movement_Proposition.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="1.0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0B0B0D; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid #F5B700; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 10; font: 700 48px TK, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("bell", T_BELL1, "fling", T_FLING, "line2", T_LINE2, "sit", T_SIT, "bar", T_BAR, "crew", T_CREW, "up", T_UP, "door", T_DOOR, "cta", T_CTA)

"""HyperFrames project generator: skit "POV: Bila patient tengah tunggu tapi suka tenung orang" (Urban Sports & Rehab Centre).

Source: one silent 11.6 s clip (WA0021, 720x1280 60 fps; the audio track is digital silence, so there is nothing to
transcribe). Six shots:
  A 0.00-3.00  physio typing at the counter
  B 3.00-4.55  patient on the far waiting chair, arms crossed, staring
  C 4.55-6.02  patient one chair closer
  D 6.02-7.52  patient closer again
  E 7.52-8.97  patient right at the counter, hand on chin, staring
  F 8.97-11.58 physio finally notices, startled, hand on chest, awkward smile

Edit: the "every time he looks back, the patient is closer" gag. Short slices of A are cut between the patient shots
(B A1 C A2 D A3 E F).

Look (new, unlike every earlier video): "Dokumentari Hidupan Liar", a wildlife documentary. The patient shots are seen
through binoculars:
- a double-circle mask
- a rangefinder HUD whose distance drops 5.0 m > 3.0 m > 1.2 m > 0.3 m and turns red
- a field-guide species card ("Pesakit Penenung, Patientus tenungensis")
- handwritten field notes
Palette: jungle green #0E2418, khaki #D8C79E, paper #F4ECD6, safari orange #F07F2B, alert red #E5383B.
Fonts (not used before): DM Serif Display (titles), IBM Plex Mono (HUD), Kalam (notes).

Faces: all positions come from track_WA0021.json (HeadSeg every 0.1 s); every circle of the binocular mask encloses the
head box. Text lives in free space inside the TikTok/IG zone (x 108-929, y 236-1248, centre 518).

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
EDIT = [("B", 3.02, 4.53), ("A1", 0.00, 1.00), ("C", 4.57, 6.00), ("A2", 1.00, 1.90),
        ("D", 6.04, 7.50), ("A3", 2.15, 2.95), ("E", 7.54, 8.95), ("F", 8.99, 11.55)]
SEG, t = {}, 0.0
ORDER = []
for name, a, b in EDIT:
    SEG[name] = dict(name=name, src=a, start=r(t), dur=r(b - a)); t += b - a; ORDER.append(name)
BODY = r(t)
END = 3.2
TOTAL = r(BODY + END)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}
T_STARTLE = r(S["F"] + (9.30 - 8.99))      # he turns and jumps
T_TALK = r(S["F"] + (9.90 - 8.99))         # awkward smile, mouth moving

# binocular circles per patient shot: centre (head centre), half spacing, radius. Each head box sits inside the union.
BINO = {"B": (578, 850, 170, 300), "C": (578, 800, 185, 320), "D": (578, 872, 200, 360), "E": (611, 815, 220, 470)}
DIST = {"B": ("5.0", "#7BE0A0", 2), "C": ("3.0", "#C8E07B", 4), "D": ("1.2", "#F0B12B", 7), "E": ("0.3", "#FF5A5F", 10)}

# ------------------------------------------------------------------ look
ROOT_CSS = "--jungle: #0E2418; --moss: #2F5D3A; --khaki: #D8C79E; --paper: #F4ECD6; --orange: #F07F2B; --red: #E5383B; --ink: #1B1A17;"
FONT_FACE = ("@font-face { font-family: 'DMS'; src: url('assets/fonts/dm-serif-display-latin-400-normal.woff2') format('woff2'); font-display: block; }"
             " @font-face { font-family: 'DMS'; src: url('assets/fonts/dm-serif-display-latin-400-italic.woff2') format('woff2'); font-style: italic; font-display: block; }"
             " @font-face { font-family: 'Plex'; src: url('assets/fonts/ibm-plex-mono-latin-500-normal.woff2') format('woff2'); font-weight: 500; font-display: block; }"
             " @font-face { font-family: 'Plex'; src: url('assets/fonts/ibm-plex-mono-latin-700-normal.woff2') format('woff2'); font-weight: 700; font-display: block; }"
             " @font-face { font-family: 'Kalam'; src: url('assets/fonts/kalam-latin-700-normal.woff2') format('woff2'); font-weight: 700; font-display: block; }")
BASE_CSS = """
    .ser { font-family: 'DMS', serif; font-weight: 400; line-height: 1.02; }
    .mono { font-family: 'Plex', monospace; font-weight: 700; letter-spacing: 0.04em; }
    .hand { font-family: 'Kalam', cursive; font-weight: 700; line-height: 1.05; color: var(--paper);
            text-shadow: 0 3px 0 rgba(14,36,24,0.95), 0 0 18px rgba(14,36,24,0.85); }
    .ctr { position: absolute; left: 108px; width: 820px; text-align: center; }
    .tag { display: inline-block; padding: 4px 14px 2px; border-radius: 8px; background: var(--orange); color: var(--jungle);
           font-family: 'Plex', monospace; font-weight: 700; font-size: 28px; letter-spacing: 0.1em; }
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} color: var(--paper); }}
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


def pop(sel, at, d=0.3, s0=0.5, rot=0):
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0}, rotation: {rot - 8} }}, '
            f'{{ opacity: 1, scale: 1, rotation: {rot}, duration: {d}, ease: "back.out(2.4)" }}, {r(at)});')


def out(sel, at, d=0.16):
    return f'    tl.to("{sel}", {{ opacity: 0, duration: {d}, ease: "power2.in" }}, {r(at)});'


# ================================================================== 1. BINOCULARS (one layer per patient shot)
for k, (cx, cy, dx, rad) in BINO.items():
    a, b = S[k], E_[k]
    add(f"bino{k}", a, b, """
    svg { position: absolute; left: 0; top: 0; }
    #ring { transform-origin: 50% 50%; }
""", f"""
    <svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">
      <defs><mask id="m"><rect width="{W}" height="{H}" fill="#fff"/>
        <circle cx="{cx - dx}" cy="{cy}" r="{rad}" fill="#000"/><circle cx="{cx + dx}" cy="{cy}" r="{rad}" fill="#000"/></mask>
        <radialGradient id="g"><stop offset="0.8" stop-color="#050E09" stop-opacity="0"/><stop offset="1" stop-color="#050E09" stop-opacity="0.35"/></radialGradient></defs>
      <rect id="dark" width="{W}" height="{H}" fill="rgba(5,14,9,0.86)" mask="url(#m)"/>
      <g id="ring" fill="none" stroke="rgba(216,199,158,0.55)" stroke-width="3">
        <circle cx="{cx - dx}" cy="{cy}" r="{rad + 4}"/><circle cx="{cx + dx}" cy="{cy}" r="{rad + 4}"/>
        <path d="M{cx - dx - rad - 4} {cy}h-34M{cx + dx + rad + 4} {cy}h34M{cx} {cy - rad - 40}v-34M{cx} {cy + rad + 40}v34" stroke="rgba(240,127,43,0.9)" stroke-width="5"/>
      </g>
      {'<rect id="redp" width="' + str(W) + '" height="' + str(H) + '" fill="rgba(229,56,59,0.32)" mask="url(#m)" opacity="0"/>' if k == "E" else ''}
    </svg>
""", f"""
    tl.fromTo("#ring", {{ scale: 1.12, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "power3.out", svgOrigin: "{cx} {cy}" }}, 0);
    tl.fromTo("#dark", {{ opacity: 0.6 }}, {{ opacity: 1, duration: 0.25 }}, 0);
""" + (f'    tl.to("#redp", {{ opacity: 1, duration: 0.18, yoyo: true, repeat: {int((b - a) / 0.36)}, ease: "sine.inOut" }}, 0.05);' if k == "E" else ""), z=3)

# ================================================================== 2. RANGEFINDER HUD (top band y 256-410, every patient shot)
hud_body, hud_js = [], []
for k in ("B", "C", "D", "E"):
    d, col, n = DIST[k]
    a = S[k]
    segs = "".join(f'<i style="background: {col if j < n else "rgba(216,199,158,0.25)"};"></i>' for j in range(10))
    l1 = '<b class="warn">&#9888; TERLALU DEKAT!</b>' if k == "E" else f'<span class="dot"></span>TEROPONG &middot; ZOOM {["2.0", "3.5", "6.0"][["B", "C", "D"].index(k)]}x'
    hud_body.append(f'    <div class="hud" id="h{k}"><div class="l1 mono">{l1}</div>'
                    f'<div class="l2 mono">JARAK <b style="color: {col};" id="n{k}">{d}</b><small>m</small></div><div class="seg">{segs}</div></div>')
    hud_js += [f'    tl.set("#h{k}", {{ opacity: 1 }}, {r(a)});',
               f'    tl.fromTo("#h{k} .l2", {{ opacity: 0, y: -10 }}, {{ opacity: 1, y: 0, duration: 0.18 }}, {r(a + 0.05)});',
               f'    tl.fromTo("#h{k} .seg i", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.12, stagger: 0.02, ease: "power2.out" }}, {r(a + 0.1)});',
               f'    tl.set("#h{k}", {{ opacity: 0 }}, {E_[k]});']
hud_js.append(f'    tl.to("#hE .warn", {{ backgroundColor: "#7A0E10", duration: 0.12, yoyo: true, repeat: 9, ease: "steps(1)" }}, {r(S["E"] + 0.1)});')
hud_js.append(f'    tl.to("#hE", {{ x: 6, duration: 0.05, yoyo: true, repeat: 7, ease: "none" }}, {r(S["E"] + 0.05)});')
add("hud", 0, E_["E"], """
    .hud { position: absolute; left: 228px; top: 294px; width: 580px; padding: 8px 0 12px; text-align: center; opacity: 0; border-radius: 18px;
           background: rgba(14,36,24,0.9); border: 2px solid rgba(216,199,158,0.55); box-shadow: 0 10px 26px rgba(0,0,0,0.4); }
    .l1 { font-size: 28px; color: var(--khaki); }
    .l1 .dot { display: inline-block; width: 16px; height: 16px; border-radius: 50%; background: var(--red); margin-right: 12px; vertical-align: 1px; }
    .l1 .warn { display: inline-block; padding: 2px 16px; border-radius: 8px; background: #D62828; color: #fff; font-size: 32px; }
    .l2 { margin-top: 2px; font-size: 50px; line-height: 1; color: var(--paper); }
    .l2 b { font-size: 62px; } .l2 small { font-size: 40px; margin-left: 6px; color: var(--khaki); }
    .seg { display: flex; justify-content: center; gap: 8px; margin-top: 8px; }
    .seg i { width: 44px; height: 16px; border-radius: 4px; transform-origin: 50% 100%; }
""", "\n".join(hud_body), "\n".join(hud_js), z=6)

# ================================================================== 3. HOOK TITLE (bottom block y 1006-1236: B, A1, C, A2)
T_TITLE_OUT = r(E_["A2"] - 0.2)
add("title", 0, E_["A2"], """
    #tc { position: absolute; left: 108px; top: 996px; width: 672px; padding: 14px 24px 18px; text-align: center; border-radius: 22px;
          background: rgba(14,36,24,0.94); border: 3px solid var(--khaki); box-shadow: 0 18px 40px rgba(0,0,0,0.45); }
    #tc .ser { margin-top: 6px; font-size: 54px; color: var(--paper); }
    #tc .ser i { color: var(--orange); }
""", """
    <div id="tc"><span class="tag">POV</span>
      <div class="ser" id="tl1">Bila patient tengah<br>tunggu tapi suka</div>
      <div class="ser" id="tl2"><i>tenung</i> orang...</div></div>
""", f"""
    tl.fromTo("#tc", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, 0.05);
    tl.fromTo("#tl1", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.22 }}, 0.15);
    tl.fromTo("#tl2", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.22 }}, 0.35);
    tl.to("#tc", {{ opacity: 0, y: 30, duration: 0.2, ease: "power2.in" }}, {T_TITLE_OUT});
""", z=7)

# ================================================================== 4. PHYSIO NOTES (right column x 636-928, physio head ends x ~580)
NOTES = {"A1": ('<span class="tag">MANGSA</span><div class="hand n">Fisio</div>', 0.06),
         "A2": ('<div class="hand n">Eh...?</div>', 0.05),
         "A3": ('<div class="hand n">Jangan<br>toleh...</div>', 0.04)}
add("notes", S["A1"], E_["A3"], """
    .note { position: absolute; left: 640px; top: 440px; width: 246px; text-align: left; opacity: 0; }
    .note .n { display: inline-block; margin-top: 8px; padding: 6px 18px 4px; border-radius: 10px; font-size: 54px; color: var(--ink); text-shadow: none;
               background: var(--paper); border-left: 8px solid var(--orange); box-shadow: 0 10px 24px rgba(0,0,0,0.45); }
""", "\n".join(f'    <div class="note" id="o{k}">{h}</div>' for k, (h, _) in NOTES.items()),
    "\n".join(pop(f"#o{k}", S[k] - S["A1"] + d, rot=-3) + "\n" + out(f"#o{k}", E_[k] - S["A1"] - 0.12) for k, (_, d) in NOTES.items()), z=7)

# ================================================================== 5. SPECIES CARD (C, y 448-640) and FIELD NOTE (D, y 452-640)
add("species", S["C"], E_["D"], """
    #card { position: absolute; left: 160px; top: 448px; width: 716px; display: flex; align-items: center; gap: 22px; padding: 16px 24px;
            border-radius: 18px; background: var(--paper); color: var(--ink); border: 4px solid var(--moss); box-shadow: 0 14px 30px rgba(0,0,0,0.45); opacity: 0; }
    #card .eye { flex: none; width: 104px; height: 104px; border-radius: 50%; background: var(--jungle); display: flex; align-items: center; justify-content: center; }
    #card .k { font: 700 28px 'Plex', monospace; letter-spacing: 0.1em; color: #B4530F; }
    #card .s1 { font-size: 54px; color: var(--jungle); }
    #card .s2 { font-style: italic; font-size: 34px; color: var(--moss); }
    #fn { position: absolute; left: 160px; top: 470px; width: 716px; text-align: center; opacity: 0; }
    #fn .hand { display: inline-block; padding: 8px 26px 6px; border-radius: 12px; font-size: 58px; color: var(--ink); text-shadow: none; background: var(--paper);
               border-left: 8px solid var(--orange); box-shadow: 0 10px 24px rgba(0,0,0,0.45); }
    #fn .hand b { color: #B4530F; }
""", """
    <div id="card"><div class="eye"><svg width="74" height="74" viewBox="0 0 24 24"><path d="M1.5 12s3.8-7 10.5-7 10.5 7 10.5 7-3.8 7-10.5 7S1.5 12 1.5 12z" fill="#F4ECD6"/>
      <circle cx="12" cy="12" r="4.2" fill="#2F5D3A"/><circle cx="12" cy="12" r="2" fill="#1B1A17"/><circle cx="13.3" cy="10.7" r="0.9" fill="#fff"/></svg></div>
      <div><div class="k">SPESIES DIKESAN</div><div class="ser s1">Pesakit Penenung</div><div class="ser s2">Patientus tenungensis</div></div></div>
    <div id="fn"><div class="hand"><b>Tak berkelip</b> langsung!</div></div>
""", f"""
    tl.fromTo("#card", {{ opacity: 0, rotation: -4, x: -60 }}, {{ opacity: 1, rotation: -1.5, x: 0, duration: 0.3, ease: "back.out(2)" }}, 0.12);
    tl.to("#card", {{ opacity: 0, duration: 0.15 }}, {r(E_["C"] - S["C"] - 0.15)});
    tl.fromTo("#fn", {{ opacity: 0, scale: 0.6, rotation: -6 }}, {{ opacity: 1, scale: 1, rotation: -2, duration: 0.25, ease: "back.out(2.4)" }}, {r(S["D"] - S["C"] + 0.03)});
    tl.to("#fn", {{ opacity: 0, duration: 0.1 }}, {r(E_["D"] - S["C"] - 0.08)});
""", z=7)

# ================================================================== 6. PAYOFF (F): stamp in the right column, line at the bottom
add("payoff", S["F"], BODY, """
    #st { position: absolute; left: 664px; top: 470px; width: 220px; padding: 10px 0 8px; text-align: center; border-radius: 14px; background: var(--red);
          color: #fff; font-size: 42px; border: 4px solid var(--paper); box-shadow: 0 12px 28px rgba(0,0,0,0.45); opacity: 0; }
    #sb { position: absolute; left: 108px; top: 1000px; width: 672px; padding: 14px 24px 18px; text-align: center; border-radius: 22px;
          background: var(--paper); color: var(--ink); border: 4px solid var(--moss); box-shadow: 0 16px 34px rgba(0,0,0,0.45); opacity: 0; }
    #sb .tag { background: var(--moss); color: var(--paper); }
    #sb .ser { margin-top: 6px; font-size: 56px; color: var(--jungle); }
    #sb .ser i { color: #B4530F; }
""", """
    <div id="st" class="ser">TERKEJUT!</div>
    <div id="sb"><span class="tag">FISIO</span><div class="ser">"Encik... giliran<br><i>lambat lagi</i> ye"</div></div>
""", f"""
    tl.fromTo("#st", {{ opacity: 0, scale: 2.2, rotation: 12 }}, {{ opacity: 1, scale: 1, rotation: -8, duration: 0.22, ease: "power4.out" }}, {r(T_STARTLE - S["F"] + 0.02)});
    tl.to("#st", {{ x: 5, duration: 0.04, yoyo: true, repeat: 5, ease: "none" }}, {r(T_STARTLE - S["F"] + 0.24)});
    tl.to("#st", {{ opacity: 0, scale: 0.8, duration: 0.15 }}, {r(T_TALK - S["F"] + 0.1)});
    tl.fromTo("#sb", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, {r(T_STARTLE - S["F"] + 0.32)});
    tl.to("#sb", {{ opacity: 0, duration: 0.15 }}, {r(BODY - S["F"] - 0.15)});
""", z=7)

# ================================================================== 7. END CARD (field-guide page)
add("endcard", BODY, TOTAL, """
    #e-bg { position: absolute; inset: 0; background: var(--paper); }
    #e-topo { position: absolute; inset: 0; opacity: 0.5; }
    #e-k { display: inline-block; font: 700 30px 'Plex', monospace; letter-spacing: 0.14em; color: #B4530F; }
    #e-q { display: inline-block; font-size: 92px; color: var(--jungle); white-space: nowrap; }
    #e-h { display: inline-block; font-size: 52px; color: #B4530F; text-shadow: none; white-space: nowrap; }
    #e-s { display: inline-block; font-style: italic; font-size: 46px; color: var(--moss); white-space: nowrap; }
    #e-brand { display: inline-flex; align-items: center; gap: 18px; padding: 14px 26px 14px 16px; border-radius: 20px; background: #fff;
               border: 4px solid var(--moss); white-space: nowrap; }
    #e-brand img { width: 86px; height: 85px; border-radius: 14px; }
    #e-brand span { font-size: 40px; line-height: 1.05; color: var(--jungle); text-align: left; }
    #e-wa { display: inline-block; padding: 12px 26px 10px; border-radius: 18px; background: var(--jungle); color: var(--paper); font-size: 46px; white-space: nowrap; }
    #e-wa i { font-style: normal; font: 700 28px 'Plex', monospace; color: var(--orange); letter-spacing: 0.12em; margin-right: 12px; vertical-align: 8px; }
    #e-loc { display: inline-block; font: 700 30px 'Plex', monospace; letter-spacing: 0.06em; line-height: 1.3; color: var(--jungle); white-space: nowrap; }
""", f"""
    <div id="e-bg"></div>
    <svg id="e-topo" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{''.join(f'<path d="M-40 {y} C 240 {y - 120}, 560 {y + 140}, 1120 {y - 60}" fill="none" stroke="#B9A97F" stroke-width="3"/>' for y in range(140, 1920, 150))}</svg>
    <div class="ctr" style="top: 300px;"><div id="e-k">NOTA LAPANGAN</div></div>
    <div class="ctr" style="top: 360px;"><div id="e-q" class="ser">Tunggu giliran?</div></div>
    <div class="ctr" style="top: 480px;"><div id="e-h" class="hand">Relaks je, tak payah tenung</div></div>
    <div class="ctr" style="top: 580px;"><div id="e-s" class="ser">Fisio kami layan dengan senyuman</div></div>
    <div class="ctr" style="top: 700px;"><div id="e-brand" class="ser"><img src="assets/logo_urban.png" alt=""><span>Urban Sports &amp;<br>Rehab Centre</span></div></div>
    <div class="ctr" style="top: 870px;"><div id="e-wa" class="ser"><i>WHATSAPP</i>017-800 8083</div></div>
    <div class="ctr" style="top: 980px;"><div id="e-loc">TAMAN MOUNT AUSTIN<br>JOHOR BAHRU</div></div>
""", """
    tl.fromTo("#e-bg", { opacity: 0 }, { opacity: 1, duration: 0.2 }, 0);
    tl.fromTo("#e-topo", { opacity: 0 }, { opacity: 0.5, duration: 0.3 }, 0.1);
    tl.fromTo("#e-k", { opacity: 0, y: -10 }, { opacity: 1, y: 0, duration: 0.2 }, 0.1);
    tl.fromTo("#e-q", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.15);
    tl.fromTo("#e-h", { opacity: 0, scale: 0.6, rotation: -6 }, { opacity: 1, scale: 1, rotation: -2, duration: 0.3, ease: "back.out(2.4)" }, 0.35);
    tl.fromTo("#e-s", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.5);
    tl.fromTo("#e-brand", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, 0.55);
    tl.fromTo("#e-wa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 0.65);
    tl.fromTo("#e-loc", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.75);
    tl.to("#e-wa", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.1);
""", z=8)

# ================================================================== SFX (Sonniss GDC premium + house set)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("uizoom", S["B"], 0.4), ("lens", S["B"] + 0.05, 0.45), ("beep", S["B"] + 0.35, 0.22), ("swish", 0.1, 0.22), ("pop", 0.35, 0.22),
        ("typing", S["A1"], 0.32), ("pop", S["A1"] + 0.1, 0.26),
        ("uizoom", S["C"], 0.4), ("lens", S["C"] + 0.05, 0.45), ("beep", S["C"] + 0.3, 0.22), ("beep", S["C"] + 0.6, 0.22), ("pen", S["C"] + 0.12, 0.5),
        ("typing", S["A2"], 0.3), ("pop", S["A2"] + 0.08, 0.26),
        ("uizoom", S["D"], 0.4), ("lens", S["D"] + 0.05, 0.45)] + \
       [("beep", S["D"] + 0.25 + 0.22 * j, 0.24) for j in range(4)] + [("pop", S["D"] + 0.15, 0.24),
        ("typing", S["A3"], 0.32), ("pop", S["A3"] + 0.04, 0.26),
        ("braam", S["E"], 0.30), ("stinger", S["E"] + 0.02, 0.32), ("heart", S["E"] + 0.15, 0.6)] + \
       [("hbeep", S["E"] + 0.1 + 0.12 * j, 0.3) for j in range(10)] + \
       [("toonhit", T_STARTLE, 0.42), ("whistle_dn", T_STARTLE + 0.25, 0.3), ("pop", T_TALK - 0.05, 0.26), ("kalimba", T_TALK + 0.4, 0.3),
        ("whoosh_a", BODY - 0.05, 0.3), ("pen", BODY + 0.35, 0.4), ("pop", BODY + 0.55, 0.26), ("notif", BODY + 0.65, 0.3), ("twinkle", BODY + 2.1, 0.22)]
sfx_tags, lanes_end = [], []
for n, (f, t_pic, vol) in enumerate(sorted(CUES, key=lambda c: c[1])):
    start = r(max(0.0, t_pic + 1 / FPS - info[f]["peak"]))
    dur = r(min(info[f]["dur"], TOTAL - start))
    if f == "typing":         # keys only while we see him typing
        sg = next(SEG[k] for k in ORDER if SEG[k]["start"] <= t_pic + 1e-3 < SEG[k]["start"] + SEG[k]["dur"])
        dur = r(min(dur, sg["start"] + sg["dur"] - start + 0.03))
    lane = next((i for i, e in enumerate(lanes_end) if e <= start), None)
    if lane is None:
        lanes_end.append(0); lane = len(lanes_end) - 1
    lanes_end[lane] = start + dur
    sfx_tags.append(f'      <audio id="sfx{n:02d}" class="clip" src="assets/sfx/{f}.wav" data-start="{start}" data-duration="{dur}" data-volume="{vol}" '
                    f'data-track-index="{20 + lane}" data-audio-group="sfx"></audio>')

# ================================================================== ROOT
SRC_OF = {"A1": "A", "A2": "A", "A3": "A"}
TR = json.load(open(os.path.join(HERE, "track_WA0021.json")))


def head_c(src):
    k = min(range(len(TR)), key=lambda i: abs(TR[i]["t"] - src))
    bs = [h["box"] for h in TR[k]["heads"] if h["box"][2] - h["box"][0] > 120]
    b = max(bs, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
    return int((b[0] + b[2]) / 2), int((b[1] + b[3]) / 2)


vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    ox, oy = head_c(s["src"] + s["dur"] / 2)
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/WA0021.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="false" data-volume="0" muted playsinline></video>
      </div>''')
    z1 = 1.05 if k in BINO else 1.02
    if k != "F":
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1 }}, {{ scale: {z1}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if k == "E":
        js.append(f'tl.to("#w{i}", {{ x: 8, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {s["start"]});')
    if k == "F":
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.12, ease: "power3.out", immediateRender: false }}, {r(T_STARTLE)});')
        js.append(f'tl.to("#w{i}", {{ scale: 1.03, duration: 0.5, ease: "power2.inOut" }}, {r(T_STARTLE + 0.4)});')

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.5}, {"t": r(S["E"] - 0.1), "v": 0.5}, {"t": r(S["E"] + 0.1), "v": 0.18}, {"t": r(T_STARTLE + 0.3), "v": 0.18},
    {"t": r(T_STARTLE + 0.7), "v": 0.5}, {"t": r(BODY - 0.1), "v": 0.5}, {"t": r(BODY + 0.3), "v": 0.62}, {"t": r(TOTAL - 0.9), "v": 0.62},
    {"t": r(TOTAL - 0.05), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/investigations.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0E2418; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 236px; width: 60px; height: 60px; z-index: 7; border-radius: 12px; background: #fff; border: 3px solid #D8C79E; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 9; font: 700 44px Plex, monospace; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("segs", [(k, SEG[k]["start"], SEG[k]["dur"]) for k in ORDER], "startle", T_STARTLE, "talk", T_TALK)

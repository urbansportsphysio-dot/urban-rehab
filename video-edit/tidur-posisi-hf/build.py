"""HyperFrames project generator: "3 posisi tidur" tips reel (Urban Sports & Rehab Centre, physio talking head + bed demos).

Look (new, unlike every earlier video): "night-mode sleep app". Deep indigo glass cards with a lavender hairline, moonlight
yellow accents, soft pink for pain, mint for "betul"; Fraunces italic (soft serif) for titles, Nunito 900 (rounded) for UI and
kinetic captions; line-art sleeping figures that draw themselves; a pillow-height gauge; a digital alarm opens the video.

Faces: every graphic sits outside the head box of its segment (heads.json, MediaPipe mask union every 0.25 s; patient's
head from the tiled tracker). Safe zone x 0.10-0.86, y 0.12-0.72, centre x 0.48 (518 px).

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


# ------------------------------------------------------------------ edit
EDL = json.load(open(os.path.join(HERE, "edl_snapped.json")))
HEADS = json.load(open(os.path.join(HERE, "heads.json")))
SEG, t = [], 0.0
for s in EDL:
    SEG.append(dict(clip=s["clip"], src=s["in"], out=s["out"], start=r(t), dur=r(s["out"] - s["in"]))); t += s["out"] - s["in"]
BODY = r(t)
END = 3.6
TOTAL = r(BODY + END)
WORDS = json.load(open(os.path.join(HERE, "words.json")))
# transcript fixes (clip, src start) -> text; "" drops the word.  Flagged to the client.
FIX = {("WA0008", 8.04): "posisi", ("WA0009", 5.18): "ringankan", ("WA0010", 2.76): "baring", ("WA0010", 3.88): "bantal",
       ("WA0012", 8.7): "Centre", ("WA0013", 1.9): "appointment", ("WA0013", 3.38): "dan", ("WA0013", 3.66): ""}


PROPER = {"urban": "Urban", "sports": "Sports", "centre": "Centre"}


def film_words():
    out = []
    for i, s in enumerate(SEG):
        for w in WORDS[s["clip"]]:
            mid = (w["s"] + w["e"]) / 2
            if s["src"] <= mid <= s["out"]:
                txt = FIX.get((s["clip"], w["s"]), w["w"])
                txt = re.sub(r"[,.!?]", "", txt).strip()
                txt = PROPER.get(txt.lower(), txt.lower())
                if txt.startswith("-") and out and out[-1]["seg"] == i:      # "tengah" + "-tengah"
                    out[-1]["w"] += txt; out[-1]["e"] = r(s["start"] + min(w["e"], s["out"]) - s["src"]); continue
                if txt:
                    a = max(w["s"], s["src"]); b = min(w["e"], s["out"])
                    out.append(dict(w=txt, s=r(s["start"] + a - s["src"]), e=r(s["start"] + b - s["src"]), seg=i, raw=w["w"], src=w["s"]))
    return out


FW = film_words()


def wt(word, seg=None, k=0, end=False):
    """film time of the k-th occurrence of `word` (raw transcript text, case-insensitive) [in segment seg]"""
    hits = [w for w in FW if re.sub(r"[,.!?]", "", w["raw"]).lower() == word.lower() and (seg is None or w["seg"] == seg)]
    return hits[k]["e" if end else "s"]


T1, T_P1, T_P2, T_P3, T_P3B, T_CTA, T_CTA2 = (SEG[i]["start"] for i in (1, 2, 3, 4, 5, 6, 7))
T_VOICE = FW[0]["s"]

# ------------------------------------------------------------------ look
ROOT_CSS = ("--night: #0E1033; --deep: #1B1A55; --lav: #B9B4FF; --moon: #FFD98A; --pink: #FF7AA2; --mint: #6EF2C2; --white: #F7F5FF;"
            " --line: rgba(185,180,255,0.5);")
FONT_FACE = ("@font-face { font-family: 'Fraunces'; src: url('assets/fonts/Fraunces-800i.woff2') format('woff2'); font-weight: 800; font-style: italic; font-display: block; }"
             " @font-face { font-family: 'Fraunces'; src: url('assets/fonts/Fraunces-700.woff2') format('woff2'); font-weight: 700; font-style: normal; font-display: block; }"
             " @font-face { font-family: 'Nunito'; src: url('assets/fonts/Nunito-800.woff2') format('woff2'); font-weight: 800; font-display: block; }"
             " @font-face { font-family: 'Nunito'; src: url('assets/fonts/Nunito-900.woff2') format('woff2'); font-weight: 900; font-display: block; }")
BASE_CSS = f"""
    .ctr {{ position: absolute; left: 108px; width: 820px; text-align: center; }}
    .glass {{ display: inline-block; background: linear-gradient(160deg, rgba(40,37,108,0.92), rgba(14,16,51,0.92)); border: 2px solid var(--line);
             border-radius: 34px; box-shadow: 0 18px 44px rgba(5,6,25,0.5), inset 0 1px 0 rgba(255,255,255,0.18); color: var(--white); }}
    .ser {{ font-family: 'Fraunces', serif; font-style: italic; font-weight: 800; line-height: 1.02; letter-spacing: -0.01em; }}
    .ui {{ font-family: 'Nunito', sans-serif; font-weight: 900; }}
    .tag {{ display: inline-block; padding: 6px 22px 4px; border-radius: 999px; background: var(--moon); color: var(--night);
            font: 900 30px Nunito, sans-serif; letter-spacing: 0.14em; }}
    .moon-t {{ color: var(--moon); }} .pink-t {{ color: var(--pink); }} .mint-t {{ color: var(--mint); }} .lav-t {{ color: var(--lav); }}
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'Nunito', sans-serif; color: var(--white); }}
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
FX_ONLY = ("trans",)


def add(name, a, b, css, body, js, z=5):
    SC.append((name, r(a), r(b - a), z))
    p = os.path.join(PROJ, "compositions", f"{name}.html"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(scene(name, r(b - a), css, body, js))
    if name in FX_ONLY:
        hide = "\n    .ui, .ser, .tag, .glass, .star { visibility: hidden !important; }"
        open(p.replace(".html", "_fx.html"), "w").write(scene(name, r(b - a), css + hide, body, js))


def rel(t0, t):
    return r(t - t0)


ICON = {
    "alarm": '<svg viewBox="0 0 64 64" width="58" height="58"><g fill="none" stroke="#0E1033" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">'
             '<circle cx="32" cy="35" r="19"/><path d="M32 24v12l8 5"/><path d="M10 16l9-7M54 16l-9-7"/><path d="M18 54l-4 5M46 54l4 5"/></g></svg>',
    "moon": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><path d="M44 8a26 26 0 1 0 14 40A22 22 0 0 1 44 8z" fill="#FFD98A"/></svg>',
    "check": '<svg viewBox="0 0 40 40" width="34" height="34"><circle cx="20" cy="20" r="18" fill="#6EF2C2"/>'
             '<path d="M11 21l6 6 12-13" fill="none" stroke="#0E1033" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "cross": '<svg viewBox="0 0 40 40" width="34" height="34"><circle cx="20" cy="20" r="18" fill="#FF7AA2"/>'
             '<path d="M13 13l14 14M27 13L13 27" stroke="#0E1033" stroke-width="5" stroke-linecap="round"/></svg>',
    "cal": '<svg viewBox="0 0 48 48" width="46" height="46"><g fill="none" stroke="#0E1033" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">'
           '<rect x="6" y="10" width="36" height="32" rx="6"/><path d="M6 20h36M16 5v9M32 5v9"/><path d="M16 30l5 5 10-10"/></g></svg>',
    "bell": '<svg viewBox="0 0 48 48" width="40" height="40"><g fill="none" stroke="#0E1033" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M12 34V22a12 12 0 0 1 24 0v12l4 4H8z"/><path d="M20 42a4 4 0 0 0 8 0"/></g></svg>',
}
FIG = 'fill="none" stroke="#F7F5FF" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"'

# ================================================================== 1. HOOK (alarm notification -> "Bangun pagi... SAKIT LEHER / PINGGANG")
T_BANGUN, T_LEHER, T_PING = wt("bangun"), wt("leher"), wt("pinggang")
add("hook", 0, T1, """
    #nt { padding: 20px 30px 20px 22px; display: inline-flex; align-items: center; gap: 22px; text-align: left; opacity: 0; }
    #nt .ic { width: 92px; height: 92px; border-radius: 24px; background: var(--moon); display: flex; align-items: center; justify-content: center; }
    #nt .k { font: 900 28px Nunito, sans-serif; letter-spacing: 0.16em; color: var(--lav); }
    #nt .v { font: 900 52px Nunito, sans-serif; line-height: 1.0; margin-top: 4px; }
    #nt .n { font: 800 30px Nunito, sans-serif; color: var(--lav); margin-left: 18px; align-self: flex-start; margin-top: 8px; }
    #h1 { display: inline-block; font-size: 66px; color: var(--white); text-shadow: 0 6px 24px rgba(5,6,25,0.8); opacity: 0; }
    .pain { display: inline-block; margin: 0 8px; padding: 10px 26px 8px; border-radius: 999px; background: var(--pink); color: var(--night);
            font: 900 42px Nunito, sans-serif; letter-spacing: 0.03em; box-shadow: 0 10px 30px rgba(255,122,162,0.45); opacity: 0; }
""", f"""
    <div class="ctr" style="top: 930px;"><div id="nt" class="glass"><div class="ic" id="nt-i">{ICON['alarm']}</div>
      <div><div class="k">ALARM</div><div class="v">7:00 PAGI</div></div><div class="n">sekarang</div></div></div>
    <div class="ctr" style="top: 915px;"><div id="h1" class="ser">Bangun pagi<span class="moon-t">...</span></div></div>
    <div class="ctr" style="top: 1030px;"><span id="c1" class="pain">SAKIT LEHER</span><span id="c2" class="pain">SAKIT PINGGANG</span></div>
""", f"""
    tl.fromTo("#nt", {{ opacity: 0, y: -50, scale: 0.92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)" }}, 0.02);
    tl.to("#nt-i", {{ rotation: 14, duration: 0.06, yoyo: true, repeat: 13, ease: "none" }}, 0.05);
    tl.to("#nt", {{ opacity: 0, y: -30, duration: 0.22, ease: "power2.in" }}, {r(T_BANGUN - 0.3)});
    tl.fromTo("#h1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, {r(T_BANGUN - 0.05)});
    tl.fromTo("#c1", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, {r(T_LEHER - 0.05)});
    tl.to("#c1", {{ x: 6, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {r(T_LEHER + 0.28)});
    tl.fromTo("#c2", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, {r(T_PING - 0.05)});
    tl.to("#c2", {{ x: 6, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {r(T_PING + 0.28)});
    tl.to(["#h1", "#c1", "#c2"], {{ opacity: 0, y: 20, duration: 0.2, ease: "power2.in" }}, {r(T1 - 0.2)});
""")

# ================================================================== 2. "3 POSISI TIDUR" (tiles preview)
T_TIGA, T_SELESA = wt("tiga"), wt("selesa")
TILES = [  # mini line icons for the three positions
    '<svg viewBox="0 0 200 80" width="190" height="76"><path d="M14 66h172" stroke="#B9B4FF" stroke-width="6" stroke-linecap="round" opacity="0.5"/>'
    '<circle cx="34" cy="44" r="12" fill="none" stroke="#F7F5FF" stroke-width="7"/><path d="M50 50h60l26-18 26 22" ' + FIG.replace('10', '7') + '/>'
    '<ellipse cx="136" cy="54" rx="22" ry="9" fill="#FFD98A"/></svg>',
    '<svg viewBox="0 0 200 80" width="190" height="76"><path d="M14 66h172" stroke="#B9B4FF" stroke-width="6" stroke-linecap="round" opacity="0.5"/>'
    '<circle cx="34" cy="42" r="12" fill="none" stroke="#F7F5FF" stroke-width="7"/><path d="M50 48h60l30-16 28 18M110 52l28 4 28 2" ' + FIG.replace('10', '7') + '/>'
    '<ellipse cx="140" cy="45" rx="12" ry="7" fill="#FFD98A"/></svg>',
    '<svg viewBox="0 0 200 80" width="190" height="76"><path d="M14 66h172" stroke="#B9B4FF" stroke-width="6" stroke-linecap="round" opacity="0.5"/>'
    '<rect x="22" y="48" width="56" height="14" rx="7" fill="#FFD98A"/><circle cx="50" cy="34" r="13" fill="none" stroke="#F7F5FF" stroke-width="7"/>'
    '<path d="M66 40h110" ' + FIG.replace('10', '7') + '/></svg>']
add("three", T1, T_P1, """
    #three { display: inline-flex; align-items: center; gap: 26px; padding: 10px 40px 18px 34px; opacity: 0; }
    #n3 { font-size: 190px; color: var(--moon); text-shadow: 0 0 40px rgba(255,217,138,0.55); line-height: 0.95; }
    #t3 { text-align: left; }
    #t3 .a { font: 900 58px Nunito, sans-serif; letter-spacing: 0.02em; line-height: 1.0; }
    #t3 .b { font-size: 42px; color: var(--lav); margin-top: 8px; opacity: 0; }
    .tile { display: inline-block; margin: 0 6px; padding: 10px 10px 6px; border-radius: 26px; opacity: 0; }
""", f"""
    <div class="ctr" style="top: 900px;"><div id="three" class="glass"><div id="n3" class="ser">3</div>
      <div id="t3"><div class="a">POSISI TIDUR</div><div id="t3b" class="b ser">untuk tidur lebih selesa</div></div></div></div>
    <div class="ctr" style="top: 1135px;">{''.join(f'<div class="tile glass" id="tl{k}">{s}</div>' for k, s in enumerate(TILES))}</div>
""", f"""
    tl.fromTo("#three", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }}, {rel(T1, T_TIGA - 0.08)});
    tl.fromTo("#n3", {{ scale: 1.6, rotation: -12 }}, {{ scale: 1, rotation: 0, duration: 0.5, ease: "elastic.out(1, 0.5)" }}, {rel(T1, T_TIGA - 0.08)});
""" + "".join(f'    tl.fromTo("#tl{k}", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, {rel(T1, T_TIGA + 0.55 + 0.22 * k)});\n' for k in range(3)) + f"""
    tl.fromTo("#t3b", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {rel(T1, min(T_SELESA - 0.3, T_P1 - 0.9))});
    tl.to(["#three", ".tile"], {{ opacity: 0, y: 24, duration: 0.2, ease: "power2.in" }}, {rel(T1, T_P1 - 0.22)});
""")


# ================================================================== 3-5. POSITIONS (card on top, figure draws itself)
def pos_card(num, title, sub, svg):
    return f"""
    <div class="ctr" style="top: 300px;"><div id="card" class="glass">
      <div class="tag">POSISI 0{num}</div>
      <div class="ttl ser">{title}</div>
      <div class="sub">{sub}</div>
      {svg}
    </div></div>"""


POS_CSS = """
    #card { width: 780px; padding: 24px 30px 18px; opacity: 0; }
    .ttl { font-size: 68px; margin-top: 12px; }
    .sub { font: 900 38px Nunito, sans-serif; color: var(--moon); margin-top: 6px; }
    #card svg.fig { display: block; margin: 10px auto 0; }
    .ptr { position: absolute; padding: 6px 20px 4px; border-radius: 999px; background: var(--moon); color: var(--night); font: 900 32px Nunito, sans-serif;
           letter-spacing: 0.08em; opacity: 0; box-shadow: 0 8px 26px rgba(5,6,25,0.5); }
    .ptr i { position: absolute; left: 50%; top: 100%; width: 4px; height: 70px; margin-left: -2px; background: var(--moon); border-radius: 2px; }
    .ring { position: absolute; border: 5px dashed var(--moon); border-radius: 50%; opacity: 0; }
"""


def card_in(t0, t_card, draw=True):
    return (f'    tl.fromTo("#card", {{ opacity: 0, y: -40, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.6)" }}, {rel(t0, t_card)});\n' +
            (f'    tl.fromTo(".draw", {{ strokeDashoffset: 600 }}, {{ strokeDashoffset: 0, duration: 0.9, ease: "power2.out", stagger: 0.12 }}, {rel(t0, t_card + 0.25)});\n' if draw else ""))


# --- P1: baring terlentang + bantal bawah lutut
T1_BANTAL, T1_TULANG = wt("bantal", 2), wt("tulang", 2)
SVG1 = f"""<svg class="fig" viewBox="0 0 640 170" width="640" height="170">
      <rect x="10" y="134" width="620" height="16" rx="8" fill="rgba(185,180,255,0.22)"/>
      <ellipse cx="72" cy="122" rx="54" ry="14" fill="rgba(185,180,255,0.55)"/>
      <circle class="draw" cx="80" cy="92" r="24" {FIG} stroke-dasharray="600"/>
      <path class="draw" d="M108 106 L330 114 L430 70 L560 114 L592 98" {FIG} stroke-dasharray="600"/>
      <path id="spine" d="M112 106 L326 114" fill="none" stroke="#FF7AA2" stroke-width="7" stroke-linecap="round" stroke-dasharray="14 12" opacity="0"/>
      <ellipse id="kp" cx="432" cy="110" rx="62" ry="22" fill="#FFD98A"/>
      <g id="lbl1" opacity="0"><text x="215" y="64" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="30" fill="#6EF2C2">tekanan &#8595;</text></g>
    </svg>"""
add("p1", T_P1, T_P2, POS_CSS, pos_card(1, "Baring terlentang", "+ bantal bawah lutut", SVG1) + """
    <div id="pt1" class="ptr" style="left: 300px; top: 985px;">BANTAL<i></i></div>""",
    card_in(T_P1, T_P1 + 0.12) + f"""
    tl.fromTo("#kp", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.4, ease: "back.out(2.6)" }}, {rel(T_P1, T1_BANTAL - 0.05)});
    tl.fromTo("#pt1", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, {rel(T_P1, T1_BANTAL)});
    tl.to("#pt1", {{ y: 10, duration: 0.35, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {rel(T_P1, T1_BANTAL + 0.35)});
    tl.to("#pt1", {{ opacity: 0, duration: 0.2 }}, {rel(T_P1, T1_TULANG - 0.6)});
    tl.fromTo("#spine", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {rel(T_P1, T1_TULANG - 0.9)});
    tl.to("#spine", {{ attr: {{ stroke: "#6EF2C2" }}, duration: 0.3 }}, {rel(T_P1, T1_TULANG)});
    tl.fromTo("#lbl1", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {rel(T_P1, T1_TULANG)});
    tl.to("#card", {{ opacity: 0, y: -30, duration: 0.22, ease: "power2.in" }}, {rel(T_P1, T_P2 - 0.25)});
""")

# --- P2: baring mengiring + bantal di celah lutut
T2_MENG, T2_BANTAL, T2_TULANG, T2_LUTUT = wt("mengiring", 3), wt("kaki", 3), wt("tulang", 3), wt("lutut", 3, k=1)
SVG2 = f"""<svg class="fig" viewBox="0 0 640 170" width="640" height="170">
      <rect x="10" y="144" width="620" height="16" rx="8" fill="rgba(185,180,255,0.22)"/>
      <ellipse cx="70" cy="128" rx="54" ry="14" fill="rgba(185,180,255,0.55)"/>
      <circle class="draw" cx="80" cy="96" r="24" {FIG} stroke-dasharray="600"/>
      <path class="draw" d="M108 108 L322 112 L430 80 L548 112" {FIG} stroke-dasharray="600"/>
      <path class="draw" d="M322 118 L428 132 L552 136" {FIG} stroke-dasharray="600" opacity="0.7"/>
      <ellipse id="kp" cx="430" cy="106" rx="40" ry="17" fill="#FFD98A"/>
      <g id="ck1" opacity="0"><text x="215" y="70" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="28" fill="#6EF2C2">&#10003; tulang belakang</text></g>
      <g id="ck2" opacity="0"><text x="520" y="52" text-anchor="middle" font-family="Nunito" font-weight="900" font-size="28" fill="#6EF2C2">&#10003; lutut</text></g>
    </svg>"""
add("p2", T_P2, T_P3, POS_CSS, pos_card(2, "Baring mengiring", "+ bantal di celah lutut", SVG2) + """
    <div id="pt2" class="ptr" style="left: 250px; top: 975px;">BANTAL<i></i></div>""",
    card_in(T_P2, T_P2 + 0.12) + f"""
    tl.fromTo("#kp", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.4, ease: "back.out(2.6)" }}, {rel(T_P2, T2_BANTAL - 0.05)});
    tl.fromTo("#pt2", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, {rel(T_P2, T2_BANTAL)});
    tl.to("#pt2", {{ y: 10, duration: 0.35, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {rel(T_P2, T2_BANTAL + 0.35)});
    tl.to("#pt2", {{ opacity: 0, duration: 0.2 }}, {rel(T_P2, T2_TULANG - 0.4)});
    tl.fromTo("#ck1", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {rel(T_P2, T2_TULANG)});
    tl.fromTo("#ck2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {rel(T_P2, T2_LUTUT)});
    tl.to("#card", {{ opacity: 0, y: -30, duration: 0.22, ease: "power2.in" }}, {rel(T_P2, T_P3 - 0.25)});
""")

# --- P3: bantal leher (pillow-height gauge + head on pillow)
T3_TINGGI, T3_RENDAH = wt("tinggi", 5), wt("rendah", 5)
T3_OK = r(wt("sangat", 5, k=1, end=True) + 0.1)
PIL = {"ok": (124, 26, 100), "hi": (80, 70, 56), "lo": (144, 6, 120)}   # pillow top y, height, head cy


def pil(state):
    y, h, cy = PIL[state]
    return f'attr: {{ y: {y}, height: {h} }}', f'attr: {{ cy: {cy} }}', f'attr: {{ y1: {cy + 10} }}'


SVG3 = f"""<svg class="fig" viewBox="0 0 640 170" width="520" height="138">
      <rect x="10" y="150" width="620" height="14" rx="7" fill="rgba(185,180,255,0.22)"/>
      <rect id="pw" x="120" y="124" width="150" height="26" rx="13" fill="#FFD98A"/>
      <circle id="hd" cx="196" cy="100" r="24" {FIG}/>
      <line id="nk" x1="218" y1="110" x2="300" y2="110" {FIG}/>
      <path d="M300 110 L560 110" {FIG}/>
    </svg>"""
add("p3", T_P3, T_CTA, POS_CSS + """
    #gauge { position: relative; width: 660px; height: 108px; margin: 10px auto 0; }
    #gauge .z { position: absolute; top: 0; height: 44px; border-radius: 22px; font: 900 28px Nunito, sans-serif; letter-spacing: 0.06em;
                line-height: 44px; color: var(--night); text-align: center; }
    #zl { left: 0; width: 210px; background: #FF9DBA; } #zm { left: 220px; width: 220px; background: #C9F7E6; }
    #zr { left: 450px; width: 210px; background: #FF9DBA; }
    #knob { position: absolute; left: 300px; top: 50px; width: 60px; height: 56px; border-radius: 28px; background: var(--white); border: 5px solid var(--moon);
            box-shadow: 0 6px 18px rgba(5,6,25,0.5); display: flex; align-items: center; justify-content: center; }
    #knob .x, #knob .c { position: absolute; opacity: 0; }
""", pos_card(3, "Bantal leher", "tak tinggi, tak rendah", SVG3.replace('</svg>', '</svg>') + """
      <div id="gauge"><div class="z" id="zl">RENDAH</div><div class="z" id="zm">NGAM</div><div class="z" id="zr">TINGGI</div>
        <div id="knob"><span class="x" id="kx">""" + ICON["cross"] + """</span><span class="c" id="kc">""" + ICON["check"] + """</span></div></div>"""),
    card_in(T_P3, T_P3 + 0.12, draw=False) + f"""
    tl.to("#knob", {{ x: 225, duration: 0.35, ease: "power3.out" }}, {rel(T_P3, T3_TINGGI - 0.05)});
    tl.to("#pw", {{ {pil('hi')[0]}, duration: 0.35, ease: "power3.out" }}, {rel(T_P3, T3_TINGGI - 0.05)});
    tl.to("#hd", {{ {pil('hi')[1]}, duration: 0.35, ease: "power3.out" }}, {rel(T_P3, T3_TINGGI - 0.05)});
    tl.to("#nk", {{ {pil('hi')[2]}, duration: 0.35, ease: "power3.out" }}, {rel(T_P3, T3_TINGGI - 0.05)});
    tl.fromTo("#kx", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(3)" }}, {rel(T_P3, T3_TINGGI + 0.3)});
    tl.to("#knob", {{ x: -225, duration: 0.4, ease: "power3.out" }}, {rel(T_P3, T3_RENDAH - 0.08)});
    tl.to("#pw", {{ {pil('lo')[0]}, duration: 0.4, ease: "power3.out" }}, {rel(T_P3, T3_RENDAH - 0.08)});
    tl.to("#hd", {{ {pil('lo')[1]}, duration: 0.4, ease: "power3.out" }}, {rel(T_P3, T3_RENDAH - 0.08)});
    tl.to("#nk", {{ {pil('lo')[2]}, duration: 0.4, ease: "power3.out" }}, {rel(T_P3, T3_RENDAH - 0.08)});
    tl.to("#knob", {{ x: 0, duration: 0.45, ease: "back.out(1.6)" }}, {rel(T_P3, T3_OK)});
    tl.to("#pw", {{ {pil('ok')[0]}, duration: 0.45, ease: "back.out(1.6)" }}, {rel(T_P3, T3_OK)});
    tl.to("#hd", {{ {pil('ok')[1]}, duration: 0.45, ease: "back.out(1.6)" }}, {rel(T_P3, T3_OK)});
    tl.to("#nk", {{ {pil('ok')[2]}, duration: 0.45, ease: "back.out(1.6)" }}, {rel(T_P3, T3_OK)});
    tl.to("#kx", {{ opacity: 0, duration: 0.1 }}, {rel(T_P3, T3_OK)});
    tl.fromTo("#kc", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {rel(T_P3, T3_OK + 0.35)});
    tl.to("#zm", {{ backgroundColor: "#6EF2C2", duration: 0.2 }}, {rel(T_P3, T3_OK + 0.35)});
    tl.to("#card", {{ opacity: 0, y: -30, duration: 0.22, ease: "power2.in" }}, {rel(T_P3, T_CTA - 0.25)});
""")

# progress pill (top-right) through the three positions
add("prog", T_P1, T_CTA, """
    #pg { position: absolute; left: 706px; top: 236px; padding: 8px 18px 8px 14px; display: flex; align-items: center; gap: 10px; border-radius: 999px; opacity: 0; }
    #pg b { font: 900 28px Nunito, sans-serif; letter-spacing: 0.12em; color: var(--lav); }
    #pg i { width: 18px; height: 18px; border-radius: 50%; background: rgba(185,180,255,0.3); display: inline-block; }
""", f"""
    <div id="pg" class="glass">{ICON['moon'].format(s=30)}<b>POSISI</b><i id="d0"></i><i id="d1"></i><i id="d2"></i></div>
""", f"""
    tl.fromTo("#pg", {{ opacity: 0, x: 30 }}, {{ opacity: 1, x: 0, duration: 0.3 }}, 0.1);
""" + "".join(f'    tl.to("#d{k}", {{ backgroundColor: "#FFD98A", scale: 1.25, duration: 0.25, ease: "back.out(3)" }}, {rel(T_P1, tt + 0.1)});\n'
              for k, tt in enumerate((T_P1, T_P2, T_P3))) + f"""
    tl.to("#pg", {{ opacity: 0, duration: 0.2 }}, {rel(T_P1, T_CTA - 0.22)});
""")

# ================================================================== 6. CTA (masih sakit? -> klinik card; book appointment + follow)
T_STILL, T_DATANG, T_ASSESS, T_RAWATAN = wt("still"), wt("datang"), wt("assessment"), wt("rawatan")
T_BOOK, T_TEKAN, T_FOLLOW, T_ACC, T_TIPS = wt("book"), wt("tekan"), wt("follow"), wt("account"), wt("tips")
add("cta", T_CTA, BODY, """
    #qc { padding: 12px 40px 18px; opacity: 0; }
    #q { font-size: 92px; }
    #qs { font: 900 34px Nunito, sans-serif; color: var(--lav); margin-top: 4px; opacity: 0; }
    #kl { padding: 18px 30px 18px 18px; display: inline-flex; align-items: center; gap: 22px; text-align: left; opacity: 0; }
    #kl img { width: 96px; height: 96px; border-radius: 22px; background: #fff; }
    #kl .nm { font: 900 38px Nunito, sans-serif; line-height: 1.1; }
    #kl .ck { display: flex; gap: 22px; margin-top: 8px; font: 900 30px Nunito, sans-serif; color: var(--mint); }
    #kl .ck span { display: inline-flex; align-items: center; gap: 8px; opacity: 0; }
    #bk { display: inline-flex; align-items: center; gap: 16px; padding: 16px 36px 14px 26px; border-radius: 999px; background: var(--moon); color: var(--night);
          font: 900 46px Nunito, sans-serif; letter-spacing: 0.03em; box-shadow: 0 12px 36px rgba(255,217,138,0.4); opacity: 0; }
    #bio { display: inline-block; font-size: 42px; color: var(--white); margin-top: 14px; opacity: 0; text-shadow: 0 3px 16px rgba(5,6,25,0.9); }
    #tap { position: absolute; left: 760px; top: 360px; width: 84px; height: 84px; opacity: 0; }
    #rip { position: absolute; left: 742px; top: 330px; width: 90px; height: 90px; border-radius: 50%; border: 5px solid var(--white); opacity: 0; }
    #fl { padding: 16px 18px 16px 18px; display: inline-flex; align-items: center; gap: 20px; opacity: 0; }
    #fl img { width: 84px; height: 84px; border-radius: 50%; background: #fff; }
    #fl .nm { font: 900 36px Nunito, sans-serif; text-align: left; line-height: 1.1; }
    #fl .nm small { display: block; font: 800 28px Nunito, sans-serif; color: var(--lav); }
    #fb { position: relative; width: 290px; height: 66px; border-radius: 999px; background: var(--pink); }
    #fb span { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; gap: 8px; font: 900 30px Nunito, sans-serif; color: var(--night); letter-spacing: 0.05em; }
    #fb2 { opacity: 0; }
""", f"""
    <div class="ctr" style="top: 262px;"><div id="qc" class="glass"><div id="q" class="ser">Masih <span class="pink-t">sakit?</span></div>
      <div id="qs">lepas cuba 3 posisi ni</div></div></div>
    <div class="ctr" style="top: 925px;"><div id="kl" class="glass"><img src="assets/logo_urban.png" alt="">
      <div><div class="nm">Urban Sports &amp; Rehab Centre</div>
        <div class="ck"><span id="ka">{ICON['check']}Assessment</span><span id="kr">{ICON['check']}Rawatan</span></div></div></div></div>
    <div class="ctr" style="top: 290px;"><div id="bk">{ICON['cal']}BOOK APPOINTMENT</div></div>
    <div class="ctr" style="top: 392px;"><div id="bio" class="ser">link di bio <span class="moon-t">&#8599;</span></div></div>
    <div id="rip"></div>
    <svg id="tap" viewBox="0 0 64 64"><path d="M24 30V12a5 5 0 0 1 10 0v16l12 3a6 6 0 0 1 4 7l-3 14a8 8 0 0 1-8 6H31a8 8 0 0 1-6-3L14 42a5 5 0 0 1 7-7z"
      fill="#F7F5FF" stroke="#0E1033" stroke-width="3.5" stroke-linejoin="round"/></svg>
    <div class="ctr" style="top: 935px;"><div id="fl" class="glass"><img src="assets/logo_urban.png" alt="">
      <div class="nm">Urban Sports &amp; Rehab<small>tips fisio &amp; senaman</small></div>
      <div id="fb"><span id="fb1">+ FOLLOW</span><span id="fb2">{ICON['bell']}FOLLOWING</span></div></div></div>
""", f"""
    tl.fromTo("#qc", {{ opacity: 0, y: 30, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(2)" }}, {rel(T_CTA, T_STILL - 0.1)});
    tl.fromTo("#qs", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {rel(T_CTA, T_STILL + 0.35)});
    tl.fromTo("#kl", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.8)" }}, {rel(T_CTA, T_DATANG - 0.05)});
    tl.fromTo("#kr", {{ opacity: 0, x: -14 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {rel(T_CTA, T_RAWATAN)});
    tl.fromTo("#ka", {{ opacity: 0, x: -14 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {rel(T_CTA, T_ASSESS)});
    tl.to(["#qc", "#kl"], {{ opacity: 0, y: -20, duration: 0.22, ease: "power2.in" }}, {rel(T_CTA, T_CTA2 - 0.2)});
    tl.fromTo("#bk", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {rel(T_CTA, T_BOOK - 0.05)});
    tl.fromTo("#bio", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {rel(T_CTA, T_BOOK + 0.3)});
    tl.fromTo("#tap", {{ opacity: 0, x: 60, y: 60 }}, {{ opacity: 1, x: 0, y: 0, duration: 0.3, ease: "power2.out" }}, {rel(T_CTA, T_TEKAN - 0.35)});
    tl.to("#tap", {{ scale: 0.85, duration: 0.1, yoyo: true, repeat: 1 }}, {rel(T_CTA, T_TEKAN)});
    tl.to("#bk", {{ scale: 0.94, duration: 0.1, yoyo: true, repeat: 1 }}, {rel(T_CTA, T_TEKAN)});
    tl.fromTo("#rip", {{ opacity: 0.9, scale: 0.3 }}, {{ opacity: 0, scale: 1.6, duration: 0.5, ease: "power2.out", immediateRender: false }}, {rel(T_CTA, T_TEKAN + 0.05)});
    tl.to("#tap", {{ opacity: 0, duration: 0.2 }}, {rel(T_CTA, T_TEKAN + 0.7)});
    tl.fromTo("#fl", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.8)" }}, {rel(T_CTA, T_FOLLOW - 0.15)});
    tl.to("#fb", {{ backgroundColor: "#6EF2C2", duration: 0.2 }}, {rel(T_CTA, T_ACC)});
    tl.to("#fb1", {{ opacity: 0, duration: 0.12 }}, {rel(T_CTA, T_ACC)});
    tl.fromTo("#fb2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {rel(T_CTA, T_ACC + 0.05)});
    tl.to("#fb", {{ scale: 1.08, duration: 0.15, yoyo: true, repeat: 1 }}, {rel(T_CTA, T_ACC + 0.05)});
    tl.to(["#bk", "#bio", "#fl"], {{ opacity: 0, duration: 0.2 }}, {rel(T_CTA, BODY - 0.2)});
""")

# ================================================================== 7. CAPTIONS (kinetic, 2-4 words, active word in moonlight)
CAPY = {0: 1268, 1: 1268, 2: 742, 3: 742, 4: 1300, 5: 1300, 6: 1268, 7: 1268}
chunks, cur = [], []
for w in FW:
    if cur and (w["seg"] != cur[-1]["seg"] or w["s"] - cur[-1]["e"] > 0.3 or len(cur) >= 5 or
                len(" ".join(x["w"] for x in cur + [w])) > 22):
        chunks.append(cur); cur = []
    cur.append(w)
chunks.append(cur)
cap_html, cap_js = [], []
for k, ch in enumerate(chunks):
    a = ch[0]["s"] - 0.04
    b = chunks[k + 1][0]["s"] - 0.04 if k + 1 < len(chunks) and chunks[k + 1][0]["seg"] == ch[0]["seg"] else min(ch[-1]["e"] + 0.35, SEG[ch[0]["seg"]]["start"] + SEG[ch[0]["seg"]]["dur"] - 0.02)
    b = max(b, ch[-1]["e"])
    y = CAPY[ch[0]["seg"]]
    words = "".join(f'<span class="w" id="c{k}w{j}">{x["w"]}</span> ' for j, x in enumerate(ch)).strip()
    cap_html.append(f'    <div class="ctr" style="top: {y}px;"><div class="cap" id="c{k}">{words}</div></div>')
    cap_js.append(f'    tl.fromTo("#c{k}", {{ opacity: 0, y: 14, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.14, ease: "power2.out" }}, {r(a)});')
    for j, x in enumerate(ch):
        cap_js.append(f'    tl.to("#c{k}w{j}", {{ color: "#FFD98A", duration: 0.06 }}, {r(x["s"])});')
        cap_js.append(f'    tl.to("#c{k}w{j}", {{ color: "#F7F5FF", duration: 0.12 }}, {r(max(x["e"], x["s"] + 0.12))});')
    cap_js.append(f'    tl.set("#c{k}", {{ opacity: 0 }}, {r(b)});')
add("caps", 0, BODY, """
    .cap { display: inline-block; padding: 8px 26px 10px; border-radius: 26px; background: rgba(14,16,51,0.78); border: 2px solid rgba(185,180,255,0.35);
           font: 900 56px Nunito, sans-serif; line-height: 1.15; color: var(--white); opacity: 0; white-space: nowrap; box-shadow: 0 10px 30px rgba(5,6,25,0.4); }
""", "\n".join(cap_html), "\n".join(cap_js), z=7)

# ================================================================== 8. TRANSITIONS (night veil + stars on section changes; full frame -> kept in the audit render)
CUTS = [T_P1, T_P2, T_P3, T_CTA]
STARS = [(150, 520, 1.0), (880, 610, 0.8), (300, 1250, 0.7), (760, 1180, 1.1), (520, 360, 0.9), (200, 880, 0.6), (900, 980, 0.9), (640, 1500, 0.7)]
add("trans", 0, BODY, """
    .veil { position: absolute; inset: 0; background: radial-gradient(ellipse 80% 60% at 50% 45%, rgba(27,26,85,0.75), rgba(14,16,51,0.95)); opacity: 0; }
    .star { position: absolute; width: 26px; height: 26px; opacity: 0; }
""", "\n".join(f'    <div class="veil" id="v{k}"></div>' for k in range(len(CUTS))) + "\n" +
    "\n".join(f'    <svg class="star" id="s{k}" style="left: {x}px; top: {y}px;" viewBox="0 0 24 24"><path d="M12 0l3 9 9 3-9 3-3 9-3-9-9-3 9-3z" fill="#FFD98A"/></svg>'
              for k, (x, y, _) in enumerate(STARS)),
    "\n".join(f'    tl.fromTo("#v{k}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.16, ease: "power1.in" }}, {r(c - 0.16)});\n'
              f'    tl.to("#v{k}", {{ opacity: 0, duration: 0.3, ease: "power1.out" }}, {r(c)});\n'
              f'    tl.set(".star", {{ opacity: 0, scale: 0.2, rotation: 0 }}, {r(c - 0.17)});\n'
              f'    tl.to(".star", {{ opacity: 1, scale: 1.2, rotation: 90, duration: 0.2, stagger: 0.015 }}, {r(c - 0.16)});\n'
              f'    tl.to(".star", {{ opacity: 0, scale: 0.4, duration: 0.25 }}, {r(c + 0.1)});' for k, c in enumerate(CUTS)), z=6)

# ================================================================== 9. END CARD
add("endcard", BODY, TOTAL, """
    #ebg { position: absolute; inset: 0; background: radial-gradient(ellipse 90% 70% at 50% 30%, #2A2878 0%, #141447 55%, #0B0C2A 100%); opacity: 0; }
    .es { position: absolute; width: 20px; height: 20px; opacity: 0; }
    #em { display: inline-block; opacity: 0; filter: drop-shadow(0 0 30px rgba(255,217,138,0.6)); }
    #e1 { display: inline-block; font-size: 84px; opacity: 0; }
    #e2 { display: inline-block; font-size: 84px; color: var(--moon); opacity: 0; }
    #ebr { padding: 18px 30px 18px 18px; display: inline-flex; align-items: center; gap: 20px; opacity: 0; }
    #ebr img { width: 92px; height: 92px; border-radius: 20px; background: #fff; }
    #ebr div { font: 900 40px Nunito, sans-serif; text-align: left; line-height: 1.1; }
    #ewa { display: inline-block; padding: 14px 34px 12px; border-radius: 999px; background: var(--moon); color: var(--night); font: 900 44px Nunito, sans-serif; opacity: 0; }
    #ewa b { font-weight: 900; letter-spacing: 0.1em; font-size: 30px; margin-right: 12px; }
    #eloc { display: inline-block; font: 900 30px Nunito, sans-serif; letter-spacing: 0.1em; color: var(--lav); opacity: 0; }
""", f"""
    <div id="ebg"></div>
""" + "\n".join(f'    <svg class="es" style="left: {x}px; top: {y}px;" viewBox="0 0 24 24"><path d="M12 0l3 9 9 3-9 3-3 9-3-9-9-3 9-3z" fill="#F7F5FF"/></svg>'
                for x, y in [(160, 300), (860, 360), (240, 640), (820, 760), (130, 1040), (900, 1180), (420, 250), (700, 1300)]) + f"""
    <div class="ctr" style="top: 330px;"><div id="em">{ICON['moon'].format(s=130)}</div></div>
    <div class="ctr" style="top: 490px;"><div id="e1" class="ser">Tidur lena,</div></div>
    <div class="ctr" style="top: 590px;"><div id="e2" class="ser">bangun tanpa sakit.</div></div>
    <div class="ctr" style="top: 780px;"><div id="ebr" class="glass"><img src="assets/logo_urban.png" alt=""><div>Urban Sports &amp;<br>Rehab Centre</div></div></div>
    <div class="ctr" style="top: 960px;"><div id="ewa"><b>WHATSAPP</b>017-800 8083</div></div>
    <div class="ctr" style="top: 1070px;"><div id="eloc">TAMAN MOUNT AUSTIN, JOHOR BAHRU</div></div>
""", """
    tl.fromTo("#ebg", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0);
    tl.fromTo(".es", { opacity: 0, scale: 0.2 }, { opacity: 1, scale: 1, duration: 0.3, stagger: 0.05 }, 0.15);
    tl.to(".es", { opacity: 0.35, duration: 0.4, yoyo: true, repeat: 5, stagger: 0.1, ease: "sine.inOut" }, 0.6);
    tl.fromTo("#em", { opacity: 0, y: 30, rotation: -20 }, { opacity: 1, y: 0, rotation: 0, duration: 0.6, ease: "back.out(1.6)" }, 0.15);
    tl.fromTo("#e1", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 0.35);
    tl.fromTo("#e2", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 0.6);
    tl.fromTo("#ebr", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, 0.9);
    tl.fromTo("#ewa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 1.1);
    tl.fromTo("#eloc", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 1.3);
    tl.to("#ewa", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.3);
""", z=8)

# ================================================================== SFX (Sonniss GDC bundles + house set)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("alarm", 0.06, 0.30, 0.8), ("whoosh_c", 0.02, 0.18, None), ("pop", T_BANGUN, 0.22, None), ("pop", T_LEHER, 0.28, None), ("pop", T_PING, 0.28, None),
        ("swish", T1, 0.22, None), ("shimmer", T_TIGA, 0.26, None)] + \
       [("pop", T_TIGA + 0.55 + 0.22 * k, 0.22, None) for k in range(3)] + \
       [("twinkle", min(T_SELESA - 0.3, T_P1 - 0.9), 0.22, None)] + \
       [("airy", c, 0.28, None) for c in CUTS] + \
       [("mbox_a", T_P1 + 0.15, 0.22, None), ("pop", T1_BANTAL, 0.28, None), ("ping", T1_TULANG, 0.18, None),
        ("mbox_b", T_P2 + 0.15, 0.22, None), ("pop", T2_BANTAL, 0.28, None), ("tick", T2_TULANG, 0.3, None), ("ping", T2_LUTUT, 0.18, None),
        ("mbox_a", T_P3 + 0.15, 0.22, None), ("swipe", T3_TINGGI - 0.05, 0.26, None), ("bubble", T3_TINGGI + 0.3, 0.26, None),
        ("swipe", T3_RENDAH - 0.08, 0.26, None), ("bubble", T3_RENDAH + 0.3, 0.26, None), ("twinkle", T3_OK + 0.3, 0.26, None),
        ("notif", T_STILL - 0.1, 0.24, None), ("whoosh_c", T_DATANG - 0.05, 0.18, None), ("tick", T_RAWATAN, 0.26, None), ("tick", T_ASSESS, 0.26, None),
        ("pop", T_BOOK - 0.05, 0.28, None), ("click", T_TEKAN, 0.3, None), ("whoosh_c", T_FOLLOW - 0.15, 0.18, None), ("ping", T_ACC + 0.05, 0.2, None),
        ("whoosh_a", BODY - 0.05, 0.24, None), ("twinkle", BODY + 0.2, 0.26, None), ("mbox_b", BODY + 0.4, 0.26, None), ("pop", BODY + 0.9, 0.24, None),
        ("pop", BODY + 1.1, 0.26, None), ("click", BODY + 2.3, 0.2, None)]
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
PUNCH = {1: 1.06, 5: 1.06}      # jump cuts inside one clip get a punch-in
for i, s in enumerate(SEG):
    z0 = PUNCH.get(i, 1.0)
    hb = HEADS[i]; ox, oy = (hb[0] + hb[2]) // 2, (hb[1] + hb[3]) // 2
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#w{i}", {{ scale: {z0} }}, {{ scale: {r(z0 + 0.006 * s["dur"])}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.5}, {"t": r(T_VOICE - 0.15), "v": 0.5}, {"t": r(T_VOICE + 0.1), "v": 0.2}, {"t": r(BODY - 0.15), "v": 0.2},
    {"t": r(BODY + 0.25), "v": 0.7}, {"t": r(TOTAL - 0.9), "v": 0.7}, {"t": r(TOTAL - 0.05), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
fx_hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}_fx.html" data-start="{s}" data-duration="{d}" '
            f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
            for k, (n, s, d, z) in enumerate(SC) if n in FX_ONLY]
OVER = "\n".join(fx_hosts) if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/easylemon.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0E1033; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 236px; width: 58px; height: 58px; z-index: 7; border-radius: 14px; background: #fff;
              border: 2px solid rgba(185,180,255,0.7); }}
      #wm {{ position: absolute; left: 380px; top: 1700px; z-index: 9; font: 900 44px Nunito, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("wrote project:", TOTAL, "s,", len(CUES), "sfx on", len(lanes_end), "lanes;", len(chunks), "caption chunks")
print("times: T1", T1, "P1", T_P1, "P2", T_P2, "P3", T_P3, "CTA", T_CTA, "CTA2", T_CTA2, "BODY", BODY)

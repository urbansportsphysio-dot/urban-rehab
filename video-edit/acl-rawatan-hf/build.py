"""HyperFrames project generator: "5 rawatan fisio untuk ACL" walkthrough reel (Urban Sports & Rehab Centre).

Story: hook (kena ACL? tengok sampai habis) -> FASA 1 ultrasound -> 2 TENS -> 3 manual therapy -> 4 strengthening ->
5 latihan intense (jump demo, LEVEL UP) -> CTA link di bio / follow -> end card.

Look (new, unlike every earlier video): "Recovery Roadmap", a sports-broadcast HUD. Deep navy slanted cards (clip-path
parallelograms), volt lime #C8FF2E for progress and treatment words, orange #FF6A2B for pain, sky #5CC8FF for the CTA;
Barlow Condensed 900 italic for numbers and titles, Barlow 800 for UI. Each step is a "FASA 0x/5" card with a giant italic
number and a 5-segment progress track; SAKIT / KEKUATAN meters move on the words "sakit dah kurang" and "strength dah makin
meningkat". Captions: condensed italic caps with a volt box on the active word. Diagonal volt slash between steps.

Faces: graphics sit outside each segment's union head box (heads.json, MediaPipe mask every 0.25 s). Safe zone x 0.10-0.86,
y 0.12-0.72, centre x 0.48 (518 px); logo badge top-left.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, re, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920
CX = 518
CW = 760                      # wide card for the upper band (x 138-898)
CL = CX - CW // 2
LL, LW = 124, 652              # lower band (y 840-1248): TikTok/Reels/Shorts clear area is x 120-780, bottom 1248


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
TEASER = (12.70, SEG[1]["start"])          # WA0071 jump b-roll over the first hook words (source in, film length)
FILMW = json.load(open(os.path.join(HERE, "film_words.json")))     # film_tx.py: Whisper on the edited audio (film time)
# transcript fixes keyed by film start time -> text ("" drops the word, spaces split it). Checked against the per-clip passes.
FIX = {0.7: "kena ACL", 0.98: "mana nak", 4.3: "pesakit", 4.66: "kena", 6.58: "", 8.14: "area", 8.3: "lutut", 12.3: "", 12.46: "injury",
       13.08: "lutut", 13.56: "", 17.56: "fungsinya", 21.18: "", 24.76: "", 29.32: "tight", 32.14: "ajar", 35.7: "", 37.14: "kon",
       38.6: "", 41.8: "meningkat", 42.34: "ajar", 50.64: "link", 51.08: "untuk", 51.38: "buat", 53.14: "", 53.36: "", 54.58: "menarik"}
PROPER = {"acl": "ACL", "tens": "TENS"}
KEY = {"ACL": "k-o", "sakit": "k-o", "inflammation": "k-o", "ketagangan": "k-o", "ketat": "k-o", "tight": "k-o", "injury": "k-o",
       "ultrasound": "k-v", "electrical": "k-v", "stimulation": "k-v", "TENS": "k-v", "manual": "k-v", "therapy": "k-v", "exercise": "k-v",
       "strengthenkan": "k-v", "strength": "k-v", "intense": "k-v", "meningkat": "k-v", "repair": "k-v", "releasekan": "k-v", "rawatan": "k-v",
       "pulihkan": "k-v", "circulation": "k-v", "blood": "k-v", "bio": "k-s", "link": "k-s", "appointment": "k-s", "follow": "k-s", "tips": "k-s"}


def film_words():
    out = []
    for w in FILMW:
        txt = FIX.get(w["s"], w["w"])
        txt = re.sub(r"[,.!?]", "", txt).strip()
        parts = [p for p in txt.split(" ") if p]
        for k, p in enumerate(parts):
            p = PROPER.get(p.lower(), p.lower())
            s = w["s"] + (w["e"] - w["s"]) * k / len(parts); e = w["s"] + (w["e"] - w["s"]) * (k + 1) / len(parts)
            mid = min(s + 0.7 * (e - s), BODY - 0.01)
            seg = next(i for i, sg in enumerate(SEG) if sg["start"] <= mid < sg["start"] + sg["dur"] + 1e-6)
            out.append(dict(w=p, s=r(s), e=r(min(e, BODY)), seg=seg))
    return out


FW = film_words()


def wt(word, seg=None, k=0, end=False):
    """film time of the k-th occurrence of caption word `word` [in segment seg or list of segments]"""
    segs = seg if isinstance(seg, (list, tuple)) else ([seg] if seg is not None else None)
    hits = [w for w in FW if w["w"].lower() == word.lower() and (segs is None or w["seg"] in segs)]
    return hits[k]["e" if end else "s"]


T_S1, T_S2, T_S3, T_S4, T_DEMO4, T_S5, T_DEMO5, T_CTA = (SEG[i]["start"] for i in (4, 5, 9, 11, 14, 15, 16, 17))
HOOK = (0, 1, 2, 3); S1, S2, S3, S4, S5, CTA = (4,), (5, 6, 7, 8), (9, 10), (11, 12, 13, 14), (15, 16), (17, 18, 19)

# ------------------------------------------------------------------ look
ROOT_CSS = ("--ink: #070D24; --navy: #0B1638; --volt: #C8FF2E; --orange: #FF6A2B; --sky: #5CC8FF; --white: #FFFFFF; --steel: #9DB0D6;")
FONT_FACE = ("@font-face { font-family: 'BC'; src: url('assets/fonts/barlow-condensed-latin-900-italic.woff2') format('woff2'); font-weight: 900; font-style: italic; font-display: block; }"
             " @font-face { font-family: 'BC'; src: url('assets/fonts/barlow-condensed-latin-800-italic.woff2') format('woff2'); font-weight: 800; font-style: italic; font-display: block; }"
             " @font-face { font-family: 'BC'; src: url('assets/fonts/barlow-condensed-latin-700-normal.woff2') format('woff2'); font-weight: 700; font-style: normal; font-display: block; }"
             " @font-face { font-family: 'BC'; src: url('assets/fonts/barlow-condensed-latin-600-normal.woff2') format('woff2'); font-weight: 600; font-style: normal; font-display: block; }"
             " @font-face { font-family: 'Barlow'; src: url('assets/fonts/barlow-latin-800-normal.woff2') format('woff2'); font-weight: 800; font-display: block; }"
             " @font-face { font-family: 'Barlow'; src: url('assets/fonts/barlow-latin-600-normal.woff2') format('woff2'); font-weight: 600; font-display: block; }")
SLANT = "clip-path: polygon(26px 0, 100% 0, calc(100% - 26px) 100%, 0 100%);"
BASE_CSS = f"""
    .ctr {{ position: absolute; left: {CL}px; width: {CW}px; text-align: center; }}
    .it {{ font-family: 'BC', sans-serif; font-weight: 900; font-style: italic; line-height: 0.92; text-transform: uppercase; }}
    .ui {{ font-family: 'Barlow', sans-serif; font-weight: 800; }}
    .plate {{ display: inline-block; background: var(--navy); padding: 6px 34px 10px; {SLANT} }}
    .v {{ color: var(--volt); }} .o {{ color: var(--orange); }} .s {{ color: var(--sky); }} .st {{ color: var(--steel); }}
    .card {{ position: absolute; left: {CL}px; width: {CW}px; display: flex; align-items: stretch; opacity: 0; }}
    .card .bg {{ position: absolute; inset: 0; background: linear-gradient(120deg, rgba(11,22,56,0.96), rgba(7,13,36,0.95)); {SLANT}
                box-shadow: 0 24px 50px rgba(0,0,0,0.5); }}
    .card .edge {{ position: absolute; left: 0; top: 0; bottom: 0; width: 40px; background: var(--volt); clip-path: polygon(26px 0, 40px 0, 14px 100%, 0 100%); }}
    .card .num {{ position: relative; width: 150px; flex: none; font: italic 900 156px 'BC', sans-serif; line-height: 0.86; color: var(--volt);
                 text-align: center; padding-top: 16px; padding-left: 8px; letter-spacing: -0.04em; }}
    .card .cb {{ position: relative; flex: 1; padding: 18px 40px 20px 0; }}
    .tagrow {{ display: flex; align-items: center; gap: 14px; }}
    .tag {{ display: inline-block; padding: 3px 16px 1px; background: var(--volt); color: var(--ink); font: 700 30px 'BC', sans-serif; letter-spacing: 0.06em;
           clip-path: polygon(10px 0, 100% 0, calc(100% - 10px) 100%, 0 100%); }}
    .trk {{ display: flex; gap: 6px; margin-left: auto; }}
    .trk i {{ width: 40px; height: 12px; background: rgba(157,176,214,0.3); transform: skewX(-18deg); }}
    .trk i.on {{ background: var(--volt); }}
    .ttl {{ font: italic 900 76px 'BC', sans-serif; line-height: 0.95; text-transform: uppercase; color: var(--white); margin-top: 6px; white-space: nowrap; }}
    .ttl small {{ font: 600 30px 'Barlow', sans-serif; font-style: normal; text-transform: none; color: var(--steel); margin-left: 10px; vertical-align: 10px; }}
    .sub {{ font: 600 32px 'Barlow', sans-serif; color: var(--steel); margin-top: 2px; }}
    .ben {{ display: flex; align-items: center; gap: 14px; margin-top: 10px; font: 800 34px 'Barlow', sans-serif; color: var(--white); opacity: 0.25; }}
    .ben .bx {{ flex: none; width: 40px; height: 40px; border-radius: 8px; border: 3px solid var(--volt); display: flex; align-items: center; justify-content: center; }}
    .ben .bx svg {{ opacity: 0; }}
    .mtr {{ margin-top: 10px; }}
    .mtr .lab {{ display: flex; justify-content: space-between; font: 700 30px 'BC', sans-serif; letter-spacing: 0.06em; }}
    .mtr .bar {{ position: relative; height: 22px; margin-top: 4px; background: rgba(157,176,214,0.18); transform: skewX(-18deg); overflow: hidden; }}
    .mtr .fill {{ position: absolute; left: 0; top: 0; bottom: 0; width: 100%; transform-origin: left center; }}
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'Barlow', sans-serif; color: var(--white); }}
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
        hide = "\n    .ui, .it, .card, .plate { visibility: hidden !important; }"
        open(p.replace(".html", "_fx.html"), "w").write(scene(name, r(b - a), css + hide, body, js))


def rel(t0, t):
    return r(t - t0)


ICON = {
    "check": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="{c}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "wave": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><path d="M14 50l14-14" stroke="{c}" stroke-width="7" stroke-linecap="round"/><rect x="24" y="20" width="16" height="22" rx="5" transform="rotate(45 32 31)" fill="{c}"/>'
            '<path d="M40 14a14 14 0 0110 10M44 6a24 24 0 0114 14" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/></svg>',
    "bolt": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><path d="M36 4L12 36h16l-4 24 26-34H34z" fill="{c}"/></svg>',
    "hand": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><path d="M20 34V14a4 4 0 018 0v14M28 26V10a4 4 0 018 0v16M36 26V13a4 4 0 018 0v19M44 30v-8a4 4 0 018 0v14c0 12-8 22-20 22-8 0-12-4-16-10l-8-12a4 4 0 017-4l5 6"'
            ' fill="none" stroke="{c}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "leg": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><path d="M6 54h52" stroke="{c}" stroke-width="4" stroke-linecap="round"/><path d="M10 48h20l22-26" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
           '<path d="M50 8v10M45 13l5-5 5 5" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "jump": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><circle cx="38" cy="9" r="6" fill="{c}"/><path d="M34 18l-8 14 10 6-4 16M26 32l-12 4M36 22l12 6 6-6M36 38l12 4" fill="none" stroke="{c}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="M6 58h20" stroke="{c}" stroke-width="4" stroke-linecap="round"/></svg>',
    "tap": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><path d="M24 30V10a5 5 0 0110 0v18l12 3c5 1 7 5 6 10l-3 13H26L13 40a5 5 0 017-7l4 4z" fill="#FFFFFF" stroke="#070D24" stroke-width="3" stroke-linejoin="round"/></svg>',
    "cal": '<svg viewBox="0 0 48 48" width="{s}" height="{s}"><rect x="6" y="10" width="36" height="32" rx="5" fill="none" stroke="{c}" stroke-width="4"/><path d="M6 20h36M16 5v9M32 5v9" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
           '<path d="M17 30l5 5 9-9" fill="none" stroke="{c}" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "down": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M12 4v15M5 12l7 7 7-7" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}
STEP_IC = ["wave", "bolt", "hand", "leg", "jump"]


def ic(name, s=40, c="#C8FF2E"):
    return ICON[name].format(s=s, c=c)


def track(n):
    return '<span class="trk">' + "".join(f'<i class="{"on" if k < n else ""}"></i>' for k in range(5)) + "</span>"


def card(cid, n, title, sub="", bens=(), extra="", top=0, left=LL, width=LW):
    b = "".join(f'<div class="ben" id="{cid}b{k}"><span class="bx">{ic("check", 28, "#070D24")}</span>{txt}</div>' for k, txt in enumerate(bens))
    sb = f'<div class="sub">{sub}</div>' if sub else ""
    return (f'<div class="card" id="{cid}" style="top: {top}px; left: {left}px; width: {width}px;"><div class="bg"></div><div class="edge"></div><div class="num">0{n}</div>'
            f'<div class="cb"><div class="tagrow"><span class="tag">FASA {n}/5</span>{track(n)}</div><div class="ttl">{title}</div>'
            f'{sb}{b}{extra}</div></div>')


def card_in(cid, at):
    return (f'    tl.fromTo("#{cid}", {{ opacity: 0, x: -120 }}, {{ opacity: 1, x: 0, duration: 0.34, ease: "power4.out" }}, {r(at)});\n'
            f'    tl.fromTo("#{cid} .num", {{ scale: 1.8, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, {r(at + 0.1)});\n'
            f'    tl.fromTo("#{cid} .ttl", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.28, ease: "power3.out" }}, {r(at + 0.16)});\n'
            f'    tl.fromTo("#{cid} .trk i.on", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.16, stagger: 0.05, ease: "power2.out" }}, {r(at + 0.25)});')


def card_out(cid, at):
    return f'    tl.to("#{cid}", {{ opacity: 0, x: 120, duration: 0.24, ease: "power3.in" }}, {r(at)});'


def ben_on(cid, k, at):
    return (f'    tl.to("#{cid}b{k}", {{ opacity: 1, duration: 0.15 }}, {r(at)});\n'
            f'    tl.to("#{cid}b{k} .bx", {{ backgroundColor: "#C8FF2E", duration: 0.12 }}, {r(at + 0.08)});\n'
            f'    tl.fromTo("#{cid}b{k} .bx svg", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {r(at + 0.08)});')


def meter(mid, label, col, v0):
    return (f'<div class="mtr" id="{mid}"><div class="lab"><span style="color: {col};">{label}</span><span id="{mid}p" style="color: {col};">{v0}%</span></div>'
            f'<div class="bar"><div class="fill" id="{mid}f" style="background: {col}; transform: scaleX({v0 / 100});"></div></div></div>')


def meter_to(mid, v0, v1, at, dur=0.6):
    return (f'    tl.fromTo("#{mid}f", {{ scaleX: {v0 / 100} }}, {{ scaleX: {v1 / 100}, duration: {dur}, ease: "power2.inOut" }}, {r(at)});\n'
            + "".join(f'    tl.set("#{mid}p", {{ textContent: "{round(v0 + (v1 - v0) * k / 6)}%" }}, {r(at + dur * k / 6)});\n' for k in range(1, 7)))


# ================================================================== 1. HOOK  (0 -> T_S1)
T_KENA, T_RAWATAN, T_PULIH, T_ACLH, T_SAMPAI = wt("kena", HOOK), wt("rawatan", HOOK), wt("pulihkan", HOOK), wt("ACL", HOOK, 1), wt("sampai", HOOK)
T_YANG = wt("apa", HOOK)
chips = "".join(f'<div class="hc" id="hc{k}"><span class="n">0{k + 1}</span>{ic(STEP_IC[k], 54)}</div>' for k in range(5))
add("hook", 0, T_S1, f"""
    #k1 {{ position: absolute; left: 325px; width: 480px; top: 470px; text-align: center; }}
    #k1 .it {{ display: inline-block; font-size: 168px; line-height: 0.88; padding: 8px 44px 16px; background: var(--navy); {SLANT} opacity: 0; }}
    #k1 .q {{ color: var(--volt); }}
    #t1 {{ position: absolute; left: {LL}px; width: {LW}px; top: 836px; text-align: center; }}
    #t1a {{ display: inline-flex; align-items: center; gap: 22px; padding: 2px 40px 8px; background: var(--navy); {SLANT} opacity: 0; }}
    #t1a .big {{ font: italic 900 190px 'BC', sans-serif; color: var(--volt); line-height: 0.86; }}
    #t1a .r {{ text-align: left; font: italic 900 84px 'BC', sans-serif; line-height: 0.9; text-transform: uppercase; }}
    #t1b {{ display: inline-block; margin-top: 8px; padding: 4px 28px 6px; background: var(--volt); color: var(--ink); font: 800 40px 'Barlow', sans-serif;
            clip-path: polygon(14px 0, 100% 0, calc(100% - 14px) 100%, 0 100%); opacity: 0; }}
    #row {{ position: absolute; left: {LL}px; width: {LW}px; top: 1136px; display: flex; justify-content: center; gap: 12px; }}
    .hc {{ position: relative; width: 112px; height: 104px; background: rgba(11,22,56,0.94); display: flex; align-items: center; justify-content: center;
           clip-path: polygon(12px 0, 100% 0, calc(100% - 12px) 100%, 0 100%); opacity: 0; }}
    .hc .n {{ position: absolute; left: 16px; top: 4px; font: italic 900 30px 'BC', sans-serif; color: var(--steel); }}
    #sh {{ position: absolute; left: {LL}px; width: {LW}px; top: 1140px; text-align: center; }}
    #sh div {{ display: inline-flex; align-items: center; gap: 12px; padding: 14px 36px 12px; background: var(--orange); color: var(--white);
              font: italic 900 58px 'BC', sans-serif; text-transform: uppercase; clip-path: polygon(16px 0, 100% 0, calc(100% - 16px) 100%, 0 100%); opacity: 0; }}
""", f"""
    <div id="k1"><div class="it">Kena<br><span class="q">ACL?</span></div></div>
    <div id="t1"><div id="t1a"><span class="big">5</span><span class="r">rawatan<br><span class="v">fisio</span></span></div><br>
      <div id="t1b">untuk pulihkan ACL</div></div>
    <div id="row">{chips}</div>
    <div id="sh"><div>Tengok sampai habis {ic("down", 56, "#FFFFFF")}</div></div>
""", f"""
    tl.fromTo("#k1 .it", {{ opacity: 0, scale: 0.4, rotation: -4 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(1.6)" }}, {r(max(0.05, T_KENA - 0.12))});
    tl.to("#k1 .it", {{ x: -10, duration: 0.05, yoyo: true, repeat: 3 }}, {r(max(0.05, T_KENA - 0.12) + 0.3)});
    tl.to("#k1 .it", {{ opacity: 0, duration: 0.12 }}, {r(TEASER[1] - 0.1)});
    tl.fromTo("#t1a", {{ opacity: 0, x: -140 }}, {{ opacity: 1, x: 0, duration: 0.34, ease: "power4.out" }}, {r(T_RAWATAN - 0.25)});
    tl.fromTo("#t1a .big", {{ scale: 1.8 }}, {{ scale: 1, duration: 0.35, ease: "back.out(2)" }}, {r(T_RAWATAN - 0.15)});
    tl.fromTo("#t1b", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {r(T_PULIH - 0.05)});
""" + "\n".join(f'    tl.fromTo("#hc{k}", {{ opacity: 0, y: 40, scale: 0.6 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.25, ease: "back.out(2.4)" }}, {r(T_YANG + 0.22 * k)});'
                for k in range(5)) + f"""
    tl.to(".hc", {{ opacity: 0, y: -20, duration: 0.2, stagger: 0.03 }}, {r(T_SAMPAI - 0.35)});
    tl.fromTo("#sh div", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2.6)" }}, {r(T_SAMPAI - 0.08)});
    tl.to("#sh div svg", {{ y: 10, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {r(T_SAMPAI + 0.25)});
    tl.to(["#t1a", "#t1b", "#sh div"], {{ opacity: 0, duration: 0.18 }}, {rel(0, T_S1 - 0.2)});
""")

# ================================================================== 2. FASA 1 ULTRASOUND  (T_S1 -> T_S2)
T_US, T_INF, T_REP = wt("ultrasound", S1), wt("inflammation", S1), wt("repair", S1)
add("s1", T_S1, T_S2, "", card("c1", 1, "Ultrasound", bens=["Kurangkan inflammation", "Repair tisu lembut"], top=752),
    card_in("c1", rel(T_S1, max(T_S1 + 0.1, T_US - 0.3))) + "\n" + ben_on("c1", 0, rel(T_S1, T_INF - 0.1)) + "\n" + ben_on("c1", 1, rel(T_S1, T_REP - 0.05))
    + "\n" + card_out("c1", rel(T_S1, T_S2 - 0.26)))

# ================================================================== 3. FASA 2 TENS  (T_S2 -> T_S3)
T_EL, T_TENS, T_KUR2, T_BLOOD = wt("electrical", S2), wt("TENS", S2), wt("kurangkan", S2), wt("blood", S2)
add("s2", T_S2, T_S3, """
    #c2 .ttl .z { display: inline-block; }
    #zap { position: absolute; right: 30px; top: 70px; opacity: 0; }
""", card("c2", 2, '<span class="z">TENS</span><small>electrical stimulation</small>', bens=["Kurangkan sakit", "Lancarkan aliran darah"],
          top=820),
    card_in("c2", rel(T_S2, T_S2 + 0.12)) + f"""
    tl.to("#c2 .num", {{ opacity: 0.35, duration: 0.05, yoyo: true, repeat: 5 }}, {rel(T_S2, T_EL)});
    tl.to("#c2 .ttl .z", {{ x: 6, skewX: -12, color: "#C8FF2E", duration: 0.05, yoyo: true, repeat: 5 }}, {rel(T_S2, T_TENS)});
""" + ben_on("c2", 0, rel(T_S2, T_KUR2 - 0.05)) + "\n" + ben_on("c2", 1, rel(T_S2, T_BLOOD - 0.1)) + "\n" + card_out("c2", rel(T_S2, T_S3 - 0.26)))

# ================================================================== 4. FASA 3 MANUAL THERAPY  (T_S3 -> T_S4)
T_MAN, T_KET, T_TEKAN, T_REL = wt("manual", S3), wt("ketagangan", S3), wt("tekan", S3), wt("releasekan", S3)
add("s3", T_S3, T_S4, "", card("c3", 3, "Manual therapy", bens=["Kurangkan ketegangan", "Release otot yang tight"], top=842),
    card_in("c3", rel(T_S3, max(T_S3 + 0.1, T_MAN - 0.3))) + "\n" + ben_on("c3", 0, rel(T_S3, T_KET - 0.1)) + "\n" + ben_on("c3", 1, rel(T_S3, T_REL - 0.1))
    + "\n" + card_out("c3", rel(T_S3, T_S4 - 0.26)))

# ================================================================== 5. FASA 4 STRENGTHENING  (T_S4 -> T_S5)
T_KUR4, T_STR4, T_ANGKAT = wt("kurang", S4), wt("strengthenkan", S4), wt("angkat", S4)
add("s4", T_S4, T_S5, f"""
    #c4 .num {{ width: 170px; }}
    #c4 .ttl {{ font-size: 80px; }}
    #m4 {{ position: absolute; left: 478px; top: 596px; width: 420px; padding: 16px 34px 20px 38px; background: rgba(7,13,36,0.93); {SLANT} opacity: 0; }}
    #m4 .h {{ font: 700 28px 'BC', sans-serif; letter-spacing: 0.08em; color: var(--steel); }}
""", card("c4", 4, "Strengthening", bens=["Kuatkan balik otot"], top=312, left=CL, width=CW) + f"""
    <div id="m4"><div class="h">RECOVERY METER</div>{meter("m4a", "SAKIT", "#FF6A2B", 80)}{meter("m4b", "KEKUATAN", "#C8FF2E", 20)}<div class="ben" id="m4xb0" style="font-size: 32px;"><span class="bx">{ic("check", 28, "#070D24")}</span>Contoh: angkat kaki</div></div>
""", card_in("c4", rel(T_S4, T_S4 + 0.1)) + f"""
    tl.fromTo("#m4", {{ opacity: 0, x: 80 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {rel(T_S4, T_KUR4 - 0.6)});
{meter_to("m4a", 80, 50, rel(T_S4, T_KUR4))}
{meter_to("m4b", 20, 45, rel(T_S4, T_STR4))}
{ben_on("c4", 0, rel(T_S4, T_STR4 - 0.1))}
{ben_on("m4x", 0, rel(T_S4, T_ANGKAT - 0.1))}
    tl.to(["#c4", "#m4"], {{ opacity: 0, x: 100, duration: 0.24, ease: "power3.in" }}, {rel(T_S4, T_S5 - 0.26)});
""")

# ================================================================== 6. FASA 5 LATIHAN INTENSE + LEVEL UP  (T_S5 -> T_CTA)
T_KUR5, T_STR5, T_NAIK, T_INT = wt("kurang", S5), wt("strength", S5), wt("meningkat", S5), wt("intense", S5)
add("s5", T_S5, T_CTA, f"""
    #c5 .ttl {{ font-size: 70px; }}
    #lv {{ position: absolute; left: 345px; width: 480px; top: 560px; text-align: center; }}
    #lv .a {{ display: inline-flex; align-items: center; gap: 16px; padding: 6px 34px 10px; background: var(--volt); color: var(--ink); {SLANT} opacity: 0; }}
    #lv .a b {{ font: italic 900 96px 'BC', sans-serif; line-height: 0.9; text-transform: uppercase; white-space: nowrap; }}
    #lv .trk {{ flex-direction: column; gap: 5px; }} #lv .trk i {{ width: 34px; height: 12px; background: var(--ink); }}
    #lv .s2 {{ display: inline-block; margin-top: 8px; padding: 4px 26px 6px; background: var(--navy); font: 800 34px 'Barlow', sans-serif; {SLANT} opacity: 0; }}
    #burst {{ position: absolute; left: 345px; top: 440px; width: 480px; height: 480px; border-radius: 50%; border: 10px solid var(--volt); opacity: 0; }}
""", card("c5", 5, "Latihan intense", extra=meter("m5a", "SAKIT", "#FF6A2B", 50) + meter("m5b", "KEKUATAN", "#C8FF2E", 45), top=722) + f"""
    <div id="burst"></div>
    <div id="lv"><div class="a"><b>Level up!</b><span class="trk">{"".join("<i></i>" for _ in range(5))}</span></div><br><div class="s2">Dari sakit &rarr; <span class="v">kuat balik</span></div></div>
""", card_in("c5", rel(T_S5, T_S5 + 0.12)) + f"""
{meter_to("m5a", 50, 15, rel(T_S5, T_KUR5))}
{meter_to("m5b", 45, 85, rel(T_S5, T_NAIK - 0.2))}
    tl.to("#c5 .ttl", {{ color: "#C8FF2E", duration: 0.12, yoyo: true, repeat: 1 }}, {rel(T_S5, T_INT)});
{card_out("c5", rel(T_S5, T_DEMO5 - 0.2))}
    tl.fromTo("#lv .a", {{ opacity: 0, scale: 0.3, rotation: -6 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.35, ease: "back.out(2.2)" }}, {rel(T_S5, T_DEMO5 + 1.35)});
    tl.fromTo("#lv .trk i", {{ backgroundColor: "#070D24" }}, {{ backgroundColor: "#070D24", duration: 0.01 }}, 0);
    tl.fromTo("#lv .trk i", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.12, stagger: 0.07, ease: "power2.out" }}, {rel(T_S5, T_DEMO5 + 1.5)});
    tl.fromTo("#burst", {{ opacity: 0.9, scale: 0.2 }}, {{ opacity: 0, scale: 1.4, duration: 0.6, ease: "power2.out", immediateRender: false }}, {rel(T_S5, T_DEMO5 + 1.35)});
    tl.fromTo("#lv .s2", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {rel(T_S5, T_DEMO5 + 1.9)});
    tl.to("#lv .a", {{ scale: 1.06, duration: 0.15, yoyo: true, repeat: 1 }}, {rel(T_S5, T_DEMO5 + 2.6)});
    tl.to(["#lv .a", "#lv .s2"], {{ opacity: 0, duration: 0.2 }}, {rel(T_S5, T_CTA - 0.22)});
""")

# ================================================================== 7. CTA  (T_CTA -> BODY)
T_ACLC, T_TEKC, T_BIO, T_APP, T_FOL, T_TIPS = (wt("ACL", CTA), wt("tekan", CTA), wt("bio", CTA), wt("appointment", CTA), wt("follow", CTA), wt("tips", CTA))
add("cta", T_CTA, BODY, f"""
    #q {{ position: absolute; left: {CL}px; width: {CW}px; top: 314px; text-align: center; }}
    #q div {{ display: inline-block; padding: 2px 22px 0; background: var(--orange); font: 700 34px 'BC', sans-serif; letter-spacing: 0.08em;
             clip-path: polygon(10px 0, 100% 0, calc(100% - 10px) 100%, 0 100%); opacity: 0; }}
    #bb {{ position: absolute; left: {CX - 330}px; top: 374px; width: 660px; height: 110px; display: flex; align-items: center; justify-content: center; gap: 18px;
           background: var(--volt); color: var(--ink); font: italic 900 66px 'BC', sans-serif; text-transform: uppercase; {SLANT} opacity: 0; }}
    #bb small {{ font: 800 30px 'Barlow', sans-serif; text-transform: none; }}
    #tap {{ position: absolute; left: {CX + 170}px; top: 420px; opacity: 0; }}
    #rip {{ position: absolute; left: {CX + 150}px; top: 384px; width: 120px; height: 120px; border-radius: 50%; border: 6px solid var(--white); opacity: 0; }}
    #fc {{ position: absolute; left: {LL}px; top: 916px; width: {LW}px; height: 140px; display: flex; align-items: center; gap: 18px; padding: 0 40px;
           background: rgba(7,13,36,0.94); {SLANT} opacity: 0; }}
    #fc img {{ width: 88px; height: 88px; border-radius: 50%; background: #fff; border: 4px solid var(--volt); flex: none; }}
    #fc .tx {{ flex: 1; line-height: 1.05; }}
    #fc .tx b {{ display: block; white-space: nowrap; font: 800 30px 'Barlow', sans-serif; }}
    #fc .tx span {{ font: 700 30px 'BC', sans-serif; color: var(--volt); letter-spacing: 0.04em; }}
    #fb {{ position: relative; width: 176px; height: 64px; background: var(--orange); flex: none; clip-path: polygon(10px 0, 100% 0, calc(100% - 10px) 100%, 0 100%); }}
    #fb span {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; gap: 6px; font: italic 900 36px 'BC', sans-serif; text-transform: uppercase; }}
    #fb2 {{ color: var(--ink); opacity: 0; }}
""", f"""
    <div id="q"><div>KECEDERAAN ACL?</div></div>
    <div id="bb">{ic("cal", 56, "#070D24")}Link di bio<small>&rarr; appointment</small></div>
    <div id="rip"></div>
    <div id="tap">{ic("tap", 100)}</div>
    <div id="fc"><img src="assets/logo_urban.png" alt=""><div class="tx"><b>Urban Sports &amp; Rehab</b><span>TIPS ACL &amp; LUTUT</span></div>
      <div id="fb"><span id="fb1">Follow</span><span id="fb2">{ic("check", 30, "#070D24")}Done</span></div></div>
""", f"""
    tl.fromTo("#q div", {{ opacity: 0, x: -60 }}, {{ opacity: 1, x: 0, duration: 0.28, ease: "power3.out" }}, {rel(T_CTA, max(T_CTA + 0.1, T_ACLC - 0.4))});
    tl.fromTo("#bb", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.32, ease: "back.out(2.4)" }}, {rel(T_CTA, T_TEKC - 0.3)});
    tl.fromTo("#tap", {{ opacity: 0, x: 60, y: 60 }}, {{ opacity: 1, x: 0, y: 0, duration: 0.3, ease: "power2.out" }}, {rel(T_CTA, T_BIO - 0.35)});
    tl.to("#tap", {{ scale: 0.85, duration: 0.1, yoyo: true, repeat: 1 }}, {rel(T_CTA, T_BIO)});
    tl.to("#bb", {{ scale: 0.95, duration: 0.1, yoyo: true, repeat: 1 }}, {rel(T_CTA, T_BIO)});
    tl.fromTo("#rip", {{ opacity: 0.9, scale: 0.3 }}, {{ opacity: 0, scale: 1.6, duration: 0.5, ease: "power2.out", immediateRender: false }}, {rel(T_CTA, T_BIO + 0.05)});
    tl.to("#tap", {{ opacity: 0, duration: 0.2 }}, {rel(T_CTA, T_APP + 0.4)});
    tl.fromTo("#fc", {{ opacity: 0, x: -120 }}, {{ opacity: 1, x: 0, duration: 0.34, ease: "power4.out" }}, {rel(T_CTA, T_FOL - 0.2)});
    tl.to("#fb", {{ backgroundColor: "#C8FF2E", duration: 0.2 }}, {rel(T_CTA, T_TIPS)});
    tl.to("#fb1", {{ opacity: 0, duration: 0.12 }}, {rel(T_CTA, T_TIPS)});
    tl.fromTo("#fb2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {rel(T_CTA, T_TIPS + 0.05)});
    tl.to(["#q div", "#bb", "#fc"], {{ opacity: 0, duration: 0.2 }}, {rel(T_CTA, BODY - 0.2)});
""")

# ================================================================== 8. CAPTIONS (condensed italic caps, volt box on the active word)
CAP_POS = {s: (518, 312) for s in HOOK}
CAP_POS.update({4: (450, 1030), 5: (450, 1098), 6: (450, 1098), 7: (450, 1098), 8: (450, 1098), 9: (450, 1120), 10: (450, 1120),
                11: (450, 1010), 12: (450, 1010), 13: (450, 1010), 14: (450, 1010), 15: (450, 1040), 17: (450, 1120), 18: (450, 1120), 19: (450, 1120)})
chunks, cur = [], []
for w in FW:
    if w["seg"] == 0:                               # teaser: the big KENA ACL? title says it
        continue
    if cur and (CAP_POS.get(w["seg"]) != CAP_POS.get(cur[-1]["seg"]) or w["s"] - cur[-1]["e"] > 0.3 or len(cur) >= 3 or
                len(" ".join(x["w"] for x in cur + [w])) > 16):
        chunks.append(cur); cur = []
    cur.append(w)
chunks.append(cur)
cap_html, cap_js = [], []
KCOL = {"k-v": "#C8FF2E", "k-o": "#FF6A2B", "k-s": "#5CC8FF"}
SHADOW = "0 0 2px #070D24, 0 3px 0 #070D24, 3px 0 0 #070D24, -3px 0 0 #070D24, 0 -3px 0 #070D24, 0 8px 22px rgba(0,0,0,0.6)"
for k, ch in enumerate(chunks):
    a = ch[0]["s"] - 0.04
    nxt = chunks[k + 1][0]["s"] - 0.04 if k + 1 < len(chunks) else BODY
    seg_end = SEG[ch[-1]["seg"]]["start"] + SEG[ch[-1]["seg"]]["dur"]
    b = min(nxt, ch[-1]["e"] + 0.35, BODY - 0.02) if nxt - ch[-1]["e"] > 0.5 else nxt
    b = min(b, seg_end + 0.3) if CAP_POS.get(ch[-1]["seg"]) != CAP_POS.get(ch[-1]["seg"] + 1) else b
    cx, cy = CAP_POS[ch[0]["seg"]]
    words = "".join(f'<span class="w {KEY.get(x["w"], "")}" id="c{k}w{j}">{x["w"]}</span> ' for j, x in enumerate(ch)).strip()
    cap_html.append(f'    <div class="cl" style="top: {cy}px; left: {cx - 400}px;"><div class="cap" id="c{k}">{words}</div></div>')
    cap_js.append(f'    tl.fromTo("#c{k}", {{ opacity: 0, y: 14, skewX: -8 }}, {{ opacity: 1, y: 0, skewX: 0, duration: 0.12, ease: "power2.out" }}, {r(a)});')
    for j, x in enumerate(ch):
        on = r(max(a, x["s"] - 0.03)); off = r(ch[j + 1]["s"] - 0.03) if j + 1 < len(ch) else r(b)
        cap_js.append(f'    tl.set("#c{k}w{j}", {{ backgroundColor: "#C8FF2E", color: "#070D24", textShadow: "none", skewX: -8 }}, {on});')
        if j + 1 < len(ch):
            cap_js.append(f'    tl.set("#c{k}w{j}", {{ backgroundColor: "rgba(200,255,46,0)", color: "{KCOL.get(KEY.get(x["w"]), "#FFFFFF")}", textShadow: SH, skewX: 0 }}, {off});')
    cap_js.append(f'    tl.set("#c{k}", {{ opacity: 0 }}, {r(b)});')
cap_js.insert(0, f'    const SH = "{SHADOW}";')
add("caps", 0, BODY, """
    .cl { position: absolute; width: 800px; text-align: center; }
    .cap { display: inline-block; font: italic 800 62px 'BC', sans-serif; line-height: 1.0; text-transform: uppercase; color: var(--white); opacity: 0; white-space: nowrap;
           text-shadow: 0 0 2px #070D24, 0 3px 0 #070D24, 3px 0 0 #070D24, -3px 0 0 #070D24, 0 -3px 0 #070D24, 0 8px 22px rgba(0,0,0,0.6); }
    .w { display: inline-block; padding: 0 8px 2px; }
    .w { background: rgba(200,255,46,0); }
    .k-v { color: var(--volt); } .k-o { color: var(--orange); } .k-s { color: var(--sky); }
""", "\n".join(cap_html), "\n".join(cap_js), z=7)

# ================================================================== 9. TRANSITIONS (diagonal volt slash at each step; full frame -> kept in the audit render)
CUTS = [T_S1, T_S2, T_S3, T_S4, T_S5, T_CTA]
add("trans", 0, BODY, """
    .sl { position: absolute; left: -700px; top: -400px; width: 520px; height: 2800px; background: var(--volt); transform: rotate(18deg); opacity: 0; }
    .sl2 { position: absolute; left: -700px; top: -400px; width: 140px; height: 2800px; background: var(--white); transform: rotate(18deg); opacity: 0; }
""", "\n".join(f'    <div class="sl" id="s{k}"></div><div class="sl2" id="z{k}"></div>' for k in range(len(CUTS))),
    "\n".join(f'    tl.fromTo("#s{k}", {{ opacity: 1, x: 0 }}, {{ opacity: 1, x: 2400, duration: 0.36, ease: "power2.inOut", immediateRender: false }}, {r(c - 0.18)});\n'
              f'    tl.set("#s{k}", {{ opacity: 0 }}, {r(c + 0.19)});\n'
              f'    tl.fromTo("#z{k}", {{ opacity: 1, x: 0 }}, {{ opacity: 1, x: 2400, duration: 0.36, ease: "power2.inOut", immediateRender: false }}, {r(c - 0.12)});\n'
              f'    tl.set("#z{k}", {{ opacity: 0 }}, {r(c + 0.25)});' for k, c in enumerate(CUTS)), z=6)

# ================================================================== 10. END CARD
add("endcard", BODY, TOTAL, f"""
    #ebg {{ position: absolute; inset: 0; opacity: 0; background: linear-gradient(160deg, #0B1638 0%, #070D24 60%); }}
    #est {{ position: absolute; inset: 0; opacity: 0; background: repeating-linear-gradient(108deg, rgba(200,255,46,0.06) 0 18px, transparent 18px 70px); }}
    #elogo {{ width: 150px; height: 150px; border-radius: 30px; background: #fff; border: 5px solid var(--volt); display: inline-block; opacity: 0; }}
    #e1 {{ display: inline-block; font: italic 900 104px 'BC', sans-serif; line-height: 0.92; text-transform: uppercase; opacity: 0; }}
    #e2 {{ display: inline-block; font: 800 40px 'Barlow', sans-serif; color: var(--steel); opacity: 0; }}
    #etr {{ display: inline-flex; gap: 10px; opacity: 0; }}
    #etr i {{ width: 70px; height: 16px; background: var(--volt); transform: skewX(-18deg); }}
    #ewa {{ display: inline-block; padding: 12px 40px 10px; background: var(--volt); color: var(--ink); font: italic 900 58px 'BC', sans-serif; {SLANT} opacity: 0; }}
    #ewa small {{ font: 800 30px 'Barlow', sans-serif; margin-right: 14px; font-style: normal; }}
    #eloc {{ display: inline-block; font: 700 32px 'BC', sans-serif; color: var(--steel); letter-spacing: 0.08em; opacity: 0; }}
""", """
    <div id="ebg"></div><div id="est"></div>
    <div class="ctr" style="top: 282px;"><img id="elogo" src="assets/logo_urban.png" alt=""></div>
    <div class="ctr" style="top: 462px;"><div id="e1">Pulih ACL,<br><span class="v">step by step.</span></div></div>
    <div class="ctr" style="top: 672px;"><div id="etr"><i></i><i></i><i></i><i></i><i></i></div></div>
    <div class="ctr" style="top: 714px;"><div id="ewa"><small>WHATSAPP</small>017-800 8083</div></div>
    <div class="ctr" style="top: 856px;"><div id="e2">Assessment &amp; rehab lutut</div></div>
    <div class="ctr" style="top: 936px;"><div id="eloc">URBAN SPORTS &amp; REHAB CENTRE<br>TAMAN MOUNT AUSTIN, JB</div></div>
""", """
    tl.fromTo("#ebg", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0);
    tl.fromTo("#est", { opacity: 0, x: -80 }, { opacity: 1, x: 0, duration: 1.2, ease: "power2.out" }, 0.05);
    tl.fromTo("#elogo", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, 0.2);
    tl.fromTo("#e1", { opacity: 0, x: -80 }, { opacity: 1, x: 0, duration: 0.35, ease: "power4.out" }, 0.45);
    tl.fromTo("#etr", { opacity: 0 }, { opacity: 1, duration: 0.01 }, 0.75);
    tl.fromTo("#etr i", { scaleX: 0 }, { scaleX: 1, duration: 0.14, stagger: 0.07, ease: "power2.out" }, 0.75);
    tl.fromTo("#e2", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 1.0);
    tl.fromTo("#ewa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 1.25);
    tl.fromTo("#eloc", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 1.5);
    tl.to("#ewa", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.4);
""", z=8)

# ================================================================== SFX (Sonniss GDC bundles + house set)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
T_LV = T_DEMO5 + 1.35
CUES = [("whistle", 0.0, 0.16, 1.2), ("punch", max(0.05, T_KENA - 0.12) + 0.05, 0.3, 1.0), ("whoosh_a", TEASER[1] - 0.15, 0.2, None),
        ("swish", T_RAWATAN - 0.25, 0.22, None), ("impact", T_RAWATAN - 0.12, 0.2, 1.0), ("tick", T_PULIH - 0.05, 0.25, None)] + \
       [("pop", T_YANG + 0.22 * k, 0.26, None) for k in range(5)] + [("click_b", T_SAMPAI - 0.08, 0.3, None)] + \
       [("whoosh_c", c - 0.15, 0.22, None) for c in CUTS] + \
       [("punch", c + 0.2, 0.16, 0.8) for c in (max(T_S1 + 0.1, T_US - 0.3) + 0.1, T_S2 + 0.22, max(T_S3 + 0.1, T_MAN - 0.3) + 0.1, T_S4 + 0.2, T_S5 + 0.22)] + \
       [("scan", T_US, 0.2, None), ("confirm", T_INF - 0.02, 0.22, None), ("confirm", T_REP + 0.03, 0.22, None),
        ("glitch", T_EL, 0.12, 0.7), ("hbeep", T_TENS, 0.25, None), ("confirm", T_KUR2 + 0.03, 0.22, None), ("confirm", T_BLOOD - 0.02, 0.22, None),
        ("confirm", T_KET - 0.02, 0.22, None), ("tick", T_TEKAN, 0.25, None), ("confirm", T_REL - 0.02, 0.22, None),
        ("swipe", T_KUR4 - 0.6, 0.24, None), ("data", T_KUR4, 0.22, None), ("data", T_STR4, 0.22, None), ("pop", T_ANGKAT - 0.15, 0.28, None),
        ("data", T_KUR5, 0.22, None), ("data", T_NAIK - 0.2, 0.22, None), ("shimmer", T_NAIK + 0.3, 0.18, None),
        ("riser", T_LV - 0.05, 0.16, None), ("boom", T_LV, 0.24, 1.6), ("granted", T_LV + 0.1, 0.18, 1.6), ("tick", T_LV + 0.5, 0.2, None),
        ("pop", T_CTA + 0.1, 0.26, None), ("pop", T_TEKC - 0.3, 0.28, None), ("click", T_BIO, 0.3, None), ("whoosh_c", T_FOL - 0.2, 0.2, None),
        ("ping", T_TIPS + 0.05, 0.18, 0.9),
        ("whoosh_a", BODY - 0.05, 0.24, None), ("punch", BODY + 0.45, 0.18, 0.8), ("tick", BODY + 0.75, 0.2, None), ("pop", BODY + 1.25, 0.26, None),
        ("click", BODY + 2.4, 0.2, None)]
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
LOGO_BACK = r(T_S3 + 4.6)        # head mask audit: he leans into the top-left corner until ~25.3 s
vids, js = [], []
for i, s in enumerate(SEG):
    same_prev = i > 0 and SEG[i - 1]["clip"] == s["clip"]
    z0 = 1.06 if (same_prev and vids and 'data-z="1.06"' not in vids[-1]) else 1.0
    hb_ = HEADS[i]; ox, oy = (hb_[0] + hb_[2]) // 2, (hb_[1] + hb_[3]) // 2
    vids.append(f'''      <div id="w{i}" class="vw" data-z="{z0}" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#w{i}", {{ scale: {z0} }}, {{ scale: {r(z0 + 0.005 * s["dur"])}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
vids = [re.sub(r' data-z="[^"]*"', "", v) for v in vids]
vids.append(f'''      <div id="wt" class="vw" style="z-index: 2; transform-origin: 540px 700px;">
        <video id="vt" class="clip" src="assets/footage/WA0071.mp4" data-start="0" data-duration="{r(TEASER[1])}" data-media-start="{TEASER[0]}"
               data-track-index="1" data-has-audio="false" data-volume="0" playsinline></video>
      </div>''')
js.append(f'tl.fromTo("#wt", {{ scale: 1.12 }}, {{ scale: 1.0, duration: {r(TEASER[1])}, ease: "power2.out" }}, 0);')

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.32}, {"t": 0.9, "v": 0.17}, {"t": r(T_DEMO4 - 0.1), "v": 0.17}, {"t": r(T_DEMO4 + 0.25), "v": 0.4}, {"t": r(T_S5 - 0.25), "v": 0.4},
    {"t": r(T_S5 + 0.1), "v": 0.17}, {"t": r(T_DEMO5 - 0.1), "v": 0.17}, {"t": r(T_DEMO5 + 0.3), "v": 0.45}, {"t": r(T_CTA - 0.3), "v": 0.45},
    {"t": r(T_CTA + 0.05), "v": 0.17}, {"t": r(BODY - 0.15), "v": 0.17}, {"t": r(BODY + 0.25), "v": 0.7}, {"t": r(TOTAL - 0.9), "v": 0.7}, {"t": r(TOTAL - 0.05), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
fx_hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}_fx.html" data-start="{s}" data-duration="{d}" '
            f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
            for k, (n, s, d, z) in enumerate(SC) if n in FX_ONLY]
OVER = "\n".join(fx_hosts) if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{T_S3}" data-track-index="3">
      <img id="logo2" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="{LOGO_BACK}" data-duration="{r(BODY - LOGO_BACK)}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/inspired.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #070D24; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo, #logo2 {{ position: absolute; left: 119px; top: 236px; width: 60px; height: 60px; z-index: 7; border-radius: 12px; background: #fff;
              border: 3px solid #C8FF2E; }}
      #wm {{ position: absolute; left: 380px; top: 1700px; z-index: 9; font: italic 900 50px 'BC', sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("times: S1", T_S1, "S2", T_S2, "S3", T_S3, "S4", T_S4, "S5", T_S5, "DEMO5", T_DEMO5, "CTA", T_CTA, "BODY", BODY)

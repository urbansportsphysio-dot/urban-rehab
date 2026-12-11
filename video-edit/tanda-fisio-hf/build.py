"""HyperFrames project generator: Yamuna Ganesan, "3 tanda anda perlu jumpa fisio" (sakit belakang, Malay, talking head).

Story: hook (sakit belakang berulang-ulang? hari ni sakit, esok sakit) -> pain everywhere (duduk / kasut / jalan) ->
"tak apalah, boleh tahan, esoklah" -> credibility (17 tahun, pesakit datang bila dah teruk; tak payah tunggu teruk) ->
"macam mana nak tahu bila nak jumpa fisio?" -> TANDA 1 / 2 / 3 -> "kalau ada tiga tanda ini" -> CTA Urban -> end card.

Look (new, unlike every earlier video): "dashboard warning lights". The body is a car: a dark instrument cluster docks in
the lower band for the whole video (SAKIT gauge with a needle on the left, a trip-computer screen in the middle that shows
the captions, three tell-tale lights on the right that switch on one per TANDA), and amber/red chips in the top band.
It opens like an ignition self-test (all lights flash, needle sweeps). Carbon #0B0D10 glass, amber #FFB020 warning, red
#FF3B30 critical, teal #22E3C4 for "fisio / OK", ice #E8F1FF text; Saira Extra Condensed 900 titles, Saira Condensed 800
captions, Saira 800/600 UI (Saira has not been used before).

Faces: her long hair puts the head mask (hair + face) at y ~330-1240 for the whole talk, so graphics only use the top band
(y 236 to each segment's head top, heads.json) and the cluster at y 1250-1378. Safe zone x 0.10-0.86, y 0.12-0.72.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, re, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920
CX = 518
TL, TW = 196, 720            # top band: right of the logo badge, x 196-916
PX, PY, PW, PH = 112, 1146, 668, 100     # instrument cluster (below y 840 text must stay at x <= 780)
SS, SX0, SY0 = 0.8, 108, 130              # footage scaled 0.8 into the 'infotainment screen' (864x1536 at 108,136)
TOP = 304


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
FILMW = json.load(open(os.path.join(HERE, "film_words.json")))
# Whisper fixes keyed by film start time ("" drops the word). Checked against the per-clip passes.
FIX = {17.3: "tak apalah", 57.68: "", 74.66: "Centre", 70.28: "", 10.86: "ish", 44.6: "3"}
PROPER = {"urban": "Urban", "sports": "Sports", "rehab": "Rehab", "centre": "Centre"}
KEY = {"sakit": "a", "berulang-ulang": "a", "teruk": "r", "berbulan-bulan": "a", "tahan": "a", "esok": "a", "tidur": "a", "drive": "a",
       "duduk": "a", "kasut": "a", "jalan": "a", "kerap": "a", "balik": "a", "aktiviti": "a", "terbatas": "a", "tanda": "a", "tunggu": "r",
       "jangan": "r", "fisio": "t", "fisioterapi": "t", "17": "t", "tahun": "t", "sekarang": "t", "datang": "t", "Urban": "t", "Sports": "t",
       "Rehab": "t", "Centre": "t", "membantu": "t", "3": "a", "tiga": "a", "minit": "a", "lima": "a"}


def film_words():
    out = []
    for w in FILMW:
        txt = FIX.get(w["s"], w["w"])
        txt = re.sub(r"[,.!?]", "", txt).replace("-ulang", "ULANGX").replace("-bulan", "BULANX").strip()
        parts = [p for p in txt.split(" ") if p]
        for k, p in enumerate(parts):
            p = PROPER.get(p.lower(), p.lower())
            s = w["s"] + (w["e"] - w["s"]) * k / len(parts); e = w["s"] + (w["e"] - w["s"]) * (k + 1) / len(parts)
            mid = min(s + 0.7 * (e - s), BODY - 0.01)
            seg = next(i for i, sg in enumerate(SEG) if sg["start"] <= mid < sg["start"] + sg["dur"] + 1e-6)
            out.append(dict(w=p, s=r(s), e=r(min(e, BODY)), seg=seg))
    # glue the split "berulang -ulang" / "berbulan -bulan" back together
    res = []
    for w in out:
        if w["w"] in ("ulangx", "bulanx") and res:
            res[-1]["w"] += "-" + w["w"][:-1]; res[-1]["e"] = w["e"]
        else:
            res.append(w)
    return res


FW = film_words()


def wt(word, seg=None, k=0, end=False):
    segs = seg if isinstance(seg, (list, tuple)) else ([seg] if seg is not None else None)
    hits = [w for w in FW if w["w"].lower() == word.lower() and (segs is None or w["seg"] in segs)]
    return hits[k]["e" if end else "s"]


HOOK, PAIN, IGN, AUTH, Q, T1, T2, T3, PAY, CTA = (0, 1), (2,), (3,), (4, 5), (6,), (7,), (8,), (9, 10), (11,), (12,)
B = {name: SEG[g[0]]["start"] for name, g in dict(HOOK=HOOK, PAIN=PAIN, IGN=IGN, AUTH=AUTH, Q=Q, T1=T1, T2=T2, T3=T3, PAY=PAY, CTA=CTA).items()}
B["AUTH2"] = SEG[5]["start"]; B["END"] = BODY


def head_top(segs):
    return min(HEADS[i][1] for i in segs)


# ------------------------------------------------------------------ look
ROOT_CSS = ("--carbon: #0B0D10; --glass: rgba(12,15,20,0.9); --amber: #FFB020; --red: #FF3B30; --teal: #22E3C4; --ice: #E8F1FF; --dim: #5B6675;"
            " --off: #262C35;")
FONT_FACE = ("@font-face { font-family: 'SX'; src: url('assets/fonts/saira-extra-condensed-latin-900-normal.woff2') format('woff2'); font-weight: 900; font-display: block; }"
             " @font-face { font-family: 'SC'; src: url('assets/fonts/saira-condensed-latin-800-normal.woff2') format('woff2'); font-weight: 800; font-display: block; }"
             " @font-face { font-family: 'SC'; src: url('assets/fonts/saira-condensed-latin-700-normal.woff2') format('woff2'); font-weight: 700; font-display: block; }"
             " @font-face { font-family: 'Saira'; src: url('assets/fonts/saira-latin-800-normal.woff2') format('woff2'); font-weight: 800; font-display: block; }"
             " @font-face { font-family: 'Saira'; src: url('assets/fonts/saira-latin-600-normal.woff2') format('woff2'); font-weight: 600; font-display: block; }"
             " @font-face { font-family: 'Saira'; src: url('assets/fonts/saira-latin-900-italic.woff2') format('woff2'); font-weight: 900; font-style: italic; font-display: block; }")
BASE_CSS = f"""
    .top {{ position: absolute; left: {TL}px; width: {TW}px; }}
    .chip {{ display: inline-flex; align-items: center; gap: 14px; padding: 6px 22px 8px 14px; border-radius: 14px; background: var(--glass);
            border: 2px solid rgba(255,176,32,0.55); box-shadow: 0 10px 30px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.08); opacity: 0; }}
    .chip .tt {{ font: 900 60px 'SX', sans-serif; line-height: 1.0; text-transform: uppercase; color: var(--ice); white-space: nowrap; letter-spacing: 0.01em; }}
    .tag {{ display: inline-flex; align-items: center; gap: 6px; padding: 2px 12px 0; border-radius: 8px; background: var(--amber); color: var(--carbon);
           font: 800 30px 'SC', sans-serif; letter-spacing: 0.04em; white-space: nowrap; }}
    .tag.r {{ background: var(--red); color: var(--ice); }} .tag.t {{ background: var(--teal); }}
    .sub {{ display: inline-flex; align-items: center; gap: 12px; margin-top: 10px; padding: 4px 18px 6px; border-radius: 12px; background: var(--glass);
           font: 800 36px 'SC', sans-serif; color: var(--ice); text-transform: uppercase; white-space: nowrap; opacity: 0; }}
    .a {{ color: var(--amber); }} .rd {{ color: var(--red); }} .tl {{ color: var(--teal); }} .dm {{ color: #9AA6B5; }}
    .glow {{ filter: drop-shadow(0 0 8px rgba(255,176,32,0.9)); }}
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'Saira', sans-serif; color: var(--ice); }}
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


def rel(t0, t):
    return r(t - t0)


I = {   # 24x24 line icons, dashboard tell-tale style
    "warn": '<path d="M12 3L22 20H2z" fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/><path d="M12 9v5" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><circle cx="12" cy="17" r="1.4" fill="{c}"/>',
    "spine": '<rect x="9" y="2" width="6" height="4" rx="1.5" fill="{c}"/><rect x="8.5" y="7" width="7" height="4" rx="1.5" fill="{c}"/><rect x="8" y="12" width="8" height="4" rx="1.5" fill="{c}"/>'
             '<rect x="7.5" y="17" width="9" height="4.5" rx="1.8" fill="{c}"/><path d="M4 9l2 1.5M4 15l2-1M20 9l-2 1.5M20 15l-2-1" stroke="{c}" stroke-width="1.8" stroke-linecap="round"/>',
    "repeat": '<path d="M4 11a7 7 0 0112-5l2 2M20 13a7 7 0 01-12 5l-2-2" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/><path d="M18 3v5h-5M6 21v-5h5" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    "moon": '<path d="M20 14.5A8.5 8.5 0 019.5 4a8.5 8.5 0 1010.5 10.5z" fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/><path d="M15 5h3l-3 3h3" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "run": '<circle cx="14" cy="4" r="2.2" fill="{c}"/><path d="M8 21l3-6 3 2v5M11 15l1-5-4 1-2 3M12 10l3 3 3-1" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><path d="M3 21L21 3" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/>',
    "chair": '<path d="M7 3v10h10M7 13l-1 8M17 13l1 8M7 9h8" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    "shoe": '<path d="M3 17V9h4l2 3 4 1 6 1.5c1.5.4 2 1.4 2 2.5V17z" fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/><path d="M3 20h18" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>',
    "walk": '<circle cx="13" cy="4" r="2.2" fill="{c}"/><path d="M9 21l2-6 3 3v3M11 15l1-6-3 2v3M12 9l2 3 3 1" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    "bed": '<path d="M3 18V7M3 14h18v4M21 14v-2a3 3 0 00-3-3h-7v5" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="7" cy="11" r="2" fill="{c}"/>',
    "sun": '<circle cx="12" cy="14" r="4" fill="none" stroke="{c}" stroke-width="2.2"/><path d="M12 5v2M5 14H3M21 14h-2M6.5 8.5L5 7M17.5 8.5L19 7M3 20h18" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>',
    "wheel": '<circle cx="12" cy="12" r="9" fill="none" stroke="{c}" stroke-width="2.2"/><circle cx="12" cy="12" r="2.5" fill="{c}"/><path d="M3.5 10.5h6M14.5 10.5h6M12 14.5V21" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>',
    "clock": '<circle cx="12" cy="13" r="8" fill="none" stroke="{c}" stroke-width="2.2"/><path d="M12 9v4l3 2M4 5l3-2M20 5l-3-2" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>',
    "check": '<path d="M4 12.5l5 5L20 6.5" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18" stroke="{c}" stroke-width="3" stroke-linecap="round"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2.5" fill="none" stroke="{c}" stroke-width="2.2"/><path d="M3 10h18M8 2.5v5M16 2.5v5" stroke="{c}" stroke-width="2.2" stroke-linecap="round"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 006 6L16 13l5 2v4a2 2 0 01-2 2A17 17 0 013 5a2 2 0 012-2z" fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>',
}


def ic(name, s=40, c="#FFB020", cls=""):
    return f'<svg class="{cls}" viewBox="0 0 24 24" width="{s}" height="{s}">{I[name].format(c=c)}</svg>'


def pop_in(sel, at, d=0.28, y=-24):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, y: {y}, scale: 0.85 }}, {{ opacity: 1, y: 0, scale: 1, duration: {d}, ease: "back.out(2.2)" }}, {r(at)});'


def fade_out(sel, at, d=0.18):
    return f'    tl.to("{sel}", {{ opacity: 0, y: -12, duration: {d}, ease: "power2.in" }}, {r(at)});'


# ================================================================== CLUSTER (gauge + screen frame + 3 tell-tales), whole body
LIGHTS = [("repeat", "1"), ("moon", "2"), ("run", "3")]
GA = [  # (film time, needle value 0-100, ease duration)
    (0.0, 0, 0.01), (0.2, 100, 0.4), (0.62, 18, 0.35),
    (wt("sakit", HOOK, 0), 40, 0.4), (wt("esok", HOOK), 55, 0.4),
    (wt("duduk", PAIN), 60, 0.3), (wt("kasut", PAIN), 68, 0.3), (wt("jalan", PAIN), 76, 0.3),
    (wt("tahan", IGN), 72, 0.4), (wt("teruk", AUTH, 0), 96, 0.45), (wt("teruk", AUTH, 1), 92, 0.3),
    (B["Q"] + 0.2, 55, 0.5), (wt("balik", T1), 68, 0.35), (wt("tidur", T2), 78, 0.35), (wt("terbatas", T3), 88, 0.35),
    (wt("tanda", PAY), 100, 0.4), (wt("membantu", CTA), 12, 0.9)]


def ang(v):
    return r(-90 + 180 * v / 100)


g_js = []
for k, (tt, v, d) in enumerate(GA):
    g_js.append(f'    tl.to("#ndl", {{ rotation: {ang(v)}, duration: {d}, ease: "{"power2.out" if k else "none"}" }}, {r(tt)});')
    g_js.append(f'    tl.set("#gv", {{ textContent: "{v}" }}, {r(tt + d * 0.6)});')
    g_js.append(f'    tl.to("#gv", {{ color: "{"#FF3B30" if v >= 85 else ("#FFB020" if v >= 45 else "#22E3C4")}", duration: 0.15 }}, {r(tt + d * 0.6)});')
T_L = [wt("balik", T1), wt("tidur", T2), wt("aktiviti", T3)]
T_TANDA = wt("tanda", PAY)
l_js = []
for k in range(3):   # ignition self-test flash, then on one by one, then all red on "tiga tanda", back to amber on the CTA
    l_js += [f'    tl.to("#L{k}", {{ backgroundColor: "#3A2A08", borderColor: "#FFB020", duration: 0.05 }}, {r(0.22 + 0.08 * k)});',
             f'    tl.to("#L{k} svg", {{ opacity: 1, duration: 0.05 }}, {r(0.22 + 0.08 * k)});',
             f'    tl.to("#L{k}", {{ backgroundColor: "#151A21", borderColor: "#262C35", duration: 0.12 }}, {r(0.95 + 0.05 * k)});',
             f'    tl.to("#L{k} svg", {{ opacity: 0.22, duration: 0.12 }}, {r(0.95 + 0.05 * k)});',
             f'    tl.to("#L{k}", {{ backgroundColor: "#3A2A08", borderColor: "#FFB020", boxShadow: "0 0 26px rgba(255,176,32,0.85)", duration: 0.12 }}, {r(T_L[k])});',
             f'    tl.to("#L{k} svg", {{ opacity: 1, duration: 0.12 }}, {r(T_L[k])});',
             f'    tl.fromTo("#L{k}", {{ scale: 1.35 }}, {{ scale: 1, duration: 0.35, ease: "back.out(3)", immediateRender: false }}, {r(T_L[k])});',
             f'    tl.to("#L{k}", {{ backgroundColor: "#3A0E0B", borderColor: "#FF3B30", boxShadow: "0 0 30px rgba(255,59,48,0.95)", duration: 0.1 }}, {r(T_TANDA + 0.1 * k)});',
             f'    tl.to("#L{k}", {{ opacity: 0.35, duration: 0.12, yoyo: true, repeat: 7, ease: "steps(1)" }}, {r(T_TANDA + 0.4)});',
             f'    tl.to("#L{k}", {{ backgroundColor: "#0B2E29", borderColor: "#22E3C4", boxShadow: "0 0 22px rgba(34,227,196,0.8)", opacity: 1, duration: 0.2 }}, {r(wt("membantu", CTA) + 0.1 * k)});']
CL_CSS = f"""
    #cl {{ position: absolute; left: {PX}px; top: {PY}px; width: {PW}px; height: {PH}px; border-radius: 26px; opacity: 0;
           background: linear-gradient(180deg, rgba(22,26,33,0.94), rgba(8,10,13,0.95)); border: 2px solid #2B323C;
           box-shadow: 0 18px 50px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,255,255,0.09); }}
    #gw {{ position: absolute; left: 8px; top: 2px; width: 124px; height: 96px; }}
    #gv {{ position: absolute; left: 0; width: 124px; top: 42px; text-align: center; font: 900 34px 'SX', sans-serif; color: var(--teal); line-height: 1; }}
    #gl {{ position: absolute; left: 0; width: 124px; top: 72px; text-align: center; font: 700 16px 'SC', sans-serif; letter-spacing: 0.18em; color: #9AA6B5; line-height: 1; }}
    #ndl {{ position: absolute; left: 60px; top: 12px; width: 4px; height: 52px; border-radius: 3px; background: var(--ice); transform-origin: 2px 50px;
           box-shadow: 0 0 10px rgba(255,255,255,0.6); }}
    #hub {{ position: absolute; left: 55px; top: 56px; width: 14px; height: 14px; border-radius: 50%; background: var(--ice); border: 3px solid #0B0D10; }}
    #scr {{ position: absolute; left: 138px; top: 8px; width: 370px; height: 82px; border-radius: 14px; background: #05080A; border: 2px solid #1E252D;
            box-shadow: inset 0 0 24px rgba(34,227,196,0.10); overflow: hidden; }}
    #scr::after {{ content: ""; position: absolute; inset: 0; background: repeating-linear-gradient(0deg, rgba(255,255,255,0.035) 0 2px, transparent 2px 4px); }}
    #lts {{ position: absolute; left: 518px; top: 12px; display: flex; gap: 6px; }}
    .L {{ position: relative; width: 44px; height: 72px; border-radius: 12px; background: #151A21; border: 2px solid #262C35; display: flex;
          flex-direction: column; align-items: center; justify-content: center; gap: 2px; }}
    .L svg {{ opacity: 0.22; }}
    .L b {{ font: 800 16px 'SC', sans-serif; color: var(--dim); line-height: 1; }}
"""
add("cluster", 0, BODY, CL_CSS, f"""
    <div id="cl">
      <div id="gw"><svg width="124" height="76" viewBox="0 0 150 92">
          <path d="M18 80 A57 57 0 0 1 49 29" fill="none" stroke="#22E3C4" stroke-width="9" stroke-linecap="round"/>
          <path d="M57 25 A57 57 0 0 1 108 34" fill="none" stroke="#FFB020" stroke-width="9" stroke-linecap="round"/>
          <path d="M115 40 A57 57 0 0 1 132 80" fill="none" stroke="#FF3B30" stroke-width="9" stroke-linecap="round"/>
        </svg>
        <div id="ndl"></div><div id="hub"></div><div id="gv">0</div><div id="gl">SAKIT</div></div>
      <div id="scr"></div>
      <div id="lts">{"".join(f'<div class="L" id="L{k}">{ic(n, 28)}<b data-layout-ignore>{lab}</b></div>' for k, (n, lab) in enumerate(LIGHTS))}</div>
    </div>
""", f"""
    tl.fromTo("#cl", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, 0.02);
    tl.set("#ndl", {{ rotation: -90 }}, 0);
{chr(10).join(g_js)}
{chr(10).join(l_js)}
    tl.to("#cl", {{ borderColor: "#FF3B30", duration: 0.1, yoyo: true, repeat: 3 }}, {r(wt("teruk", AUTH, 0))});
    tl.to("#cl", {{ opacity: 0, y: 40, duration: 0.25, ease: "power2.in" }}, {r(BODY - 0.25)});
""", z=6)

# ================================================================== 1. HOOK (top band: big question, then HARI INI / ESOK)
T_PERNAH, T_BER, T_HARI, T_ESOK = 0.05, wt("berulang-ulang", HOOK), wt("hari", HOOK), wt("esok", HOOK)
add("hook", 0, B["PAIN"], f"""
    #h1 {{ position: absolute; left: {TL}px; top: {TOP}px; }}
    #h1 .l1 {{ display: inline-block; padding: 2px 18px 0; border-radius: 12px 12px 0 0; background: var(--amber); color: var(--carbon);
              font: 900 52px 'SX', sans-serif; line-height: 1.02; text-transform: uppercase; opacity: 0; }}
    #h1 .l2 {{ display: block; width: max-content; padding: 2px 18px 4px; border-radius: 0 12px 12px 12px; background: var(--glass); color: var(--ice);
              font: 900 56px 'SX', sans-serif; line-height: 1.0; text-transform: uppercase; opacity: 0; }}
    #h1 .l2 i {{ font-style: normal; color: var(--amber); }}
    #h2 {{ position: absolute; left: {TL}px; top: {TOP}px; display: flex; gap: 12px; }}
    .day {{ display: flex; align-items: center; gap: 10px; padding: 8px 18px 8px 12px; border-radius: 14px; background: var(--glass);
           border: 2px solid rgba(255,59,48,0.7); opacity: 0; }}
    .day b {{ font: 900 46px 'SX', sans-serif; text-transform: uppercase; line-height: 1; }}
""", f"""
    <div id="h1"><div class="l1">Sakit belakang</div><div class="l2">berulang-ulang <i>?</i></div></div>
    <div id="h2"><div class="day" id="d1">{ic("cal", 40, "#E8F1FF")}<b>Hari ini</b>{ic("warn", 40, "#FF3B30")}</div>
      <div class="day" id="d2">{ic("cal", 40, "#E8F1FF")}<b>Esok</b>{ic("warn", 40, "#FF3B30")}</div></div>
""", f"""
    tl.fromTo("#h1 .l1", {{ opacity: 0, x: -60 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power4.out" }}, 0.1);
    tl.fromTo("#h1 .l2", {{ opacity: 0, x: -60 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power4.out" }}, {r(T_BER - 0.15)});
    tl.to("#h1 .l2 i", {{ opacity: 0.2, duration: 0.08, yoyo: true, repeat: 5, ease: "steps(1)" }}, {r(T_BER + 0.4)});
    tl.to("#h1", {{ opacity: 0, x: -40, duration: 0.2, ease: "power2.in" }}, {r(T_HARI - 0.25)});
{pop_in("#d1", T_HARI - 0.05)}
{pop_in("#d2", T_ESOK - 0.05)}
    tl.to(".day svg:last-child", {{ opacity: 0.25, duration: 0.1, yoyo: true, repeat: 5, ease: "steps(1)" }}, {r(T_ESOK + 0.3)});
    tl.to(["#d1", "#d2"], {{ opacity: 0, duration: 0.18 }}, {r(B["PAIN"] - 0.2)});
""")

# ================================================================== 2. PAIN: duduk / kasut / jalan + "ish macam mana ni"
T_DUD, T_KAS, T_JAL, T_ISH = wt("duduk", PAIN), wt("kasut", PAIN), wt("jalan", PAIN), wt("ish", PAIN)
pc = [("chair", "Duduk lama", T_DUD), ("shoe", "Pakai kasut", T_KAS - 0.4), ("walk", "Jalan", T_JAL)]
add("pain", B["PAIN"], B["IGN"], f"""
    #pt {{ position: absolute; left: {TL}px; top: {TOP}px; }}
    #prow {{ position: absolute; left: {TL}px; top: {TOP + 88}px; display: flex; gap: 10px; }}
    .pc {{ display: flex; align-items: center; gap: 8px; padding: 6px 16px 6px 10px; border-radius: 14px; background: var(--glass);
          border: 2px solid rgba(255,176,32,0.6); opacity: 0; }}
    .pc b {{ font: 800 36px 'SC', sans-serif; text-transform: uppercase; white-space: nowrap; line-height: 1; }}
""", f"""
    <div id="pt"><div class="chip"><span class="tag">{ic("warn", 26, "#0B0D10")}AMARAN</span><span class="tt">Semua pun <span class="a">sakit</span></span></div></div>
    <div id="prow">{"".join(f'<div class="pc" id="pc{k}">{ic(n, 38)}<b>{lab}</b></div>' for k, (n, lab, _) in enumerate(pc))}</div>
""", f"""
{pop_in("#pt .chip", 0.08)}
""" + "\n".join(pop_in(f"#pc{k}", rel(B["PAIN"], tt - 0.08)) for k, (_, _, tt) in enumerate(pc)) + f"""
    tl.to(".pc", {{ x: 6, duration: 0.05, yoyo: true, repeat: 5 }}, {rel(B["PAIN"], T_ISH)});
    tl.to(".pc", {{ borderColor: "#FF3B30", duration: 0.1 }}, {rel(B["PAIN"], T_ISH)});
    tl.to(["#pt .chip", ".pc"], {{ opacity: 0, y: -12, duration: 0.18, stagger: 0.03 }}, {rel(B["PAIN"], B["IGN"] - 0.3)});
""")

# ================================================================== 3. IGNORE: berbulan-bulan, tak apalah boleh tahan, esoklah (snooze x2)
T_BB, T_TAK, T_TAHAN, T_E1, T_E2, T_FIS = (wt("berbulan-bulan", IGN), wt("tak", IGN), wt("tahan", IGN), wt("esok", IGN, 0), wt("esok", IGN, 1),
                                           wt("fisio", IGN))
add("ignore", B["IGN"], B["AUTH"], f"""
    #it {{ position: absolute; left: {TL}px; top: {TOP}px; }}
    #mo {{ position: relative; display: inline-block; width: 30px; height: 54px; vertical-align: -6px; }}
    #mo span {{ position: absolute; left: 0; top: 0; font: 900 60px 'SX', sans-serif; line-height: 60px; color: var(--amber); opacity: 0; }}
    #mo span:first-child {{ opacity: 1; }}
    #ab {{ position: absolute; left: {TL}px; top: {TOP + 88}px; display: flex; align-items: center; gap: 12px; }}
    #btn {{ display: inline-flex; align-items: center; gap: 10px; padding: 8px 20px; border-radius: 40px; background: #1B2027; border: 2px solid var(--dim);
           font: 800 36px 'SC', sans-serif; text-transform: uppercase; opacity: 0; }}
    #tap {{ position: absolute; left: 250px; top: 26px; width: 44px; height: 44px; border-radius: 50%; background: rgba(232,241,255,0.85); opacity: 0; }}
    .sz {{ position: absolute; left: {TL}px; display: flex; align-items: center; gap: 10px; padding: 6px 18px 6px 12px; border-radius: 14px; background: var(--glass);
          border: 2px solid rgba(232,241,255,0.35); opacity: 0; }}
    .sz b {{ font: 800 36px 'SC', sans-serif; text-transform: uppercase; white-space: nowrap; }}
    #wrn {{ position: absolute; left: {TL}px; top: 506px; opacity: 0; }}
""", f"""
    <div id="it"><div class="chip"><span class="tag r">{ic("clock", 26, "#E8F1FF")}DAH</span><span class="tt"><span id="mo"><span>1</span><span>3</span><span>6</span></span> bulan sakit?</span></div></div>
    <div id="ab"><div id="btn">{ic("warn", 34, "#5B6675")}<span>Abaikan</span><span class="dm">/ tahan je</span></div><div id="tap"></div></div>
    <div class="sz" id="s1" style="top: {TOP + 172}px;">{ic("clock", 36, "#E8F1FF")}<b>Esok lah <span class="dm">· snooze</span></b></div>
    <div class="sz" id="s2" style="top: {TOP + 172}px; left: {TL + 300}px;">{ic("clock", 36, "#E8F1FF")}<b>Esok lah lagi <span class="a">x2</span></b></div>
""", f"""
{pop_in("#it .chip", rel(B["IGN"], T_BB - 0.5))}
    tl.set("#mo span:nth-child(1)", {{ opacity: 0 }}, {rel(B["IGN"], T_BB + 0.2)});
    tl.fromTo("#mo span:nth-child(2)", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.12 }}, {rel(B["IGN"], T_BB + 0.2)});
    tl.set("#mo span:nth-child(2)", {{ opacity: 0 }}, {rel(B["IGN"], T_BB + 0.6)});
    tl.fromTo("#mo span:nth-child(3)", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.12 }}, {rel(B["IGN"], T_BB + 0.6)});
{pop_in("#btn", rel(B["IGN"], T_TAK - 0.1))}
    tl.fromTo("#tap", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.2 }}, {rel(B["IGN"], T_TAHAN - 0.2)});
    tl.to("#btn", {{ scale: 0.92, backgroundColor: "#2B323C", duration: 0.08, yoyo: true, repeat: 1 }}, {rel(B["IGN"], T_TAHAN)});
    tl.to("#tap", {{ opacity: 0, duration: 0.2 }}, {rel(B["IGN"], T_TAHAN + 0.25)});
{pop_in("#s1", rel(B["IGN"], T_E1 - 0.05))}
{pop_in("#s2", rel(B["IGN"], T_E2 - 0.05))}
    tl.to(["#s1", "#s2"], {{ x: 5, duration: 0.04, yoyo: true, repeat: 7 }}, {rel(B["IGN"], T_E2 + 0.3)});
    tl.to(["#it .chip", "#btn", "#s1", "#s2"], {{ opacity: 0, y: -12, duration: 0.18, stagger: 0.03 }}, {rel(B["IGN"], B["AUTH"] - 0.3)});
""")

# ================================================================== 4. AUTH: Yamuna Ganesan, 17 tahun; sakit dah teruk; tak payah tunggu teruk
T_SEB, T_17, T_TER, T_SEBN, T_TUNG = wt("sebagai", AUTH), wt("17", AUTH), wt("teruk", AUTH, 0), wt("sebenarnya", AUTH), wt("tunggu", AUTH)
add("auth", B["AUTH"], B["Q"], f"""
    #np {{ position: absolute; left: {TL}px; top: {TOP}px; opacity: 0; }}
    #np .nm {{ display: inline-block; padding: 2px 18px 0; border-radius: 12px 12px 0 0; background: var(--ice); color: var(--carbon);
              font: 900 56px 'SX', sans-serif; line-height: 1.02; text-transform: uppercase; }}
    #np .rl {{ display: flex; align-items: center; gap: 14px; width: max-content; padding: 6px 18px 8px 8px; border-radius: 0 12px 12px 12px; background: var(--glass); }}
    #np .yr {{ display: flex; align-items: baseline; gap: 6px; padding: 0 14px 2px; border-radius: 10px; background: var(--teal); color: var(--carbon); }}
    #np .yr b {{ font: 900 54px 'SX', sans-serif; line-height: 1; }}
    #np .yr span {{ font: 800 26px 'SC', sans-serif; }}
    #np .rl > span {{ font: 800 34px 'SC', sans-serif; text-transform: uppercase; }}
    #sw {{ position: absolute; left: 0; top: 0; width: 120px; height: 100%; background: linear-gradient(90deg, transparent, rgba(255,255,255,0.45), transparent); opacity: 0; }}
    #tr {{ position: absolute; left: {TL}px; top: {TOP + 142}px; }}
    #jt {{ position: absolute; left: {TL}px; top: {TOP}px; }}
    #jt .chip {{ border-color: rgba(255,59,48,0.8); }}
""", f"""
    <div id="np"><div class="nm">Yamuna Ganesan</div><div class="rl"><div class="yr"><b>17</b><span>TAHUN</span></div><span>Fisioterapis</span></div><div id="sw"></div></div>
    <div id="tr"><div class="sub" style="border: 2px solid rgba(255,59,48,0.8);">{ic("warn", 34, "#FF3B30")}Datang bila sakit <span class="rd">dah teruk</span></div></div>
    <div id="jt"><div class="chip"><span class="tag r">{ic("x", 24, "#E8F1FF")}JANGAN</span><span class="tt">Tunggu sampai <span class="rd">zon merah</span></span></div></div>
""", f"""
    tl.fromTo("#np", {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power4.out" }}, {rel(B["AUTH"], max(B["AUTH"] + 0.05, T_SEB - 0.1))});
    tl.fromTo("#np .yr", {{ scale: 0.5 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {rel(B["AUTH"], T_17 - 0.05)});
    tl.fromTo("#sw", {{ opacity: 1, x: -120 }}, {{ opacity: 1, x: 640, duration: 0.5, ease: "power2.inOut", immediateRender: false }}, {rel(B["AUTH"], T_17)});
    tl.set("#sw", {{ opacity: 0 }}, {rel(B["AUTH"], T_17 + 0.5)});
    tl.fromTo("#tr .sub", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {rel(B["AUTH"], T_TER - 1.3)});
    tl.to("#tr .sub", {{ x: 6, duration: 0.04, yoyo: true, repeat: 5 }}, {rel(B["AUTH"], T_TER)});
    tl.to(["#np", "#tr .sub"], {{ opacity: 0, y: -12, duration: 0.18 }}, {rel(B["AUTH"], B["AUTH2"] - 0.2)});
{pop_in("#jt .chip", rel(B["AUTH"], max(B["AUTH2"] + 0.02, T_SEBN - 0.05)))}
    tl.to("#jt .tag", {{ scale: 1.12, duration: 0.1, yoyo: true, repeat: 1 }}, {rel(B["AUTH"], T_TUNG)});
    tl.to("#jt .chip", {{ opacity: 0, duration: 0.18 }}, {rel(B["AUTH"], B["Q"] - 0.2)});
""")

# ================================================================== 5. Q: bila perlu jumpa fisio? -> 3 lampu amaran
T_MM, T_JUM = wt("macam", Q), wt("jumpa", Q)
add("q", B["Q"], B["T1"], f"""
    #qt {{ position: absolute; left: {TL}px; top: {TOP}px; }}
    #qt .chip {{ border-color: rgba(34,227,196,0.7); }}
    #qs {{ position: absolute; left: {TL}px; top: {TOP + 84}px; }}
""", f"""
    <div id="qt"><div class="chip"><span class="tag t">?</span><span class="tt">Bila perlu jumpa <span class="tl">fisio?</span></span></div></div>
    <div id="qs"><div class="sub">Tengok <span class="a">3 lampu amaran</span> ni {ic("warn", 30)}</div></div>
""", f"""
{pop_in("#qt .chip", 0.08)}
    tl.fromTo("#qs .sub", {{ opacity: 0, y: -10 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {rel(B["Q"], T_JUM - 0.8)});
    tl.to("#qs .sub", {{ opacity: 0, y: -12, duration: 0.18 }}, {rel(B["Q"], B["T1"] - 0.75)});   # her head rises before the cut
    tl.to("#qt .chip", {{ opacity: 0, y: -12, duration: 0.18 }}, {rel(B["Q"], B["T1"] - 0.2)});
""")


# ================================================================== 6-8. TANDA 1 / 2 / 3
def tanda(name, n, title, icon, a, b, subs):
    """subs: list of (html, time)"""
    sub_html = "".join(f'<div class="ts" id="{name}s{k}">{h}</div>' for k, (h, _) in enumerate(subs))
    js = (f'    tl.fromTo("#{name}c", {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power4.out" }}, 0.06);\n'
          f'    tl.fromTo("#{name}c .big", {{ scale: 1.8, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)" }}, 0.14);\n'
          + "\n".join(pop_in(f"#{name}s{k}", rel(a, tt), y=-16) for k, (_, tt) in enumerate(subs))
          + f'\n    tl.to(["#{name}c", "#{name} .ts"], {{ opacity: 0, y: -12, duration: 0.18, stagger: 0.02 }}, {rel(a, b - 0.22)});')
    add(name, a, b, f"""
    #{name}c {{ position: absolute; left: {TL}px; top: {TOP}px; display: flex; align-items: stretch; border-radius: 16px; overflow: hidden; background: var(--glass);
               border: 2px solid rgba(255,176,32,0.7); box-shadow: 0 10px 30px rgba(0,0,0,0.45); opacity: 0; }}
    #{name}c .nb {{ display: flex; align-items: center; gap: 6px; padding: 0 14px 0 12px; background: var(--amber); color: var(--carbon); }}
    #{name}c .big {{ font: 900 76px 'SX', sans-serif; line-height: 1; }}
    #{name}c .tx {{ padding: 4px 20px 6px 16px; }}
    #{name}c .tx small {{ display: block; font: 800 28px 'SC', sans-serif; letter-spacing: 0.14em; color: var(--amber); line-height: 1.1; }}
    #{name}c .tx b {{ display: block; font: 900 56px 'SX', sans-serif; text-transform: uppercase; line-height: 1.0; white-space: nowrap; }}
    #{name}r {{ position: absolute; left: {TL}px; top: {TOP + 96}px; display: flex; flex-wrap: wrap; gap: 10px; width: {TW}px; }}
    .ts {{ display: inline-flex; align-items: center; gap: 8px; padding: 5px 16px 5px 10px; border-radius: 12px; background: var(--glass);
          font: 800 30px 'SC', sans-serif; text-transform: uppercase; white-space: nowrap; border: 2px solid rgba(232,241,255,0.18); opacity: 0; }}
""", f"""
    <div id="{name}c"><div class="nb">{ic(icon, 44, "#0B0D10")}<span class="big">{n}</span></div><div class="tx"><small>TANDA {n} / 3</small><b>{title}</b></div></div>
    <div id="{name}r">{sub_html}</div>
""", js)


T_KAT, T_3H, T_BAL, T_KER = wt("katakan", T1), wt("3", T1), wt("balik", T1), wt("kerap", T1)
tanda("t1", 1, 'Sakit <span class="a">datang balik</span>', "repeat", B["T1"], B["T2"],
      [(f'{ic("cal", 32)}Lepas 3 hari <span class="a">sakit lagi</span>', T_3H - 0.1), (f'{ic("repeat", 32)}Makin <span class="a">kerap</span>', T_KER - 0.15)])
T_TID, T_BAN, T_DRV, T_DUD2 = wt("tidur", T2), wt("bangun", T2), wt("drive", T2), wt("duduk", T2)
tanda("t2", 2, 'Sakit <span class="a">ganggu rutin</span>', "moon", B["T2"], B["T3"],
      [(f'{ic("bed", 30)}Tidur', T_TID - 0.1), (f'{ic("sun", 30)}Bangun pagi', T_BAN - 0.1), (f'{ic("wheel", 30)}Drive', T_DRV - 0.1),
       (f'{ic("chair", 30)}Duduk 5 min', T_DUD2 - 0.1)])
T_AKT, T_DUL, T_SEK = wt("aktiviti", T3), wt("dulu", T3), wt("sekarang", T3)
tanda("t3", 3, 'Aktiviti <span class="a">terbatas</span>', "run", B["T3"], B["PAY"],
      [(f'Dulu boleh {ic("check", 32, "#22E3C4")}', T_DUL - 0.05), (f'Sekarang {ic("x", 32, "#FF3B30")}', T_SEK - 0.05)])

# ================================================================== 9. PAYOFF: 3/3 lampu menyala = masa jumpa fisio
T_KAL, T_INI, T_FISIO = wt("kalau", PAY), wt("inilah", PAY), wt("fisioterapi", PAY)
add("pay", B["PAY"], B["CTA"], f"""
    #pt3 {{ position: absolute; left: {TL}px; top: {TOP}px; }}
    #pt3 .chip {{ border-color: rgba(255,59,48,0.85); }}
    #pt3 .tt b {{ color: var(--red); font-weight: 900; }}
    #ps {{ position: absolute; left: {TL}px; top: {TOP + 82}px; }}
    #ps .sub {{ border: 2px solid rgba(34,227,196,0.8); font-size: 36px; }}
""", f"""
    <div id="pt3"><div class="chip"><span class="tag r">{ic("warn", 26, "#E8F1FF")}3 / 3</span><span class="tt">Lampu amaran <b>menyala</b></span></div></div>
    <div id="ps"><div class="sub">= Masa untuk jumpa <span class="tl">fisio</span> {ic("check", 34, "#22E3C4")}</div></div>
""", f"""
{pop_in("#pt3 .chip", rel(B["PAY"], T_TANDA - 0.1))}
    tl.to("#pt3 .tag", {{ scale: 1.15, duration: 0.1, yoyo: true, repeat: 3 }}, {rel(B["PAY"], T_TANDA + 0.3)});
    tl.fromTo("#ps .sub", {{ opacity: 0, y: -10, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {rel(B["PAY"], T_INI)});
    tl.to("#ps .sub", {{ scale: 1.05, duration: 0.14, yoyo: true, repeat: 1 }}, {rel(B["PAY"], T_FISIO)});
    tl.to(["#pt3 .chip", "#ps .sub"], {{ opacity: 0, y: -12, duration: 0.18 }}, {rel(B["PAY"], B["CTA"] - 0.2)});
""")

# ================================================================== 10. CTA: jangan tunggu, datang sekarang, Urban
T_JG, T_DS, T_URB, T_MEM = wt("jangan", CTA), wt("datang", CTA), wt("Urban", CTA), wt("membantu", CTA)
add("cta", B["CTA"], BODY, f"""
    #c1 {{ position: absolute; left: {TL}px; top: {TOP}px; display: flex; gap: 10px; }}
    .cb {{ display: inline-flex; align-items: center; gap: 8px; padding: 4px 18px 6px 12px; border-radius: 14px; font: 900 48px 'SX', sans-serif;
          text-transform: uppercase; line-height: 1.05; white-space: nowrap; opacity: 0; }}
    #cb1 {{ background: var(--red); color: var(--ice); }} #cb2 {{ background: var(--teal); color: var(--carbon); }}
    #c2 {{ position: absolute; left: {TL}px; top: {TOP}px; display: flex; align-items: center; gap: 12px; padding: 6px 20px 6px 8px; border-radius: 16px;
          background: var(--glass); border: 2px solid rgba(34,227,196,0.75); opacity: 0; }}
    #c2 img {{ width: 64px; height: 64px; border-radius: 12px; background: #fff; }}
    #c2 b {{ font: 900 44px 'SX', sans-serif; text-transform: uppercase; line-height: 1; white-space: nowrap; }}
""", f"""
    <div id="c1"><div class="cb" id="cb1">{ic("x", 34, "#E8F1FF")}Jangan tunggu</div><div class="cb" id="cb2">Datang sekarang</div></div>
    <div id="c2"><img src="assets/logo_urban.png" alt=""><b>Urban Sports &amp; Rehab <span class="tl">Centre</span></b></div>
""", f"""
{pop_in("#cb1", rel(B["CTA"], max(B["CTA"] + 0.05, T_JG - 0.1)))}
{pop_in("#cb2", rel(B["CTA"], T_DS - 0.05))}
    tl.to(["#cb1", "#cb2"], {{ opacity: 0, y: -12, duration: 0.18 }}, {rel(B["CTA"], T_URB - 0.35)});
    tl.fromTo("#c2", {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.32, ease: "power4.out" }}, {rel(B["CTA"], T_URB - 0.15)});
    tl.to("#c2", {{ borderColor: "#FFFFFF", duration: 0.12, yoyo: true, repeat: 1 }}, {rel(B["CTA"], T_MEM)});
    tl.to("#c2", {{ opacity: 0, duration: 0.2 }}, {rel(B["CTA"], BODY - 0.25)});
""")

# ================================================================== CAPTIONS on the trip-computer screen (one line, amber block on the active word)
SCR_X, SCR_Y, SCR_W = PX + 138, PY + 8, 370
chunks, cur = [], []
for w in FW:
    if cur and (w["s"] - cur[-1]["e"] > 0.5 or len(cur) >= 3 or len(" ".join(x["w"] for x in cur + [w])) > 16 or w["seg"] != cur[-1]["seg"] and
                SEG[w["seg"]]["clip"] != SEG[cur[-1]["seg"]]["clip"]):
        chunks.append(cur); cur = []
    cur.append(w)
chunks.append(cur)
KCOL = {"a": "#FFB020", "r": "#FF3B30", "t": "#22E3C4"}
cap_html, cap_js = [], []
for k, ch in enumerate(chunks):
    a = ch[0]["s"] - 0.04
    nxt = chunks[k + 1][0]["s"] - 0.04 if k + 1 < len(chunks) else BODY - 0.3
    b = min(nxt, ch[-1]["e"] + 0.45) if nxt - ch[-1]["e"] > 0.6 else nxt
    words = "".join(f'<span class="w" id="c{k}w{j}" style="color: {KCOL.get(KEY.get(x["w"]), "#E8F1FF")};">{x["w"]}</span> ' for j, x in enumerate(ch)).strip()
    cap_html.append(f'    <div class="cap" id="c{k}">{words}</div>')
    cap_js.append(f'    tl.fromTo("#c{k}", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.1, ease: "power2.out" }}, {r(a)});')
    for j, x in enumerate(ch):
        on = r(max(a, x["s"] - 0.03)); off = r(ch[j + 1]["s"] - 0.03) if j + 1 < len(ch) else r(b)
        col = KCOL.get(KEY.get(x["w"]), "#E8F1FF")
        cap_js.append(f'    tl.set("#c{k}w{j}", {{ backgroundColor: "{col}", color: "#0B0D10" }}, {on});')
        cap_js.append(f'    tl.set("#c{k}w{j}", {{ backgroundColor: "rgba(0,0,0,0)", color: "{col}" }}, {off});')
    cap_js.append(f'    tl.set("#c{k}", {{ opacity: 0 }}, {r(b)});')
add("caps", 0, BODY, f"""
    .cap {{ position: absolute; left: {SCR_X}px; top: {SCR_Y}px; width: {SCR_W}px; height: 82px; display: flex; align-items: center; justify-content: center; gap: 2px;
           font: 800 46px 'SC', sans-serif; text-transform: uppercase; line-height: 1; white-space: nowrap; opacity: 0;
           text-shadow: 0 0 12px rgba(232,241,255,0.25); }}
    .w {{ display: inline-block; padding: 4px 7px 2px; border-radius: 8px; }}
""", "\n".join(cap_html), "\n".join(cap_js), z=7)

# ================================================================== END CARD (the cluster's "service" screen)
add("endcard", BODY, TOTAL, f"""
    #ebg {{ position: absolute; inset: 0; opacity: 0; background: radial-gradient(ellipse at 48% 30%, #1A2029 0%, #0B0D10 65%); }}
    #elogo {{ position: absolute; left: {CX - 70}px; top: 300px; width: 140px; height: 140px; border-radius: 30px; background: #fff; border: 5px solid var(--amber); opacity: 0; }}
    #elt {{ position: absolute; left: 0; width: 1036px; top: 488px; display: flex; justify-content: center; gap: 16px; opacity: 0; }}
    #elt .L {{ width: 92px; height: 92px; border-radius: 20px; display: flex; align-items: center; justify-content: center; background: #3A2A08; border: 3px solid var(--amber);
              box-shadow: 0 0 28px rgba(255,176,32,0.7); }}
    #e1 {{ position: absolute; left: 0; width: 1036px; top: 610px; text-align: center; font: 900 86px 'SX', sans-serif; line-height: 0.98; text-transform: uppercase; opacity: 0; }}
    #ewa {{ position: absolute; left: {CX - 290}px; top: 820px; width: 580px; display: flex; align-items: center; justify-content: center; gap: 14px; padding: 14px 0;
           border-radius: 18px; background: var(--teal); color: var(--carbon); font: 900 62px 'SX', sans-serif; opacity: 0; }}
    #ewa small {{ font: 800 28px 'SC', sans-serif; letter-spacing: 0.08em; }}
    #eloc {{ position: absolute; left: 0; width: 1036px; top: 950px; text-align: center; font: 800 32px 'SC', sans-serif; color: var(--dim); letter-spacing: 0.08em; opacity: 0; }}
""", f"""
    <div id="ebg"></div>
    <img id="elogo" src="assets/logo_urban.png" alt="">
    <div id="elt">{"".join(f'<div class="L">{ic(n, 54)}</div>' for n, _ in LIGHTS)}</div>
    <div id="e1">Lampu amaran menyala?<br><span class="tl">Jumpa fisio.</span></div>
    <div id="ewa">{ic("phone", 50, "#0B0D10")}<small>WHATSAPP</small>017-800 8083</div>
    <div id="eloc">URBAN SPORTS &amp; REHAB CENTRE<br>TAMAN MOUNT AUSTIN, JB</div>
""", """
    tl.fromTo("#ebg", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0);
    tl.fromTo("#elogo", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, 0.15);
    tl.fromTo("#elt", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.4);
    tl.fromTo("#elt .L", { scale: 0.4 }, { scale: 1, duration: 0.3, stagger: 0.1, ease: "back.out(3)" }, 0.4);
    tl.fromTo("#e1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 0.75);
    tl.fromTo("#ewa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 1.15);
    tl.fromTo("#eloc", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 1.45);
    tl.to("#ewa", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.3);
""", z=8)

# ================================================================== SFX
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("click", 0.02, 0.35, None), ("holo", 0.2, 0.18, 1.0), ("data", 0.3, 0.18, None), ("whoosh_c", 0.08, 0.2, None), ("swish", T_BER - 0.15, 0.2, None),
        ("pop", T_HARI - 0.05, 0.26, None), ("warn", T_ESOK - 0.05, 0.14, 0.8),
        ("whoosh_a", B["PAIN"] - 0.1, 0.18, None)] + [("pop", tt - 0.08, 0.26, None) for _, _, tt in pc] + [("dizzy", T_ISH, 0.12, 0.8),
        ("whoosh_a", B["IGN"] - 0.1, 0.18, None), ("pop", T_BB - 0.5, 0.24, None), ("tick", T_BB + 0.2, 0.25, None), ("tick", T_BB + 0.6, 0.25, None),
        ("click_b", T_TAHAN, 0.32, None), ("notif", T_E1 - 0.05, 0.2, None), ("notif", T_E2 - 0.05, 0.22, None),
        ("whoosh_c", B["AUTH"] - 0.1, 0.2, None), ("swipe", T_SEB - 0.1, 0.24, None), ("shimmer", T_17, 0.16, None), ("alert", T_TER, 0.14, 0.9),
        ("punch", B["AUTH2"] + 0.05, 0.2, 0.8), ("whoosh_c", B["Q"] - 0.1, 0.2, None), ("pop", B["Q"] + 0.08, 0.26, None), ("data", T_JUM, 0.2, None)] + \
       [("whoosh_b", B[k] - 0.12, 0.2, None) for k in ("T1", "T2", "T3")] + [("punch", B[k] + 0.14, 0.2, 0.8) for k in ("T1", "T2", "T3")] + \
       [("warn", tt, 0.16, 0.9) for tt in T_L] + \
       [("pop", tt, 0.22, None) for tt in (T_3H - 0.1, T_KER - 0.15, T_TID - 0.1, T_BAN - 0.1, T_DRV - 0.1, T_DUD2 - 0.1, T_DUL - 0.05)] + \
       [("glitch", T_SEK - 0.05, 0.12, 0.6), ("whoosh_c", B["PAY"] - 0.1, 0.2, None), ("alarm", T_TANDA, 0.12, 1.2), ("confirm", T_INI, 0.24, None),
        ("whoosh_a", B["CTA"] - 0.1, 0.2, None), ("pop", T_JG - 0.1, 0.26, None), ("pop", T_DS - 0.05, 0.26, None), ("swipe", T_URB - 0.15, 0.22, None),
        ("granted", T_MEM, 0.16, 1.2),
        ("whoosh_a", BODY - 0.05, 0.24, None), ("punch", BODY + 0.45, 0.18, 0.8), ("tick", BODY + 0.45, 0.2, None), ("tick", BODY + 0.55, 0.2, None),
        ("tick", BODY + 0.65, 0.2, None), ("pop", BODY + 1.15, 0.26, None), ("click", BODY + 2.3, 0.2, None)]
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
    same_prev = i > 0 and SEG[i - 1]["clip"] == s["clip"]
    z0 = 1.0                      # no punch-ins: a bigger head would reach the top band / cluster
    hb_ = HEADS[i]; ox, oy = int((hb_[0] + hb_[2]) / 2 * SS), int((hb_[1] + hb_[3]) / 2 * SS)
    vids.append(f'''      <div id="w{i}" class="vw" data-z="{z0}" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#w{i}", {{ scale: {z0} }}, {{ scale: {r(z0 + 0.003 * s["dur"])}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
vids = [re.sub(r' data-z="[^"]*"', "", v) for v in vids]
vids = ['      <div id="dash"></div><div id="bez"></div>', '      <div id="scrn">'] + vids + ['        <div id="flash"></div>', '      </div>']
for i, s in enumerate(SEG[1:], 1):   # jump cuts: a quick screen flicker hides the jump (no punch-ins in this video)
    js.append(f'tl.fromTo("#flash", {{ opacity: 0.32 }}, {{ opacity: 0, duration: 0.14, ease: "power2.out", immediateRender: false }}, {s["start"]});')

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.3}, {"t": 0.9, "v": 0.15}, {"t": r(BODY - 0.15), "v": 0.15}, {"t": r(BODY + 0.25), "v": 0.6}, {"t": r(TOTAL - 0.9), "v": 0.6},
    {"t": r(TOTAL - 0.05), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{B['CTA']}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/elevator.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0B0D10; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      #dash {{ position: absolute; inset: 0; z-index: 0; background: radial-gradient(ellipse at 50% 100%, #2A1D08 0%, rgba(11,13,16,0) 45%),
              repeating-linear-gradient(45deg, #0E1115 0 6px, #0B0D10 6px 12px); }}
      #bez {{ position: absolute; left: {SX0 - 8}px; top: {SY0 - 8}px; width: {int(W * SS) + 16}px; height: {int(H * SS) + 16}px; border-radius: 44px; z-index: 0;
             background: linear-gradient(180deg, #2B323C, #12161B); box-shadow: 0 0 0 2px rgba(255,176,32,0.35), 0 30px 80px rgba(0,0,0,0.7); }}
      #scrn {{ position: absolute; left: {SX0}px; top: {SY0}px; width: {int(W * SS)}px; height: {int(H * SS)}px; border-radius: 36px; overflow: hidden; z-index: 1; background: #000; }}
      #flash {{ position: absolute; inset: 0; z-index: 3; background: #FFF4DC; opacity: 0; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {int(W * SS)}px; height: {int(H * SS)}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {int(W * SS)}px; height: {int(H * SS)}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 240px; width: 64px; height: 64px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid #FFB020; }}
      #wm {{ position: absolute; left: 330px; top: 1700px; z-index: 9; font: 900 60px 'SX', sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.25em; }}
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
print("beats:", {k: r(v) for k, v in B.items()})
print("head tops:", [h[1] for h in HEADS])

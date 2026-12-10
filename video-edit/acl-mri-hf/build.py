"""HyperFrames project generator: "Suspek ACL: perlu MRI / X-ray dulu?" explainer reel (Urban Sports & Rehab Centre).

Structure follows the client's reference reel (an orthopaedic surgeon's "X-ray vs CT vs MRI" explainer): hook title with scan
tiles and a name lower-third, a numbered "3 perkara" card, one scan panel per imaging type with an image on the left and a
checklist that builds on the right, keyword-coloured captions, a "RINGKASAN / SCREENSHOT NI" summary table, follow card.

Look (new, unlike every earlier video): "radiology viewer". Graphite panels with teal corner brackets like a PACS screen,
phosphor teal #39F3D0 for MRI / soft tissue, amber #FFB547 for X-ray / bone, coral #FF5C6C for the tear; Outfit 800/900
for titles and captions, Space Mono for DICOM-style labels; stylised SVG knee scans (knees.py) with a scan-line sweep.

Faces: graphics sit outside each segment's union head box (heads.json, MediaPipe mask every 0.25 s). Safe zone x 0.10-0.86,
y 0.12-0.72, centre x 0.48 (518 px); logo badge top-left, panels start under it (y >= 310).

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import knees  # noqa: E402

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920
CX, PX, PW = 518, 123, 790          # centre, panel left, panel width (x 123-913)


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
FILMW = json.load(open(os.path.join(HERE, "film_words.json")))     # film_tx.py: Whisper on the edited audio (film time)
# transcript fixes keyed by film start time -> text ("" drops the word).  Checked against the per-clip passes; flagged to the client.
FIX = {8.28: "assess", 20.28: "assess", 47.0: "assess", 14.44: "kena check", 15.78: "kena", 15.96: "check", 16.14: "",
       42.26: "", 42.7: "datang", 44.52: "perlu ke", 45.46: "perlu ke", 48.3: "nak", 49.18: ""}
PROPER = {"acl": "ACL", "mri": "MRI", "x-ray": "X-ray", "urban": "Urban"}
KEY = {"ACL": "k-c", "koyak": "k-c", "teruk": "k-c", "full": "k-c", "tear": "k-c", "MRI": "k-t", "ligament": "k-t", "meniscus": "k-t",
       "X-ray": "k-a", "tulang": "k-a", "fracture": "k-a", "grade": "k-a", "1": "k-a", "2": "k-a", "3": "k-a",
       "assess": "k-b", "muscle": "k-b", "strength": "k-b", "pain": "k-b", "scale": "k-b", "swelling": "k-b", "kena check": "k-b",
       "booking": "k-t", "appointment": "k-t", "bio": "k-t", "follow": "k-t", "tips": "k-t", "rehab": "k-t", "doktor": "k-b"}


def film_words():
    out = []
    for w in FILMW:
        txt = FIX.get(w["s"], w["w"])
        txt = re.sub(r"[,.!?]", "", txt).strip()
        if txt.startswith("-") and out:                                   # "X" + "-ray"
            out[-1]["w"] = PROPER.get((out[-1]["w"] + txt).lower(), out[-1]["w"] + txt); out[-1]["e"] = w["e"]; continue
        txt = PROPER.get(txt.lower(), txt.lower())
        if txt:
            mid = min(w["s"] + 0.7 * (w["e"] - w["s"]), BODY - 0.01)     # Whisper starts run early
            seg = next(i for i, sg in enumerate(SEG) if sg["start"] <= mid < sg["start"] + sg["dur"] + 1e-6)
            out.append(dict(w=txt, s=w["s"], e=min(w["e"], BODY), seg=seg))
    return out


FW = film_words()


def wt(word, seg=None, k=0, end=False):
    """film time of the k-th occurrence of caption word `word` [in segment seg]"""
    hits = [w for w in FW if w["w"].lower() == word.lower() and (seg is None or w["seg"] == seg)]
    return hits[k]["e" if end else "s"]


T_TAK = SEG[1]["start"]                       # WA0040 "tak semestinya"
T_CHECK = SEG[2]["start"]                     # "kena check ..."
T_REF = SEG[4]["start"]                       # WA0043
T_MRI = SEG[6]["start"]                       # WA0041
T_CTA = SEG[9]["start"]                       # WA0044
T_SUM = SEG[11]["start"]                      # "so tak perlu ke MRI"
T_BIO = SEG[12]["start"]                      # "kalau nak booking"
T_XR = wt("tapi", 8)

# ------------------------------------------------------------------ look
ROOT_CSS = ("--ink: #070B10; --panel: rgba(9,15,22,0.93); --hair: rgba(57,243,208,0.30); --teal: #39F3D0; --amber: #FFB547; --coral: #FF5C6C;"
            " --blue: #6CB6FF; --ice: #EAF6FF; --dim: #8FA6BA;")
FONT_FACE = ("@font-face { font-family: 'Outfit'; src: url('assets/fonts/Outfit-var.woff2') format('woff2'); font-weight: 100 900; font-display: block; }"
             " @font-face { font-family: 'Space Mono'; src: url('assets/fonts/SpaceMono-Bold.woff2') format('woff2'); font-weight: 700; font-display: block; }"
             " @font-face { font-family: 'Inter'; src: url('assets/fonts/Inter-800.woff2') format('woff2'); font-weight: 800; font-display: block; }")
BASE_CSS = f"""
    .ctr {{ position: absolute; left: {PX}px; width: {PW}px; text-align: center; }}
    .pan {{ position: absolute; left: {PX}px; width: {PW}px; background: var(--panel); border: 1.5px solid var(--hair); border-radius: 22px;
           box-shadow: 0 22px 50px rgba(0,0,0,0.55), inset 0 1px 0 rgba(255,255,255,0.06); color: var(--ice); }}
    .cb {{ position: absolute; width: 26px; height: 26px; border: 0 solid var(--teal); }}
    .cb.tl {{ left: -8px; top: -8px; border-left-width: 4px; border-top-width: 4px; border-top-left-radius: 8px; }}
    .cb.tr {{ right: -8px; top: -8px; border-right-width: 4px; border-top-width: 4px; border-top-right-radius: 8px; }}
    .cb.bl {{ left: -8px; bottom: -8px; border-left-width: 4px; border-bottom-width: 4px; border-bottom-left-radius: 8px; }}
    .cb.br {{ right: -8px; bottom: -8px; border-right-width: 4px; border-bottom-width: 4px; border-bottom-right-radius: 8px; }}
    .hd {{ display: flex; align-items: center; gap: 16px; padding: 20px 26px 0; }}
    .id {{ display: inline-block; padding: 5px 16px 3px; border-radius: 999px; background: var(--teal); color: var(--ink);
          font: 700 28px 'Space Mono', monospace; letter-spacing: 0.02em; }}
    .id.a {{ background: var(--amber); }} .id.c {{ background: var(--coral); }}
    .mono {{ font: 700 28px 'Space Mono', monospace; color: var(--dim); letter-spacing: 0.04em; }}
    .ttl {{ font-family: 'Outfit', sans-serif; font-weight: 900; line-height: 1.0; letter-spacing: -0.01em; }}
    .ui {{ font-family: 'Outfit', sans-serif; font-weight: 800; }}
    .t-t {{ color: var(--teal); }} .t-a {{ color: var(--amber); }} .t-c {{ color: var(--coral); }} .t-b {{ color: var(--blue); }} .t-d {{ color: var(--dim); }}
    .imgbox {{ position: relative; overflow: hidden; border-radius: 14px; border: 1.5px solid rgba(143,166,186,0.35); background: #000; }}
    .sweep {{ position: absolute; left: 0; right: 0; height: 90px; top: -90px; will-change: transform;
             background: linear-gradient(to bottom, rgba(57,243,208,0), rgba(57,243,208,0.28) 85%, rgba(57,243,208,0.95)); }}
"""
CORNERS = '<i class="cb tl"></i><i class="cb tr"></i><i class="cb bl"></i><i class="cb br"></i>'


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'Outfit', sans-serif; color: var(--ice); }}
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
        hide = "\n    .ui, .ttl, .mono, .id, .pan { visibility: hidden !important; }"
        open(p.replace(".html", "_fx.html"), "w").write(scene(name, r(b - a), css + hide, body, js))


def rel(t0, t):
    return r(t - t0)


def pan_in(sel, at, y=30):
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, y: {y}, scale: 0.97 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.38, ease: "power3.out" }}, {r(at)});\n'
            f'    tl.fromTo("{sel} .cb", {{ opacity: 0, scale: 1.8 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power2.out", stagger: 0.04 }}, {r(at + 0.12)});')


def pan_out(sel, at):
    return f'    tl.to("{sel}", {{ opacity: 0, y: -16, duration: 0.22, ease: "power2.in" }}, {r(at)});'


def sweep(sel, at, dur=0.7, h=404):
    return f'    tl.fromTo("{sel}", {{ y: 0 }}, {{ y: {h + 90}, duration: {dur}, ease: "power1.inOut", immediateRender: false }}, {r(at)});'


ICON = {
    "check": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "cross": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round"/></svg>',
    "warn": '<svg viewBox="0 0 48 48" width="{s}" height="{s}"><path d="M24 5L45 42H3z" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/><path d="M24 18v12M24 35v2" stroke="{c}" stroke-width="4.5" stroke-linecap="round"/></svg>',
    "clip": '<svg viewBox="0 0 48 48" width="{s}" height="{s}"><rect x="9" y="7" width="30" height="36" rx="4" fill="none" stroke="{c}" stroke-width="3.6"/><path d="M18 4h12v7H18z" fill="{c}"/><path d="M15 22l4 4 7-8M15 34h18" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "doc": '<svg viewBox="0 0 48 48" width="{s}" height="{s}"><circle cx="24" cy="14" r="8" fill="none" stroke="{c}" stroke-width="3.6"/><path d="M8 44c0-10 7-16 16-16s16 6 16 16" fill="none" stroke="{c}" stroke-width="3.6"/><path d="M24 30v8M20 34h8" stroke="{c}" stroke-width="3.4" stroke-linecap="round"/></svg>',
    "dumb": '<svg viewBox="0 0 48 48" width="{s}" height="{s}"><path d="M6 18v12M12 13v22M36 13v22M42 18v12M12 24h24" fill="none" stroke="{c}" stroke-width="4.5" stroke-linecap="round"/></svg>',
    "drop": '<svg viewBox="0 0 48 48" width="{s}" height="{s}"><path d="M24 5C17 16 11 23 11 30a13 13 0 0026 0c0-7-6-14-13-25z" fill="none" stroke="{c}" stroke-width="3.8" stroke-linejoin="round"/><path d="M18 31a6 6 0 006 6" fill="none" stroke="{c}" stroke-width="3.4" stroke-linecap="round"/></svg>',
    "cal": '<svg viewBox="0 0 48 48" width="{s}" height="{s}"><rect x="6" y="10" width="36" height="32" rx="5" fill="none" stroke="{c}" stroke-width="3.8"/><path d="M6 20h36M16 5v9M32 5v9" stroke="{c}" stroke-width="3.8" stroke-linecap="round"/><path d="M17 30l5 5 9-9" fill="none" stroke="{c}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "cam": '<svg viewBox="0 0 48 48" width="{s}" height="{s}"><path d="M5 15h9l4-6h12l4 6h9v26H5z" fill="none" stroke="{c}" stroke-width="3.6" stroke-linejoin="round"/><circle cx="24" cy="27" r="8" fill="none" stroke="{c}" stroke-width="3.6"/></svg>',
    "hand": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><path d="M24 30V10a5 5 0 0110 0v18l12 3c5 1 7 5 6 10l-3 13H26L13 40a5 5 0 017-7l4 4z" fill="#EAF6FF" stroke="#070B10" stroke-width="3" stroke-linejoin="round"/></svg>',
}


def ic(name, s=40, c="#39F3D0"):
    return ICON[name].format(s=s, c=c)


# ================================================================== 1. HOOK  (0 -> T_TAK)
hb = HEADS[0]
T_SUSPEK, T_MRI0, T_XR0, T_REHAB, T_DULU = wt("suspek", 0), wt("MRI", 0), wt("X-ray", 0), wt("rehab", 0), wt("dulu", 0)
TILE_W, TILE_H, TILE_Y = 236, 268, 566
add("hook", 0, T_TAK, f"""
    #chip {{ position: absolute; left: {CX}px; top: 300px; transform: translateX(-50%); padding: 6px 20px 4px; border-radius: 12px; background: var(--coral); color: var(--ink);
            font: 700 30px 'Space Mono', monospace; letter-spacing: 0.02em; opacity: 0; }}
    #h1 {{ display: inline-block; font-size: 100px; padding: 6px 30px 12px; border-radius: 20px; background: rgba(7,11,16,0.86); opacity: 0; }}
    #h1 .vs {{ font-size: 60px; color: var(--ice); opacity: 0.85; margin: 0 14px; vertical-align: 14px; }}
    #h2 {{ display: inline-block; font: 800 46px Outfit, sans-serif; padding: 6px 22px 8px; border-radius: 14px; background: rgba(7,11,16,0.82); opacity: 0; }}
    .tile {{ position: absolute; top: {TILE_Y}px; width: {TILE_W}px; opacity: 0; }}
    .tile .imgbox {{ height: {TILE_H - 64}px; }}
    .tile .lab {{ margin-top: 8px; padding: 6px 0 4px; border-radius: 12px; background: rgba(7,11,16,0.88); text-align: center; }}
    .tile .lab b {{ display: block; font: 900 34px Outfit, sans-serif; line-height: 1.0; }}
    .tile .lab span {{ font: 700 28px 'Space Mono', monospace; color: var(--ice); letter-spacing: 0.06em; }}
    #lt {{ position: absolute; left: {PX}px; top: 948px; display: flex; align-items: stretch; opacity: 0; }}
    #lt .bar {{ width: 8px; border-radius: 4px; background: var(--teal); margin-right: 14px; }}
    #lt .tx {{ padding: 10px 22px 12px; border-radius: 14px; background: rgba(7,11,16,0.86); }}
    #lt b {{ display: block; font: 900 44px Outfit, sans-serif; line-height: 1.05; }}
    #lt span {{ font: 700 28px 'Space Mono', monospace; color: var(--teal); letter-spacing: 0.02em; }}
""", f"""
    <div id="chip">SUSPEK KECEDERAAN ACL?</div>
    <div class="ctr" style="top: 360px;"><div id="h1" class="ttl"><span class="t-t">MRI</span><span class="vs">/</span><span class="t-a">X-RAY</span></div></div>
    <div class="ctr" style="top: 930px;"><div id="h2">perlu buat dulu sebelum rehab?</div></div>
    <div class="tile" id="tm" style="left: {hb[0] - 26 - TILE_W}px;"><div class="imgbox">{knees.mri('hm')}<div class="sweep" id="swm"></div></div>
      <div class="lab"><b class="t-t">MRI</b><span>LIGAMEN</span></div></div>
    <div class="tile" id="tx" style="left: {hb[2] + 22}px;"><div class="imgbox">{knees.xray('hx')}<div class="sweep" id="swx"></div></div>
      <div class="lab"><b class="t-a">X-RAY</b><span>TULANG</span></div></div>
    <div id="lt"><div class="bar"></div><div class="tx"><b>Fisioterapis</b><span>URBAN SPORTS &amp; REHAB CENTRE</span></div></div>
""", f"""
    tl.fromTo("#chip", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "back.out(2)" }}, {r(max(0.05, T_SUSPEK - 0.1))});
    tl.fromTo("#lt", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }}, 0.35);
    tl.fromTo("#lt .bar", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.3, ease: "power2.out" }}, 0.35);
    tl.to("#lt", {{ opacity: 0, x: -30, duration: 0.25 }}, {r(T_MRI0 - 0.3)});
    tl.fromTo("#h1", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }}, {r(T_MRI0 - 0.08)});
    tl.fromTo("#tm", {{ opacity: 0, x: -50 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, {r(T_MRI0 - 0.05)});
{sweep("#swm", T_MRI0 + 0.15, 0.7, TILE_H - 64)}
    tl.fromTo("#tx", {{ opacity: 0, x: 50 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, {r(T_XR0 - 0.05)});
{sweep("#swx", T_XR0 + 0.15, 0.7, TILE_H - 64)}
    tl.fromTo("#h2", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, {r(T_REHAB - 0.45)});
    tl.to("#h2", {{ scale: 1.06, duration: 0.12, yoyo: true, repeat: 1 }}, {r(T_DULU)});
    tl.to(["#chip", "#h1", "#h2", "#tm", "#tx"], {{ opacity: 0, duration: 0.2 }}, {rel(0, T_TAK - 0.18)});
""")

# ================================================================== 2. TAK SEMESTINYA + GRED  (T_TAK -> T_CHECK)
T_ASSESS1 = wt("assess", 1)
T_G = [wt("1", 1), wt("2", 1), wt("3", 1)]
GR = [("1", "Regang", "#39F3D0"), ("2", "Koyak separa", "#FFB547"), ("3", "Putus", "#FF5C6C")]
gcards = "".join(f'<div class="gc" id="g{k}" style="--c: {c};"><span class="mono">GRED</span><b>{n}</b><i>{lab}</i></div>' for k, (n, lab, c) in enumerate(GR))
add("tak", T_TAK, T_CHECK, f"""
    #q {{ display: inline-block; position: relative; font: 800 44px Outfit, sans-serif; color: var(--ice); padding: 4px 20px 6px; border-radius: 12px;
          background: rgba(7,11,16,0.82); opacity: 0; }}
    #qs {{ position: absolute; left: 10px; right: 10px; top: 50%; height: 6px; margin-top: -3px; background: var(--coral); border-radius: 3px; transform-origin: left center; }}
    #st {{ display: inline-block; font-size: 84px; white-space: nowrap; color: var(--teal); padding: 4px 30px 10px; border-radius: 20px; background: rgba(7,11,16,0.86); text-shadow: 0 0 30px rgba(57,243,208,0.45); opacity: 0; }}
    #gp {{ top: 318px; height: 392px; opacity: 0; }}
    .row3 {{ display: flex; gap: 18px; padding: 22px 26px 0; }}
    .gc {{ flex: 1; height: 196px; border-radius: 18px; border: 2px solid rgba(143,166,186,0.35); background: rgba(255,255,255,0.03); text-align: center;
           padding-top: 14px; opacity: 0.35; }}
    .gc b {{ display: block; font: 900 92px Outfit, sans-serif; line-height: 1.0; color: var(--c); }}
    .gc i {{ display: block; font: 800 34px Outfit, sans-serif; font-style: normal; color: var(--ice); }}
    #sev {{ position: relative; margin: 26px 26px 0; height: 16px; border-radius: 8px; background: linear-gradient(90deg, #39F3D0, #FFB547 50%, #FF5C6C); }}
    #mk {{ position: absolute; top: -14px; left: 0; width: 0; height: 0; border-left: 13px solid transparent; border-right: 13px solid transparent;
           border-top: 16px solid var(--ice); margin-left: -13px; opacity: 0; }}
""", f"""
    <div class="ctr" style="top: 330px;"><div id="q">perlu MRI / X-ray dulu?<i id="qs"></i></div></div>
    <div class="ctr" style="top: 420px;"><div id="st" class="ttl">TAK SEMESTINYA</div></div>
    <div class="pan" id="gp">{CORNERS}
      <div class="hd"><span class="id">FISIO · ASSESS</span><span class="mono">TAHAP KECEDERAAN ACL</span></div>
      <div class="row3">{gcards}</div>
      <div id="sev"><i id="mk"></i></div>
    </div>
""", f"""
    tl.fromTo("#q", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.22 }}, 0.0);
    tl.fromTo("#qs", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.25, ease: "power2.inOut" }}, 0.3);
    tl.fromTo("#st", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.6)" }}, 0.12);
    tl.to(["#q", "#st"], {{ opacity: 0, y: -20, duration: 0.22 }}, {rel(T_TAK, T_ASSESS1 - 0.25)});
{pan_in("#gp", rel(T_TAK, T_ASSESS1 - 0.05))}
""" + "\n".join(f'    tl.to("#g{k}", {{ opacity: 1, borderColor: "{c}", backgroundColor: "rgba(255,255,255,0.07)", duration: 0.15 }}, {rel(T_TAK, T_G[k] - 0.05)});\n'
                f'    tl.fromTo("#g{k} b", {{ scale: 1.5 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {rel(T_TAK, T_G[k] - 0.05)});\n'
                f'    tl.to("#mk", {{ opacity: 1, x: {round((0.16 + 0.34 * k) * (PW - 52))}, duration: 0.25, ease: "power2.out" }}, {rel(T_TAK, T_G[k] - 0.05)});'
                for k, (_, _, c) in enumerate(GR)) + f"""
{pan_out("#gp", rel(T_TAK, T_CHECK - 0.24))}
""")

# ================================================================== 3. 3 PERKARA FISIO CHECK  (T_CHECK -> T_REF)
T_C = [wt("muscle", 2), wt("pain", 3), wt("swelling", 3)]
ROWS = [("01", "Kekuatan otot", "MUSCLE STRENGTH", ic("dumb", 52, "#6CB6FF")),
        ("02", "Skala sakit", "PAIN SCALE 0-10", '<div class="ps"><i></i></div>'),
        ("03", "Bengkak", "SWELLING", ic("drop", 50, "#6CB6FF"))]
rows = "".join(f'<div class="cr" id="r{k}"><span class="no">{n}</span><div class="tx"><b>{a}</b><span class="mono">{b}</span></div><div class="icn">{i}</div>'
               f'<div class="ok">{ic("check", 34, "#070B10")}</div></div>' for k, (n, a, b, i) in enumerate(ROWS))
add("check", T_CHECK, T_REF, """
    #cp { top: 318px; height: 410px; opacity: 0; }
    #ch { display: flex; align-items: baseline; gap: 16px; padding: 20px 28px 4px; }
    #ch b { font: 900 76px Outfit, sans-serif; color: var(--amber); line-height: 0.9; }
    #ch span { font: 900 44px Outfit, sans-serif; letter-spacing: 0.01em; }
    .cr { display: flex; align-items: center; gap: 18px; margin: 12px 24px 0; height: 92px; padding: 0 18px; border-radius: 16px;
          background: rgba(108,182,255,0.08); border: 1.5px solid rgba(108,182,255,0.3); opacity: 0; }
    .cr .no { font: 700 30px 'Space Mono', monospace; color: var(--ink); background: var(--blue); border-radius: 10px; padding: 4px 10px 2px; }
    .cr .tx { flex: 1; text-align: left; line-height: 1.05; }
    .cr .tx b { display: block; font: 800 42px Outfit, sans-serif; }
    .cr .tx .mono { font-size: 28px; color: var(--blue); }
    .cr .icn { width: 120px; display: flex; justify-content: center; }
    .ps { position: relative; width: 112px; height: 14px; border-radius: 7px; background: linear-gradient(90deg, #39F3D0, #FFB547, #FF5C6C); }
    .ps i { position: absolute; top: -7px; left: 70%; width: 28px; height: 28px; margin-left: -14px; border-radius: 50%; background: var(--ice); border: 4px solid var(--ink); }
    .cr .ok { width: 46px; height: 46px; border-radius: 50%; background: var(--teal); display: flex; align-items: center; justify-content: center; opacity: 0; }
""", f"""
    <div class="pan" id="cp">{CORNERS}
      <div id="ch"><b>3</b><span>PERKARA FISIO CHECK</span></div>
      {rows}
    </div>
""", pan_in("#cp", 0.0) + "\n" + "\n".join(
    f'    tl.fromTo("#r{k}", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {rel(T_CHECK, max(T_CHECK + 0.15, T_C[k] - 0.12))});\n'
    f'    tl.fromTo("#r{k} .ok", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {rel(T_CHECK, T_C[k] + 0.35)});'
    for k in range(3)) + f"""
    tl.fromTo(".ps i", {{ x: -69 }}, {{ x: 0, duration: 0.5, ease: "power2.out" }}, {rel(T_CHECK, T_C[1])});
{pan_out("#cp", rel(T_CHECK, T_REF - 0.24))}
""")

# ================================================================== 4. BILA PERLU RUJUK  (T_REF -> T_MRI)
T_AS, T_FULL, T_REFER, T_DOK, T_M4, T_X4 = (wt("assess", 4), wt("full", 4), wt("refer", 5), wt("doktor", 5), wt("MRI", 5), wt("X-ray", 5))
NODES = [("n0", ic("clip", 58, "#39F3D0"), "Assessment", "fisio", "#39F3D0"), ("n1", ic("warn", 58, "#FF5C6C"), "ACL", "full tear?", "#FF5C6C"),
         ("n2", ic("doc", 58, "#6CB6FF"), "Rujuk", "doktor", "#6CB6FF")]
nodes = "".join(f'<div class="nd" id="{i}" style="--c: {c};">{svg}<b>{a}</b><span>{b}</span></div>' + ('<svg class="ar" id="a%d" viewBox="0 0 60 24" width="60" height="24"><path d="M2 12h50M42 3l10 9-10 9" fill="none" stroke="#8FA6BA" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>' % k if k < 2 else "")
                for k, (i, svg, a, b, c) in enumerate(NODES))
add("refer", T_REF, T_MRI, """
    #fp { top: 318px; height: 336px; opacity: 0; }
    #fr { display: flex; align-items: center; justify-content: center; gap: 6px; padding: 24px 22px 0; }
    .nd { width: 214px; height: 178px; border-radius: 18px; border: 2px solid var(--c); background: rgba(255,255,255,0.04); text-align: center; padding-top: 16px; opacity: 0; }
    .nd b { display: block; font: 900 38px Outfit, sans-serif; line-height: 1.1; margin-top: 6px; }
    .nd span { font: 800 30px Outfit, sans-serif; color: var(--c); }
    .ar { opacity: 0; }
    #n1 { background: rgba(255,92,108,0.1); }
    #sc { display: flex; justify-content: flex-end; gap: 14px; padding: 18px 40px 0; opacity: 0; }
    #sc .mono { align-self: center; color: var(--ice); }
    .chp { padding: 6px 22px 4px; border-radius: 12px; font: 900 36px Outfit, sans-serif; color: var(--ink); opacity: 0; }
""", f"""
    <div class="pan" id="fp">{CORNERS}
      <div class="hd"><span class="id c">BILA PERLU RUJUK?</span><span class="mono">PROTOKOL FISIO</span></div>
      <div id="fr">{nodes}</div>
      <div id="sc"><span class="mono">UNTUK BUAT &rarr;</span><span class="chp" id="cm" style="background: #39F3D0;">MRI</span><span class="chp" id="cx" style="background: #FFB547;">X-RAY</span></div>
    </div>
""", pan_in("#fp", 0.0) + f"""
    tl.fromTo("#n0", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, {rel(T_REF, max(T_REF + 0.2, T_AS - 0.1))});
    tl.fromTo("#a0", {{ opacity: 0, x: -10 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {rel(T_REF, T_FULL - 0.4)});
    tl.fromTo("#n1", {{ opacity: 0, scale: 1.3 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2)" }}, {rel(T_REF, T_FULL - 0.1)});
    tl.to("#n1", {{ backgroundColor: "rgba(255,92,108,0.35)", duration: 0.12, yoyo: true, repeat: 3 }}, {rel(T_REF, T_FULL + 0.2)});
    tl.fromTo("#a1", {{ opacity: 0, x: -10 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {rel(T_REF, T_REFER - 0.3)});
    tl.fromTo("#n2", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, {rel(T_REF, T_REFER - 0.05)});
    tl.to("#sc", {{ opacity: 1, duration: 0.2 }}, {rel(T_REF, T_M4 - 0.2)});
    tl.fromTo("#cm", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {rel(T_REF, T_M4 - 0.05)});
    tl.fromTo("#cx", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {rel(T_REF, T_X4 - 0.05)});
{pan_out("#fp", rel(T_REF, T_MRI - 0.24))}
""")


# ================================================================== 5/6. MRI and X-RAY panels  (T_MRI -> T_XR -> T_CTA)
def scan_panel(pid, idc, idlab, view, img, big, bigc, items, extra=""):
    its = "".join(f'<div class="it" id="{pid}i{k}"><span class="bx" style="--c: {c};">{ic(sym, 30, "#070B10")}</span><span class="lb">{txt}</span>'
                  f'{f"<span class=\'nt\'>{note}</span>" if note else ""}</div>' for k, (txt, sym, c, note) in enumerate(items))
    return f"""
    <div class="pan sp" id="{pid}">{CORNERS}
      <div class="hd"><span class="id {idc}">{idlab}</span><span class="mono">{view}</span><span class="mono" data-layout-ignore style="margin-left: auto; font-size: 22px; opacity: 0.6;">SE 4 · IM 18</span></div>
      <div class="bd">
        <div class="imgbox im">{img}<div class="sweep" id="{pid}sw"></div></div>
        <div class="rc"><div class="ut">Untuk tengok</div><div class="big" style="color: {bigc};">{big}</div>{its}{extra}</div>
      </div>
    </div>"""


SP_CSS = """
    .sp { top: 318px; height: 516px; opacity: 0; }
    .bd { display: flex; gap: 26px; padding: 18px 26px 0; }
    .im { width: 300px; height: 404px; flex: none; }
    .rc { flex: 1; text-align: left; }
    .ut { font: 800 30px Outfit, sans-serif; color: var(--dim); margin-top: 4px; }
    .big { font: 900 54px Outfit, sans-serif; line-height: 1.0; margin-bottom: 10px; white-space: nowrap; }
    .it { display: flex; align-items: center; flex-wrap: wrap; gap: 12px; margin-top: 12px; opacity: 0.25; }
    .it .bx { flex: none; width: 44px; height: 44px; border-radius: 10px; border: 2.5px solid var(--c); display: flex; align-items: center; justify-content: center; }
    .it .bx svg { opacity: 0; }
    .it .lb { flex: 1 1 0; min-width: 0; font: 800 33px Outfit, sans-serif; line-height: 1.05; }
    .it .nt { flex-basis: 100%; padding-left: 56px; font: 700 28px 'Space Mono', monospace; color: var(--coral); margin-top: -4px; }
    .tg { display: inline-block; margin-top: 18px; padding: 6px 16px 4px; border-radius: 10px; font: 700 26px 'Space Mono', monospace; color: var(--ink); opacity: 0; }
    .lbl { position: absolute; padding: 2px 10px 0; border-radius: 8px; font: 700 28px 'Space Mono', monospace; color: var(--ink); opacity: 0; }
"""


def tick_on(pid, k, at, c):
    return (f'    tl.to("#{pid}i{k}", {{ opacity: 1, duration: 0.15 }}, {r(at)});\n'
            f'    tl.to("#{pid}i{k} .bx", {{ backgroundColor: "{c}", duration: 0.15 }}, {r(at + 0.12)});\n'
            f'    tl.fromTo("#{pid}i{k} .bx svg", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {r(at + 0.12)});')


T_LIG, T_TERUK, T_MEN = wt("ligament", 6), wt("teruk", 7), wt("meniscus", 7)
T_ACL6 = wt("ACL", 7)
mri_items = [("Ligamen koyak?", "check", "#39F3D0", ""), ("Teruk mana ACL koyak", "check", "#39F3D0", ""), ("Meniskus", "check", "#39F3D0", "")]
add("mri", T_MRI, T_XR, SP_CSS, scan_panel("mp", "", "01 · MRI", "SAGITTAL · LUTUT", knees.mri("mm"), "TISU LEMBUT", "#39F3D0", mri_items,
                                         '<div class="tg" id="mtg" style="background: #39F3D0;">SANGAT JELAS DI MRI</div>') + """
    <div class="lbl" id="lacl" style="left: 300px; top: 610px; background: #FF5C6C;">ACL</div>
    <div class="lbl" id="lmen" style="left: 170px; top: 690px; background: #FFB547;">MENISKUS</div>
""", pan_in("#mp", 0.0) + "\n" + sweep("#mpsw", 0.25, 0.9) + "\n" +
    tick_on("mp", 0, rel(T_MRI, T_LIG - 0.05), "#39F3D0") + "\n" +
    f'    tl.to("#mmaclhi", {{ opacity: 1, duration: 0.25 }}, {rel(T_MRI, T_LIG)});\n' +
    tick_on("mp", 1, rel(T_MRI, T_TERUK - 0.05), "#39F3D0") + "\n" +
    f'    tl.to("#mmaclhi", {{ opacity: 0, duration: 0.15 }}, {rel(T_MRI, T_ACL6 - 0.05)});\n'
    f'    tl.fromTo("#mmtear", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12, repeat: 2, yoyo: true }}, {rel(T_MRI, T_ACL6 - 0.05)});\n'
    f'    tl.set("#mmtear", {{ opacity: 1 }}, {rel(T_MRI, T_ACL6 + 0.4)});\n'
    f'    tl.fromTo("#lacl", {{ opacity: 0, x: -10 }}, {{ opacity: 1, x: 0, duration: 0.2 }}, {rel(T_MRI, T_ACL6)});\n' +
    tick_on("mp", 2, rel(T_MRI, T_MEN - 0.05), "#39F3D0") + "\n" +
    f'    tl.to("#mmmenhi", {{ opacity: 1, duration: 0.2 }}, {rel(T_MRI, T_MEN)});\n'
    f'    tl.fromTo("#lmen", {{ opacity: 0, x: -10 }}, {{ opacity: 1, x: 0, duration: 0.2 }}, {rel(T_MRI, T_MEN)});\n'
    f'    tl.fromTo("#mtg", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {rel(T_MRI, T_MEN + 0.55)});\n' +
    pan_out("#mp", rel(T_MRI, T_XR - 0.22)))

T_TUL, T_FRAC, T_JUST = wt("tulang", 8), wt("fracture", 8), wt("just", 8)
xr_items = [("Tulang patah?", "check", "#FFB547", ""), ("Ligamen & meniskus", "cross", "#FF5C6C", "TAK NAMPAK DI X-RAY")]
add("xray", T_XR, T_CTA, SP_CSS, scan_panel("xp", "a", "02 · X-RAY", "AP · LUTUT", knees.xray("xx"), "TULANG", "#FFB547", xr_items).replace('class="cb', 'style="border-color: #FFB547;" class="cb') + """
    <div class="lbl" id="lfr" style="left: 228px; top: 610px; background: #FFB547;">FRACTURE?</div>
""", pan_in("#xp", 0.0) + "\n" + sweep("#xpsw", 0.25, 0.9) + "\n" +
    f'    tl.to("#xpi1", {{ opacity: 1, duration: 0.15 }}, {rel(T_XR, T_JUST)});\n'
    f'    tl.to("#xpi1 .bx", {{ backgroundColor: "#FF5C6C", duration: 0.15 }}, {rel(T_XR, T_JUST + 0.1)});\n'
    f'    tl.fromTo("#xpi1 .bx svg", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {rel(T_XR, T_JUST + 0.1)});\n'
    f'    tl.to(".big", {{ scale: 1.08, duration: 0.14, yoyo: true, repeat: 1, transformOrigin: "left center" }}, {rel(T_XR, T_TUL)});\n' +
    tick_on("xp", 0, rel(T_XR, T_FRAC - 0.05), "#FFB547") + "\n" +
    f'    tl.fromTo("#lfr", {{ opacity: 0, x: -10 }}, {{ opacity: 1, x: 0, duration: 0.2 }}, {rel(T_XR, T_FRAC)});\n' +
    pan_out("#xp", rel(T_XR, T_CTA - 0.22)))

# ================================================================== 7. LANGKAH PERTAMA + BOOKING  (T_CTA -> T_SUM)
T_SUSP, T_DATANG, T_BOOK = wt("suspek", 9), wt("datang", 9), wt("booking", 10)
add("cta1", T_CTA, T_SUM, f"""
    #lp {{ top: 318px; height: 356px; opacity: 0; text-align: center; }}
    #l1 {{ font-size: 84px; margin-top: 20px; opacity: 0; }}
    #l2 {{ font: 800 50px Outfit, sans-serif; color: var(--teal); margin-top: 6px; opacity: 0; }}
    #bk {{ display: inline-flex; align-items: center; gap: 14px; margin-top: 26px; padding: 14px 32px 12px; border-radius: 999px; background: var(--amber);
           color: var(--ink); font: 900 40px Outfit, sans-serif; opacity: 0; box-shadow: 0 10px 30px rgba(255,181,71,0.35); }}
""", f"""
    <div class="pan" id="lp">{CORNERS}
      <div class="hd" style="justify-content: center;"><span class="id">LANGKAH PERTAMA</span></div>
      <div id="l1" class="ttl">Suspek <span class="t-c">ACL</span>?</div>
      <div id="l2">Datang assessment fisio dulu</div>
      <div id="bk">{ic("cal", 44, "#070B10")}BOOKING APPOINTMENT</div>
    </div>
""", pan_in("#lp", 0.0) + f"""
    tl.fromTo("#l1", {{ opacity: 0, scale: 0.85 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {rel(T_CTA, T_SUSP - 0.1)});
    tl.fromTo("#l2", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {rel(T_CTA, T_DATANG - 0.1)});
    tl.fromTo("#bk", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, {rel(T_CTA, T_BOOK - 0.08)});
    tl.to("#bk", {{ scale: 1.06, duration: 0.18, yoyo: true, repeat: 1 }}, {rel(T_CTA, T_BOOK + 0.5)});
{pan_out("#lp", rel(T_CTA, T_SUM - 0.22))}
""")

# ================================================================== 8. RINGKASAN / SCREENSHOT NI  (T_SUM -> T_BIO)
T_NM, T_NX, T_AS12 = wt("MRI", 11), wt("X-ray", 11), wt("assess", 11)
COLS = [("FISIO", "#39F3D0", "Gred, otot, bengkak", "Langkah pertama"), ("MRI", "#6CB6FF", "Ligamen · meniskus", "Bila full tear"),
        ("X-RAY", "#FFB547", "Tulang", "Bila suspek patah")]
cols = "".join(f'<div class="col" id="k{k}"><div class="ch" style="background: {c};">{n}</div><div class="cl">{a}</div><div class="cl">{b}</div>'
               f'<div class="stp">TAK PERLU<br>DULU</div></div>' for k, (n, c, a, b) in enumerate(COLS))
add("sum", T_SUM, T_BIO, f"""
    #sp {{ top: 318px; height: 352px; opacity: 0; }}
    #shd {{ display: flex; align-items: center; justify-content: space-between; padding: 18px 24px 0; }}
    #shd b {{ font: 900 44px Outfit, sans-serif; }}
    #shot {{ display: inline-flex; align-items: center; gap: 8px; padding: 4px 14px 2px; border-radius: 10px; border: 2px solid var(--teal); color: var(--teal);
            font: 700 28px 'Space Mono', monospace; }}
    #tb {{ display: flex; gap: 10px; padding: 14px 20px 0 20px; }}
    #rl {{ width: 118px; flex: none; padding-top: 52px; }}
    #rl div {{ height: 104px; font: 700 28px 'Space Mono', monospace; color: var(--dim); display: flex; align-items: center; }}
    .col {{ position: relative; flex: 1; border-radius: 14px; }}
    .ch {{ height: 46px; border-radius: 10px; color: var(--ink); font: 900 32px Outfit, sans-serif; text-align: center; line-height: 48px; }}
    .cl {{ height: 98px; margin-top: 6px; border-radius: 10px; background: rgba(255,255,255,0.05); font: 800 29px Outfit, sans-serif; line-height: 1.1;
           display: flex; align-items: center; justify-content: center; text-align: center; padding: 0 8px; }}
    .stp {{ position: absolute; left: 0; right: 0; top: 156px; height: 98px; display: flex; align-items: center; justify-content: center; text-align: center; line-height: 1.1; border: 3px solid var(--coral);
            border-radius: 10px; color: var(--coral); background: rgba(9,15,22,0.92); font: 700 28px 'Space Mono', monospace; opacity: 0; }}
    #k0 {{ box-shadow: 0 0 0 0 rgba(57,243,208,0); }}
    #fl {{ position: absolute; inset: 0; border-radius: 22px; background: #fff; opacity: 0; }}
""", f"""
    <div class="pan" id="sp">{CORNERS}
      <div id="shd"><b>RINGKASAN</b><span id="shot">{ic("cam", 28, "#39F3D0")}SCREENSHOT NI</span></div>
      <div id="tb"><div id="rl"><div>NAMPAK</div><div>BILA</div></div>{cols}</div>
      <div id="fl"></div>
    </div>
""", pan_in("#sp", 0.0) + f"""
    tl.fromTo("#fl", {{ opacity: 0 }}, {{ opacity: 0.55, duration: 0.05 }}, 0.42);
    tl.to("#fl", {{ opacity: 0, duration: 0.25 }}, 0.47);
    tl.fromTo("#shot", {{ scale: 1.4 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, 0.42);
    tl.fromTo("#k1 .stp", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "power3.in" }}, {rel(T_SUM, T_NM)});
    tl.to("#k1 .cl:nth-of-type(2)", {{ opacity: 0.35, duration: 0.2 }}, {rel(T_SUM, T_NM)});
    tl.to("#k1 .cl:nth-of-type(3)", {{ opacity: 0, duration: 0.15 }}, {rel(T_SUM, T_NM)});
    tl.fromTo("#k2 .stp", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "power3.in" }}, {rel(T_SUM, T_NX)});
    tl.to("#k2 .cl:nth-of-type(2)", {{ opacity: 0.35, duration: 0.2 }}, {rel(T_SUM, T_NX)});
    tl.to("#k2 .cl:nth-of-type(3)", {{ opacity: 0, duration: 0.15 }}, {rel(T_SUM, T_NX)});
    tl.to("#k0", {{ boxShadow: "0 0 0 4px rgba(57,243,208,1), 0 0 34px rgba(57,243,208,0.55)", duration: 0.25 }}, {rel(T_SUM, T_AS12 - 0.05)});
    tl.to("#k0 .cl", {{ backgroundColor: "rgba(57,243,208,0.16)", duration: 0.25 }}, {rel(T_SUM, T_AS12 - 0.05)});
{pan_out("#sp", rel(T_SUM, T_BIO - 0.22))}
""")

# ================================================================== 9. BIO + FOLLOW  (T_BIO -> BODY)
T_TEKAN, T_BIOW, T_FOLLOW, T_TIPS = wt("tekan", 12), wt("bio", 12), wt("follow", 12), wt("tips", 12)
add("cta2", T_BIO, BODY, f"""
    #bb {{ position: absolute; left: {PX + 95}px; top: 330px; width: 600px; height: 104px; border-radius: 999px; background: var(--amber); color: var(--ink);
           display: flex; align-items: center; justify-content: center; gap: 16px; font: 900 44px Outfit, sans-serif; opacity: 0;
           box-shadow: 0 12px 34px rgba(255,181,71,0.35); }}
    #bb .mono {{ color: var(--ink); font-size: 30px; }}
    #tap {{ position: absolute; left: {PX + 540}px; top: 380px; opacity: 0; }}
    #rip {{ position: absolute; left: {PX + 520}px; top: 340px; width: 120px; height: 120px; border-radius: 50%; border: 5px solid var(--ice); opacity: 0; }}
    #fc {{ top: 470px; height: 196px; opacity: 0; display: flex; align-items: center; gap: 22px; padding: 0 26px; }}
    #fc img {{ width: 112px; height: 112px; border-radius: 50%; background: #fff; border: 4px solid var(--teal); flex: none; }}
    #fc .tx {{ flex: 1; text-align: left; line-height: 1.1; }}
    #fc .tx b {{ display: block; font: 900 40px Outfit, sans-serif; }}
    #fc .tx span {{ font: 800 30px Outfit, sans-serif; color: var(--teal); }}
    #fb {{ position: relative; width: 196px; height: 70px; border-radius: 14px; background: var(--coral); flex: none; }}
    #fb span {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font: 900 30px Outfit, sans-serif; color: #fff; }}
    #fb2 {{ color: var(--ink) !important; opacity: 0; gap: 6px; }}
""", f"""
    <div id="bb"><span class="mono">BOOKING &rarr;</span>LINK DI BIO</div>
    <div id="rip"></div>
    <div id="tap">{ic("hand", 104)}</div>
    <div class="pan" id="fc">{CORNERS}
      <img src="assets/logo_urban.png" alt="">
      <div class="tx"><b>Urban Sports &amp; Rehab</b><span>Tips ACL &amp; lutut</span></div>
      <div id="fb"><span id="fb1">FOLLOW</span><span id="fb2">{ic("check", 30, "#070B10")}FOLLOWING</span></div>
    </div>
""", f"""
    tl.fromTo("#bb", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {rel(T_BIO, max(T_BIO + 0.1, wt("booking", 12) - 0.1))});
    tl.fromTo("#tap", {{ opacity: 0, x: 60, y: 60 }}, {{ opacity: 1, x: 0, y: 0, duration: 0.3, ease: "power2.out" }}, {rel(T_BIO, T_TEKAN - 0.3)});
    tl.to("#tap", {{ scale: 0.85, duration: 0.1, yoyo: true, repeat: 1 }}, {rel(T_BIO, T_BIOW)});
    tl.to("#bb", {{ scale: 0.95, duration: 0.1, yoyo: true, repeat: 1 }}, {rel(T_BIO, T_BIOW)});
    tl.fromTo("#rip", {{ opacity: 0.9, scale: 0.3 }}, {{ opacity: 0, scale: 1.6, duration: 0.5, ease: "power2.out", immediateRender: false }}, {rel(T_BIO, T_BIOW + 0.05)});
    tl.to("#tap", {{ opacity: 0, duration: 0.2 }}, {rel(T_BIO, T_BIOW + 0.6)});
{pan_in("#fc", rel(T_BIO, T_FOLLOW - 0.15))}
    tl.to("#fb", {{ backgroundColor: "#39F3D0", duration: 0.2 }}, {rel(T_BIO, T_TIPS)});
    tl.to("#fb1", {{ opacity: 0, duration: 0.12 }}, {rel(T_BIO, T_TIPS)});
    tl.fromTo("#fb2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {rel(T_BIO, T_TIPS + 0.05)});
    tl.to("#fb", {{ scale: 1.08, duration: 0.15, yoyo: true, repeat: 1 }}, {rel(T_BIO, T_TIPS + 0.05)});
    tl.to(["#bb", "#fc"], {{ opacity: 0, duration: 0.2 }}, {rel(T_BIO, BODY - 0.2)});
""")

# ================================================================== 10. CAPTIONS (dark pill, keywords coloured like the reference)
CAPY, CAPX = 1160, 450
chunks, cur = [], []
for w in FW:
    if cur and (SEG[w["seg"]]["clip"] != SEG[cur[-1]["seg"]]["clip"] or w["s"] - cur[-1]["e"] > 0.3 or len(cur) >= 4 or
                len(" ".join(x["w"] for x in cur + [w])) > 19):
        chunks.append(cur); cur = []
    cur.append(w)
chunks.append(cur)
cap_html, cap_js = [], []
for k, ch in enumerate(chunks):
    a = ch[0]["s"] - 0.04
    nxt = chunks[k + 1][0]["s"] - 0.04 if k + 1 < len(chunks) else BODY
    seg_end = SEG[ch[-1]["seg"]]["start"] + SEG[ch[-1]["seg"]]["dur"]
    b = min(nxt, max(ch[-1]["e"] + 0.35, ch[-1]["e"]), BODY - 0.02) if nxt - ch[-1]["e"] > 0.5 else nxt
    b = max(b, ch[-1]["e"]) if b < seg_end + 0.6 else seg_end
    words = "".join(f'<span class="w {KEY.get(x["w"], "")}" id="c{k}w{j}">{x["w"]}</span> ' for j, x in enumerate(ch)).strip()
    cap_html.append(f'    <div class="ctr" style="top: {CAPY}px; left: {CAPX - 395}px;"><div class="cap" id="c{k}">{words}</div></div>')
    cap_js.append(f'    tl.fromTo("#c{k}", {{ opacity: 0, y: 12, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.13, ease: "power2.out" }}, {r(a)});')
    for j, x in enumerate(ch):
        cap_js.append(f'    tl.fromTo("#c{k}w{j}", {{ opacity: 0.45 }}, {{ opacity: 1, duration: 0.06 }}, {r(max(a, x["s"] - 0.03))});')
    cap_js.append(f'    tl.set("#c{k}", {{ opacity: 0 }}, {r(b)});')
add("caps", 0, BODY, """
    .cap { display: inline-block; padding: 8px 26px 12px; border-radius: 18px; background: rgba(7,11,16,0.80); border: 1.5px solid rgba(143,166,186,0.28);
           font: 800 54px Outfit, sans-serif; line-height: 1.12; color: var(--ice); opacity: 0; white-space: nowrap; box-shadow: 0 10px 30px rgba(0,0,0,0.4); }
    .k-t { color: var(--teal); } .k-a { color: var(--amber); } .k-c { color: var(--coral); } .k-b { color: var(--blue); }
""", "\n".join(cap_html), "\n".join(cap_js), z=7)

# ================================================================== 11. TRANSITIONS (scan-line sweep at each section; full frame -> kept in the audit render)
CUTS = [T_TAK, T_REF, T_MRI, T_CTA]
add("trans", 0, BODY, """
    .scan { position: absolute; left: 0; right: 0; height: 260px; top: -260px; opacity: 0;
            background: linear-gradient(to bottom, rgba(57,243,208,0), rgba(57,243,208,0.16) 80%, rgba(57,243,208,0.85) 98%, #EAFFFB); }
    .tint { position: absolute; inset: 0; background: rgba(7,11,16,0.55); opacity: 0; }
""", "\n".join(f'    <div class="tint" id="t{k}"></div><div class="scan" id="s{k}"></div>' for k in range(len(CUTS))),
    "\n".join(f'    tl.fromTo("#t{k}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12 }}, {r(c - 0.14)});\n'
              f'    tl.to("#t{k}", {{ opacity: 0, duration: 0.3 }}, {r(c + 0.02)});\n'
              f'    tl.fromTo("#s{k}", {{ opacity: 1, y: 0 }}, {{ opacity: 1, y: 2180, duration: 0.42, ease: "power1.in", immediateRender: false }}, {r(c - 0.16)});\n'
              f'    tl.set("#s{k}", {{ opacity: 0 }}, {r(c + 0.27)});' for k, c in enumerate(CUTS)), z=6)

# ================================================================== 12. END CARD
add("endcard", BODY, TOTAL, f"""
    #ebg {{ position: absolute; inset: 0; opacity: 0;
            background: radial-gradient(ellipse 90% 60% at 50% 32%, #10202B 0%, #070B10 70%),
                        repeating-linear-gradient(0deg, rgba(57,243,208,0.05) 0 1px, transparent 1px 60px); }}
    #egrid {{ position: absolute; inset: 0; opacity: 0;
             background: repeating-linear-gradient(90deg, rgba(57,243,208,0.05) 0 1px, transparent 1px 60px), repeating-linear-gradient(0deg, rgba(57,243,208,0.05) 0 1px, transparent 1px 60px); }}
    #ebox {{ position: absolute; left: {CX - 330}px; top: 330px; width: 660px; height: 740px; }}
    #elogo {{ width: 150px; height: 150px; border-radius: 34px; background: #fff; border: 4px solid var(--teal); display: inline-block; opacity: 0; }}
    #e1 {{ font-size: 86px; opacity: 0; }}
    #e2 {{ font: 800 52px Outfit, sans-serif; color: var(--teal); opacity: 0; }}
    #ewa {{ display: inline-block; padding: 14px 34px 12px; border-radius: 999px; background: var(--amber); color: var(--ink); font: 900 46px Outfit, sans-serif; opacity: 0; }}
    #ewa b {{ font: 700 30px 'Space Mono', monospace; margin-right: 12px; }}
    #eloc {{ display: inline-block; font: 700 28px 'Space Mono', monospace; color: var(--dim); letter-spacing: 0.04em; opacity: 0; }}
    #ebl {{ position: absolute; left: 0; right: 0; height: 4px; top: 300px; background: var(--teal); box-shadow: 0 0 24px var(--teal); opacity: 0; }}
""", f"""
    <div id="ebg"></div><div id="egrid"></div>
    <div class="pan" id="ebox" style="left: {CX - 330}px; width: 660px; background: rgba(9,15,22,0.6);">{CORNERS}</div>
    <div class="ctr" style="top: 380px;"><img id="elogo" src="assets/logo_urban.png" alt=""></div>
    <div class="ctr" style="top: 570px;"><div id="e1" class="ttl">Sakit lutut?</div></div>
    <div class="ctr" style="top: 676px;"><div id="e2">Assess dulu, scan bila perlu.</div></div>
    <div class="ctr" style="top: 820px;"><div id="ewa"><b>WHATSAPP</b>017-800 8083</div></div>
    <div class="ctr" style="top: 930px;"><div id="eloc">URBAN SPORTS &amp; REHAB CENTRE<br>TAMAN MOUNT AUSTIN, JB</div></div>
    <div id="ebl"></div>
""", """
    tl.fromTo("#ebg", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0);
    tl.fromTo("#egrid", { opacity: 0 }, { opacity: 1, duration: 0.5 }, 0.1);
    tl.fromTo("#ebl", { opacity: 1, y: 0 }, { opacity: 1, y: 960, duration: 0.8, ease: "power1.inOut" }, 0.05);
    tl.to("#ebl", { opacity: 0, duration: 0.2 }, 0.85);
    tl.fromTo("#ebox", { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1, duration: 0.4, ease: "power3.out" }, 0.1);
    tl.fromTo("#elogo", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, 0.25);
    tl.fromTo("#e1", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 0.5);
    tl.fromTo("#e2", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }, 0.75);
    tl.fromTo("#ewa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 1.05);
    tl.fromTo("#eloc", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 1.3);
    tl.to("#ewa", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.3);
""", z=8)

# ================================================================== SFX (Sonniss GDC bundles + house set)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("gwhoosh", 0.02, 0.2, None), ("hbeep", T_SUSPEK, 0.3, None), ("holo", 0.4, 0.2, None),
        ("scan", T_MRI0, 0.22, None), ("hbeep", T_MRI0 + 0.05, 0.25, None), ("scan", T_XR0, 0.22, None), ("hbeep", T_XR0 + 0.05, 0.25, None),
        ("tick", T_DULU, 0.3, None)] + \
       [("whoosh_c", c - 0.05, 0.2, None) for c in CUTS] + \
       [("impact", T_TAK + 0.12, 0.28, 1.2), ("swipe", T_TAK + 0.3, 0.24, None), ("data", T_ASSESS1 - 0.05, 0.22, None)] + \
       [("pop", g - 0.05, 0.28, None) for g in T_G] + [("rbutton", T_G[2] + 0.05, 0.24, None)] + \
       [("swipe", T_CHECK + 0.02, 0.22, None)] + [("confirm", c + 0.35, 0.22, None) for c in T_C] + \
       [("confirm", max(T_REF + 0.2, T_AS - 0.1), 0.22, None), ("alarm", T_FULL - 0.1, 0.16, 0.8), ("swipe", T_REFER - 0.05, 0.24, None),
        ("pop", T_M4 - 0.05, 0.28, None), ("pop", T_X4 - 0.05, 0.28, None),
        ("scan", T_MRI + 0.25, 0.24, None), ("hbeep", T_LIG, 0.28, None), ("confirm", T_TERUK + 0.07, 0.2, None), ("alarm", T_ACL6 - 0.05, 0.1, 0.45),
        ("confirm", T_MEN + 0.07, 0.2, None), ("holo", T_MEN + 0.55, 0.22, None),
        ("gwhoosh", T_XR - 0.1, 0.2, None), ("scan", T_XR + 0.25, 0.24, None), ("rbutton", T_JUST + 0.1, 0.28, None), ("tick", T_TUL, 0.26, None),
        ("confirm", T_FRAC + 0.07, 0.22, None),
        ("hbeep", T_SUSP - 0.1, 0.25, None), ("pop", T_BOOK - 0.08, 0.28, None), ("ping", T_BOOK + 0.5, 0.16, 0.8),
        ("shutter", T_SUM + 0.4, 0.3, None), ("tick", T_NM, 0.3, None), ("tick", T_NX, 0.3, None), ("twinkle", T_AS12 - 0.05, 0.22, None),
        ("pop", max(T_BIO + 0.1, wt("booking", 12) - 0.1), 0.28, None), ("click", T_BIOW, 0.3, None), ("whoosh_c", T_FOLLOW - 0.15, 0.18, None),
        ("ping", T_TIPS + 0.05, 0.2, 0.9),
        ("whoosh_a", BODY - 0.05, 0.24, None), ("scan", BODY + 0.05, 0.22, None), ("holo", BODY + 0.3, 0.24, None), ("pop", BODY + 1.05, 0.26, None),
        ("click", BODY + 2.3, 0.2, None)]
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
    z0 = 1.07 if (same_prev and vids and "1.07" not in vids[-1].split("data-z=")[1][:8]) else 1.0
    hb_ = HEADS[i]; ox, oy = (hb_[0] + hb_[2]) // 2, (hb_[1] + hb_[3]) // 2
    vids.append(f'''      <div id="w{i}" class="vw" data-z="{z0}" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#w{i}", {{ scale: {z0} }}, {{ scale: {r(z0 + 0.005 * s["dur"])}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
vids = [re.sub(r' data-z="[^"]*"', "", v) for v in vids]

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.2}, {"t": r(BODY - 0.15), "v": 0.2}, {"t": r(BODY + 0.25), "v": 0.7}, {"t": r(TOTAL - 0.9), "v": 0.7}, {"t": r(TOTAL - 0.05), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
fx_hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}_fx.html" data-start="{s}" data-duration="{d}" '
            f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
            for k, (n, s, d, z) in enumerate(SC) if n in FX_ONLY]
OVER = "\n".join(fx_hosts) if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/dreamer.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #070B10; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 236px; width: 58px; height: 58px; z-index: 7; border-radius: 14px; background: #fff;
              border: 2px solid rgba(57,243,208,0.8); }}
      #wm {{ position: absolute; left: 380px; top: 1700px; z-index: 9; font: 900 44px Outfit, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("times: TAK", T_TAK, "CHECK", T_CHECK, "REF", T_REF, "MRI", T_MRI, "XR", T_XR, "CTA", T_CTA, "SUM", T_SUM, "BIO", T_BIO, "BODY", BODY)

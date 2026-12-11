"""HyperFrames project generator: Yamuna Ganesan, "bangun pagi sakit belakang" (morning back pain, Malay, talking head + bed demos).

Story (edl_snapped.json, 56 s + end card): hook b-roll (she gets out of bed holding her back; the cameraman's "satu, dua, tiga"
is muted) under her line "Pernah tak bangun pagi, taruh kaki kat bawah, terus macam rasa tertangkap" -> gosok gigi pun
tertangkap -> lepas jalan / mandi rasa lega -> kenapa? joint stiffness, muscle tightness, inflammation -> jangan salahkan
tilam -> apa kita boleh buat? -> DEMO cara bangun dari katil (4 langkah) -> sakit setiap hari makin teruk -> CTA orang JB.

Look (new, unlike every earlier video): "Ramalan Cuaca Pagi", a TV weather-forecast segment. The footage is the studio camera,
full screen (client asked on 11 Dec; the cobalt weather map only shows behind the end card). Her face stays above y ~900,
only hair tips reach lower, so a compact lower band sits under it: an hourly-forecast tile row (y 984-1064), the weather bar (y 1072-1168,
flips in like a TV lower third, animated weather icon + kicker + title) and the caption ticker (y 1176-1248, white with a
red LANGSUNG tag). Hook and the bed demos also use the top-left (her head is on the right there). Palette: navy #0A1640,
cobalt #1D4ED8, sky #38BDF8, sun #FFC83D, storm #FF4D5E, mint #34D399; Rubik 900/800/700/500 (Rubik not used before).
Safe zone: HyperFrames TikTok/IG (y 290-1240, x <= 780 below y 840) plus the house zone x 0.10-0.86, y 0.12-0.72.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, re, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920
SS, SX0, SY0 = 1.0, 0, 0                   # full-screen footage (client, 11 Dec: "buat video dalam full screen")
LX, LW = 120, 660                         # lower band x 120-780
TILE_Y, TILE_H = 984, 80                  # compact lower stack 984-1248: under her face at full scale, inside TikTok/IG/Shorts bottom edge
BAR_Y, BAR_H = 1072, 96
TK_Y, TK_H = 1176, 72


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit
EDL = json.load(open(os.path.join(HERE, "edl_snapped.json")))
HEADS = json.load(open(os.path.join(HERE, "heads.json")))
SEG, t = [], 0.0
for s in EDL:
    SEG.append(dict(clip=s["clip"], src=s["in"], start=r(t), dur=r(s["out"] - s["in"]), aclip=s.get("aclip"), ain=s.get("ain"), mute=bool(s.get("mute")))); t += s["out"] - s["in"]
BODY = r(t)
END = 3.6
TOTAL = r(BODY + END)
FILMW = json.load(open(os.path.join(HERE, "film_words.json")))
FIX = {34.96: "ke"}              # Whisper fixes keyed by film start time ("" drops the word)
PROPER = {"urban": "Urban", "sports": "Sports", "rehab": "Rehab", "centre": "Centre", "jb": "JB"}
KEY = {"tertangkap": "s", "sakit": "s", "kesakitan": "s", "teruk": "s", "belakang": "s", "lega": "g", "joint": "c", "stiffness": "c",
       "muscle": "c", "tightness": "c", "inflammation": "c", "spine": "c", "otot": "c", "tilam": "s", "bengkokkan": "c", "kaki": "c",
       "tolak": "c", "tangan": "c", "naik": "g", "tunggu": "s", "jangan": "s", "Urban": "c", "Sports": "c", "Rehab": "c", "Centre": "c",
       "JB": "c", "mandi": "g", "jalan": "g", "membantu": "g", "punca": "c"}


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
    segs = seg if isinstance(seg, (list, tuple)) else ([seg] if seg is not None else None)
    hits = [w for w in FW if w["w"].lower() == word.lower() and (segs is None or w["seg"] in segs)]
    return hits[k]["e" if end else "s"]


HOOK, GOSOK, LEGA, WHY, PUNCA, TILAM, APA, DEMO, AMARAN, CTA = range(10)
B = {n: SEG[i]["start"] for n, i in dict(HOOK=HOOK, GOSOK=GOSOK, LEGA=LEGA, WHY=WHY, PUNCA=PUNCA, TILAM=TILAM, APA=APA, DEMO=DEMO, AMARAN=AMARAN,
                                          CTA=CTA).items()}
B["END"] = BODY


def nxt(i):
    return SEG[i + 1]["start"] if i + 1 < len(SEG) else BODY


# ------------------------------------------------------------------ look
ROOT_CSS = "--navy: #0A1640; --cobalt: #1D4ED8; --sky: #38BDF8; --sun: #FFC83D; --storm: #FF4D5E; --mint: #34D399; --ice: #FFFFFF;"
FONT_FACE = "".join(f"@font-face {{ font-family: 'Rubik'; src: url('assets/fonts/rubik-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }} "
                    for w in (500, 700, 800, 900)) + \
    "@font-face { font-family: 'Rubik'; src: url('assets/fonts/rubik-latin-900-italic.woff2') format('woff2'); font-weight: 900; font-style: italic; font-display: block; }"
BASE_CSS = f"""
    .bar {{ position: absolute; left: {LX}px; top: {BAR_Y}px; width: {LW}px; height: {BAR_H}px; display: flex; border-radius: 18px; overflow: hidden;
           box-shadow: 0 14px 34px rgba(4,10,40,0.55); opacity: 0; transform-origin: 50% 100%; }}
    .bar .ic {{ position: relative; flex: none; width: {BAR_H}px; height: {BAR_H}px; }}
    .bar .iv {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; background: linear-gradient(160deg, #3B82F6, #1D4ED8 60%, #1E3A8A); }}
    .bar .iv.st {{ background: linear-gradient(160deg, #FF7A85, #E11D48 65%, #9F1239); }}
    .bar .iv.sn {{ background: linear-gradient(160deg, #FFE08A, #FFB020 70%, #F59E0B); }}
    .bar .iv.wh {{ background: #FFFFFF; }}
    .bar .lg {{ width: 74px; height: 74px; display: flex; align-items: center; justify-content: center; }} .bar .lg img {{ width: 74px; height: 74px; }}
    .bar .mn {{ position: relative; flex: 1; background: rgba(10,22,64,0.94); border-left: 4px solid var(--sun); }}
    .bar .v {{ position: absolute; inset: 0; display: flex; flex-direction: column; justify-content: center; padding: 6px 22px 8px; }}
    .bar .k {{ font: 700 28px 'Rubik', sans-serif; letter-spacing: 0.08em; color: var(--sun); text-transform: uppercase; white-space: nowrap; line-height: 1.1; }}
    .bar .t {{ font: 900 46px 'Rubik', sans-serif; color: var(--ice); text-transform: uppercase; white-space: nowrap; line-height: 1.04; letter-spacing: -0.01em; }}
    .bar .t i {{ font-style: normal; color: var(--sun); }} .bar .t b {{ font-weight: 900; color: var(--storm); }} .bar .t u {{ text-decoration: none; color: var(--mint); }}
    .row {{ position: absolute; left: {LX}px; top: {TILE_Y}px; width: {LW - 24}px; height: {TILE_H}px; display: flex; gap: 10px; }}
    .tile {{ flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; border-radius: 16px; opacity: 0;
            background: rgba(255,255,255,0.95); box-shadow: 0 10px 26px rgba(4,10,40,0.45); border-top: 6px solid var(--cobalt); }}
    .tile .h {{ font: 800 28px 'Rubik', sans-serif; color: #1E3A8A; line-height: 1; }}
    .tile .l {{ font: 900 30px 'Rubik', sans-serif; color: var(--navy); text-transform: uppercase; line-height: 1; white-space: nowrap; }}
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'Rubik', sans-serif; color: var(--ice); }}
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
    js = js + "\n" + icon_js(r(b - a), body)
    p = os.path.join(PROJ, "compositions", f"{name}.html"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(scene(name, r(b - a), css, body, js))


def rel(t0, t):
    return r(t - t0)


# ------------------------------------------------------------------ weather icons (24x24, TV forecast style, fixed colours)
CLOUD = '<path d="M6.5 19h11a4.5 4.5 0 00.6-8.96A6 6 0 006.6 9.1 5 5 0 006.5 19z" fill="#F4F7FF"/>'
I = {
    "storm": '<g transform="translate(0 -3.5)">' + CLOUD + '</g>' +
             '<path class="bolt" d="M12.5 13l-3.5 5.5h3l-1.5 5 5-7h-3l1.5-3.5z" fill="#FFC83D" stroke="#B45309" stroke-width="0.6" stroke-linejoin="round"/>',
    "sun": '<g class="rays">' + "".join(f'<rect x="11.1" y="1" width="1.8" height="4" rx="0.9" fill="#FFF3C4" transform="rotate({a} 12 12)"/>' for a in range(0, 360, 45)) +
           '</g><circle cx="12" cy="12" r="5.6" fill="#FFF3C4"/><circle cx="12" cy="12" r="4.4" fill="#FFFFFF"/>',
    "suncloud": '<g class="rays2">' + "".join(f'<rect x="14.4" y="0.6" width="1.6" height="3.2" rx="0.8" fill="#FFC83D" transform="rotate({a} 15.2 8.2)"/>' for a in range(0, 360, 45)) +
                '</g><circle cx="15.2" cy="8.2" r="4" fill="#FFC83D"/>' + CLOUD,
    "radar": '<circle cx="12" cy="12" r="10" fill="none" stroke="#BFDBFE" stroke-width="1.4"/><circle cx="12" cy="12" r="6" fill="none" stroke="#BFDBFE" stroke-width="1.2"/>'
             '<circle cx="12" cy="12" r="2" fill="#FFC83D"/><g class="sweep"><path d="M12 12L12 2A10 10 0 0119.07 4.93z" fill="rgba(255,200,61,0.55)"/>'
             '<path d="M12 12V2" stroke="#FFC83D" stroke-width="1.6"/></g><circle cx="16.5" cy="8" r="1.4" fill="#FF4D5E"/>',
    "snow": '<g stroke="#E0F2FE" stroke-width="2" stroke-linecap="round" fill="none"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7"/>'
            '<path d="M9.5 3.5L12 6l2.5-2.5M9.5 20.5L12 18l2.5 2.5M3.6 10.4L6.8 9.5 5.9 6.3M20.4 13.6l-3.2.9.9 3.2M3.6 13.6l3.2.9-.9 3.2M20.4 10.4l-3.2-.9.9-3.2"/></g>',
    "wind": '<g class="gust" fill="none" stroke="#F4F7FF" stroke-width="2.2" stroke-linecap="round"><path d="M3 8h11a3 3 0 10-3-3"/><path d="M3 12h16a3 3 0 11-3 3"/>'
            '<path d="M3 16h8a2.5 2.5 0 11-2.5 2.5"/></g>',
    "thermo": '<path d="M10 4a2 2 0 014 0v9.3a4.5 4.5 0 11-4 0z" fill="#F4F7FF"/><circle cx="12" cy="17" r="2.8" fill="#FF4D5E"/>'
              '<rect class="merc" x="11.1" y="7" width="1.8" height="9" rx="0.9" fill="#FF4D5E"/><path d="M16 6h3M16 9h2M16 12h3" stroke="#F4F7FF" stroke-width="1.4" stroke-linecap="round"/>',
    "bed": '<path d="M2 19V6M2 15h20v4M22 15v-3a3 3 0 00-3-3H10v6" fill="none" stroke="#F4F7FF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
           '<circle cx="6" cy="11.5" r="2.2" fill="#F4F7FF"/>',
    "brush": '<rect x="2" y="13" width="14" height="3.4" rx="1.7" fill="#F4F7FF" transform="rotate(-30 9 14.7)"/>'
             '<rect x="13.5" y="4.5" width="6" height="4.5" rx="1" fill="#7DD3FC" transform="rotate(-30 16.5 6.7)"/><path d="M15 3.2l1.2-2M17.6 4.6l1.2-2M20.2 6l1.2-2" stroke="#E0F2FE" stroke-width="1.3" stroke-linecap="round"/>',
    "walk": '<circle cx="13" cy="4" r="2.3" fill="#F4F7FF"/><path d="M9 22l2.2-6.2 3 3V22M11.2 15.8l1.3-6.3-3.2 2V15M12.5 9.5l2.2 3.2 3.3 1" fill="none" stroke="#F4F7FF" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/>',
    "shower": '<path d="M4 4h6a6 6 0 016 6" fill="none" stroke="#F4F7FF" stroke-width="2.2" stroke-linecap="round"/><path d="M11 10h10l-1.2 2.6h-7.6z" fill="#F4F7FF"/>'
              '<g fill="#7DD3FC"><circle cx="13" cy="16" r="1.1"/><circle cx="16" cy="17.5" r="1.1"/><circle cx="19" cy="16" r="1.1"/><circle cx="14.4" cy="20.5" r="1.1"/><circle cx="17.6" cy="21.5" r="1.1"/></g>',
    "pin": '<path d="M12 22s7-7.2 7-12.5A7 7 0 005 9.5C5 14.8 12 22 12 22z" fill="#FF4D5E"/><circle cx="12" cy="9.5" r="2.8" fill="#FFFFFF"/>',
    "alarm": '<circle cx="12" cy="13.5" r="7.5" fill="#F4F7FF"/><path d="M12 9.5v4.4l2.8 1.8" fill="none" stroke="#1E3A8A" stroke-width="2" stroke-linecap="round"/>'
             '<path d="M3 6.5l3.2-3M21 6.5l-3.2-3" stroke="#F4F7FF" stroke-width="2.4" stroke-linecap="round"/>',
    "warn": '<path d="M12 2.5L23 21H1z" fill="#FFC83D"/><path d="M12 9v5.5" stroke="#0A1640" stroke-width="2.6" stroke-linecap="round"/><circle cx="12" cy="17.6" r="1.5" fill="#0A1640"/>',
    "x": '<path d="M5 5l14 14M19 5L5 19" stroke="#FF4D5E" stroke-width="3.6" stroke-linecap="round"/>',
    "check": '<path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#34D399" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 006 6L16 13l5 2v4a2 2 0 01-2 2A17 17 0 013 5a2 2 0 012-2z" fill="#0A1640"/>',
    "spine": '<g fill="#F4F7FF"><rect x="9" y="2" width="6" height="4" rx="1.5"/><rect x="8.5" y="7" width="7" height="4" rx="1.5"/><rect x="8" y="12" width="8" height="4" rx="1.5"/>'
             '<rect x="7.5" y="17" width="9" height="4.5" rx="1.8"/></g>',
}


def ic(name, s=40, cls=""):
    return f'<svg class="wi {name} {cls}" viewBox="0 0 24 24" width="{s}" height="{s}" overflow="visible">{I[name]}</svg>'


def pop_in(sel, at, d=0.28, y=-20):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, y: {y}, scale: 0.86 }}, {{ opacity: 1, y: 0, scale: 1, duration: {d}, ease: "back.out(2.2)" }}, {r(at)});'


def flip_in(sel, at):
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, rotationX: -90, transformPerspective: 700 }}, '
            f'{{ opacity: 1, rotationX: 0, duration: 0.36, ease: "back.out(1.6)" }}, {r(at)});')


def flip_out(sel, at):
    return f'    tl.to("{sel}", {{ opacity: 0, rotationX: 70, transformPerspective: 700, duration: 0.2, ease: "power2.in" }}, {r(at)});'


def _icon_cell(icon, cls, k):
    inner = '<div class="lg"><img src="assets/logo_urban.png"></div>' if icon == "logo" else ic(icon, 72)
    return f'<div class="iv {cls}" data-k="{k}"{"" if k == 0 else " style=\'opacity: 0;\'"}>{inner}</div>'


def bar_html(bid, variants, extra_ic=""):
    """variants: list of (icon, icon_class, kicker, title_html). Variant 0 shows first; bar_swap() rolls to the next."""
    ics = "".join(_icon_cell(v[0], v[1], k) for k, v in enumerate(variants) if k == 0 or v[:2] != variants[k - 1][:2])
    def fs(html):
        n = len(re.sub(r"<[^>]+>", "", html).replace("&amp;", "&"))
        return min(46, int((LW - BAR_H - 52) / (0.66 * n)))
    txt = "".join(f'<div class="v" data-k="{k}"{"" if k == 0 else " style=\'opacity: 0;\'"}><div class="k">{v[2]}</div>'
                  f'<div class="t" style="font-size: {fs(v[3])}px;">{v[3]}</div></div>' for k, v in enumerate(variants))
    return f'    <div class="bar" id="{bid}"><div class="ic">{ics}{extra_ic}</div><div class="mn">{txt}</div></div>'


def bar_swap(bid, at, k, variants):
    js = [f'    tl.to("#{bid} .v[data-k=\'{k - 1}\']", {{ y: -16, opacity: 0, duration: 0.12, ease: "power2.in" }}, {r(at - 0.12)});',
          f'    tl.fromTo("#{bid} .v[data-k=\'{k}\']", {{ y: 16, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.2, ease: "power3.out", immediateRender: false }}, {r(at)});']
    if variants[k][:2] != variants[k - 1][:2]:
        js += [f'    tl.to("#{bid} .iv[data-k=\'{k - 1}\']", {{ opacity: 0, duration: 0.14 }}, {r(at - 0.06)});',
               f'    tl.fromTo("#{bid} .iv[data-k=\'{k}\']", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2.4)", immediateRender: false }}, {r(at)});']
    return "\n".join(js)


def icon_js(dur, body):
    js = []
    if 'class="rays"' in body:
        js.append(f'    tl.to(".wi .rays", {{ rotation: 90, svgOrigin: "12 12", duration: {dur}, ease: "none" }}, 0);')
    if 'class="rays2"' in body:
        js.append(f'    tl.to(".wi .rays2", {{ rotation: 90, svgOrigin: "15.2 8.2", duration: {dur}, ease: "none" }}, 0);')
    if 'class="sweep"' in body:
        js.append(f'    tl.to(".wi .sweep", {{ rotation: {360 * max(1, round(dur / 2.2))}, svgOrigin: "12 12", duration: {dur}, ease: "none" }}, 0);')
    if 'class="gust"' in body:
        js.append(f'    tl.fromTo(".wi .gust", {{ x: -1.5 }}, {{ x: 1.5, duration: 0.6, yoyo: true, repeat: {max(1, int(dur / 0.6))}, ease: "sine.inOut" }}, 0);')
    return "\n".join(js)


# ================================================================== 1. HOOK (b-roll: getting up in pain) - top-left forecast card + bar
T_PAGI, T_BAWAH, T_TER = wt("pagi", HOOK), wt("bawah", HOOK), wt("tertangkap", HOOK)
a, b = 0, nxt(HOOK)
add("hook", a, b, f"""
    #hc {{ position: absolute; left: 108px; top: 330px; width: 412px; opacity: 0; }}
    #hc .tab {{ display: inline-flex; align-items: center; gap: 10px; padding: 6px 16px 6px 10px; border-radius: 14px 14px 0 0; background: var(--sun); color: var(--navy);
               font: 800 30px 'Rubik', sans-serif; letter-spacing: 0.06em; }}
    #hc .bd {{ position: relative; padding: 14px 18px 18px; border-radius: 0 18px 18px 18px; background: rgba(10,22,64,0.94); box-shadow: 0 16px 40px rgba(4,10,40,0.55);
              border-left: 5px solid var(--sun); }}
    #hc .l1 {{ font: 800 34px 'Rubik', sans-serif; color: var(--sky); text-transform: uppercase; letter-spacing: 0.04em; opacity: 0; }}
    #hc .l2 {{ font: 900 66px 'Rubik', sans-serif; line-height: 0.98; text-transform: uppercase; color: var(--ice); opacity: 0; }}
    #hc .l3 {{ display: inline-block; margin-top: 6px; padding: 2px 12px 4px; border-radius: 10px; background: var(--storm); font: 900 italic 58px 'Rubik', sans-serif;
              line-height: 1.02; text-transform: uppercase; color: var(--ice); opacity: 0; }}
    #hc .cl {{ position: absolute; right: -6px; top: -64px; }}
""", f"""
    <div id="hc"><div class="tab">{ic("alarm", 34)}RAMALAN PAGI</div>
      <div class="bd"><div class="cl">{ic("storm", 120)}</div><div class="l1">Bangun pagi ni…</div><div class="l2">Belakang</div><div class="l3">Tertangkap!</div></div></div>
{bar_html("hb", [("storm", "st", "Laporan cuaca badan", 'Pagi ini: <b>ribut</b>')])}
""", f"""
    tl.fromTo("#hc", {{ opacity: 0, x: -60 }}, {{ opacity: 1, x: 0, duration: 0.34, ease: "power4.out" }}, 0.12);
    tl.fromTo("#hc .l1", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, 0.4);
    tl.fromTo("#hc .l2", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {r(T_PAGI + 0.2)});
    tl.fromTo("#hc .l3", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(3)" }}, {r(T_BAWAH)});
    tl.to("#hc .l3", {{ scale: 1.12, duration: 0.1, yoyo: true, repeat: 1 }}, {r(T_TER)});
    tl.to("#hc", {{ x: 7, duration: 0.04, yoyo: true, repeat: 7 }}, {r(T_TER + 0.05)});
    tl.to("#hc .bolt", {{ opacity: 0.15, duration: 0.05, yoyo: true, repeat: 7, ease: "steps(1)" }}, {r(T_TER - 0.05)});
{flip_in("#hb", 0.6)}
    tl.to("#hc", {{ opacity: 0, y: -14, duration: 0.15, ease: "power2.in" }}, {r(b - 0.42)});   // head rises into the card corner at ~4.5 s
    tl.to("#hb", {{ opacity: 0, y: -14, duration: 0.2, ease: "power2.in" }}, {r(b - 0.22)});
""")

# ================================================================== 2. GOSOK GIGI pun tertangkap
T_GOS, T_TER2 = wt("gosok", GOSOK), wt("tertangkap", GOSOK)
a, b = B["GOSOK"], nxt(GOSOK)
add("gosok", a, b, "", bar_html("gb", [("brush", "", "07:00 · Bilik air", 'Gosok gigi pun <b>sakit</b>')]), f"""
{flip_in("#gb", rel(a, T_GOS - 0.35))}
    tl.to("#gb", {{ x: 6, duration: 0.04, yoyo: true, repeat: 5 }}, {rel(a, T_TER2)});
{flip_out("#gb", rel(a, b - 0.22))}
""")

# ================================================================== 3. LEGA: hourly forecast 06:30 sakit -> jalan -> mandi -> lega
T_JAL, T_MAN, T_LEG = wt("jalan", LEGA), wt("mandi", LEGA), wt("lega", LEGA)
a, b = B["LEGA"], nxt(LEGA)
LBV = [("storm", "st", "Ramalan ikut jam", 'Lepas bergerak…'), ("sun", "sn", "Lepas jalan / mandi", 'Rasa <u>lega</u>, cerah!')]
tiles = [("lt0", "06:30", "storm", "Sakit", a + 0.15), ("lt1", "06:40", "walk", "Jalan", T_JAL - 0.1), ("lt2", "06:50", "shower", "Mandi", T_MAN - 0.1),
         ("lt3", "07:00", "sun", "Lega", T_LEG - 0.08)]
add("lega", a, b, """
    .tile { gap: 4px; }      /* compact 80 px tile: time over label (the weather turn lives in the bar icon) */
    #lt0 { border-top-color: #FF4D5E; } #lt3 { border-top-color: #FFC83D; }
""", '    <div class="row">' + "".join(f'<div class="tile" id="{i}"><div class="h">{h}</div><div class="l">{l}</div></div>'
                                       for i, h, n, l, _ in tiles) + "</div>\n" +
    bar_html("lb", LBV), "\n".join(pop_in(f"#{i}", rel(a, tt)) for i, _, _, _, tt in tiles) + f"""
{flip_in("#lb", 0.2)}
{bar_swap("lb", rel(a, T_LEG), 1, LBV)}
    tl.fromTo("#lt3", {{ boxShadow: "0 0 0 rgba(255,200,61,0)" }}, {{ boxShadow: "0 0 34px rgba(255,200,61,0.95)", duration: 0.3, yoyo: true, repeat: 3 }}, {rel(a, T_LEG)});
    tl.to([".row .tile", "#lb"], {{ opacity: 0, y: -14, duration: 0.2, stagger: 0.03, ease: "power2.in" }}, {rel(a, b - 0.3)});
""")

# ================================================================== 4. WHY: kenapa jadi begini? (radar)
a, b = B["WHY"], nxt(WHY)
add("why", a, b, "", bar_html("wb", [("radar", "", "Analisis cuaca badan", 'Kenapa <i>begini?</i>')]), f"""
{flip_in("#wb", 0.1)}
{flip_out("#wb", rel(a, b - 0.22))}
""")

# ================================================================== 5. PUNCA: sendi kaku (fros), otot tegang (angin), radang (panas)
T_JO, T_MU, T_IN, T_SP = wt("joint", PUNCA), wt("muscle", PUNCA), wt("inflammation", PUNCA), wt("spine", PUNCA)
a, b = B["PUNCA"], nxt(PUNCA)
PBV = [("storm", "st", "Punca ribut pagi", 'Ada <i>3 sebab</i>'), ("spine", "", "Lokasi ribut", 'Dalam <i>spine</i> &amp; otot')]
pt = [("p0", "snow", "Sendi kaku", "#38BDF8", T_JO - 0.1), ("p1", "wind", "Otot tegang", "#94A3B8", T_MU - 0.1), ("p2", "thermo", "Radang", "#FF4D5E", T_IN - 0.1)]
add("punca", a, b, """
    .pc { flex: 1; display: flex; align-items: center; gap: 10px; padding: 0 12px; border-radius: 16px; background: rgba(255,255,255,0.96); opacity: 0;
          box-shadow: 0 10px 26px rgba(4,10,40,0.45); border-top: 6px solid var(--c); }
    .pc .wb { flex: none; width: 56px; height: 56px; border-radius: 14px; display: flex; align-items: center; justify-content: center; background: var(--c); }
    .pc b { font: 900 28px 'Rubik', sans-serif; line-height: 1.02; color: var(--navy); text-transform: uppercase; }
""", '    <div class="row">' + "".join(f'<div class="pc" id="{i}" style="--c: {c};"><div class="wb">{ic(n, 42)}</div><b>{l.replace(" ", "<br>")}</b></div>'
                                       for i, n, l, c, _ in pt) + "</div>\n" +
    bar_html("pb", PBV), "\n".join(pop_in(f"#{i}", rel(a, tt)) for i, _, _, _, tt in pt) + f"""
{flip_in("#pb", rel(a, T_JO - 0.5))}
{bar_swap("pb", rel(a, T_SP - 0.15), 1, PBV)}
    tl.to("#p0 .wb", {{ rotation: 8, duration: 0.05, yoyo: true, repeat: 5 }}, {rel(a, T_JO + 0.1)});
    tl.fromTo("#p2 .merc", {{ scaleY: 0.3, svgOrigin: "12 16" }}, {{ scaleY: 1.1, svgOrigin: "12 16", duration: 0.6, ease: "power2.out" }}, {rel(a, T_IN)});
    tl.to([".row .pc", "#pb"], {{ opacity: 0, y: -14, duration: 0.2, stagger: 0.03, ease: "power2.in" }}, {rel(a, b - 0.3)});
""")

# ================================================================== 6. TILAM: jangan salahkan tilam
T_SAL, T_TIL = wt("salahkan", TILAM), wt("tilam", TILAM)
a, b = B["TILAM"], nxt(TILAM)
add("tilam", a, b, "#tx { position: absolute; left: 22px; top: 22px; opacity: 0; }", f"""
{bar_html("tb", [("bed", "", "Fakta", 'Bukan salah <i>tilam</i>')], extra_ic=f'<div id="tx">{ic("x", 80)}</div>')}
""", f"""
{flip_in("#tb", rel(a, T_SAL - 0.4))}
    tl.fromTo("#tx", {{ opacity: 0, scale: 2.2 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(3)" }}, {rel(a, T_TIL)});
{flip_out("#tb", rel(a, b - 0.22))}
""")

# ================================================================== 7. APA: so, apa kita boleh buat?
a, b = B["APA"], nxt(APA)
add("apa", a, b, "", bar_html("ab", [("suncloud", "", "Ramalan: makin cerah", 'Apa <i>nak buat?</i>')]), f"""
{flip_in("#ab", 0.06)}
{flip_out("#ab", rel(a, b - 0.2))}
""")

# ================================================================== 8. DEMO: cara bangun dari katil, 4 langkah
T_S = [wt("bengkokkan", DEMO), wt("taruh", DEMO), wt("tolak", DEMO), wt("terus", DEMO)]
a, b = B["DEMO"], nxt(DEMO)
DBV = [("sun", "sn", "Cara bangun dari katil", 'Ikut <i>4 langkah</i> ni')]
steps = [("Bengkok", "kaki"), ("Kaki ke", "bawah"), ("Tolak", "tangan"), ("Terus", "naik")]
add("demo", a, b, """
    .st { flex: 1; display: flex; align-items: center; gap: 8px; padding: 0 10px; border-radius: 16px; background: rgba(255,255,255,0.96); opacity: 0;
          box-shadow: 0 10px 26px rgba(4,10,40,0.45); border-top: 6px solid var(--cobalt); }
    .st .n { flex: none; width: 46px; height: 46px; border-radius: 50%; display: flex; align-items: center; justify-content: center; background: var(--cobalt);
             font: 900 30px 'Rubik', sans-serif; color: #fff; }
    .st b { font: 900 28px 'Rubik', sans-serif; line-height: 1.04; color: var(--navy); text-transform: uppercase; white-space: nowrap; }
    #s3 { border-top-color: var(--mint); } #s3 .n { background: #059669; }
""", '    <div class="row">' + "".join(f'<div class="st" id="s{k}"><div class="n">{k + 1}</div><b>{x}<br>{y}</b></div>' for k, (x, y) in enumerate(steps)) + "</div>\n" +
    bar_html("db", DBV), f"""
{flip_in("#db", 0.12)}
""" + "\n".join(pop_in(f"#s{k}", rel(a, tt - 0.08)) for k, tt in enumerate(T_S)) + f"""
    tl.to("#s3 .n", {{ scale: 1.25, duration: 0.14, yoyo: true, repeat: 1 }}, {rel(a, T_S[3] + 0.3)});
    tl.to([".row .st", "#db"], {{ opacity: 0, y: -14, duration: 0.2, stagger: 0.03, ease: "power2.in" }}, {rel(a, b - 0.3)});
""")

# ================================================================== 9. AMARAN: sakit setiap hari, makin teruk (7-day forecast)
T_SET0, T_TERUK, T_HARI1 = wt("setiap", AMARAN, 0), wt("teruk", AMARAN), wt("hari", AMARAN, 1)
a, b = B["AMARAN"], nxt(AMARAN)
days = ["IS", "SE", "RA", "KH", "JU", "SA", "AH"]
d0 = wt("bangun", AMARAN) - 0.1; d1 = T_TERUK + 0.2
dts = [d0 + (d1 - d0) * k / 6 for k in range(7)]
cols = ["#FFC83D", "#FFB020", "#FF9F1C", "#FF8A3D", "#FF6B4A", "#FF4D5E", "#E11D48"]
add("amaran", a, b, """
    .dy { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 4px; padding-bottom: 6px; border-radius: 14px;
          background: rgba(255,255,255,0.96); box-shadow: 0 10px 26px rgba(4,10,40,0.45); opacity: 0; }
    .dy .lv { width: 24px; border-radius: 7px; height: 38px; transform-origin: 50% 100%; }
    .dy span { font: 900 28px 'Rubik', sans-serif; color: var(--navy); line-height: 1; }
""", '    <div class="row" style="gap: 8px;">' + "".join(f'<div class="dy" id="d{k}"><div class="lv" style="background: {cols[k]};"></div><span>{d}</span></div>'
                                                     for k, d in enumerate(days)) + "</div>\n" +
    bar_html("mb", [("warn", "st", "Amaran cuaca", 'Sakit <b>makin teruk</b>')]), f"""
{flip_in("#mb", 0.1)}
""" + "\n".join(f'    tl.fromTo("#d{k}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, {rel(a, dts[k])});\n'
                f'    tl.fromTo("#d{k} .lv", {{ scaleY: 0.12 }}, {{ scaleY: {r(0.25 + 0.75 * k / 6)}, duration: 0.3, ease: "back.out(2)" }}, {rel(a, dts[k] + 0.05)});'
                for k in range(7)) + f"""
    tl.to("#mb", {{ x: 6, duration: 0.04, yoyo: true, repeat: 5 }}, {rel(a, T_TERUK)});
    tl.to("#d6", {{ boxShadow: "0 0 30px rgba(255,77,94,0.95)", duration: 0.25, yoyo: true, repeat: 3 }}, {rel(a, T_TERUK + 0.2)});
    tl.to([".row .dy", "#mb"], {{ opacity: 0, y: -14, duration: 0.2, stagger: 0.02, ease: "power2.in" }}, {rel(a, b - 0.3)});
""")

# ================================================================== 10. CTA: orang JB -> jangan tunggu -> Urban (slim bar at y 1102: her hair reaches y ~1100 here)
T_ORG, T_JG, T_URB, T_PUN = wt("orang", CTA), wt("jangan", CTA), wt("Urban", CTA), wt("punca", CTA)
a, b = B["CTA"], BODY
CBV = [("pin", "", "Johor Bahru", 'Orang <i>JB!</i>'), ("warn", "st", "Sampai bila nak sakit?", '<b>Jangan tunggu</b>'),
       ("logo", "wh", "Sedia membantu anda", 'Urban <i>Sports</i> &amp; Rehab'), ("logo", "wh", "Taman Mount Austin, JB", 'Kami cari <i>punca</i>')]
add("cta", a, b, """
    #cb { top: 1102px; height: 70px; } #cb .ic { width: 70px; height: 70px; } #cb .ic svg { width: 54px; height: 54px; }
    #cb .lg, #cb .lg img { width: 56px; height: 56px; } #cb .v { padding: 2px 18px 3px; gap: 1px; } #cb .k { line-height: 1; }
    #cb .t { font-size: 36px !important; line-height: 1; }
""", f"""
{bar_html("cb", CBV)}
""", f"""
{flip_in("#cb", rel(a, T_ORG - 0.3))}
{bar_swap("cb", rel(a, T_JG - 0.05), 1, CBV)}
    tl.to("#cb", {{ x: 6, duration: 0.04, yoyo: true, repeat: 5 }}, {rel(a, T_JG + 0.2)});
{bar_swap("cb", rel(a, T_URB - 0.1), 2, CBV)}
{bar_swap("cb", rel(a, T_PUN - 0.1), 3, CBV)}
    tl.to("#cb", {{ opacity: 0, y: -14, duration: 0.22, ease: "power2.in" }}, {rel(a, b - 0.25)});
""")

# ================================================================== CAPTION TICKER (white strip, red LANGSUNG tag, yellow pill on the active word)
def chunk_words(ws, maxc=18, maxw=4):
    """Split words into one-line caption chunks: breaks forced at segment changes and pauses > 0.5 s; chunks of <= maxc characters
    and <= maxw words; a chunk on screen for less than 0.6 s costs heavily (dynamic programming over the break points)."""
    n = len(ws); INF = 1e9
    hard = {i for i in range(1, n) if ws[i]["seg"] != ws[i - 1]["seg"] or ws[i]["s"] - ws[i - 1]["e"] > 0.5}
    best = [0.0] + [INF] * n; prev = [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(j - 1, -1, -1):
            if j - i > maxw:
                break
            if any(k in hard for k in range(i + 1, j)):
                break
            txt = " ".join(x["w"] for x in ws[i:j])
            if len(txt) > maxc and j - i > 1:
                continue
            show = (ws[j]["s"] if j < n and j not in hard else ws[j - 1]["e"] + 0.45) - ws[i]["s"]
            c = best[i] + 1 + (60 if show < 0.45 else 0) + (20 if show < 0.6 else 0) + (5 if show < 0.8 else 0) + (3 if j - i == 1 else 0)
            if c < best[j]:
                best[j], prev[j] = c, i
    out, j = [], n
    while j > 0:
        out.append(ws[prev[j]:j]); j = prev[j]
    return out[::-1]


chunks = chunk_words(FW)
KCOL = {"s": "#E11D48", "c": "#1D4ED8", "g": "#047857"}
cap_html, cap_js = [], []
for k, ch in enumerate(chunks):
    a = ch[0]["s"] - 0.04
    nx = chunks[k + 1][0]["s"] - 0.04 if k + 1 < len(chunks) else BODY - 0.3
    b = min(nx, ch[-1]["e"] + 0.45) if nx - ch[-1]["e"] > 0.6 else nx
    words = "".join(f'<span class="w" id="c{k}w{j}" style="color: {KCOL.get(KEY.get(x["w"]), "#0A1640")};">{x["w"]}</span> ' for j, x in enumerate(ch)).strip()
    cap_html.append(f'    <div class="cap" id="c{k}">{words}</div>')
    cap_js.append(f'    tl.fromTo("#c{k}", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.1, ease: "power2.out" }}, {r(a)});')
    for j, x in enumerate(ch):
        on = r(max(a, x["s"] - 0.03)); off = r(ch[j + 1]["s"] - 0.03) if j + 1 < len(ch) else r(b)
        col = KCOL.get(KEY.get(x["w"]), "#0A1640")
        cap_js.append(f'    tl.set("#c{k}w{j}", {{ backgroundColor: "#FFC83D", color: "#0A1640" }}, {on});')
        cap_js.append(f'    tl.set("#c{k}w{j}", {{ backgroundColor: "rgba(0,0,0,0)", color: "{col}" }}, {off});')
    cap_js.append(f'    tl.set("#c{k}", {{ opacity: 0 }}, {r(b)});')
TAGW = 176
add("ticker", 0, BODY, f"""
    #tk {{ position: absolute; left: {LX}px; top: {TK_Y}px; width: {LW}px; height: {TK_H}px; border-radius: 16px; overflow: hidden; background: #FFFFFF;
          box-shadow: 0 12px 30px rgba(4,10,40,0.5); opacity: 0; }}
    #tag {{ position: absolute; left: 0; top: 0; width: {TAGW}px; height: {TK_H}px; display: flex; align-items: center; justify-content: center; gap: 10px;
           background: #E11D48; font: 800 28px 'Rubik', sans-serif; letter-spacing: 0.06em; color: #fff; }}
    #dot {{ width: 14px; height: 14px; border-radius: 50%; background: #fff; }}
    .cap {{ position: absolute; left: {LX + TAGW}px; top: {TK_Y}px; width: {LW - TAGW}px; height: {TK_H}px; display: flex; align-items: center; justify-content: center;
           gap: 2px; font: 800 38px 'Rubik', sans-serif; text-transform: uppercase; line-height: 1; white-space: nowrap; opacity: 0; }}
    .w {{ display: inline-block; padding: 6px 8px 4px; border-radius: 10px; }}
""", f"""    <div id="tk"><div id="tag"><div id="dot"></div>LANGSUNG</div></div>
""" + "\n".join(cap_html), f"""
    tl.fromTo("#tk", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, 0.05);
    tl.to("#dot", {{ opacity: 0.2, duration: 0.5, yoyo: true, repeat: {int(BODY / 0.5)}, ease: "steps(1)" }}, 0);
    tl.to("#tk", {{ opacity: 0, y: 20, duration: 0.2 }}, {r(BODY - 0.25)});
""" + "\n".join(cap_js), z=7)

# ================================================================== END CARD: "Ramalan esok"
add("endcard", BODY, TOTAL, """
    #ebg { position: absolute; inset: 0; background: radial-gradient(ellipse at 45% 30%, #2563EB 0%, #1E3A8A 45%, #0A1640 100%); opacity: 0; }
    #egrid { position: absolute; inset: 0; background-image: linear-gradient(rgba(255,255,255,0.06) 2px, transparent 2px), linear-gradient(90deg, rgba(255,255,255,0.06) 2px, transparent 2px);
             background-size: 120px 120px; }
    .ec { position: absolute; left: 108px; width: 672px; text-align: center; }
    #elogo { top: 300px; } #elogo div { display: inline-flex; width: 150px; height: 150px; border-radius: 34px; background: #fff; align-items: center; justify-content: center;
             box-shadow: 0 16px 40px rgba(0,0,0,0.45); border: 5px solid var(--sun); }
    #elogo img { width: 128px; height: 128px; }
    #esun { top: 470px; } #e1 { top: 650px; } #e2 { top: 712px; } #ewa { top: 880px; } #eloc { top: 1010px; }
    #e1 span { display: inline-block; padding: 4px 18px; border-radius: 12px; background: var(--sun); color: var(--navy); font: 800 34px 'Rubik', sans-serif; letter-spacing: 0.08em; }
    #e2 { font: 900 64px 'Rubik', sans-serif; line-height: 1.02; text-transform: uppercase; color: #fff; }
    #e2 i { font-style: normal; color: var(--sun); }
    #ewa div { display: inline-flex; align-items: center; gap: 14px; padding: 14px 30px; border-radius: 60px; background: #25D366; color: #0A1640;
               font: 900 50px 'Rubik', sans-serif; box-shadow: 0 12px 30px rgba(0,0,0,0.4); }
    #ewa small { font: 800 28px 'Rubik', sans-serif; }
    #eloc { font: 700 30px 'Rubik', sans-serif; color: #E0E7FF; line-height: 1.3; }
""", f"""
    <div id="ebg"><div id="egrid"></div></div>
    <div class="ec" id="elogo"><div><img src="assets/logo_urban.png"></div></div>
    <div class="ec" id="esun">{ic("sun", 160)}</div>
    <div class="ec" id="e1"><span>RAMALAN ESOK</span></div>
    <div class="ec" id="e2">Bangun pagi<br><i>tanpa sakit</i></div>
    <div class="ec" id="ewa"><div>{ic("phone", 46)}<small>WHATSAPP</small> 017-800 8083</div></div>
    <div class="ec" id="eloc">Urban Sports &amp; Rehab Centre<br>Taman Mount Austin, JB</div>
""", f"""
    tl.fromTo("#ebg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0);
    tl.fromTo("#elogo", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }}, 0.1);
    tl.fromTo("#esun", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.2);
    tl.fromTo(["#e1", "#e2"], {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.25, stagger: 0.08, ease: "power3.out" }}, 0.25);
    tl.fromTo("#ewa", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.6)" }}, 0.42);
    tl.fromTo("#eloc", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.5);
    tl.to("#ewa div", {{ scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 1.9);
""", z=8)

# ================================================================== SFX
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
C = [("rooster", 0.02, 0.22, None), ("swipe_b", 0.12, 0.22, None), ("whoosh_c", 0.6, 0.16, None), ("pop", 0.4, 0.2, None), ("pop", T_PAGI + 0.2, 0.2, None),
     ("thunder_far", T_BAWAH - 0.2, 0.3, 1.8), ("pop", T_BAWAH, 0.2, None), ("thunder_crack", T_TER, 0.36, 1.6),
     ("whoosh_a", B["GOSOK"] - 0.08, 0.16, None), ("swipe", T_GOS - 0.35, 0.2, None), ("thunder_far", T_TER2, 0.24, 1.4),
     ("whoosh_b", B["LEGA"] - 0.1, 0.16, None), ("swipe", B["LEGA"] + 0.2, 0.18, None)] + \
    [("pop", tt, 0.22, None) for _, _, _, _, tt in tiles[:3]] + [("harp", T_LEG - 0.15, 0.26, None), ("birds", T_LEG + 0.1, 0.2, None),
     ("whoosh_c", B["WHY"] - 0.1, 0.16, None), ("scan", B["WHY"] + 0.1, 0.18, 1.6),
     ("whoosh_a", B["PUNCA"] - 0.08, 0.14, None), ("swipe", T_JO - 0.5, 0.18, None), ("ice", T_JO - 0.1, 0.34, None), ("wind", T_MU - 0.1, 0.22, 1.6),
     ("sizzle", T_IN - 0.1, 0.24, 1.4), ("tick", T_SP - 0.15, 0.2, None),
     ("swipe", T_SAL - 0.4, 0.18, None), ("boing", T_TIL, 0.22, None), ("whoosh_c", B["APA"] - 0.06, 0.16, None), ("shimmer", B["APA"] + 0.1, 0.18, None),
     ("whoosh_b", B["DEMO"] - 0.1, 0.18, None), ("swipe", B["DEMO"] + 0.12, 0.18, None)] + \
    [("clock", tt - 0.08, 0.32, None) for tt in T_S[:3]] + [("confirm", T_S[3] - 0.08, 0.24, None), ("ping", wt("naik", DEMO) + 0.05, 0.2, None),
     ("whoosh_a", B["AMARAN"] - 0.1, 0.16, None), ("warn", B["AMARAN"] + 0.1, 0.16, 0.9)] + \
    [("tick", tt, 0.16, None) for tt in dts] + [("alarm", T_TERUK, 0.12, 1.0),
     ("whoosh_c", B["CTA"] - 0.08, 0.16, None), ("ping", T_ORG - 0.3, 0.2, None), ("punch", T_JG, 0.22, 0.8), ("swipe", T_URB - 0.15, 0.2, None),
     ("kalimba", T_URB, 0.2, None), ("tick", T_PUN - 0.1, 0.2, None),
     ("whoosh_a", BODY - 0.05, 0.2, None), ("harp", BODY + 0.15, 0.24, None), ("birds", BODY + 0.3, 0.18, None), ("pop", BODY + 0.42, 0.24, None)]
sfx_tags, lanes_end = [], []
for n, (f, t_pic, vol, dmax) in enumerate(sorted(C, key=lambda c: c[1])):
    start = r(max(0.0, t_pic + 1 / FPS - info[f]["peak"]))
    dur = r(min(info[f]["dur"], dmax or 99, TOTAL - start))
    lane = next((i for i, e in enumerate(lanes_end) if e <= start), None)
    if lane is None:
        lanes_end.append(0); lane = len(lanes_end) - 1
    lanes_end[lane] = start + dur
    sfx_tags.append(f'      <audio id="sfx{n:02d}" class="clip" src="assets/sfx/{f}.wav" data-start="{start}" data-duration="{dur}" data-volume="{vol}" '
                    f'data-track-index="{20 + lane}" data-audio-group="sfx"></audio>')

# ================================================================== ROOT
VW, VH = int(W * SS), int(H * SS)
vids, js = [], []
for i, s in enumerate(SEG):
    demo = s["clip"] in ("WA0055", "WA0049")
    hb_ = HEADS[i]; ox, oy = int((hb_[0] + hb_[2]) / 2 * SS), int(hb_[3] * SS)     # push-in anchored on the head's bottom edge
    mute = s["aclip"] is not None or s["mute"]      # aclip: J-cut VO under muted picture; mute: picture only (male voice)
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="{'false' if mute else 'true'}" data-volume="{0 if mute else 1}" data-audio-group="voice"{' muted' if mute else ''} playsinline></video>
      </div>''')
    if s["aclip"]:
        vids.append(f'''      <audio id="a{i}" class="clip" src="assets/footage/{s['aclip']}_vo.m4a" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['ain']}"
             data-track-index="1" data-volume="1" data-audio-group="voice"></audio>''')
    if not demo:
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1 }}, {{ scale: {r(1 + 0.0025 * s["dur"])}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
if not CLEAN:     # demo clip: her head swings into the top-left corner from src ~6.4 s, so the logo steps aside until the next clip
    d7 = SEG[DEMO]
    js.append(f'tl.to("#logo", {{ opacity: 0, scale: 0.7, duration: 0.15, ease: "power2.in" }}, {r(d7["start"] + 6.2)});')
    js.append(f'tl.to("#logo", {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)" }}, {r(d7["start"] + d7["dur"] + 0.05)});')
vids = ['      <div id="map"><svg id="iso" viewBox="0 0 1080 1920" width="1080" height="1920">' +
        "".join(f'<path d="M0 {y} C 260 {y - 90}, 520 {y + 110}, 1080 {y - 40}" fill="none" stroke="rgba(255,255,255,0.08)" stroke-width="3"/>' for y in range(160, 1920, 170)) +
        '</svg></div>', '      <div id="cam">'] + vids + ['      </div>']

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.22}, {"t": 0.8, "v": 0.13}] + [p for s in SEG if s["mute"] and not s["aclip"] for p in (       # lift the music while a clip is muted
        {"t": r(s["start"] - 0.1), "v": 0.13}, {"t": r(s["start"] + 0.3), "v": 0.34}, {"t": r(s["start"] + s["dur"] - 0.3), "v": 0.34}, {"t": r(s["start"] + s["dur"] + 0.1), "v": 0.13})] + [
    {"t": r(BODY - 0.15), "v": 0.13}, {"t": r(BODY + 0.25), "v": 0.55}, {"t": r(TOTAL - 0.9), "v": 0.55},
    {"t": r(TOTAL - 0.05), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{B['CTA']}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/bossa.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0A1640; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      #map {{ position: absolute; inset: 0; z-index: 0; background: radial-gradient(ellipse at 50% 20%, #2B5BE0 0%, #1E3A8A 50%, #0A1640 100%); }}
      #map::before {{ content: ""; position: absolute; inset: 0; background-image: linear-gradient(rgba(255,255,255,0.07) 2px, transparent 2px),
                     linear-gradient(90deg, rgba(255,255,255,0.07) 2px, transparent 2px); background-size: 90px 90px; }}
      #iso {{ position: absolute; left: 0; top: 0; }}
      #cam {{ position: absolute; left: {SX0}px; top: {SY0}px; width: {VW}px; height: {VH}px; overflow: hidden; z-index: 1; background: #000; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {VW}px; height: {VH}px; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {VW}px; height: {VH}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 240px; width: 72px; height: 72px; z-index: 7; border-radius: 16px; background: #fff; border: 3px solid #FFC83D; }}
      #wm {{ position: absolute; left: 300px; top: 1700px; z-index: 9; font: 900 60px 'Rubik', sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.25em; }}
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
print("wrote project:", TOTAL, "s,", len(C), "sfx on", len(lanes_end), "lanes;", len(chunks), "caption chunks")
print("beats:", {k: r(v) for k, v in B.items()})
print("head bottoms (scaled):", [int(h[3] * SS) for h in HEADS])

"""Healing Mic shorts, FORMAT 2 ("Studio Pop"): the same 10 cuts as shorts.py (hooks, pieces, transcript fixes, cut edges
on real silence), edited in a different house style. One format for all 10:

  look     light "studio" graphics: black tag + tilted white / yellow stickers for the hook, white cards with coloured
           icon dots, black lower-third name tag with a yellow underline, white VS boxes, white stat / bar cards
  captions 2-3 words at a time, UPPERCASE, 64 px black-stroked white; the word being said turns yellow and pops,
           key words keep their colour (spec emph)
  motion   whip-pan transitions with motion blur on story cuts (out 3 frames + in 5 frames), hard jump cuts with the
           1.00 / 1.08 punch-ins, a 3.5 % zoom bump on key words, one colour grade + vignette for every short
  end      last frame frozen, blurred and darkened, white end card with logo, WhatsApp, address, full episode, follow
  sound    premium SFX bank (gwhoosh, whoosh_c, impact, click, swish, tick, scan, shimmer, twinkle), music bed under
           the voice with ducking, -14 LUFS

Layout rules are the house ones: everything inside x 124-912 (centre 518), from 36 px under the lowest head down to
y 1362, nothing on a face (exact MediaPipe audit with --audit), badge top-left.

usage:
  python shorts_v2.py plan  <id|all>
  python shorts_v2.py build <id> <hf_project_dir>
  python shorts_v2.py comp  <id> <hf_project_dir> <png_dir> <out.mp4> [--final] [--audit]
"""
import json, os, re, shutil, subprocess, sys
import numpy as np

import shorts as V1
from shorts import FPS, SR, W, H, CX, LX, RX, CW, PY, ASSETS, MUSIC, WORK, S, r3, ic, FONT_FACE, at, fade_out, slide
from specs import SHORTS

SFXDIR = os.path.join(S, "hf", "acl-rawatan", "assets")        # premium bank: sfx/<name>.wav
INK, YEL, GRN, RED, BLU, WH, GREY = "#0B1220", "#FFD23F", "#1FA64A", "#E5484D", "#2563EB", "#FFFFFF", "#5B6472"
COL = {"red": RED, "grn": GRN, "yel": YEL, "blu": BLU, "nav": INK}
ON = {"yel": INK}                       # text colour on a coloured fill
GY0, CAP0, CAP_MAX, PBAR_Y = 870, 1150, 1362, 1374
CAP_FS, CAP_LH = 64, 80
TAG_H, ST_H = 58, 84
BUMP = 0.035                            # zoom bump on key words
HEIGHT = {"chip": 80, "name": 132, "stat": 214, "bar": 184, "vs": 142}


def card_in(b):
    """A card comes in 0.6 s before its first row, so it never sits on screen empty."""
    return r3(max(b["t"], b["rows"][0]["t"] - 0.6)) if b.get("rows") else b["t"]


def height(b):
    if b["type"] == "card":
        n = len(b["rows"]); n = n if n < 5 else (n + 1) // 2      # 2-column grid only from 5 rows
        return (78 + 52 * n) if b.get("compact") else (92 + 64 * n)
    return HEIGHT[b["type"]]


def font(px):
    from PIL import ImageFont
    return ImageFont.truetype(os.path.join(ASSETS, "fonts", "InterDisplay-Black.otf"), px)


def fit(text, px, width, extra=0, minpx=30):
    """Largest font size <= px at which `text` (Inter Display Black) plus `extra` px fits in `width`."""
    while px > minpx and font(px).getlength(text) + extra > width:
        px -= 2
    return px


# ====================================================================================================== plan
def chunk(ws, maxw=3, maxc=19):
    """Split caption words into 1-3 word groups (<= maxc characters): fewest groups, no group runs past a , . ? !,
    and a lonely short word is the last resort."""
    n = len(ws)
    best = [0.0] + [1e9] * n; prev = [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(max(0, j - maxw), j):
            g = ws[i:j]
            if any(x["w"].endswith((",", ".", "?", "!")) for x in g[:-1]):
                continue
            chars = len(" ".join(x["w"] for x in g))
            if chars > maxc and len(g) > 1:
                continue
            c = 1.0 + (0 if len(g) > 1 or len(g[0]["w"].strip(",.?!")) >= 7 else 3.0)
            if best[i] + c < best[j]:
                best[j], prev[j] = best[i] + c, i
    out, j = [], n
    while j > 0:
        out.append(ws[prev[j]:j]); j = prev[j]
    return out[::-1]


def hb2(pieces, heads, t0, t1):
    """Lowest head bottom (1080x1920, after punch-in, drift and the key-word bump) over a film interval."""
    y = 0
    for p in pieces:
        a, b = max(t0, p["t0"]), min(t1, p["t1"])
        if b <= a:
            continue
        s0, s1 = p["src"] + a - p["t0"], p["src"] + b - p["t0"]
        i0, i1 = np.searchsorted(heads["t"], s0 - 0.25), np.searchsorted(heads["t"], s1 + 0.25)
        ys = heads["y1"][i0:i1]
        if len(ys) and ys.max() > 0:
            z = (p["z"] + 0.02) * (1 + BUMP)
            y = max(y, 1920 * PY + (ys.max() - 1920 * PY) * z)
    return y


def plan2(sid, words, segs, heads):
    P = V1.plan(SHORTS[sid], words, segs, heads)
    spec, pieces, body, hook_end = P["spec"], P["pieces"], P["body"], P["hook_end"]
    hb = lambda a, b: hb2(pieces, heads, a, b)
    emph = spec["emph"]
    nz = lambda x: re.sub(r"[^a-z0-9%-]", "", x.lower())
    ekey = lambda w: emph.get(w.lower()) or emph.get(nz(w))

    # ---- graphics: tag (plate), hook stickers, band beats
    els = []
    persist = spec.get("plate_persist")
    tag_end = hook_end if spec["hook"] else (body if persist else 2.6)
    tag_top = int(max(GY0, hb(0, tag_end) + 36))
    els.append((0.0, tag_end, tag_top, TAG_H))
    hook = sorted([b for b in P["beats"] if b.get("band") in ("hook", "hook2")], key=lambda b: b["t"])
    for k, b in enumerate(hook):
        b["top"], b["h"] = tag_top + TAG_H + 14 + k * (ST_H + 12), ST_H
        b["fs"] = fit(b["text"], 50, CW - 20, extra=96)
        els.append((b["t0"], hook_end, b["top"], ST_H))
    warn = []
    band = sorted([b for b in P["beats"] if b.get("band") not in ("hook", "hook2")], key=lambda b: b["t"])
    for b in band:
        top = max(GY0, hb(b["t0"], b["t_end"]) + 36)
        if persist or (not spec["hook"] and b["t0"] < tag_end):
            top = max(top, tag_top + TAG_H + 14)
        b["top"], b["h"] = int(top), height(b)
        if b["type"] == "card" and b["top"] + b["h"] + 18 + CAP_LH > CAP_MAX:      # low heads: a tighter card
            b["compact"] = True; b["h"] = height(b)
        if b["type"] == "chip":
            b["fs"] = fit(b["text"], 44, CW - 20, extra=88)
        els.append((b["t0"], b["t_end"] + 0.2, b["top"], b["h"]))
        if b["top"] + b["h"] > CAP_MAX - 62:
            warn.append(f"beat {b['type']} {b.get('text', b.get('label', ''))!r} at {b['t']:.1f}s bottom {b['top'] + b['h']}")

    # ---- captions: re-chunk the episode-fixed caption words into 2-3 word groups
    caps, bumps, last_bump = [], [], -9.0
    for c in P["caps"]:
        ws = c["words"]
        groups = chunk(ws)
        for k, g in enumerate(groups):
            a = g[0]["s"]
            e = groups[k + 1][0]["s"] if k + 1 < len(groups) else c["e"]
            txt = " ".join(x["w"] for x in g).upper()
            fs = fit(txt, CAP_FS, CW - 24 - int(0.3 * CAP_FS * len(g)), extra=24, minpx=40)   # word margins (0.15em each side)
            top = max(CAP0, hb(a, e) + 34)
            for t0, t1, et, eh in els:
                if t0 < e and t1 > a:
                    top = max(top, et + eh + 18)
            if top + CAP_LH > CAP_MAX:                      # tight: a smaller caption still above the safe line
                fs = min(fs, max(44, int((CAP_MAX - top) / 1.22)))
            out = []
            for i, w in enumerate(g):
                nxt = g[i + 1]["s"] if i + 1 < len(g) else e
                key = ekey(w["w"])
                out.append(dict(w=w["w"].upper(), s=w["s"], e=r3(nxt), k=key))
                if key and w["s"] - last_bump > 1.4 and w["s"] < body - 0.5:
                    bumps.append(r3(w["s"])); last_bump = w["s"]
            caps.append(dict(words=out, a=r3(a), e=r3(e), top=int(top), fs=fs))
            if top + fs * 1.22 > CAP_MAX:
                warn.append(f"caption {txt!r} at {a:.1f}s top {int(top)}")
    P2 = dict(P)
    P2.update(caps=caps, beats=hook + band, bumps=bumps, tag_top=tag_top, tag_end=r3(tag_end), warn=P["warn"] * 0 + warn)
    return P2


# ====================================================================================================== HTML
BASE2 = f"""
    .bk {{ font-family: 'IDB', sans-serif; font-weight: 900; }}
    .xb {{ font-family: 'IDX', sans-serif; font-weight: 800; }}
    .bd7 {{ font-family: 'IB', sans-serif; font-weight: 700; }}
    .band {{ position: absolute; left: {LX}px; width: {CW}px; text-align: center; }}
    .wc {{ position: absolute; left: {LX}px; width: {CW}px; border-radius: 24px; background: rgba(255,255,255,0.97); color: {INK}; opacity: 0;
          box-shadow: 0 18px 40px rgba(0,0,0,0.38); padding: 18px 24px 20px; }}
    .ttl {{ display: inline-flex; align-items: center; gap: 12px; font-family: 'IDB', sans-serif; font-weight: 900; font-size: 36px; line-height: 1;
           letter-spacing: 0.05em; color: {INK}; }}
    .ttl i {{ display: inline-block; width: 14px; height: 30px; border-radius: 4px; }}
    .stk {{ display: inline-flex; align-items: center; gap: 14px; padding: 12px 26px 12px 14px; border-radius: 18px; font-family: 'IDB', sans-serif;
           font-weight: 900; line-height: 1; color: {INK}; background: #fff; box-shadow: 0 12px 26px rgba(0,0,0,0.4); opacity: 0; white-space: nowrap; }}
    .stk.y {{ background: {YEL}; }}
    .dot {{ flex: none; width: 56px; height: 56px; border-radius: 50%; display: flex; align-items: center; justify-content: center; }}
"""


def scene2(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; color: {WH}; }}
{BASE2}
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


def stick_in(sel, t, rot):
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, scale: 0.3, rotation: {rot - 14} }}, '
            f'{{ opacity: 1, scale: 1, rotation: {rot}, duration: 0.32, ease: "back.out(2.2)" }}, {at(t)});')


def rise_in(sel, t):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, y: 46 }}, {{ opacity: 1, y: 0, duration: 0.32, ease: "power3.out" }}, {at(t)});'


def sticker(id_, b, rot, yellow=False):
    c = b.get("color", "nav")
    dot = f'<span class="dot" style="background:{COL[c]}">{ic(b.get("icon") or "star", 34, ON.get(c, WH))}</span>'
    return f'<span class="stk{" y" if yellow else ""}" id="{id_}" style="font-size:{b["fs"]}px;transform:rotate({rot}deg)">{dot}{b["text"]}</span>'


def build2(P, proj):
    spec = P["spec"]
    if os.path.isdir(proj):
        shutil.rmtree(proj)
    os.makedirs(os.path.join(proj, "compositions")); os.makedirs(os.path.join(proj, "assets"))
    shutil.copytree(os.path.join(ASSETS, "fonts"), os.path.join(proj, "assets", "fonts"))
    for f in ("healing_mic.png", "logo_urban.png"):
        shutil.copy(os.path.join(ASSETS, f), os.path.join(proj, "assets", f))
    SC = []

    def add(name, a, b, css, body, js, z=7):
        SC.append((name, r3(a), r3(b - a), z))
        open(os.path.join(proj, "compositions", f"{name}.html"), "w").write(scene2(name, r3(b - a), css, body, js))

    body_t, total = P["body"], P["total"]
    # ---- tag + hook stickers
    pk, ptxt = spec["plate"]
    te = P["tag_end"]
    hook = [b for b in P["beats"] if b.get("band") in ("hook", "hook2")]
    hh, hj = [], []
    for k, b in enumerate(hook):
        rot = -2.0 if k % 2 == 0 else 1.6
        hh.append(f'<div class="band" style="top:{b["top"]}px">{sticker(f"hs{k}", b, rot, yellow=(k % 2 == 1))}</div>')
        hj.append(stick_in(f"#hs{k}", b["t"] - 0.08, rot))
    ttxt, tfs = "HEALING MIC · " + ptxt, 30                # fit the pill inside the safe width (icon + gap + padding = 90 px)
    while tfs > 22 and font(tfs).getlength(ttxt) + 0.05 * tfs * len(ttxt) + 90 > CW - 8:
        tfs -= 1
    add("tag", 0, te + 0.25, f"""
    #tg {{ position: absolute; left: {LX}px; width: {CW}px; top: {P['tag_top']}px; text-align: center; opacity: 0; }}
    #tg span {{ display: inline-flex; align-items: center; gap: 12px; padding: 12px 22px 11px; border-radius: 30px; background: rgba(11,18,32,0.94);
               font-size: {tfs}px; line-height: 1; letter-spacing: 0.05em; color: #fff; box-shadow: 0 10px 24px rgba(0,0,0,0.35); white-space: nowrap; }}
    #tg em {{ font-style: normal; color: {YEL}; }}
""", f"""
    <div id="tg"><span class="bk">{ic(pk, 34, YEL)}<em>HEALING MIC</em> · {ptxt}</span></div>
    {chr(10).join(hh)}
""", f"""
    tl.fromTo("#tg", {{ opacity: 0, y: -18 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "power3.out" }}, 0.04);
{chr(10).join(hj)}
{fade_out("#tg" + "".join(f", #hs{k}" for k in range(len(hook))), te - 0.2)}
""")

    # ---- band beats
    rot_k = 0
    bl = sorted([b for b in P["beats"] if b.get("band") not in ("hook", "hook2")], key=lambda b: b["t0"])
    for k, b in enumerate(bl):
        if k + 1 < len(bl) and bl[k + 1]["t0"] - 0.2 < b["t_end"]:      # quick fade, gone before the next band graphic comes in
            b = dict(b, t_end=r3(bl[k + 1]["t0"] - 0.12), fd=0.1)
        F, E = b["t0"] - 0.05, b["t_end"] + 0.22
        nm, top = f"b{k:02d}_{b['type']}", b["top"]
        if b["type"] == "chip":
            rot = -1.5 if rot_k % 2 == 0 else 1.5; rot_k += 1
            add(nm, F, E, "", f'    <div class="band" style="top:{top}px">{sticker("c", b, rot, yellow=(b.get("color") == "yel"))}</div>',
                stick_in("#c", b["t"] - 0.06 - F, rot) + "\n" + fade_out("#c", b["t_end"] - F, b.get("fd", 0.18)))
        elif b["type"] == "name":
            n, s = ("AMIRUL AKMAL", "SPORTS THERAPIST") if b["who"] == "amirul" else ("PUGA", "FISIOTERAPIS")
            add(nm, F, E, f"""
    #nt {{ position: absolute; left: {LX}px; top: {top}px; padding: 16px 26px 16px; border-radius: 16px; background: rgba(11,18,32,0.95);
          box-shadow: 0 14px 30px rgba(0,0,0,0.4); opacity: 0; }}
    #nt .n {{ font-size: 50px; line-height: 1; color: #fff; }}
    #nt .u {{ margin-top: 10px; height: 7px; width: 0; border-radius: 4px; background: {YEL}; }}
    #nt .s {{ margin-top: 10px; font-size: 26px; line-height: 1; letter-spacing: 0.12em; color: {YEL}; }}
""", f'    <div id="nt"><div class="n bk">{n}</div><div class="u" id="u"></div><div class="s bk">{s}</div></div>',
                slide("#nt", b["t"] - F, -70) + "\n" +
                f'    tl.fromTo("#u", {{ width: 0 }}, {{ width: "100%", duration: 0.4, ease: "power3.out" }}, {at(b["t"] - F + 0.15)});' + "\n" +
                fade_out("#nt", b["t_end"] - F, b.get("fd", 0.18)))
        elif b["type"] == "card":
            lc = COL[b.get("label_color", "grn")]
            grid = len(b["rows"]) >= 5
            rfs = 38 if grid else (37 if b.get("compact") else 44)            # shrink the rows if the longest one would wrap
            avail = ((CW - 62) / 2 - 60) if grid else (CW - 48 - 64)
            while rfs > 30 and max(font(rfs).getlength(re.sub("<[^>]+>", "", r["text"])) + 16 * r["text"].count("<b>")
                                   for r in b["rows"]) > avail:
                rfs -= 1
            rows = "\n".join(
                f'      <div class="rw xb" id="r{i}"><span class="ib" style="background:{COL[r["color"]]}">{ic(r["icon"], 32, ON.get(r["color"], WH))}</span><span>{r["text"]}</span></div>'
                for i, r in enumerate(b["rows"]))
            add(nm, F, E, f"""
    #cd {{ top: {top}px; }}
    #cd .rw, #cd.cmp .rw, #cd .gr .rw {{ font-size: {rfs}px !important; }}
    #cd .rw {{ display: flex; align-items: center; gap: 14px; margin-top: 14px; font-size: 44px; line-height: 1.1; opacity: 0; }}
    #cd .rw b {{ font-family: 'IDB', sans-serif; font-weight: 900; background: {YEL}; padding: 0 8px; border-radius: 6px; }}
    #cd .ib {{ flex: none; width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; }}
    #cd .gr {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 14px; }}
    #cd .gr .rw {{ font-size: 38px; gap: 10px; }}
    #cd.cmp {{ padding: 14px 22px 16px; }}
    #cd.cmp .ttl {{ font-size: 32px; }}
    #cd.cmp .rw {{ font-size: 37px; margin-top: 9px; }}
    #cd.cmp .ib {{ width: 42px; height: 42px; }}
""", f"""    <div class="wc{' cmp' if b.get('compact') else ''}" id="cd"><span class="ttl"><i style="background:{lc}"></i>{b['label']}</span>
{('<div class="gr">' + rows + '</div>') if len(b['rows']) >= 5 else rows}
    </div>""", rise_in("#cd", card_in(b) - F) + "\n" + "\n".join(slide(f"#r{i}", r["t"] - F - 0.08, -30) for i, r in enumerate(b["rows"]))
                + "\n" + fade_out("#cd", b["t_end"] - F, b.get("fd", 0.18)))
        elif b["type"] == "stat":
            add(nm, F, E, f"""
    #st {{ top: {top}px; text-align: center; }}
    #st .big {{ margin-top: 10px; font-size: 100px; line-height: 1; color: {INK}; opacity: 0; }}
    #st .big span {{ background: linear-gradient(transparent 62%, {YEL} 62%); padding: 0 10px; }}
    #st .sm {{ margin-top: 10px; font-size: 32px; line-height: 1; letter-spacing: 0.1em; color: {GREY}; opacity: 0; }}
""", f"""    <div class="wc" id="st"><span class="ttl"><i style="background:{GRN}"></i>{b['label']}</span><div class="big bk" id="sb"><span>{b['big']}</span></div><div class="sm bk" id="ss">{b['small']}</div></div>""",
                rise_in("#st", b["t"] - F - 0.25) + "\n" +
                f'    tl.fromTo("#sb", {{ opacity: 0, scale: 1.8 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "power4.out" }}, {at(b["t"] - F - 0.05)});' + "\n" +
                f'    tl.fromTo("#ss", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.24, ease: "power3.out" }}, {at(b["t"] - F + 0.25)});' + "\n" +
                fade_out("#st", b["t_end"] - F, b.get("fd", 0.18)))
        elif b["type"] == "bar":
            add(nm, F, E, f"""
    #br {{ top: {top}px; }}
    #br .hd {{ display: flex; justify-content: space-between; align-items: center; }}
    #br .pc {{ font-size: 72px; line-height: 1; color: {INK}; }}
    #br .tr {{ margin-top: 16px; height: 32px; border-radius: 16px; background: #E4E8EE; overflow: hidden; }}
    #br .fl {{ width: 0%; height: 100%; border-radius: 16px; background: linear-gradient(90deg, {GRN}, #4ED07A); }}
""", f"""    <div class="wc" id="br"><div class="hd"><span class="ttl"><i style="background:{GRN}"></i>{b['label']}</span><span class="pc bk" id="pc">{b['pct']}%</span></div>
      <div class="tr"><div class="fl" id="fl"></div></div></div>""",
                rise_in("#br", b["t"] - F - 0.3) + "\n" +
                f'    tl.fromTo("#fl", {{ width: "0%" }}, {{ width: "{b["pct"]}%", duration: 0.8, ease: "power2.out" }}, {at(b["t"] - F - 0.15)});' + "\n" +
                f'    tl.fromTo("#pc", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.out" }}, {at(b["t"] - F - 0.05)});' + "\n" +
                fade_out("#br", b["t_end"] - F, b.get("fd", 0.18)))
        elif b["type"] == "vs":
            (lk, lv, lc, li), (rk, rv, rc, ri) = b["left"], b["right"]

            def box(id_, k_, v_, c_, i_):
                kk = f'<div class="k bk">{k_}</div>' if k_ else ""
                cc = COL[c_] if c_ != "nav" else INK
                return (f'<div class="bx" id="{id_}" style="border-top-color:{cc}">{kk}<div class="v bk">{ic(i_, 32, cc)}<span>{v_}</span></div>'
                        f'<span class="tk">{ic("tick", 30, WH)}</span></div>')
            mid = '<span class="bk">VS</span>' if not lk else ic("arrow", 34, YEL)
            js = [f'    tl.fromTo("#vs", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01 }}, {at(b["t"] - F - 0.1)});',
                  stick_in("#L", b["t"] - F - 0.06, -1.5), stick_in("#R", (b["t2"] if lk else b["t"] + 0.35) - F - 0.06, 1.5),
                  f'    tl.fromTo("#M", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2.6)" }}, {at(b["t"] - F + 0.15)});']
            if "win" in b:
                win, lose = ("#L", "#R") if b["win"][0] == "L" else ("#R", "#L")
                js += [f'    tl.to("{win}", {{ backgroundColor: "#E6F7EC", borderTopColor: "{GRN}", scale: 1.06, duration: 0.18, ease: "back.out(3)" }}, {at(b["tw"] - F - 0.05)});',
                       f'    tl.to("{lose}", {{ opacity: 0.35, scale: 0.94, duration: 0.18 }}, {at(b["tw"] - F - 0.05)});',
                       f'    tl.fromTo("{win} .tk", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2.6)" }}, {at(b["tw"] - F)});']
            js.append(fade_out("#vs", b["t_end"] - F, b.get("fd", 0.18)))
            add(nm, F, E, f"""
    #vs {{ position: absolute; left: {LX}px; width: {CW}px; top: {top}px; display: flex; align-items: center; justify-content: space-between; gap: 14px; opacity: 0; }}
    #vs .bx {{ position: relative; flex: 1; border-radius: 18px; padding: 16px 12px 18px; text-align: center; opacity: 0; background: #fff; color: {INK};
              border-top: 10px solid {INK}; box-shadow: 0 12px 28px rgba(0,0,0,0.38); min-height: 116px; display: flex; flex-direction: column; justify-content: center; }}
    #vs .k {{ font-size: 24px; line-height: 1; letter-spacing: 0.1em; color: {GREY}; margin-bottom: 10px; }}
    #vs .v {{ display: flex; align-items: center; justify-content: center; gap: 10px; font-size: 36px; line-height: 1.1; }}
    #vs .tk {{ position: absolute; right: -10px; top: -18px; width: 46px; height: 46px; border-radius: 50%; background: {GRN}; display: flex;
              align-items: center; justify-content: center; opacity: 0; box-shadow: 0 6px 14px rgba(0,0,0,0.35); }}
    #vs #M {{ flex: none; width: 64px; height: 64px; border-radius: 50%; background: {INK}; color: {YEL}; font-size: 26px; display: flex;
             align-items: center; justify-content: center; opacity: 0; box-shadow: 0 8px 18px rgba(0,0,0,0.4); }}
""", f"""    <div id="vs">{box("L", lk, lv, lc, li)}<span id="M">{mid}</span>{box("R", rk, rv, rc, ri)}</div>""", "\n".join(js))

    # ---- captions: 2-3 words, uppercase, current word yellow + pop
    body, js = [], []
    for j, c in enumerate(P["caps"]):
        spans = []
        for i, w in enumerate(c["words"]):
            base = COL[w["k"]] if w["k"] and w["k"] != "nav" else WH
            spans.append(f'<span class="w" id="w{j}_{i}" style="color:{base}">{w["w"]}</span>')
        body.append(f'    <div class="cp bk" id="cp{j}" style="top:{c["top"]}px;font-size:{c["fs"]}px;line-height:{int(c["fs"] * 1.22)}px">{" ".join(spans)}</div>')
        js.append(f'    tl.fromTo("#cp{j}", {{ opacity: 0, scale: 0.86, y: 12 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.12, ease: "back.out(2)" }}, {r3(max(0.0, c["a"] - 0.04))});')
        for i, w in enumerate(c["words"]):
            base = COL[w["k"]] if w["k"] and w["k"] != "nav" else WH
            hi = YEL if base == WH else base
            sc = round(max(1.03, min(1.12, 1 + 0.24 * c["fs"] / font(c["fs"]).getlength(w["w"]))), 3)   # pop stays inside the word margins
            js.append(f'    tl.to("#w{j}_{i}", {{ color: "{hi}", scale: {sc}, duration: 0.06, ease: "power2.out" }}, {r3(max(c["a"], w["s"] - 0.02))});')
            if w["e"] < c["e"] - 0.01:
                js.append(f'    tl.to("#w{j}_{i}", {{ color: "{base}", scale: 1, duration: 0.08 }}, {r3(w["e"] - 0.02)});')
        nxt = P["caps"][j + 1]["a"] - 0.04 if j + 1 < len(P["caps"]) else 1e9   # gone before the next group pops in
        js.append(f'    tl.set("#cp{j}", {{ opacity: 0 }}, {r3(min(c["e"], nxt))});')
    add("captions", 0, body_t, f"""
    .cp {{ position: absolute; left: {LX}px; width: {CW}px; text-align: center; opacity: 0; line-height: {CAP_LH}px; white-space: nowrap; }}
    .cp .w {{ display: inline-block; paint-order: stroke fill; -webkit-text-stroke: 12px {INK}; text-shadow: 0 7px 0 rgba(0,0,0,0.35); letter-spacing: 0.01em; margin: 0 0.15em; }}
""", "\n".join(body), "\n".join(js), z=8)

    # ---- end card (on the blurred freeze frame made by the compositor)
    add("endcard", body_t, total, f"""
    #card {{ position: absolute; left: {CX - 380}px; top: 380px; width: 760px; height: 880px; border-radius: 40px; background: #fff;
            box-shadow: 0 30px 70px rgba(0,0,0,0.5); opacity: 0; }}
    #logo {{ position: absolute; left: {CX - 120}px; top: 250px; width: 240px; height: 240px; border-radius: 50%; border: 10px solid #fff;
            box-shadow: 0 16px 40px rgba(0,0,0,0.45); opacity: 0; }}
    .ec {{ position: absolute; left: {CX - 360}px; width: 720px; text-align: center; color: {INK}; opacity: 0; }}
    #e1 {{ top: 530px; font-size: 30px; line-height: 1; color: {GREY}; letter-spacing: 0.08em; }}
    #e2 {{ top: 578px; font-size: 48px; line-height: 1.1; }}
    #e3 {{ top: 718px; }}
    #e3 span {{ display: inline-block; padding: 18px 34px 15px; border-radius: 40px; background: {GRN}; color: #fff; font-size: 46px; line-height: 1; white-space: nowrap; }}
    #e4 {{ top: 820px; font-size: 30px; line-height: 1.35; color: {GREY}; }}
    #e5 {{ top: 930px; }}
    #e5 span {{ display: inline-flex; align-items: center; gap: 12px; padding: 14px 28px 12px; border-radius: 40px; background: {INK}; color: #fff; font-size: 34px; line-height: 1; }}
    #e6 {{ top: 1060px; font-size: 36px; line-height: 1; }}
    #e6 span {{ background: linear-gradient(transparent 58%, {YEL} 58%); padding: 0 8px; }}
""", f"""
    <div id="card"></div>
    <img id="logo" src="assets/healing_mic.png" alt="The Healing Mic">
    <div class="ec bk" id="e1">PODCAST OLEH</div>
    <div class="ec bk" id="e2">Urban Sports &amp; Rehab Centre</div>
    <div class="ec bk" id="e3"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec bd7" id="e4">Taman Mount Austin, Johor Bahru</div>
    <div class="ec bk" id="e5"><span>{ic("mic", 34, YEL)}Full episod: link di bio</span></div>
    <div class="ec bk" id="e6"><span>Follow untuk part seterusnya</span></div>
""", f"""
    tl.fromTo("#card", {{ opacity: 0, y: 60, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.36, ease: "back.out(1.6)" }}, 0.1);
    tl.fromTo("#logo", {{ opacity: 0, scale: 0.4, rotation: -20 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2.2)" }}, 0.3);
    tl.fromTo("#e1, #e2", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out", stagger: 0.08 }}, 0.5);
{stick_in("#e3", 0.75, 0)}
    tl.fromTo("#e4", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.9);
{stick_in("#e5", 1.05, 0)}
{stick_in("#e6", 1.3, 0)}
""", z=9)

    # ---- index: badge, progress bar, sub-compositions
    js = [f'tl.fromTo("#pfill", {{ width: 0 }}, {{ width: {CW}, duration: {body_t}, ease: "none" }}, 0);',
          'tl.set("#mic", { opacity: 0 }, 0);']
    for t, v in P["badge"]:
        js.append(f'tl.to("#mic", {{ opacity: {v}, duration: 0.2, ease: "none" }}, {t});')
    hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
             f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
             for k, (n, s, d, z) in enumerate(SC)]
    bx, by, bs = V1.BADGE
    index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      {FONT_FACE}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: transparent; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: transparent; }}
      #mic {{ position: absolute; left: {bx}px; top: {by}px; width: {bs}px; height: {bs}px; z-index: 7; border-radius: 50%; border: 4px solid #fff;
             box-shadow: 0 6px 16px rgba(0,0,0,0.4); opacity: 0; }}
      #pbar {{ position: absolute; left: {LX}px; top: {PBAR_Y}px; width: {CW}px; height: 6px; border-radius: 3px; background: rgba(11,18,32,0.45); z-index: 7; overflow: hidden; }}
      #pfill {{ position: absolute; left: 0; top: 0; height: 6px; width: 0; border-radius: 3px; background: {YEL}; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
      <img id="mic" class="clip" src="assets/healing_mic.png" alt="The Healing Mic" data-start="0" data-duration="{body_t}" data-track-index="3">
      <div id="pbar" class="clip" data-start="0" data-duration="{body_t}" data-track-index="2"><i id="pfill"></i></div>
{chr(10).join(hosts)}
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
    open(os.path.join(proj, "index.html"), "w").write(index)
    json.dump(saved(P), open(os.path.join(proj, "plan.json"), "w"), indent=0, default=float)
    return len(SC)


def saved(P):
    return json.loads(json.dumps({k: v for k, v in P.items() if k != "spec"}, default=float))


# ====================================================================================================== audio
def sfx2(P):
    cues = [(0.04, "click", 0.12)]
    hook = sorted([b for b in P["beats"] if b.get("band") in ("hook", "hook2")], key=lambda b: b["t"])
    for k, b in enumerate(hook):
        cues.append((b["t"] - 0.08, "impact" if k == 0 else "click_b", 0.20 if k == 0 else 0.14))
    for p in P["pieces"]:
        if p["cut"] == "hook2story":
            cues.append((p["t0"] - 0.16, "gwhoosh", 0.20))
        elif p["cut"] == "story":
            cues.append((p["t0"] - 0.10, "whoosh_c", 0.15))
    for b in P["beats"]:
        if b.get("band") in ("hook", "hook2"):
            continue
        t = b["t"]
        if b["type"] == "chip":
            cues.append((t - 0.06, "click", 0.13))
        elif b["type"] == "name":
            cues.append((t - 0.02, "swish", 0.12))
        elif b["type"] == "card":
            cues.append((card_in(b) - 0.08, "whoosh_c", 0.09))
            cues += [(r["t"] - 0.08, "tick", 0.12) for r in b["rows"]]
        elif b["type"] == "stat":
            cues.append((t - 0.05, "impact", 0.15))
        elif b["type"] == "bar":
            cues.append((t - 0.15, "scan", 0.12))
        elif b["type"] == "vs":
            cues.append((t - 0.06, "click_b", 0.13))
            if "win" in b:
                cues.append((b["tw"] - 0.05, "tick", 0.16))
    cues += [(P["body"] - 0.22, "gwhoosh", 0.16), (P["body"] + 0.3, "shimmer", 0.12), (P["body"] + 1.05, "twinkle", 0.09)]
    return cues


def mix2(P, out_wav):
    import soundfile as sf
    src, _ = sf.read(os.path.join(WORK, "voice48k.wav"), dtype="float32")
    src = src.mean(1) if src.ndim > 1 else src
    T = P["total"]; n_all = int(T * SR) + SR
    voice = np.zeros(n_all, np.float32)
    fade = int(0.012 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
    for p in P["pieces"]:
        a0 = int(round(p["src"] * SR)); n = int(round(p["n"] / FPS * SR))
        x = src[a0:a0 + n].copy()
        x[:fade] *= ramp; x[-fade:] *= ramp[::-1]
        o = int(round(p["t0"] * SR)); voice[o:o + len(x)] += x
    voice *= 10 ** ((-16 - V1.lufs(voice[:int(P["body"] * SR)])) / 20)
    mix = voice.copy(); bank = {}
    for t, name, g in sfx2(P):
        s_ = bank.setdefault(name, V1.RF.load_sfx(SFXDIR, name)); i0 = max(0, int(t * SR))
        s_ = s_[:min(len(s_), int(1.6 * SR))].copy()
        tail = min(len(s_), int(0.25 * SR)); s_[-tail:] *= np.linspace(1, 0, tail, dtype=np.float32)
        mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g * 2.0
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(MUSIC, P["spec"]["music"] + ".mp3"), "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    mus = np.frombuffer(raw, np.float32).copy()
    if len(mus) < n_all:
        mus = np.tile(mus, n_all // len(mus) + 1)
    mus = mus[:n_all]
    mus *= 10 ** ((-16 - 13 - V1.lufs(mus[:int(min(len(mus), 60 * SR))])) / 20)
    body = P["body"]; tt = np.arange(n_all) / SR
    env = np.interp(tt, [0, 0.3, body - 0.2, body + 0.5, T - 1.2, T], [0, 1, 1, 2.4, 2.4, 0]).astype(np.float32)
    mix += V1.RF.duck(mus, voice, floor_db=-6.0) * env
    sf.write(out_wav, np.stack([mix[:int(T * SR)]] * 2, 1), SR)


# ====================================================================================================== compositor
def grade_tools():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r2 = ((xx - W / 2) / (W / 2)) ** 2 + ((yy - H * 0.45) / (H / 2)) ** 2
    vig = np.clip(1 - 0.16 * np.clip(r2 - 0.35, 0, None), 0.78, 1)[..., None]
    lut = np.clip((np.arange(256, dtype=np.float32) - 128) * 1.06 + 131, 0, 255)
    return vig, lut


def grade(img, vig, lut):
    x = lut[img]                                    # contrast
    g = x.mean(2, keepdims=True)
    x = g + (x - g) * 1.10                          # saturation
    x *= np.array([1.015, 1.0, 0.975], np.float32)  # slight warmth
    return np.clip(x * vig, 0, 255).astype(np.uint8)


def whip(img, dx):
    import cv2
    if abs(dx) < 1:
        return img
    M = np.float32([[1, 0, dx], [0, 1, 0]])
    out = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    L = int(min(140, abs(dx) * 0.7)) | 1
    return cv2.filter2D(out, -1, np.ones((1, L), np.float32) / L) if L > 2 else out


def bump_at(t, bumps):
    v = 0.0
    for b in bumps:
        d = t - b
        if -0.06 <= d < 0.45:
            e = (d + 0.06) / 0.14 if d < 0.08 else max(0.0, 1 - (d - 0.08) / 0.37)
            v = max(v, (3 * e * e - 2 * e * e * e) if d < 0.08 else e * e * (3 - 2 * e))
    return BUMP * v


def comp2(P, png_dir, out, final=False, audit=False):
    import cv2
    from PIL import Image, ImageDraw, ImageFont
    build = os.path.join(os.path.dirname(os.path.abspath(out)), "build2_" + P["id"])
    os.makedirs(build, exist_ok=True)
    mix2(P, os.path.join(build, "mix.wav"))
    pngs = sorted(f for f in os.listdir(png_dir) if f.endswith(".png"))
    nf = int(round(P["total"] * FPS))
    assert len(pngs) >= nf - 2, (len(pngs), nf)
    OW, OH = (1080, 1920) if final else (540, 960)
    tmp = os.path.join(build, "video.mp4")
    enc = ["-c:v", "libx264", "-preset", "medium" if final else "veryfast", "-crf", "16" if final else "23", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-vf", f"scale={OW}:{OH}:flags=lanczos" if not final else "null"] + enc + [tmp], stdin=subprocess.PIPE)
    wm = None
    if not final:
        wmi = Image.new("RGBA", (330, 70), (0, 0, 0, 0))
        ImageDraw.Draw(wmi).text((0, 0), "PREVIEW", font=ImageFont.truetype(os.path.join(ASSETS, "fonts", "InterDisplay-Black.otf"), 52),
                                 fill=(255, 255, 255, 140))
        wa = np.asarray(wmi).astype(np.float32); wm = (wa[..., :3], wa[..., 3:] / 255.0)
    seg = None
    if audit:
        from mediapipe.tasks.python import vision, BaseOptions
        seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
            base_options=BaseOptions(model_asset_path=os.path.join(S, "models", "selfie_multiclass.tflite")), output_category_mask=True))
    vig, lut = grade_tools()
    hits = []
    last = np.zeros((H, W, 3), np.uint8)
    pieces, bumps = P["pieces"], P["bumps"]
    f = 0
    for pi, p in enumerate(pieces):
        nxt_whip = pi + 1 < len(pieces) and pieces[pi + 1]["cut"] in ("story", "hook2story")
        rd = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{p['src']:.3f}", "-i", os.path.join(WORK, "mezz_all.mp4"), "-frames:v", str(p["n"]),
                               "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        for i in range(p["n"]):
            buf = rd.stdout.read(W * H * 3)
            fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3) if len(buf) == W * H * 3 else last
            t = f / FPS
            z = (p["z"] + 0.02 * i / p["n"]) * (1 + bump_at(t, bumps))
            img = V1.punch(fr, z)
            if p["cut"] in ("story", "hook2story") and i < 5:             # whip in from the right
                e = i / 5
                img = whip(img, W * 0.30 * (1 - e) ** 2)
            if nxt_whip and i >= p["n"] - 3:                             # whip out to the left
                k = i - (p["n"] - 3) + 1
                img = whip(img, -W * 0.30 * (k / 3) ** 2)
            img = grade(img, vig, lut)
            last = img
            f = V1.write(ff, img, png_dir, pngs, f, wm, seg, audit, hits, final)
        rd.stdout.close(); rd.wait()
    endbg = (cv2.GaussianBlur(last, (0, 0), 22).astype(np.float32) * 0.5).astype(np.uint8)
    k = 0
    while f < nf:
        e = min(1.0, k / 8)
        img = (last.astype(np.float32) * (1 - e) + endbg.astype(np.float32) * e).astype(np.uint8) if e < 1 else endbg
        f = V1.write(ff, img, png_dir, pngs, f, wm, None, False, hits, final); k += 1
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", os.path.join(build, "mix.wav"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", "48000", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    if audit:
        nh = sum(1 for h in hits if h[1] >= 0)
        bad = [h for h in hits if h[1] > 0]
        print(f"AUDIT {P['id']}: {nh} frames with a head checked, {len(bad)} with graphics on a head"
              + (f" (max {max(h[1] for h in bad)} px at {[round(h[0] / FPS, 2) for h in bad[:8]]})" if bad else " (max 0 px)"))
    print(f"wrote {out} {P['total']:.1f}s {OW}x{OH}")


# ====================================================================================================== CLI
def show(P):
    print(f"== {P['id']}: {P['total']:.1f}s, {len(P['pieces'])} pieces, {len(P['caps'])} captions, {len(P['bumps'])} bumps, tag top {P['tag_top']}")
    for b in P["beats"]:
        print(f"   {b['type']:5s} {b['t']:6.2f}-{b['t_end']:6.2f} top {b['top']:4d} h {b['h']:3d}  {b.get('text', b.get('label', b.get('who', '')))}")
    for c in P["caps"]:
        print(f"   {c['a']:6.2f} {c['top']:4d} {c['fs']} | {' '.join(w['w'] for w in c['words'])}")
    for w in P["warn"]:
        print("   WARN", w)


if __name__ == "__main__":
    cmd, sid = sys.argv[1], sys.argv[2]
    words, segs, heads = V1.load()
    for i in (sorted(SHORTS) if sid == "all" else [sid]):
        P = plan2(i, words, segs, heads)
        if cmd == "plan":
            show(P)
        elif cmd == "build":
            n = build2(P, sys.argv[3]); print(f"built {i}: {n} compositions, {P['total']}s, warnings {len(P['warn'])}")
            for w in P["warn"]:
                print("   WARN", w)
        elif cmd == "comp":
            old = json.load(open(os.path.join(sys.argv[3], "plan.json")))
            now = saved(P)
            if any(old[k] != now[k] for k in ("pieces", "caps", "beats", "bumps")):
                sys.exit(f"{i}: the plan changed since the graphics were built; run build and render again")
            comp2(P, sys.argv[4], sys.argv[5], final="--final" in sys.argv, audit="--audit" in sys.argv)

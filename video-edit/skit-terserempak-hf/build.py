"""HyperFrames project generator: skit "Bila Fisio & Pesakit terserempak kat luar" (Urban Sports & Rehab Centre).

Reference (client's WA0016): "When Physio and Patient cross paths in public": two labelled people on stairs, each label a
coloured name chip ("Physio" / "Patient") over a white note ("Trying to recall their name" / "...their exercises"), title strip
on top, sneaky comedy music. Our version, in BM, adds a freeze-frame on the eye contact, a stuck "loading name" bar, a VHS
flashback to the clinic session (WA0029) and the payoff: the bar finally finds a name, which is her exercise.

Look (new, unlike every earlier video): "sticker comic". Cream/white stickers with a 5 px ink outline and a hard offset shadow,
slight tilts, Baloo 2 ExtraBold display + Caveat handwriting notes; blue #2E6BFF for Fisio, coral #FF5A5F for Pesakit,
sunshine #FFD23F for the loading bar; VHS scanlines and a warm tint for the flashback.

Faces: labels follow each head (MediaPipe track, track_WA00xx.json, 0.1 s steps) and always sit above it (bottom = head top - 26).
Safe zone x 0.10-0.86, y 0.12-0.72, centre 0.48.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920
SX0, SX1 = 116, 920                      # safe x for label edges


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
# (kind, clip, src_in, src_out_or_dur)
EDIT = [("v", "WA0030", 0.9, 2.9),       # A  patient walks up, physio steps in
        ("f", "WA0030", 3.0, 2.4),       # F  FREEZE on the eye contact (still of src 3.0)
        ("v", "WA0030", 3.0, 5.6),       # B  they pass; patient's awkward smile; walk away
        ("v", "WA0029", 0.3, 3.9),       # C  FLASHBACK: clinic, side-kick exercise, "Macam ni buat... Bagus"
        ("v", "WA0029", 5.95, 8.75)]      # D  "...tengok sini", both laugh
SEG, t = [], 0.0
for kind, clip, a, b in EDIT:
    d = b if kind == "f" else b - a
    SEG.append(dict(kind=kind, clip=clip, src=a, start=r(t), dur=r(d))); t += d
BODY = r(t)
END = 3.4
TOTAL = r(BODY + END)
A, F, B, C, D = SEG
FREEZE_Z, FREEZE_O = 1.07, (520, 760)


def film(seg, src):
    return r(seg["start"] + (src - seg["src"]))


TR = {c: json.load(open(os.path.join(HERE, f"track_{c}.json"))) for c in ("WA0030", "WA0029")}


def heads_at(clip, src):
    k = min(range(len(TR[clip])), key=lambda i: abs(TR[clip][i]["t"] - src))
    return [h["box"] for h in TR[clip][k]["heads"]]


def who(clip, boxes):
    """WA0030: patient = right-most head, physio = the other one (left). WA0029: patient left of x 540, physio right."""
    out = {}
    if clip == "WA0029":
        for b in boxes:
            out["pat" if (b[0] + b[2]) / 2 < 540 else "phy"] = b
    else:
        bs = sorted(boxes, key=lambda b: (b[0] + b[2]) / 2)
        if bs:
            out["pat"] = bs[-1]
        if len(bs) > 1:
            out["phy"] = bs[0]
    return out


def anchor_track(person, seg, step=0.2, width=330, zoom=None):
    """[(film_t, cx, bottom)] for a label above `person` during `seg` (bottom = min head top over +-0.2 s - 26)"""
    pts, last = [], None
    src0 = seg["src"]; n = int(seg["dur"] / step) + 1
    for i in range(n + 1):
        ft = min(seg["start"] + i * step, seg["start"] + seg["dur"])
        s = src0 if seg["kind"] == "f" else src0 + (ft - seg["start"])
        tops, cxs = [], []
        for dt in (-0.2, -0.1, 0, 0.1, 0.2):
            b = who(seg["clip"], heads_at(seg["clip"], s + (0 if seg["kind"] == "f" else dt))).get(person)
            if b:
                if zoom:
                    z, (ox, oy) = zoom
                    b = [ox + (b[0] - ox) * z, oy + (b[1] - oy) * z, ox + (b[2] - ox) * z, oy + (b[3] - oy) * z]
                tops.append(b[1]); cxs.append((b[0] + b[2]) / 2)
        if tops:
            cx = sum(cxs) / len(cxs)
            last = (min(max(cx, SX0 + width / 2), SX1 - width / 2), min(tops) - 26)
        if last:
            pts.append((r(ft), round(last[0]), round(last[1])))
    return pts


# ------------------------------------------------------------------ look
ROOT_CSS = "--ink: #17151C; --cream: #FFF6E5; --blue: #2E6BFF; --coral: #FF5A5F; --sun: #FFD23F; --mint: #22C58B;"
FONT_FACE = ("@font-face { font-family: 'Baloo'; src: url('assets/fonts/Baloo2-800.woff2') format('woff2'); font-weight: 800; font-display: block; }"
             " @font-face { font-family: 'Caveat'; src: url('assets/fonts/Caveat-700.woff2') format('woff2'); font-weight: 700; font-display: block; }"
             " @font-face { font-family: 'InterV'; src: url('assets/fonts/Inter-800.woff2') format('woff2'); font-weight: 100 900; font-display: block; }")
BASE_CSS = """
    .disp { font-family: 'Baloo', sans-serif; font-weight: 800; line-height: 1.0; letter-spacing: -0.005em; }
    .hand { font-family: 'Caveat', cursive; font-weight: 700; line-height: 1.0; }
    .stk { background: #fff; border: 5px solid var(--ink); border-radius: 22px; box-shadow: 7px 7px 0 var(--ink); color: var(--ink); }
    .chip { display: inline-block; padding: 4px 20px 2px; border: 5px solid var(--ink); border-radius: 16px; box-shadow: 5px 5px 0 var(--ink);
            font-family: 'Baloo', sans-serif; font-weight: 800; font-size: 46px; line-height: 1.1; color: #fff; letter-spacing: 0.02em; }
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'InterV', sans-serif; color: var(--ink); }}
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
    if name in FX_ONLY:   # audit copy: full-frame filters kept, every readable element hidden
        hide = "\n    .stk, .hand, .disp, .chip, #rec { visibility: hidden !important; }"
        open(p.replace(".html", "_fx.html"), "w").write(scene(name, r(b - a), css + hide, body, js))


FX_ONLY = ("freeze", "vhs")   # flash / VHS tint cover the whole frame, so the clean audit render keeps them


def follow(sel, pts, t0):
    """GSAP: label anchored bottom-centre, moved linearly along pts (film times, relative to scene start t0)"""
    out = [f'tl.set("{sel}", {{ xPercent: -50, yPercent: -100, x: {pts[0][1]}, y: {pts[0][2]} }}, {r(max(0, pts[0][0] - t0))});']
    for (ta, xa, ya), (tb, xb, yb) in zip(pts, pts[1:]):
        if (xa, ya) != (xb, yb):
            out.append(f'tl.to("{sel}", {{ x: {xb}, y: {yb}, duration: {r(tb - ta)}, ease: "none" }}, {r(ta - t0)});')
    return out


# ================================================================== 1. TITLE strip (whole street part, like the reference)
T_FREEZE, T_B, T_C, T_D = F["start"], B["start"], C["start"], D["start"]
add("title", 0, T_C, """
    .ctr { position: absolute; left: 108px; width: 820px; text-align: center; }
    #ti { display: inline-block; white-space: nowrap; padding: 10px 24px 6px; font-size: 38px; }
    #ti b { color: var(--blue); } #ti i { font-style: normal; color: var(--coral); }
""", """
    <div class="ctr" style="top: 304px;"><div id="ti" class="stk disp">Bila <b>Fisio</b> &amp; <i>Pesakit</i> terserempak kat luar...</div></div>
""", f"""
    tl.fromTo("#ti", {{ opacity: 0, scale: 0.5, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: -1.5, duration: 0.35, ease: "back.out(2.6)" }}, 0.05);
    tl.to("#ti", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {r(T_C - 0.65)});
""")

# ================================================================== 2. LABELS that follow the heads (street: A, F, B)
LW = 360
pat = anchor_track("pat", A, width=LW) + anchor_track("pat", F, width=LW, zoom=(FREEZE_Z, FREEZE_O))[1:] + anchor_track("pat", B, width=LW)[1:]
phy_A = [p for p in anchor_track("phy", A, width=LW)]
phy = [p for p in phy_A if p[0] >= film(A, 2.25)] + anchor_track("phy", F, width=LW, zoom=(FREEZE_Z, FREEZE_O))[1:] + anchor_track("phy", B, width=LW)[1:]
T_PAT_IN, T_PHY_IN = r(film(A, 1.35)), r(film(A, 2.3))
T_GRIN = film(B, 4.05)
T_OUT = r(film(B, 4.95))          # labels leave as they walk off
LOAD = [(T_FREEZE + 0.9, 0.04), (T_FREEZE + 1.3, 0.09), (T_FREEZE + 1.7, 0.12)]
add("labels", 0, T_C, f"""
    .lab {{ position: absolute; left: 0; top: 0; width: {LW}px; display: flex; flex-direction: column; align-items: center; gap: 12px; opacity: 0; }}
    #lp .chip {{ background: var(--blue); }} #lq .chip {{ background: var(--coral); }}
    .note {{ width: {LW}px; padding: 10px 16px 6px; text-align: center; font-size: 40px; transform-origin: 50% 0; }}
    .bar {{ position: relative; width: {LW - 20}px; height: 46px; border: 5px solid var(--ink); border-radius: 14px; background: #fff; box-shadow: 5px 5px 0 var(--ink); overflow: hidden; }}
    .bar i {{ position: absolute; left: 0; top: 0; bottom: 0; width: 100%; background: var(--sun); transform-origin: 0 50%; transform: scaleX(0); }}
    .bar span {{ position: absolute; left: 0; right: 0; top: 0; line-height: 38px; text-align: center; font: 900 28px InterV, sans-serif; letter-spacing: 0.04em; color: var(--ink); }}
    .qs {{ position: absolute; left: -62px; top: 66px; display: flex; flex-direction: column; gap: 0; }}
    .q {{ font-family: 'Baloo', sans-serif; font-weight: 800; font-size: 62px; line-height: 0.9; color: var(--coral); -webkit-text-stroke: 4px var(--ink); text-shadow: 3px 3px 0 var(--ink); opacity: 0; }}
    #grin {{ position: absolute; left: 0; top: 0; font-size: 50px; color: #fff; -webkit-text-stroke: 1.5px var(--ink); text-shadow: 3px 3px 0 var(--ink); opacity: 0; white-space: nowrap; }}
""", """
    <div id="lp" class="lab"><span class="chip">FISIO</span>
      <div id="lp-n" class="note stk disp">Cuba ingat<br>nama dia...</div>
      <div id="lp-b" class="bar"><i id="lp-f"></i><span id="lp-s">CARI NAMA... 0%</span></div></div>
    <div id="lq" class="lab"><span class="chip">PESAKIT</span>
      <div id="lq-n" class="note stk disp">Cuba ingat<br>senaman dia...</div>
      <div class="qs"><span class="q" id="q0">?</span><span class="q" id="q1">?</span><span class="q" id="q2">?</span></div></div>
    <div id="grin" class="hand">*senyum je la*</div>
""", "\n".join(
    ["    " + j for j in follow("#lq", pat, 0) + follow("#lp", phy, 0)] +
    [f'    tl.set(["#lp-n", "#lp-b", "#lq-n", ".qs"], {{ display: "none" }}, 0);',
     f'    tl.fromTo("#lq", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, {T_PAT_IN});',
     f'    tl.fromTo("#lp", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, {T_PHY_IN});',
     # freeze: notes drop in under the chips
     f'    tl.set(["#lp-n", "#lq-n"], {{ display: "block" }}, {r(T_FREEZE + 0.2)});',
     f'    tl.fromTo("#lp-n", {{ scaleY: 0, opacity: 0 }}, {{ scaleY: 1, opacity: 1, duration: 0.28, ease: "back.out(2.2)" }}, {r(T_FREEZE + 0.2)});',
     f'    tl.fromTo("#lq-n", {{ scaleY: 0, opacity: 0 }}, {{ scaleY: 1, opacity: 1, duration: 0.28, ease: "back.out(2.2)" }}, {r(T_FREEZE + 0.35)});',
     f'    tl.set("#lp-b", {{ display: "block" }}, {r(T_FREEZE + 0.75)});',
     f'    tl.fromTo("#lp-b", {{ opacity: 0, y: -12 }}, {{ opacity: 1, y: 0, duration: 0.2 }}, {r(T_FREEZE + 0.75)});',
     f'    tl.set(".qs", {{ display: "flex" }}, {r(T_FREEZE + 0.8)});'] +
    [f'    tl.fromTo("#q{k}", {{ opacity: 0, scale: 0.2, rotation: -30 }}, {{ opacity: 1, scale: 1, rotation: {(-12, 8, -4)[k]}, duration: 0.22, ease: "back.out(3)" }}, {r(T_FREEZE + 0.9 + 0.25 * k)});' for k in range(3)] +
    [f'    tl.to(".q", {{ y: -8, duration: 0.25, yoyo: true, repeat: 3, stagger: 0.08, ease: "sine.inOut" }}, {r(T_FREEZE + 1.7)});',
     f'    tl.to(".qs", {{ opacity: 0, duration: 0.15 }}, {r(T_OUT - 0.2)});'] +
    [x for tt, v in LOAD for x in (f'    tl.to("#lp-f", {{ scaleX: {v}, duration: 0.18, ease: "power2.out" }}, {r(tt)});',
                                   f'    tl.set("#lp-s", {{ textContent: "CARI NAMA... {int(v * 100)}%" }}, {r(tt)});')] +
    [f'    tl.to("#lp-b", {{ x: 6, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {r(T_FREEZE + 2.0)});',
     # awkward grin while they pass
     f'    tl.set("#grin", {{ x: 400, y: 790 }}, 0);',
     f'    tl.fromTo("#grin", {{ opacity: 0, scale: 0.6, rotation: -10 }}, {{ opacity: 1, scale: 1, rotation: -6, duration: 0.25, ease: "back.out(2.4)" }}, {r(T_GRIN - 0.05)});',
     f'    tl.to("#grin", {{ opacity: 0, duration: 0.2 }}, {r(T_C - 0.55)});',
     f'    tl.to(["#lp", "#lq"], {{ opacity: 0, scale: 0.7, duration: 0.2, ease: "power2.in" }}, {r(T_OUT)});']))

# ================================================================== 3. FREEZE FX (flash, "PAUSE" sticker, halftone dots)
add("freeze", T_FREEZE, T_B, """
    #fl { position: absolute; inset: 0; background: #fff; opacity: 0; }
    #ps { position: absolute; left: 130px; top: 1080px; padding: 6px 22px 2px; font-size: 44px; background: var(--sun); transform: rotate(-4deg); white-space: nowrap; }
    #ps i { font-style: normal; display: inline-block; width: 14px; height: 34px; margin-right: 8px; border-left: 9px solid var(--ink); border-right: 9px solid var(--ink); vertical-align: -3px; }
    #aw { position: absolute; left: 560px; top: 1092px; font-size: 54px; color: #fff; -webkit-text-stroke: 1.5px var(--ink); text-shadow: 3px 3px 0 var(--ink); white-space: nowrap; }
""", """
    <div id="fl"></div>
    <div id="ps" class="stk disp"><i></i>BLANK SEKEJAP</div>
    <div id="aw" class="hand">*awkward*</div>
""", f"""
    tl.fromTo("#fl", {{ opacity: 0.85 }}, {{ opacity: 0, duration: 0.3, ease: "power2.out" }}, 0);
    tl.fromTo("#ps", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power3.out" }}, 0.08);
    tl.fromTo("#aw", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "back.out(2)" }}, 0.6);
    tl.to(["#ps", "#aw"], {{ opacity: 0, duration: 0.15 }}, {r(F["dur"] - 0.15)});
""")

# ================================================================== 4. REWIND + FLASHBACK (VHS look over C and D)
T_RW = r(T_C - 0.5)
add("vhs", T_RW, BODY, """
    #sl { position: absolute; inset: 0; opacity: 0; background: repeating-linear-gradient(0deg, rgba(0,0,0,0.16) 0 2px, rgba(0,0,0,0) 2px 6px); }
    #tint { position: absolute; inset: 0; opacity: 0; background: rgba(255,170,90,0.16); }
    #vg { position: absolute; inset: 0; opacity: 0; background: radial-gradient(ellipse 75% 60% at 50% 45%, rgba(0,0,0,0) 60%, rgba(0,0,0,0.45) 100%); }
    .bandx { position: absolute; left: 0; width: 1080px; height: 60px; background: rgba(255,255,255,0.25); opacity: 0; }
    .ctr { position: absolute; left: 108px; width: 820px; text-align: center; }
    #rw { display: inline-block; font-size: 150px; color: #fff; -webkit-text-stroke: 3px var(--ink);
          text-shadow: 6px 6px 0 var(--ink); opacity: 0; white-space: nowrap; }
    #fb { display: inline-block; padding: 10px 24px 6px; font-size: 38px; white-space: nowrap; }
    #fb b { color: #B5651D; }
    #rec { position: absolute; left: 752px; top: 252px; font: 900 30px InterV, sans-serif; color: #fff; letter-spacing: 0.08em; text-shadow: 2px 2px 0 rgba(0,0,0,0.6); }
    #rec i { display: inline-block; width: 20px; height: 20px; border-radius: 50%; background: var(--coral); margin-right: 8px; vertical-align: 1px; }
""", """
    <div id="tint"></div><div id="sl"></div><div id="vg"></div>
    <div id="b0" class="bandx" style="top: 500px;"></div><div id="b1" class="bandx" style="top: 1100px;"></div>
    <div class="ctr" style="top: 780px;"><div id="rw" class="disp">&#9664;&#9664;</div></div>
    <div class="ctr" style="top: 304px;"><div id="fb" class="stk disp">FLASHBACK: <b>minggu lepas</b> di klinik</div></div>
    <div id="rec"><i></i>REC</div>
""", f"""
    tl.fromTo("#rw", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.15 }}, 0);
    tl.to("#rw", {{ x: -30, duration: 0.08, yoyo: true, repeat: 3, ease: "none" }}, 0.15);
    tl.to("#rw", {{ opacity: 0, duration: 0.1 }}, 0.45);
    tl.fromTo(".bandx", {{ opacity: 0.9, y: 0 }}, {{ opacity: 0.6, y: -420, duration: 0.5, ease: "none" }}, 0);
    tl.set(".bandx", {{ opacity: 0 }}, 0.5);
    tl.to(["#sl", "#tint", "#vg"], {{ opacity: 1, duration: 0.15 }}, 0);
    tl.fromTo("#fb", {{ opacity: 0, scale: 0.5, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: -1.5, duration: 0.35, ease: "back.out(2.6)" }}, 0.55);
    tl.to("#fb", {{ opacity: 0, y: -24, duration: 0.2 }}, {r(T_D - T_RW + 0.9)});
    tl.fromTo("#rec", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, yoyo: true, repeat: 13, repeatDelay: 0.42 }}, 0.55);
""", z=6)

# ================================================================== 5. FLASHBACK labels + the physio's lines + payoff
fl_pat = anchor_track("pat", C, width=LW) + anchor_track("pat", D, width=LW)[1:]
fl_phy = anchor_track("phy", C, width=LW) + anchor_track("phy", D, width=LW)[1:]
T_BAGUS, T_SINI = film(C, 3.0), film(D, 6.76)
T_FOUND = r(film(D, 7.4))
LOAD2 = [(T_C + 0.9, 0.31), (T_C + 1.8, 0.58), (T_C + 2.8, 0.74), (T_D + 0.3, 0.88), (T_FOUND - 0.35, 0.97), (T_FOUND, 1.0)]
add("flash", T_C, BODY, f"""
    .lab {{ position: absolute; left: 0; top: 0; width: {LW}px; display: flex; flex-direction: column; align-items: center; gap: 12px; opacity: 0; }}
    #mp .chip {{ background: var(--blue); }} #mq .chip {{ background: var(--coral); }}
    .note {{ width: {LW}px; padding: 10px 16px 6px; text-align: center; font-size: 40px; }}
    .bar {{ position: relative; width: {LW - 20}px; height: 46px; border: 5px solid var(--ink); border-radius: 14px; background: #fff; box-shadow: 5px 5px 0 var(--ink); overflow: hidden; }}
    .bar i {{ position: absolute; left: 0; top: 0; bottom: 0; width: 100%; background: var(--sun); transform-origin: 0 50%; transform: scaleX(0.12); }}
    .bar span {{ position: absolute; left: 0; right: 0; top: 0; line-height: 38px; text-align: center; font: 900 28px InterV, sans-serif; letter-spacing: 0.04em; color: var(--ink); }}
    .sb {{ position: absolute; padding: 6px 22px 2px; font-size: 44px; white-space: nowrap; opacity: 0; }}
    .sb:after {{ content: ""; position: absolute; right: -26px; top: 22px; border: 14px solid transparent; border-left: 22px solid var(--ink); }}
    #sb0 {{ left: 452px; top: 770px; }} #sb1 {{ left: 420px; top: 770px; }}
    #found {{ position: absolute; left: 123px; top: 300px; width: 790px; padding: 14px 24px 10px; text-align: center; opacity: 0; background: var(--sun); }}
    #found p {{ font: 900 30px InterV, sans-serif; letter-spacing: 0.1em; }}
    #found .disp {{ margin-top: 6px; font-size: 62px; }}
""", """
    <div id="mp" class="lab"><span class="chip">FISIO</span>
      <div class="bar"><i id="mp-f"></i><span id="mp-s">CARI NAMA... 12%</span></div></div>
    <div id="mq" class="lab"><span class="chip">PESAKIT</span>
      <div class="note stk disp">Belajar senaman<br>Single Leg Squat</div></div>
    <div id="sb0" class="sb stk disp">Bagus!</div>
    <div id="sb1" class="sb stk disp">Tengok sini</div>
    <div id="found" class="stk"><p>&#10003; NAMA DIJUMPAI</p><div class="disp">"Cik Single Leg Squat!"</div></div>
""", "\n".join(
    ["    " + j for j in follow("#mq", fl_pat, T_C) + follow("#mp", fl_phy, T_C)] +
    [f'    tl.fromTo("#mq", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 1.0);',
     f'    tl.fromTo("#mp", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 1.2);'] +
    [x for tt, v in LOAD2 for x in (f'    tl.to("#mp-f", {{ scaleX: {v}, duration: 0.25, ease: "power2.out" }}, {r(tt - T_C)});',
                                    f'    tl.set("#mp-s", {{ textContent: "CARI NAMA... {int(round(v * 100))}%" }}, {r(tt - T_C)});')] +
    [f'    tl.set("#mp-f", {{ backgroundColor: "#22C58B" }}, {r(T_FOUND - T_C)});',
     f'    tl.set("#mp-s", {{ textContent: "SIAP! 100%" }}, {r(T_FOUND - T_C)});',
     f'    tl.fromTo("#sb0", {{ opacity: 0, scale: 0.4, rotation: -10 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.25, ease: "back.out(3)" }}, {r(T_BAGUS - 0.05 - T_C)});',
     f'    tl.to("#sb0", {{ opacity: 0, duration: 0.15 }}, {r(T_D - 0.15 - T_C)});',
     f'    tl.fromTo("#sb1", {{ opacity: 0, scale: 0.4, rotation: -10 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.25, ease: "back.out(3)" }}, {r(T_SINI - 0.25 - T_C)});',
     f'    tl.to("#sb1", {{ opacity: 0, duration: 0.15 }}, {r(T_FOUND - 0.2 - T_C)});',
     f'    tl.fromTo("#found", {{ opacity: 0, scale: 0.4, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -2, duration: 0.35, ease: "back.out(2.4)" }}, {r(T_FOUND + 0.05 - T_C)});',
     f'    tl.to("#found", {{ scale: 1.05, duration: 0.2, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {r(T_FOUND + 0.6 - T_C)});',
     f'    tl.to(["#mp", "#mq", "#found"], {{ opacity: 0, duration: 0.18 }}, {r(BODY - T_C - 0.18)});']))

# ================================================================== 6. END CARD
add("endcard", BODY, TOTAL, """
    #e-bg { position: absolute; inset: 0; background: var(--cream); }
    #e-dots { position: absolute; inset: 0; opacity: 0.55; background-image: radial-gradient(rgba(23,21,28,0.13) 3px, transparent 3.5px); background-size: 34px 34px; }
    .ctr { position: absolute; left: 108px; width: 820px; text-align: center; }
    #e-q { display: inline-block; width: 780px; padding: 18px 26px 12px; text-align: center; font-size: 70px; }
    #e-q b { color: var(--blue); }
    #e-t { display: inline-block; padding: 8px 30px 4px; font-size: 64px; background: var(--coral); color: #fff; white-space: nowrap; }
    #e-h { display: inline-block; font-size: 56px; white-space: nowrap; }
    #e-brand { display: inline-flex; align-items: center; gap: 18px; padding: 14px 26px 14px 16px; white-space: nowrap; }
    #e-brand img { width: 86px; height: 85px; border-radius: 14px; }
    #e-brand span { font-size: 38px; line-height: 1.05; }
    #e-wa { display: inline-block; padding: 10px 30px 6px; background: var(--ink); color: #fff; font-size: 50px; white-space: nowrap; box-shadow: 7px 7px 0 var(--coral); }
    #e-wa i { font-style: normal; font: 900 28px InterV, sans-serif; color: var(--sun); letter-spacing: 0.1em; margin-right: 12px; vertical-align: 6px; }
    #e-loc { display: inline-block; font: 900 28px InterV, sans-serif; letter-spacing: 0.06em; white-space: nowrap; }
""", """
    <div id="e-bg"></div><div id="e-dots"></div>
    <div class="ctr" style="top: 330px;"><div id="e-q" class="stk disp">Jumpa <b>fisio</b> kat luar?</div></div>
    <div class="ctr" style="top: 545px;"><div id="e-t" class="stk disp">TEGUR JE!</div></div>
    <div class="ctr" style="top: 680px;"><div id="e-h" class="hand">(dan jangan lupa buat senaman tu)</div></div>
    <div class="ctr" style="top: 790px;"><div id="e-brand" class="stk disp"><img src="assets/logo_urban.png" alt=""><span>Urban Sports &amp;<br>Rehab Centre</span></div></div>
    <div class="ctr" style="top: 955px;"><div id="e-wa" class="stk disp"><i>WHATSAPP</i>017-800 8083</div></div>
    <div class="ctr" style="top: 1090px;"><div id="e-loc">TAMAN MOUNT AUSTIN, JOHOR BAHRU</div></div>
""", """
    tl.fromTo("#e-bg", { opacity: 0 }, { opacity: 1, duration: 0.2 }, 0);
    tl.fromTo("#e-dots", { opacity: 0 }, { opacity: 0.55, duration: 0.3 }, 0.1);
    tl.fromTo("#e-q", { opacity: 0, scale: 0.5, rotation: -10 }, { opacity: 1, scale: 1, rotation: -2, duration: 0.35, ease: "back.out(2.4)" }, 0.12);
    tl.fromTo("#e-t", { opacity: 0, scale: 1.8, rotation: 10 }, { opacity: 1, scale: 1, rotation: 2, duration: 0.3, ease: "power4.out" }, 0.5);
    tl.fromTo("#e-h", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.3 }, 0.85);
    tl.fromTo("#e-brand", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, 0.95);
    tl.fromTo("#e-wa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 1.1);
    tl.fromTo("#e-loc", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 1.25);
    tl.to("#e-wa", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.2);
""", z=8)

# ================================================================== SFX (Sonniss GDC bundles: cartoon, VHS, UI)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = ([("pop", 0.08, 0.30), ("whoosh_c", 0.0, 0.22), ("pop", T_PAT_IN, 0.28), ("swipe", film(A, 2.05), 0.26), ("pop", T_PHY_IN, 0.28),
         ("shutter", T_FREEZE, 0.42), ("impact", T_FREEZE + 0.02, 0.16), ("pops", T_FREEZE + 0.22, 0.30), ("bubble", T_FREEZE + 0.4, 0.26),
         ("click", T_FREEZE + 0.75, 0.26)] +
        [("tick", tt, 0.30) for tt, _ in LOAD] + [("pop", T_FREEZE + 0.9 + 0.25 * k, 0.24) for k in range(3)] +
        [("dizzy", T_FREEZE + 1.75, 0.34), ("boing", T_FREEZE + 2.02, 0.30),
         ("whoosh_c", T_B, 0.22), ("kalimba", T_GRIN, 0.32), ("whistle", T_OUT + 0.1, 0.24),
         ("rewind", T_RW, 0.40), ("flashback", T_RW + 0.3, 0.30), ("pop", T_C + 0.6, 0.26), ("pop", T_C + 1.0, 0.22), ("pop", T_C + 1.2, 0.22)] +
        [("tick", tt, 0.22) for tt, _ in LOAD2[:-1]] +
        [("pop", T_BAGUS, 0.26), ("pop", T_SINI - 0.2, 0.26), ("ping", T_FOUND, 0.32), ("snapspin", T_FOUND + 0.05, 0.22), ("boing", T_FOUND + 0.6, 0.22),
         ("whoosh_a", BODY - 0.05, 0.28), ("pop", BODY + 0.12, 0.28), ("impact", BODY + 0.5, 0.14), ("pop", BODY + 0.5, 0.30),
         ("bubble", BODY + 1.1, 0.24), ("notif", BODY + 1.3, 0.30), ("click", BODY + 2.2, 0.22)])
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
for i, s in enumerate(SEG):
    if s["kind"] == "f":
        vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {FREEZE_O[0]}px {FREEZE_O[1]}px;">
        <img id="v{i}" class="clip" src="assets/img/freeze.png" alt="" data-start="{s['start']}" data-duration="{s['dur']}" data-track-index="0">
      </div>''')
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.0 }}, {{ scale: {FREEZE_Z}, duration: 0.22, ease: "power3.out" }}, {s["start"]});')
        js.append(f'tl.to("#w{i}", {{ x: 5, duration: 0.04, yoyo: true, repeat: 3, ease: "none" }}, {s["start"]});')
        continue
    # client 9 Dec: remove the man's voice in the background -> original audio muted on every clip (music + SFX carry it)
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: 520px 760px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="false" data-volume="0" muted playsinline></video>
      </div>''')
    z0 = 1.0
    js.append(f'tl.fromTo("#w{i}", {{ scale: {z0} }}, {{ scale: {r(z0 + 0.012 * s["dur"])}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.55}, {"t": r(T_FREEZE - 0.05), "v": 0.55}, {"t": r(T_FREEZE + 0.1), "v": 0.3}, {"t": r(T_B - 0.1), "v": 0.3},
    {"t": r(T_B + 0.2), "v": 0.55}, {"t": r(T_C - 0.2), "v": 0.55}, {"t": r(T_C + 0.3), "v": 0.5}, {"t": r(BODY - 0.1), "v": 0.5},
    {"t": r(BODY + 0.3), "v": 0.6}, {"t": r(TOTAL - 0.9), "v": 0.6}, {"t": r(TOTAL - 0.05), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
fx_hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}_fx.html" data-start="{s}" data-duration="{d}" '
            f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
            for k, (n, s, d, z) in enumerate(SC) if n in FX_ONLY]
OVER = "\n".join(fx_hosts) if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/sneaky.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
             data-volume="1" data-track-index="15" data-audio-group="music" data-fade-in="0.2"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #17151C; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video, .vw img {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 234px; width: 56px; height: 55px; z-index: 7; border-radius: 12px; border: 3px solid #17151C; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 9; font: 800 44px InterV, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("wrote project:", TOTAL, "s,", len(CUES), "sfx on", len(lanes_end), "lanes; segs", [(s['clip'], s['start'], s['dur']) for s in SEG])
print("scenes", SC)

"""HyperFrames project generator: Yamuna Ganesan, "Slip disk? Kena operasi ke?" (Malay/English mix, < 60 s).

Reference: client's podcast reel (WA0046) again: stamp chips with arrows (FOUNDER -> BISNES), a balance/seesaw, a red
"PENGHALANG" spotlight, number boxes, and the black "TINDAKAN:" checklist with a round PIP at the end.
Look (new, unlike the yellow/black Yamuna video): "clinical card" UI. Navy #0B1E3F, electric blue #2F6BFF, alert red #FF3B3B,
mint #10C98F on white rounded cards with soft shadows; Bricolage Grotesque 800 for display, Inter for UI and captions;
captions are white pills with the active word in blue; an ECG line runs under the hook; alert chips sit in a right-hand rail.

Layout (TikTok/IG safe zone x 0.10-0.86, y 0.12-0.72, centre 0.48): the speaker's head (hair included) is y 660-1320 in every
shot, x <= 690. Graphics live in the top band (y 290 .. ~650) and in a right rail (x >= 690) beside the head; captions are one
line just above the head (bottom = head top - 26).

usage: python build.py <hyperframes_project_dir> edl_snapped.json words.json [--preview] [--clean]
"""
import json, os, sys

PROJ, EDL, WORDS = sys.argv[1:4]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
edl = json.load(open(EDL))
SEGS = [(s["clip"], s["in"], round(s["out"] - s["in"], 3)) for s in edl]
STARTS, t = [], 0.0
for _, _, d in SEGS:
    STARTS.append(round(t, 3)); t += d
BODY = round(t, 3)
END = 4.2
TOTAL = round(BODY + END, 3)
HEADS = json.load(open(os.path.join(HERE, "heads.json")))
CAPB = [max(600, min(760, h[1] - 26)) for h in HEADS]            # caption bottom per segment
CAPB[9] = 698                                                    # she leans forward at ~14.8 s (face audit): head top ~705


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ words -> film time
FIX = {"fizioterapi,": "fisioterapi,", "Slick": "slip", "Disk": "disk", "fizio": "fisio", "Center,": "Centre,", "disk?": "disk?"}
raw = json.load(open(WORDS))
words = []
for i, (clip, m0, d) in enumerate(SEGS):
    for w in raw[clip]:
        if w["s"] >= m0 - 0.06 and w["s"] < m0 + d - 0.12:
            s = max(STARTS[i], STARTS[i] + w["s"] - m0)
            words.append(dict(w=FIX.get(w["w"], w["w"]), s=r(s), e=r(min(STARTS[i] + d, STARTS[i] + w["e"] - m0)), seg=i))
for k in range(len(words) - 1):
    words[k]["e"] = min(words[k]["e"], words[k + 1]["s"])


def wt(text, n=0, after=0.0):
    q = text.strip(".,?!").lower()
    hits = [w["s"] for w in words if w["w"].strip(".,?!").lower() == q and w["s"] >= after - 0.1]
    return hits[n]


# caption groups: one line (<= 22 chars), never across a segment whose caption height differs
groups, cur = [], []
for k, w in enumerate(words):
    cur.append(w)
    nxt = words[k + 1] if k + 1 < len(words) else None
    ln = sum(len(x["w"]) + 1 for x in cur)
    if (not nxt or CAPB[nxt["seg"]] != CAPB[w["seg"]] and nxt["seg"] != w["seg"] and abs(CAPB[nxt["seg"]] - CAPB[w["seg"]]) > 30
            or w["w"][-1] in ".,?!" or nxt["s"] - w["e"] >= 0.3 or ln + len(nxt["w"]) > 22 or len(cur) >= 4):
        groups.append(cur); cur = []
G = []
for k, g in enumerate(groups):
    st = r(max(0.0, g[0]["s"] - 0.05))
    nxt = groups[k + 1][0]["s"] - 0.05 if k + 1 < len(groups) else BODY
    en = r(min(nxt, max(g[-1]["e"] + 0.3, st + 0.6), BODY))
    G.append({"start": st, "end": en, "words": g, "bottom": min(CAPB[x["seg"]] for x in g)})

# ------------------------------------------------------------------ look
ROOT_CSS = "--navy: #0B1E3F; --blue: #2F6BFF; --red: #FF3B3B; --mint: #10C98F; --paper: #F4F7FC; --mute: #7D8BA6;"
FONT_FACE = ("@font-face { font-family: 'Bricolage'; src: url('assets/fonts/BricolageGrotesque-800.woff2') format('woff2'); font-weight: 800; font-display: block; }"
             " @font-face { font-family: 'InterV'; src: url('assets/fonts/Inter-800.woff2') format('woff2'); font-weight: 100 900; font-display: block; }")


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'InterV', sans-serif; color: var(--navy); }}
    .disp {{ font-family: 'Bricolage', sans-serif; font-weight: 800; letter-spacing: -0.02em; line-height: 0.95; }}
    .card {{ background: #fff; border-radius: 26px; box-shadow: 0 14px 36px rgba(11,30,63,0.28); }}
    .tag {{ display: inline-block; padding: 6px 16px; border-radius: 999px; font-weight: 800; font-size: 28px; letter-spacing: 0.08em; text-transform: uppercase; }}
    .chip {{ position: absolute; display: flex; align-items: center; gap: 12px; padding: 12px 20px; border-radius: 20px; background: #fff;
             font-weight: 900; font-size: 30px; line-height: 1.05; text-transform: uppercase; box-shadow: 0 10px 26px rgba(11,30,63,0.3); }}
    .ic {{ flex: 0 0 auto; width: 40px; height: 40px; }}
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


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)


SC = []


def add(name, a, b, css, body, js):
    SC.append((name, r(a), r(b - a)))
    write(os.path.join(PROJ, "compositions", f"{name}.html"), scene(name, r(b - a), css, body, js))


# small SVG icons (stroke style)
ICON = {
    "q": '<svg class="ic" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="#FF3B3B"/><path d="M14 15a6 6 0 1 1 8 5.6c-1.3.6-2 1.4-2 2.8V25" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/><circle cx="20" cy="31" r="2.4" fill="#fff"/></svg>',
    "warn": '<svg class="ic" viewBox="0 0 40 40"><path d="M20 3 L38 35 H2 Z" fill="#FF3B3B" stroke="#FF3B3B" stroke-width="3" stroke-linejoin="round"/><path d="M20 14 V24" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/><circle cx="20" cy="30" r="2.6" fill="#fff"/></svg>',
    "ok": '<svg class="ic" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="#10C98F"/><path d="M11 20.5 L17.5 27 L29.5 13.5" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "x": '<svg class="ic" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="#FF3B3B"/><path d="M13 13 L27 27 M27 13 L13 27" stroke="#fff" stroke-width="4.5" stroke-linecap="round"/></svg>',
    "dr": '<svg class="ic" viewBox="0 0 40 40"><rect x="2" y="2" width="36" height="36" rx="10" fill="#FF3B3B"/><path d="M20 10 V30 M10 20 H30" stroke="#fff" stroke-width="6" stroke-linecap="round"/></svg>',
    "pin": '<svg class="ic" viewBox="0 0 40 40"><path d="M20 38 C20 38 7 24 7 15 a13 13 0 0 1 26 0 C33 24 20 38 20 38Z" fill="#2F6BFF"/><circle cx="20" cy="15" r="5" fill="#fff"/></svg>',
}

# ================================================================== A HOOK (seg 0-6): SLIP DISK -> OPERASI? -> BOLEH JALAN? / PERNAH TERFIKIR?
a, b = 0, STARTS[7]
t_sd, t_op, t_jl, t_ada = wt("disk?") - a, wt("operation") - a, wt("berjalan") - a, wt("Ada") - a
add("hook", a, b, """
    #k-tag { position: absolute; left: 132px; top: 300px; background: var(--red); color: #fff; }
    .k-chip { position: absolute; top: 356px; height: 112px; padding: 0 26px; display: flex; align-items: center; border-radius: 24px; font-size: 64px; white-space: nowrap; }
    #k1 { left: 132px; background: #fff; color: var(--navy); box-shadow: 0 14px 36px rgba(11,30,63,0.3); }
    #k2 { left: 520px; background: var(--red); color: #fff; box-shadow: 0 14px 36px rgba(255,59,59,0.45); }
    .k-ar { position: absolute; top: 386px; width: 60px; height: 52px; }
    #ka1 { left: 448px; }
    #k3 { position: absolute; left: 132px; top: 498px; padding: 16px 24px; display: flex; align-items: center; gap: 14px; border-radius: 22px; background: var(--navy); color: #fff;
          font-size: 50px; white-space: nowrap; box-shadow: 0 14px 36px rgba(11,30,63,0.35); }
    #k3 .ic { width: 52px; height: 52px; }
    #ecg { position: absolute; left: 132px; top: 620px; width: 760px; height: 60px; }
    #k-q { position: absolute; left: 132px; top: 312px; width: 780px; padding: 22px 30px 26px; opacity: 0; }
    #k-q .tag { background: var(--blue); color: #fff; font-size: 28px; }
    #k-q .disp { margin-top: 12px; font-size: 92px; color: var(--navy); }
    #k-q .disp b { color: var(--red); font-weight: 800; }
""", f"""
    <div id="k-tag" class="tag">Doktor kata...</div>
    <div id="k1" class="k-chip disp">Slip disk</div>
    <svg id="ka1" class="k-ar" viewBox="0 0 60 52"><path d="M4 26 H48 M30 8 L52 26 L30 44" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <div id="k2" class="k-chip disp">Operasi?</div>
    <div id="k3" class="disp">{ICON["q"]}Boleh jalan lagi?</div>
    <svg id="ecg" viewBox="0 0 760 60"><path id="ecg-p" d="M0 30 H250 L272 30 L286 6 L302 56 L318 16 L330 30 H760" fill="none" stroke="#FF3B3B" stroke-width="6"
      stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="900" stroke-dashoffset="900"/></svg>
    <div id="k-q" class="card"><span class="tag">Jujur...</span><div class="disp">Pernah <b>panik</b><br>macam ni?</div></div>
""", f"""
    tl.fromTo("#k-tag", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, 0.05);
    tl.fromTo("#k1", {{ opacity: 0, scale: 1.6, rotation: -6 }}, {{ opacity: 1, scale: 1, rotation: -2, duration: 0.3, ease: "back.out(2.4)" }}, {r(t_sd - 0.08)});
    tl.to("#k1", {{ scale: 1.08, duration: 0.1, yoyo: true, repeat: 1 }}, {r(wt("disk?", 1) - a)});
    tl.fromTo("#ka1", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.2 }}, {r(t_op - 0.3)});
    tl.fromTo("#k2", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(3)" }}, {r(t_op - 0.06)});
    tl.to("#k2", {{ x: 7, duration: 0.045, yoyo: true, repeat: 9, ease: "none" }}, {r(t_op + 0.25)});
    tl.fromTo("#k3", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, {r(t_jl - 0.1)});
    tl.to("#ecg-p", {{ strokeDashoffset: 0, duration: 1.2, ease: "none" }}, {r(t_jl + 0.2)});
    tl.to(["#k-tag", "#k1", "#ka1", "#k2", "#k3", "#ecg"], {{ opacity: 0, y: -24, duration: 0.2, stagger: 0.03, ease: "power2.in" }}, {r(t_ada - 0.3)});
    tl.fromTo("#k-q", {{ opacity: 0, y: -40, scale: 0.92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.8)" }}, {r(t_ada - 0.05)});
    tl.to("#k-q", {{ opacity: 0, y: -20, duration: 0.18 }}, {r(b - a - 0.18)});
""")
T_SD, T_SD2, T_OP, T_JL, T_ADA = wt("disk?"), wt("disk?", 1), wt("operation"), wt("berjalan"), wt("Ada")

# ================================================================== B JANGAN PANIK (seg 7)
a, b = STARTS[7], STARTS[8]
t_tg = [wt("Tunggu,") - a, wt("tunggu,") - a if False else wt("tunggu", 1) - a, wt("tunggu", 2) - a]
add("panik", a, b, """
    #p-c { position: absolute; left: 132px; top: 300px; width: 780px; height: 300px; padding: 26px 34px; background: var(--mint); border-radius: 28px;
           box-shadow: 0 16px 40px rgba(16,201,143,0.45); color: #fff; }
    #p-c .disp { font-size: 112px; }
    #p-ic { position: absolute; right: 34px; top: 34px; width: 88px; height: 88px; }
    .p-dot { position: absolute; top: 250px; width: 30px; height: 30px; border-radius: 50%; background: #fff; opacity: 0; }
    #pd0 { left: 40px; } #pd1 { left: 86px; } #pd2 { left: 132px; }
    #p-t { position: absolute; left: 186px; top: 242px; font-size: 40px; font-weight: 900; letter-spacing: 0.1em; opacity: 0; }
""", """
    <div id="p-c"><div class="disp">Jangan<br>panik.</div>
      <svg id="p-ic" viewBox="0 0 88 88"><circle cx="44" cy="44" r="40" fill="#fff"/><rect x="29" y="25" width="10" height="38" rx="4" fill="#10C98F"/><rect x="49" y="25" width="10" height="38" rx="4" fill="#10C98F"/></svg>
      <div id="pd0" class="p-dot"></div><div id="pd1" class="p-dot"></div><div id="pd2" class="p-dot"></div><div id="p-t">TUNGGU</div></div>
""", "\n".join([
    f'    tl.fromTo("#p-c", {{ opacity: 0, scale: 0.85, y: -30 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(1.8)" }}, 0.02);',
    f'    tl.fromTo("#p-ic", {{ rotation: -90, scale: 0.3 }}, {{ rotation: 0, scale: 1, duration: 0.4, ease: "back.out(2)" }}, 0.2);',
    f'    tl.to("#p-c .disp", {{ opacity: 0, duration: 0.01 }}, 0);', f'    tl.to("#p-c .disp", {{ opacity: 1, duration: 0.2 }}, 0.1);'] +
    [f'    tl.fromTo("#pd{k}", {{ opacity: 0, scale: 0.2 }}, {{ opacity: 1, scale: 1, duration: 0.15, ease: "back.out(3)" }}, {r(x)});' for k, x in enumerate(t_tg)] +
    [f'    tl.fromTo("#p-t", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {r(t_tg[0])});',
     f'    tl.to("#p-c", {{ opacity: 0, y: -24, duration: 0.18, ease: "power2.in" }}, {r(b - a - 0.18)});']))
T_JP, T_TG = wt("Jangan"), [x + STARTS[7] for x in t_tg]

# ================================================================== C 17 TAHUN ring gauge (seg 8)
a, b = STARTS[8], STARTS[9]
t_17, t_fz = wt("17") - a, wt("fisioterapi,") - a
add("cred", a, b, """
    #c-card { position: absolute; left: 132px; top: 300px; width: 780px; height: 300px; }
    #c-ring { position: absolute; left: 30px; top: 30px; width: 240px; height: 240px; }
    #c-num { position: absolute; left: 30px; top: 92px; width: 240px; text-align: center; font-size: 104px; color: var(--navy); }
    #c-yr { position: absolute; left: 30px; top: 190px; width: 240px; text-align: center; font-size: 28px; font-weight: 900; letter-spacing: 0.14em; color: var(--mute); }
    #c-tx { position: absolute; left: 300px; top: 48px; width: 450px; }
    #c-tx .tag { background: var(--paper); color: var(--blue); }
    #c-tx .disp { margin-top: 14px; font-size: 60px; color: var(--navy); }
    #c-tx p { margin-top: 14px; font-size: 32px; font-weight: 800; color: var(--blue); }
""", """
    <div id="c-card" class="card">
      <svg id="c-ring" viewBox="0 0 240 240"><circle cx="120" cy="120" r="104" fill="none" stroke="#E6ECF6" stroke-width="22"/>
        <circle id="c-arc" cx="120" cy="120" r="104" fill="none" stroke="#2F6BFF" stroke-width="22" stroke-linecap="round" stroke-dasharray="653.5" stroke-dashoffset="653.5"
          transform="rotate(-90 120 120)"/></svg>
      <div id="c-num" class="disp">17</div><div id="c-yr">TAHUN</div>
      <div id="c-tx"><span class="tag">Pengalaman</span><div class="disp">Yamuna<br>Ganesan</div><p>Fisioterapis</p></div>
    </div>
""", f"""
    tl.fromTo("#c-card", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, 0.02);
    tl.fromTo("#c-arc", {{ strokeDashoffset: 653.5 }}, {{ strokeDashoffset: 0, duration: 0.9, ease: "power2.out" }}, {r(t_17 - 0.5)});
    tl.fromTo("#c-num", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, {r(t_17 - 0.05)});
    tl.fromTo("#c-tx", {{ opacity: 0, x: 30 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, 0.25);
    tl.fromTo("#c-tx p", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {r(t_fz - 0.1)});
    tl.to("#c-card", {{ opacity: 0, y: -24, duration: 0.2, ease: "power2.in" }}, {r(b - a - 0.2)});
""")
T_17 = wt("17")

# ================================================================== D RAMAI PESAKIT SLIP DISK TANPA OPERASI (seg 9-11) over a B-roll card
a, b = STARTS[9], STARTS[12]
t_rawat, t_ramai, t_tanpa, t_ops = wt("rawat") - a, wt("ramai") - a, wt("tanpa") - a, wt("operasi") - a
add("rawat", a, b, """
    #r-card { position: absolute; left: 132px; top: 292px; width: 780px; height: 336px; overflow: hidden; border-radius: 28px; box-shadow: 0 16px 40px rgba(11,30,63,0.35); }
    #r-card video { position: absolute; left: 0; top: -52px; width: 780px; height: 439px; object-fit: cover; }
    #r-lab { position: absolute; left: 20px; top: 20px; background: rgba(11,30,63,0.85); color: #fff; }
    #r-st { position: absolute; left: 20px; bottom: 22px; display: flex; align-items: center; gap: 14px; padding: 14px 22px; border-radius: 20px; background: #fff;
            font-size: 50px; white-space: nowrap; opacity: 0; }
    #r-st .ic { width: 52px; height: 52px; }
    #r-st s { text-decoration-thickness: 6px; text-decoration-color: var(--red); }
""", f"""
    <div id="r-card"><video id="r-v" class="clip" src="assets/footage/WA0008.mp4" data-start="0" data-duration="{r(b - a)}" data-media-start="0.2" muted playsinline></video>
      <span id="r-lab" class="tag">Ramai pesakit slip disk</span>
      <div id="r-st" class="disp">{ICON["ok"]}Pulih tanpa operasi</div></div>
""", f"""
    tl.fromTo("#r-card", {{ opacity: 0, scale: 0.9, y: -30 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(1.6)" }}, {r(max(0.02, t_rawat - 0.3))});
    tl.fromTo("#r-lab", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {r(t_ramai - 0.05)});
    tl.fromTo("#r-st", {{ opacity: 0, y: 30, scale: 0.8 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2.4)" }}, {r(t_tanpa - 0.05)});
    tl.to("#r-st", {{ scale: 1.06, duration: 0.12, yoyo: true, repeat: 1 }}, {r(t_ops)});
    tl.to("#r-card", {{ opacity: 0, y: -24, duration: 0.2, ease: "power2.in" }}, {r(b - a - 0.2)});
""")
T_RAWAT, T_TANPA, T_OPS = wt("rawat"), wt("tanpa"), wt("operasi")

# ================================================================== E BALANCE: OPERASI vs FISIO + SENAMAN (seg 12-13), F BACK TO DAILY LIFE (seg 14)
a, b = STARTS[12], STARTS[15]
t_trt, t_tidak, t_ops2 = wt("treatment") - a, wt("tidak") - a, wt("operasi.", after=STARTS[13]) - a
t_def, t_daily, t_wo = wt("definitely") - a, wt("daily") - a, wt("without") - a
add("balance", a, b, """
    #b-wrap { position: absolute; left: 132px; top: 292px; width: 780px; height: 390px; }
    #b-beam { position: absolute; left: 60px; top: 150px; width: 660px; height: 14px; border-radius: 7px; background: var(--navy); transform-origin: 50% 50%; }
    #b-piv { position: absolute; left: 360px; top: 162px; width: 60px; height: 70px; }
    .b-pan { position: absolute; top: 40px; width: 300px; height: 112px; display: flex; align-items: center; justify-content: center; gap: 12px; border-radius: 22px;
             font-size: 46px; white-space: nowrap; box-shadow: 0 12px 30px rgba(11,30,63,0.3); }
    #b-l { left: 10px; background: #fff; color: var(--red); }
    #b-r { left: 460px; width: 290px; background: var(--blue); color: #fff; font-size: 38px; }
    #b-strike { position: absolute; left: 30px; top: 92px; width: 260px; height: 10px; border-radius: 5px; background: var(--red); transform-origin: 0 50%; }
    #b-hd { position: absolute; left: 0; top: 260px; width: 780px; text-align: center; }
    #b-hd .tag { background: var(--navy); color: #fff; font-size: 30px; }
    #f-card { position: absolute; left: 132px; top: 300px; width: 780px; padding: 24px 30px 28px; opacity: 0; }
    #f-card .tag { background: var(--paper); color: #067A56; }
    #f-card .disp { margin-top: 12px; font-size: 70px; color: var(--navy); }
    #f-card .disp b { color: var(--blue); font-weight: 800; }
    .f-ic { position: absolute; top: 546px; width: 170px; height: 128px; border-radius: 24px; background: #fff; box-shadow: 0 12px 30px rgba(11,30,63,0.28); opacity: 0;
            display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; font-size: 30px; font-weight: 900; letter-spacing: 0.04em; }
    .f-ic svg { width: 56px; height: 56px; }
    #f0 { left: 132px; } #f1 { left: 335px; } #f2 { left: 538px; } #f3 { left: 741px; }
""", f"""
    <div id="b-wrap">
      <div id="b-beam"></div>
      <svg id="b-piv" viewBox="0 0 60 70"><path d="M30 0 L58 70 H2 Z" fill="#0B1E3F"/></svg>
      <div id="b-l" class="b-pan disp">{ICON["x"]}Operasi</div><div id="b-strike"></div>
      <div id="b-r" class="b-pan disp">Fisio + senaman</div>
      <div id="b-hd"><span class="tag">Kebanyakan kes: tak perlu operasi</span></div>
    </div>
    <div id="f-card" class="card"><span class="tag">Dengan rawatan yang betul</span><div class="disp">Balik ke <b>aktiviti<br>harian</b> ✓</div></div>
    <div id="f0" class="f-ic"><svg viewBox="0 0 64 64"><circle cx="34" cy="9" r="6" fill="#2F6BFF"/><path d="M33 18 L27 36 L36 44 L34 60 M27 36 L18 58 M31 24 L44 30 M30 24 L18 30" fill="none" stroke="#2F6BFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>JALAN</div>
    <div id="f1" class="f-ic"><svg viewBox="0 0 64 64"><rect x="8" y="22" width="48" height="32" rx="6" fill="none" stroke="#2F6BFF" stroke-width="6"/><path d="M24 22 V14 H40 V22" fill="none" stroke="#2F6BFF" stroke-width="6" stroke-linejoin="round"/></svg>KERJA</div>
    <div id="f2" class="f-ic"><svg viewBox="0 0 64 64"><path d="M14 34 L24 24 L34 34 L50 18" fill="none" stroke="#2F6BFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M40 18 H50 V28" fill="none" stroke="#2F6BFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M10 52 H54" stroke="#2F6BFF" stroke-width="6" stroke-linecap="round"/></svg>SUKAN</div>
    <div id="f3" class="f-ic"><svg viewBox="0 0 64 64"><path d="M8 44 V24 M8 36 H56 V44 M56 36 V30 a6 6 0 0 0 -6 -6 H28 V36" fill="none" stroke="#2F6BFF" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="18" cy="28" r="5" fill="#2F6BFF"/></svg>TIDUR</div>
""", "\n".join([
    f'    tl.fromTo("#b-wrap", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, 0.02);',
    f'    tl.fromTo(["#b-l", "#b-r"], {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, stagger: 0.12, ease: "back.out(2)" }}, 0.15);',
    f'    tl.to("#b-beam", {{ rotation: 9, duration: 0.6, ease: "elastic.out(1, 0.5)" }}, {r(t_trt)});',
    f'    tl.to("#b-l", {{ y: -38, duration: 0.6, ease: "elastic.out(1, 0.5)" }}, {r(t_trt)});',
    f'    tl.to("#b-r", {{ y: 38, duration: 0.6, ease: "elastic.out(1, 0.5)" }}, {r(t_trt)});',
    f'    tl.fromTo("#b-strike", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.25, ease: "power2.out" }}, {r(t_tidak)});',
    f'    tl.set("#b-strike", {{ y: -38 }}, {r(t_tidak - 0.01)});',
    f'    tl.fromTo("#b-hd", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {r(t_tidak - 0.1)});',
    f'    tl.to("#b-wrap", {{ opacity: 0, y: -30, duration: 0.2, ease: "power2.in" }}, {r(t_def - 0.45)});',
    f'    tl.fromTo("#f-card", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.6)" }}, {r(t_def - 0.25)});'] +
    [f'    tl.fromTo("#f{k}", {{ opacity: 0, y: 30, scale: 0.7 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(2.4)" }}, {r(t_daily + 0.15 * k)});' for k in range(4)] +
    [f'    tl.to(["#f-card", ".f-ic"], {{ opacity: 0, y: -24, duration: 0.2, ease: "power2.in" }}, {r(b - a - 0.2)});']))
T_TRT, T_TIDAK, T_DEF, T_DAILY = wt("treatment"), wt("tidak"), wt("definitely"), wt("daily")

# ================================================================== G RED FLAGS (seg 15-18): TANDA BAHAYA + rail chips + JUMPA DOKTOR
a, b = STARTS[15], STARTS[19]
t_let, t_lem, t_ken, t_brk, t_doc = wt("let's") - a, wt("lemah") - a, wt("kencing,") - a, wt("berak.") - a, wt("doctor.") - a
t_then = wt("Then,") - a
RX = 694
add("bahaya", a, b, f"""
    #g-glow {{ position: absolute; left: 0; top: 0; width: 1080px; height: 640px; opacity: 0;
              background: radial-gradient(ellipse 70% 80% at 48% 18%, rgba(255,59,59,0.55), rgba(255,59,59,0) 70%); }}
    #g-hd {{ position: absolute; left: 132px; top: 300px; display: flex; align-items: center; gap: 16px; padding: 16px 26px; border-radius: 24px; background: var(--red);
            color: #fff; font-size: 74px; white-space: nowrap; box-shadow: 0 16px 40px rgba(255,59,59,0.5); }}
    #g-hd .ic {{ width: 70px; height: 70px; }}
    #g-sub {{ position: absolute; left: 132px; top: 430px; padding: 10px 20px; border-radius: 16px; background: #fff; font-size: 34px; font-weight: 900; white-space: nowrap; }}
    .g-ch {{ top: 512px; width: 255px; padding: 12px 16px; color: var(--red); font-size: 30px; text-transform: none; opacity: 0; }}
    .g-ch .ic {{ width: 36px; height: 36px; }}
    #g0 {{ left: 132px; }} #g1 {{ left: 397px; }} #g2 {{ left: 662px; }}
    #g-dr {{ position: absolute; left: 132px; top: 300px; display: flex; align-items: center; gap: 18px; padding: 18px 28px; border-radius: 26px; background: #fff;
            color: var(--navy); font-size: 80px; white-space: nowrap; opacity: 0; box-shadow: 0 16px 40px rgba(11,30,63,0.35); }}
    #g-dr .ic {{ width: 80px; height: 80px; }}
    #g-dr2 {{ position: absolute; left: 132px; top: 440px; padding: 10px 20px; border-radius: 16px; background: var(--red); color: #fff; font-size: 32px; font-weight: 900;
             letter-spacing: 0.06em; white-space: nowrap; opacity: 0; }}
""", f"""
    <div id="g-glow"></div>
    <div id="g-hd" class="disp">{ICON["warn"].replace('fill="#FF3B3B" stroke="#FF3B3B"', 'fill="#fff" stroke="#fff"').replace('stroke="#fff" stroke-width="4.5"', 'stroke="#FF3B3B" stroke-width="4.5"').replace('r="2.6" fill="#fff"', 'r="2.6" fill="#FF3B3B"')}Tanda bahaya</div>
    <div id="g-sub">Kalau ada simptom ni:</div>
    <div id="g0" class="chip g-ch">{ICON["warn"]}<span>Kaki lemah<br>sangat</span></div>
    <div id="g1" class="chip g-ch">{ICON["warn"]}<span>Tak boleh<br>kencing</span></div>
    <div id="g2" class="chip g-ch">{ICON["warn"]}<span>Tak boleh<br>berak</span></div>
    <div id="g-dr" class="disp">{ICON["dr"]}Jumpa doktor</div>
    <div id="g-dr2">SEGERA, JANGAN TUNGGU</div>
""", f"""
    tl.fromTo("#g-glow", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {r(t_let - 0.1)});
    tl.to("#g-glow", {{ opacity: 0.55, duration: 0.5, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {r(t_let + 0.3)});
    tl.fromTo("#g-hd", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power4.out" }}, {r(t_let - 0.05)});
    tl.fromTo("#g-sub", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {r(t_let + 0.3)});
    tl.fromTo("#g0", {{ opacity: 0, y: 30, scale: 0.8 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(2)" }}, {r(t_lem - 0.05)});
    tl.fromTo("#g1", {{ opacity: 0, y: 30, scale: 0.8 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(2)" }}, {r(t_ken - 0.05)});
    tl.fromTo("#g2", {{ opacity: 0, y: 30, scale: 0.8 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(2)" }}, {r(t_brk - 0.05)});
    tl.to(["#g-hd", "#g-sub"], {{ opacity: 0, y: -20, duration: 0.18 }}, {r(t_then - 0.1)});
    tl.fromTo("#g-dr", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }}, {r(t_then + 0.25)});
    tl.fromTo("#g-dr2", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {r(t_then + 0.6)});
    tl.to(["#g-glow", "#g-dr", "#g-dr2", ".g-ch"], {{ opacity: 0, duration: 0.2 }}, {r(b - a - 0.2)});
""")
T_LET, T_LEM, T_KEN, T_BRK, T_THEN = wt("let's"), wt("lemah"), wt("kencing,"), wt("berak."), wt("Then,")

# ================================================================== H BILA PERLU FISIO (seg 19-22): daily activity disturbed + rail chips
a, b = STARTS[19], STARTS[23]
t_tapi, t_dist = wt("Tapi,") - a, wt("disturb") - a
t_s = [wt("Susah") - a, wt("susah") - a if False else wt("susah", 1) - a, wt("kebas") - a, wt("sakit", after=STARTS[22]) - a]
add("fisio", a, b, f"""
    #h-card {{ position: absolute; left: 132px; top: 300px; width: 780px; padding: 22px 30px 26px; }}
    #h-card .tag {{ background: var(--paper); color: var(--blue); }}
    #h-card .disp {{ margin-top: 10px; font-size: 64px; color: var(--navy); }}
    #h-card .disp b {{ color: var(--blue); font-weight: 800; }}
    .h-ch {{ right: 222px; color: var(--navy); font-size: 30px; text-transform: none; opacity: 0; }}
    .h-ch .ic {{ width: 34px; height: 34px; }}
    #h0 {{ top: 790px; }} #h1 {{ top: 884px; }} #h2 {{ top: 978px; }} #h3 {{ top: 1072px; }}
    #h-go {{ position: absolute; left: 132px; top: 300px; display: flex; align-items: center; gap: 16px; padding: 18px 28px; border-radius: 26px; background: var(--blue);
            color: #fff; font-size: 72px; white-space: nowrap; opacity: 0; box-shadow: 0 16px 40px rgba(47,107,255,0.45); }}
""", f"""
    <div id="h-card" class="card"><span class="tag">Tapi kalau rasa okey...</span><div class="disp">Cuma <b>aktiviti harian</b><br>terganggu?</div></div>
    <div id="h0" class="chip h-ch">{ICON["ok"].replace("#10C98F", "#2F6BFF")}<span>Susah kerja</span></div>
    <div id="h1" class="chip h-ch">{ICON["ok"].replace("#10C98F", "#2F6BFF")}<span>Susah jalan</span></div>
    <div id="h2" class="chip h-ch">{ICON["ok"].replace("#10C98F", "#2F6BFF")}<span>Rasa kebas</span></div>
    <div id="h3" class="chip h-ch">{ICON["ok"].replace("#10C98F", "#2F6BFF")}<span>Sakit turun<br>ke kaki</span></div>
""", "\n".join([
    f'    tl.fromTo("#h-card", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.6)" }}, {r(max(0.02, t_tapi - 0.1))});',
    f'    tl.fromTo("#h-card .disp b", {{ color: "#0B1E3F" }}, {{ color: "#2F6BFF", duration: 0.2 }}, {r(t_dist)});'] +
    [f'    tl.fromTo("#h{k}", {{ opacity: 0, x: 60 }}, {{ opacity: 1, x: 0, duration: 0.28, ease: "back.out(2)" }}, {r(x - 0.05)});' for k, x in enumerate(t_s)] +
    [f'    tl.to(["#h-card", ".h-ch"], {{ opacity: 0, y: -20, duration: 0.2, ease: "power2.in" }}, {r(b - a - 0.2)});']))
T_TAPI, T_S = wt("Tapi,"), [x + STARTS[19] for x in t_s]

# ================================================================== I CTA (seg 23-27): BOLEH RECOVER DGN RAWATAN? / NAK TAHU? PERLU DATANG / URBAN
# ("Perlukah pembedahan atau" was cut on the client's request: misspoken, preview v1 45-47 s)
a, b = STARTS[23], BODY
t_trt2, t_rec, t_nak, t_dtg, t_kami = (wt("treatment", after=STARTS[23]) - a, wt("recover?") - a, wt("Nak", after=STARTS[23]) - a,
                                       wt("datang.") - a, wt("Kami") - a)
add("cta", a, b, """
    #i-q { position: absolute; left: 132px; top: 300px; width: 780px; padding: 22px 30px 26px; }
    #i-q .tag { background: var(--paper); color: var(--blue); }
    #i-q .disp { margin-top: 12px; font-size: 68px; color: var(--navy); }
    #i-q .disp b { font-weight: 800; }
    #i-ok { position: absolute; right: 28px; top: 26px; width: 96px; height: 96px; opacity: 0; }
    #i-go { position: absolute; left: 132px; top: 300px; width: 780px; padding: 22px 30px 26px; opacity: 0; }
    #i-go .disp { font-size: 88px; color: var(--navy); }
    #i-go .disp b { color: var(--blue); font-weight: 800; }
    #i-loc { position: absolute; left: 132px; top: 300px; width: 780px; display: flex; align-items: center; gap: 22px; padding: 22px 26px; opacity: 0; }
    #i-loc img { width: 110px; height: 105px; border-radius: 22px; }
    #i-loc .disp { font-size: 48px; color: var(--navy); }
    #i-loc p { margin-top: 8px; display: flex; align-items: center; gap: 8px; font-size: 28px; font-weight: 800; color: var(--blue); }
    #i-loc p .ic { width: 30px; height: 30px; }
""", f"""
    <div id="i-q" class="card"><span class="tag">Soalan sebenar</span><div class="disp">Boleh <b id="i-t">rawat</b> &amp;<br><b id="i-r">recover?</b></div>
      <svg id="i-ok" viewBox="0 0 40 40"><circle cx="20" cy="20" r="18" fill="#10C98F"/><path d="M11 20.5 L17.5 27 L29.5 13.5" fill="none" stroke="#fff" stroke-width="4.5"
        stroke-linecap="round" stroke-linejoin="round"/></svg></div>
    <div id="i-go" class="card"><div class="disp">Nak tahu?<br><b>Perlu datang.</b></div></div>
    <div id="i-loc" class="card"><img src="assets/logo_urban.png" alt=""><div><div class="disp">Urban Sports &amp;<br>Rehab Centre</div>
      <p>{ICON["pin"]}Taman Mount Austin, JB</p></div></div>
""", f"""
    tl.fromTo("#i-q", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.6)" }}, 0.02);
    tl.fromTo("#i-t", {{ color: "#0B1E3F" }}, {{ color: "#2F6BFF", duration: 0.15 }}, {r(t_trt2 - 0.05)});
    tl.fromTo("#i-r", {{ color: "#0B1E3F" }}, {{ color: "#10C98F", duration: 0.15 }}, {r(t_rec - 0.05)});
    tl.fromTo("#i-ok", {{ opacity: 0, scale: 0.3, rotation: -40 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(3)" }}, {r(t_rec)});
    tl.to("#i-q", {{ opacity: 0, y: -24, duration: 0.2, ease: "power2.in" }}, {r(t_nak - 0.25)});
    tl.fromTo("#i-go", {{ opacity: 0, scale: 0.85 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {r(t_nak - 0.05)});
    tl.fromTo("#i-go b", {{ opacity: 0.15 }}, {{ opacity: 1, duration: 0.15 }}, {r(t_dtg - 0.45)});
    tl.to("#i-go", {{ opacity: 0, y: -24, duration: 0.18 }}, {r(t_kami - 0.22)});
    tl.fromTo("#i-loc", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.8)" }}, {r(t_kami - 0.05)});
""")
T_TRT2, T_REC, T_NAK, T_DTG, T_KAMI = (wt("treatment", after=STARTS[23]), wt("recover?"), wt("Nak", after=STARTS[23]), wt("datang."),
                                       wt("Kami"))

# ================================================================== END: TINDAKAN checklist + round PIP (consult B-roll) + contact
ITEMS = ["Jangan panik dulu", "Fisio + senaman yang betul", "Tanda bahaya? Jumpa doktor", "Buat assessment di Urban"]
T_TICK = [0.75 + 0.42 * k for k in range(len(ITEMS))]
add("endcard", BODY, TOTAL, """
    #e-bg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: linear-gradient(180deg, #0B1E3F 0%, #12306A 100%); }
    #e-h { position: absolute; left: 132px; top: 292px; font-size: 96px; color: #fff; }
    #e-s { position: absolute; left: 136px; top: 398px; font-size: 28px; font-weight: 800; letter-spacing: 0.14em; color: #8FB0FF; }
    .e-it { position: absolute; left: 132px; width: 556px; display: flex; align-items: center; gap: 16px; padding: 14px 18px; border-radius: 18px; background: rgba(255,255,255,0.08);
            font-size: 32px; font-weight: 900; color: rgba(255,255,255,0.55); white-space: nowrap; }
    .e-bx { position: relative; flex: 0 0 auto; width: 40px; height: 40px; border-radius: 10px; border: 4px solid rgba(255,255,255,0.4); }
    .e-ck { position: absolute; left: -4px; top: -4px; width: 40px; height: 40px; opacity: 0; }
    #e-pip { position: absolute; left: 706px; top: 470px; width: 220px; height: 220px; border-radius: 50%; overflow: hidden; border: 6px solid #fff; box-shadow: 0 14px 36px rgba(0,0,0,0.4); }
    #e-pip video { position: absolute; left: -150px; top: -10px; width: 440px; height: 248px; object-fit: cover; }
    #e-brand { position: absolute; left: 132px; top: 830px; display: flex; align-items: center; gap: 18px; }
    #e-brand img { width: 92px; height: 88px; border-radius: 18px; }
    #e-brand span { font-size: 36px; font-weight: 900; line-height: 1.1; color: #fff; }
    #e-wa { position: absolute; left: 132px; top: 960px; width: 780px; height: 104px; border-radius: 26px; background: var(--mint); display: flex; align-items: center;
            justify-content: center; gap: 16px; font-size: 54px; color: #fff; box-shadow: 0 14px 36px rgba(16,201,143,0.45); }
    #e-wa i { font-style: normal; font-family: 'InterV', sans-serif; font-weight: 800; font-size: 28px; letter-spacing: 0.12em; }
    #e-loc { position: absolute; left: 132px; top: 1092px; width: 780px; text-align: center; font-size: 28px; font-weight: 800; letter-spacing: 0.1em; color: #B8C8EE; }
""", f"""
    <div id="e-bg"></div>
    <div id="e-h" class="disp">Tindakan:</div>
    <div id="e-s">SLIP DISK? SIMPAN INI</div>
    {''.join(f'<div id="e-i{k}" class="e-it" style="top: {460 + k * 84}px;"><span id="e-b{k}" class="e-bx"><svg id="e-c{k}" class="e-ck" viewBox="0 0 40 40"><rect width="40" height="40" rx="10" fill="#10C98F"/><path d="M10 21 L17 28 L30 13" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg></span>{it}</div>' for k, it in enumerate(ITEMS))}
    <div id="e-pip"><video id="e-v" class="clip" src="assets/footage/WA0050.mp4" data-start="0" data-duration="{END}" data-media-start="1.0" muted playsinline></video></div>
    <div id="e-brand"><img src="assets/logo_urban.png" alt=""><span>Urban Sports &amp;<br>Rehab Centre</span></div>
    <div id="e-wa" class="disp"><i>WhatsApp</i> 017-800 8083</div>
    <div id="e-loc">TAMAN MOUNT AUSTIN, JOHOR BAHRU</div>
""", "\n".join([
    '    tl.fromTo("#e-bg", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0);',
    '    tl.fromTo("#e-h", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, 0.12);',
    '    tl.fromTo("#e-s", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.3);',
    '    tl.fromTo(".e-it", { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.22, stagger: 0.06 }, 0.3);',
    '    tl.fromTo("#e-pip", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)" }, 0.4);'] +
    [x for k, tk in enumerate(T_TICK) for x in (
        f'    tl.fromTo("#e-c{k}", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "back.out(3)" }}, {r(tk)});',
        f'    tl.to("#e-i{k}", {{ color: "#ffffff", backgroundColor: "rgba(16,201,143,0.22)", duration: 0.15 }}, {r(tk)});')] +
    ['    tl.fromTo("#e-brand", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 1.0);',
     '    tl.fromTo("#e-wa", { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, 1.15);',
     '    tl.fromTo("#e-loc", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 1.3);',
     '    tl.to("#e-wa", { scale: 1.04, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 1.7);']))

# ================================================================== CAPTIONS (white pill, active word blue)
cap_html, cap_js = [], []
for k, g in enumerate(G):
    spans = " ".join(f'<span id="cw{k}_{j}" class="cw">{w["w"]}</span>' for j, w in enumerate(g["words"]))
    cap_html.append(f'    <div id="cg{k}" class="cg" style="bottom: {H - g["bottom"]}px;"><span class="pill">{spans}</span></div>')
    cap_js.append(f'tl.fromTo("#cg{k}", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.1, ease: "power2.out" }}, {g["start"]});')
    for j, w in enumerate(g["words"]):
        cap_js.append(f'tl.set("#cw{k}_{j}", {{ color: "#2F6BFF" }}, {w["s"]});')
        cap_js.append(f'tl.set("#cw{k}_{j}", {{ color: "#0B1E3F" }}, {r(max(w["e"], w["s"] + 0.16))});')
    cap_js.append(f'tl.to("#cg{k}", {{ opacity: 0, duration: 0.08 }}, {r(g["end"] - 0.08)});')
    cap_js.append(f'tl.set("#cg{k}", {{ opacity: 0, visibility: "hidden" }}, {g["end"]});')
write(os.path.join(PROJ, "compositions", "captions.html"), scene("captions", BODY, """
    .cg { position: absolute; left: 108px; width: 820px; text-align: center; opacity: 0; white-space: nowrap; }
    .pill { display: inline-block; padding: 8px 22px 10px; border-radius: 999px; background: rgba(255,255,255,0.95); box-shadow: 0 8px 22px rgba(11,30,63,0.3); }
    .cw { display: inline-block; margin: 0 0.08em; font-size: 46px; font-weight: 900; color: #0B1E3F; }
""", "\n".join(cap_html), "\n".join("    " + j for j in cap_js)))

# ================================================================== SFX (Sonniss GDC bundle picks, levelled)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = ([("glitch", 0.05, 0.16), ("impact", T_SD - 0.08, 0.42), ("pop", T_SD2, 0.30), ("swipe", T_OP - 0.3, 0.30), ("punch", T_OP - 0.06, 0.40),
         ("bubble", T_JL - 0.1, 0.30), ("tick", T_JL + 0.3, 0.22), ("tick", T_JL + 0.7, 0.22), ("whoosh_c", T_ADA - 0.3, 0.30), ("pop", T_ADA - 0.05, 0.30),
         ("whoosh_a", STARTS[7], 0.32), ("kalimba", T_JP + 0.2, 0.34)] + [("tick", x, 0.26) for x in T_TG] +
        [("whoosh_c", STARTS[8], 0.30), ("riser_b", T_17 - 0.5 - 2.7, 0.18), ("ping", T_17 - 0.05, 0.30),
         ("whoosh_a", T_RAWAT - 0.3, 0.30), ("notif", T_TANPA - 0.05, 0.36), ("click", T_OPS, 0.30),
         ("whoosh_c", STARTS[12], 0.30), ("swipe", STARTS[12] + 0.15, 0.24), ("boom", T_TRT, 0.30), ("punch", T_TIDAK, 0.32),
         ("whoosh_b", T_DEF - 0.25, 0.26)] + [("pop", T_DAILY + 0.15 * k, 0.28) for k in range(4)] +
        [("glitch", T_LET - 0.1, 0.16), ("impact", T_LET - 0.05, 0.40), ("warn", T_LEM - 0.05, 0.26), ("warn", T_KEN - 0.05, 0.26), ("warn", T_BRK - 0.05, 0.26),
         ("punch", T_THEN + 0.25, 0.38),
         ("whoosh_a", T_TAPI - 0.1, 0.30)] + [("click_b", x - 0.05, 0.36) for x in T_S] +
        [("whoosh_c", STARTS[23], 0.30), ("click_b", T_TRT2 - 0.05, 0.30), ("ping", T_REC, 0.30), ("pop", T_NAK - 0.05, 0.32), ("kalimba", T_DTG - 0.45, 0.32),
         ("whoosh_a", T_KAMI - 0.1, 0.30), ("granted", T_KAMI + 0.2, 0.18),
         ("whoosh_b", BODY - 0.25, 0.30)] + [("click", BODY + tk, 0.36) for tk in T_TICK] + [("notif", BODY + 1.15, 0.30)])
sfx_tags, lanes_end = [], []
for n, (f, t_pic, vol) in enumerate(CUES):
    start = r(max(0.0, t_pic + 1 / FPS - info[f]["peak"]))
    dur = r(min(info[f]["dur"], TOTAL - start))
    lane = next((i for i, e in enumerate(lanes_end) if e <= start), None)
    if lane is None:
        lanes_end.append(0); lane = len(lanes_end) - 1
    lanes_end[lane] = start + dur
    sfx_tags.append(f'      <audio id="sfx{n:02d}" class="clip" src="assets/sfx/{f}.wav" data-start="{start}" data-duration="{dur}" data-volume="{vol}" '
                    f'data-track-index="{20 + lane}" data-audio-group="sfx"></audio>')

# ================================================================== ROOT: talking clips (voice); zoom alternates at each original EDL line
vids, js = [], []
line_of = []
lid = -1
for i, s in enumerate(edl):
    if i == 0 or s["note"] != edl[i - 1]["note"]:
        lid += 1
    line_of.append(lid)
for i, (clip, m0, d) in enumerate(SEGS):
    x0, y0, x1, _ = HEADS[i]
    ox, oy = (x0 + x1) // 2, y0
    z = 1.0 if line_of[i] % 2 == 0 else 1.07
    if i == 0:
        z = 1.12                                         # hook punch-in
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{clip}.mp4" data-start="{STARTS[i]}" data-duration="{d}" data-media-start="{m0}"
               data-track-index="0" data-has-audio="true" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#w{i}", {{ scale: {z} }}, {{ scale: {r(z * 1.02)}, duration: {d}, ease: "none" }}, {STARTS[i]});')
js.append(f'tl.to("#w3", {{ x: 9, duration: 0.045, yoyo: true, repeat: 7, ease: "none" }}, {r(T_OP + 0.05)});')   # panic shake on "operation"

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.15}, {"t": round(BODY - 0.1, 2), "v": 0.15}, {"t": round(BODY + 0.4, 2), "v": 0.8},
    {"t": round(TOTAL - 1.0, 2), "v": 0.8}, {"t": round(TOTAL - 0.05, 2), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{5 if n == "endcard" else 4}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {8 if n == "endcard" else 5};"></div>'
         for n, s, d in SC]
OVER = "" if CLEAN else f"""      <div id="scrim"></div>
      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{BODY}"
           data-track-index="6" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index: 6;"></div>
      <audio id="music" class="clip" src="assets/music/wallpaper.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
             data-volume="1" data-track-index="10" data-audio-group="music" data-fade-in="0.3"
             data-automation="{json.dumps(mus_auto).replace('"', '&quot;')}"></audio>
{chr(10).join(sfx_tags)}"""
if PREVIEW and not CLEAN:
    OVER += f'\n      <div id="wm" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="7" data-layout-ignore>PREVIEW</div>'

index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      {FONT_FACE}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0B1E3F; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #scrim {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 3; pointer-events: none;
               background: linear-gradient(180deg, rgba(11,30,63,0.55) 0%, rgba(11,30,63,0.3) 20%, rgba(11,30,63,0.0) 33%); }}
      #logo {{ position: absolute; left: 119px; top: 234px; width: 56px; height: 53px; z-index: 7; border-radius: 12px; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 9; font: 800 44px InterV, sans-serif; color: rgba(255,255,255,0.45); letter-spacing: 0.2em; }}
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
write(os.path.join(PROJ, "index_clean.html" if CLEAN else "index.html"), index)
print("wrote project:", TOTAL, "s,", len(G), "caption groups,", len(CUES), "sfx on", len(lanes_end), "lanes")
print("scenes", SC)

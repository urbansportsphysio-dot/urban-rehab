"""HyperFrames project generator: "Slip disc tak semestinya operation" (Urban Sports & Rehab Centre).

Source: three phone clips (Drive folder 1SKXck4SDFpj2UnvYZ-w1CPSKEXSVwTCj), the physio (blue scrubs, hijab) in the
clinic gym:
- WA0021 (720x1280, -90 deg): the hook. A false start "Bila" at 1.55 s, a 1.5 s pause, then the full line.
- WA0022 (720x1280): slip disc doesn't always need surgery, red flags.
- WA0023 (720x1280, -90 deg): CTA.

Transcript (faster-whisper large-v3 with a "slip disc" prompt; unsure words marked with ?):
- WA0021: "[Bila…] Bila dengar slip disc(? 'sound like this' without the prompt), terus terbayang bilik operation."
- WA0022: "Ramai yang cakap slip disc(? 'selixis') perlukan operation, tapi tak semestinya. Kita akan check you guys punya
  condition. Kalau tak ada simptom yang red flag perlukan operation, then kita tak akan buat operation lah. So kita akan
  buat rawatan. Tapi kalau ada simptom yang red flag, kita akan refer kepada doktor."
- WA0023: "Kalau you guys ada tahu siapa-siapa yang perlukan rawatan untuk slip disc ataupun spine punya problem, boleh
  sahaja datang dekat kita punya center, and then contact kita, boleh tekan link dekat bio."

Edit: the false start and every pause over ~0.3 s are cut. Jump cuts inside a clip alternate a 1.0 / 1.08 punch-in
(origin on the top of the head, so the head never moves up into the graphics). Between clips: a zoom-blur transition on
the video layer.

Look (new): "Papan Neon", neon signs on a dark wall.
- Hook: "Bila dengar / SLIP DISC" in pink neon with a spine whose disc slips out; "BILIK OPERATION" red sign flickers on.
- WA0022: a decision board. The red "OPERATION?" sign gets a green "TAK SEMESTINYA!" stamp and switches off, then
  "1 CHECK KONDISI", then two branches: "TIADA red flag -> x operation -> RAWATAN FISIO" (green) and
  "ADA red flag -> REFER DOKTOR" (red).
- WA0023: "Kenal sesiapa ada SLIP DISC / masalah spine?" and three neon buttons DATANG / CONTACT / LINK DI BIO.
- End card: "SLIP DISC" / "≠ OPERATION" neon, brand, WhatsApp.
Palette: wall #101114, neon pink #FF2E88, neon red #FF3B3B, neon green #3DFF9A, white #F7F7FA.
Fonts (not used before): Monoton (neon sign words), Outfit (text and captions).

Faces (track_*.json, HeadSeg every 0.2 s, clustered):
- WA0021: x 400-619, y 681-1060
- WA0022: x 251-531, y 809-1193
- WA0023: x 266-535, y 682-1092
- The pink gym ball (bottom left, y 1220+) is picked up as a "head"; nothing is placed there.
Graphics: top band y 300-650. Captions: y 680-790 on WA0022 (above the head), y 1100-1210 on WA0023.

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
EDIT = [("HK", "WA0021", 3.30, 6.15),
        ("A", "WA0022", 1.00, 3.30), ("B", "WA0022", 3.60, 6.36), ("C", "WA0022", 6.62, 10.77), ("D", "WA0022", 11.12, 15.88),
        ("E", "WA0023", 0.90, 6.22), ("F", "WA0023", 6.53, 9.17), ("G", "WA0023", 9.43, 11.85)]
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b in EDIT:
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(b - a)); t += b - a; ORDER.append(k)
BODY = r(t)
END = 3.6
TOTAL = r(BODY + END)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}


def film(k, src):
    return r(S[k] + src - SEG[k]["src"])


T_SLIP, T_TERUS, T_BILIK = film("HK", 3.92), film("HK", 4.48), film("HK", 5.10)
T_TAK, T_CHECK = film("B", 3.76), film("B", 5.00)
T_TIADA, T_XOP, T_RAWAT = film("C", 6.72), film("C", 9.82), film("D", 12.10)
T_ADA, T_REFER = film("D", 13.08), film("D", 14.86)
T_KENAL, T_SPINE = film("E", 1.94), film("E", 3.82)
T_DATANG, T_CONTACT, T_LINK = film("F", 7.16), film("G", 9.58), film("G", 11.00)

TOP_CAP = {"A", "B", "C", "D"}           # WA0022: captions above the head
CAPS = {
    "A": [(1.00, "Ramai yang cakap <em>slip disc</em><br>perlukan operation, tapi&hellip;")],
    "B": [(3.60, "<em>tak semestinya</em>."), (4.40, "Kita akan <em>check</em><br>you guys punya condition.")],
    "C": [(6.62, "Kalau tak ada simptom<br><em>red flag</em> perlukan operation,"), (8.80, "then kita <em>tak akan</em><br>buat operation lah.")],
    "D": [(11.12, "So kita akan buat<br><em>rawatan</em>."), (12.54, "Tapi kalau ada simptom<br><em>red flag</em>,"),
          (14.36, "kita akan <em>refer</em><br>kepada <em>doktor</em>.")],
    "E": [(0.90, "Kalau you guys tahu siapa-siapa<br>yang perlukan rawatan"), (3.52, "untuk <em>slip disc</em> ataupun<br><em>spine</em> punya problem,")],
    "F": [(6.53, "boleh datang dekat<br>kita punya <em>center</em>,")],
    "G": [(9.43, "and then <em>contact</em> kita,"), (10.30, "boleh tekan<br><em>link dekat bio</em>!")],
}

# ------------------------------------------------------------------ look
ROOT_CSS = "--wl: #101114; --pk: #FF2E88; --rd: #FF3B3B; --gn: #3DFF9A; --wt: #F7F7FA;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("MN", "monoton", (400,)), ("OF", "outfit", (500, 700, 800, 900))) for w in ws)
BASE_CSS = """
    .mn { font-family: 'MN', sans-serif; font-weight: 400; letter-spacing: 0.04em; }
    .of { font-family: 'OF', sans-serif; font-weight: 800; }
    .board { background: rgba(16,17,20,0.9); border: 2px solid rgba(247,247,250,0.14); box-shadow: 0 12px 28px rgba(0,0,0,0.5); }
    .npk { color: #FFD1E6; text-shadow: 0 0 6px #FF2E88, 0 0 16px #FF2E88, 0 0 32px rgba(255,46,136,0.8); }
    .nrd { color: #FFD6D6; text-shadow: 0 0 6px #FF3B3B, 0 0 16px #FF3B3B, 0 0 32px rgba(255,59,59,0.8); }
    .ngn { color: #D9FFEB; text-shadow: 0 0 6px #3DFF9A, 0 0 16px #3DFF9A, 0 0 30px rgba(61,255,154,0.75); }
"""
FLAG = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M5 3v19" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/><path d="M6 4h12l-3 4 3 4H6z" fill="{c}"/></svg>'
PIN = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 22s7-7.2 7-12.5A7 7 0 0 0 5 9.5C5 14.8 12 22 12 22z" fill="none" stroke="{c}" stroke-width="2.4"/><circle cx="12" cy="9.5" r="2.6" fill="{c}"/></svg>'
PHONE = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M6.6 3.5l3 3.3-1.8 2.4a12 12 0 0 0 7 7l2.4-1.8 3.3 3-1.6 3.1c-8.6-.3-15.2-6.9-15.5-15.5z" fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/></svg>'
LINK = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M10 14a4 4 0 0 0 5.7 0l3.6-3.6a4 4 0 0 0-5.7-5.7L12 6.3M14 10a4 4 0 0 0-5.7 0l-3.6 3.6a4 4 0 0 0 5.7 5.7l1.6-1.6" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/></svg>'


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


def flick(sel, at, end_op=1):
    """neon tube switching on: a few uneven flickers, then steady"""
    return (f'    tl.fromTo("{sel}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.03 }}, {r(at)});\n'
            f'    tl.to("{sel}", {{ opacity: 0.15, duration: 0.03 }}, {r(at + 0.07)});\n'
            f'    tl.to("{sel}", {{ opacity: 1, duration: 0.03 }}, {r(at + 0.13)});\n'
            f'    tl.to("{sel}", {{ opacity: 0.4, duration: 0.03 }}, {r(at + 0.22)});\n'
            f'    tl.to("{sel}", {{ opacity: {end_op}, duration: 0.05 }}, {r(at + 0.28)});')


# ================================================================== 1. HOOK (top band y 300-650)
SPINE = "".join(f'<rect x="22" y="{6 + i * 30}" width="56" height="20" rx="7" fill="#EDE6D6"/>' for i in range(5)) + \
        "".join(f'<rect class="dk{" sl" if i == 2 else ""}" x="28" y="{26 + i * 30}" width="44" height="10" rx="5" fill="{"#FF2E88" if i == 2 else "#9BB4C9"}"/>' for i in range(4))
add("hook", 0, E_["HK"], f"""
    #sg {{ position: absolute; left: 194px; top: 300px; width: 620px; height: 116px; border-radius: 20px; display: flex; align-items: center;
           justify-content: center; gap: 22px; background: rgba(30,8,10,0.92); border: 4px solid #5A1E22; opacity: 0;
           box-shadow: 0 0 0 2px rgba(255,59,59,0.35), 0 12px 28px rgba(0,0,0,0.5); }}
    #sg .b {{ font-family: 'OF'; font-weight: 800; font-size: 30px; letter-spacing: 0.2em; color: #FFB3B3; }}
    #sg .o {{ font-size: 58px; line-height: 1; }}
    #ln1 {{ position: absolute; left: 120px; top: 432px; width: 768px; text-align: center; opacity: 0; }}
    #ln1 span {{ display: inline-block; padding: 4px 22px 8px; border-radius: 14px; background: rgba(16,17,20,0.88); font-size: 40px; color: #fff; }}
    #sd {{ position: absolute; left: 120px; top: 500px; width: 768px; height: 150px; border-radius: 22px; display: flex; align-items: center; justify-content: center; gap: 24px; opacity: 0; }}
    #sp {{ width: 100px; height: 150px; overflow: visible; }}
    #sd .t {{ font-size: 76px; line-height: 1; }}
""", f"""
    <div id="sg"><span class="b">BILIK</span><span class="o mn nrd">OPERATION</span></div>
    <div id="ln1" class="of"><span>Bila dengar&hellip;</span></div>
    <div id="sd" class="board"><svg id="sp" viewBox="0 0 100 150">{SPINE}</svg><span class="t mn npk">SLIP DISC</span></div>
""", f"""
    tl.fromTo("#ln1", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, 0.05);
    tl.fromTo("#sd", {{ opacity: 0, scale: 0.85 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2)" }}, {r(T_SLIP - 0.06)});
    tl.fromTo("#sd .t", {{ scale: 1.15 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {r(T_SLIP)});
    tl.fromTo(".sl", {{ x: 0 }}, {{ x: 34, duration: 0.3, ease: "back.out(3)" }}, {r(T_SLIP + 0.12)});
{flick("#sg", T_BILIK - 0.05)}
    tl.to("#sg", {{ boxShadow: "0 0 0 3px rgba(255,59,59,0.8), 0 0 44px rgba(255,59,59,0.7)", duration: 0.2 }}, {r(T_BILIK + 0.3)});
""", z=7)

# ================================================================== 2. DECISION BOARD over WA0022 (y 300-650)
FB = S["A"]
add("board", S["A"], E_["D"], f"""
    #r0 {{ position: absolute; left: 120px; top: 300px; width: 768px; height: 96px; border-radius: 20px; display: flex; align-items: center; gap: 20px; padding: 0 24px; opacity: 0; }}
    #r0 .tg {{ padding: 4px 14px; border-radius: 10px; background: rgba(247,247,250,0.12); font-size: 28px; letter-spacing: 0.12em; color: #C9CBD3; }}
    #r0 .o {{ font-size: 52px; line-height: 1; }}
    #stamp {{ position: absolute; left: 160px; top: 10px; padding: 6px 22px 10px; border: 6px solid #3DFF9A; border-radius: 16px; font-size: 52px; line-height: 1;
              background: rgba(10,40,24,0.9); opacity: 0; white-space: nowrap; }}
    #r1 {{ position: absolute; left: 120px; top: 412px; height: 64px; border-radius: 32px; display: flex; align-items: center; gap: 14px; padding: 0 26px 0 10px; opacity: 0; }}
    #r1 .n {{ width: 46px; height: 46px; border-radius: 50%; background: #F7F7FA; color: #101114; display: flex; align-items: center; justify-content: center; font-size: 30px; }}
    #r1 .x {{ font-size: 36px; color: #fff; }}
    .bx {{ position: absolute; top: 492px; width: 376px; height: 152px; border-radius: 20px; padding: 12px 18px; opacity: 0; }}
    #bl {{ left: 120px; border-color: rgba(61,255,154,0.5); }}
    #br {{ left: 512px; border-color: rgba(255,59,59,0.5); }}
    .bx .h {{ display: flex; align-items: center; gap: 10px; font-size: 32px; color: #fff; }}
    .bx .l {{ margin-top: 6px; font-size: 32px; line-height: 1.1; opacity: 0; white-space: nowrap; }}
    #xop {{ color: #B8BBC4; text-decoration: line-through; text-decoration-color: #FF3B3B; text-decoration-thickness: 4px; }}
""", f"""
    <div id="r0" class="board"><span class="tg of">MITOS</span><span class="o mn nrd" id="op" data-layout-allow-overlap>OPERATION?</span>
      <div id="stamp" class="of ngn" data-layout-allow-overlap>TAK SEMESTINYA!</div></div>
    <div id="r1" class="board"><span class="n of">1</span><span class="x of">Check kondisi dulu</span></div>
    <div class="bx board" id="bl"><div class="h of">Tiada {FLAG.format(s=30, c='#FF3B3B')} red flag</div>
      <div class="l of" id="xop" data-layout-allow-overlap>&#10005; operation</div><div class="l of ngn" id="rw" data-layout-allow-overlap>&#10003; RAWATAN FISIO</div></div>
    <div class="bx board" id="br"><div class="h of">Ada {FLAG.format(s=30, c='#FF3B3B')} red flag</div>
      <div class="l of nrd" id="rf">&rarr; REFER DOKTOR</div></div>
""", f"""
    tl.fromTo("#r0", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, 0.15);
{flick("#op", 0.3)}
    tl.fromTo("#stamp", {{ opacity: 0, scale: 2.2, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -6, duration: 0.22, ease: "back.out(2.2)" }}, {r(T_TAK - FB)});
    tl.to("#op", {{ opacity: 0, duration: 0.06 }}, {r(T_TAK - FB - 0.04)});
    tl.fromTo("#r1", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, {r(T_CHECK - FB - 0.05)});
    tl.fromTo("#bl", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {r(T_TIADA - FB - 0.05)});
    tl.fromTo("#xop", {{ opacity: 0, x: -16 }}, {{ opacity: 1, x: 0, duration: 0.2 }}, {r(T_XOP - FB)});
    tl.to("#xop", {{ opacity: 0, duration: 0.15 }}, {r(T_RAWAT - FB - 0.15)});
    tl.set("#rw", {{ marginTop: -36 }}, 0);
{flick("#rw", T_RAWAT - FB)}
    tl.to("#bl", {{ borderColor: "#3DFF9A", boxShadow: "0 0 30px rgba(61,255,154,0.45)", duration: 0.2 }}, {r(T_RAWAT - FB + 0.3)});
    tl.fromTo("#br", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {r(T_ADA - FB - 0.05)});
{flick("#rf", T_REFER - FB)}
    tl.to("#br", {{ borderColor: "#FF3B3B", boxShadow: "0 0 30px rgba(255,59,59,0.45)", duration: 0.2 }}, {r(T_REFER - FB + 0.3)});
""", z=7)

# ================================================================== 3. CTA over WA0023 (y 300-650)
FE = S["E"]
BT = [("b1", PIN, "DATANG", "ke center", T_DATANG), ("b2", PHONE, "CONTACT", "kita", T_CONTACT), ("b3", LINK, "LINK", "di bio", T_LINK)]
bh, bj = [], []
for i, (bid, ic, lab, sub, t_) in enumerate(BT):
    bh.append(f'    <div class="bt board" id="{bid}" style="left: {120 + i * 264}px;"><div class="ic">{ic.format(s=40, c="#B4B7C0")}</div>'
              f'<div class="lb mn">{lab}</div><div class="sb of">{sub}</div></div>')
    a = r(t_ - FE)
    bj += [f'    tl.fromTo("#{bid}", {{ scale: 1.12 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }}, {a});',
           f'    tl.to("#{bid}", {{ borderColor: "#FF2E88", boxShadow: "0 0 30px rgba(255,46,136,0.5)", duration: 0.15 }}, {a});',
           f'    tl.to("#{bid} .lb", {{ color: "#FFD1E6", textShadow: "0 0 6px #FF2E88, 0 0 16px #FF2E88", duration: 0.15 }}, {a});',
           f'    tl.to("#{bid} .ic path, #{bid} .ic circle", {{ stroke: "#FF2E88", duration: 0.15 }}, {a});']
add("cta", S["E"], E_["G"], """
    #q { position: absolute; left: 120px; top: 300px; width: 768px; border-radius: 22px; padding: 14px 24px 16px; text-align: center; opacity: 0; }
    #q .a { font-size: 34px; color: #fff; }
    #q .b { margin-top: 6px; font-size: 54px; line-height: 1; opacity: 0; }
    #q .c { margin-top: 8px; font-size: 32px; color: #C9CBD3; opacity: 0; }
    .bt { position: absolute; top: 500px; width: 240px; height: 150px; border-radius: 20px; text-align: center; padding-top: 12px; opacity: 0; }
    .ic { height: 42px; display: flex; justify-content: center; }
    .bt .lb { margin-top: 8px; font-size: 36px; line-height: 1; color: #B4B7C0; }
    .bt .sb { margin-top: 8px; font-size: 28px; color: #C9CBD3; }
""", f"""
    <div id="q" class="board"><div class="a of">Kenal sesiapa ada</div><div class="b mn npk">SLIP DISC</div><div class="c of">atau masalah spine?</div></div>
{chr(10).join(bh)}
""", f"""
    tl.fromTo("#q", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {r(T_KENAL - FE - 0.1)});
{flick("#q .b", T_SPINE - FE - 0.5)}
    tl.fromTo("#q .c", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {r(T_SPINE - FE + 0.6)});
    tl.fromTo(".bt", {{ y: 20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.2, stagger: 0.06, ease: "power3.out" }}, {r(S['F'] - FE - 0.35)});
{chr(10).join(bj)}
""", z=7)

# ================================================================== 4. CAPTIONS
for k, chunks in CAPS.items():
    top = 684 if k in TOP_CAP else 1100
    times = [film(k, a) for a, _ in chunks] + [E_[k]]
    body, js = [], []
    for j, (_, txt) in enumerate(chunks):
        a, b = r(max(0, times[j] - S[k])), r(times[j + 1] - S[k])
        body.append(f'    <div class="cpn of" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 14, clipPath: "inset(0 0 100% 0)" }}, {{ y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps{k}", S[k], E_[k], f"""
    .cpn {{ position: absolute; left: 120px; top: {top}px; width: 660px; text-align: center; opacity: 0; }}
    .cpn span {{ display: inline-block; padding: 8px 22px 11px; border-radius: 14px; background: rgba(16,17,20,0.88);
                box-shadow: inset 0 -4px 0 #FF2E88; font-weight: 700; font-size: 38px; line-height: 1.16; color: #F7F7FA; white-space: nowrap; }}
    .cpn em {{ font-style: normal; color: #FF7AB8; }}
""", "\n".join(body), "\n".join(js), z=7)

# ================================================================== 5. END CARD
add("endcard", BODY, TOTAL, """
    #bg { position: absolute; inset: 0; background:
          repeating-linear-gradient(0deg, rgba(255,255,255,0.03) 0 2px, transparent 2px 64px),
          repeating-linear-gradient(90deg, rgba(255,255,255,0.025) 0 2px, transparent 2px 128px),
          radial-gradient(ellipse at 48% 36%, #22232A 0%, #101114 60%, #08080A 100%); }
    .ctr { position: absolute; left: 148px; width: 740px; text-align: center; }
    #e1 { top: 330px; font-size: 92px; line-height: 1; opacity: 0; }
    #e2 { top: 450px; font-size: 72px; line-height: 1; opacity: 0; }
    #e3 { top: 570px; font-size: 40px; line-height: 1.2; color: #fff; opacity: 0; }
    .lo { left: 188px; width: 660px; }
    #e-brand { top: 700px; }
    #e-brand span { display: inline-flex; align-items: center; gap: 14px; padding: 10px 24px 10px 12px; border-radius: 18px; background: #F7F7FA;
                    color: #101114; font-size: 32px; box-shadow: 0 10px 26px rgba(0,0,0,0.35); }
    #e-brand img { width: 54px; height: 54px; }
    #e-wa { top: 800px; left: 258px; width: 520px; }
    #e-wa span { display: inline-block; padding: 10px 26px 12px; border-radius: 40px; background: #FF2E88; color: #fff; font-size: 36px; white-space: nowrap;
                 box-shadow: 0 0 24px rgba(255,46,136,0.6), 0 10px 24px rgba(0,0,0,0.4); }
    #e-loc { top: 900px; left: 258px; width: 520px; font-size: 30px; line-height: 1.3; color: #C9CBD3; }
""", """
    <div id="bg"></div>
    <div class="ctr mn npk" id="e1">SLIP DISC</div>
    <div class="ctr mn nrd" id="e2">&ne; OPERATION</div>
    <div class="ctr of" id="e3">Check dulu dengan fisio.</div>
    <div class="ctr lo of" id="e-brand"><span><img src="assets/logo_urban.png" alt="">Urban Sports &amp; Rehab Centre</span></div>
    <div class="ctr of" id="e-wa"><span>WhatsApp 017-800 8083</span></div>
    <div class="ctr of" id="e-loc">Taman Mount Austin,<br>Johor Bahru</div>
""", f"""
    tl.fromTo("#bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0);
{flick("#e1", 0.25)}
{flick("#e2", 0.65)}
    tl.fromTo("#e3", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, 1.05);
    tl.fromTo("#e-brand", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, 1.25);
    tl.fromTo("#e-wa", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 1.4);
    tl.fromTo("#e-loc", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 1.5);
    tl.to("#e-wa span", {{ scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 2.5);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), few and quiet
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("pop", T_SLIP, 0.14), ("sglitch", T_BILIK - 0.05, 0.14), ("mbeep", T_BILIK + 0.3, 0.12)]
CUES += [("sglitch", FB + 0.3, 0.1), ("thud", T_TAK, 0.3), ("lswitch", T_TAK + 0.12, 0.3), ("pop", T_CHECK, 0.12),
         ("swipe", T_TIADA, 0.1), ("scalpel", T_XOP, 0.25), ("ping", T_RAWAT, 0.1), ("swipe", T_ADA, 0.1), ("sglitch", T_REFER, 0.1)]
CUES += [("sglitch", T_SPINE - 0.5, 0.1)] + [("lswitch", t_, 0.28) for t_ in (T_DATANG, T_CONTACT, T_LINK)]
CUES += [("whoosh_a", S["A"], 0.12), ("whoosh_a", S["E"], 0.12), ("whoosh_a", BODY, 0.12), ("sglitch", BODY + 0.25, 0.12), ("twinkle", BODY + 1.4, 0.1)]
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
HEADS = {"WA0021": (400, 681, 619, 1060), "WA0022": (251, 809, 531, 1193), "WA0023": (266, 682, 535, 1092)}
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    hx0, hy0, hx1, hy1 = HEADS[s["clip"]]
    first_of_clip = i == 0 or SEG[ORDER[i - 1]]["clip"] != s["clip"]
    last_of_clip = i == len(ORDER) - 1 or SEG[ORDER[i + 1]]["clip"] != s["clip"]
    n_in_clip = sum(1 for kk in ORDER[:i] if SEG[kk]["clip"] == s["clip"])
    zoom = 1.08 if n_in_clip % 2 else 1.0           # jump cuts alternate the punch-in
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {(hx0 + hx1) // 2}px {hy0}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.set("#w{i}", {{ scale: {zoom} }}, {s["start"]});')
    js.append(f'tl.to("#w{i}", {{ scale: {r(zoom + 0.025)}, duration: {r(s["dur"] - (0.16 if last_of_clip else 0))}, ease: "none" }}, {s["start"]});')
    if first_of_clip and i > 0:     # zoom-blur in
        js.append(f'tl.fromTo("#w{i}", {{ filter: "blur(18px) brightness(1.4)" }}, {{ filter: "blur(0px) brightness(1)", duration: 0.24, ease: "power2.out" }}, {s["start"]});')
    if last_of_clip:                # zoom-blur out
        js.append(f'tl.to("#w{i}", {{ scale: {r(zoom + 0.16)}, filter: "blur(18px) brightness(1.4)", duration: 0.16, ease: "power2.in" }}, {r(s["start"] + s["dur"] - 0.16)});')

QUIET = 0.06
pts = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.3), "v": 0.8}, {"t": r(TOTAL - 0.9), "v": 0.8}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/brightwish.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #101114; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 16px; background: #fff; border: 3px solid #FF2E88; }}
      #wm {{ position: absolute; left: 600px; top: 1700px; z-index: 10; font: 800 44px OF, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("beats slip/bilik", T_SLIP, T_BILIK, "tak/check", T_TAK, T_CHECK, "tiada/xop/rawat/ada/refer", T_TIADA, T_XOP, T_RAWAT, T_ADA, T_REFER,
      "cta", T_KENAL, T_SPINE, T_DATANG, T_CONTACT, T_LINK)

"""HyperFrames project generator: "Bersin, batuk, tiba-tiba sakit belakang?" (Ms Yamuna, Urban Sports & Rehab Centre).

Source: four phone clips (Drive folder 1v8n0SOzTGrWcdq_wIa7Clg3_Q0E9giyg, "Ms yamuna 4"). The physio (blue scrubs) stands in
front of the certificate wall; in WA0026-28 she holds a spine model. All 720x1280 portrait (WA0028 stored 1280x720, -90 deg).

Transcript (faster-whisper large-v3 + a medical-terms prompt; unsure words marked ?):
- WA0025: "Ada tak anda rasa, saya bersin, batuk, eh tiba-tiba rasa sakit belakang? Kenapa ya? Dia ada kaitan dengan spine ke?
  Ya, dia memang ada kaitan dengan spine. [Bila dia...]"
- WA0026: "Bila kita ada masalah dekat spine, mungkin slip disc atau boleh disc bulge, disc degeneration, apa akan berlaku ialah
  disc ni akan mengecut. Bila dia mengecut, otot pun mengecut. So sudden movement of like bersin atau batuk."
- WA0027: "Dia adalah movement mengejutkan kepada disc kita. So apa akan jadi? Radangnya akan naik, sensitif pun akan naik juga.
  So dia punya compression akan jadi lebih sikit. So pasal tu, bila kita bersin atau batuk, kita boleh kadang-kadang rasa
  sakit turun ke kaki(? 'terungkan kaki' without the prompt) atau rasa semut-semut, macam gigit-gigit(? Whisper: 'gigi-gigi')
  atau cucuk-cucuk."
- WA0028: "Ini kerana sebab dia compress dekat kita punya nerve. Jangan takut. Kalau anda rasa macam ni, terus datang ke Urban
  Sports & Rehab Centre. Saya dengan pasukan(? 'pasokan') saya akan membantu anda. [Thank you.]"

Edit: the half-start "Bila dia" (WA0025 end, repeated by WA0026) and "Thank you" are cut, and so is every pause over ~0.25 s.
Jump cuts inside a clip alternate a 1.00 / 1.07 punch-in (origin on the head top). At every clip change: a "tremor" transition
(the frame shakes and blurs out, the next clip shakes in), with a short rumble.

Look (new): "Amaran Gempa", a seismograph / earthquake alert. A sneeze or cough is a sudden quake for the spine.
- A live seismograph strip runs at the top of the left column the whole time. It spikes on every "bersin" / "batuk".
- Cards below it follow the explanation: ACHOO! / UHUK! -> SAKIT BELAKANG?! -> ada kaitan dengan SPINE? (YA ✓) ->
  masalah spine list -> disc mengecut + otot mengecut -> gerakan mengejut (magnitude) -> apa akan jadi? (radang /
  sensitif / tekanan bars) -> simptom (kaki, semut-semut, cucuk-cucuk) -> saraf tertekan -> jangan takut + CTA.
- End card: the trace goes flat, "STABIL", brand, WhatsApp, location.
Palette: card #15171C, paper #F5F0E1, quake orange #FF6B1A, red #E63B2E, ink #141414, white.
Fonts (not used before): Bebas Neue (headers, numbers), Sofia Sans Condensed (text and captions; narrow, for the column).

Heads (track_*.json, HeadSeg every 0.5 s): she stands right of centre.
- WA0025: x 450-870, y 378-900
- WA0026: x 517-866, y 326-830
- WA0027: x 500-890, y 229-850
- WA0028: x 480-878, y 262-760
The spine model is held at x 380-760, so the free space is a left column x 120-372 for the full safe height. Layout in the
column: seismograph strip y 296-384, cards y 402-806, captions from y 826 (wrap inside 252 px).

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, math, os, random, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
EDIT = [("HK", "WA0025", 0.90, 4.80), ("Q", "WA0025", 5.50, 7.84), ("Y", "WA0025", 9.12, 11.14),
        ("A1", "WA0026", 0.14, 1.98), ("A2", "WA0026", 2.22, 4.96), ("A3", "WA0026", 5.24, 8.18), ("A4", "WA0026", 8.76, 10.32),
        ("A5", "WA0026", 10.60, 11.48), ("A6", "WA0026", 11.98, 15.14), ("A7", "WA0026", 15.32, 16.95),
        ("B1", "WA0027", 0.10, 5.20), ("B2", "WA0027", 5.48, 7.40), ("B3", "WA0027", 7.58, 10.40), ("B4", "WA0027", 10.54, 17.90),
        ("C1", "WA0028", 0.18, 3.70), ("C2", "WA0028", 4.14, 5.48), ("C4", "WA0028", 5.88, 7.24), ("C5", "WA0028", 7.64, 9.74),
        ("C6", "WA0028", 9.96, 12.40)]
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


T = dict(
    bersin1=film("HK", 2.18), batuk1=film("HK", 2.74), sakit=film("HK", 4.00),
    kenapa=film("Q", 5.50), spine_q=film("Q", 7.06), ya=film("Y", 9.16),
    slip=film("A2", 2.46), bulge=film("A2", 4.12), degen=film("A3", 5.42), kecut=film("A4", 9.36), otot=film("A6", 12.00),
    sudden=film("A6", 13.10), bersin2=film("A7", 15.40), batuk2=film("A7", 16.10), kejut=film("B1", 0.76),
    apa=film("B1", 2.50), radang=film("B1", 3.96), sensitif=film("B2", 5.50), tekan=film("B3", 7.76),
    bersin3=film("B4", 10.88), batuk3=film("B4", 11.46), kaki=film("B4", 13.28), semut=film("B4", 15.20), cucuk=film("B4", 16.30),
    compress=film("C1", 1.70), nerve=film("C1", 3.26), takut=film("C2", 4.20), urban=film("C5", 8.20), pasukan=film("C6", 10.46),
)

# captions: one composition per clip run; chunk start in source time of a segment
CAP_RUNS = {
    "r25": ("HK", "Y", [("HK", 0.90, "Ada tak anda rasa,"), ("HK", 1.88, "saya <em>bersin</em>, <em>batuk</em>&hellip;"),
                        ("HK", 3.00, "eh, tiba-tiba rasa <em>sakit belakang</em>?"), ("Q", 5.50, "Kenapa ya?"),
                        ("Q", 6.10, "Dia ada kaitan dengan <em>spine</em> ke?"), ("Y", 9.12, "<em>Ya</em>, dia memang ada kaitan dengan <em>spine</em>.")]),
    "r26": ("A1", "A7", [("A1", 0.14, "Bila kita ada masalah dekat <em>spine</em>,"), ("A2", 2.22, "mungkin <em>slip disc</em>"),
                         ("A2", 3.40, "atau boleh <em>disc bulge</em>,"), ("A3", 5.24, "<em>disc degeneration</em>,"),
                         ("A3", 6.56, "apa akan berlaku ialah"), ("A4", 8.76, "<em>disc</em> ni akan <em>mengecut</em>."),
                         ("A5", 10.60, "Bila dia mengecut,"), ("A6", 11.98, "<em>otot</em> pun <em>mengecut</em>."),
                         ("A6", 12.86, "So, <em>sudden movement</em> of like"), ("A7", 15.32, "<em>bersin</em> atau <em>batuk</em>.")]),
    "r27": ("B1", "B4", [("B1", 0.10, "Dia adalah movement <em>mengejutkan</em>"), ("B1", 1.32, "kepada <em>disc</em> kita."),
                         ("B1", 2.36, "So, apa akan jadi?"), ("B1", 3.96, "<em>Radang</em>nya akan naik,"),
                         ("B2", 5.48, "<em>sensitif</em> pun akan naik juga."), ("B3", 7.58, "So dia punya <em>compression</em>"),
                         ("B3", 8.20, "akan jadi lebih sikit."), ("B3", 9.50, "So pasal tu,"),
                         ("B4", 10.54, "bila kita <em>bersin</em> atau <em>batuk</em>,"), ("B4", 12.06, "kita boleh kadang-kadang rasa"),
                         ("B4", 13.28, "<em>sakit turun ke kaki</em>"), ("B4", 14.80, "atau rasa <em>semut-semut</em>,"),
                         ("B4", 16.00, "macam <em>gigit-gigit</em> atau <em>cucuk-cucuk</em>.")]),
    "r28": ("C1", "C6", [("C1", 0.18, "Ini kerana sebab"), ("C1", 1.44, "dia <em>compress</em> dekat kita punya <em>nerve</em>."),
                         ("C2", 4.14, "<em>Jangan takut</em>."), ("C4", 5.88, "Kalau anda rasa macam ni,"),
                         ("C5", 7.64, "terus datang ke <em>Urban Sports &amp; Rehab Centre</em>."),
                         ("C6", 9.96, "Saya dengan <em>pasukan</em> saya"), ("C6", 11.22, "akan <em>membantu</em> anda.")]),
}

# ------------------------------------------------------------------ look
ROOT_CSS = "--cd: #15171C; --pp: #F5F0E1; --or: #FF6B1A; --rd: #E63B2E; --ik: #141414; --wt: #FFFFFF;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("BN", "bebas-neue", (400,)), ("SC", "sofia-sans-condensed", (600, 700, 800, 900))) for w in ws)
BASE_CSS = """
    .bn { font-family: 'BN', sans-serif; font-weight: 400; letter-spacing: 0.02em; }
    .sc { font-family: 'SC', sans-serif; font-weight: 800; }
    .cd { position: absolute; left: 120px; top: 402px; width: 252px; border-radius: 16px; background: rgba(21,23,28,0.93); border: 3px solid #FF6B1A;
          box-shadow: 0 12px 26px rgba(0,0,0,0.45); padding: 14px 16px 16px; opacity: 0; }
    .tag { display: inline-block; padding: 4px 10px 0; border-radius: 8px; background: #FF6B1A; color: #141414; font-size: 30px; line-height: 1.1; }
"""
SPINE = "".join(f'<rect x="20" y="{4 + i * 26}" width="44" height="18" rx="6" fill="#F5F0E1"/>' for i in range(6)) + \
        "".join(f'<rect x="25" y="{22 + i * 26}" width="34" height="8" rx="4" fill="#FF6B1A"/>' for i in range(5))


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


def add(name, a, b, css, body, js, z=7):
    SC.append((name, r(a), r(b - a), z))
    p = os.path.join(PROJ, "compositions", f"{name}.html"); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(scene(name, r(b - a), css, body, js))


def card_in(sel, at):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.22, ease: "power3.out" }}, {r(max(0.02, at))});'


def row_in(sel, at):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, {r(max(0.02, at))});'


def jolt(sel, at, amp=8):
    """small quake shake on an element"""
    return (f'    tl.to("{sel}", {{ keyframes: [{{ x: {amp}, duration: 0.04 }}, {{ x: {-amp}, duration: 0.05 }}, {{ x: {amp // 2}, duration: 0.05 }}, '
            f'{{ x: 0, duration: 0.05 }}] }}, {r(at)});')


# ================================================================== 0. SEISMOGRAPH STRIP (always on, y 296-384)
SPEED, NEEDLE, BASE_Y = 110, 214, 46
SPIKES = [(T["bersin1"], 34), (T["batuk1"], 30), (T["sakit"], 18), (T["bersin2"], 36), (T["batuk2"], 32), (T["kejut"], 16),
          (T["bersin3"], 34), (T["batuk3"], 30), (T["compress"], 14), (T["nerve"], 12)]
rnd = random.Random(7)
pts = []
tt = 0.0
while tt <= BODY + 0.6:
    y = rnd.uniform(-2.2, 2.2)
    for t0, amp in SPIKES:
        d = tt - t0
        if 0 <= d < 0.9:
            y += amp * math.sin(2 * math.pi * 11 * d) * math.exp(-d * 5)
    pts.append(f"{r(tt * SPEED)},{r(BASE_Y + y)}"); tt += 1 / 60
PATH = "M" + " L".join(pts)
TRACE_W = int((BODY + 0.6) * SPEED) + 10
add("seismo", 0, BODY, f"""
    #sm {{ position: absolute; left: 120px; top: 296px; width: 252px; height: 88px; border-radius: 14px; overflow: hidden;
           background: repeating-linear-gradient(90deg, rgba(20,20,20,0.08) 0 1px, transparent 1px 22px), #F5F0E1;
           border: 3px solid #141414; box-shadow: 0 10px 22px rgba(0,0,0,0.4); opacity: 0; }}
    #sm .lb {{ position: absolute; left: 8px; top: 4px; font-size: 28px; line-height: 1; color: #141414; z-index: 2; }}
    #sm .lb i {{ display: inline-block; width: 12px; height: 12px; border-radius: 50%; background: #E63B2E; margin-right: 6px; vertical-align: 3px; }}
    #tr {{ position: absolute; left: 0; top: 0; }}
    #nd {{ position: absolute; left: {NEEDLE}px; top: 0; width: 3px; height: 82px; background: #E63B2E; }}
""", f"""
    <div id="sm"><div class="lb bn" data-layout-allow-overlap><i></i>SEISMO</div>
      <svg id="tr" width="{TRACE_W}" height="88" viewBox="0 0 {TRACE_W} 88" data-layout-allow-overflow><path d="{PATH}" fill="none" stroke="#141414" stroke-width="2.6" stroke-linejoin="round"/></svg>
      <div id="nd"></div></div>
""", f"""
    tl.fromTo("#sm", {{ opacity: 0, y: -16 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, 0.05);
    tl.fromTo("#tr", {{ x: {NEEDLE} }}, {{ x: {r(NEEDLE - BODY * SPEED)}, duration: {BODY}, ease: "none" }}, 0);
""" + "\n".join(jolt("#sm", t0, 6) for t0, amp in SPIKES if amp >= 30), z=8)

# ================================================================== 1. HOOK: ACHOO! UHUK! SAKIT BELAKANG?!
F = S["HK"]
add("hook", S["HK"], E_["HK"], """
    .bb { position: absolute; left: 120px; padding: 8px 18px 2px; border-radius: 18px; font-size: 70px; line-height: 1; opacity: 0;
          box-shadow: 0 10px 22px rgba(0,0,0,0.4); }
    #b1 { top: 404px; background: #FF6B1A; color: #141414; transform: rotate(-4deg); }
    #b2 { top: 512px; left: 170px; background: #F5F0E1; color: #141414; border: 4px solid #141414; transform: rotate(3deg); }
    #sb { position: absolute; left: 120px; top: 640px; width: 252px; padding: 12px 14px 8px; border-radius: 16px; background: #E63B2E; color: #fff;
          box-shadow: 0 0 0 4px #141414, 0 12px 26px rgba(0,0,0,0.45); opacity: 0; }
    #sb .a { font-size: 30px; line-height: 1; font-weight: 800; }
    #sb .b { font-size: 54px; line-height: 0.92; }
""", """
    <div class="bb bn" id="b1">ACHOO!</div>
    <div class="bb bn" id="b2">UHUK!</div>
    <div id="sb"><div class="a sc">tiba-tiba&hellip;</div><div class="b bn">SAKIT<br>BELAKANG?!</div></div>
""", f"""
    tl.fromTo("#b1", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(3)" }}, {r(T['bersin1'] - F - 0.05)});
    tl.fromTo("#b2", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(3)" }}, {r(T['batuk1'] - F - 0.05)});
    tl.fromTo("#sb", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, {r(T['sakit'] - F - 0.45)});
{jolt("#sb", T['sakit'] - F + 0.05, 10)}
""")

# ================================================================== 2. KAITAN DENGAN SPINE? -> YA
F = S["Q"]
add("kaitan", S["Q"], E_["Y"], f"""
    #kc {{ height: 404px; text-align: center; }}
    #kc .a {{ font-size: 32px; line-height: 1.05; color: #F5F0E1; }}
    #kc .sp {{ margin: 8px auto 0; width: 84px; height: 160px; }}
    #kc .b {{ margin-top: 6px; font-size: 96px; line-height: 0.9; color: #FF6B1A; }}
    #ya {{ position: absolute; left: 50%; top: 66px; margin-left: -96px; width: 192px; padding: 8px 0 0; border-radius: 16px; border: 6px solid #FF6B1A;
           background: rgba(21,23,28,0.94); color: #FF6B1A; font-size: 84px; line-height: 1; opacity: 0; }}
""", f"""
    <div class="cd" id="kc"><div class="a sc">Ada kaitan dengan</div><svg class="sp" viewBox="0 0 84 160">{SPINE}</svg><div class="b bn">SPINE?</div>
      <div id="ya" class="bn" data-layout-allow-overlap>YA &#10003;</div></div>
""", f"""
{card_in("#kc", T['kenapa'] - F + 0.5)}
    tl.fromTo("#kc .b", {{ scale: 1.3 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }}, {r(T['spine_q'] - F)});
    tl.fromTo("#ya", {{ opacity: 0, scale: 2, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -6, duration: 0.22, ease: "back.out(2.2)" }}, {r(T['ya'] - F)});
""")

# ================================================================== 3. MASALAH SPINE -> DISC & OTOT MENGECUT
F = S["A1"]
add("masalah", S["A1"], film("A6", 12.86), f"""
    #mc {{ height: 404px; }}
    #mc .tag {{ margin-bottom: 8px; }}
    #mc .it {{ margin-top: 10px; font-size: 50px; line-height: 0.95; opacity: 0; }}
    #mc .it b {{ color: #FF6B1A; font-weight: 400; }}
    #ds {{ position: absolute; left: 16px; top: 14px; width: 220px; opacity: 0; }}
    #ds .v {{ height: 54px; border-radius: 10px; background: #F5F0E1; }}
    #ds .d {{ margin: 6px 14px; height: 40px; border-radius: 20px; background: #FF6B1A; transform-origin: 50% 50%; }}
    #ds .l {{ margin-top: 10px; font-size: 46px; line-height: 0.95; }}
    #ds .m {{ margin-top: 10px; display: flex; gap: 6px; opacity: 0; }}
    #ds .m i {{ flex: 1; height: 30px; border-radius: 8px; background: #E63B2E; transform-origin: 50% 50%; }}
    #ds .l2 {{ margin-top: 8px; font-size: 46px; line-height: 0.95; opacity: 0; }}
""", f"""
    <div class="cd" id="mc"><div class="tag bn" id="mt">MASALAH SPINE</div>
      <div class="it bn" id="i1"><b>1</b> SLIP DISC</div><div class="it bn" id="i2"><b>2</b> DISC BULGE</div><div class="it bn" id="i3"><b>3</b> DISC<br>DEGENERATION</div>
      <div id="ds" data-layout-allow-overlap><div class="v"></div><div class="d"></div><div class="v"></div><div class="l bn">DISC MENGECUT &darr;</div>
        <div class="m"><i></i><i></i><i></i><i></i></div><div class="l2 bn">OTOT MENGECUT &darr;</div></div></div>
""", f"""
{card_in("#mc", 0.1)}
{row_in("#i1", T['slip'] - F - 0.08)}
{row_in("#i2", T['bulge'] - F - 0.08)}
{row_in("#i3", T['degen'] - F - 0.08)}
    tl.to("#mt, #i1, #i2, #i3", {{ opacity: 0, duration: 0.15 }}, {r(T['kecut'] - F - 0.6)});
    tl.fromTo("#ds", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.18 }}, {r(T['kecut'] - F - 0.45)});
    tl.to("#ds .d", {{ scaleY: 0.4, duration: 0.5, ease: "power2.inOut" }}, {r(T['kecut'] - F)});
    tl.fromTo("#ds .m", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15 }}, {r(T['otot'] - F - 0.3)});
    tl.fromTo("#ds .l2", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.18 }}, {r(T['otot'] - F - 0.3)});
    tl.to("#ds .m i", {{ scaleX: 0.7, duration: 0.4, ease: "power2.inOut" }}, {r(T['otot'] - F)});
""")

# ================================================================== 4. GERAKAN MENGEJUT (magnitude)
F = film("A6", 12.86)
add("gegar", F, film("B1", 2.30), """
    #gc { height: 404px; text-align: center; }
    #gc .a { font-size: 44px; line-height: 0.95; }
    #gc .mg { margin-top: 12px; font-size: 140px; line-height: 0.85; color: #FF6B1A; }
    #gc .u { font-size: 30px; line-height: 1; color: #F5F0E1; }
    #gc .w { margin-top: 10px; display: flex; justify-content: center; gap: 8px; }
    #gc .w span { padding: 4px 8px 0; border-radius: 8px; background: #F5F0E1; color: #141414; font-size: 34px; line-height: 1.05; opacity: 0.25; }
    #gc .k { margin-top: 12px; font-size: 32px; line-height: 1.05; color: #fff; opacity: 0; }
""", """
    <div class="cd" id="gc"><div class="a bn">GERAKAN MENGEJUT</div><div class="mg bn" id="mg">0.0</div><div class="u sc">skala gegaran</div>
      <div class="w"><span class="bn" id="gw1">BERSIN</span><span class="bn" id="gw2">BATUK</span></div>
      <div class="k sc" id="kj">= kejutan pada disc</div></div>
""", f"""
{card_in("#gc", 0.05)}
    tl.set("#mg", {{ textContent: "3.1" }}, {r(T['sudden'] - F)});
    tl.set("#mg", {{ textContent: "8.4" }}, {r(T['bersin2'] - F)});
    tl.set("#mg", {{ textContent: "9.1" }}, {r(T['batuk2'] - F)});
    tl.fromTo("#mg", {{ scale: 1.25 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }}, {r(T['bersin2'] - F)});
    tl.fromTo("#mg", {{ scale: 1.25 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }}, {r(T['batuk2'] - F)});
    tl.to("#gw1", {{ opacity: 1, backgroundColor: "#FF6B1A", duration: 0.1 }}, {r(T['bersin2'] - F)});
    tl.to("#gw2", {{ opacity: 1, backgroundColor: "#FF6B1A", duration: 0.1 }}, {r(T['batuk2'] - F)});
{jolt("#gc", T['bersin2'] - F, 10)}
{jolt("#gc", T['batuk2'] - F, 10)}
    tl.fromTo("#kj", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.2 }}, {r(T['kejut'] - F)});
""")

# ================================================================== 5. APA AKAN JADI? (aftershocks)
F = film("B1", 2.30)
BARS = [("b1", "RADANG", T["radang"]), ("b2", "SENSITIF", T["sensitif"]), ("b3", "TEKANAN", T["tekan"])]
bh, bj = [], []
for bid, lab, t_ in BARS:
    bh.append(f'<div class="br" id="{bid}"><div class="l bn">{lab} <b>&uarr;</b></div><div class="tk"><i></i></div></div>')
    bj += [row_in(f"#{bid}", t_ - F - 0.15),
           f'    tl.fromTo("#{bid} i", {{ scaleX: 0.15 }}, {{ scaleX: 0.92, duration: 0.6, ease: "power2.out" }}, {r(t_ - F)});']
add("susulan", F, E_["B3"], f"""
    #sc2 {{ height: 404px; }}
    #sc2 .h {{ font-size: 52px; line-height: 0.95; }}
    .br {{ margin-top: 16px; opacity: 0; }}
    .br .l {{ font-size: 44px; line-height: 1; }}
    .br .l b {{ font-weight: 400; color: #E63B2E; }}
    .br .tk {{ margin-top: 4px; height: 22px; border-radius: 11px; background: rgba(245,240,225,0.18); overflow: hidden; }}
    .br .tk i {{ display: block; height: 100%; background: linear-gradient(90deg, #FF6B1A, #E63B2E); transform-origin: 0 50%; }}
""", f"""
    <div class="cd" id="sc2"><div class="h bn">APA AKAN<br>JADI?</div>{''.join(bh)}</div>
""", f"""
{card_in("#sc2", T['apa'] - F - 0.1)}
{chr(10).join(bj)}
""")

# ================================================================== 6. SIMPTOM
F = S["B4"]
SYM = [("s1", "SAKIT TURUN<br>KE KAKI", T["kaki"]), ("s2", "SEMUT-SEMUT", T["semut"]), ("s3", "GIGIT-GIGIT /<br>CUCUK-CUCUK", T["cucuk"])]
add("simptom", S["B4"], E_["B4"], f"""
    #sy {{ height: 404px; }}
    #sy .tag {{ background: #E63B2E; color: #fff; }}
    #sy .lg {{ position: absolute; right: 10px; top: 8px; }}
    .sy {{ margin-top: 14px; display: flex; gap: 10px; align-items: flex-start; font-size: 44px; line-height: 0.95; opacity: 0; }}
    .sy i {{ flex: none; margin-top: 6px; width: 22px; height: 22px; border-radius: 50%; background: #FF6B1A; }}
""", f"""
    <div class="cd" id="sy"><div class="tag bn">SIMPTOM</div>
      {''.join(f'<div class="sy bn" id="{sid}"><i></i><span>{lab}</span></div>' for sid, lab, _ in SYM)}</div>
""", f"""
{card_in("#sy", T['bersin3'] - F)}
{chr(10).join(row_in('#' + sid, t_ - F - 0.08) for sid, _, t_ in SYM)}
""")

# ================================================================== 7. SARAF TERTEKAN
F = S["C1"]
add("saraf", S["C1"], E_["C1"], """
    #sf { height: 404px; text-align: center; }
    #sf .h { font-size: 60px; line-height: 0.9; }
    #sf .h b { font-weight: 400; color: #FF6B1A; }
    #sf .dg { position: relative; margin: 20px auto 0; width: 200px; height: 200px; }
    #sf .v1, #sf .v2 { position: absolute; left: 20px; width: 160px; height: 62px; border-radius: 12px; background: #F5F0E1; }
    #sf .v1 { top: 0; }
    #sf .v2 { top: 138px; }
    #sf .nv { position: absolute; left: 0; top: 88px; width: 200px; height: 24px; border-radius: 12px; background: #FFD23F; transform-origin: 50% 50%; }
""", """
    <div class="cd" id="sf"><div class="h bn">SARAF<br><b>TERTEKAN</b></div>
      <div class="dg"><div class="v1"></div><div class="nv"></div><div class="v2"></div></div></div>
""", f"""
{card_in("#sf", 0.08)}
    tl.to("#sf .v1", {{ y: 22, duration: 0.3, ease: "power2.in" }}, {r(T['compress'] - F)});
    tl.to("#sf .v2", {{ y: -22, duration: 0.3, ease: "power2.in" }}, {r(T['compress'] - F)});
    tl.to("#sf .nv", {{ scaleY: 0.5, backgroundColor: "#E63B2E", duration: 0.3, ease: "power2.in" }}, {r(T['compress'] - F)});
    tl.fromTo("#sf .nv", {{ scaleX: 1 }}, {{ scaleX: 1.06, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut", immediateRender: false }}, {r(T['nerve'] - F)});
""")

# ================================================================== 8. JANGAN TAKUT + CTA
F = S["C2"]
add("cta", S["C2"], E_["C6"], """
    #ct { height: 404px; text-align: center; }
    #ct .a { font-size: 62px; line-height: 0.9; color: #FF6B1A; }
    #ct .pl { margin-top: 16px; padding: 12px 10px 10px; border-radius: 14px; background: #F5F0E1; color: #141414; opacity: 0; }
    #ct .pl img { width: 52px; height: 52px; }
    #ct .pl .t { margin-top: 6px; font-size: 36px; line-height: 0.95; }
    #ct .ok { margin-top: 12px; font-size: 30px; line-height: 1.05; opacity: 0; }
    #ct .ok b { color: #FF6B1A; }
""", """
    <div class="cd" id="ct"><div class="a bn">JANGAN<br>TAKUT</div>
      <div class="pl"><img src="assets/logo_urban.png" alt=""><div class="t bn">URBAN SPORTS<br>&amp; REHAB CENTRE</div></div>
      <div class="ok sc"><b>&#10003;</b> Pasukan kami sedia membantu</div></div>
""", f"""
{card_in("#ct", T['takut'] - F - 0.1)}
    tl.fromTo("#ct .pl", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(2)" }}, {r(T['urban'] - F - 0.15)});
    tl.fromTo("#ct .ok", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.2 }}, {r(T['pasukan'] - F)});
""")

# ================================================================== 9. CAPTIONS (left column, from y 826)
for name, (k0, k1, chunks) in CAP_RUNS.items():
    a0, a1 = S[k0], E_[k1]
    times = [film(k, s) for k, s, _ in chunks] + [a1]
    body, js = [], []
    for j, (_, _, txt) in enumerate(chunks):
        a, b = r(max(0, times[j] - a0)), r(times[j + 1] - a0)
        body.append(f'    <div class="cpn sc" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 14, clipPath: "inset(0 0 100% 0)" }}, {{ y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps_{name}", a0, a1, """
    .cpn { position: absolute; left: 120px; top: 826px; width: 252px; opacity: 0; }
    .cpn span { display: block; padding: 10px 14px 10px 16px; border-radius: 12px; background: rgba(21,23,28,0.9); border-left: 6px solid #FF6B1A;
                font-weight: 800; font-size: 36px; line-height: 1.08; color: #fff; }
    .cpn em { font-style: normal; color: #FF8A45; }
""", "\n".join(body), "\n".join(js))

# ================================================================== 10. END CARD
add("endcard", BODY, TOTAL, """
    #bg { position: absolute; inset: 0; background: repeating-linear-gradient(90deg, rgba(20,20,20,0.07) 0 2px, transparent 2px 60px),
          repeating-linear-gradient(0deg, rgba(20,20,20,0.05) 0 2px, transparent 2px 60px), #F5F0E1; }
    #fl { position: absolute; left: 148px; top: 330px; width: 740px; height: 120px; }
    #fl path { stroke-dasharray: 1200; stroke-dashoffset: 1200; }
    .ec { position: absolute; left: 148px; width: 740px; text-align: center; color: #141414; }
    #e1 { top: 470px; font-size: 110px; line-height: 0.9; opacity: 0; }
    #e1 b { font-weight: 400; color: #D9530C; }
    #e2 { top: 590px; font-size: 40px; font-weight: 800; opacity: 0; }
    #e3 { top: 680px; opacity: 0; }
    #e3 span { display: inline-flex; align-items: center; gap: 14px; padding: 10px 26px 8px 12px; border-radius: 16px; background: #15171C; color: #fff; font-size: 44px; }
    #e3 img { width: 60px; height: 60px; border-radius: 10px; background: #fff; }
    #e4 { top: 790px; opacity: 0; }
    #e4 span { display: inline-block; padding: 12px 30px 6px; border-radius: 40px; background: #FF6B1A; color: #141414; font-size: 54px; white-space: nowrap;
               box-shadow: 0 10px 24px rgba(0,0,0,0.25); }
    #e5 { top: 900px; font-size: 34px; font-weight: 700; color: #3A3A3A; opacity: 0; }
""", f"""
    <div id="bg"></div>
    <svg id="fl" viewBox="0 0 740 120"><path d="M0 60 L250 60 L270 20 L290 100 L310 40 L330 75 L350 60 L740 60" fill="none" stroke="#141414" stroke-width="5" stroke-linejoin="round"/></svg>
    <div class="ec bn" id="e1">GEGARAN? <b>STABIL</b></div>
    <div class="ec sc" id="e2">Rawat punca sakit belakang anda.</div>
    <div class="ec bn" id="e3"><span><img src="assets/logo_urban.png" alt="">URBAN SPORTS &amp; REHAB CENTRE</span></div>
    <div class="ec bn" id="e4"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec sc" id="e5">Taman Mount Austin, Johor Bahru &middot; link di bio</div>
""", f"""
    tl.fromTo("#bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0);
    tl.to("#fl path", {{ strokeDashoffset: 0, duration: 0.9, ease: "power1.inOut" }}, 0.15);
    tl.fromTo("#e1", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, 0.55);
    tl.fromTo("#e2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.7);
    tl.fromTo("#e3", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)" }}, 0.8);
    tl.fromTo("#e4", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 0.9);
    tl.fromTo("#e5", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.0);
    tl.to("#e4 span", {{ scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 2.3);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), few and quiet
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("pop", T["bersin1"], 0.12), ("pop", T["batuk1"], 0.1), ("alert", T["sakit"] - 0.4, 0.12),
        ("ping", T["ya"], 0.08), ("pop", T["slip"], 0.08), ("pop", T["bulge"], 0.08), ("pop", T["degen"], 0.08),
        ("thud", T["bersin2"], 0.16), ("thud", T["batuk2"], 0.14), ("alert", T["apa"], 0.1),
        ("swipe", T["radang"], 0.08), ("swipe", T["sensitif"], 0.08), ("swipe", T["tekan"], 0.08),
        ("pop", T["kaki"], 0.08), ("thud", T["compress"], 0.12), ("ping", T["pasukan"], 0.08)]
CLIP_CH = [k for i, k in enumerate(ORDER) if i > 0 and SEG[k]["clip"] != SEG[ORDER[i - 1]]["clip"]]
CUES += [("quake", S[k], 0.14) for k in CLIP_CH]
CUES += [("whoosh_a", BODY, 0.12), ("twinkle", BODY + 1.1, 0.08)]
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
HEADS = {"WA0025": (450, 378, 870, 900), "WA0026": (517, 326, 866, 830), "WA0027": (500, 229, 890, 850), "WA0028": (480, 262, 878, 760)}
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    hx0, hy0, hx1, hy1 = HEADS[s["clip"]]
    first_of_clip = i == 0 or SEG[ORDER[i - 1]]["clip"] != s["clip"]
    last_of_clip = i == len(ORDER) - 1 or SEG[ORDER[i + 1]]["clip"] != s["clip"]
    n_in_clip = sum(1 for kk in ORDER[:i] if SEG[kk]["clip"] == s["clip"])
    zoom = 1.07 if n_in_clip % 2 else 1.0
    vids.append(f'''      <div id="w{i}" class="vw"><div id="p{i}" class="pi" style="transform-origin: {(hx0 + hx1) // 2}px {max(0, hy0)}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div></div>''')
    js.append(f'tl.fromTo("#p{i}", {{ scale: {zoom} }}, {{ scale: {r(zoom + 0.02)}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if first_of_clip and i > 0:     # tremor in
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.06, filter: "blur(12px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.26, ease: "power2.out" }}, {s["start"]});')
        js.append(f'tl.fromTo("#w{i}", {{ x: 0 }}, {{ keyframes: [{{ x: -22, duration: 0.04 }}, {{ x: 18, duration: 0.05 }}, {{ x: -10, duration: 0.05 }}, '
                  f'{{ x: 5, duration: 0.05 }}, {{ x: 0, duration: 0.05 }}] }}, {s["start"]});')
    if last_of_clip and i < len(ORDER) - 1:   # tremor out
        a = r(s["start"] + s["dur"] - 0.16)
        js.append(f'tl.to("#w{i}", {{ scale: 1.06, filter: "blur(12px)", duration: 0.16, ease: "power2.in" }}, {a});')
        js.append(f'tl.to("#w{i}", {{ keyframes: [{{ x: 16, duration: 0.04 }}, {{ x: -20, duration: 0.05 }}, {{ x: 14, duration: 0.04 }}, {{ x: 0, duration: 0.03 }}] }}, {a});')
    if i == len(ORDER) - 1:
        js.append(f'tl.to("#w{i}", {{ scale: 1.06, filter: "blur(14px) brightness(1.3)", duration: 0.25, ease: "power2.in" }}, {r(s["start"] + s["dur"] - 0.25)});')

QUIET = 0.06
pts_ = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.3), "v": 0.8}, {"t": r(TOTAL - 0.9), "v": 0.8}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts_}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/pamgaea.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #15171C; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw, .pi {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      .vw {{ z-index: 1; }}
      .pi video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid #FF6B1A; }}
      #wm {{ position: absolute; left: 600px; top: 1700px; z-index: 10; font: 400 52px BN, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("beats", T)

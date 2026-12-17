"""HyperFrames project generator: "Jangan abaikan sakit" (Ms Yamuna, Urban Sports & Rehab Centre).

Source: four phone clips (Drive folder 1ImYlf9zD4ppmtC8THbaKDmqlawvhkYF1, "Ms yamuna 3"), the physio (blue scrubs, long
hair) seated in front of the clinic sign and a spine model. All 720x1280 portrait (three are stored 1280x720 with -90 deg
rotation). Each clip is a separate closing line, so the edit strings them into one message.

Transcript (faster-whisper large-v3; WA0018 is English, language=ms translated it to "belajar keras / belajar bijak"):
- WA0016: "Tapi kena ingat, sakit ni tidak boleh di-ignore. So, untuk rawat sakit ni, kita mesti kena cari profesional.
  So, untuk sakit ni, tolong datang ke kita."
- WA0017: "So, remember, always you have to seek for a professional advice. Kalau anda berada di Johor Bahru, datang ke
  Urban Sports & Rehab Centre. Kami sedia membantu anda. So, jangan tunggu atau jangan berada dalam sakit sepanjang[...]"
- WA0018: "So remember, not just train hard but train smart. Thank you."
- WA0019: "Kita periksa dulu dan akan bantu anda untuk return to sport atau ke gym. Thank you."

Edit (repeats cut):
- "seek professional advice" (WA0017, English) repeats "cari profesional" (WA0016), so it is dropped.
- "tolong datang ke kita" (WA0016) repeats the CTA in WA0017, so it is dropped.
- The trailing "sepanjang" (cut off), "Thank you" and "Terima kasih" are dropped.
Order: hook "sakit tak boleh di-ignore" -> "jangan tunggu" -> "cari profesional" -> "periksa, return to sport" ->
"train hard, train smart" -> CTA. Every cut changes clip, so every cut gets a whip-pan transition.

Look (new): "Papan Tanda Jalan", Malaysian road signs.
- Hook: a yellow diamond warning sign "SAKIT" + a red prohibitory sign with "IGNORE" struck through.
- "Jangan tunggu": a no-stopping sign (blue disc, red ring, red X) + a white plate "JANGAN TUNGGU".
- "Cari profesional": a green direction sign "RAWAT SAKIT" with an arrow to a white "PROFESIONAL" plate.
- "Periksa dulu": a green gantry, "1 PERIKSA DULU", then two exit tabs "RETURN TO SPORT" and "GYM".
- "Train smart": a white plate "Bukan sekadar LATIH KERAS" and a green plate "tapi LATIH BIJAK".
- CTA: a blue town sign "JOHOR BAHRU" with the clinic plate and arrow.
- End card: asphalt with lane markings and a sign stack (clinic, WhatsApp, location).
Palette: asphalt #1E2023, sign yellow #FFC20E, sign green #00704A, sign blue #0B4EA2, red #D7262E, white #FFFFFF.
Fonts (not used before): Overpass (signs, captions), Overpass Mono (small tags).

Heads (track_*.json, HeadSeg every 0.5 s; her long hair makes the boxes tall):
- WA0016: x 154-687, y 664-1504
- WA0017: x 132-645, y 666-1510
- WA0018: x 217-677, y 782-1504
- WA0019: x 175-683, y 781-1544
Graphics: top band y 296-530 (WA0016/17) or 296-650 (WA0018/19). Captions: y 548-650 or y 670-774.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
EDIT = [("HK", "WA0016", 0.60, 3.66), ("A", "WA0017", 9.82, 13.28), ("B", "WA0016", 3.92, 7.52),
        ("C", "WA0019", 0.00, 4.96), ("D", "WA0018", 0.36, 4.50), ("E", "WA0017", 4.00, 9.40)]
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


T_SAKIT, T_TAKBOLEH, T_IGNORE = film("HK", 1.18), film("HK", 1.94), film("HK", 2.92)
T_JANGAN, T_TUNGGU, T_DSAKIT = film("A", 9.88), film("A", 10.26), film("A", 12.62)
T_RAWAT, T_CARI, T_PRO = film("B", 4.82), film("B", 6.06), film("B", 6.84)
T_PERIKSA, T_RETURN, T_GYM = film("C", 0.28), film("C", 2.98), film("C", 4.48)
T_NOT, T_HARD, T_BUT, T_SMART = film("D", 1.30), film("D", 2.78), film("D", 3.34), film("D", 4.04)
T_JB, T_URBAN, T_SEDIA = film("E", 5.30), film("E", 6.80), film("E", 8.08)

LOW_CAP = {"C", "D"}          # WA0018/19 heads start lower: graphics may reach y 650, captions at 670
CAPS = {
    "A": [(9.82, "<em>Jangan tunggu</em>,"), (11.04, "atau jangan berada<br>dalam <em>sakit</em>.")],
    "B": [(3.92, "Untuk rawat sakit ni, kita mesti<br>kena cari <em>profesional</em>.")],
    "C": [(0.00, "Kita <em>periksa</em> dulu"), (0.98, "dan akan bantu anda untuk<br><em>return to sport</em> atau ke <em>gym</em>.")],
    "D": [(0.36, "Ingat, bukan sekadar <em>train hard</em>,<br>tapi <em>train smart</em>.")],
    "E": [(4.00, "Kalau anda berada di <em>Johor Bahru</em>,"), (6.00, "datang ke <em>Urban Sports<br>&amp; Rehab Centre</em>."),
          (8.04, "Kami <em>sedia membantu</em> anda.")],
}

# ------------------------------------------------------------------ look
ROOT_CSS = "--as: #1E2023; --yl: #FFC20E; --gn: #00704A; --bl: #0B4EA2; --rd: #D7262E; --wt: #FFFFFF;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("OV", "overpass", (600, 700, 800, 900)), ("OM", "overpass-mono", (700,))) for w in ws)
BASE_CSS = """
    .ov { font-family: 'OV', sans-serif; font-weight: 800; }
    .om { font-family: 'OM', monospace; font-weight: 700; letter-spacing: 0.06em; }
    .sg { border-radius: 18px; box-shadow: 0 14px 30px rgba(0,0,0,0.45); }
    .sg-g { background: #00704A; border: 5px solid #fff; outline: 4px solid #00704A; color: #fff; }
    .sg-b { background: #0B4EA2; border: 5px solid #fff; outline: 4px solid #0B4EA2; color: #fff; }
    .sg-w { background: #fff; border: 6px solid #111; color: #111; }
"""
ARR_UP = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2l8 9h-5v11H9V11H4z" fill="{c}"/></svg>'
ARR_UR = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M7 4h13v13l-4.6-4.6L7.8 20 4 16.2l7.6-7.6z" fill="{c}"/></svg>'
ARR_R = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M22 12l-9 8v-5H2V9h11V4z" fill="{c}"/></svg>'
PIN = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 22s7-7.2 7-12.5A7 7 0 0 0 5 9.5C5 14.8 12 22 12 22z" fill="{c}"/><circle cx="12" cy="9.5" r="2.8" fill="#0B4EA2"/></svg>'
CHECK = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="{c}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
DUMB = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M2 10v4M5 7v10M19 7v10M22 10v4M5 12h14" stroke="{c}" stroke-width="2.8" stroke-linecap="round"/></svg>'
BULB = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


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


def drop(sel, at, rot=0):
    """sign swinging in on its post: drop from above with a small swing"""
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, y: -60, rotation: {rot - 8} }}, {{ opacity: 1, y: 0, rotation: {rot}, duration: 0.32, ease: "back.out(2.4)" }}, {r(at)});')


# ================================================================== 1. HOOK (band y 296-650, no captions: the signs say it)
F0 = S["HK"]
add("hook", S["HK"], E_["HK"], """
    #k1 { position: absolute; left: 134px; top: 298px; width: 768px; text-align: center; opacity: 0; }
    #k1 span { display: inline-block; padding: 6px 24px 8px; border-radius: 14px; background: rgba(30,32,35,0.92); font-size: 42px; color: #fff;
               box-shadow: inset 0 -5px 0 #FFC20E; }
    #dm { position: absolute; left: 196px; top: 402px; width: 176px; height: 176px; transform-origin: 50% 50%; opacity: 0; }
    #dm .sq { position: absolute; inset: 0; background: #FFC20E; border: 9px solid #111; border-radius: 16px; transform: rotate(45deg);
              box-shadow: 0 0 0 5px #FFC20E, 0 16px 30px rgba(0,0,0,0.45); }
    #dm .in { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #111; }
    #dm .in b { font-size: 50px; line-height: 1; font-weight: 900; letter-spacing: 0.02em; }
    #dm .in .ex { font-size: 56px; margin-bottom: 2px; }
    #tb { position: absolute; left: 420px; top: 456px; width: 150px; text-align: center; font-size: 34px; line-height: 1.05; opacity: 0;
          text-shadow: 0 3px 10px rgba(0,0,0,0.8); }
    #tb span { display: inline-block; padding: 8px 10px; border-radius: 12px; background: rgba(30,32,35,0.88); }
    #ng { position: absolute; left: 600px; top: 372px; width: 236px; height: 236px; border-radius: 50%; background: #fff; border: 24px solid #D7262E;
          display: flex; align-items: center; justify-content: center; box-shadow: 0 16px 30px rgba(0,0,0,0.45); opacity: 0; }
    #ng b { font-size: 46px; color: #111; font-weight: 900; }
    #ng i { position: absolute; left: 50%; top: 50%; width: 220px; height: 22px; margin: -11px 0 0 -110px; background: rgba(215,38,46,0.82); border-radius: 4px;
            transform: rotate(-45deg) scaleX(0); }
""", f"""
    <div id="k1" class="ov"><span>Kena ingat,</span></div>
    <div id="dm"><div class="sq"></div><div class="in ov"><b class="ex">!</b><b>SAKIT</b></div></div>
    <div id="tb" class="ov"><span>tak<br>boleh</span></div>
    <div id="ng"><b class="ov">IGNORE</b><i></i></div>
""", f"""
    tl.fromTo("#k1", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.18, ease: "power3.out" }}, 0.04);
{drop("#dm", T_SAKIT - F0 - 0.06)}
    tl.fromTo("#tb", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "back.out(2)" }}, {r(T_TAKBOLEH - F0 - 0.04)});
    tl.fromTo("#ng", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "power4.in" }}, {r(T_IGNORE - F0 - 0.2)});
    tl.to("#ng i", {{ scaleX: 1, duration: 0.18, ease: "power3.out" }}, {r(T_IGNORE - F0 + 0.06)});
    tl.fromTo("#ng", {{ x: -8 }}, {{ x: 0, duration: 0.3, ease: "elastic.out(1, 0.3)", immediateRender: false }}, {r(T_IGNORE - F0)});
    tl.fromTo("#dm", {{ rotation: 0 }}, {{ rotation: 4, duration: 0.5, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }}, {r(T_SAKIT - F0 + 0.4)});
""", z=7)

# ================================================================== 2. JANGAN TUNGGU (band y 296-530)
FA = S["A"]
add("tunggu", S["A"], E_["A"], """
    #ns { position: absolute; left: 150px; top: 312px; width: 206px; height: 206px; border-radius: 50%; background: #0B4EA2; border: 22px solid #D7262E;
          box-shadow: 0 0 0 5px #fff, 0 16px 30px rgba(0,0,0,0.45); opacity: 0; overflow: hidden; }
    #ns i { position: absolute; left: 50%; top: 50%; width: 220px; height: 20px; margin: -10px 0 0 -110px; background: #D7262E; }
    #jt { position: absolute; left: 392px; top: 322px; width: 488px; height: 186px; padding: 16px 20px; text-align: center; opacity: 0; }
    #jt .a { font-size: 36px; line-height: 1; font-weight: 800; color: #D7262E; letter-spacing: 0.1em; }
    #jt .b { margin-top: 8px; font-size: 92px; line-height: 1; font-weight: 900; letter-spacing: 0.01em; }
""", f"""
    <div id="ns"><i style="transform: rotate(45deg);"></i><i style="transform: rotate(-45deg);"></i></div>
    <div id="jt" class="sg sg-w ov"><div class="a">JANGAN</div><div class="b">TUNGGU</div></div>
""", f"""
{drop("#ns", T_JANGAN - FA - 0.1)}
    tl.fromTo("#jt", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.22, ease: "power3.out" }}, {r(T_TUNGGU - FA - 0.1)});
    tl.fromTo("#jt .b", {{ scale: 1.25 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)" }}, {r(T_TUNGGU - FA - 0.06)});
    tl.fromTo("#ns", {{ scale: 1 }}, {{ scale: 1.12, duration: 0.14, yoyo: true, repeat: 1, ease: "sine.inOut", immediateRender: false }}, {r(T_DSAKIT - FA)});
""", z=7)

# ================================================================== 3. CARI PROFESIONAL (green direction sign, y 300-530)
FB = S["B"]
add("pro", S["B"], E_["B"], f"""
    #gs {{ position: absolute; left: 144px; top: 304px; width: 740px; height: 222px; padding: 16px 26px; opacity: 0; }}
    #gs .r1 {{ display: flex; align-items: center; gap: 16px; font-size: 54px; line-height: 1; font-weight: 900; }}
    #gs .r1 .t {{ padding: 4px 14px 2px; border: 4px solid #fff; border-radius: 10px; font-size: 30px; }}
    #gs .r2 {{ margin-top: 18px; display: flex; align-items: center; gap: 18px; }}
    #gs .ar {{ width: 92px; height: 92px; opacity: 0.35; }}
    #gs .pl {{ padding: 8px 24px 4px; border-radius: 12px; background: #fff; color: #00704A; font-size: 72px; line-height: 1; font-weight: 900; opacity: 0; }}
""", f"""
    <div id="gs" class="sg sg-g ov">
      <div class="r1"><span class="t om">RAWAT</span>SAKIT</div>
      <div class="r2"><div class="ar">{ARR_R.format(s=92, c='#fff')}</div><div class="pl">PROFESIONAL</div></div>
    </div>
""", f"""
    tl.fromTo("#gs", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "back.out(1.8)" }}, {r(T_RAWAT - FB - 0.55)});
    tl.to("#gs .ar", {{ opacity: 1, duration: 0.04 }}, {r(T_CARI - FB)});
    tl.to("#gs .ar", {{ opacity: 0.35, duration: 0.04 }}, {r(T_CARI - FB + 0.18)});
    tl.to("#gs .ar", {{ opacity: 1, duration: 0.04 }}, {r(T_CARI - FB + 0.35)});
    tl.to("#gs .ar", {{ opacity: 0.35, duration: 0.04 }}, {r(T_CARI - FB + 0.52)});
    tl.to("#gs .ar", {{ opacity: 1, duration: 0.04 }}, {r(T_CARI - FB + 0.68)});
    tl.fromTo("#gs .pl", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.2, ease: "power3.out" }}, {r(T_PRO - FB - 0.12)});
    tl.fromTo("#gs .pl", {{ scale: 1.18 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }}, {r(T_PRO - FB + 0.08)});
""", z=7)

# ================================================================== 4. PERIKSA -> EXITS (gantry, y 300-650)
FC = S["C"]
add("exit", S["C"], E_["C"], f"""
    #gt {{ position: absolute; left: 144px; top: 304px; width: 740px; height: 340px; padding: 18px 22px; opacity: 0; }}
    #gt .r1 {{ display: flex; align-items: center; gap: 18px; font-size: 60px; line-height: 1; font-weight: 900; }}
    #gt .n {{ width: 70px; height: 70px; border-radius: 50%; background: #fff; color: #00704A; display: flex; align-items: center; justify-content: center;
              font-size: 46px; }}
    .ex {{ position: absolute; top: 118px; width: 330px; height: 188px; border-radius: 12px; border: 4px solid #fff; padding: 0 14px; opacity: 0; }}
    #x1 {{ left: 18px; }}
    #x2 {{ left: 374px; }}
    .ex .tg {{ position: absolute; left: 14px; top: -4px; padding: 6px 12px 4px; border-radius: 0 0 10px 10px; background: #FFC20E; color: #111; font-size: 28px; }}
    .ex .ar {{ position: absolute; right: 12px; top: 12px; }}
    .ex .t {{ position: absolute; left: 16px; bottom: 16px; font-size: 52px; line-height: 0.98; font-weight: 900; }}
""", f"""
    <div id="gt" class="sg sg-g ov">
      <div class="r1"><span class="n">1</span>PERIKSA DULU</div>
      <div class="ex" id="x1"><span class="tg om">KELUAR 2</span><span class="ar">{ARR_UR.format(s=64, c='#fff')}</span><div class="t">RETURN<br>TO SPORT</div></div>
      <div class="ex" id="x2"><span class="tg om">KELUAR 3</span><span class="ar">{ARR_UR.format(s=64, c='#fff')}</span><div class="t">GYM</div></div>
    </div>
""", f"""
    tl.fromTo("#gt", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.24, ease: "back.out(1.8)" }}, 0.08);
    tl.fromTo("#gt .n", {{ scale: 0 }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)" }}, {r(T_PERIKSA - FC)});
    tl.fromTo("#x1", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power3.out" }}, {r(T_RETURN - FC - 0.1)});
    tl.fromTo("#x1 .ar", {{ x: -10, y: 10 }}, {{ x: 0, y: 0, duration: 0.3, ease: "back.out(3)" }}, {r(T_RETURN - FC)});
    tl.fromTo("#x2", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power3.out" }}, {r(T_GYM - FC - 0.3)});
    tl.fromTo("#x2 .ar", {{ x: -10, y: 10 }}, {{ x: 0, y: 0, duration: 0.3, ease: "back.out(3)" }}, {r(T_GYM - FC - 0.2)});
""", z=7)

# ================================================================== 5. TRAIN HARD / TRAIN SMART (y 300-650)
FD = S["D"]
add("smart", S["D"], E_["D"], f"""
    .pt {{ position: absolute; top: 330px; width: 360px; height: 290px; padding: 18px 16px; text-align: center; opacity: 0; }}
    #p1 {{ left: 144px; }}
    #p2 {{ left: 524px; }}
    .pt .a {{ font-size: 32px; line-height: 1; font-weight: 700; }}
    .pt .ic {{ margin-top: 10px; height: 76px; display: flex; justify-content: center; }}
    .pt .b {{ margin-top: 10px; font-size: 56px; line-height: 0.98; font-weight: 900; }}
    #p1 .b {{ color: #111; }}
    #p2 .ok {{ position: absolute; right: -22px; top: -22px; width: 64px; height: 64px; border-radius: 50%; background: #FFC20E; border: 4px solid #fff;
               display: flex; align-items: center; justify-content: center; opacity: 0; }}
""", f"""
    <div class="pt sg sg-w ov" id="p1"><div class="a">Bukan sekadar</div><div class="ic">{DUMB.format(s=76, c='#111')}</div><div class="b">LATIH<br>KERAS</div></div>
    <div class="pt sg sg-g ov" id="p2"><div class="a">tapi</div><div class="ic">{BULB.format(s=76, c='#fff')}</div><div class="b">LATIH<br>BIJAK</div>
      <div class="ok" data-layout-allow-overlap>{CHECK.format(s=40, c='#111')}</div></div>
""", f"""
{drop("#p1", T_NOT - FD - 0.06, -3)}
{drop("#p2", T_BUT - FD - 0.06, 2)}
    tl.fromTo("#p2 .ok", {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {r(T_SMART - FD)});
    tl.to("#p1", {{ opacity: 0.6, duration: 0.2 }}, {r(T_SMART - FD)});
""", z=7)

# ================================================================== 6. CTA (blue town sign, y 300-530)
FE = S["E"]
add("cta", S["E"], E_["E"], f"""
    #bs {{ position: absolute; left: 144px; top: 304px; width: 740px; height: 222px; padding: 14px 22px; opacity: 0; }}
    #bs .r1 {{ display: flex; align-items: center; gap: 12px; white-space: nowrap; font-size: 46px; line-height: 1; font-weight: 900; letter-spacing: 0.02em; }}
    #bs .pl {{ margin-top: 16px; display: flex; align-items: center; gap: 14px; padding: 10px 16px; border-radius: 12px; background: #fff; color: #0B4EA2; opacity: 0; }}
    #bs .pl img {{ width: 62px; height: 62px; }}
    #bs .pl .t {{ font-size: 34px; line-height: 1; font-weight: 900; white-space: nowrap; }}
    #bs .pl .ar {{ margin-left: auto; }}
    #ok {{ margin-left: auto; padding: 8px 14px 4px; border-radius: 10px; background: #FFC20E; color: #111; font-size: 28px; line-height: 1;
           transform: rotate(3deg); box-shadow: 0 8px 18px rgba(0,0,0,0.4); opacity: 0; white-space: nowrap; }}
""", f"""
    <div id="bs" class="sg sg-b ov">
      <div class="r1">{PIN.format(s=52, c='#fff')}JOHOR BAHRU<span id="ok" class="om">SEDIA BANTU &#10003;</span></div>
      <div class="pl"><img src="assets/logo_urban.png" alt=""><span class="t">Urban Sports &amp; Rehab Centre</span><span class="ar">{ARR_UP.format(s=56, c='#0B4EA2')}</span></div>
    </div>
""", f"""
    tl.fromTo("#bs", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "back.out(1.8)" }}, {r(T_JB - FE - 0.9)});
    tl.fromTo("#bs .r1", {{ scale: 1.12 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }}, {r(T_JB - FE)});
    tl.fromTo("#bs .pl", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.22, ease: "power3.out" }}, {r(T_URBAN - FE - 0.12)});
    tl.fromTo("#ok", {{ opacity: 0, scale: 1.6 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2.2)" }}, {r(T_SEDIA - FE)});
""", z=7)

# ================================================================== 7. CAPTIONS
for k, chunks in CAPS.items():
    top = 670 if k in LOW_CAP else 548
    times = [film(k, a) for a, _ in chunks] + [E_[k]]
    body, js = [], []
    for j, (_, txt) in enumerate(chunks):
        a, b = r(max(0, times[j] - S[k])), r(times[j + 1] - S[k])
        body.append(f'    <div class="cpn ov" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 14, clipPath: "inset(0 0 100% 0)" }}, {{ y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps{k}", S[k], E_[k], f"""
    .cpn {{ position: absolute; left: 148px; top: {top}px; width: 740px; text-align: center; opacity: 0; }}
    .cpn span {{ display: inline-block; padding: 8px 22px 10px; border-radius: 12px; background: rgba(30,32,35,0.9);
                border-bottom: 5px dashed #FFC20E; font-weight: 700; font-size: 36px; line-height: 1.16; color: #fff; white-space: nowrap; }}
    .cpn em {{ font-style: normal; color: #FFC20E; }}
""", "\n".join(body), "\n".join(js), z=7)

# ================================================================== 8. END CARD
add("endcard", BODY, TOTAL, f"""
    #bg {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 48% 30%, #34373C 0%, #1E2023 55%, #121315 100%); }}
    #ln {{ position: absolute; left: 512px; top: -200px; width: 14px; height: 2400px;
           background: repeating-linear-gradient(180deg, #FFC20E 0 90px, transparent 90px 170px); opacity: 0.55; }}
    .eg {{ position: absolute; left: 148px; width: 740px; }}
    #e1 {{ top: 300px; height: 230px; padding: 18px 24px; text-align: center; opacity: 0; }}
    #e1 .a {{ font-size: 40px; font-weight: 800; }}
    #e1 .b {{ margin-top: 12px; display: flex; align-items: center; justify-content: center; gap: 16px; font-size: 64px; line-height: 1; font-weight: 900; }}
    #e1 img {{ width: 78px; height: 78px; border-radius: 12px; background: #fff; }}
    #e2 {{ top: 570px; text-align: center; opacity: 0; }}
    #e2 span {{ display: inline-block; padding: 14px 30px 10px; border-radius: 14px; background: #fff; color: #111; border: 6px solid #111; font-size: 52px;
               font-weight: 900; white-space: nowrap; box-shadow: 0 14px 30px rgba(0,0,0,0.45); }}
    #e3 {{ top: 700px; display: flex; align-items: center; justify-content: center; gap: 12px; font-size: 38px; font-weight: 700; color: #fff; opacity: 0; }}
    #e4 {{ top: 790px; text-align: center; opacity: 0; }}
    #e4 span {{ display: inline-block; padding: 10px 24px 6px; border-radius: 12px; background: #FFC20E; color: #111; font-size: 40px; font-weight: 900; }}
""", f"""
    <div id="bg"></div><div id="ln" data-layout-allow-overflow></div>
    <div class="eg sg sg-g ov" id="e1"><div class="a">Sakit? Jangan abaikan.</div>
      <div class="b"><img src="assets/logo_urban.png" alt="">URBAN SPORTS<br>&amp; REHAB CENTRE</div></div>
    <div class="eg ov" id="e2"><span>WhatsApp 017-800 8083</span></div>
    <div class="eg ov" id="e3">{PIN.format(s=44, c='#fff')}Taman Mount Austin, Johor Bahru</div>
    <div class="eg ov" id="e4"><span>Link di bio</span></div>
""", f"""
    tl.fromTo("#bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0);
    tl.fromTo("#ln", {{ y: -170 }}, {{ y: 0, duration: {END}, ease: "none" }}, 0);
{drop("#e1", 0.2)}
    tl.fromTo("#e2", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 0.75);
    tl.fromTo("#e3", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, 1.0);
    tl.fromTo("#e4", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, 1.2);
    tl.to("#e2 span", {{ scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 2.4);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), few and quiet
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("plate", T_SAKIT, 0.16), ("thud", T_IGNORE + 0.06, 0.22),
        ("plate", T_TUNGGU, 0.13),
        ("indic", T_CARI, 0.35), ("pop", T_PRO, 0.12),
        ("pop", T_PERIKSA, 0.1), ("indic", T_RETURN, 0.32), ("ping", T_GYM, 0.08),
        ("swipe", T_NOT, 0.1), ("ping", T_SMART, 0.08),
        ("indic", T_URBAN, 0.32), ("ping", T_SEDIA, 0.08)]
TRANS = [("carby2", 0.13), ("whoosh_a", 0.12), ("carby2", 0.13), ("whoosh_a", 0.12), ("carby2", 0.13)]
CUES += [(f, S[k], v) for (f, v), k in zip(TRANS, ORDER[1:])]
CUES += [("whoosh_a", BODY, 0.12), ("plate", BODY + 0.3, 0.12), ("twinkle", BODY + 0.8, 0.08)]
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
HEADS = {"WA0016": (154, 664, 687, 1504), "WA0017": (132, 666, 645, 1510), "WA0018": (217, 782, 677, 1504), "WA0019": (175, 781, 683, 1544)}
WHIP, WX = 0.18, 110
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    hx0, hy0, hx1, hy1 = HEADS[s["clip"]]
    vids.append(f'''      <div id="w{i}" class="vw"><div id="p{i}" class="pi" style="transform-origin: {(hx0 + hx1) // 2}px {hy0}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div></div>''')
    js.append(f'tl.fromTo("#p{i}", {{ scale: 1.0 }}, {{ scale: 1.04, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if i > 0:      # whip pan in from the right (a car passing)
        js.append(f'tl.fromTo("#w{i}", {{ x: {WX}, scale: 1.22, filter: "blur(22px)" }}, {{ x: 0, scale: 1, filter: "blur(0px)", duration: {WHIP + 0.06}, ease: "power3.out" }}, {s["start"]});')
    if i < len(ORDER) - 1:
        js.append(f'tl.to("#w{i}", {{ x: {-WX}, scale: 1.22, filter: "blur(22px)", duration: {WHIP}, ease: "power3.in" }}, {r(s["start"] + s["dur"] - WHIP)});')
    else:
        js.append(f'tl.to("#w{i}", {{ scale: 1.22, filter: "blur(22px) brightness(0.6)", duration: 0.25, ease: "power2.in" }}, {r(s["start"] + s["dur"] - 0.25)});')

QUIET = 0.06
pts = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.3), "v": 0.8}, {"t": r(TOTAL - 0.9), "v": 0.8}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/exhilarate.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #1E2023; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw, .pi {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      .vw {{ z-index: 1; }}
      .pi video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid #FFC20E; }}
      #wm {{ position: absolute; left: 600px; top: 1700px; z-index: 10; font: 800 44px OV, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("beats", dict(sakit=T_SAKIT, ignore=T_IGNORE, tunggu=T_TUNGGU, cari=T_CARI, pro=T_PRO, periksa=T_PERIKSA, ret=T_RETURN, gym=T_GYM,
                    hard=T_HARD, smart=T_SMART, jb=T_JB, urban=T_URBAN, sedia=T_SEDIA))

"""HyperFrames project generator: "Sakit pinggang macam kena electric shock sampai ke kaki: sciatica ke?"
(Amirul, Urban Sports & Rehab Centre).

Source: four phone clips (Drive folder 1clNMJx2GqrWxgn_gIVcZTA10R4GPhLf4, "Sciatica amirul"), all 720x1280. The physio (blue
scrubs) stands in the gym in front of a white wall and wall bars, full body, holding a small mic at his chin.

Transcript (faster-whisper large-v3, BM; unsure words marked ?):
- WA0018: "Kalau anda pernah rasa sakit daripada pinggang dan anda rasa macam electric shock sampai ke kaki, adakah itu sciatica?"
- WA0021: "[So] sciatica ni maksudnya kita punya saraf, dekat kita punya sciatic nerve tu adalah tersepit. [Kerana...]
  Ada orang(? Whisper: 'dia orang' / 'sekarang diorang'), dia tak ada rasa electric shock, tapi dia rasa kebas, ataupun dia
  rasa kaki dia rasa tak selesa, rasa sengal-sengal ataupun rasa lemah dia punya kaki."
- WA0020: "Tapi tak semua sakit sciatica tu disebabkan oleh saraf(?) tersepit lah. Kadang-kadang kita rasa electric shock tu
  disebabkan oleh slip disc(? Whisper: 'sleep disk'), ada saraf(? 'sasaran') lain tersepit. So tu perlukan pemeriksaan
  daripada pakar dulu untuk tahu apa sebenarnya condition tu."
  (With a medical prompt Whisper invented "Terima kasih kerana menonton" here; the no-prompt pass is used.)
- WA0019: "So kalau anda nak tahu anda punya sakit ni adalah sciatica ataupun bukan, boleh datang ke Urban Sports & Rehab
  Centre untuk dapatkan rawatan dan dapatkan pemeriksaan dengan segera. Boleh follow juga kita punya account untuk lebih
  banyak aktiviti yang lebih menarik. Kita akan post banyak-banyak video berkenaan tentang sakit yang lain jugalah. Boleh
  komen kat bawah kalau anda ada sebarang soalan."

Edit (story order WA0018 -> WA0021 -> WA0020 -> WA0019): the half word "kerana" before "Ada orang", the 1.8 s pause in
WA0019 and the pauses inside WA0020 are cut. Every piece was checked by transcribing it on its own: all words whole.

Framing: he stands centred; the MediaPipe head mask (hair + face union, head_union.py) stays above y 726 (the union also
catches the dark ceiling band, so it reads y 0-726, x 165-1012). Everything readable goes in the band below the head, inside
the safe zone: cards y 760-1056, captions y 1076-1240. Centre x 518 (0.48 W), widths <= 700.

Look (new): "Litar Saraf", a printed circuit board. The sciatic nerve is a copper trace; pain is current; a pinched nerve
is a short circuit.
- Hook: PINGGANG node -> trace -> KAKI node; a spark runs down the trace on "electric shock", then "SCIATICA?".
- Maksud: the trace runs between two vertebra chips; on "tersepit" they clamp it (short-circuit arc).
- Simptom: a row of LEDs that light one by one: KEBAS, TAK SELESA, SENGAL-SENGAL, KAKI LEMAH (electric shock greyed).
- Punca: "TAK SEMUA SAMA" with three components: SARAF TERSEPIT, SLIP DISC, SARAF LAIN; then a diagnostic panel with a
  scan bar: "PERIKSA DENGAN PAKAR DULU" -> "TAHU PUNCA SEBENAR".
- CTA: "SCIATICA ATAU BUKAN?" -> logo plate -> RAWATAN / PEMERIKSAAN SEGERA; then FOLLOW, VIDEO LAIN, KOMEN SOALAN.
- End card: the trace completes, "LITAR LANCAR ✓", brand, WhatsApp, location.
- Transition at every clip change: a power flicker (the frame stutters bright and dark) and the next clip wipes on, with a
  short zap or glitch. Jump cuts inside a clip alternate a 1.00 / 1.06 punch-in.
Palette: PCB green #0B2B22, copper #E39A4C, spark cyan #3DF2FF, LED red #FF3D3D, silver #D5DEDA, white.
Fonts (not used before): Orbitron (headers, labels), Kanit (text and captions).

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
CX = 518            # 0.48 W
CY0 = 760           # card top
CXL, CW = 450, 644  # below y 840 TikTok's right column starts at x 780: cards/captions span x 128-772


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
EDIT = [("HK", "WA0018", 0.60, 6.84),
        ("A1", "WA0021", 2.08, 6.38), ("A2", "WA0021", 6.94, 15.14),
        ("B1", "WA0020", 2.94, 9.06), ("B2", "WA0020", 9.42, 11.50), ("B3", "WA0020", 11.80, 16.04),
        ("C1", "WA0019", 0.36, 7.22), ("C2", "WA0019", 8.96, 17.86)]
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b in EDIT:
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(b - a)); t += b - a; ORDER.append(k)
BODY = r(t)
END = 3.6
TOTAL = r(BODY + END)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}
TRANS = [k for i, k in enumerate(ORDER) if i > 0 and SEG[k]["clip"] != SEG[ORDER[i - 1]]["clip"]]


def film(k, src):
    return r(S[k] + src - SEG[k]["src"])


T = dict(
    pinggang=film("HK", 2.44), shock=film("HK", 3.62), kaki=film("HK", 5.06), sciatica=film("HK", 6.20),
    maksud=film("A1", 2.84), saraf=film("A1", 3.68), nerve=film("A1", 4.76), tersepit=film("A1", 5.88),
    orang=film("A2", 7.48), shock2=film("A2", 8.28), kebas=film("A2", 9.22), selesa=film("A2", 10.78), sengal=film("A2", 12.86),
    lemah=film("A2", 14.04),
    taksemua=film("B1", 3.20), saraf2=film("B1", 5.34), slip=film("B1", 8.34), lain=film("B2", 9.50), perlukan=film("B3", 11.84),
    pakar=film("B3", 12.86), sebenar=film("B3", 14.72),
    bukan=film("C1", 1.72), urban=film("C1", 3.58), rawatan=film("C1", 5.22), periksa=film("C1", 6.08), segera=film("C1", 6.72),
    follow=film("C2", 9.18), video=film("C2", 12.96), komen=film("C2", 15.62),
)

# captions: one composition per section; chunk start = source time
CAP_RUNS = {
    "hk": ("HK", "HK", [("HK", 0.60, "Kalau anda pernah rasa sakit"), ("HK", 1.96, "daripada <em>pinggang</em>"),
                        ("HK", 2.86, "dan anda rasa macam <em>electric shock</em> sampai ke <em>kaki</em>,"),
                        ("HK", 5.46, "adakah itu <em>sciatica</em>?")]),
    "a": ("A1", "A2", [("A1", 2.08, "Sciatica ni maksudnya"), ("A1", 3.22, "kita punya <em>saraf</em>,"),
                       ("A1", 4.12, "dekat kita punya <em>sciatic nerve</em>"), ("A1", 5.56, "tu adalah <em>tersepit</em>."),
                       ("A2", 6.94, "Ada orang, dia tak ada rasa <em>electric shock</em>,"), ("A2", 8.70, "tapi dia rasa <em>kebas</em>,"),
                       ("A2", 9.62, "ataupun dia rasa kaki dia rasa <em>tak selesa</em>,"), ("A2", 12.48, "rasa <em>sengal-sengal</em>"),
                       ("A2", 13.36, "ataupun rasa <em>lemah</em> dia punya kaki.")]),
    "b": ("B1", "B3", [("B1", 2.94, "Tapi <em>tak semua</em> sakit sciatica tu"), ("B1", 4.88, "disebabkan oleh <em>saraf tersepit</em> lah."),
                       ("B1", 6.04, "Kadang-kadang kita rasa <em>electric shock</em> tu"), ("B1", 7.74, "disebabkan oleh <em>slip disc</em>,"),
                       ("B2", 9.42, "ada <em>saraf lain</em> tersepit."), ("B2", 10.50, "So tu"),
                       ("B3", 11.80, "perlukan <em>pemeriksaan</em> daripada <em>pakar</em> dulu"),
                       ("B3", 13.34, "untuk tahu apa <em>sebenarnya condition</em> tu.")]),
    "c": ("C1", "C2", [("C1", 0.36, "So kalau anda nak tahu"), ("C1", 0.90, "anda punya sakit ni <em>sciatica</em> ataupun bukan,"),
                       ("C1", 2.84, "boleh datang ke <em>Urban Sports &amp; Rehab Centre</em>"),
                       ("C1", 4.50, "untuk dapatkan <em>rawatan</em>"), ("C1", 5.58, "dan dapatkan <em>pemeriksaan</em> dengan segera."),
                       ("C2", 8.96, "Boleh <em>follow</em> juga kita punya account"), ("C2", 10.50, "untuk lebih banyak aktiviti yang lebih menarik."),
                       ("C2", 11.74, "Kita akan post banyak-banyak <em>video</em>"), ("C2", 13.18, "berkenaan tentang sakit yang lain jugalah."),
                       ("C2", 15.20, "Boleh <em>komen</em> kat bawah"), ("C2", 16.14, "kalau anda ada sebarang <em>soalan</em>.")]),
}

# ------------------------------------------------------------------ look
ROOT_CSS = "--pcb: #0B2B22; --cu: #E39A4C; --cy: #3DF2FF; --led: #FF3D3D; --ag: #D5DEDA; --wt: #FFFFFF;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("OB", "orbitron", (700, 900)), ("KN", "kanit", (500, 600, 700, 800))) for w in ws)
BASE_CSS = f"""
    .ob {{ font-family: 'OB', sans-serif; font-weight: 900; letter-spacing: 0.02em; }}
    .kn {{ font-family: 'KN', sans-serif; font-weight: 700; }}
    .cd {{ position: absolute; left: {CXL - CW // 2}px; top: {CY0}px; width: {CW}px; height: 296px; border-radius: 18px; overflow: hidden;
          background: radial-gradient(circle, rgba(227,154,76,0.22) 1.5px, transparent 2px) 0 0 / 26px 26px, rgba(11,43,34,0.95);
          border: 3px solid #E39A4C; box-shadow: 0 0 0 3px rgba(11,43,34,0.9), 0 14px 30px rgba(0,0,0,0.5); padding: 16px 22px; opacity: 0; }}
    .hd {{ font-size: 30px; line-height: 1.1; color: #3DF2FF; text-shadow: 0 0 12px rgba(61,242,255,0.6); }}
    .chip {{ display: inline-block; padding: 8px 16px 6px; border-radius: 8px; background: #E39A4C; color: #0B2B22; font-size: 30px; line-height: 1; }}
    .led {{ display: inline-block; width: 22px; height: 22px; border-radius: 50%; background: #3A4A44; border: 3px solid #1A2A24; vertical-align: -2px; }}
"""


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
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, clipPath: "inset(0 0 100% 0 round 18px)" }}, '
            f'{{ opacity: 1, clipPath: "inset(0 0 0% 0 round 18px)", duration: 0.28, ease: "power3.out" }}, {r(max(0.02, at))});')


def row_in(sel, at, x=-16):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, x: {x} }}, {{ opacity: 1, x: 0, duration: 0.2, ease: "power3.out" }}, {r(max(0.02, at))});'


def pop_in(sel, at, s0=0.4):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(3)" }}, {r(max(0.02, at))});'


def led_on(sel, at, col="#FF3D3D"):
    return (f'    tl.to("{sel}", {{ backgroundColor: "{col}", boxShadow: "0 0 14px {col}", duration: 0.08 }}, {r(max(0.02, at))});')


def jolt(sel, at, amp=8):
    return (f'    tl.to("{sel}", {{ keyframes: [{{ x: {amp}, duration: 0.04 }}, {{ x: {-amp}, duration: 0.05 }}, {{ x: {amp // 2}, duration: 0.05 }}, '
            f'{{ x: 0, duration: 0.05 }}] }}, {r(at)});')


def out(sel, at, d=0.16):
    return f'    tl.to("{sel}", {{ opacity: 0, duration: {d}, ease: "power2.in" }}, {r(at)});'


def flick(sel, at):
    return (f'    tl.to("{sel}", {{ keyframes: [{{ opacity: 0.3, duration: 0.04 }}, {{ opacity: 1, duration: 0.04 }}, {{ opacity: 0.5, duration: 0.03 }}, '
            f'{{ opacity: 1, duration: 0.05 }}] }}, {r(at)});')


# ================================================================== 1. HOOK: PINGGANG -> (electric shock) -> KAKI -> SCIATICA?
F = 0.0
TRACE = "M70 62 L220 62 L260 102 L380 102 L420 62 L530 62"
add("hook", 0, E_["HK"], """
    #hk .cir { position: relative; height: 128px; }
    #hk svg { position: absolute; left: 0; top: 0; }
    #hk .tr0 { stroke: rgba(227,154,76,0.35); }
    #hk .tr1 { stroke: #E39A4C; stroke-dasharray: 640; stroke-dashoffset: 640; }
    #hk .nd { position: absolute; top: 34px; width: 56px; height: 56px; border-radius: 10px; background: #1A3A30; border: 3px solid #E39A4C; }
    #hk .nd i { position: absolute; left: 14px; top: 14px; width: 22px; height: 22px; border-radius: 50%; background: #3A4A44; }
    #hk .lb { position: absolute; top: 96px; font-size: 24px; line-height: 1; color: #D5DEDA; }
    #sp { position: absolute; left: 0; top: 0; width: 30px; height: 30px; margin: -15px 0 0 -15px; border-radius: 50%;
          background: radial-gradient(circle, #fff 0 25%, #3DF2FF 45%, rgba(61,242,255,0) 70%); opacity: 0; }
    #hk .es { margin-top: 10px; text-align: center; opacity: 0; }
    #hk .es span { display: inline-block; padding: 8px 18px 6px; border-radius: 8px; background: #3DF2FF; color: #0B2B22; font-size: 32px; line-height: 1; }
    #hk .sq { margin-top: 12px; text-align: center; font-size: 72px; line-height: 1; color: #fff; text-shadow: 0 0 18px rgba(61,242,255,0.7); opacity: 0; }
""", f"""
    <div class="cd" id="hk"><div class="cir">
        <svg width="600" height="128" viewBox="0 0 600 128" data-layout-allow-overflow>
          <path class="tr0" d="{TRACE}" fill="none" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
          <path class="tr1" id="tr1" d="{TRACE}" fill="none" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>
        <div class="nd" id="n1" style="left: 14px;"><i></i></div><div class="nd" id="n2" style="left: 530px;"><i></i></div>
        <div class="lb ob" style="left: 0;">PINGGANG</div><div class="lb ob" style="left: 526px;">KAKI</div>
        <div id="sp"></div></div>
      <div class="es ob" id="es"><span>&#9889; ELECTRIC SHOCK</span></div>
      <div class="sq ob" id="sq">SCIATICA?</div></div>
""", f"""
{card_in("#hk", 0.04)}
{led_on("#n1 i", T['pinggang'] - F)}
    tl.to("#tr1", {{ strokeDashoffset: 0, duration: 1.3, ease: "power1.inOut" }}, {r(T['shock'] - F)});
    tl.set("#sp", {{ opacity: 1 }}, {r(T['shock'] - F)});
    tl.fromTo("#sp", {{ x: 70, y: 62 }}, {{ keyframes: [{{ x: 220, y: 62, duration: 0.42 }}, {{ x: 260, y: 102, duration: 0.1 }}, {{ x: 380, y: 102, duration: 0.3 }},
              {{ x: 420, y: 62, duration: 0.1 }}, {{ x: 530, y: 62, duration: 0.38 }}], ease: "none" }}, {r(T['shock'] - F)});
    tl.to("#sp", {{ opacity: 0, duration: 0.1 }}, {r(T['shock'] - F + 1.3)});
{row_in("#es", T['shock'] - F + 0.05, 0)}
{jolt("#hk", T['shock'] - F + 0.3, 10)}
{led_on("#n2 i", T['kaki'] - F)}
    tl.fromTo("#sq", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.5)" }}, {r(T['sciatica'] - F - 0.15)});
{flick("#sq", T['sciatica'] - F + 0.2)}
""")

# ================================================================== 2. MAKSUD: saraf sciatic tersepit (vertebra chips clamp the trace)
F = S["A1"]
add("maksud", F, E_["A1"], """
    #mk .h { font-size: 40px; line-height: 1; }
    #mk .h b { font-weight: 900; color: #3DF2FF; }
    #mk .dg { position: relative; margin-top: 18px; height: 150px; }
    #mk .w { position: absolute; left: 0; top: 64px; width: 600px; height: 14px; border-radius: 7px; background: #E39A4C; box-shadow: 0 0 10px rgba(227,154,76,0.6); }
    #mk .v { position: absolute; left: 220px; width: 160px; height: 54px; border-radius: 10px; background: #D5DEDA; border: 3px solid #8FA19A; }
    #mk .v1 { top: 0; }
    #mk .v2 { top: 96px; }
    #mk .nl { position: absolute; left: 0; top: 88px; font-size: 24px; line-height: 1; color: #E39A4C; opacity: 0; }
    #mk .st { position: absolute; left: 396px; top: 40px; padding: 8px 14px 6px; border-radius: 8px; background: #FF3D3D; color: #fff; font-size: 34px; line-height: 1;
              transform: rotate(-4deg); opacity: 0; }
""", """
    <div class="cd" id="mk"><div class="h ob">SCIATICA <b>=</b></div>
      <div class="dg"><div class="w" id="wr"></div><div class="v v1" id="vb1"></div><div class="v v2" id="vb2"></div>
        <div class="nl ob" id="nl">SARAF SCIATIC</div><div class="st ob" id="st" data-layout-allow-overlap>TERSEPIT!</div></div></div>
""", f"""
{card_in("#mk", 0.04)}
{row_in("#nl", T['nerve'] - F - 0.1, 0)}
    tl.to("#vb1", {{ y: 26, duration: 0.18, ease: "power3.in" }}, {r(T['tersepit'] - F - 0.12)});
    tl.to("#vb2", {{ y: -26, duration: 0.18, ease: "power3.in" }}, {r(T['tersepit'] - F - 0.12)});
    tl.to("#wr", {{ backgroundColor: "#FF3D3D", boxShadow: "0 0 18px #FF3D3D", scaleY: 0.6, duration: 0.12 }}, {r(T['tersepit'] - F + 0.04)});
    tl.fromTo("#st", {{ opacity: 0, scale: 1.8 }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "power4.in" }}, {r(T['tersepit'] - F)});
{jolt("#mk .dg", T['tersepit'] - F + 0.08, 8)}
""")

# ================================================================== 3. SIMPTOM LEDs
F = S["A2"]
SYM = [("s0", "ELECTRIC SHOCK", T["shock2"]), ("s1", "KEBAS", T["kebas"]), ("s2", "TAK SELESA", T["selesa"]),
       ("s3", "SENGAL-SENGAL", T["sengal"]), ("s4", "KAKI LEMAH", T["lemah"])]
add("simptom", F, E_["A2"], """
    #sy .hd { margin-bottom: 4px; }
    .sy { margin-top: 6px; display: flex; align-items: center; gap: 14px; font-size: 38px; line-height: 1.1; opacity: 0; }
    #s0 { position: relative; color: #8FA19A; }
    #s0 b { position: absolute; left: 30px; right: -8px; top: 50%; height: 5px; background: #FF3D3D; transform-origin: 0 50%; transform: scaleX(0); }
""", f"""
    <div class="cd" id="sy"><div class="hd ob">SIMPTOM LAIN</div>
      {''.join(f'<div class="sy kn" id="{sid}"><i class="led"></i><span>{lab}</span>' + ('<b></b>' if sid == 's0' else '') + '</div>' for sid, lab, _ in SYM)}</div>
""", f"""
{card_in("#sy", 0.04)}
{row_in("#s0", T['shock2'] - F - 0.2)}
    tl.to("#s0 b", {{ scaleX: 1, duration: 0.22, ease: "power2.out" }}, {r(T['shock2'] - F + 0.25)});
""" + "\n".join(row_in(f"#{sid}", t_ - F - 0.15) + "\n" + led_on(f"#{sid} .led", t_ - F) for sid, _, t_ in SYM[1:]))

# ================================================================== 4. PUNCA: TAK SEMUA SAMA -> 3 komponen
F = S["B1"]
PB = film("B3", 11.70)
COMP = [("c1", "SARAF<br>TERSEPIT", T["saraf2"]), ("c2", "SLIP<br>DISC", T["slip"]), ("c3", "SARAF<br>LAIN", T["lain"])]
add("punca", F, PB, """
    #pc .h { font-size: 44px; line-height: 1; }
    #pc .h b { font-weight: 900; color: #FF3D3D; }
    #pc .rw { position: relative; margin-top: 30px; display: flex; justify-content: space-between; }
    #pc .bus { position: absolute; left: 90px; right: 90px; top: -18px; height: 6px; background: rgba(227,154,76,0.5); }
    .cp { position: relative; width: 186px; height: 130px; border-radius: 12px; background: #13211C; border: 3px solid #D5DEDA; display: flex; align-items: center;
          justify-content: center; text-align: center; font-size: 28px; line-height: 1.1; color: #fff; opacity: 0; }
    .cp:before, .cp:after { content: ""; position: absolute; top: -10px; width: 8px; height: 10px; background: #D5DEDA; }
    .cp:before { left: 50px; }
    .cp:after { right: 50px; }
""", f"""
    <div class="cd" id="pc"><div class="h ob">TAK SEMUA <b>SAMA</b></div>
      <div class="rw"><div class="bus"></div>{''.join(f'<div class="cp ob" id="{cid}">{lab}</div>' for cid, lab, _ in COMP)}</div></div>
""", f"""
{card_in("#pc", T['taksemua'] - F - 0.25)}
""" + "\n".join(pop_in(f"#{cid}", t_ - F - 0.1) for cid, _, t_ in COMP) + f"""
{out("#pc", PB - F - 0.16)}
""")

# ================================================================== 5. PERIKSA DENGAN PAKAR DULU (diagnostic scan)
F = PB
add("periksa", F, E_["B3"], """
    #pk .h { font-size: 38px; line-height: 1.05; }
    #pk .h b { font-weight: 900; color: #3DF2FF; }
    #pk .sc { position: relative; margin-top: 18px; height: 104px; border-radius: 10px; background: #071A14; border: 2px solid rgba(61,242,255,0.5); overflow: hidden; }
    #pk .sc i { position: absolute; top: 0; bottom: 0; width: 70px; background: linear-gradient(90deg, rgba(61,242,255,0), rgba(61,242,255,0.55), rgba(61,242,255,0)); }
    #pk .sc .g { position: absolute; left: 0; right: 0; top: 50%; height: 2px; background: rgba(61,242,255,0.35); }
    #pk .ok { margin-top: 14px; display: inline-block; padding: 8px 16px 6px; border-radius: 8px; background: #3DF2FF; color: #0B2B22; font-size: 30px; line-height: 1; opacity: 0; }
""", """
    <div class="cd" id="pk"><div class="h ob">PERIKSA DENGAN<br><b>PAKAR</b> DULU</div>
      <div class="sc"><div class="g"></div><i id="bar"></i></div>
      <div class="ok ob" id="ok">&#10003; TAHU PUNCA SEBENAR</div></div>
""", f"""
{card_in("#pk", 0.04)}
    tl.fromTo("#bar", {{ x: -80 }}, {{ x: 610, duration: 1.1, repeat: 2, ease: "sine.inOut" }}, {r(T['pakar'] - F - 0.4)});
{pop_in("#ok", T['sebenar'] - F - 0.1, 0.6)}
""")

# ================================================================== 6. CTA: SCIATICA ATAU BUKAN? -> URBAN -> RAWATAN / PEMERIKSAAN
F = S["C1"]
add("cta", F, E_["C1"], """
    #ct { text-align: center; }
    #ct .h { font-size: 40px; line-height: 1.05; }
    #ct .h b { font-weight: 900; color: #3DF2FF; }
    #ct .pl { margin: 16px auto 0; display: inline-flex; align-items: center; gap: 14px; padding: 8px 20px 6px 10px; border-radius: 12px; background: #fff;
              color: #0B2B22; opacity: 0; }
    #ct .pl img { width: 60px; height: 60px; }
    #ct .pl .t { text-align: left; font-size: 28px; line-height: 1.08; }
    #ct .ck { margin-top: 16px; display: flex; justify-content: center; gap: 12px; }
    #ct .ck span { padding: 8px 12px 6px; border-radius: 8px; background: #E39A4C; color: #0B2B22; font-size: 23px; line-height: 1; opacity: 0; }
    #ct .ck .sg { background: #3DF2FF; }
""", """
    <div class="cd" id="ct"><div class="h ob">SCIATICA <b>ATAU BUKAN?</b></div>
      <div class="pl" id="pl"><img src="assets/logo_urban.png" alt=""><div class="t ob">URBAN SPORTS<br>&amp; REHAB CENTRE</div></div>
      <div class="ck"><span class="ob" id="k1">&#10003; RAWATAN</span><span class="ob" id="k2">&#10003; PEMERIKSAAN</span><span class="ob sg" id="k3">&#9889; SEGERA</span></div></div>
""", f"""
{card_in("#ct", T['bukan'] - F - 0.6)}
    tl.fromTo("#pl", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.24, ease: "back.out(2)" }}, {r(T['urban'] - F - 0.1)});
{pop_in("#k1", T['rawatan'] - F - 0.1)}
{pop_in("#k2", T['periksa'] - F - 0.1)}
{pop_in("#k3", T['segera'] - F - 0.05)}
""")

# ================================================================== 7. FOLLOW / VIDEO LAIN / KOMEN
F = S["C2"]
add("sosial", F, E_["C2"], """
    #so .r { margin-top: 12px; display: flex; align-items: center; gap: 16px; opacity: 0; }
    #so .r:first-child { margin-top: 2px; }
    #so .bt { flex: none; width: 196px; text-align: center; padding: 12px 0 10px; border-radius: 10px; background: #FF3D3D; color: #fff; font-size: 30px; line-height: 1; }
    #so .bt.c { background: #3DF2FF; color: #0B2B22; }
    #so .bt.o { background: #E39A4C; color: #0B2B22; }
    #so .tx { font-size: 30px; line-height: 1.1; color: #fff; }
""", """
    <div class="cd" id="so"><div class="r" id="r1"><div class="bt ob" id="fb">FOLLOW</div><div class="tx kn">aktiviti &amp; tips menarik</div></div>
      <div class="r" id="r2"><div class="bt ob c">VIDEO</div><div class="tx kn">pasal sakit-sakit lain</div></div>
      <div class="r" id="r3"><div class="bt ob o">KOMEN &#9660;</div><div class="tx kn">tanya soalan anda</div></div></div>
""", f"""
{card_in("#so", 0.04)}
{row_in("#r1", T['follow'] - F - 0.15)}
    tl.to("#fb", {{ scale: 0.9, duration: 0.08, yoyo: true, repeat: 1 }}, {r(T['follow'] - F + 0.3)});
    tl.to("#fb", {{ backgroundColor: "#3A4A44", duration: 0.1 }}, {r(T['follow'] - F + 0.38)});
    tl.set("#fb", {{ textContent: "FOLLOWING" }}, {r(T['follow'] - F + 0.38)});
{row_in("#r2", T['video'] - F - 0.15)}
{row_in("#r3", T['komen'] - F - 0.15)}
""")

# ================================================================== 8. CAPTIONS (band y 1076-1240)
for name, (k0, k1, chunks) in CAP_RUNS.items():
    a0, a1 = S[k0], E_[k1]
    times = [film(k, s) for k, s, _ in chunks] + [a1]
    body, js = [], []
    for j, (_, _, txt) in enumerate(chunks):
        a, b = r(max(0, times[j] - a0)), r(times[j + 1] - a0)
        body.append(f'    <div class="cpn kn" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 12, clipPath: "inset(0 0 100% 0)" }}, {{ y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps_{name}", a0, a1, f"""
    .cpn {{ position: absolute; left: {CXL - CW // 2}px; top: 1080px; width: {CW}px; text-align: center; opacity: 0; }}
    .cpn span {{ display: inline-block; max-width: {CW}px; padding: 8px 20px 10px; border-radius: 12px; background: rgba(11,43,34,0.92);
                 border: 2px solid rgba(227,154,76,0.8); font-weight: 700; font-size: 42px; line-height: 1.12; color: #fff; }}
    .cpn em {{ font-style: normal; color: #3DF2FF; }}
""", "\n".join(body), "\n".join(js), z=8)

# ================================================================== 9. END CARD
END_TR = "M40 60 L200 60 L240 100 L500 100 L540 60 L700 60"
add("endcard", BODY, TOTAL, f"""
    #bg {{ position: absolute; inset: 0; background: radial-gradient(circle, rgba(227,154,76,0.2) 2px, transparent 2.5px) 0 0 / 34px 34px, #0B2B22; }}
    #et {{ position: absolute; left: {CX - 370}px; top: 300px; }}
    #et path {{ stroke-dasharray: 800; stroke-dashoffset: 800; }}
    .ec {{ position: absolute; left: {CX - 370}px; width: 740px; text-align: center; color: #fff; }}
    #e1 {{ top: 440px; font-size: 66px; line-height: 1; opacity: 0; }}
    #e1 b {{ font-weight: 900; color: #3DF2FF; text-shadow: 0 0 16px rgba(61,242,255,0.6); }}
    #e2 {{ top: 524px; font-size: 40px; font-weight: 600; opacity: 0; }}
    #e3 {{ top: 596px; opacity: 0; }}
    #e3 span {{ display: inline-flex; align-items: center; gap: 16px; padding: 12px 28px 10px 14px; border-radius: 14px; background: #fff; color: #0B2B22; font-size: 34px;
                line-height: 1.08; text-align: left; }}
    #e3 img {{ width: 76px; height: 76px; }}
    #e4 {{ top: 730px; opacity: 0; }}
    #e4 span {{ display: inline-block; padding: 16px 30px 12px; border-radius: 14px; background: #E39A4C; color: #0B2B22; font-size: 36px; line-height: 1; white-space: nowrap;
                box-shadow: 0 0 0 4px #0B2B22, 0 0 0 7px #E39A4C; }}
    #e5 {{ top: 836px; font-size: 32px; font-weight: 500; line-height: 1.25; color: #D5DEDA; opacity: 0; }}
""", f"""
    <div id="bg"></div>
    <svg id="et" width="740" height="140" viewBox="0 0 740 140"><path d="{END_TR}" fill="none" stroke="#3DF2FF" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="40" cy="60" r="14" fill="#E39A4C"/><circle cx="700" cy="60" r="14" fill="#E39A4C"/></svg>
    <div class="ec ob" id="e1">LITAR <b>LANCAR &#10003;</b></div>
    <div class="ec kn" id="e2">Rawat punca sciatica anda.</div>
    <div class="ec ob" id="e3"><span><img src="assets/logo_urban.png" alt="">URBAN SPORTS<br>&amp; REHAB CENTRE</span></div>
    <div class="ec ob" id="e4"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec kn" id="e5">Taman Mount Austin, Johor Bahru<br>link di bio</div>
""", """
    tl.fromTo("#bg", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0);
    tl.to("#et path", { strokeDashoffset: 0, duration: 0.7, ease: "power1.inOut" }, 0.1);
    tl.fromTo("#e1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }, 0.3);
    tl.fromTo("#e2", { opacity: 0 }, { opacity: 1, duration: 0.2 }, 0.45);
    tl.fromTo("#e3", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)" }, 0.55);
    tl.fromTo("#e4", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 0.7);
    tl.fromTo("#e5", { opacity: 0 }, { opacity: 1, duration: 0.2 }, 0.85);
    tl.to("#e4 span", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.2);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), few and quiet
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("beep", T["pinggang"], 0.06), ("zap", T["shock"] + 0.05, 0.12), ("beep", T["kaki"], 0.06), ("pop", T["sciatica"] - 0.1, 0.08),
        ("arc", T["tersepit"], 0.1),
        ("tick", T["kebas"], 0.09), ("tick", T["selesa"], 0.09), ("tick", T["sengal"], 0.09), ("tick", T["lemah"], 0.09),
        ("pop", T["saraf2"] - 0.1, 0.07), ("pop", T["slip"] - 0.1, 0.07), ("pop", T["lain"] - 0.1, 0.07),
        ("scan", T["pakar"] - 0.4, 0.08), ("ping", T["sebenar"], 0.07),
        ("pop", T["rawatan"], 0.07), ("pop", T["periksa"], 0.07), ("zap", T["segera"], 0.08),
        ("click", T["follow"] + 0.3, 0.08), ("swipe", T["video"], 0.07), ("swipe", T["komen"], 0.07)]
CUES += [("glitch" if i % 2 else "zap", S[k], 0.08) for i, k in enumerate(TRANS)]
CUES += [("whoosh_a", BODY, 0.12), ("powerup", BODY + 0.15, 0.07)]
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
ORIGIN = {"WA0018": (560, 300), "WA0019": (530, 300), "WA0020": (520, 300), "WA0021": (560, 300)}   # punch-in origin: head
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    ox, oy = ORIGIN[s["clip"]]
    n_in_clip = sum(1 for kk in ORDER[:i] if SEG[kk]["clip"] == s["clip"])
    zoom = 1.06 if n_in_clip % 2 else 1.0
    vids.append(f'''      <div id="w{i}" class="vw"><div id="p{i}" class="pi" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div></div>''')
    js.append(f'tl.fromTo("#p{i}", {{ scale: {zoom} }}, {{ scale: {r(zoom + 0.02)}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if k in TRANS:     # power-on wipe
        js.append(f'tl.fromTo("#w{i}", {{ clipPath: "inset(0 100% 0 0)", filter: "brightness(1.8)" }}, {{ clipPath: "inset(0 0% 0 0)", filter: "brightness(1)", '
                  f'duration: 0.24, ease: "power3.out" }}, {s["start"]});')
    if i < len(ORDER) - 1 and ORDER[i + 1] in TRANS:   # power flicker out
        a = r(s["start"] + s["dur"] - 0.16)
        js.append(f'tl.to("#w{i}", {{ keyframes: [{{ filter: "brightness(2.2)", duration: 0.04 }}, {{ filter: "brightness(0.35)", duration: 0.04 }}, '
                  f'{{ filter: "brightness(1.9)", duration: 0.04 }}, {{ filter: "brightness(0.2)", duration: 0.04 }}] }}, {a});')
    if i == len(ORDER) - 1:
        js.append(f'tl.to("#w{i}", {{ filter: "brightness(0.2)", duration: 0.25, ease: "power2.in" }}, {r(s["start"] + s["dur"] - 0.25)});')

QUIET = 0.05
pts_ = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.3), "v": 0.6}, {"t": r(TOTAL - 0.9), "v": 0.6}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts_}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/voltaic.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
             data-volume="1" data-track-index="15" data-audio-group="music" data-fade-in="0.3"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0B2B22; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #0B2B22; }}
      .vw, .pi {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      .vw {{ z-index: 1; }}
      .pi video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 12px; background: #fff; border: 3px solid #E39A4C; }}
      #wm {{ position: absolute; left: 600px; top: 1700px; z-index: 10; font: 900 44px OB, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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

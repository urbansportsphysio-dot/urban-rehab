"""HyperFrames project generator: "Sakit hilang dalam 1 sesi? Itu gimmick." (Ms Yamuna, Urban Sports & Rehab Centre).

Source: two phone clips (Drive folder 1D7Wa84qKBcTQo2pHmcqC3LJZJpTbvhj_, "Ms yamuna 5"). The physio (blue scrubs) sits at a
blue table in front of a grey curtain, talking to camera. WA0008 720x1280 (44.5 s), WA0009 1280x720 stored at -90 deg (13.2 s).

Transcript (faster-whisper large-v3; she speaks English with one BM run, so each run was transcribed in its own language;
language=ms alone translated the English into BM):
- WA0008: "When a patient comes to me for consultation, assessment, they're expecting the pain or the condition to get better
  in one session or one time. Is that possible? Realistic ke? No. Actually, definitely not. If you're having pain more than
  six months or you're having pain even more than one month, there is no way of we reduce the pain in one time, actually.
  That's called gimmick, okay? So if you have pain and the pain is like... very long, so, so depend. [BM] Sakit kita ni dia
  dalam scale berapa? 7 ke, 5 ke, atau 4 ke? So it's depending on the severity of the condition. If you're very unsure,
  please come to us. [BM] Saya fisioterapi(s) pengalaman dalam 17 tahun, saya... [cut off]"
- WA0009 (retake of the close): "So I'm, as a physiotherapist with experience of 17 years, ready to help you. If you're not
  sure, please come to us, to Urban Sports and Rehab Centre and we will assess you and explain to you better."

Edit:
- Hook: "That's called gimmick." moved to the front (and not repeated later). Its trailing "okay?" is cut.
- Cut: "so, so depend" (D), the first "If you're very unsure, please come to us" (WA0009 says it again, fuller), and the
  cut-off BM close at the end of WA0008. Long pauses inside D, E and G are trimmed.
- Every cut was checked by transcribing each piece on its own (cutcheck), and no word is clipped.

Framing: her head (hair + face, MediaPipe union at 4 fps) fills x 0-840, y 480-1244 of the frame, so there is no free side
column. The footage is moved down 260 px (head y 740-1504); the top 260 px (under TikTok's top UI) becomes a navy header
strip. That opens a full-width band in the safe zone, y 296-726, for the cards (y 300-590) and captions (y 606-726).
Centre x 518 (0.48 W), widths <= 700.

Look (new): "Iklan Tipu vs Realiti", a TV-shopping infomercial taken apart.
- Hook: a yellow starburst "SEMBUH DALAM 1 SESI!" (ka-ching), slammed with a red rubber stamp "GIMMICK!".
- Harapan pesakit: "SAKIT HILANG DALAM [1 SESI]" price-tag.
- Mungkin? Realistik? -> stamp "TIDAK!" (buzzer) -> "MEMANG TIDAK."
- Calendar: "SAKIT LEBIH 6 BULAN" flips to "1 BULAN" -> "TAK ADA CARA" / "hilang dalam 1 sesi" struck out.
- "SAKIT LAMAAAA" with a stretching timeline bar.
- Pain scale 0-10 with a needle on 7, 5, 4 -> "BERGANTUNG PADA TAHAP KETERUKAN".
- 17 TAHUN PENGALAMAN count-up -> CTA (TAK PASTI? -> logo plate -> KAMI ASSESS / KAMI TERANGKAN).
- End card: "BUKAN GIMMICK.", "HUBUNGI SEKARANG!" infomercial pill with WhatsApp.
- Transition at every clip change: a CRT "channel flip" (the picture squeezes to a bright line, then opens), with a short
  glitch. Jump cuts inside a clip alternate a 1.00 / 1.07 punch-in.
Palette: navy #0E1A3A, yellow #FFD60A, red #E5232B, green #1FB97A, white.
Fonts (not used before): Bungee (headers, stickers, numbers), Onest (text and captions).

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
DY = 260            # footage shift down
CX = 518            # 0.48 W


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
EDIT = [("HK", "WA0008", 21.80, 22.96),
        ("A", "WA0008", 0.40, 7.70), ("B", "WA0008", 8.18, 12.22), ("C1", "WA0008", 12.50, 17.50), ("C2", "WA0008", 17.82, 21.74),
        ("D1", "WA0008", 23.84, 26.62), ("D2", "WA0008", 27.08, 27.76), ("E1", "WA0008", 29.30, 31.80), ("E2", "WA0008", 32.22, 34.86),
        ("F", "WA0008", 34.96, 36.80),
        ("G1", "WA0009", 0.28, 4.18), ("G2", "WA0009", 4.58, 5.48), ("H", "WA0009", 5.52, 12.38)]
TRANS = {"A", "D1", "G1"}          # CRT channel flip into these segments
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
    gimmick=film("HK", 22.40),
    patient=film("A", 0.56), pain=film("A", 3.50), session=film("A", 6.24), onetime=film("A", 7.12),
    possible=film("B", 8.40), realistic=film("B", 8.96), no=film("B", 9.76), definitely=film("B", 11.06),
    six=film("C1", 13.74), month=film("C1", 16.62), noway=film("C2", 18.14), onetime2=film("C2", 20.72),
    pain2=film("D1", 24.76), long=film("D2", 27.08),
    scale=film("E1", 30.90), n7=film("E2", 32.36), n5=film("E2", 32.90), n4=film("E2", 34.28), severity=film("F", 35.86),
    physio=film("G1", 1.48), exp=film("G1", 2.20), y17=film("G1", 2.86), help=film("G2", 4.90),
    notsure=film("H", 6.18), come=film("H", 6.74), urban=film("H", 7.88), assess=film("H", 10.00), explain=film("H", 10.86),
)

# captions: her own words (English, with the BM run as spoken); one composition per section; chunk start = source time
CAP_RUNS = {
    "hk": ("HK", "HK", [("HK", 21.80, "That's called <em>gimmick</em>.")]),
    "a": ("A", "B", [("A", 0.40, "When a patient comes to me"), ("A", 1.36, "for consultation, assessment,"),
                     ("A", 2.50, "they're expecting the <em>pain</em>"), ("A", 3.74, "or the condition to get better"),
                     ("A", 5.45, "in <em>one session</em>"), ("A", 6.60, "or <em>one time</em>."),
                     ("B", 8.18, "Is that <em>possible</em>?"), ("B", 8.90, "<em>Realistic</em> ke?"), ("B", 9.72, "<em>No.</em>"),
                     ("B", 10.24, "Actually, <em>definitely not</em>.")]),
    "c": ("C1", "C2", [("C1", 12.50, "If you're having pain"), ("C1", 13.25, "more than <em>six months</em>"),
                       ("C1", 14.34, "or you're having pain"), ("C1", 15.50, "even more than <em>one month</em>,"),
                       ("C2", 17.82, "there is <em>no way</em>"), ("C2", 18.80, "of we reduce the pain"),
                       ("C2", 20.44, "in <em>one time</em>, actually.")]),
    "d": ("D1", "F", [("D1", 23.84, "So if you have pain"), ("D1", 25.10, "and the pain is like"), ("D2", 27.08, "<em>very long</em>,"),
                      ("E1", 29.30, "Sakit kita ni"), ("E1", 30.00, "dia dalam <em>scale</em> berapa?"), ("E2", 32.22, "<em>7</em> ke,"),
                      ("E2", 32.86, "<em>5</em> ke,"), ("E2", 33.66, "atau <em>4</em> ke?"), ("F", 34.96, "So it's depending on"),
                      ("F", 35.76, "the <em>severity</em> of the condition.")]),
    "g": ("G1", "H", [("G1", 0.78, "as a <em>physiotherapist</em>"), ("G1", 1.96, "with experience of <em>17 years</em>,"),
                      ("G2", 4.58, "ready to <em>help you</em>."), ("H", 5.52, "If you're <em>not sure</em>,"),
                      ("H", 6.70, "please <em>come to us</em>,"), ("H", 7.70, "to <em>Urban Sports &amp; Rehab Centre</em>"),
                      ("H", 9.04, "and we will <em>assess</em> you"), ("H", 10.60, "and <em>explain</em> to you better.")]),
}

# ------------------------------------------------------------------ look
ROOT_CSS = "--nv: #0E1A3A; --yl: #FFD60A; --rd: #E5232B; --gn: #1FB97A; --wt: #FFFFFF;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("BG", "bungee", (400,)), ("ON", "onest", (600, 700, 800, 900))) for w in ws)
BASE_CSS = f"""
    .bg {{ font-family: 'BG', sans-serif; font-weight: 400; }}
    .on {{ font-family: 'ON', sans-serif; font-weight: 800; }}
    .cd {{ position: absolute; left: {CX - 350}px; top: 300px; width: 700px; height: 290px; border-radius: 20px; background: rgba(14,26,58,0.94);
          border: 4px solid #FFD60A; box-shadow: 0 14px 30px rgba(0,0,0,0.45); padding: 16px 22px; opacity: 0; }}
    .tag {{ display: inline-block; padding: 6px 14px 2px; border-radius: 10px; background: #FFD60A; color: #0E1A3A; font-size: 30px; line-height: 1.1; }}
    .ctr {{ text-align: center; }}
"""
STAR = "M150 0 L176 52 L232 26 L222 86 L282 92 L240 136 L292 172 L232 186 L254 242 L196 226 L180 286 L150 240 L120 286 L104 226 L46 242 L68 186 L8 172 L60 136 L18 92 L78 86 L68 26 L124 52 Z"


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
    return f'    tl.fromTo("{sel}", {{ opacity: 0, y: -18, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.24, ease: "back.out(2)" }}, {r(max(0.02, at))});'


def row_in(sel, at, y=14):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, y: {y} }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, {r(max(0.02, at))});'


def pop_in(sel, at, s0=0.3, ease="back.out(3)"):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "{ease}" }}, {r(max(0.02, at))});'


def slam(sel, at, rot=-8):
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, scale: 2.3, rotation: {rot - 8} }}, {{ opacity: 1, scale: 1, rotation: {rot}, duration: 0.16, '
            f'ease: "power4.in" }}, {r(max(0.02, at - 0.12))});')


def jolt(sel, at, amp=8):
    return (f'    tl.to("{sel}", {{ keyframes: [{{ x: {amp}, duration: 0.04 }}, {{ x: {-amp}, duration: 0.05 }}, {{ x: {amp // 2}, duration: 0.05 }}, '
            f'{{ x: 0, duration: 0.05 }}] }}, {r(at)});')


def out(sel, at, d=0.16):
    return f'    tl.to("{sel}", {{ opacity: 0, scale: 0.92, duration: {d}, ease: "power2.in" }}, {r(at)});'


STAMP_CSS = """
    .stp { position: absolute; padding: 10px 26px 2px; border: 8px double #E5232B; border-radius: 14px; color: #E5232B; background: rgba(255,255,255,0.92);
           box-shadow: 0 10px 24px rgba(0,0,0,0.35); opacity: 0; white-space: nowrap; }
"""

# ================================================================== 1. HOOK: SEMBUH DALAM 1 SESI! -> GIMMICK!
F = 0.0
HK_END = film("A", 1.30)
add("hook", 0, HK_END, STAMP_CSS + f"""
    #st {{ position: absolute; left: {CX - 200}px; top: 298px; width: 400px; height: 290px; opacity: 0; }}
    #st svg {{ position: absolute; left: 0; top: 0; width: 400px; height: 290px; }}
    #st .tx {{ position: absolute; left: 0; top: 78px; width: 400px; text-align: center; color: #E5232B; }}
    #st .a {{ font-size: 46px; line-height: 1; color: #0E1A3A; }}
    #st .b {{ font-size: 30px; line-height: 1.1; color: #0E1A3A; }}
    #st .c {{ font-size: 46px; line-height: 1; }}
    #gk {{ left: {CX - 290}px; top: 380px; width: 580px; text-align: center; font-size: 92px; line-height: 1; }}
""", f"""
    <div id="st"><svg viewBox="0 0 300 290" preserveAspectRatio="none" data-layout-allow-overflow><path d="{STAR}" fill="#FFD60A" stroke="#0E1A3A" stroke-width="6" stroke-linejoin="round"/></svg>
      <div class="tx bg"><div class="a">SEMBUH</div><div class="b">DALAM</div><div class="c">1 SESI!</div></div></div>
    <div class="stp bg" id="gk" data-layout-allow-overlap>GIMMICK!</div>
""", f"""
{pop_in("#st", 0.04, 0.2)}
    tl.fromTo("#st", {{ rotation: -14 }}, {{ rotation: -5, duration: 0.6, ease: "elastic.out(1.2, 0.4)" }}, 0.04);
    tl.to("#st svg", {{ rotation: 8, duration: {r(HK_END)}, ease: "none" }}, 0);
{slam("#gk", T['gimmick'] - F)}
    tl.to("#st", {{ filter: "grayscale(1) brightness(0.8)", duration: 0.1 }}, {r(T['gimmick'] - F)});
{jolt("#st", T['gimmick'] - F + 0.04, 12)}
{out("#st, #gk", HK_END - 0.18)}
""")

# ================================================================== 2. HARAPAN PESAKIT: SAKIT HILANG DALAM [1 SESI]
F = HK_END
add("harapan", F, E_["A"], """
    #hp .l1 { margin-top: 18px; font-size: 64px; line-height: 1; color: #fff; opacity: 0; }
    #hp .l2 { margin-top: 18px; display: flex; align-items: center; justify-content: center; gap: 20px; opacity: 0; }
    #hp .l2 .d { font-size: 48px; line-height: 1; }
    #hp .pt { position: relative; padding: 10px 26px 2px 46px; background: #FFD60A; color: #0E1A3A; font-size: 70px; line-height: 1;
              clip-path: polygon(28px 0, 100% 0, 100% 100%, 28px 100%, 0 50%); }
    #hp .pt i { position: absolute; left: 22px; top: 50%; margin-top: -8px; width: 16px; height: 16px; border-radius: 50%; background: #0E1A3A; }
    #hp .sk { position: absolute; color: #FFD60A; font-size: 40px; opacity: 0; }
""", """
    <div class="cd ctr" id="hp"><div class="tag bg">HARAPAN PESAKIT</div>
      <div class="l1 bg">SAKIT HILANG</div>
      <div class="l2"><span class="d bg">DALAM</span><span class="pt bg" id="pt"><i></i>1 SESI</span></div>
      <div class="sk bg" id="k1" style="left: 40px; top: 120px;">&#10022;</div><div class="sk bg" id="k2" style="right: 40px; top: 200px;">&#10022;</div></div>
""", f"""
{card_in("#hp", 0.04)}
{row_in("#hp .l1", T['pain'] - F - 0.1)}
{row_in("#hp .l2", T['session'] - F - 0.25)}
    tl.fromTo("#pt", {{ scale: 1.5, rotation: -8 }}, {{ scale: 1, rotation: -3, duration: 0.3, ease: "back.out(3)", immediateRender: false }}, {r(T['session'] - F - 0.25)});
    tl.fromTo("#k1, #k2", {{ opacity: 0, scale: 0.2 }}, {{ opacity: 1, scale: 1, duration: 0.25, stagger: 0.08, ease: "back.out(3)" }}, {r(T['session'] - F)});
    tl.to("#pt", {{ rotation: 3, duration: 0.08, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {r(T['onetime'] - F)});
""")

# ================================================================== 3. MUNGKIN? REALISTIK? -> TIDAK!
F = S["B"]
add("realistik", F, E_["B"], STAMP_CSS + f"""
    .qc {{ position: absolute; left: {CX - 210}px; width: 420px; text-align: center; padding: 12px 0 4px; border-radius: 16px; background: rgba(14,26,58,0.94);
           border: 4px solid #FFD60A; color: #fff; font-size: 54px; line-height: 1; box-shadow: 0 12px 26px rgba(0,0,0,0.4); opacity: 0; }}
    #q1 {{ top: 304px; }}
    #q2 {{ top: 404px; }}
    #td {{ left: {CX - 210}px; top: 330px; width: 420px; text-align: center; font-size: 120px; line-height: 1; }}
    #mt {{ position: absolute; left: {CX - 220}px; top: 504px; width: 440px; text-align: center; padding: 10px 0 4px; border-radius: 12px; background: #E5232B;
           color: #fff; font-size: 44px; line-height: 1; opacity: 0; }}
""", """
    <div class="qc bg" id="q1">MUNGKIN?</div>
    <div class="qc bg" id="q2">REALISTIK?</div>
    <div class="stp bg" id="td" data-layout-allow-overlap>TIDAK!</div>
    <div class="bg" id="mt">MEMANG TIDAK.</div>
""", f"""
{pop_in("#q1", T['possible'] - F - 0.12, 0.6)}
{pop_in("#q2", T['realistic'] - F - 0.08, 0.6)}
    tl.to("#q1, #q2", {{ opacity: 0.35, scale: 0.94, duration: 0.12 }}, {r(T['no'] - F - 0.12)});
{slam("#td", T['no'] - F, -6)}
{jolt("#td", T['no'] - F + 0.05, 12)}
{row_in("#mt", T['definitely'] - F - 0.08)}
""")

# ================================================================== 4. TEMPOH: SAKIT LEBIH 6 BULAN -> 1 BULAN -> TAK ADA CARA
F = S["C1"]
add("tempoh", F, E_["C2"], """
    #tp .rw { display: flex; align-items: center; gap: 26px; }
    #cal { flex: none; width: 150px; height: 160px; border-radius: 14px; background: #fff; overflow: hidden; box-shadow: 0 6px 0 #C8CCD8; perspective: 400px; }
    #cal .tp { height: 40px; background: #E5232B; }
    #cal .nm { height: 120px; display: flex; align-items: center; justify-content: center; font-size: 96px; line-height: 1; color: #0E1A3A; transform-origin: 50% 0; }
    #tp .tx .a { font-size: 38px; line-height: 1.05; color: #FFD60A; }
    #tp .tx .b { font-size: 84px; line-height: 1; }
    #tp .tx .c { font-size: 30px; line-height: 1.1; color: #fff; font-weight: 700; opacity: 0; }
    #tp .ft { margin-top: 18px; display: flex; align-items: center; justify-content: center; gap: 14px; opacity: 0; }
    #tp .ft .no { padding: 8px 14px 2px; border-radius: 10px; background: #E5232B; font-size: 34px; line-height: 1; }
    #tp .ft .ys { position: relative; font-size: 32px; line-height: 1; color: #fff; font-weight: 800; }
    #tp .ft .ys i { position: absolute; left: -6px; right: -6px; top: 50%; height: 6px; margin-top: -3px; background: #E5232B; transform-origin: 0 50%; transform: scaleX(0); }
""", """
    <div class="cd" id="tp"><div class="rw"><div id="cal"><div class="tp"></div><div class="nm bg" id="cn">6</div></div>
      <div class="tx"><div class="a bg">SAKIT LEBIH</div><div class="b bg" id="bl">6 BULAN</div><div class="c on" id="cc">atau lebih 1 bulan pun!</div></div></div>
      <div class="ft"><span class="no bg">TAK ADA CARA</span><span class="ys on">hilang dalam 1 sesi<i></i></span></div></div>
""", f"""
{card_in("#tp", T['six'] - F - 0.35)}
    tl.fromTo("#cn", {{ rotationX: 0 }}, {{ rotationX: -90, duration: 0.12, ease: "power2.in" }}, {r(T['month'] - F - 0.12)});
    tl.set("#cn", {{ textContent: "1" }}, {r(T['month'] - F)});
    tl.set("#bl", {{ textContent: "1 BULAN" }}, {r(T['month'] - F)});
    tl.to("#cn", {{ rotationX: 0, duration: 0.16, ease: "power2.out" }}, {r(T['month'] - F)});
{row_in("#cc", T['month'] - F + 0.1, 8)}
{row_in("#tp .ft", T['noway'] - F - 0.1)}
    tl.to("#tp .ft .ys i", {{ scaleX: 1, duration: 0.25, ease: "power2.out" }}, {r(T['onetime2'] - F)});
""")

# ================================================================== 5. SAKIT LAMAAAA
F = S["D1"]
add("lama", F, E_["D2"], """
    #lm { height: 250px; text-align: center; }
    #lm .a { font-size: 40px; line-height: 1; color: #FFD60A; }
    #lm .b { margin-top: 14px; font-size: 76px; line-height: 1; white-space: nowrap; }
    #lm .tr { position: relative; margin: 22px auto 0; width: 600px; height: 30px; }
    #lm .tr i { position: absolute; left: 0; top: 0; width: 600px; height: 30px; border-radius: 15px; background: linear-gradient(90deg, #FFD60A, #E5232B);
                transform-origin: 0 50%; transform: scaleX(0.05); }
""", """
    <div class="cd" id="lm"><div class="a bg">KALAU SAKIT DAH</div><div class="b bg" id="lb">LAMA</div><div class="tr"><i></i></div></div>
""", f"""
{card_in("#lm", 0.04)}
    tl.to("#lm .tr i", {{ scaleX: 0.35, duration: 0.6, ease: "power2.out" }}, {r(T['pain2'] - F)});
    tl.set("#lb", {{ textContent: "LAMAAAA" }}, {r(T['long'] - F)});
    tl.fromTo("#lb", {{ scaleX: 0.6 }}, {{ scaleX: 1, duration: 0.4, ease: "back.out(2)", immediateRender: false }}, {r(T['long'] - F)});
    tl.to("#lm .tr i", {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, {r(T['long'] - F)});
""")

# ================================================================== 6. SKALA SAKIT 0-10: 7, 5, 4 -> BERGANTUNG PADA TAHAP KETERUKAN
F = S["E1"]
BAR_X0, BAR_W = 30, 596


def nx(v):
    return r(BAR_X0 + BAR_W * v / 10 - 34)


ticks = "".join(f'<span style="left: {r(BAR_X0 + BAR_W * i / 10 - 20)}px;">{i}</span>' for i in range(0, 11))
add("skala", F, film("G1", 1.0), f"""
    #sk .h {{ font-size: 46px; line-height: 1; }}
    #sk .h b {{ font-weight: 400; color: #FFD60A; }}
    #sk .sc {{ position: relative; margin-top: 74px; height: 80px; }}
    #sk .gb {{ position: absolute; left: {BAR_X0}px; top: 0; width: {BAR_W}px; height: 30px; border-radius: 15px;
               background: linear-gradient(90deg, #1FB97A, #FFD60A 50%, #E5232B); }}
    #sk .nb span {{ position: absolute; top: 38px; width: 40px; text-align: center; font-size: 28px; line-height: 1; color: #fff; }}
    #nd {{ position: absolute; left: {nx(0)}px; top: -66px; width: 68px; height: 58px; border-radius: 12px; background: #fff; color: #0E1A3A;
           font-size: 44px; line-height: 64px; text-align: center; opacity: 0; }}
    #nd:after {{ content: ""; position: absolute; left: 24px; bottom: -14px; border: 10px solid transparent; border-top: 10px solid #fff; }}
    #sv {{ margin-top: 6px; text-align: center; font-size: 34px; line-height: 1.05; color: #0E1A3A; background: #FFD60A; border-radius: 10px; padding: 8px 0 6px; opacity: 0; }}
""", f"""
    <div class="cd" id="sk"><div class="h bg">SKALA SAKIT <b>ANDA?</b></div>
      <div class="sc"><div class="gb"></div><div class="nb on">{ticks}</div><div id="nd" class="bg" data-layout-allow-overlap>0</div></div>
      <div id="sv" class="on">Bergantung pada tahap keterukan</div></div>
""", f"""
{card_in("#sk", 0.04)}
    tl.fromTo("#sk .gb", {{ scaleX: 0 }}, {{ scaleX: 1, transformOrigin: "0 50%", duration: 0.5, ease: "power2.out" }}, {r(T['scale'] - F - 0.3)});
    tl.fromTo("#nd", {{ opacity: 0, y: -10 }}, {{ opacity: 1, y: 0, duration: 0.16 }}, {r(T['n7'] - F - 0.2)});
    tl.to("#nd", {{ x: {r(nx(7) - nx(0))}, duration: 0.22, ease: "back.out(1.6)" }}, {r(T['n7'] - F - 0.2)});
    tl.set("#nd", {{ textContent: "7" }}, {r(T['n7'] - F)});
    tl.to("#nd", {{ x: {r(nx(5) - nx(0))}, duration: 0.2, ease: "back.out(1.6)" }}, {r(T['n5'] - F - 0.18)});
    tl.set("#nd", {{ textContent: "5" }}, {r(T['n5'] - F)});
    tl.to("#nd", {{ x: {r(nx(4) - nx(0))}, duration: 0.2, ease: "back.out(1.6)" }}, {r(T['n4'] - F - 0.18)});
    tl.set("#nd", {{ textContent: "4" }}, {r(T['n4'] - F)});
{row_in("#sv", T['severity'] - F - 0.15)}
{out("#sk", film("G1", 1.0) - F - 0.18)}
""")

# ================================================================== 7. 17 TAHUN PENGALAMAN
F = S["G1"]
add("pakar", F, E_["G2"], """
    #pk { text-align: center; }
    #pk .rw { margin-top: 10px; display: flex; align-items: center; justify-content: center; gap: 20px; }
    #pk .n { font-size: 150px; line-height: 1; color: #FFD60A; }
    #pk .u { text-align: left; font-size: 48px; line-height: 1.02; }
    #pk .ok { display: inline-block; margin-top: 4px; padding: 8px 18px 4px; border-radius: 10px; background: #1FB97A; color: #fff; font-size: 34px; line-height: 1; opacity: 0; }
""", """
    <div class="cd" id="pk"><div class="tag bg" id="ft">FISIOTERAPIS</div>
      <div class="rw"><div class="n bg" id="yn">0</div><div class="u bg">TAHUN<br>PENGALAMAN</div></div>
      <div class="ok bg" id="ok">&#10003; SEDIA MEMBANTU</div></div>
""", f"""
{card_in("#pk", T['physio'] - F - 0.2)}
    tl.fromTo("#yn", {{ textContent: 0 }}, {{ textContent: 17, snap: {{ textContent: 1 }}, duration: 0.7, ease: "power2.out" }}, {r(T['exp'] - F)});
    tl.fromTo("#yn", {{ scale: 1.25 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }}, {r(T['exp'] - F + 0.7)});
{pop_in("#ok", T['help'] - F - 0.15, 0.5)}
""")

# ================================================================== 8. CTA: TAK PASTI? -> URBAN -> ASSESS / TERANGKAN
F = S["H"]
add("cta", F, E_["H"], """
    #ct { text-align: center; padding-top: 14px; }
    #ct .a { font-size: 60px; line-height: 1; color: #FFD60A; }
    #ct .pl { margin: 14px auto 0; display: inline-flex; align-items: center; gap: 14px; padding: 8px 20px 6px 10px; border-radius: 14px; background: #fff;
              color: #0E1A3A; opacity: 0; }
    #ct .pl img { width: 64px; height: 64px; }
    #ct .pl .t { text-align: left; font-size: 34px; line-height: 1; }
    #ct .ck { margin-top: 16px; display: flex; justify-content: center; gap: 14px; }
    #ct .ck span { padding: 8px 14px 4px; border-radius: 10px; background: #1FB97A; color: #fff; font-size: 32px; line-height: 1; opacity: 0; }
""", """
    <div class="cd" id="ct"><div class="a bg">TAK PASTI?</div>
      <div class="pl" id="pl"><img src="assets/logo_urban.png" alt=""><div class="t bg">URBAN SPORTS<br>&amp; REHAB CENTRE</div></div>
      <div class="ck"><span class="bg" id="k1">&#10003; KAMI ASSESS</span><span class="bg" id="k2">&#10003; KAMI TERANGKAN</span></div></div>
""", f"""
{card_in("#ct", T['notsure'] - F - 0.4)}
    tl.fromTo("#pl", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.24, ease: "back.out(2)" }}, {r(T['come'] - F)});
    tl.fromTo("#pl", {{ scale: 1.08 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, {r(T['urban'] - F)});
{pop_in("#k1", T['assess'] - F - 0.1, 0.5)}
{pop_in("#k2", T['explain'] - F - 0.1, 0.5)}
""")

# ================================================================== 9. CAPTIONS (centre band y 606-726)
for name, (k0, k1, chunks) in CAP_RUNS.items():
    a0, a1 = S[k0] if name != "g" else film("G1", 0.78), E_[k1] if name != "d" else film("G1", 0.78)
    times = [film(k, s) for k, s, _ in chunks] + [a1]
    body, js = [], []
    for j, (_, _, txt) in enumerate(chunks):
        a, b = r(max(0, times[j] - a0)), r(times[j + 1] - a0)
        body.append(f'    <div class="cpn on" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 12, clipPath: "inset(0 0 100% 0)" }}, {{ y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps_{name}", a0, a1, f"""
    .cpn {{ position: absolute; left: {CX - 350}px; top: 610px; width: 700px; text-align: center; opacity: 0; }}
    .cpn span {{ display: inline-block; max-width: 700px; padding: 10px 20px 10px; border-radius: 14px; background: rgba(14,26,58,0.9);
                 border-bottom: 5px solid #FFD60A; font-weight: 800; font-size: 40px; line-height: 1.12; color: #fff; }}
    .cpn em {{ font-style: normal; color: #FFD60A; }}
""", "\n".join(body), "\n".join(js), z=8)

# ================================================================== 10. END CARD
add("endcard", BODY, TOTAL, f"""
    #bg {{ position: absolute; inset: 0; background: repeating-linear-gradient(135deg, rgba(255,214,10,0.07) 0 28px, transparent 28px 56px), #0E1A3A; }}
    .ec {{ position: absolute; left: {CX - 370}px; width: 740px; text-align: center; color: #fff; }}
    #e1 {{ top: 330px; font-size: 64px; line-height: 1; opacity: 0; }}
    #e1 b {{ display: inline-block; margin-top: 8px; font-size: 104px; font-weight: 400; color: #FFD60A; }}
    #e2 {{ top: 530px; font-size: 40px; font-weight: 800; opacity: 0; }}
    #e3 {{ top: 610px; opacity: 0; }}
    #e3 span {{ display: inline-flex; align-items: center; gap: 16px; padding: 12px 28px 8px 14px; border-radius: 16px; background: #fff; color: #0E1A3A; font-size: 40px; line-height: 1.02; text-align: left; }}
    #e3 img {{ width: 80px; height: 80px; }}
    #e4 {{ top: 770px; opacity: 0; }}
    #e4 .pb {{ display: inline-block; padding: 18px 36px 10px; border-radius: 26px; background: #FFD60A; color: #0E1A3A; box-shadow: 0 0 0 6px #E5232B, 0 14px 30px rgba(0,0,0,0.4); }}
    #e4 .pb .a {{ font-size: 40px; line-height: 1; color: #E5232B; }}
    #e4 .pb .b {{ margin-top: 8px; font-size: 38px; line-height: 1; white-space: nowrap; }}
    #e5 {{ top: 970px; font-size: 32px; line-height: 1.25; font-weight: 700; color: #C9D0E6; opacity: 0; }}
""", """
    <div id="bg"></div>
    <div class="ec bg" id="e1">BUKAN<br><b>GIMMICK</b></div>
    <div class="ec on" id="e2">Rawatan ikut tahap sakit anda.</div>
    <div class="ec bg" id="e3"><span><img src="assets/logo_urban.png" alt="">URBAN SPORTS<br>&amp; REHAB CENTRE</span></div>
    <div class="ec bg" id="e4"><div class="pb"><div class="a">HUBUNGI SEKARANG!</div><div class="b">WhatsApp 017-800 8083</div></div></div>
    <div class="ec on" id="e5">Taman Mount Austin, Johor Bahru<br>link di bio</div>
""", """
    tl.fromTo("#bg", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0);
    tl.fromTo("#e1", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }, 0.2);
    tl.fromTo("#e2", { opacity: 0 }, { opacity: 1, duration: 0.2 }, 0.4);
    tl.fromTo("#e3", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)" }, 0.5);
    tl.fromTo("#e4", { opacity: 0, scale: 0.5, rotation: -6 }, { opacity: 1, scale: 1, rotation: -2, duration: 0.32, ease: "back.out(2.6)" }, 0.65);
    tl.fromTo("#e5", { opacity: 0 }, { opacity: 1, duration: 0.2 }, 0.8);
    tl.to("#e4 .pb", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.2);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), few and quiet
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("register", 0.12, 0.11), ("punch", T["gimmick"], 0.14),
        ("pop", T["session"] - 0.2, 0.08),
        ("pop", T["possible"] - 0.05, 0.07), ("pop", T["realistic"], 0.07), ("denied", T["no"], 0.11),
        ("tick", T["month"], 0.1), ("swipe", T["onetime2"], 0.08),
        ("swipe", T["long"], 0.08),
        ("tick", T["n7"], 0.1), ("tick", T["n5"], 0.1), ("tick", T["n4"], 0.1),
        ("ping", T["exp"] + 0.7, 0.07), ("pop", T["assess"], 0.07), ("pop", T["explain"], 0.07)]
CUES += [("sglitch", S[k], 0.1) for k in ORDER if k in TRANS]
CUES += [("whoosh_a", BODY, 0.12), ("register", BODY + 0.75, 0.09)]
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
HEADS = {"WA0008": (420, 480), "WA0009": (465, 503)}   # punch-in origin (head centre x, head top y) in footage coords
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    ox, oy = HEADS[s["clip"]]
    n_in_run = 0
    for kk in reversed(ORDER[:i]):
        if SEG[kk]["clip"] != s["clip"] or kk in TRANS:
            break
        n_in_run += 1
    if k in TRANS:
        n_in_run = 0
    zoom = 1.07 if n_in_run % 2 else 1.0
    vids.append(f'''      <div id="w{i}" class="vw"><div id="p{i}" class="pi" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div></div>''')
    js.append(f'tl.fromTo("#p{i}", {{ scale: {zoom} }}, {{ scale: {r(zoom + 0.02)}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if k in TRANS:     # CRT channel flip in
        js.append(f'tl.fromTo("#w{i}", {{ scaleY: 0.03, filter: "brightness(3) saturate(0)" }}, {{ scaleY: 1, filter: "brightness(1) saturate(1)", '
                  f'duration: 0.22, ease: "power3.out" }}, {s["start"]});')
    if i < len(ORDER) - 1 and ORDER[i + 1] in TRANS:   # CRT out
        a = r(s["start"] + s["dur"] - 0.12)
        js.append(f'tl.to("#w{i}", {{ scaleY: 0.03, filter: "brightness(3) saturate(0)", duration: 0.12, ease: "power3.in" }}, {a});')
    if i == len(ORDER) - 1:
        js.append(f'tl.to("#w{i}", {{ scaleY: 0.03, filter: "brightness(3) saturate(0)", duration: 0.22, ease: "power3.in" }}, {r(s["start"] + s["dur"] - 0.22)});')

QUIET = 0.06
pts_ = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.3), "v": 0.7}, {"t": r(TOTAL - 0.9), "v": 0.7}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts_}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/lobby.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="1.0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0E1A3A; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #0E1A3A; }}
      #film {{ position: absolute; left: 0; top: {DY}px; width: {W}px; height: {H}px; z-index: 1; }}
      .vw, .pi {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      .vw {{ transform-origin: 50% 760px; }}
      .pi video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #hdr {{ position: absolute; left: 0; top: 0; width: {W}px; height: {DY}px; z-index: 3;
              background: radial-gradient(circle, rgba(255,214,10,0.16) 2px, transparent 2.5px) 0 0 / 22px 22px, linear-gradient(180deg, #0B1530, #14244F);
              border-bottom: 6px solid #FFD60A; box-shadow: 0 10px 24px rgba(0,0,0,0.45); }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid #FFD60A; }}
      #wm {{ position: absolute; left: 600px; top: 1700px; z-index: 10; font: 400 48px BG, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <div id="film">
{chr(10).join(vids)}
      </div>
      <div id="hdr"></div>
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

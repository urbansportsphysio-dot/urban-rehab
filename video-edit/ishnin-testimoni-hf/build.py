"""HyperFrames project generator: patient testimonial "Ishnin" (Abah) for Urban Sports & Rehab Centre.

Sources (Drive):
- 13cBTAsoJzgXRVK56JWsE6aF9Dv0iviIs: IMG_9941.MOV (4K HEVC portrait, 153 s). His daughter (pink top, patterned tudung)
  sits next to Abah (kopiah, wheelchair) in front of the clinic's "Best Service 2024 / Top Physiotherapy Clinics in Johor"
  banner and talks. Abah does not speak.
- 1f0IXgwF1f1kCLF_FmfGcIYlxA7e50Qxu ("Testimoni ishnin"): four WhatsApp B-roll clips of his sessions, no usable speech
  (Whisper only invents "Terima kasih" on the room tone):
  WA0066 parallel bars and leg work (464x832), WA0067 ball work with two physios, WA0068 arm raise with a yellow band in
  the wheelchair, WA0069 arm work on the board (close-up).

Transcript (faster-whisper large-v3, BM; she speaks slowly, with long pauses):
  "Saya datang ke sini sebab... sebelum ni Abah boleh jalan dengan tongkat. Tapi lepas Mac dia jatuh tu, terus dia tak
  boleh jalan. Selepas ni saya cuba usahakan untuk mungkin perlu fizio. So sebenarnya sebab saya tak tahu kenapa selepas
  jatuh tu tak boleh jalan. Takut... tak pasti sama ada dia tak boleh jalan sebab jatuh tu, efek daripada brain ataupun
  confidence level dia tu. Terus tak ada confidence untuk dia, takut dia jatuh semula. So bila dia kat sini, staf fizio kat
  sini buat semua exercise yang sesuai untuk Abah saya dan... apa yang saya nampak, sekarang ni dia punya confidence tu
  nampak lebih lagi. Sebelum ni nak berdiri dia macam memang tak boleh berdiri langsung, memang takut kalau berdiri dia akan
  tumbang. Maksudnya dia tak boleh. So sekarang dia boleh. Kalau kita kira sampai 10, dia boleh berdiri tanpa tumbang lah,
  walaupun dia pegang [untuk] support. Kemudian saya nampak tangan kanan dia sebelum ni memang sangat ketat kalau saya
  angkat. Tapi sekarang ni dia dah boleh angkat tinggi lah. Dia dah kurang ketat macam tak sebelum ni. So apa lagi...
  So saya sangat recommend sekiranya sesiapa yang ada masalah yang perlukan fizioterapi dekat sini, boleh membantu banyak
  masalah. Dan mereka beri dengan penuh skill, dengan profesional dan efektif. Saya tengok sangat berkesan apa yang dia
  ajarkan, dan sikit sebanyak dekat rumah nanti dia ada bagi saya idea untuk saya teruskan lagi lah kat rumah."
  The word after "Tapi lepas" (15.84-16.32 s) is "Mac" (confirmed by the client). The patient is Pakcik Ishnin; his
  daughter calls him "Abah" and the captions keep her words.

Edit (about 51 s): every voice piece was transcribed on its own and as a joined run (concat_check): all words whole.
- Hook: the before/after of standing, "Sebelum ni nak berdiri dia macam memang tak boleh berdiri langsung. So sekarang dia
  boleh. Kalau kita kira sampai 10, dia boleh berdiri tanpa tumbang lah."
- Story: tongkat -> fell -> cannot walk -> no confidence -> the physios do the right exercises.
- Results: the right arm was very stiff, now he can lift it high, less stiff.
- CTA: "Saya sangat recommend. Penuh skill, dengan profesional dan efektif. Saya tengok sangat berkesan apa yang dia
  ajarkan."
- Cut: the intro, "Selepas ni saya cuba usahakan...", the "brain ataupun confidence level" doubt, "apa yang saya nampak",
  "Maksudnya dia tak boleh", "walaupun dia pegang support", "So apa lagi", "sekiranya sesiapa ... banyak masalah", the
  home-exercise closing, and the long pauses inside sentences ("staf ... fizio ... buat semua ... exercise").
Her voice runs continuously; the B-roll covers the jump cuts (an L-cut over muted B-roll). Cuts that stay on her face get
a 1.00 / 1.07 punch-in.

Framing (MediaPipe head union, head_union.py; WA0068 measured by hand because the model misses the turned faces):
- IMG9941 (A-roll): heads x 198-826, y 795-1169 -> cards y 300-620, captions y 640.
- WA0066: patient's head top-left x 165-509, y 255-599; physio (tudung, back turned) lower right x 600-1000, y 950-1400 ->
  the counter goes top-right (x 560-860), captions y 640.
- WA0067: heads y 697-1004 -> card on top, captions low (y 1050, narrow).
- WA0068: heads y 900-1300 -> card on top, captions y 640.
- WA0069: patient's head y 30-689 -> card y 740, captions low (y 1090, narrow).

Look (new): "Kad Kemajuan Pesakit", cream progress cards with a teal header strip, coral for "dulu/sebelum", green for
"sekarang". Palette: cream #FFF8EC, teal #0F5C63, coral #E8684A, green #2E9E5B, sun #FFC857, ink #1D2A30.
Fonts (not used before): Fredoka (headings), Hanken Grotesk (captions, chips), Lora Italic (the quote).
Music: Heartwarming (Kevin MacLeod, CC BY 4.0), started so its own ending lands on the end card. SFX (Sonniss GDC premium:
page turn, chime; plus the house pop/swipe/ping), few and quiet.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, re, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
CX = 518            # 0.48 W
CW = 720            # x 158-878


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ voice pieces (all from IMG9941), film timeline
A = "IMG9941"
# ends sit in the silence after her last word where there is one (40 ms RMS < -55 dB); where the next word follows at
# once (h3 "lah"->"walaupun", t1 "ketat"->"kalau", t4 "ketat"->"macam", s6 "saya"->"dan") the cut sits in the gap.
EDIT = [("h1", 66.68, 71.80), ("h2", 77.48, 79.06), ("h3", 79.74, 83.86),
        ("s1", 11.14, 19.06), ("s2", 39.46, 45.66), ("s3", 45.96, 47.38), ("s4", 50.72, 52.40), ("s5", 52.74, 53.68), ("s6", 54.22, 56.36),
        ("t1", 89.88, 92.62), ("t2", 94.40, 96.12), ("t3", 96.76, 98.24), ("t4", 100.00, 101.04),
        ("c1", 110.62, 112.60), ("c2", 130.58, 134.04), ("c3", 134.48, 139.00)]
SEG, ORDER, t = {}, [], 0.0
for k, a, b in EDIT:
    SEG[k] = dict(src=a, start=r(t), dur=r(b - a)); t += b - a; ORDER.append(k)
BODY = r(t)
END = 3.6
TOTAL = r(BODY + END)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}


def film(k, src):
    return r(S[k] + src - SEG[k]["src"])


# ------------------------------------------------------------------ B-roll over her voice (muted)
#            clip, film start, film end, media start
BROLL = [("WA0066", S["h3"], E_["h3"], 0.3),
         ("WA0067", film("s2", 42.30), film("s2", 42.30) + 6.15, 0.05),
         ("WA0066", film("s2", 42.30) + 6.15, E_["s6"], 4.3),
         ("WA0069", S["t1"], film("t2", 94.75), 0.4),     # 69 holds into t2 so "sangat ketat" can be read
         ("WA0068", film("t2", 94.75), E_["t4"], 0.25)]
BROLL = [(c, r(a), r(b), m) for c, a, b, m in BROLL]


def shot_at(tt):
    cur = A
    for c, a, b, _ in BROLL:
        if a <= tt < b:
            cur = c
    return cur


CAPY = {A: 640, "WA0066": 640, "WA0068": 640, "WA0067": 1050, "WA0069": 1090}
LOW = {"WA0067", "WA0069"}      # below y 840: narrow (right edge <= 780)

T = dict(berdiri=film("h1", 67.96), langsung=film("h1", 70.62), sekarang=film("h2", 77.56), kira=film("h3", 80.24),
         sepuluh=film("h3", 80.92), tanpa=film("h3", 82.24),
         tongkat=film("s1", 13.68), jatuh=film("s1", 16.48), takjalan=film("s1", 17.94), confidence=film("s2", 39.68),
         jatuhsemula=film("s2", 41.58), sesuai=film("s6", 54.30),
         ketat=film("t1", 92.32), angkat=film("t3", 96.96), kurang=film("t4", 100.10),
         recommend=film("c1", 111.40), skill=film("c2", 131.76), prof=film("c2", 132.60), efektif=film("c3", 134.62),
         berkesan=film("c3", 136.78))

CAP_RUNS = {
    "a": ("h1", "h3", [("h1", 66.68, "Sebelum ni nak <em>berdiri</em>,"), ("h1", 68.72, "dia macam memang <em>tak boleh berdiri langsung</em>."),
                       ("h2", 77.48, "So <em>sekarang dia boleh</em>."), ("h3", 79.74, "Kalau kita kira <em>sampai 10</em>,"),
                       ("h3", 81.26, "dia boleh berdiri <em>tanpa tumbang</em> lah.")]),
    "b": ("s1", "s6", [("s1", 11.14, "Sebelum ni Abah boleh jalan <em>dengan tongkat</em>."), ("s1", 14.30, "Tapi lepas Mac dia <em>jatuh</em> tu,"),
                       ("s1", 17.00, "terus dia <em>tak boleh jalan</em>."), ("s2", 39.46, "Tak ada <em>confidence</em> untuk dia, takut dia <em>jatuh semula</em>."), ("s2", 42.36, "So bila dia kat sini,"),
                       ("s2", 44.40, "staf fizio buat <em>semua exercise</em>"), ("s5", 52.74, "yang <em>sesuai</em> untuk Abah saya.")]),
    "c": ("t1", "t4", [("t1", 89.88, "Tangan kanan dia sebelum ni"), ("t1", 91.84, "memang <em>sangat ketat</em>."),
                       ("t2", 94.75, "Tapi sekarang ni dia dah boleh"), ("t3", 97.16, "<em>angkat tinggi</em> lah. Dah <em>kurang ketat</em>.")]),
    "d": ("c1", "c3", [("c1", 110.78, "Saya <em>sangat recommend</em>."), ("c2", 130.58, "Penuh <em>skill</em>, dengan <em>profesional</em>"),
                       ("c3", 134.48, "dan <em>efektif</em>."), ("c3", 135.70, "Saya tengok <em>sangat berkesan</em>"),
                       ("c3", 137.52, "apa yang dia ajarkan.")]),
}

# ------------------------------------------------------------------ look
CR, TL, CO, GN, SU, INK = "#FFF8EC", "#0F5C63", "#E8684A", "#2E9E5B", "#FFC857", "#1D2A30"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-{st}.woff2') format('woff2'); font-weight: {w}; font-style: {st}; font-display: block; }}"
    for fam, f, w, st in (("FD", "fredoka", 600, "normal"), ("FD", "fredoka", 700, "normal"), ("HG", "hanken-grotesk", 600, "normal"),
                          ("HG", "hanken-grotesk", 800, "normal"), ("LO", "lora", 600, "italic")))
BASE_CSS = f"""
    .fd {{ font-family: 'FD', sans-serif; font-weight: 700; }}
    .hg {{ font-family: 'HG', sans-serif; font-weight: 800; }}
    .lo {{ font-family: 'LO', serif; font-weight: 600; font-style: italic; }}
    .kd {{ position: absolute; left: {CX - CW // 2}px; width: {CW}px; border-radius: 26px; background: {CR}; color: {INK}; opacity: 0;
          box-shadow: 0 18px 40px rgba(0,0,0,0.38), inset 0 0 0 3px rgba(15,92,99,0.18); overflow: hidden; }}
    .kd .hd {{ display: flex; align-items: center; gap: 12px; padding: 12px 26px 10px; background: {TL}; color: #fff; font-size: 30px; line-height: 1;
              letter-spacing: 0.06em; }}
    .kd .bd {{ padding: 18px 26px 22px; }}
    .rw {{ display: flex; align-items: center; gap: 16px; opacity: 0; }}
    .tg {{ flex: none; display: inline-block; padding: 9px 16px 7px; border-radius: 12px; color: #fff; font-size: 30px; line-height: 1; letter-spacing: 0.04em; }}
    .ok {{ color: {GN}; }} .no {{ color: {CO}; }}
"""
TICK = f'<svg width="50" height="44" viewBox="0 0 70 60"><path d="M8 32 L26 50 L62 8" fill="none" stroke="{GN}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS = f'<svg width="40" height="40" viewBox="0 0 60 60"><path d="M10 10 L50 50 M50 10 L10 50" fill="none" stroke="{CO}" stroke-width="12" stroke-linecap="round"/></svg>'
STAR = f'<svg width="74" height="72" viewBox="0 0 24 23"><path d="M12 1.5l3.1 6.6 7.2.9-5.3 5 1.4 7.1L12 17.6 5.6 21.1 7 14 1.7 9l7.2-.9z" fill="{SU}" stroke="#C98A12" stroke-width="1"/></svg>'
HEART = '<svg width="30" height="28" viewBox="0 0 24 22"><path d="M12 21s-9-5.6-9-12.2C3 5 5.6 2.6 8.6 2.6c1.6 0 2.8.8 3.4 1.9.6-1.1 1.8-1.9 3.4-1.9C18.4 2.6 21 5 21 8.8 21 15.4 12 21 12 21z" fill="#FF8C7A"/></svg>'


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; color: {INK}; }}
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


def card_in(sel, at):      # the card slides up and settles
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, y: 40, scale: 0.96 }}, '
            f'{{ opacity: 1, y: 0, scale: 1, duration: 0.34, ease: "back.out(1.8)" }}, {r(max(0.02, at))});')


def row_in(sel, at):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.26, ease: "power3.out" }}, {r(max(0.02, at))});'


def pop_in(sel, at, s0=0.4):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2.6)" }}, {r(max(0.02, at))});'


def out(sel, at, d=0.18):
    return f'    tl.fromTo("{sel}", {{ opacity: 1 }}, {{ opacity: 0, duration: {d}, ease: "power2.in", immediateRender: false }}, {r(at)});'


# ================================================================== 1. HOOK (A-roll): DULU TAK BOLEH BERDIRI -> SEKARANG BOLEH
F = 0.0
add("hook", 0, S["h3"] + 0.2, f"""
    #hk {{ top: 300px; }}
    #hk .bd {{ text-align: center; }}
    #hk .t1 {{ font-size: 46px; line-height: 1.08; }}
    #hk .t1 b {{ font-weight: 700; color: {CO}; }}
    #hk .t2 {{ margin-top: 14px; display: flex; justify-content: center; align-items: center; gap: 12px; font-size: 58px; line-height: 1; color: {GN}; opacity: 0; }}
""", f"""
    <div class="kd" id="hk"><div class="hd hg">{HEART}TESTIMONI PAKCIK ISHNIN</div>
      <div class="bd"><div class="t1 fd" id="k1">DULU: <b>TAK BOLEH BERDIRI</b> LANGSUNG</div>
        <div class="t2 fd" id="k2">SEKARANG? BOLEH! {TICK}</div></div></div>
""", f"""
{card_in("#hk", 0.05)}
    tl.fromTo("#k1", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {r(min(0.25, T['berdiri'] - F - 0.3))});
{pop_in("#k2", T['sekarang'] - F - 0.05, 0.5)}
{out("#hk", S['h3'] - F)}
""")

# ================================================================== 2. COUNTER on WA0066 (top-right, clear of his head)
F = S["h3"]
CIRC = 2 * 3.14159 * 104
# the ring fills while she counts ("kira sampai 10"); the number lands on "10" (rolling digits would be unreadable)
add("counter", F, E_["h3"], f"""
    #ct {{ position: absolute; left: 560px; top: 300px; width: 300px; text-align: center; opacity: 0; }}
    #ct .ring {{ position: relative; width: 240px; height: 240px; margin: 0 auto; border-radius: 50%; background: {CR}; box-shadow: 0 16px 36px rgba(0,0,0,0.4); }}
    #ct svg {{ position: absolute; left: 0; top: 0; }}
    #ct .n {{ position: absolute; left: 0; right: 0; top: 50px; font-size: 112px; line-height: 1; color: {TL}; opacity: 0; }}
    #ct .u {{ position: absolute; left: 0; right: 0; top: 160px; font-size: 30px; line-height: 1; color: {TL}; opacity: 0; letter-spacing: 0.1em; }}
    #ct .lb {{ margin-top: 14px; display: inline-block; padding: 10px 16px 8px; border-radius: 14px; background: {GN}; color: #fff; font-size: 30px; line-height: 1.05; opacity: 0; }}
""", f"""
    <div id="ct"><div class="ring"><svg width="240" height="240" viewBox="0 0 240 240"><circle cx="120" cy="120" r="104" fill="none" stroke="#E8E1D3" stroke-width="16"/>
      <circle id="arc" cx="120" cy="120" r="104" fill="none" stroke="{GN}" stroke-width="16" stroke-linecap="round" transform="rotate(-90 120 120)"
              stroke-dasharray="{CIRC:.1f}" stroke-dashoffset="{CIRC:.1f}"/></svg>
      <span class="n fd" id="n10">10</span><span class="u hg" id="un">SAAT</span></div>
      <div class="lb hg" id="lb">BERDIRI TANPA<br>TUMBANG</div></div>
""", f"""
{pop_in("#ct", 0.15, 0.6)}
    tl.fromTo("#arc", {{ strokeDashoffset: {CIRC:.1f} }}, {{ strokeDashoffset: 0, duration: {r(T['sepuluh'] + 0.12 - T['kira'])}, ease: "none" }}, {r(T['kira'] - F)});
{pop_in("#n10", T['sepuluh'] - F - 0.05, 0.3)}
{pop_in("#un", T['sepuluh'] - F + 0.1, 0.5)}
{pop_in("#lb", T['tanpa'] - F - 0.35, 0.5)}
{out("#ct", E_['h3'] - F - 0.2)}
""")

# ================================================================== 3. STORY (A-roll): SEBELUM tongkat -> LEPAS JATUH -> takut
F = S["s1"]
CANE = '<svg width="34" height="44" viewBox="0 0 34 44"><path d="M8 10 C8 2 22 2 22 10 L22 42" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>'
end_story = film("s2", 42.30)
add("story", F, end_story + 0.25, f"""
    #st {{ top: 300px; }}
    #st .rw {{ margin-top: 12px; font-size: 40px; line-height: 1.05; }}
    #st .rw:first-child {{ margin-top: 0; }}
    #st .tg {{ display: inline-flex; align-items: center; gap: 6px; }}
""", f"""
    <div class="kd" id="st"><div class="hd hg">KISAH PAKCIK ISHNIN</div>
      <div class="bd"><div class="rw" id="r1"><span class="tg hg" style="background:{TL}">{CANE}SEBELUM</span><span class="fd">Jalan dengan tongkat</span></div>
        <div class="rw" id="r2"><span class="tg hg" style="background:{CO}">LEPAS JATUH</span><span class="fd no">Tak boleh jalan</span>{CROSS}</div>
        <div class="rw" id="r3"><span class="tg hg" style="background:#B7791F">HILANG YAKIN</span><span class="fd">Takut jatuh semula</span></div></div></div>
""", f"""
{card_in("#st", 0.05)}
{row_in("#r1", T['tongkat'] - F - 0.5)}
{row_in("#r2", T['takjalan'] - F - 0.4)}
    tl.fromTo("#r2", {{ x: 0 }}, {{ keyframes: [{{ x: 8, duration: 0.05 }}, {{ x: -6, duration: 0.05 }}, {{ x: 0, duration: 0.05 }}], immediateRender: false }}, {r(T['takjalan'] - F - 0.1)});
{row_in("#r3", T['confidence'] - F - 0.2)}
{out("#st", end_story - F)}
""")

# ================================================================== 4. AT URBAN (WA0067): exercise that suits Abah
F = end_story
b2_end = BROLL[1][2]
add("urban", F, b2_end, f"""
    #ur {{ top: 330px; }}
    #ur .bd {{ text-align: center; }}
    #ur .l1 {{ font-size: 44px; line-height: 1.05; }}
    #ur .l2 {{ margin-top: 12px; display: inline-flex; align-items: center; gap: 12px; font-size: 50px; line-height: 1; color: {GN}; opacity: 0; }}
""", f"""
    <div class="kd" id="ur"><div class="hd hg"><img src="assets/logo_urban.png" style="width:34px;height:34px;border-radius:8px;background:#fff" alt="">DI URBAN</div>
      <div class="bd"><div class="l1 fd">Staf fizio buat exercise</div><div class="l2 fd" id="u2">YANG SESUAI {TICK}</div></div></div>
""", f"""
{card_in("#ur", 0.3)}
{pop_in("#u2", T['sesuai'] - F - 0.15 if T['sesuai'] < b2_end else 1.6, 0.5)}
{out("#ur", b2_end - F - 0.2)}
""")

# ================================================================== 5. ARM (WA0069 then WA0068): SANGAT KETAT -> ANGKAT TINGGI, KURANG KETAT
F = S["t1"]
add("ketat", F, BROLL[3][2], f"""
    #kt {{ top: 740px; left: {CX - 260}px; width: 520px; }}
    #kt .bd {{ text-align: center; }}
    #kt .l1 {{ font-size: 40px; line-height: 1; }}
    #kt .bar {{ position: relative; height: 30px; margin-top: 14px; border-radius: 15px; background: #EADFCB; overflow: hidden; }}
    #kt .bar i {{ position: absolute; left: 0; top: 0; bottom: 0; width: 100%; border-radius: 15px; background: {CO}; transform-origin: 0 50%; }}
    #kt .l2 {{ margin-top: 10px; font-size: 34px; line-height: 1; color: {CO}; opacity: 0; }}
""", f"""
    <div class="kd" id="kt"><div class="hd hg">TANGAN KANAN</div>
      <div class="bd"><div class="l1 fd">SEBELUM</div><div class="bar"><i id="kb"></i></div><div class="l2 fd" id="k3">SANGAT KETAT</div></div></div>
""", f"""
{card_in("#kt", 0.1)}
    tl.fromTo("#kb", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.out" }}, 0.45);
{pop_in("#k3", T['ketat'] - F - 0.2, 0.6)}
""")
F = BROLL[4][1]
add("angkat", F, E_["t4"] + 0.2, f"""
    #ak {{ top: 300px; }}
    #ak .rw {{ margin-top: 12px; font-size: 44px; line-height: 1.05; }}
    #ak .rw:first-child {{ margin-top: 0; }}
    #ak .up {{ display: inline-block; }}
    #ak .bar {{ position: relative; flex: 1; height: 26px; border-radius: 13px; background: #EADFCB; overflow: hidden; }}
    #ak .bar i {{ position: absolute; left: 0; top: 0; bottom: 0; width: 100%; border-radius: 13px; transform-origin: 0 50%; }}
""", f"""
    <div class="kd" id="ak"><div class="hd hg">SEKARANG</div>
      <div class="bd"><div class="rw" id="a1"><span class="fd ok">Boleh angkat tinggi</span><span class="up fd ok" id="ar">&#8593;</span>{TICK}</div>
        <div class="rw" id="a2"><span class="fd ok">Kurang ketat</span><span class="bar"><i id="ab" style="background:{GN}"></i></span></div></div></div>
""", f"""
{card_in("#ak", 0.05)}
{row_in("#a1", T['angkat'] - F - 0.2)}
    tl.fromTo("#ar", {{ y: 14 }}, {{ y: -10, duration: 0.3, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {r(T['angkat'] - F + 0.1)});
{row_in("#a2", T['kurang'] - F - 0.3)}
    tl.fromTo("#ab", {{ scaleX: 1, backgroundColor: "{CO}" }}, {{ scaleX: 0.3, backgroundColor: "{GN}", duration: 0.6, ease: "power2.inOut", immediateRender: false }}, {r(T['kurang'] - F)});
""")

# ================================================================== 6. RECOMMEND (A-roll): 5 stars, SKILL / PROFESIONAL / EFEKTIF, quote
F = S["c1"]
stars = "".join(f'<span class="s" id="s{i}">{STAR}</span>' for i in range(5))
add("recommend", F, BODY + 0.3, f"""
    #rc {{ top: 300px; }}
    #rc .bd {{ text-align: center; padding-top: 14px; }}
    #rc .st {{ display: flex; justify-content: center; gap: 6px; }}
    #rc .st .s {{ opacity: 0; }}
    #rc .t {{ margin-top: 6px; font-size: 52px; line-height: 1; color: {TL}; opacity: 0; }}
    #rc .ch {{ margin-top: 16px; display: flex; justify-content: center; gap: 12px; }}
    #rc .ch span {{ display: inline-flex; align-items: center; gap: 6px; padding: 9px 14px 7px; border-radius: 12px; background: #E3F2E8; color: {GN};
                   font-size: 30px; line-height: 1; opacity: 0; }}
    #rc .q {{ margin-top: 14px; font-size: 40px; line-height: 1.1; color: {INK}; opacity: 0; }}
""", f"""
    <div class="kd" id="rc"><div class="hd hg">{HEART}KATA ANAK PAKCIK ISHNIN</div>
      <div class="bd"><div class="st">{stars}</div><div class="t fd" id="rt">SANGAT RECOMMEND!</div>
        <div class="ch hg"><span id="c1">&#10003; SKILL</span><span id="c2">&#10003; PROFESIONAL</span><span id="c3">&#10003; EFEKTIF</span></div>
        <div class="q lo" id="rq">&ldquo;Saya tengok sangat berkesan.&rdquo;</div></div></div>
""", f"""
{card_in("#rc", 0.05)}
""" + "\n".join(pop_in(f"#s{i}", 0.35 + i * 0.09, 0.2) for i in range(5)) + f"""
{pop_in("#rt", T['recommend'] - F - 0.35, 0.6)}
{pop_in("#c1", T['skill'] - F - 0.1, 0.5)}
{pop_in("#c2", T['prof'] - F - 0.1, 0.5)}
{pop_in("#c3", T['efektif'] - F - 0.1, 0.5)}
    tl.fromTo("#rq", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {r(T['berkesan'] - F - 0.6)});
""")

# ================================================================== 7. CAPTIONS (per chunk: y from the shot under it)
def floor_(txt):
    return 0.45 + 0.225 * len(re.sub("<[^>]+>", "", txt).split())


carry = 0.0
for name, (k0, k1, chunks) in CAP_RUNS.items():
    a0 = r(S[k0] + carry)
    times = [film(k, s) for k, s, _ in chunks]
    times[0] = max(times[0], a0)
    last = times[-1]; fl = floor_(chunks[-1][2])
    times[-1] = r(max(last - 0.2, min(last, E_[k1] - fl)))
    a1 = r(max(E_[k1], times[-1] + fl)) if k1 != ORDER[-1] else E_[k1]
    carry = r(a1 - E_[k1])
    times.append(a1)
    body, js = [], []
    for j, (_, _, txt) in enumerate(chunks):
        a, b = r(max(0, times[j] - a0)), r(times[j + 1] - a0)
        sh = shot_at(times[j] + 0.05)
        cls = "cpn low" if sh in LOW else "cpn"
        body.append(f'    <div class="{cls}" id="c{j}" style="top: {CAPY[sh]}px;"><span class="hg">{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 12, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps_{name}", a0, a1, f"""
    .cpn {{ position: absolute; left: {CX - CW // 2}px; width: {CW}px; text-align: center; opacity: 0; }}
    .cpn.low {{ left: {CX - 260}px; width: 520px; }}
    .cpn span {{ display: inline-block; max-width: {CW}px; padding: 9px 22px 11px; border-radius: 16px; background: rgba(15,92,99,0.92);
                 font-size: 42px; line-height: 1.16; color: #fff; box-shadow: 0 8px 18px rgba(0,0,0,0.3); }}
    .cpn.low span {{ max-width: 520px; font-size: 38px; }}
    .cpn em {{ font-style: normal; color: {SU}; }}
""", "\n".join(body), "\n".join(js), z=8)

# ================================================================== 8. END CARD
add("endcard", BODY, TOTAL, f"""
    #bg {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 30%, #FFFDF7 0%, {CR} 55%, #F3E6CF 100%); opacity: 0; }}
    .ec {{ position: absolute; left: {CX - 340}px; width: 680px; text-align: center; color: {INK}; }}
    #e0 {{ top: 330px; opacity: 0; }}
    #e0 img {{ width: 150px; height: 150px; border-radius: 30px; background: #fff; box-shadow: 0 12px 30px rgba(0,0,0,0.18); }}
    #e1 {{ top: 510px; font-size: 64px; line-height: 1.04; color: {TL}; }}
    #e2 {{ top: 660px; font-size: 40px; line-height: 1.1; color: {CO}; }}
    #e3 {{ top: 760px; opacity: 0; }}
    #e3 span {{ display: inline-block; padding: 16px 30px 12px; border-radius: 16px; background: {GN}; color: #fff; font-size: 42px; line-height: 1; white-space: nowrap; }}
    #e4 {{ top: 860px; font-size: 32px; line-height: 1.3; color: #4A5A60; }}
""", f"""
    <div id="bg"></div>
    <div class="ec" id="e0"><img src="assets/logo_urban.png" alt=""></div>
    <div class="ec fd" id="e1">URBAN SPORTS &amp;<br>REHAB CENTRE</div>
    <div class="ec lo" id="e2">Setiap langkah kecil bermakna.</div>
    <div class="ec hg" id="e3"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec hg" id="e4">Taman Mount Austin, Johor Bahru<br>link di bio</div>
""", f"""
    tl.fromTo("#bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 0.3);
{pop_in("#e0", 0.4, 0.5)}
    tl.fromTo("#e1", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, 0.5);
    tl.fromTo("#e2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 0.65);
    tl.fromTo("#e3", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 0.75);
    tl.fromTo("#e4", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.8);
""", z=9)

# ================================================================== SFX (few, quiet)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("page", 0.05, 0.10), ("chime", T["sekarang"] - 0.05, 0.06), ("ping", T["sepuluh"] + 0.12, 0.04), ("pop", T["tanpa"] - 0.2, 0.05),
        ("page", S["s1"] + 0.05, 0.08), ("pop", T["takjalan"] - 0.4, 0.05),
        ("page", film("s2", 42.30) + 0.3, 0.07), ("pop", T["sesuai"] - 0.15, 0.05),
        ("page", S["t1"] + 0.1, 0.07), ("chime", T["angkat"] - 0.2, 0.05),
        ("page", S["c1"] + 0.05, 0.08), ("chime", S["c1"] + 0.35, 0.05), ("pop", T["skill"] - 0.1, 0.04), ("pop", T["efektif"] - 0.1, 0.04),
        ("whoosh_a", BODY + 0.15, 0.08)]
CUES += [("swipe", a - 0.04, 0.05) for _, a, _, _ in BROLL if all(abs(a - b2) > 0.05 for _, _, b2, _ in BROLL)]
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

# ================================================================== ROOT: A-roll pieces (voice + picture), B-roll on top
OX, OY = 512, 980      # punch-in origin: between their two faces
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    zoom = 1.07 if i % 2 else 1.0
    vids.append(f'''      <div id="p{i}" class="pi" style="transform-origin: {OX}px {OY}px;">
        <video id="v{i}" class="clip" src="assets/footage/{A}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#p{i}", {{ scale: {zoom} }}, {{ scale: {r(zoom + 0.02)}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if i == len(ORDER) - 1:
        js.append(f'tl.fromTo("#p{i}", {{ filter: "brightness(1)" }}, {{ filter: "brightness(1.5)", duration: 0.3, ease: "power2.in", immediateRender: false }}, {r(s["start"] + s["dur"] - 0.3)});')
for j, (c, a, b, m) in enumerate(BROLL):
    nxt = BROLL[j + 1] if j + 1 < len(BROLL) else None
    chained = nxt is not None and abs(nxt[1] - b) < 0.05
    b_vis = r(b + 0.25) if chained else b          # stay under the next B-roll while it fades in
    vids.append(f'''      <div id="b{j}" class="br" style="transform-origin: 540px 960px;">
        <video id="bv{j}" class="clip" src="assets/footage/{c}.mp4" data-start="{a}" data-duration="{r(b_vis - a)}" data-media-start="{m}"
               data-track-index="{1 + j % 2}" data-has-audio="false" muted playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#b{j}", {{ opacity: 0, scale: 1.08, filter: "blur(8px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.28, ease: "power2.out" }}, {a});')
    if not chained:
        js.append(f'tl.fromTo("#b{j}", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.22, ease: "power2.in", immediateRender: false }}, {r(b - 0.22)});')

QUIET = 0.10    # Heartwarming is about -18 LUFS: 0.10 puts it near -38 LUFS under a -13.5 LUFS voice
MSTART = r(max(0.0, 63.0 - TOTAL))    # its own soft ending (62-70 s) lands on the end card
pts_ = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.4), "v": 0.45}, {"t": r(TOTAL - 0.8), "v": 0.45}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts_}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/Heartwarming.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="{MSTART}"
             data-volume="1" data-track-index="15" data-audio-group="music" data-fade-in="0.6"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: {CR}; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {CR}; }}
      .pi, .br {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      .pi {{ z-index: 1; }}
      .br {{ z-index: 2; opacity: 0; }}
      .pi video, .br video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid {TL}; }}
      #wm {{ position: absolute; left: 600px; top: 1700px; z-index: 10; font: 700 44px FD, sans-serif; color: rgba(255,255,255,0.6); letter-spacing: 0.2em; }}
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
print("wrote project:", TOTAL, "s,", len(CUES), "sfx on", len(lanes_end), "lanes, music from", MSTART)
print("segs", [(k, SEG[k]["start"], SEG[k]["dur"]) for k in ORDER])
print("broll", BROLL)

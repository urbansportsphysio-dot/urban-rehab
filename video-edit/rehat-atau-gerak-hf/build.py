"""HyperFrames project generator: "Sakit pinggang: kena rehat baring je, atau kena bergerak?"
(Amirul, Urban Sports & Rehab Centre).

Source: four phone clips (Drive folder 1LQhcHYTSRZzC75wt5LJmQ_Fgj9c9W3c9), all 720x1280. The physio (blue scrubs) stands in
the clinic in front of a white wall and posters, framed from the knees up, holding a small mic at his chin. Each clip ends
with him walking to the phone to stop the recording; those tails are cut.

Transcript (faster-whisper large-v3, BM; unsure words marked ?):
- WA0022: "Ok, kalau kita ada sakit pinggang, apa yang kita kena buat? Kena rehat sepanjang hari baring je ataupun boleh, kena
  buat benda lain?"
- WA0023: "Kalau rasa sakit pinggang tu sikit-sikit je, rasa sengal-sengal je, kita boleh baring lah untuk rehat. Tapi jangan
  baring terlalu lama, tak bagus juga untuk kita punya pinggang."
- WA0024: "And then bila dah rasa selesa sikit, kita boleh start buat stretching ataupun berjalan ke, bagi kita punya pinggang
  ni ada movement, supaya kita punya muscle tu tak jadi stiff."
- WA0025: "So kalau anda ada sebarang sakit pinggang dan dia sampai sekarang tak hilang-hilang juga, boleh datang kat kita
  punya(? Whisper: 'beri' / 'pergi') tempat untuk booking appointment dan untuk dapatkan rawatan. Boleh follow juga kita
  punya account(, kawan-kawan?). Kita berada dekat [one unclear word, Whisper: 'tahir' / 'tahi'] Taman Mount Austin, Johor
  Bahru."
  (Whisper invents "Terima kasih kerana menonton" on the silent heads and tails; nothing is said there.)

Edit (story order 22 -> 23 -> 24 -> 25): the "Ok," lead-in, the silent heads/tails, the 0.44 s pause after "berjalan ke" and
the 0.6 s pause before "Boleh follow" are cut. Every piece was checked by transcribing it on its own: all words whole.
Hook: the opening question itself ("kena rehat baring je, atau buat benda lain?"); no line is used twice.

Framing: the MediaPipe head mask (hair + face union over each used piece, head_union.py) stays inside x 287-813, y 180-741.
Everything readable goes in the band below the head, inside the safe zone: cards y 790-1070, captions y 1092-1210.
Below y 840 TikTok's right column starts at x 780, so cards/captions span x 128-772. Punch-ins scale around the head.

Look (new): "Papan Tanda Jalan", Malaysian road signs. The choice "rest or move" is a junction.
- Hook: a green direction sign with a Y junction: BARING SEHARIAN (bed) <- / -> BUAT BENDA LAIN (walker), turn-signal tick.
- Rehat: a blue square "REHAT OK" sign (bed) next to a red prohibition sign "BARING LAMA" that gets its slash on "lama", with
  a double car honk, then "TAK BAGUS!".
- Gerak: "DAH SELESA SIKIT?" and two blue round mandatory signs: STRETCHING, BERJALAN.
- Otot: "PINGGANG + MOVEMENT" with moving lane dashes; a rigid red STIFF bar turns into a loose green wave (TAK STIFF).
- CTA: yellow diamond "SAKIT TAK HILANG?", a green direction sign to URBAN SPORTS & REHAB CENTRE, chips BOOKING APPOINTMENT and
  RAWATAN; then FOLLOW and a blue location sign TAMAN MOUNT AUSTIN, JOHOR BAHRU.
- End card: an asphalt road with lane dashes and a big green sign "REHAT SEKEJAP, LEPAS TU GERAK!", brand, WhatsApp, location.
- Transition at every clip change: the frame drives out left and the next clip drives in from the right over the asphalt
  (motion blur), with a car pass-by whoosh. Jump cuts inside a clip alternate a 1.00 / 1.06 punch-in.
Palette: sign green #00703C, sign blue #0B4EA2, prohibition red #D7262E, warning yellow #FFC72C, asphalt #2B2E33, white.
Fonts (not used before): Fira Sans Condensed (signs, headers), Atkinson Hyperlegible (text and captions).

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
CX = 518            # 0.48 W
CY0 = 790           # card top
CH = 280            # card height
CAPY = 1092         # caption top
CXL, CW = 450, 644  # cards/captions span x 128-772


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
EDIT = [("A", "WA0022", 0.36, 5.34),
        ("B", "WA0023", 3.14, 9.58),
        ("C1", "WA0024", 1.66, 6.30), ("C2", "WA0024", 6.56, 9.80),
        ("D1", "WA0025", 1.86, 8.66), ("D2", "WA0025", 9.22, 12.80)]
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
    sakit=film("A", 0.82), apa=film("A", 1.42), rehat=film("A", 2.52), baring=film("A", 3.48), ataupun=film("A", 3.98), benda=film("A", 4.92),
    sikit=film("B", 4.12), sengal=film("B", 4.88), baring2=film("B", 6.02), rehat2=film("B", 6.56), jangan=film("B", 7.14),
    lama=film("B", 7.96), bagus=film("B", 8.36),
    selesa=film("C1", 2.36), stretch=film("C1", 3.94), jalan=film("C1", 4.94),
    movement=film("C2", 7.48), muscle=film("C2", 8.66), tak=film("C2", 9.08), stiff=film("C2", 9.34),
    sampai=film("D1", 3.64), hilang=film("D1", 4.36), juga=film("D1", 4.76), datang=film("D1", 5.34), booking=film("D1", 6.40), rawatan=film("D1", 8.22),
    follow=film("D2", 9.42), taman=film("D2", 11.48),
)

# captions: one composition per section; chunk start = source time
CAP_RUNS = {
    "a": ("A", "A", [("A", 0.36, "Kalau kita ada <em>sakit pinggang</em>,"), ("A", 1.42, "apa yang kita <em>kena buat</em>?"),
                     ("A", 2.30, "Kena <em>rehat</em> sepanjang hari, <em>baring</em> je"),
                     ("A", 3.98, "ataupun boleh, kena buat <em>benda lain</em>?")]),
    "b": ("B", "B", [("B", 3.14, "Kalau rasa sakit pinggang tu <em>sikit-sikit</em> je,"), ("B", 4.66, "rasa <em>sengal-sengal</em> je,"),
                     ("B", 5.56, "kita boleh <em>baring</em> lah untuk <em>rehat</em>."), ("B", 6.82, "Tapi <em>jangan baring terlalu lama</em>,"),
                     ("B", 8.12, "tak bagus juga untuk kita punya <em>pinggang</em>.")]),
    "c": ("C1", "C2", [("C1", 1.66, "And then bila dah rasa <em>selesa</em> sikit,"), ("C1", 3.10, "kita boleh start buat <em>stretching</em>"),
                       ("C1", 4.26, "ataupun <em>berjalan</em> ke,"), ("C2", 6.56, "bagi kita punya pinggang ni ada <em>movement</em>,"),
                       ("C2", 7.82, "supaya kita punya <em>muscle</em> tu tak jadi <em>stiff</em>.")]),
    "d": ("D1", "D2", [("D1", 1.86, "So kalau anda ada sebarang <em>sakit pinggang</em>"),
                       ("D1", 3.32, "dan dia sampai sekarang <em>tak hilang-hilang</em> juga,"),
                       ("D1", 4.96, "boleh datang kat kita punya tempat"), ("D1", 6.22, "untuk <em>booking appointment</em>"),
                       ("D1", 7.08, "dan untuk dapatkan <em>rawatan</em>."), ("D2", 9.22, "Boleh <em>follow</em> juga kita punya account."),
                       ("D2", 10.38, "Kita berada dekat <em>Taman Mount Austin</em>, Johor Bahru.")]),
}

# ------------------------------------------------------------------ look
GRN, BLU, RED, YEL, ASP = "#00703C", "#0B4EA2", "#D7262E", "#FFC72C", "#2B2E33"
ROOT_CSS = f"--g: {GRN}; --b: {BLU}; --r: {RED}; --y: {YEL}; --a: {ASP};"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("FS", "fira-sans-condensed", (700, 800, 900)), ("AH", "atkinson-hyperlegible", (400, 700))) for w in ws)
BASE_CSS = f"""
    .fs {{ font-family: 'FS', sans-serif; font-weight: 800; letter-spacing: 0.01em; }}
    .ah {{ font-family: 'AH', sans-serif; font-weight: 700; }}
    .cd {{ position: absolute; left: {CXL - CW // 2}px; top: {CY0}px; width: {CW}px; height: {CH}px; border-radius: 16px; overflow: hidden;
          background: {GRN}; border: 4px solid {GRN}; box-shadow: inset 0 0 0 4px #fff, 0 14px 30px rgba(0,0,0,0.45); padding: 18px 24px; opacity: 0; color: #fff; }}
    .cd.bl {{ background: {BLU}; border-color: {BLU}; }}
    .cd.as {{ background: {ASP}; border-color: {ASP}; }}
    .hd {{ font-size: 40px; line-height: 1.05; white-space: nowrap; }}
    .hd b {{ font-weight: 900; color: {YEL}; }}
    .chip {{ display: inline-block; white-space: nowrap; padding: 8px 14px 6px; border-radius: 8px; background: {YEL}; color: #111; font-size: 30px; line-height: 1; }}
    .dia {{ position: relative; display: inline-block; width: 46px; height: 46px; vertical-align: -10px; }}
    .dia:before {{ content: ""; position: absolute; left: 7px; top: 7px; width: 32px; height: 32px; transform: rotate(45deg); background: {YEL};
                  border: 3px solid #111; border-radius: 4px; }}
    .dia i {{ position: absolute; left: 0; right: 0; top: 9px; text-align: center; font-style: normal; font-size: 26px; line-height: 1; color: #111; }}
"""

# pictograms (white strokes on a 100x100 box)
ICON = {
    "bed": '<rect x="10" y="56" width="80" height="12" rx="3" fill="#fff"/><path d="M12 48 L12 82 M88 62 L88 82" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
           '<circle cx="26" cy="44" r="9" fill="#fff"/><rect x="38" y="40" width="44" height="14" rx="6" fill="#fff"/>',
    "walk": '<circle cx="54" cy="14" r="10" fill="#fff"/><path d="M52 30 L46 58 L30 86 M46 58 L62 72 L66 90 M50 36 L34 50 L30 62 M50 36 L64 50 L76 54" '
            'fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
    "stretch": '<circle cx="50" cy="26" r="10" fill="#fff"/><path d="M50 40 L50 66 L36 90 M50 66 L64 90 M50 44 L30 24 L26 8 M50 44 L70 24 L74 8" '
               'fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
    "clock": '<circle cx="50" cy="50" r="22" fill="none" stroke="#fff" stroke-width="6"/><path d="M50 36 L50 50 L60 56" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>',
    "pin": '<path d="M50 10 C32 10 22 24 22 38 C22 58 50 88 50 88 C50 88 78 58 78 38 C78 24 68 10 50 10 Z" fill="#fff"/><circle cx="50" cy="38" r="11" fill="' + BLU + '"/>',
}


def icon(name, size, col=None):
    svg = ICON[name] if col is None else ICON[name].replace("#fff", col)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100">{svg}</svg>'


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} color: #fff; }}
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


def card_in(sel, at):     # a sign swings down on its post
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, rotationX: -80, transformOrigin: "50% 0%" }}, '
            f'{{ opacity: 1, rotationX: 0, duration: 0.34, ease: "back.out(1.8)" }}, {r(max(0.02, at))});')


def row_in(sel, at, x=-18):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, x: {x} }}, {{ opacity: 1, x: 0, duration: 0.2, ease: "power3.out" }}, {r(max(0.02, at))});'


def pop_in(sel, at, s0=0.4):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.6)" }}, {r(max(0.02, at))});'


def lit(sel, at, s0=0.9):     # a ghosted sign (shown dim from the card-in) lights up
    return f'    tl.fromTo("{sel}", {{ opacity: 0.22, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.6)" }}, {r(max(0.02, at))});'


def wobble(sel, at):
    return (f'    tl.to("{sel}", {{ keyframes: [{{ rotation: 4, duration: 0.07 }}, {{ rotation: -3, duration: 0.08 }}, {{ rotation: 1.5, duration: 0.08 }}, '
            f'{{ rotation: 0, duration: 0.08 }}] }}, {r(at)});')


def out(sel, at, d=0.16):
    return f'    tl.to("{sel}", {{ opacity: 0, duration: {d}, ease: "power2.in" }}, {r(at)});'


# ================================================================== 1. HOOK: junction sign BARING SEHARIAN <- / -> BUAT BENDA LAIN
F = 0.0
YJ = "M300 118 L300 96 M300 96 L196 44 M300 96 L404 44"
add("hook", 0, E_["A"], f"""
    #hk {{ text-align: center; }}
    #hk .hd {{ opacity: 0; }}
    #hk .jn {{ position: relative; height: 190px; margin-top: 4px; }}
    #hk svg.y {{ position: absolute; left: 0; top: 0; }}
    #hk svg.y path {{ stroke-dasharray: 420; stroke-dashoffset: 420; }}
    #hk .pl {{ position: absolute; top: 18px; width: 210px; display: flex; flex-direction: column; align-items: center; gap: 2px; font-size: 30px; line-height: 1.02; opacity: 0; }}
    #hk .pl b {{ font-weight: 900; color: {YEL}; }}
    #hk .q {{ position: absolute; left: 246px; top: 124px; width: 108px; font-size: 64px; line-height: 1; color: {YEL}; opacity: 0; }}
""", f"""
    <div class="cd" id="hk"><div class="hd fs" id="h1"><span class="dia"><i class="fs">!</i></span> SAKIT <b>PINGGANG?</b></div>
      <div class="jn"><svg class="y" width="600" height="190" viewBox="0 0 600 190">
          <path id="yj" d="{YJ}" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>
          <path id="ah1" d="M176 70 L190 34 L224 40" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" opacity="0"/>
          <path id="ah2" d="M424 70 L410 34 L376 40" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" opacity="0"/></svg>
        <div class="pl fs" id="pa" style="left: -8px;">{icon("bed", 70)}<span>BARING<br><b>SEHARIAN</b></span></div>
        <div class="pl fs" id="pb" style="left: 396px;">{icon("walk", 70)}<span>BUAT<br><b>BENDA LAIN</b></span></div>
        <div class="q fs" id="q">?</div></div></div>
""", f"""
{card_in("#hk", 0.04)}
{row_in("#h1", T['sakit'] - F - 0.15, 0)}
    tl.to("#yj", {{ strokeDashoffset: 0, duration: 0.5, ease: "power2.out" }}, {r(T['apa'] - F)});
    tl.to("#ah1, #ah2", {{ opacity: 1, duration: 0.1 }}, {r(T['apa'] - F + 0.4)});
{pop_in("#q", T['apa'] - F + 0.45)}
{pop_in("#pa", T['rehat'] - F - 0.1, 0.6)}
{pop_in("#pb", T['ataupun'] - F - 0.05, 0.6)}
{wobble("#hk", T['benda'] - F + 0.1)}
""")

# ================================================================== 2. REHAT OK vs BARING LAMA (prohibition)
F = S["B"]
add("rehat", F, E_["B"], f"""
    #rh .tp {{ display: flex; gap: 10px; justify-content: center; }}
    #rh .tp .chip {{ opacity: 0; }}
    #rh .sg {{ position: absolute; top: 84px; width: 280px; display: flex; flex-direction: column; align-items: center; opacity: 0.22; }}
    #rh .sg .lb {{ margin-top: 8px; font-size: 32px; line-height: 1; white-space: nowrap; }}
    #rh .sq {{ width: 128px; height: 128px; border-radius: 14px; background: {BLU}; border: 5px solid #fff; display: flex; align-items: center; justify-content: center; }}
    #rh .no {{ position: relative; width: 128px; height: 128px; border-radius: 50%; background: #fff; border: 14px solid {RED}; display: flex; align-items: center;
              justify-content: center; }}
    #rh .no .sl {{ position: absolute; left: -6px; right: -6px; top: 50%; height: 14px; margin-top: -7px; background: {RED}; transform: rotate(-45deg) scaleX(0); }}
    #rh .no .ck {{ position: absolute; right: -16px; top: -12px; width: 50px; height: 50px; border-radius: 50%; background: {ASP}; border: 3px solid #fff;
                  display: flex; align-items: center; justify-content: center; }}
    #rh .bad {{ position: absolute; left: 360px; top: 230px; opacity: 0; }}
    #rh .bad span {{ background: {RED}; color: #fff; font-size: 28px; padding: 6px 12px 4px; }}
""", f"""
    <div class="cd bl" id="rh"><div class="tp"><span class="chip fs" id="t1">SIKIT-SIKIT?</span><span class="chip fs" id="t2">SENGAL-SENGAL?</span></div>
      <div class="sg" id="sa" style="left: 10px;"><div class="sq">{icon("bed", 104)}</div><div class="lb fs">REHAT &#10003;</div></div>
      <div class="sg" id="sb" style="left: 306px;"><div class="no">{icon("bed", 84, "#111")}<div class="sl" id="sl"></div>
          <div class="ck">{icon("clock", 46)}</div></div><div class="lb fs" id="lb2">BARING LAMA</div></div>
      <div class="bad fs" id="bd" data-layout-allow-overlap><span class="chip">TAK BAGUS!</span></div></div>
""", f"""
{card_in("#rh", T['sikit'] - F - 0.35)}
{pop_in("#t1", T['sikit'] - F - 0.1, 0.6)}
{pop_in("#t2", T['sengal'] - F - 0.1, 0.6)}
{lit("#sa", T['baring2'] - F - 0.15)}
{lit("#sb", T['jangan'] - F - 0.1)}
    tl.to("#sl", {{ scaleX: 1, duration: 0.18, ease: "power3.out" }}, {r(T['lama'] - F - 0.05)});
{wobble("#sb", T['lama'] - F + 0.12)}
{pop_in("#bd", T['bagus'] - F - 0.1, 1.6)}
{out("#lb2", T['bagus'] - F - 0.1, 0.1)}
""")

# ================================================================== 3. GERAK: DAH SELESA SIKIT? -> STRETCHING / BERJALAN
F = S["C1"]
add("gerak", F, E_["C1"], f"""
    #gk {{ text-align: center; }}
    #gk .hd {{ opacity: 0; }}
    #gk .rw {{ margin-top: 14px; display: flex; justify-content: center; gap: 60px; }}
    #gk .ms {{ display: flex; flex-direction: column; align-items: center; opacity: 0.22; }}
    #gk .ms .c {{ width: 140px; height: 140px; border-radius: 50%; background: {BLU}; border: 5px solid #fff; display: flex; align-items: center; justify-content: center; }}
    #gk .ms .lb {{ margin-top: 8px; font-size: 32px; line-height: 1; }}
""", f"""
    <div class="cd" id="gk"><div class="hd fs" id="g1">DAH <b>SELESA</b> SIKIT? &#10140; GERAK</div>
      <div class="rw"><div class="ms" id="m1"><div class="c">{icon("stretch", 112)}</div><div class="lb fs">STRETCHING</div></div>
        <div class="ms" id="m2"><div class="c">{icon("walk", 112)}</div><div class="lb fs">BERJALAN</div></div></div></div>
""", f"""
{card_in("#gk", T['selesa'] - F - 0.4)}
{row_in("#g1", T['selesa'] - F - 0.25, 0)}
{lit("#m1", T['stretch'] - F - 0.12)}
{lit("#m2", T['jalan'] - F - 0.12)}
    tl.to("#m2 .c svg", {{ x: 6, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {r(T['jalan'] - F + 0.2)});
""")

# ================================================================== 4. OTOT: PINGGANG + MOVEMENT, STIFF -> TAK STIFF
F = S["C2"]
add("otot", F, E_["C2"], f"""
    #ot .hd {{ text-align: center; }}
    #ot .ln {{ position: relative; margin: 14px -24px 0; height: 16px; overflow: hidden; }}
    #ot .ln i {{ position: absolute; left: -80px; top: 4px; width: 800px; height: 8px;
                background: repeating-linear-gradient(90deg, #fff 0 46px, transparent 46px 80px); }}
    #ot .mu {{ position: relative; margin-top: 18px; height: 150px; }}
    #ot .mu .lb {{ position: absolute; left: 0; top: 50px; font-size: 36px; line-height: 1; }}
    #ot .mu svg {{ position: absolute; left: 130px; top: 10px; }}
    #ot .wv {{ stroke-dasharray: 520; stroke-dashoffset: 520; }}
    #ot .tg {{ position: absolute; left: 160px; top: 108px; opacity: 0; }}
    #ot .tg2 {{ position: absolute; left: 330px; top: 108px; opacity: 0; }}
    #ot .tg span {{ background: {RED}; color: #fff; }}
    #ot .tg2 span {{ background: #3FD07A; color: #08321C; }}
""", f"""
    <div class="cd as" id="ot"><div class="hd fs" id="o1">PINGGANG <b>+ MOVEMENT</b></div><div class="ln" data-layout-allow-overflow><i id="dash"></i></div>
      <div class="mu"><div class="lb fs">OTOT</div>
        <svg width="460" height="100" viewBox="0 0 460 100"><rect id="bar" x="10" y="36" width="440" height="28" rx="6" fill="{RED}" opacity="0.22"/>
          <path class="wv" id="wv" d="M10 50 C50 10 80 10 120 50 S190 90 230 50 S300 10 340 50 S410 90 450 50" fill="none" stroke="#3FD07A" stroke-width="14" stroke-linecap="round"/></svg>
        <div class="tg fs" id="tg"><span class="chip">STIFF &#10007;</span></div><div class="tg2 fs" id="tg2"><span class="chip">TAK STIFF &#10003;</span></div></div></div>
""", f"""
{card_in("#ot", T['movement'] - F - 0.7)}
    tl.fromTo("#dash", {{ x: 0 }}, {{ x: -160, duration: {r(E_['C2'] - F)}, ease: "none" }}, 0);
{row_in("#o1", T['movement'] - F - 0.6, 0)}
    tl.to("#bar", {{ opacity: 1, duration: 0.12 }}, {r(T['muscle'] - F - 0.1)});
{pop_in("#tg", T['muscle'] - F, 0.6)}
    tl.to("#bar", {{ opacity: 0, scaleY: 0.3, transformOrigin: "50% 50%", duration: 0.16 }}, {r(T['tak'] - F)});
    tl.to("#tg", {{ opacity: 0, duration: 0.1 }}, {r(T['tak'] - F)});
    tl.to("#wv", {{ strokeDashoffset: 0, duration: 0.4, ease: "power2.out" }}, {r(T['tak'] - F + 0.05)});
{pop_in("#tg2", T['stiff'] - F, 0.6)}
""")

# ================================================================== 5. CTA: SAKIT TAK HILANG? -> sign to URBAN -> BOOKING / RAWATAN
F = S["D1"]
add("cta", F, E_["D1"], f"""
    #ct {{ text-align: center; }}
    #ct .hd {{ opacity: 0; }}
    #ct .ds {{ margin: 18px auto 0; display: inline-flex; align-items: center; gap: 14px; padding: 8px 14px 8px 10px; border-radius: 12px; background: #fff;
              color: {GRN}; opacity: 0; }}
    #ct .ds img {{ width: 64px; height: 64px; }}
    #ct .ds .t {{ text-align: left; font-size: 30px; line-height: 1.04; }}
    #ct .ds .ar {{ font-size: 48px; line-height: 1; color: {GRN}; }}
    #ct .ck {{ margin-top: 18px; display: flex; justify-content: center; gap: 14px; }}
    #ct .ck span {{ opacity: 0; }}
    #ct .bd {{ position: relative; height: 170px; }}
    #ct .bd .ds, #ct .bd .ck {{ position: relative; }}
    #ct .cn {{ position: absolute; left: 0; right: 0; top: 22px; font-size: 40px; line-height: 1; color: #fff; opacity: 0; }}
    #ct .cn .od {{ display: inline-block; min-width: 150px; margin: 0 10px; padding: 10px 14px 6px; border-radius: 10px; background: #111; color: {YEL};
                  font-size: 72px; font-weight: 900; letter-spacing: 0.04em; vertical-align: -14px; }}
    #ct .cn small {{ display: block; margin-top: 18px; font-size: 30px; color: #CFE8D8; }}
""", f"""
    <div class="cd" id="ct"><div class="hd fs" id="c1"><span class="dia"><i class="fs">!</i></span> SAKIT <b>TAK HILANG?</b></div>
      <div class="bd"><div class="cn fs" id="cn">HARI KE <span class="od" id="od">1</span><small>MASIH SAKIT...</small></div>
      <div class="ds fs" id="ds"><img src="assets/logo_urban.png" alt=""><div class="t">URBAN SPORTS<br>&amp; REHAB CENTRE</div><div class="ar">&#10140;</div></div>
      <div class="ck"><span class="chip fs" id="k1">BOOKING APPOINTMENT</span><span class="chip fs" id="k2">RAWATAN</span></div></div></div>
""", f"""
{card_in("#ct", 0.04)}
{row_in("#c1", 0.2, 0)}
{row_in("#cn", 0.35, 0)}
    const dc = {{ v: 1 }};
    tl.to(dc, {{ v: 30, duration: {r(T['juga'] - T['sampai'])}, ease: "power2.in", onUpdate: () => {{ const n = Math.round(dc.v); document.getElementById("od").textContent = n >= 30 ? "30+" : String(n); }} }}, {r(T['sampai'] - F)});
{wobble("#cn .od", T['juga'] - F)}
{out("#cn", T['datang'] - F - 0.25, 0.14)}
    tl.fromTo("#ds", {{ opacity: 0, x: 60 }}, {{ opacity: 1, x: 0, duration: 0.28, ease: "back.out(2)" }}, {r(T['datang'] - F - 0.1)});
    tl.to("#ds .ar", {{ x: 8, duration: 0.25, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {r(T['datang'] - F + 0.3)});
{pop_in("#k1", T['booking'] - F - 0.1)}
{pop_in("#k2", T['rawatan'] - F - 0.1)}
""")

# ================================================================== 6. FOLLOW + location sign
F = S["D2"]
add("sosial", F, E_["D2"], f"""
    #so {{ text-align: center; }}
    #so .fb {{ display: inline-block; white-space: nowrap; padding: 14px 40px 12px; border-radius: 12px; background: {RED}; color: #fff; font-size: 40px; line-height: 1; opacity: 0; }}
    #so .lc {{ margin: 22px auto 0; display: inline-flex; align-items: center; gap: 12px; padding: 10px 22px 10px 10px; border-radius: 12px; border: 4px solid #fff;
              text-align: left; opacity: 0; }}
    #so .lc .t {{ font-size: 36px; line-height: 1.04; }}
    #so .lc .t small {{ display: block; font-size: 28px; color: {YEL}; }}
""", f"""
    <div class="cd bl" id="so"><div class="fb fs" id="fb">+ FOLLOW</div>
      <div class="lc fs" id="lc">{icon("pin", 84)}<div class="t">TAMAN MOUNT AUSTIN<small>JOHOR BAHRU</small></div></div></div>
""", f"""
{card_in("#so", 0.04)}
{pop_in("#fb", T['follow'] - F - 0.15, 0.6)}
    tl.to("#fb", {{ scale: 0.9, duration: 0.08, yoyo: true, repeat: 1 }}, {r(T['follow'] - F + 0.35)});
    tl.to("#fb", {{ backgroundColor: "#1E9E55", duration: 0.1 }}, {r(T['follow'] - F + 0.43)});
    tl.fromTo("#lc", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "back.out(2)" }}, {r(T['taman'] - F - 0.5)});
""")

# ================================================================== 7. CAPTIONS (band y 1092-1210)
# The speech is fast, so the last line of each run would leave at the cut before it can be read (0.375 s + 0.225 s a word).
# It starts up to 0.2 s early and, if still short, holds past the cut; the next run's first line waits for it.
def floor_(txt):
    import re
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
        body.append(f'    <div class="cpn ah" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 12, clipPath: "inset(0 0 100% 0)" }}, {{ y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps_{name}", a0, a1, f"""
    .cpn {{ position: absolute; left: {CXL - CW // 2}px; top: {CAPY}px; width: {CW}px; text-align: center; opacity: 0; }}
    .cpn span {{ display: inline-block; max-width: {CW}px; padding: 8px 20px 10px; border-radius: 10px; background: rgba(20,22,26,0.9);
                 border-bottom: 6px solid {YEL}; font-size: 42px; line-height: 1.14; color: #fff; }}
    .cpn em {{ font-style: normal; color: {YEL}; }}
""", "\n".join(body), "\n".join(js), z=8)

# ================================================================== 8. END CARD
add("endcard", BODY, TOTAL, f"""
    #bg {{ position: absolute; inset: 0; background: {ASP}; }}
    #ln {{ position: absolute; left: 0; top: 1060px; width: 2200px; height: 14px; background: repeating-linear-gradient(90deg, #fff 0 90px, transparent 90px 160px); }}
    #ln2 {{ position: absolute; left: 0; top: 1320px; width: {W}px; height: 10px; background: {YEL}; }}
    #sg {{ position: absolute; left: {CX - 360}px; top: 300px; width: 720px; padding: 26px 20px 24px; border-radius: 20px; background: {GRN}; border: 5px solid {GRN};
          box-shadow: inset 0 0 0 6px #fff, 0 18px 40px rgba(0,0,0,0.5); text-align: center; opacity: 0; }}
    #sg .a {{ font-size: 52px; line-height: 1.02; color: #fff; }}
    #sg .b {{ margin-top: 6px; font-size: 76px; line-height: 1; color: {YEL}; font-weight: 900; }}
    .ec {{ position: absolute; left: {CX - 300}px; width: 600px; text-align: center; color: #fff; }}
    #e3 {{ top: 586px; opacity: 0; }}
    #e3 span {{ display: inline-flex; align-items: center; gap: 16px; padding: 12px 28px 10px 14px; border-radius: 14px; background: #fff; color: {GRN}; font-size: 34px;
                line-height: 1.06; text-align: left; }}
    #e3 img {{ width: 76px; height: 76px; }}
    #e4 {{ top: 724px; opacity: 0; }}
    #e4 span {{ display: inline-block; padding: 16px 30px 12px; border-radius: 14px; background: {YEL}; color: #111; font-size: 38px; line-height: 1; white-space: nowrap; }}
    #e5 {{ top: 830px; font-size: 32px; line-height: 1.25; color: #D8DCE2; opacity: 0; }}
""", f"""
    <div id="bg"></div><div id="ln" data-layout-allow-overflow></div><div id="ln2"></div>
    <div id="sg" class="fs"><div class="a">REHAT SEKEJAP,</div><div class="b">LEPAS TU GERAK! &#10140;</div></div>
    <div class="ec fs" id="e3"><span><img src="assets/logo_urban.png" alt="">URBAN SPORTS<br>&amp; REHAB CENTRE</span></div>
    <div class="ec fs" id="e4"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec ah" id="e5">Taman Mount Austin, Johor Bahru<br>link di bio</div>
""", f"""
    tl.fromTo("#bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0);
    tl.fromTo("#ln", {{ x: 0 }}, {{ x: -640, duration: {END}, ease: "none" }}, 0);
    tl.fromTo("#sg", {{ opacity: 0, rotationX: -80, transformOrigin: "50% 0%" }}, {{ opacity: 1, rotationX: 0, duration: 0.4, ease: "back.out(1.8)" }}, 0.15);
    tl.fromTo("#e3", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)" }}, 0.55);
    tl.fromTo("#e4", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 0.7);
    tl.fromTo("#e5", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.85);
    tl.to("#e4 span", {{ scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 2.2);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), few and quiet
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("pop", T["sakit"] - 0.1, 0.07), ("signal", T["apa"], 0.10), ("pop", T["rehat"] - 0.05, 0.06), ("pop", T["benda"] - 0.1, 0.06),
        ("tick", T["sikit"], 0.08), ("tick", T["sengal"], 0.08), ("pop", T["baring2"] - 0.1, 0.06), ("honk2", T["lama"] - 0.02, 0.06),
        ("pop", T["stretch"] - 0.1, 0.07), ("pop", T["jalan"] - 0.1, 0.07),
        ("swipe", T["muscle"], 0.06), ("ping", T["stiff"], 0.06),
        ("horn", T["datang"], 0.05), ("pop", T["booking"] - 0.05, 0.07), ("pop", T["rawatan"] - 0.05, 0.07),
        ("click", T["follow"] + 0.35, 0.08), ("swipe", T["taman"] - 0.5, 0.06)]
CUES += [("carby", S[k], 0.10) for k in TRANS]
CUES += [("whoosh_a", BODY, 0.12), ("ping", BODY + 0.6, 0.06)]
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
OX, OY = 545, 450      # punch-in origin: head centre
SL = 0.2               # drive out / in
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    n_in_clip = sum(1 for kk in ORDER[:i] if SEG[kk]["clip"] == s["clip"])
    zoom = 1.06 if n_in_clip % 2 else 1.0
    vids.append(f'''      <div id="w{i}" class="vw"><div id="p{i}" class="pi" style="transform-origin: {OX}px {OY}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div></div>''')
    js.append(f'tl.fromTo("#p{i}", {{ scale: {zoom} }}, {{ scale: {r(zoom + 0.02)}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if k in TRANS:     # drive in from the right
        js.append(f'tl.fromTo("#w{i}", {{ x: {W}, filter: "blur(8px)" }}, {{ x: 0, filter: "blur(0px)", duration: {SL}, ease: "power3.out" }}, {s["start"]});')
    if i < len(ORDER) - 1 and ORDER[i + 1] in TRANS:   # drive out to the left
        js.append(f'tl.to("#w{i}", {{ x: -{W}, filter: "blur(8px)", duration: {SL}, ease: "power3.in" }}, {r(s["start"] + s["dur"] - SL)});')
    if i == len(ORDER) - 1:
        js.append(f'tl.to("#w{i}", {{ filter: "brightness(0.25)", duration: 0.25, ease: "power2.in" }}, {r(s["start"] + s["dur"] - 0.25)});')

QUIET = 0.09   # Carefree is about -20 LUFS: 0.09 puts it near -41 LUFS under a -13 LUFS voice
pts_ = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.3), "v": 1.0}, {"t": r(TOTAL - 0.9), "v": 1.0}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts_}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/carefree.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: {ASP}; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden;
              background: linear-gradient(transparent 0 940px, #fff 940px 954px, transparent 954px) 0 0 / 160px 100% repeat-x, {ASP}; }}
      .vw, .pi {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      .vw {{ z-index: 1; }}
      .pi video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 12px; background: #fff; border: 3px solid {GRN}; }}
      #wm {{ position: absolute; left: 600px; top: 1700px; z-index: 10; font: 900 44px FS, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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

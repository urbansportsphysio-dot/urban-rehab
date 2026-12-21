"""HyperFrames project generator: "Lutut tiba-tiba terlock? Apa nak buat?" (Amirul, Urban Sports & Rehab Centre).

Source: Drive folder 1BmSX6f6crEd7QSD2zK1i_Zz3Ss-MHGPq ("Lutut lock"), four phone clips WA0076/78/79/81 (720x1280 with -90
rotation, 30 fps). The physio (blue scrubs) stands outside the clinic, full body, holding a small mic at his chin. The phone
audio is gated: silences read about -90 dB.

Transcript (faster-whisper large-v3, BM, each piece transcribed on its own; unsure words marked ?):
- WA0076: "Kalau tiba-tiba anda bersukan ke, tiba-tiba anda jatuh. | Kalau tiba-tiba anda main bola ke ataupun tiba-tiba turun
  tangga, anda punya lutut ni terlock sendiri. So apa yang anda kena buat?"
- WA0081: "So kalau tiba-tiba jadi macam ni, tolong jangan paksa (anda punya?) lutut(? Whisper: 'penduduk') tu untuk bagi tegak
  balik."
- WA0078: "Kalau jadi macam ni, jangan- [false start] | Kalau jadi macam ni, terus pergi periksa dengan fisioterapi segera.
  So, kita boleh assess(? Whisper: 'excite dia' / 'asal daripada Malaysia') tengok ada punya bengkak, sakit. | Lepas tu kita
  boleh bantu untuk dapatkan rawatan."
- WA0079: "So kalau ada masalah ni, boleh tekan link dekat bio untuk dapatkan rawatan. Boleh follow juga, kita (punya
  account? Whisper: 'perkenalkan') untuk ada banyak video(?) yang lebih menarik."

Edit (story order 76 -> 81 -> 78 -> 79, 20.4 s + end card):
- Cut: WA0076's first sentence ("bersukan ke, tiba-tiba jatuh"): the next sentence repeats its "kalau tiba-tiba anda ..."
  frame and carries the hook ("lutut ni terlock sendiri"). The 0.6 s pause around it goes too.
- Cut: WA0078's false start "Kalau jadi macam ni, jangan-" and the retake's own "Kalau jadi macam ni," (WA0081 just said
  "kalau tiba-tiba jadi macam ni"). WA0078 starts on "Terus pergi periksa". A 0.4 s pause before "Lepas tu" is cut.
- The silent heads and tails of every clip are cut. All pieces were transcribed on their own: every word whole.

Framing: the head mask union (head_union.py, selfie_multiclass hair + face) is x 304-750, y 413-869 over all clips.
Everything readable sits outside it, inside the TikTok safe zone:
- topic pill + logo at the top (y 236-302);
- cards y 905-1175 and captions y 1196-1330, both in the band under the head.
Below y 840 TikTok's right column starts at x 780, so cards and captions span x 128-772. Punch-ins are at most 1.08 around
(545, 640), so the head stays above y 890.

Look (new): "Mangga Kunci" (padlock). The knee "locks"; the physio holds the key.
- Topic pill: brass padlock + "LUTUT TERLOCK?" for the whole body.
- Hook: chips MAIN BOLA / TURUN TANGGA, a brass padlock snaps shut on "terlock" (bolt latch + shake), red TERLOCK! stamp,
  then "APA NAK BUAT?".
- Jangan paksa: bent-leg diagram with a padlock on the knee; "JANGAN PAKSA!" on the words; on "tegak balik" the shin
  tries to straighten, jams, and a red X stamps over the arrow.
- Fisio: a key slides in, "PERIKSA DENGAN FISIO", stopwatch chip "SEGERA".
- Assess: magnifier + checklist BENGKAK? / SAKIT? ticking on the words.
- Rawatan: the padlock unlocks and turns green, "RAWATAN".
- CTA: "TEKAN LINK DI BIO" button pressed on "tekan", "+ FOLLOW" -> "FOLLOWING", chip "LAGI BANYAK VIDEO".
- End card: steel plate, open padlock, "LUTUT TERLOCK? JANGAN PAKSA. JUMPA FISIO.", brand, WhatsApp, location.
- Transition at every clip change: a combination-dial turn: the frame spins out 9 degrees with blur and the next spins in
  from -9 degrees (scaled to cover the corners), with a latch click. The jump cut inside WA0078 alternates a punch-in.
Palette: steel #1B2430 / #2E3A4A, brass #F2B632, red #E5484D, green #2BC46B, white. Fonts (new): Gabarito (headers),
Schibsted Grotesk (captions and text).

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
CX = 518            # 0.48 W
CY0 = 905           # card top
CH = 270            # card height
CAPY = 1196         # caption top
CXL, CW = 450, 644  # cards/captions span x 128-772


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
EDIT = [("B", "WA0076", 4.08, 9.02),
        ("C", "WA0081", 1.08, 5.07),
        ("E", "WA0078", 2.92, 7.44), ("F", "WA0078", 7.84, 9.50),
        ("G", "WA0079", 0.50, 5.76)]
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


# word onsets (source time -> film time), from words.json
T = dict(
    bola=film("B", 4.58), tangga=film("B", 5.86), lutut=film("B", 6.58), terlock=film("B", 6.98), apa=film("B", 8.08),
    jadi=film("C", 1.70), tolong=film("C", 2.40), jangan=film("C", 2.90), paksa=film("C", 3.00), tegak=film("C", 4.54),
    periksa=film("E", 3.20), fisio=film("E", 3.72), segera=film("E", 4.38), assess=film("E", 5.16), bengkak=film("E", 6.44),
    sakit=film("E", 6.90),
    bantu=film("F", 8.18), rawatan=film("F", 9.04),
    masalah=film("G", 0.81), tekan=film("G", 1.39), bio=film("G", 1.91), rawatan2=film("G", 2.55), follow=film("G", 3.15),
    banyak=film("G", 4.51), menarik=film("G", 5.33),
)

# captions: one composition per section; chunk start = source time
CAP_RUNS = {
    "b": ("B", "B", [("B", 4.08, "Kalau tiba-tiba anda <em>main bola</em> ke,"), ("B", 5.24, "ataupun tiba-tiba <em>turun tangga</em>,"),
                     ("B", 6.28, "anda punya <em>lutut</em> ni <em>terlock</em> sendiri."), ("B", 7.78, "So, apa yang anda <em>kena buat</em>?")]),
    "c": ("C", "C", [("C", 1.08, "So kalau tiba-tiba jadi macam ni,"), ("C", 2.36, "tolong <em>jangan paksa</em>"),
                     ("C", 3.58, "lutut tu untuk bagi <em>tegak balik</em>.")]),
    "e": ("E", "F", [("E", 2.92, "Terus pergi <em>periksa</em>"), ("E", 3.58, "dengan <em>fisioterapi</em> segera."),
                     ("E", 4.76, "So, kita boleh <em>assess</em>,"), ("E", 5.64, "tengok ada <em>bengkak</em>, <em>sakit</em>."),
                     ("F", 7.84, "Lepas tu kita boleh bantu"), ("F", 8.54, "untuk dapatkan <em>rawatan</em>.")]),
    "g": ("G", "G", [("G", 0.50, "So kalau ada masalah ni,"), ("G", 1.23, "boleh <em>tekan link</em> dekat bio"),
                     ("G", 2.09, "untuk dapatkan <em>rawatan</em>."), ("G", 2.89, "Boleh <em>follow</em> juga,"),
                     ("G", 3.75, "untuk ada banyak video yang lebih menarik.")]),
}

# ------------------------------------------------------------------ look
ST, ST2, BR, RED, GRN = "#1B2430", "#2E3A4A", "#F2B632", "#E5484D", "#2BC46B"
ROOT_CSS = f"--st: {ST}; --br: {BR}; --r: {RED}; --g: {GRN};"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("GB", "gabarito", (800, 900)), ("SG", "schibsted-grotesk", (700, 800))) for w in ws)
BASE_CSS = f"""
    .gb {{ font-family: 'GB', sans-serif; font-weight: 900; letter-spacing: 0.01em; }}
    .sg {{ font-family: 'SG', sans-serif; font-weight: 800; }}
    .cd {{ position: absolute; left: {CXL - CW // 2}px; top: {CY0}px; width: {CW}px; height: {CH}px; border-radius: 18px; overflow: hidden;
          background: linear-gradient(160deg, {ST2} 0%, {ST} 70%); border: 4px solid {BR};
          box-shadow: inset 0 0 0 3px rgba(255,255,255,0.08), 0 16px 34px rgba(0,0,0,0.5); padding: 18px 24px; opacity: 0; color: #fff; }}
    .cd:before, .cd:after {{ content: ""; position: absolute; top: 10px; width: 12px; height: 12px; border-radius: 50%;
          background: radial-gradient(circle at 35% 35%, #FFE39A, {BR} 60%, #8A6410); }}
    .cd:before {{ left: 10px; }} .cd:after {{ right: 10px; }}
    .cd.rd {{ border-color: {RED}; }}
    .cd.gn {{ border-color: {GRN}; }}
    .hd {{ font-size: 44px; line-height: 1.02; white-space: nowrap; }}
    .hd b {{ font-weight: 900; color: {BR}; }}
    .chip {{ display: inline-flex; align-items: center; gap: 8px; white-space: nowrap; padding: 9px 16px 7px; border-radius: 10px; background: {BR};
            color: {ST}; font-size: 30px; line-height: 1; }}
    .chip.rd {{ background: {RED}; color: #fff; }}
    .chip.gn {{ background: {GRN}; color: #08321C; }}
    .chip.wt {{ background: #fff; color: {ST}; }}
"""

# pictograms (100x100 box)
LOCK = ('<path class="sh" d="M31 48 V32 A19 19 0 0 1 69 32 V48" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
        '<rect class="bd" x="16" y="44" width="68" height="50" rx="9" fill="{c}"/>'
        '<circle cx="50" cy="64" r="7" fill="' + ST + '"/><rect x="46.5" y="66" width="7" height="15" rx="3" fill="' + ST + '"/>')
ICON = {
    "ball": '<circle cx="50" cy="50" r="38" fill="#fff" stroke="' + ST + '" stroke-width="6"/>'
            '<path d="M50 30 L68 43 L61 64 L39 64 L32 43 Z" fill="' + ST + '"/>'
            '<path d="M50 30 L50 12 M68 43 L85 37 M61 64 L72 80 M39 64 L28 80 M32 43 L15 37" stroke="' + ST + '" stroke-width="5"/>',
    "stairs": '<path d="M10 88 L10 70 L32 70 L32 50 L54 50 L54 30 L76 30 L76 10 L92 10 L92 88 Z" fill="' + ST + '"/>',
    "key": '<circle cx="28" cy="50" r="18" fill="none" stroke="{c}" stroke-width="10"/><path d="M44 50 L90 50 M78 50 L78 66 M88 50 L88 62" '
           'fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round"/>',
    "watch": '<circle cx="50" cy="56" r="32" fill="none" stroke="{c}" stroke-width="8"/><path d="M50 56 L50 36 M50 56 L64 64" stroke="{c}" '
             'stroke-width="7" stroke-linecap="round"/><rect x="42" y="8" width="16" height="10" rx="3" fill="{c}"/>',
    "mag": '<circle cx="42" cy="42" r="26" fill="none" stroke="{c}" stroke-width="9"/><path d="M61 61 L88 88" stroke="{c}" stroke-width="12" stroke-linecap="round"/>',
    "tap": '<path d="M42 88 L42 40 A7 7 0 0 1 56 40 L56 62 L72 64 A10 10 0 0 1 80 74 L78 88 Z" fill="{c}"/>'
           '<path d="M30 30 A20 20 0 0 1 68 30" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>',
}


def icon(name, size, col="#fff", cls=""):
    svg = (LOCK if name == "lock" else ICON[name]).replace("{c}", col)
    return f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 100 100" overflow="visible">{svg}</svg>'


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


def card_in(sel, at):     # a steel plate slides up and settles
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, y: 46, scale: 0.94 }}, '
            f'{{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(1.9)" }}, {r(max(0.02, at))});')


def row_in(sel, at, x=-18):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, x: {x} }}, {{ opacity: 1, x: 0, duration: 0.2, ease: "power3.out" }}, {r(max(0.02, at))});'


def pop_in(sel, at, s0=0.4):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.6)" }}, {r(max(0.02, at))});'


def stamp(sel, at, rot=-6):
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, scale: 2.2, rotation: {rot - 10} }}, '
            f'{{ opacity: 1, scale: 1, rotation: {rot}, duration: 0.2, ease: "power4.in" }}, {r(max(0.02, at))});')


def shake(sel, at):
    return (f'    tl.to("{sel}", {{ keyframes: [{{ x: -8, duration: 0.04 }}, {{ x: 7, duration: 0.05 }}, {{ x: -4, duration: 0.05 }}, '
            f'{{ x: 0, duration: 0.05 }}] }}, {r(at)});')


def out(sel, at, d=0.16):
    return f'    tl.to("{sel}", {{ opacity: 0, duration: {d}, ease: "power2.in" }}, {r(at)});'


# ================================================================== 1. HOOK: MAIN BOLA / TURUN TANGGA -> padlock snaps shut, TERLOCK!
F = 0.0
add("hook", 0, T["jadi"] - 0.2, f"""
    #hk .rw1 {{ display: flex; justify-content: center; gap: 16px; height: 56px; }}
    #hk .rw1 .chip {{ opacity: 0; }}
    #hk .rw1 .chip svg {{ margin: -6px 0; }}
    #hk .q {{ position: absolute; left: 0; right: 0; top: 18px; text-align: center; font-size: 48px; line-height: 1; color: {BR}; opacity: 0; }}
    #hk .rw2 {{ position: relative; margin-top: 22px; height: 150px; }}
    #hk .pl {{ position: absolute; left: 30px; top: -4px; }}
    #hk .t1 {{ position: absolute; left: 196px; top: 6px; font-size: 42px; line-height: 1; white-space: nowrap; opacity: 0; }}
    #hk .t2 {{ position: absolute; left: 190px; top: 58px; opacity: 0; white-space: nowrap; }}
    #hk .t2 span {{ display: inline-block; padding: 10px 18px 6px; border: 5px solid {RED}; border-radius: 10px; color: {RED}; font-size: 64px; line-height: 1;
                   background: rgba(229,72,77,0.12); }}
""", f"""
    <div class="cd" id="hk"><div class="rw1" id="r1"><span class="chip wt gb" id="k1">{icon("ball", 40)} MAIN BOLA</span>
        <span class="chip wt gb" id="k2">{icon("stairs", 40)} TURUN TANGGA</span></div>
      <div class="q gb" id="q">SO, APA NAK BUAT?</div>
      <div class="rw2"><div class="pl" id="pl">{icon("lock", 150, BR)}</div>
        <div class="t1 gb" id="t1">LUTUT TIBA-TIBA</div><div class="t2 gb" id="t2"><span>TERLOCK!</span></div></div></div>
""", f"""
    tl.set("#pl .sh", {{ y: -14 }}, 0);
{card_in("#hk", 0.04)}
{pop_in("#k1", T['bola'] - F - 0.12, 0.6)}
{pop_in("#k2", T['tangga'] - F - 0.12, 0.6)}
{row_in("#t1", T['lutut'] - F - 0.15, 0)}
    tl.to("#pl .sh", {{ y: 0, duration: 0.1, ease: "power4.in" }}, {r(T['terlock'] - F)});
{shake("#pl", T['terlock'] - F + 0.1)}
{stamp("#t2", T['terlock'] - F + 0.04)}
{out("#r1", T['apa'] - F - 0.25, 0.12)}
    tl.fromTo("#q", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(2)" }}, {r(T['apa'] - F - 0.1)});
    tl.to("#q", {{ scale: 1.08, duration: 0.18, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {r(T['apa'] - F + 0.5)});
{out("#hk", T['jadi'] - F - 0.36, 0.14)}
""")

# ================================================================== 2. JANGAN PAKSA: bent leg with a padlock on the knee, X on the straighten arrow
F = S["C"]
add("paksa", F, E_["C"], f"""
    #pk .hd {{ text-align: center; opacity: 0; }}
    #pk .hd b {{ color: {RED}; }}
    #pk .lg {{ position: absolute; left: 24px; top: 82px; }}
    #pk .shin {{ transform-origin: 150px 70px; }}
    #pk .ar {{ stroke-dasharray: 200; stroke-dashoffset: 200; }}
    #pk .x {{ position: absolute; left: 250px; top: 64px; font-size: 150px; line-height: 1; color: {RED}; opacity: 0; text-shadow: 0 4px 0 rgba(0,0,0,0.4); }}
""", f"""
    <div class="cd rd" id="pk"><div class="hd gb" id="p1">TOLONG <b>JANGAN PAKSA!</b></div>
      <svg class="lg" width="340" height="170" viewBox="0 0 340 170" overflow="visible">
        <path d="M14 46 L150 70" stroke="#fff" stroke-width="26" stroke-linecap="round"/>
        <g class="shin" id="shin"><path d="M150 70 L112 160" stroke="#fff" stroke-width="22" stroke-linecap="round"/></g>
        <path d="M160 80 L300 100" stroke="#fff" stroke-width="6" stroke-dasharray="10 12" opacity="0.45"/>
        <path class="ar" id="ar" d="M128 156 Q250 168 292 112" fill="none" stroke="{BR}" stroke-width="9" stroke-linecap="round"/>
        <path id="ah" d="M268 106 L294 108 L290 134" fill="none" stroke="{BR}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" opacity="0"/>
        <g transform="translate(122 34) scale(0.56)">{LOCK.replace("{c}", BR)}</g>
      </svg>
      <div class="x gb" id="x">&#10005;</div></div>
""", f"""
{card_in("#pk", T['jadi'] - F - 0.2)}
{row_in("#p1", T['tolong'] - F - 0.1, 0)}
{shake("#p1", T['paksa'] - F + 0.2)}
    tl.to("#ar", {{ strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }}, {r(T['tegak'] - F - 0.45)});
    tl.to("#ah", {{ opacity: 1, duration: 0.08 }}, {r(T['tegak'] - F - 0.12)});
    tl.to("#shin", {{ rotation: -16, duration: 0.18, ease: "power2.out" }}, {r(T['tegak'] - F - 0.1)});
    tl.to("#shin", {{ rotation: 0, duration: 0.14, ease: "power3.in" }}, {r(T['tegak'] - F + 0.1)});
{stamp("#x", T['tegak'] - F + 0.18, 0)}
""")

# ================================================================== 3. FISIO: key slides in, PERIKSA DENGAN FISIO, SEGERA
F = S["E"]
add("fisio", F, T["assess"] - 0.35, f"""
    #fs {{ text-align: center; }}
    #fs .ky {{ position: absolute; left: 34px; top: 30px; opacity: 0; }}
    #fs .hd {{ position: absolute; left: 210px; top: 40px; text-align: left; font-size: 46px; line-height: 1.02; opacity: 0; }}
    #fs .hd small {{ display: block; font-size: 32px; color: #C9D3E0; font-weight: 800; }}
    #fs .sw {{ position: absolute; left: 0; right: 0; top: 168px; opacity: 0; }}
    #fs .sw .chip {{ font-size: 40px; padding: 10px 22px 8px; }}
""", f"""
    <div class="cd gn" id="fs"><div class="ky" id="ky">{icon("key", 150, BR)}</div>
      <div class="hd gb" id="f1"><small>TERUS PERIKSA</small>DENGAN <b>FISIO</b></div>
      <div class="sw gb" id="sw"><span class="chip rd">{icon("watch", 40)} SEGERA!</span></div></div>
""", f"""
{card_in("#fs", 0.04)}
    tl.fromTo("#ky", {{ opacity: 0, x: -60, rotation: -30 }}, {{ opacity: 1, x: 0, rotation: 0, duration: 0.3, ease: "back.out(2)" }}, {r(T['periksa'] - F - 0.15)});
{row_in("#f1", T['periksa'] - F - 0.05, 18)}
    tl.to("#f1 b", {{ color: "{GRN}", duration: 0.12 }}, {r(T['fisio'] - F)});
{pop_in("#sw", T['segera'] - F - 0.1, 0.5)}
    tl.to("#sw .chip svg", {{ rotation: 20, duration: 0.08, yoyo: true, repeat: 5 }}, {r(T['segera'] - F + 0.2)});
""")

# ================================================================== 4. ASSESS: magnifier + checklist BENGKAK? / SAKIT?
F = T["assess"] - 0.35
add("assess", F, E_["E"], f"""
    #as .mg {{ position: absolute; left: 28px; top: 54px; }}
    #as .hd {{ position: absolute; left: 196px; top: 26px; font-size: 40px; opacity: 0; }}
    #as .ls {{ position: absolute; left: 196px; top: 88px; }}
    #as .it {{ display: flex; align-items: center; gap: 14px; height: 66px; font-size: 42px; opacity: 0.25; }}
    #as .bx {{ width: 48px; height: 48px; border-radius: 10px; border: 4px solid #fff; display: flex; align-items: center; justify-content: center;
              font-size: 38px; line-height: 1; color: {ST}; }}
    #as .bx i {{ font-style: normal; opacity: 0; }}
""", f"""
    <div class="cd" id="as"><div class="mg" id="mg">{icon("mag", 136, BR)}</div>
      <div class="hd gb" id="a1">KITA <b>ASSESS</b> DULU</div>
      <div class="ls"><div class="it gb" id="i1"><span class="bx" id="b1"><i>&#10003;</i></span>BENGKAK?</div>
        <div class="it gb" id="i2"><span class="bx" id="b2"><i>&#10003;</i></span>SAKIT?</div></div></div>
""", f"""
{card_in("#as", 0.04)}
{row_in("#a1", 0.12, 18)}
    tl.to("#mg", {{ x: 20, y: -10, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut" }}, 0.3);
    tl.to("#i1", {{ opacity: 1, duration: 0.12 }}, {r(T['bengkak'] - F - 0.1)});
    tl.to("#b1", {{ backgroundColor: "{BR}", borderColor: "{BR}", duration: 0.1 }}, {r(T['bengkak'] - F + 0.05)});
{pop_in("#b1 i", T['bengkak'] - F + 0.05, 0.3)}
    tl.to("#i2", {{ opacity: 1, duration: 0.12 }}, {r(T['sakit'] - F - 0.1)});
    tl.to("#b2", {{ backgroundColor: "{BR}", borderColor: "{BR}", duration: 0.1 }}, {r(T['sakit'] - F + 0.05)});
{pop_in("#b2 i", T['sakit'] - F + 0.05, 0.3)}
""")

# ================================================================== 5. RAWATAN: padlock unlocks, turns green
F = S["F"]
add("unlock", F, E_["F"], f"""
    #ul .pl {{ position: absolute; left: 40px; top: 46px; }}
    #ul .hd {{ position: absolute; left: 230px; top: 50px; font-size: 40px; line-height: 1.05; white-space: normal; width: 380px; opacity: 0; }}
    #ul .ck {{ position: absolute; left: 230px; top: 160px; opacity: 0; }}
    #ul .ck .chip {{ font-size: 42px; padding: 10px 22px 8px; }}
""", f"""
    <div class="cd" id="ul"><div class="pl" id="pl">{icon("lock", 160, BR)}</div>
      <div class="hd gb" id="u1">KITA <b>BANTU</b> UNLOCK</div>
      <div class="ck gb" id="ck"><span class="chip gn">&#10003; RAWATAN</span></div></div>
""", f"""
{card_in("#ul", 0.04)}
{row_in("#u1", T['bantu'] - F - 0.2, 18)}
    tl.to("#pl .sh", {{ y: -18, duration: 0.14, ease: "back.out(3)" }}, {r(T['rawatan'] - F - 0.05)});
    tl.to("#pl .sh", {{ attr: {{ stroke: "{GRN}" }}, duration: 0.1 }}, {r(T['rawatan'] - F - 0.05)});
    tl.to("#pl .bd", {{ attr: {{ fill: "{GRN}" }}, duration: 0.1 }}, {r(T['rawatan'] - F - 0.05)});
{pop_in("#ck", T['rawatan'] - F, 0.5)}
""")

# ================================================================== 6. CTA: TEKAN LINK DI BIO, + FOLLOW, LAGI BANYAK VIDEO
F = S["G"]
add("cta", F, E_["G"], f"""
    #ct {{ text-align: center; }}
    #ct .bt {{ position: relative; margin: 6px auto 0; display: inline-flex; align-items: center; gap: 12px; padding: 16px 30px 12px; border-radius: 16px;
              background: {BR}; color: {ST}; font-size: 44px; line-height: 1; box-shadow: 0 8px 0 #8A6410; opacity: 0; }}
    #ct .tp {{ position: absolute; right: -40px; bottom: -50px; opacity: 0; }}
    #ct .rw {{ margin-top: 30px; display: flex; justify-content: center; gap: 16px; }}
    #ct .fb {{ display: inline-block; padding: 12px 24px 10px; border-radius: 12px; background: {RED}; color: #fff; font-size: 38px; line-height: 1; white-space: nowrap; opacity: 0; }}
    #ct .vd {{ opacity: 0; }}
""", f"""
    <div class="cd" id="ct"><div class="bt gb" id="bt">TEKAN LINK DI BIO <div class="tp" id="tp">{icon("tap", 80)}</div></div>
      <div class="rw"><span class="fb gb" id="fb">+ FOLLOW</span><span class="chip wt gb vd" id="vd">LAGI BANYAK VIDEO</span></div></div>
""", f"""
{card_in("#ct", 0.04)}
{pop_in("#bt", T['tekan'] - F - 0.25, 0.6)}
    tl.fromTo("#tp", {{ opacity: 0, x: 30, y: 30 }}, {{ opacity: 1, x: 0, y: 0, duration: 0.2 }}, {r(T['tekan'] - F - 0.05)});
    tl.to("#bt", {{ y: 6, boxShadow: "0 2px 0 #8A6410", duration: 0.07, yoyo: true, repeat: 1 }}, {r(T['tekan'] - F + 0.15)});
    tl.to("#bt", {{ y: 6, boxShadow: "0 2px 0 #8A6410", duration: 0.07, yoyo: true, repeat: 1 }}, {r(T['bio'] - F + 0.1)});
{out("#tp", T['rawatan2'] - F, 0.12)}
{pop_in("#fb", T['follow'] - F - 0.15, 0.6)}
    tl.to("#fb", {{ scale: 0.9, duration: 0.08, yoyo: true, repeat: 1 }}, {r(T['follow'] - F + 0.35)});
    tl.to("#fb", {{ backgroundColor: "{GRN}", duration: 0.1 }}, {r(T['follow'] - F + 0.43)});
    tl.call(() => {{ document.getElementById("fb").textContent = "\\u2713 FOLLOWING"; }}, null, {r(T['follow'] - F + 0.43)});
{pop_in("#vd", T['banyak'] - F - 0.1, 0.6)}
""")

# ================================================================== 7. TOPIC PILL (top, beside the logo)
add("topic", 0, BODY, f"""
    #tp {{ position: absolute; left: 198px; top: 238px; display: inline-flex; align-items: center; gap: 12px; padding: 8px 22px 6px 12px; border-radius: 14px;
          background: rgba(27,36,48,0.92); border: 3px solid {BR}; font-size: 40px; line-height: 1; white-space: nowrap; opacity: 0;
          box-shadow: 0 10px 24px rgba(0,0,0,0.35); }}
    #tp b {{ color: {BR}; font-weight: 900; }}
""", f"""
    <div id="tp" class="gb">{icon("lock", 48, BR)} LUTUT <b>TERLOCK?</b></div>
""", f"""
    tl.set("#tp .sh", {{ y: -12 }}, 0);
    tl.fromTo("#tp", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "back.out(2)" }}, 0.05);
    tl.to("#tp .sh", {{ y: 0, duration: 0.1, ease: "power4.in" }}, {r(T['terlock'])});
    tl.to("#tp .sh", {{ y: -12, duration: 0.14, ease: "back.out(3)" }}, {r(T['rawatan'] - 0.05)});
    tl.to("#tp .sh", {{ attr: {{ stroke: "{GRN}" }}, duration: 0.1 }}, {r(T['rawatan'] - 0.05)});
    tl.to("#tp .bd", {{ attr: {{ fill: "{GRN}" }}, duration: 0.1 }}, {r(T['rawatan'] - 0.05)});
{out("#tp", BODY - 0.25, 0.2)}
""", z=7)


# ================================================================== 8. CAPTIONS (band y 1196-1330)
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
        body.append(f'    <div class="cpn sg" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 12, clipPath: "inset(0 0 100% 0)" }}, {{ y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps_{name}", a0, a1, f"""
    .cpn {{ position: absolute; left: {CXL - CW // 2}px; top: {CAPY}px; width: {CW}px; text-align: center; opacity: 0; }}
    .cpn span {{ display: inline-block; max-width: {CW}px; padding: 8px 20px 10px; border-radius: 12px; background: rgba(27,36,48,0.9);
                 border-bottom: 6px solid {BR}; font-size: 42px; line-height: 1.14; color: #fff; }}
    .cpn em {{ font-style: normal; color: {BR}; }}
""", "\n".join(body), "\n".join(js), z=8)

# ================================================================== 9. END CARD
add("endcard", BODY, TOTAL, f"""
    #bg {{ position: absolute; inset: 0; background: radial-gradient(circle at 48% 32%, {ST2} 0%, {ST} 62%, #0F151D 100%); }}
    #rv i {{ position: absolute; width: 16px; height: 16px; border-radius: 50%; background: radial-gradient(circle at 35% 35%, #FFE39A, {BR} 60%, #8A6410); }}
    #pl {{ position: absolute; left: {CX - 90}px; top: 270px; opacity: 0; }}
    .ec {{ position: absolute; left: {CX - 340}px; width: 680px; text-align: center; color: #fff; }}
    #e1 {{ top: 470px; font-size: 56px; line-height: 1.02; opacity: 0; }}
    #e1 b {{ color: {BR}; }}
    #e2 {{ top: 560px; opacity: 0; }}
    #e2 span {{ display: inline-block; padding: 10px 20px 6px; border: 5px solid {RED}; border-radius: 12px; color: {RED}; font-size: 60px; line-height: 1;
               transform: rotate(-3deg); }}
    #e2b {{ top: 668px; font-size: 64px; line-height: 1; color: {GRN}; opacity: 0; }}
    #e3 {{ top: 776px; opacity: 0; }}
    #e3 span {{ display: inline-flex; align-items: center; gap: 16px; padding: 12px 28px 10px 14px; border-radius: 14px; background: #fff; color: {ST}; font-size: 34px;
                line-height: 1.06; text-align: left; }}
    #e3 img {{ width: 76px; height: 76px; }}
    #e4 {{ top: 910px; opacity: 0; }}
    #e4 span {{ display: inline-block; padding: 16px 30px 12px; border-radius: 14px; background: #128C3E; color: #fff; font-size: 40px; line-height: 1; white-space: nowrap; }}
    #e5 {{ top: 1016px; font-size: 32px; line-height: 1.3; color: #C9D3E0; opacity: 0; }}
""", f"""
    <div id="bg"></div>
    <div id="rv"><i style="left: 130px; top: 250px"></i><i style="left: 890px; top: 250px"></i><i style="left: 130px; top: 1330px"></i><i style="left: 890px; top: 1330px"></i></div>
    <div id="pl">{icon("lock", 180, GRN)}</div>
    <div class="ec gb" id="e1">LUTUT <b>TERLOCK?</b></div>
    <div class="ec gb" id="e2"><span>JANGAN PAKSA.</span></div>
    <div class="ec gb" id="e2b">JUMPA FISIO &#10003;</div>
    <div class="ec gb" id="e3"><span><img src="assets/logo_urban.png" alt="">URBAN SPORTS<br>&amp; REHAB CENTRE</span></div>
    <div class="ec gb" id="e4"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec sg" id="e5">Taman Mount Austin, Johor Bahru<br>link di bio</div>
""", f"""
    tl.fromTo("#bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0);
    tl.set("#pl .sh", {{ y: -18 }}, 0);
    tl.fromTo("#pl", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, 0.1);
    tl.fromTo("#e1", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)" }}, 0.3);
{stamp("#e2", 0.6, 0)}
    tl.fromTo("#e2b", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.6)" }}, 0.95);
    tl.fromTo("#e3", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)" }}, 1.1);
    tl.fromTo("#e4", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 1.2);
    tl.fromTo("#e5", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.3);
    tl.to("#e4 span", {{ scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 2.4);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), quiet
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("pop", T["bola"] - 0.1, 0.06), ("pop", T["tangga"] - 0.1, 0.06), ("lock", T["terlock"] + 0.08, 0.16), ("thud", T["terlock"] + 0.08, 0.05),
        ("swipe", T["apa"] - 0.1, 0.05),
        ("err", T["paksa"] + 0.2, 0.06), ("latch2", T["tegak"] + 0.2, 0.12), ("impact", T["tegak"] + 0.38, 0.05),
        ("lockon", T["periksa"] - 0.05, 0.06), ("tick", T["segera"] + 0.2, 0.07), ("tick", T["segera"] + 0.36, 0.06),
        ("swipe", T["assess"] - 0.3, 0.05), ("pop", T["bengkak"] + 0.05, 0.07), ("pop", T["sakit"] + 0.05, 0.07),
        ("unlock", T["rawatan"] - 0.04, 0.14), ("ping", T["rawatan"] + 0.05, 0.05),
        ("click", T["tekan"] + 0.15, 0.08), ("pop", T["follow"] - 0.1, 0.06), ("click", T["follow"] + 0.35, 0.08), ("pop", T["banyak"] - 0.05, 0.06)]
CUES += [("latch", S[k], 0.14) for k in TRANS] + [("whoosh_a", S[k] - 0.05, 0.06) for k in TRANS]
CUES += [("whoosh_a", BODY, 0.1), ("unlock", BODY + 0.15, 0.1), ("lock", BODY + 0.62, 0.1), ("ping", BODY + 1.0, 0.05)]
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
OX, OY = 545, 640      # punch-in origin: head centre
SL = 0.2               # dial turn out / in
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    n_in_clip = sum(1 for kk in ORDER[:i] if SEG[kk]["clip"] == s["clip"])
    zoom = 1.06 if n_in_clip % 2 else 1.0
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {OX}px {OY}px;"><div id="p{i}" class="pi" style="transform-origin: {OX}px {OY}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div></div>''')
    js.append(f'tl.fromTo("#p{i}", {{ scale: {zoom} }}, {{ scale: {r(zoom + 0.02)}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if k in TRANS:     # dial turn in
        js.append(f'tl.fromTo("#w{i}", {{ rotation: -9, scale: 1.3, filter: "blur(8px)" }}, '
                  f'{{ rotation: 0, scale: 1, filter: "blur(0px)", duration: {SL}, ease: "power3.out" }}, {s["start"]});')
    if i < len(ORDER) - 1 and ORDER[i + 1] in TRANS:   # dial turn out
        js.append(f'tl.to("#w{i}", {{ rotation: 9, scale: 1.3, filter: "blur(8px)", duration: {SL}, ease: "power3.in" }}, {r(s["start"] + s["dur"] - SL)});')
    if i == len(ORDER) - 1:
        js.append(f'tl.to("#w{i}", {{ filter: "brightness(0.25)", duration: 0.25, ease: "power2.in" }}, {r(s["start"] + s["dur"] - 0.25)});')

QUIET = 0.2    # Feelin Good is about -18 LUFS: 0.2 puts it near -32 LUFS under a -16 LUFS voice
pts_ = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.3), "v": 0.85}, {"t": r(TOTAL - 0.9), "v": 0.85}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts_}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/feelin_good.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="1.0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: {ST}; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {ST}; }}
      .vw, .pi {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      .vw {{ z-index: 1; }}
      .pi video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 238px; width: 64px; height: 64px; z-index: 7; border-radius: 12px; background: #fff; border: 3px solid {BR}; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 10; font: 900 44px GB, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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

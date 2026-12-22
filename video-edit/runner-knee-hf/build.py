"""HyperFrames project generator: "Runner's knee" (Amirul, Urban Sports & Rehab Centre).

Source: Drive folder 1ZDK3c4geWcp8l1MCtxq3yyZX7XhF4MQz ("Runner knee"), four phone clips WA0118-WA0121 (720x1280 with -90
rotation; WA0118/WA0120 are variable frame rate, so the proxies are resampled to 30 fps). The physio (blue scrubs) stands in
the clinic and gym, framed from the knees up, and holds a yellow knee model in his left hand in WA0118, WA0119 and WA0121.

Transcript (faster-whisper large-v3, BM, each piece transcribed on its own; unsure words marked ?):
- WA0120: "Dah. | Untuk anda yang tengah tengok video ni yang kerap running, kalau anda selalu kerap running tu, tiba-tiba
  sakit lutut, hati-hati, kemungkinan anda boleh kena runner's knee ni." (Whisper: "rani" / "ranis" = running / runner's)
- WA0121: "So, | runner's knee ni ataupun nama panggilan dia patellofemoral pain, dia sakit kat kita punya bahagian patella
  ni. | Kita punya bahagian kepala lutut tu, kita akan rasa sakit dekat dalam patella tu. Itu kita panggil runner's knee ni."
- WA0119: "So runner's knee ni boleh berlaku bila kita tingkatkan kita punya intensiti latihan tu terlalu tinggi, ataupun
  kita punya muscle dekat area paha, kita punya hamstring, kita punya glutes(? Whisper: 'hulu' / 'glutesal') tak cukup
  kuat, ataupun kita salah guna kita punya kasut."
- WA0118: "So kalau anda ada sakit lutut, jangan- [false start] | So kalau anda sakit lutut, jangan tunggu lama-lama, pergi
  dapatkan assessment dan pergi dapatkan rawatan dengan segera. Jangan biar anda lari dengan rasa sakit. Boleh datang kat
  kita punya tempat, tekan link dekat bio. Dan boleh juga follow kita punya account untuk lebih banyak tips yang lebih
  menarik tentang runners."

Edit (story order 120 -> 121 -> 119 -> 118, 36.6 s + end card):
- WA0120: "Dah." and the first call-out "Untuk anda yang tengah tengok video ni yang kerap running," are cut. The next
  sentence repeats "kerap running" and carries the hook, so the film opens on "Kalau anda selalu kerap running tu,
  tiba-tiba sakit lutut, hati-hati...".
- WA0121: the pause after "So," (with the "So"), a 0.45 s pause after "patella ni." and the closing repeat "Itu kita panggil
  runner's knee ni" are cut.
- WA0119: the pauses after "tinggi" and after "kuat" are cut.
- WA0118: the false start "So kalau anda ada sakit lutut, jangan-" and the pauses after "sakit." and after "bio" are cut.
- All silent heads and tails are cut. Every piece was transcribed on its own: all words whole.

Framing: the head mask union (head_union.py) is x 321-779, y 345-861 over all clips. Everything readable sits outside it,
inside the TikTok safe zone:
- topic pill + logo at the top (y 236-302);
- cards y 905-1175 and captions y 1196-1330, in the band under the head.
Below y 840 TikTok's right column starts at x 780, so cards and captions span x 128-772. Punch-ins are at most 1.08 around
(550, 600), so the head stays above y 885.

Look (new): "Trek Larian" (running track + race bib + sports watch).
- Cards are race bibs: white, a red top band with "URBAN RUN", pin holes at the corners, black Anybody Black Italic.
- Hook: a sports-watch HUD (time and BPM counting up, lime digits). On "sakit lutut" it flashes red with a heartbeat; on
  "hati-hati" a whistle and a HATI-HATI! tag; on "runner's knee" a bib stamp RUNNER'S KNEE?.
- Define: RUNNER'S KNEE = PATELLOFEMORAL PAIN, a side-view knee (femur, tibia, patella). The patella glows red on
  "patella" and on "dalam patella", with a pain ripple.
- Punca: three bib-numbered rows 01 INTENSITI NAIK MENDADAK (rising bars), 02 OTOT PAHA / HAMSTRING / GLUTES LEMAH,
  03 SALAH KASUT, each lit as it is said.
- Nasihat: a stopwatch "JANGAN TUNGGU LAMA", chips ASSESSMENT + RAWATAN SEGERA, then a no-entry runner "JANGAN LARI DENGAN
  SAKIT".
- CTA: "TEKAN LINK DI BIO" button, "+ FOLLOW" -> "FOLLOWING", chip "TIPS RUNNERS".
- End card: a red track with lane lines and a checkered finish strip, "LARI TANPA SAKIT", brand, WhatsApp, location.
- Transition at every clip change: a sprint: the frame dashes out left with skew and motion blur over the red track
  (lane lines visible) and the next dashes in from the right, with running footsteps. Jump cuts alternate a punch-in.
Palette: track red #D9472B, ink #111418, lime #C6F432, white. Fonts (new): Anybody (headers, italic), Albert Sans (text).

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
CX = 518            # 0.48 W
CY0 = 905           # card top
CH = 270            # card height
CAPX, CAPY, CAPW = 198, 236, 728   # v2 captions: top band right of the logo, x 198-926, bottom <= 334 (head top >= 345)
CXL, CW = 450, 644  # cards/captions span x 128-772


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
EDIT = [("H", "WA0120", 4.88, 10.42),
        ("D1", "WA0121", 1.62, 6.92), ("D2", "WA0121", 7.33, 10.24),
        ("C1", "WA0119", 0.12, 5.08), ("C2", "WA0119", 5.42, 9.28), ("C3", "WA0119", 9.56, 11.70),
        ("A1", "WA0118", 2.72, 9.22), ("A2", "WA0118", 9.86, 11.84), ("A3", "WA0118", 12.15, 15.60)]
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


# word onsets (source time -> film time), from words.json (pieces transcribed on their own)
T = dict(
    selalu=film("H", 5.60), run=film("H", 6.24), sakit=film("H", 7.10), lutut=film("H", 7.38), hati=film("H", 7.74),
    mungkin=film("H", 8.46), runner=film("H", 9.60),
    nama=film("D1", 2.84), pfp=film("D1", 3.64), pain=film("D1", 4.44), sakit2=film("D1", 5.10), patella=film("D1", 6.28),
    kepala=film("D2", 7.63), sakit3=film("D2", 8.75), dalam=film("D2", 9.21), patella2=film("D2", 9.61),
    berlaku=film("C1", 1.20), tingkat=film("C1", 2.32), intens=film("C1", 2.96), tinggi=film("C1", 4.60),
    muscle=film("C2", 5.96), paha=film("C2", 6.70), ham=film("C2", 7.48), glute=film("C2", 8.18), kuat=film("C2", 8.94),
    salah=film("C3", 10.12), kasut=film("C3", 11.34),
    jangan=film("A1", 3.60), tunggu=film("A1", 3.78), lama=film("A1", 4.12), assess=film("A1", 5.24), rawatan=film("A1", 6.38),
    segera=film("A1", 6.82), jangan2=film("A1", 7.38), lari=film("A1", 8.40), sakit4=film("A1", 9.10),
    datang=film("A2", 10.04), tekan=film("A2", 10.88), bio=film("A2", 11.42),
    follow=film("A3", 12.53), tips=film("A3", 13.87), runners=film("A3", 14.71),
)

# captions: one composition per section; chunk start = source time
CAP_RUNS = {
    "h": ("H", "H", [("H", 4.88, "Kalau anda selalu kerap <em>running</em> tu,"), ("H", 6.66, "tiba-tiba <em>sakit lutut</em>,"),
                     ("H", 7.74, "<em>hati-hati</em>, kemungkinan anda"), ("H", 9.12, "boleh kena <em>runner's knee</em> ni.")]),
    "d": ("D1", "D2", [("D1", 1.62, "Runner's knee ni ataupun nama panggilan dia"), ("D1", 3.64, "<em>patellofemoral pain</em>,"),
                       ("D1", 4.84, "dia sakit kat kita punya bahagian <em>patella</em> ni."),
                       ("D2", 7.33, "Kita punya bahagian <em>kepala lutut</em> tu,"),
                       ("D2", 8.25, "kita akan rasa sakit dekat <em>dalam patella</em> tu.")]),
    "c": ("C1", "C3", [("C1", 0.12, "So runner's knee ni boleh berlaku"), ("C1", 1.80, "bila kita tingkatkan <em>intensiti latihan</em>"),
                       ("C1", 4.12, "tu <em>terlalu tinggi</em>,"), ("C2", 5.42, "ataupun kita punya <em>muscle</em> dekat area paha,"),
                       ("C2", 7.12, "<em>hamstring</em>, <em>glutes</em> tak cukup kuat,"),
                       ("C3", 9.56, "ataupun kita <em>salah guna</em> kita punya <em>kasut</em>.")]),
    "a": ("A1", "A3", [("A1", 2.72, "So kalau anda sakit lutut,"), ("A1", 3.60, "<em>jangan tunggu lama-lama</em>,"),
                       ("A1", 4.56, "pergi dapatkan <em>assessment</em>"), ("A1", 5.86, "dan <em>rawatan</em> dengan segera."),
                       ("A1", 7.38, "Jangan biar anda <em>lari dengan rasa sakit</em>."),
                       ("A2", 9.86, "Boleh datang kat kita punya tempat,"), ("A2", 10.88, "<em>tekan link</em> dekat bio."),
                       ("A3", 12.15, "Dan boleh juga <em>follow</em> kita punya account"),
                       ("A3", 13.35, "untuk lebih banyak <em>tips</em> tentang <em>runners</em>.")]),
}

# ------------------------------------------------------------------ look
TRK, INK, LIM, RED2 = "#D9472B", "#111418", "#C6F432", "#E5332A"
ROOT_CSS = f"--t: {TRK}; --i: {INK}; --l: {LIM};"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-{st}.woff2') format('woff2'); font-weight: {w}; font-style: {st}; font-display: block; }}"
    for fam, f, ws in (("AY", "anybody", ((800, "italic"), (900, "italic"), (900, "normal"))), ("AL", "albert-sans", ((700, "normal"), (800, "normal"))))
    for w, st in ws)
BASE_CSS = f"""
    .ay {{ font-family: 'AY', sans-serif; font-weight: 900; font-style: italic; letter-spacing: 0.005em; }}
    .al {{ font-family: 'AL', sans-serif; font-weight: 800; }}
    .cd {{ position: absolute; left: {CXL - CW // 2}px; top: {CY0}px; width: {CW}px; height: {CH}px; border-radius: 14px; overflow: hidden;
          background: #fff; color: {INK}; box-shadow: 0 16px 34px rgba(0,0,0,0.45); padding: 50px 26px 16px; opacity: 0; }}
    .cd .bn {{ position: absolute; left: 0; right: 0; top: 0; height: 40px; background: {TRK}; color: #fff; font-size: 28px; line-height: 42px;
              letter-spacing: 0.16em; padding-left: 40px; }}
    .cd .bn b {{ position: absolute; right: 40px; top: 0; font-weight: 900; }}
    .cd .ph {{ position: absolute; width: 14px; height: 14px; border-radius: 50%; background: #D7DADF; box-shadow: inset 0 2px 2px rgba(0,0,0,0.35); }}
    .hd {{ font-size: 44px; line-height: 1.02; white-space: nowrap; }}
    .hd b {{ color: {TRK}; }}
    .chip {{ display: inline-flex; align-items: center; gap: 8px; white-space: nowrap; padding: 9px 16px 7px; border-radius: 10px; background: {INK};
            color: #fff; font-size: 30px; line-height: 1; }}
    .chip.lm {{ background: {LIM}; color: {INK}; }}
    .chip.rd {{ background: {TRK}; color: #fff; }}
"""


def bib(cid, tag, num, body, cls="cd"):
    pins = "".join(f'<i class="ph" style="{p}"></i>' for p in ("left:12px;top:11px", "right:12px;top:11px", "left:12px;bottom:12px", "right:12px;bottom:12px"))
    return f'<div class="{cls}" id="{cid}"><div class="bn ay">{tag}<b>{num}</b></div>{pins}{body}</div>'


ICON = {
    "run": '<circle cx="62" cy="14" r="10" fill="{c}"/><path d="M58 28 L46 56 L28 62 M46 56 L58 72 L50 94 M54 34 L34 40 L24 54 M56 34 L72 48 L86 46" '
           'fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>',
    "watch": '<circle cx="50" cy="56" r="32" fill="none" stroke="{c}" stroke-width="8"/><path d="M50 56 L50 36 M50 56 L64 64" stroke="{c}" '
             'stroke-width="7" stroke-linecap="round"/><rect x="42" y="8" width="16" height="10" rx="3" fill="{c}"/>',
    "shoe": '<path d="M6 70 L6 52 C20 52 32 44 40 32 L52 40 C60 46 76 50 90 56 C96 58 96 70 90 72 L10 74 Z" fill="{c}"/>'
            '<path d="M6 80 L94 80" stroke="{c}" stroke-width="8" stroke-linecap="round"/>',
    "bars": '<rect x="8" y="64" width="18" height="26" rx="3" fill="{c}"/><rect x="34" y="46" width="18" height="44" rx="3" fill="{c}"/>'
            '<rect x="60" y="24" width="18" height="66" rx="3" fill="{c}"/><path d="M10 40 L44 18 L58 26 L88 6" fill="none" stroke="' + TRK + '" stroke-width="8" stroke-linecap="round"/>',
    "leg": '<path d="M30 6 L40 50 L30 94" fill="none" stroke="{c}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>'
           '<path d="M40 50 L72 46" stroke="{c}" stroke-width="8" stroke-linecap="round" opacity="0.5"/>',
    "tap": '<path d="M42 88 L42 40 A7 7 0 0 1 56 40 L56 62 L72 64 A10 10 0 0 1 80 74 L78 88 Z" fill="{c}"/>'
           '<path d="M30 30 A20 20 0 0 1 68 30" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>',
}


def icon(name, size, col=INK, cls=""):
    return f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 100 100" overflow="visible">{ICON[name].replace("{c}", col)}</svg>'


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


def card_in(sel, at):     # a bib slaps on from the right, slightly tilted
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, x: 120, rotation: 4, skewX: -8 }}, '
            f'{{ opacity: 1, x: 0, rotation: 0, skewX: 0, duration: 0.3, ease: "back.out(1.7)" }}, {r(max(0.02, at))});')


def row_in(sel, at, x=-18):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, x: {x} }}, {{ opacity: 1, x: 0, duration: 0.2, ease: "power3.out" }}, {r(max(0.02, at))});'


def pop_in(sel, at, s0=0.4):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.6)" }}, {r(max(0.02, at))});'


def lit(sel, at):        # a dim row lights up
    return f'    tl.fromTo("{sel}", {{ opacity: 0.25, x: -10 }}, {{ opacity: 1, x: 0, duration: 0.22, ease: "power3.out" }}, {r(max(0.02, at))});'


def stamp(sel, at, rot=-5):
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, scale: 2.2, rotation: {rot - 10} }}, '
            f'{{ opacity: 1, scale: 1, rotation: {rot}, duration: 0.2, ease: "power4.in" }}, {r(max(0.02, at))});')


def shake(sel, at):
    return (f'    tl.to("{sel}", {{ keyframes: [{{ x: -8, duration: 0.04 }}, {{ x: 7, duration: 0.05 }}, {{ x: -4, duration: 0.05 }}, '
            f'{{ x: 0, duration: 0.05 }}] }}, {r(at)});')


def out(sel, at, d=0.16):
    return f'    tl.to("{sel}", {{ opacity: 0, duration: {d}, ease: "power2.in" }}, {r(at)});'


def counter(el, a, b, at, dur, fmt):
    return (f'    {{ const o = {{ v: {a} }}; tl.to(o, {{ v: {b}, duration: {r(dur)}, ease: "none", onUpdate: () => {{ '
            f'document.getElementById("{el}").textContent = {fmt}; }} }}, {r(at)}); }}')


# ================================================================== 1. HOOK: sports-watch HUD -> SAKIT LUTUT -> HATI-HATI -> RUNNER'S KNEE?
F = 0.0
add("hook", 0, E_["H"], f"""
    #hk {{ padding-top: 46px; }}
    #hk .hud {{ display: flex; align-items: center; gap: 18px; height: 96px; padding: 0 20px; border-radius: 18px; background: {INK}; }}
    #hk .hud .ic {{ width: 64px; height: 64px; }}
    #hk .hud .v {{ font-family: 'AY'; font-weight: 900; font-style: normal; font-size: 50px; line-height: 1; color: {LIM}; font-variant-numeric: tabular-nums; }}
    #hk .hud .u {{ font-size: 28px; line-height: 1; color: #C9CED6; letter-spacing: 0.1em; }}
    #hk .hud .col {{ display: flex; flex-direction: column; gap: 4px; }}
    #hk .hud .hr {{ margin-left: auto; text-align: right; }}
    #hk .hud .hr .v {{ color: #fff; }}
    #hk .al2 {{ position: absolute; left: 26px; right: 26px; top: 46px; height: 96px; border-radius: 18px; background: {RED2}; display: flex; align-items: center;
               justify-content: center; font-size: 50px; color: #fff; opacity: 0; }}
    #hk .bt {{ position: relative; height: 100px; margin-top: 14px; }}
    #hk .hh {{ position: absolute; left: 0; right: 0; top: 10px; text-align: center; opacity: 0; }}
    #hk .hh span {{ display: inline-block; padding: 10px 20px 6px; border-radius: 12px; background: {LIM}; color: {INK}; font-size: 54px; line-height: 1; }}
    #hk .rk {{ position: absolute; left: 0; right: 0; top: 4px; text-align: center; opacity: 0; }}
    #hk .rk span {{ display: inline-block; padding: 10px 20px 6px; border: 6px solid {TRK}; border-radius: 12px; color: {TRK}; font-size: 56px; line-height: 1; white-space: nowrap;
                   background: rgba(217,71,43,0.08); }}
""", bib("hk", "URBAN RUN", "#001", f"""
      <div class="hud" id="hud"><svg class="ic" viewBox="0 0 100 100">{ICON['run'].replace('{c}', LIM)}</svg>
        <div class="col"><span class="v" id="tm">00:00</span><span class="u al">MASA</span></div>
        <div class="col hr"><span class="v" id="bpm">92</span><span class="u al">BPM &#9829;</span></div></div>
      <div class="al2 ay" id="al">&#9888; SAKIT LUTUT!</div>
      <div class="bt"><div class="hh ay" id="hh"><span>HATI-HATI!</span></div>
        <div class="rk ay" id="rk"><span>RUNNER'S KNEE?</span></div></div>"""), f"""
{card_in("#hk", 0.04)}
{counter("tm", 0, 1740, 0.1, T['sakit'] - 0.1, 'String(Math.floor(o.v / 60)).padStart(2, "0") + ":" + String(Math.floor(o.v % 60)).padStart(2, "0")')}
{counter("bpm", 92, 168, 0.1, T['sakit'] - 0.1, 'String(Math.round(o.v))')}
{out("#hud", T['sakit'] - F - 0.06, 0.08)}
    tl.fromTo("#al", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.14, ease: "power3.out" }}, {r(T['sakit'] - F - 0.05)});
    tl.to("#al", {{ opacity: 0.7, duration: 0.18, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {r(T['sakit'] - F + 0.15)});
{shake("#hk", T['lutut'] - F)}
{pop_in("#hh", T['hati'] - F - 0.05, 0.5)}
{out("#hh", T['runner'] - F - 0.3, 0.12)}
{stamp("#rk", T['runner'] - F - 0.1)}
""")

# ================================================================== side bib (v2): the knee model fills x 150-690, y 700-1450 in WA0121/WA0119/WA0118,
# so the section cards are tall bibs in the free column right of it (x 692-926, y 900-1376), clear of the head (bottom <= 887 with punch-in)
VX, VY, VW, VH = 692, 900, 234, 476
SIDE_CSS = f"""
    .cv {{ position: absolute; left: {VX}px; top: {VY}px; width: {VW}px; height: {VH}px; border-radius: 14px; overflow: hidden; background: #fff; color: {INK};
          box-shadow: 0 16px 34px rgba(0,0,0,0.45); padding: 54px 12px 12px; opacity: 0; }}
    .cv .bn {{ position: absolute; left: 0; right: 0; top: 0; height: 40px; background: {TRK}; color: #fff; font-size: 28px; line-height: 42px; text-align: center;
              letter-spacing: 0.08em; }}
    .cv .bn b {{ font-weight: 900; color: {LIM}; }}
    .cv .ph {{ position: absolute; width: 12px; height: 12px; border-radius: 50%; background: #D7DADF; box-shadow: inset 0 2px 2px rgba(0,0,0,0.35); }}
    .cv .l {{ display: block; font-size: 34px; line-height: 1.04; white-space: nowrap; }}
    .cv .l.rd {{ color: {TRK}; }}
    .cv .k {{ display: block; width: fit-content; max-width: 222px; margin-top: 8px; padding: 8px 7px 6px; border-radius: 9px; background: {INK}; color: #fff;
             font-size: 28px; line-height: 1.04; white-space: nowrap; letter-spacing: -0.015em; }}
    .cv .k.lm {{ background: {LIM}; color: {INK}; }}
    .cv .k.rd {{ background: {RED2}; color: #fff; }}
"""


def vbib(cid, num, body):
    pins = "".join(f'<i class="ph" style="{p}"></i>' for p in ("left:10px;top:14px", "right:10px;top:14px", "left:10px;bottom:10px", "right:10px;bottom:10px"))
    return f'<div class="cv" id="{cid}"><div class="bn ay">RUN <b>{num}</b></div>{pins}{body}</div>'


# ================================================================== 2. DEFINE: RUNNER'S KNEE = PATELLOFEMORAL PAIN, arrow chips point at the real model
F = S["D1"]
add("define", F, E_["D2"], SIDE_CSS + f"""
    #d1, #d2 {{ opacity: 0; }}
    #d2 {{ margin-top: 10px; }}
    #d2 .l {{ font-size: 36px; }}
    #lb, #lb2 {{ position: absolute; left: 12px; top: 318px; margin: 0; opacity: 0; }}
""", vbib("df", "#002", f"""
      <div id="d1" class="ay"><span class="l">RUNNER'S</span><span class="l">KNEE <b style="color:{TRK}">=</b></span></div>
      <div id="d2" class="ay"><span class="l rd">PATELLO-</span><span class="l rd">FEMORAL</span><span class="l rd">PAIN</span></div>
      <span class="k ay" id="lb">&#9664; SAKIT DI<br><span style="color:{LIM}">PATELLA</span></span>
      <span class="k rd ay" id="lb2">&#9664; DALAM<br>TEMPURUNG<br>LUTUT</span>"""), f"""
{card_in("#df", 0.04)}
{row_in("#d1", 0.12, 0)}
{row_in("#d2", T['pfp'] - F - 0.1, 0)}
{pop_in("#lb", T['sakit2'] - F - 0.1, 0.6)}
    tl.to("#lb", {{ x: -8, duration: 0.2, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {r(T['patella'] - F)});
{out("#lb", T['kepala'] - F - 0.15, 0.1)}
{pop_in("#lb2", T['kepala'] - F, 0.6)}
    tl.to("#lb2", {{ x: -8, duration: 0.2, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {r(T['dalam'] - F)});
""")

# ================================================================== 3. PUNCA: 01 intensiti / 02 otot lemah / 03 salah kasut
F = S["C1"]
add("punca", F, E_["C3"], SIDE_CSS + f"""
    #p0 {{ font-size: 38px; line-height: 1; color: {TRK}; opacity: 0; }}
    #pc .rw {{ margin-top: 12px; opacity: 0.25; }}
    #pc .rw .top {{ display: flex; align-items: center; gap: 10px; height: 40px; }}
    #pc .rw .n {{ width: 54px; height: 38px; border-radius: 8px; background: {INK}; color: {LIM}; font-size: 30px; line-height: 40px; text-align: center; font-style: normal; }}
    #pc .rw .l {{ font-size: 30px; }}
""", vbib("pc", "#003", f"""
      <div class="ay" id="p0">PUNCA</div>
      <div class="rw ay" id="r1"><div class="top"><span class="n">01</span>{icon("bars", 38)}</div><span class="l">INTENSITI</span><span class="l rd">MELAMPAU</span></div>
      <div class="rw ay" id="r2"><div class="top"><span class="n">02</span>{icon("leg", 38)}</div><span class="l">OTOT PAHA</span><span class="l rd">LEMAH</span></div>
      <div class="rw ay" id="r3"><div class="top"><span class="n">03</span>{icon("shoe", 40)}</div><span class="l">SALAH</span><span class="l rd">KASUT</span></div>"""), f"""
{card_in("#pc", 0.04)}
{row_in("#p0", 0.12, 0)}
    tl.to("#pc .rw", {{ opacity: 0.25, duration: 0.2 }}, 0.25);
{lit("#r1", T['tingkat'] - F - 0.1)}
    tl.fromTo("#r1 svg rect", {{ scaleY: 0.2, transformOrigin: "50% 100%" }}, {{ scaleY: 1, duration: 0.5, stagger: 0.12, ease: "back.out(2)" }}, {r(T['intens'] - F)});
{shake("#r1", T['tinggi'] - F)}
{lit("#r2", T['muscle'] - F - 0.1)}
{shake("#r2", T['kuat'] - F)}
{lit("#r3", T['salah'] - F - 0.1)}
    tl.fromTo("#r3 svg", {{ rotation: -20 }}, {{ rotation: 0, duration: 0.4, ease: "elastic.out(1, 0.4)" }}, {r(T['kasut'] - F - 0.05)});
""")

# ================================================================== 4. NASIHAT: JANGAN TUNGGU LAMA / ASSESSMENT + RAWATAN / JANGAN LARI DENGAN SAKIT
F = S["A1"]
add("nasihat", F, E_["A1"], SIDE_CSS + f"""
    #ns {{ left: 680px; width: 246px; }}    /* WA0118: the model ends at x 672 even at the 1.06 punch-in */
    #n1 {{ opacity: 0; }}
    #n1 .top {{ display: flex; align-items: center; gap: 8px; }}
    #ns .k {{ opacity: 0; }}
    #no {{ margin-top: 12px; opacity: 0; }}
    #no .top {{ display: flex; align-items: center; gap: 8px; }}
    #no .ring {{ position: relative; flex: none; width: 46px; height: 46px; border-radius: 50%; border: 5px solid {RED2}; display: flex; align-items: center; justify-content: center; }}
    #no .ring:after {{ content: ""; position: absolute; left: 3px; right: 3px; top: 50%; height: 5px; margin-top: -2.5px; background: {RED2}; transform: rotate(-45deg); }}
    #no .l {{ font-size: 30px; color: {RED2}; }}
""", vbib("ns", "#004", f"""
      <div class="ay" id="n1"><div class="top"><span id="sw" style="display:inline-block">{icon("watch", 40)}</span><span class="l">JANGAN</span></div>
        <span class="l rd">TUNGGU</span><span class="l rd">LAMA!</span></div>
      <span class="k ay" id="k1">ASSESSMENT</span>
      <span class="k lm ay" id="k2">+ RAWATAN<br>SEGERA</span>
      <div class="ay" id="no"><div class="top"><span class="ring">{icon("run", 30)}</span><span class="l">JANGAN</span></div><span class="l">LARI DENGAN</span><span class="l">SAKIT</span></div>"""), f"""
{card_in("#ns", 0.04)}
{row_in("#n1", T['jangan'] - F - 0.15, 16)}
    tl.to("#sw", {{ keyframes: [{{ rotation: 12, duration: 0.08 }}, {{ rotation: -10, duration: 0.1 }}, {{ rotation: 8, duration: 0.1 }}, {{ rotation: -5, duration: 0.1 }}, {{ rotation: 0, duration: 0.1 }}] }}, {r(T['tunggu'] - F)});
{pop_in("#k1", T['assess'] - F - 0.1, 0.6)}
{pop_in("#k2", T['rawatan'] - F - 0.1, 0.6)}
    tl.fromTo("#no", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(2)" }}, {r(T['jangan2'] - F - 0.1)});
{shake("#no", T['lari'] - F)}
""")

# ================================================================== 5. CTA: TEKAN LINK DI BIO, + FOLLOW, TIPS RUNNERS
F = S["A2"]
add("cta", F, E_["A3"], SIDE_CSS + f"""
    #ct {{ left: 680px; width: 246px; }}
    #bt {{ position: relative; display: block; padding: 14px 4px 10px; border-radius: 14px; background: {TRK}; color: #fff; text-align: center;
          box-shadow: 0 7px 0 #8E2A17; opacity: 0; }}
    #bt .l {{ font-size: 31px; letter-spacing: -0.01em; }}
    #tp {{ position: absolute; right: -6px; bottom: -44px; opacity: 0; }}
    #fb {{ margin-top: 40px; font-size: 30px; opacity: 0; }}
    #vd {{ margin-top: 12px; font-size: 30px; opacity: 0; }}
""", vbib("ct", "#005", f"""
      <div class="ay" id="bt"><span class="l">TEKAN LINK</span><span class="l">DI BIO</span><div id="tp">{icon("tap", 64, INK)}</div></div>
      <span class="k ay" id="fb">+ FOLLOW</span>
      <span class="k lm ay" id="vd">TIPS<br>RUNNERS &#127939;</span>"""), f"""
{card_in("#ct", 0.04)}
{pop_in("#bt", T['tekan'] - F - 0.3, 0.6)}
    tl.fromTo("#tp", {{ opacity: 0, x: 30, y: 30 }}, {{ opacity: 1, x: 0, y: 0, duration: 0.2 }}, {r(T['tekan'] - F - 0.05)});
    tl.to("#bt", {{ y: 6, boxShadow: "0 1px 0 #8E2A17", duration: 0.07, yoyo: true, repeat: 1 }}, {r(T['tekan'] - F + 0.15)});
    tl.to("#bt", {{ y: 6, boxShadow: "0 1px 0 #8E2A17", duration: 0.07, yoyo: true, repeat: 1 }}, {r(T['bio'] - F + 0.05)});
{out("#tp", T['follow'] - F - 0.4, 0.12)}
{pop_in("#fb", T['follow'] - F - 0.15, 0.6)}
    tl.to("#fb", {{ scale: 0.9, duration: 0.08, yoyo: true, repeat: 1 }}, {r(T['follow'] - F + 0.35)});
    tl.to("#fb", {{ backgroundColor: "#1E9E55", duration: 0.1 }}, {r(T['follow'] - F + 0.43)});
    tl.call(() => {{ document.getElementById("fb").textContent = "\\u2713 FOLLOWING"; }}, null, {r(T['follow'] - F + 0.43)});
{pop_in("#vd", T['tips'] - F - 0.1, 0.6)}
""")


# ================================================================== 7. CAPTIONS (v2: top band y 236-334 beside the logo, above every head)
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
        body.append(f'    <div class="cpn al" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ x: 24, clipPath: "inset(0 100% 0 0)" }}, {{ x: 0, clipPath: "inset(0 0% 0 0)", duration: 0.18, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps_{name}", a0, a1, f"""
    .cpn {{ position: absolute; left: {CAPX}px; top: {CAPY}px; width: {CAPW}px; text-align: center; opacity: 0; }}
    .cpn span {{ display: inline-block; max-width: {CAPW}px; padding: 6px 18px 7px; border-radius: 12px; background: rgba(17,20,24,0.9);
                 border-bottom: 5px solid {LIM}; font-size: 36px; line-height: 1.1; color: #fff; }}
    .cpn em {{ font-style: normal; color: {LIM}; }}
""", "\n".join(body), "\n".join(js), z=8)

# ================================================================== 8. END CARD: red track + checkered finish
add("endcard", BODY, TOTAL, f"""
    #bg {{ position: absolute; inset: 0; background: repeating-linear-gradient(90deg, {TRK} 0 206px, #fff 206px 214px), {TRK}; }}
    #fin {{ position: absolute; left: 0; right: 0; top: 1200px; height: 64px;
           background: repeating-conic-gradient(#111 0 25%, #fff 0 50%) 0 0 / 64px 64px; }}
    #pn {{ position: absolute; left: {CX - 370}px; top: 300px; width: 740px; padding: 30px 26px 30px; border-radius: 22px; background: #fff; color: {INK};
          text-align: center; box-shadow: 0 20px 44px rgba(0,0,0,0.45); opacity: 0; }}
    #pn .bn {{ position: absolute; left: 0; right: 0; top: 0; height: 40px; border-radius: 22px 22px 0 0; background: {INK}; color: {LIM}; font-size: 24px;
              line-height: 42px; letter-spacing: 0.2em; font-size: 30px; }}
    #pn .a {{ margin-top: 30px; font-size: 64px; line-height: 1; }}
    #pn .b {{ margin-top: 8px; font-size: 92px; line-height: 1; color: {TRK}; }}
    .ec {{ position: absolute; left: {CX - 340}px; width: 680px; text-align: center; color: #fff; }}
    #e3 {{ top: 650px; opacity: 0; }}
    #e3 span {{ display: inline-flex; align-items: center; gap: 16px; padding: 12px 28px 10px 14px; border-radius: 14px; background: #fff; color: {INK}; font-size: 34px;
                line-height: 1.06; text-align: left; }}
    #e3 img {{ width: 76px; height: 76px; }}
    #e4 {{ top: 790px; opacity: 0; }}
    #e4 span {{ display: inline-block; padding: 16px 30px 12px; border-radius: 14px; background: {INK}; color: {LIM}; font-size: 40px; line-height: 1; white-space: nowrap; }}
    #e5 {{ top: 900px; opacity: 0; }}
    #e5 span {{ display: inline-block; padding: 10px 20px 8px; border-radius: 12px; background: rgba(17,20,24,0.85); font-size: 32px; line-height: 1.3; }}
""", f"""
    <div id="bg"></div><div id="fin"></div>
    <div id="pn" class="ay"><div class="bn">FINISH</div><div class="a">LARI TANPA</div><div class="b">SAKIT &#127939;</div></div>
    <div class="ec ay" id="e3"><span><img src="assets/logo_urban.png" alt="">URBAN SPORTS<br>&amp; REHAB CENTRE</span></div>
    <div class="ec ay" id="e4"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec al" id="e5"><span>Taman Mount Austin, Johor Bahru · link di bio</span></div>
""", f"""
    tl.fromTo("#bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0);
    tl.fromTo("#fin", {{ x: -64 }}, {{ x: 0, duration: {END}, ease: "none" }}, 0);
    tl.fromTo("#pn", {{ opacity: 0, x: 200, skewX: -10 }}, {{ opacity: 1, x: 0, skewX: 0, duration: 0.35, ease: "back.out(1.8)" }}, 0.12);
    tl.fromTo("#e3", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)" }}, 0.7);
    tl.fromTo("#e4", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 0.85);
    tl.fromTo("#e5", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.0);
    tl.to("#e4 span", {{ scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 2.3);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), quiet
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("beep", 0.12, 0.06), ("beep", T["run"], 0.05), ("heart", T["sakit"] - 0.02, 0.12), ("thud", T["lutut"], 0.05),
        ("whistle", T["hati"], 0.05), ("impact", T["runner"] - 0.02, 0.05),
        ("swipe", S["D1"] + 0.05, 0.05), ("swipe", T["pfp"] - 0.1, 0.04), ("pop", T["patella"] - 0.05, 0.07), ("heart", T["patella"], 0.08),
        ("pop", T["kepala"], 0.06), ("heart", T["dalam"], 0.08),
        ("beep2", T["tingkat"] - 0.1, 0.07), ("tick", T["intens"], 0.06), ("tick", T["intens"] + 0.12, 0.06), ("tick", T["intens"] + 0.24, 0.06),
        ("beep2", T["muscle"] - 0.1, 0.07), ("beep2", T["salah"] - 0.1, 0.07), ("pop", T["kasut"], 0.06),
        ("beep", T["jangan"] - 0.15, 0.06), ("tick", T["tunggu"], 0.05), ("tick", T["tunggu"] + 0.3, 0.05), ("tick", T["tunggu"] + 0.6, 0.05),
        ("pop", T["assess"] - 0.05, 0.07), ("pop", T["rawatan"] - 0.05, 0.07), ("whistle", T["jangan2"] - 0.05, 0.04),
        ("click", T["tekan"] + 0.15, 0.08), ("pop", T["follow"] - 0.1, 0.06), ("click", T["follow"] + 0.35, 0.08), ("pop", T["tips"] - 0.05, 0.06)]
CUES += [("run", S[k] - 0.22, 0.12) for k in TRANS] + [("whoosh_a", S[k] - 0.05, 0.06) for k in TRANS]
CUES += [("run", BODY - 0.1, 0.1), ("whoosh_a", BODY + 0.1, 0.08), ("beep", BODY + 0.45, 0.06), ("ping", BODY + 0.9, 0.05)]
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
OX, OY = 550, 340      # punch-in origin on the head top, so a punch-in never pushes the head into the caption band
SL = 0.2               # sprint out / in
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    n_in_clip = sum(1 for kk in ORDER[:i] if SEG[kk]["clip"] == s["clip"])
    zoom = 1.04 if n_in_clip % 2 else 1.0
    vids.append(f'''      <div id="w{i}" class="vw"><div id="p{i}" class="pi" style="transform-origin: {OX}px {OY}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div></div>''')
    js.append(f'tl.fromTo("#p{i}", {{ scale: {zoom} }}, {{ scale: {r(zoom + 0.02)}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if k in TRANS:     # sprint in from the right
        js.append(f'tl.fromTo("#w{i}", {{ x: {W}, skewX: -12, filter: "blur(10px)" }}, '
                  f'{{ x: 0, skewX: 0, filter: "blur(0px)", duration: {SL}, ease: "power3.out" }}, {s["start"]});')
    if i < len(ORDER) - 1 and ORDER[i + 1] in TRANS:   # sprint out to the left
        js.append(f'tl.to("#w{i}", {{ x: -{W}, skewX: -12, filter: "blur(10px)", duration: {SL}, ease: "power3.in" }}, {r(s["start"] + s["dur"] - SL)});')
    if i == len(ORDER) - 1:
        js.append(f'tl.to("#w{i}", {{ filter: "brightness(0.25)", duration: 0.25, ease: "power2.in" }}, {r(s["start"] + s["dur"] - 0.25)});')

QUIET = 0.13   # Brightly Fancy is about -14 LUFS: 0.13 puts it near -32 LUFS under a -16 LUFS voice
pts_ = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.3), "v": 0.6}, {"t": r(TOTAL - 0.9), "v": 0.6}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts_}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/brightly_fancy.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: {TRK}; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden;
              background: repeating-linear-gradient(90deg, {TRK} 0 206px, #fff 206px 214px), {TRK}; }}
      .vw, .pi {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      .vw {{ z-index: 1; }}
      .pi video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 238px; width: 64px; height: 64px; z-index: 7; border-radius: 12px; background: #fff; border: 3px solid {TRK}; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 10; font: italic 900 44px AY, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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

"""HyperFrames project generator: patient testimonial "Suhaila" (she calls herself Lala) for Urban Sports & Rehab Centre.

Source (Drive 1UPYieSbmOz0Zh-vFqqPnIXiDJbjWXkEf, "Testimoni suhaila"), WhatsApp files:
- WA0059 (720x1280, 52.7 s): she sits in front of the clinic's banners in a Harimau Malaya jersey and talks.
- WA0063 (720x1280, 15.2 s): she walks with a walking frame, a physio (blue scrubs) beside her. Same jersey, so the same
  day as the talk. No speech (Whisper invents "Terima kasih kerana menonton").
- WA0065 (576x1024 after rotation, 8.6 s): she arrives at the clinic entrance with a walking frame, family behind her,
  other clothes: an earlier visit ("DULU"). Only background chatter.

Transcript (faster-whisper large-v3, BM):
  "Hai, Assalamualaikum, salam sejahtera, saya Lala. Hai guys, saya nak share. Saya sebelum datang ke sini, saya memang
  tak boleh berdiri, berjalan maupun melangkah. Kadang-kadang saya sangat-sangat [Oh] lemah lah. Tapi selepas saya datang
  ke Urban Rehab Sport, Alhamdulillah sekarang saya dah boleh melangkah, saya dah boleh berdiri, saya dah boleh berjalan
  hari ini tanpa tongkat pegang, Alhamdulillah. Okey guys, kepada yang ada sakit seperti saya ataupun apa-apa kesakitan,
  boleh datang ke Urban Sport Rehab dekat Taman Mount Austin. Terbaik! Thank you kepada my therapist, [Fifa?], [Pipa?]
  and all staff Urban Rehab, terbaik. Yeah."
  Whisper writes the clinic as "Herbal Rehab Spot"; she says "Urban Rehab Sport" / "Urban Sport Rehab".
  Unsure: the therapist names (46.12-47.06 s, Whisper "FIFA, PIPA"): kept in the audio, left out of the captions.
  The audio has digital silence at 20.04-20.76 and 43.60-43.68 (the WhatsApp file was already trimmed there).

Edit (36.0 s + 3.6 s end card): every piece was transcribed on its own and as a joined run (concat_check): all words whole.
- Hook: "Saya sebelum datang ke sini, saya memang tak boleh berdiri, berjalan maupun melangkah."
- Cut: the greeting and "saya nak share", the "Oh" at 19.0 s and the 2.2 s pause before "lemah", "Okey guys", the first
  "Terbaik" (it repeats the closing "terbaik"), the "yeah" at the end.

Framing (MediaPipe head union, head_union.py):
- WA0059: head x 262-661, y 637-1184 -> cards y 290-500, captions y 510 (above her head).
- WA0063: heads x 122-982, y 375-891 -> chips row y 292, cards y 930 (narrow), captions y 1100 (narrow).
- WA0065: heads x 422-1079, y 840-1109 -> cards y 300, captions y 560.

Look: the same graphic format as the Ishnin testimonial (client: "Guna format graphic yg sama dengan pakcik ishnin"):
"Kad Kemajuan Pesakit": cream cards with a teal header strip, coral X chips for "dulu", green tick chips for "sekarang",
a battery that drains ("lemah") and charges at Urban. Palette: cream #FFF8EC, teal #0F5C63, coral #E8684A, green
#2E9E5B, sun #FFC857, ink #1D2A30. Fonts: Fredoka (headings), Hanken Grotesk (header strips, captions), Lora italic.
Transitions: the B-roll fades in with a soft zoom and blur and fades out (as in the Ishnin testimonial); the jump cuts on
her face get a zoom-blur punch.
Music: Upbeat Forever (Kevin MacLeod, CC BY 4.0), started so its own ending lands on the end card.
SFX (Sonniss GDC premium: Chris Logsdon "Fail 3a", "Success 2a" and "Menu Confirm" (both up an octave), Effectsworks
"Computer Device Power Up"; plus the house pop/swipe/whoosh/tap/ping), few and quiet.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, re, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
CX = 518            # 0.48 W
CW = 720            # x 158-878
NW = 520            # narrow, below y 840: x 258-778


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ voice pieces (all from WA0059), film timeline
A = "WA0059"
# ends sit 0.1-0.25 s after the last word dies away (40 ms RMS < -55 dB); P5b starts in the 0.1 s gap after "Terbaik".
EDIT = [("P1", 9.44, 15.62), ("P2", 15.98, 18.54), ("P3", 20.74, 33.00), ("P4", 34.32, 38.98),
        ("P5a", 39.30, 43.40), ("P5b", 44.31, 48.92), ("P6", 49.31, 50.94)]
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
BROLL = [("WA0065", S["P2"], film("P3", 21.50), 0.3),          # DULU: arriving with the walking frame, "sangat-sangat lemah"
         ("WA0063", film("P3", 24.80), film("P3", 29.90), 0.3),  # SEKARANG: "dah boleh melangkah, berdiri, berjalan"
         ("WA0063", S["P5b"], E_["P5b"], 9.6)]                  # "thank you my therapist": the physio holds her arm
BROLL = [(c, r(a), r(b), m) for c, a, b, m in BROLL]


def shot_at(tt):
    cur = A
    for c, a, b, _ in BROLL:
        if a <= tt < b:
            cur = c
    return cur


CAPY = {A: 505, "WA0065": 560, "WA0063": 1092}
LOW = {"WA0063"}

T = dict(berdiri=film("P1", 12.20), berjalan=film("P1", 13.30), melangkah=film("P1", 14.80),
         lemah=film("P3", 20.80), urban=film("P3", 23.08), alham=film("P3", 24.80),
         melangkah2=film("P3", 26.58), berdiri2=film("P3", 27.82), berjalan2=film("P3", 29.18),
         tanpa=film("P3", 30.78), alham2=film("P3", 31.86),
         sakit=film("P4", 35.80), urban2=film("P5a", 39.94), taman=film("P5a", 41.98),
         thank=film("P5b", 44.36), staff=film("P5b", 47.74), terbaik=film("P6", 50.34))

# a chunk that starts at a clip change waits ~0.3 s for the push to finish (else a low caption sits on her face)
CAP_RUNS = {
    "a": ("P1", "P1", [("P1", 9.44, "Saya sebelum datang ke sini,"), ("P1", 11.40, "saya memang <em>tak boleh berdiri</em>,"),
                       ("P1", 13.25, "<em>berjalan</em> maupun <em>melangkah</em>.")]),
    "b": ("P2", "P3", [("P2", 15.98, "Kadang-kadang saya <em>sangat-sangat lemah</em> lah."),
                       ("P3", 21.62, "Tapi selepas saya datang ke <em>Urban Sport Rehab</em>,"),
                       ("P3", 25.12, "<em>Alhamdulillah</em>, sekarang saya dah boleh <em>melangkah</em>,"),
                       ("P3", 27.04, "saya dah boleh <em>berdiri</em>, saya dah boleh <em>berjalan</em>."),
                       ("P3", 30.16, "Hari ini <em>tanpa tongkat</em> pegang,"), ("P3", 31.86, "<em>Alhamdulillah</em>.")]),
    "c": ("P4", "P5a", [("P4", 34.32, "Kepada yang ada <em>sakit</em> seperti saya"), ("P4", 36.96, "ataupun apa-apa <em>kesakitan</em>,"),
                        ("P5a", 39.30, "boleh datang ke <em>Urban Sport Rehab</em>"), ("P5a", 41.72, "dekat <em>Taman Mount Austin</em>.")]),
    "d": ("P5b", "P6", [("P5b", 44.64, "<em>Thank you</em> kepada my therapist,"), ("P5b", 47.06, "and <em>all staff</em>"),
                        ("P6", 49.31, "<em>Urban Rehab</em>, terbaik!")]),
}

# ------------------------------------------------------------------ look
# same look as the Pakcik Ishnin testimonial (client: "guna format graphic yg sama dengan pakcik ishnin")
CR, TL, CO, GN, SU, INK, WH = "#FFF8EC", "#0F5C63", "#E8684A", "#2E9E5B", "#FFC857", "#1D2A30", "#FFFFFF"
GREY = "#4A5A60"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-{st}.woff2') format('woff2'); font-weight: {w}; font-style: {st}; font-display: block; }}"
    for fam, f, w, st in (("FD", "fredoka", 600, "normal"), ("FD", "fredoka", 700, "normal"), ("HG", "hanken-grotesk", 600, "normal"),
                          ("HG", "hanken-grotesk", 800, "normal"), ("LO", "lora", 600, "italic")))
BASE_CSS = f"""
    .ru {{ font-family: 'FD', sans-serif; font-weight: 700; }}
    .tw {{ font-family: 'HG', sans-serif; font-weight: 800; }}
    .lo {{ font-family: 'LO', serif; font-weight: 600; font-style: italic; }}
    .pn {{ position: absolute; left: {CX - CW // 2}px; width: {CW}px; border-radius: 26px; background: {CR}; color: {INK}; opacity: 0;
          box-shadow: 0 18px 40px rgba(0,0,0,0.38), inset 0 0 0 3px rgba(15,92,99,0.18); overflow: hidden; }}
    .pn.nw {{ left: {CX - NW // 2}px; width: {NW}px; }}
    .pn .hd {{ display: flex; align-items: center; gap: 12px; padding: 12px 26px 10px; background: {TL}; }}
    .pn .hd span {{ font-family: 'HG', sans-serif; font-weight: 800; color: #fff; font-size: 30px; line-height: 1; letter-spacing: 0.06em; }}
    .pn .bd {{ padding: 14px 22px 18px; text-align: center; }}
    .ch {{ display: inline-flex; align-items: center; gap: 6px; padding: 9px 13px 7px; border-radius: 12px; color: {WH}; font-size: 31px; line-height: 1;
          letter-spacing: 0.03em; opacity: 0; box-shadow: 0 6px 14px rgba(0,0,0,0.25); }}
    .ch.no {{ background: {CO}; }} .ch.ok {{ background: {GN}; }}
    .y {{ color: {TL}; }} .g {{ color: {GN}; }} .rd {{ color: {CO}; }}
"""
TICK = '<svg width="30" height="26" viewBox="0 0 70 60"><path d="M8 32 L26 50 L62 8" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS = '<svg width="22" height="22" viewBox="0 0 60 60"><path d="M10 10 L50 50 M50 10 L10 50" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"/></svg>'
STAR = f'<svg width="58" height="56" viewBox="0 0 24 23"><path d="M12 1.5l3.1 6.6 7.2.9-5.3 5 1.4 7.1L12 17.6 5.6 21.1 7 14 1.7 9l7.2-.9z" fill="{SU}" stroke="#C98A12" stroke-width="1"/></svg>'
HEART = '<svg width="30" height="28" viewBox="0 0 24 22"><path d="M12 21s-9-5.6-9-12.2C3 5 5.6 2.6 8.6 2.6c1.6 0 2.8.8 3.4 1.9.6-1.1 1.8-1.9 3.4-1.9C18.4 2.6 21 5 21 8.8 21 15.4 12 21 12 21z" fill="#FF8C7A"/></svg>'


def battery(bid):
    # 4 cells; cell colours/opacity are animated
    cells = "".join(f'<i id="{bid}c{i}" style="left:{10 + i * 34}px"></i>' for i in range(4))
    return f'<div class="bat" id="{bid}"><div class="shell">{cells}</div><div class="cap"></div></div>'


BAT_CSS = f"""
    .bat {{ position: relative; width: 170px; height: 78px; flex: none; }}
    .bat .shell {{ position: absolute; left: 0; top: 0; width: 158px; height: 78px; border: 6px solid {INK}; border-radius: 14px; }}
    .bat .cap {{ position: absolute; left: 158px; top: 24px; width: 12px; height: 30px; border-radius: 0 6px 6px 0; background: {INK}; }}
    .bat i {{ position: absolute; top: 8px; width: 28px; height: 50px; border-radius: 5px; background: {GN}; }}
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; color: {WH}; }}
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


def panel_in(sel, at):      # the panel drops in from above and settles
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, y: -36, scaleY: 0.9 }}, '
            f'{{ opacity: 1, y: 0, scaleY: 1, duration: 0.32, ease: "back.out(1.7)" }}, {r(max(0.02, at))});')


def slam(sel, at, s0=1.8):  # stamp: from big to its size
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.out" }}, {r(max(0.02, at))});'


def pop_in(sel, at, s0=0.4):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2.6)" }}, {r(max(0.02, at))});'


def rise(sel, at):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "power3.out" }}, {r(max(0.02, at))});'


def out(sel, at, d=0.18):
    return f'    tl.fromTo("{sel}", {{ opacity: 1 }}, {{ opacity: 0, duration: {d}, ease: "power2.in", immediateRender: false }}, {r(at)});'


# ================================================================== 1. HOOK (A-roll): SEBELUM DATANG KE URBAN: X BERDIRI X BERJALAN X MELANGKAH
F = 0.0
add("hook", 0, S["P2"] + 0.1, f"""
    #hk {{ top: 290px; }}
    #hk .bd {{ padding: 16px 10px 18px; }}
    #hk .rowx {{ display: flex; justify-content: center; gap: 10px; }}
""", f"""
    <div class="pn" id="hk"><div class="hd"><span class="ru">SEBELUM DATANG KE URBAN</span></div>
      <div class="bd"><div class="rowx"><span class="ch no ru" id="x1">{CROSS}BERDIRI</span><span class="ch no ru" id="x2">{CROSS}BERJALAN</span><span class="ch no ru" id="x3">{CROSS}MELANGKAH</span></div></div></div>
""", f"""
{panel_in("#hk", 0.05)}
    tl.fromTo("#x1, #x2, #x3", {{ opacity: 0, backgroundColor: "#857C6A" }}, {{ opacity: 0.55, duration: 0.25, stagger: 0.06, ease: "power2.out" }}, 0.2);
""" + "\n".join(
    f'    tl.fromTo("#{x}", {{ opacity: 0.55, scale: 1.7, backgroundColor: "#857C6A" }}, {{ opacity: 1, scale: 1, backgroundColor: "{CO}", duration: 0.22, ease: "power4.out", immediateRender: false }}, {r(T[w] - F - 0.05)});'
    for x, w in (("x1", "berdiri"), ("x2", "berjalan"), ("x3", "melangkah"))) + f"""
{out("#hk", S['P2'] - F - 0.15)}
""")

# ================================================================== 2. DULU (WA0065): sangat-sangat lemah, the battery drains
F = S["P2"]
b0_end = BROLL[0][2]
add("dulu", F, b0_end, BAT_CSS + f"""
    #du {{ top: 300px; }}
    #du .bd {{ display: flex; align-items: center; justify-content: center; gap: 26px; }}
    #du .tx {{ text-align: left; }}
    #du .l1 {{ font-size: 34px; line-height: 1; color: {GREY}; }}
    #du .l2 {{ margin-top: 6px; font-size: 58px; line-height: 1; color: {CO}; opacity: 0; }}
""", f"""
    <div class="pn" id="du"><div class="hd"><span class="ru">DULU</span></div>
      <div class="bd">{battery("bt")}<div class="tx"><div class="l1 tw">Kadang-kadang</div><div class="l2 ru" id="d2">SANGAT LEMAH</div></div></div></div>
""", f"""
{panel_in("#du", 0.3)}
""" + "\n".join(
    f'    tl.fromTo("#btc{i}", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.12, immediateRender: false }}, {r(0.9 + (3 - i) * 0.35)});' for i in (3, 2, 1)) + f"""
    tl.fromTo("#btc0", {{ backgroundColor: "{GN}" }}, {{ backgroundColor: "{CO}", duration: 0.2, immediateRender: false }}, {r(0.9 + 3 * 0.35)});
{slam("#d2", T['lemah'] - F - 0.1, 1.5)}
{out("#du", b0_end - F - 0.2)}
""")

# ================================================================== 3. SELEPAS DI URBAN (A-roll): the battery charges
F = b0_end
b1_start = BROLL[1][1]
add("urban", F, b1_start + 0.05, BAT_CSS + f"""
    #ur {{ top: 290px; }}
    #ur .bd {{ display: flex; align-items: center; justify-content: center; gap: 24px; }}
    #ur .tx {{ text-align: left; }}
    #ur .l1 {{ font-size: 32px; line-height: 1; color: {GREY}; }}
    #ur .l2 {{ margin-top: 8px; display: flex; align-items: center; gap: 12px; font-size: 50px; line-height: 1; color: {GN}; }}
    #ur .l2 img {{ width: 52px; height: 52px; border-radius: 10px; background: #fff; }}
    #ur .bat i {{ opacity: 0; background: {GN}; }}
""", f"""
    <div class="pn" id="ur"><div class="hd"><span class="ru">SELEPAS DATANG KE</span></div>
      <div class="bd">{battery("bu")}<div class="tx"><div class="l1 tw">Urban Sports &amp; Rehab</div><div class="l2 ru"><img src="assets/logo_urban.png" alt="">CAS SEMULA!</div></div></div></div>
""", f"""
{panel_in("#ur", 0.15)}
""" + "\n".join(
    f'    tl.fromTo("#buc{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1, immediateRender: false }}, {r(T["urban"] - F + 0.1 + i * 0.3)});' for i in range(4)) + f"""
{out("#ur", b1_start - F - 0.15)}
""")

# ================================================================== 4. SEKARANG (WA0063): tick chips on top, SEKARANG BOLEH! low
F = b1_start
b1_end = BROLL[1][2]
add("sekarang", F, b1_end, f"""
    #rowk {{ position: absolute; left: {CX - CW // 2}px; width: {CW}px; top: 292px; display: flex; justify-content: center; gap: 12px; }}
    #sk {{ top: 930px; }}
    #sk .bd {{ padding: 12px 18px 14px; }}
    #sk .l2 {{ display: inline-flex; align-items: center; gap: 12px; padding: 8px 18px 6px; border-radius: 12px; background: {GN};
              font-size: 52px; line-height: 1; color: {WH}; opacity: 0; }}
""", f"""
    <div id="rowk"><span class="ch ok ru" id="t1">{TICK}MELANGKAH</span><span class="ch ok ru" id="t2">{TICK}BERDIRI</span><span class="ch ok ru" id="t3">{TICK}BERJALAN</span></div>
    <div class="pn nw" id="sk"><div class="hd"><span class="ru">SEKARANG</span></div>
      <div class="bd"><div class="l2 ru" id="s2">DAH BOLEH! {TICK}</div></div></div>
""", f"""
{panel_in("#sk", 0.25)}
{pop_in("#s2", 0.6, 0.5)}
{slam("#t1", T['melangkah2'] - F - 0.05, 1.6)}
{slam("#t2", T['berdiri2'] - F - 0.05, 1.6)}
{slam("#t3", T['berjalan2'] - F - 0.05, 1.6)}
{out("#rowk", b1_end - F - 0.42)}
{out("#sk", b1_end - F - 0.42)}
""")

# ================================================================== 5. HARI INI (A-roll): tanpa tongkat, Alhamdulillah
F = b1_end
CANE = '<svg width="40" height="54" viewBox="0 0 34 44"><path d="M8 10 C8 2 22 2 22 10 L22 42" fill="none" stroke="#1D2A30" stroke-width="5" stroke-linecap="round"/><path d="M2 40 L32 4" stroke="#E8684A" stroke-width="5" stroke-linecap="round"/></svg>'
add("hariini", F, E_["P3"] + 0.1, f"""
    #hi {{ top: 290px; }}
    #hi .l1 {{ display: flex; align-items: center; justify-content: center; gap: 14px; font-size: 42px; line-height: 1; white-space: nowrap; }}
""", f"""
    <div class="pn" id="hi"><div class="hd"><span class="ru">HARI INI</span></div>
      <div class="bd"><div class="l1 ru" id="h1">{CANE}<span>JALAN <span class="g">TANPA TONGKAT</span></span></div></div></div>
""", f"""
{panel_in("#hi", 0.12)}
{out("#hi", E_['P3'] - F - 0.12)}
""")

# ================================================================== 6. CTA (A-roll): ADA SAKIT SEPERTI SAYA? then JOM DATANG KE Urban, Taman Mount Austin
F = S["P4"]
PIN = f'<svg width="28" height="38" viewBox="0 0 24 32"><path d="M12 1C6 1 2 5.5 2 11c0 7.5 10 20 10 20s10-12.5 10-20C22 5.5 18 1 12 1z" fill="{CO}"/><circle cx="12" cy="11" r="4" fill="#fff"/></svg>'
add("sakit", F, S["P5a"] + 0.05, f"""
    #sa {{ top: 290px; }}
    #sa .l1 {{ font-size: 40px; line-height: 1; white-space: nowrap; }}
""", f"""
    <div class="pn" id="sa"><div class="hd"><span class="ru">UNTUK ANDA</span></div>
      <div class="bd"><div class="l1 ru">ADA <span class="y">SAKIT</span> SEPERTI SAYA?</div></div></div>
""", f"""
{panel_in("#sa", 0.12)}
{out("#sa", S['P5a'] - F - 0.12)}
""")
F = S["P5a"]
add("cta", F, E_["P5a"] + 0.1, f"""
    #ct {{ top: 290px; }}
    #ct .bd {{ padding: 12px 22px 14px; }}
    #ct .l2 {{ display: inline-flex; align-items: center; gap: 12px; font-size: 36px; line-height: 1; }}
    #ct .l2 img {{ width: 44px; height: 44px; border-radius: 9px; background: #fff; }}
    #ct .l3 {{ margin-top: 8px; display: inline-flex; align-items: center; gap: 10px; font-size: 32px; line-height: 1; color: {CO}; opacity: 0; }}
""", f"""
    <div class="pn" id="ct"><div class="hd"><span class="ru">JOM DATANG KE</span></div>
      <div class="bd"><div><div class="l2 tw" id="c2"><img src="assets/logo_urban.png" alt="">Urban Sports &amp; Rehab Centre</div></div>
        <div><div class="l3 tw" id="c3">{PIN}Taman Mount Austin, JB</div></div></div></div>
""", f"""
{panel_in("#ct", 0.08)}
{rise("#c3", T['taman'] - F - 0.15)}
{out("#ct", E_['P5a'] - F - 0.3)}
""")

# ================================================================== 7. TERIMA KASIH (WA0063, the physio): low narrow card
F = S["P5b"]
add("thanks", F, E_["P5b"], f"""
    #tk {{ top: 930px; }}
    #tk .bd {{ padding: 12px 14px 14px; }}
    #tk .l1 {{ font-size: 38px; line-height: 1; color: {TL}; white-space: nowrap; }}
""", f"""
    <div class="pn nw" id="tk"><div class="hd"><span class="ru">THANK YOU</span></div>
      <div class="bd"><div class="l1 ru">TERAPIS &amp; STAF URBAN</div></div></div>
""", f"""
{panel_in("#tk", 0.3)}
{out("#tk", E_['P5b'] - F - 0.42)}
""")

# ================================================================== 8. TERBAIK! (A-roll)
F = S["P6"]
stars = "".join(f'<span class="s" id="s{i}">{STAR}</span>' for i in range(5))
add("terbaik", F, BODY + 0.3, f"""
    #tb {{ top: 290px; }}
    #tb .st {{ display: flex; justify-content: center; gap: 6px; }}
    #tb .st .s {{ opacity: 0; }}
    #tb .bd {{ padding-top: 12px; }}
    #tb .l1 {{ margin-top: 2px; font-size: 66px; line-height: 1; color: {TL}; opacity: 0; }}
""", f"""
    <div class="pn" id="tb"><div class="hd"><span>{HEART}</span><span>KATA PESAKIT</span></div><div class="bd"><div class="st">{stars}</div><div class="l1 ru" id="tb1">TERBAIK!</div></div></div>
""", f"""
{panel_in("#tb", 0.02)}
""" + "\n".join(pop_in(f"#s{i}", 0.15 + i * 0.08, 0.2) for i in range(5)) + f"""
{slam("#tb1", T['terbaik'] - F - 0.08, 1.7)}
""")

# ================================================================== 9. CAPTIONS (per chunk: y from the shot under it)
def floor_(txt):
    return 0.45 + 0.225 * len(re.sub("<[^>]+>", "", txt).split())


BOUNDS = sorted({x for _, a, b, _ in BROLL for x in (a, r(b - 0.22))})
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
        body.append(f'    <div class="{cls}" id="c{j}" style="top: {CAPY[sh]}px;"><span class="tw">{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 12, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.16, ease: "power3.out" }}, {a});']
        # a caption never runs across a clip change: its y belongs to the shot it started on
        cut = next((x for x in BOUNDS if times[j] + 0.05 < x < times[j + 1]), None)
        if cut is not None:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {r(cut - a0)});')
        elif j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps_{name}", a0, a1, f"""
    .cpn {{ position: absolute; left: {CX - CW // 2}px; width: {CW}px; text-align: center; opacity: 0; }}
    .cpn.low {{ left: {CX - NW // 2}px; width: {NW}px; }}
    .cpn span {{ display: inline-block; max-width: {CW}px; padding: 9px 22px 11px; border-radius: 16px; background: rgba(15,92,99,0.92);
                 font-size: 42px; line-height: 1.16; color: #fff; box-shadow: 0 8px 18px rgba(0,0,0,0.3); }}
    .cpn.low span {{ max-width: {NW}px; font-size: 38px; }}
    .cpn em {{ font-style: normal; color: {SU}; }}
""", "\n".join(body), "\n".join(js), z=8)

# ================================================================== 10. END CARD
add("endcard", BODY, TOTAL, f"""
    #bg {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 30%, #FFFDF7 0%, {CR} 55%, #F3E6CF 100%); opacity: 0; }}
    .ec {{ position: absolute; left: {CX - 340}px; width: 680px; text-align: center; color: {INK}; }}
    #e0 {{ top: 330px; opacity: 0; }}
    #e0 img {{ width: 150px; height: 150px; border-radius: 30px; background: #fff; box-shadow: 0 12px 30px rgba(0,0,0,0.18); }}
    #e1 {{ top: 510px; font-size: 64px; line-height: 1.04; color: {TL}; }}
    #e2 {{ top: 660px; font-size: 40px; line-height: 1.1; color: {CO}; }}
    #e3 {{ top: 760px; opacity: 0; }}
    #e3 span {{ display: inline-block; padding: 16px 30px 12px; border-radius: 16px; background: {GN}; color: #fff; font-size: 42px; line-height: 1; white-space: nowrap; }}
    #e4 {{ top: 860px; font-size: 32px; line-height: 1.3; color: {GREY}; }}
""", f"""
    <div id="bg"></div>
    <div class="ec" id="e0"><img src="assets/logo_urban.png" alt=""></div>
    <div class="ec ru" id="e1">URBAN SPORTS &amp;<br>REHAB CENTRE</div>
    <div class="ec lo" id="e2">Langkah demi langkah, bangkit semula.</div>
    <div class="ec tw" id="e3"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec tw" id="e4">Taman Mount Austin, Johor Bahru<br>link di bio</div>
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
CUTS = [S["P4"], S["P5a"]]          # jump cuts that stay on her face
CUES = [("swipe", 0.05, 0.05), ("fail", T["berdiri"] - 0.05, 0.05), ("tap", T["berjalan"] - 0.05, 0.06), ("tap", T["melangkah"] - 0.05, 0.06),
        ("tap", T["lemah"] - 0.1, 0.06),
        ("powerup", T["urban"] + 0.1, 0.05),
        ("confirm", T["melangkah2"] - 0.05, 0.05), ("confirm", T["berdiri2"] - 0.05, 0.05), ("confirm", T["berjalan2"] - 0.05, 0.05),
        ("pop", b1_end + 0.12, 0.04), ("ping", T["alham2"] - 0.1, 0.03),
        ("pop", S["P4"] + 0.1, 0.04), ("pop", S["P5a"] + 0.08, 0.04), ("tap", T["taman"] - 0.15, 0.05),
        ("success", T["terbaik"] - 0.08, 0.05),
        ("whoosh_a", BODY + 0.15, 0.07)]
CUES += [("whoosh_a", a - 0.02, 0.04) for _, a, _, _ in BROLL]
CUES += [("swipe", b - 0.02, 0.04) for _, _, b, _ in BROLL]
CUES += [("swipe", c - 0.02, 0.04) for c in CUTS]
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
OX, OY = 470, 900      # punch-in origin: her face
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    zoom = 1.07 if i % 2 else 1.0
    vids.append(f'''      <div id="p{i}" class="pi" style="transform-origin: {OX}px {OY}px;">
        <video id="v{i}" class="clip" src="assets/footage/{A}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#p{i}", {{ scale: {zoom} }}, {{ scale: {r(zoom + 0.025)}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if s["start"] in CUTS:      # zoom-blur punch on a jump cut that stays on her face
        js.append(f'tl.fromTo("#v{i}", {{ scale: 1.14, filter: "blur(10px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.24, ease: "power3.out" }}, {s["start"]});')
    if i == len(ORDER) - 1:
        js.append(f'tl.fromTo("#p{i}", {{ filter: "brightness(1)" }}, {{ filter: "brightness(1.5)", duration: 0.3, ease: "power2.in", immediateRender: false }}, {r(s["start"] + s["dur"] - 0.3)});')
for j, (c, a, b, m) in enumerate(BROLL):
    vids.append(f'''      <div id="b{j}" class="br">
        <video id="bv{j}" class="clip" src="assets/footage/{c}.mp4" data-start="{a}" data-duration="{r(b - a)}" data-media-start="{m}"
               data-track-index="{1 + j % 2}" data-has-audio="false" muted playsinline></video>
      </div>''')
    # same as the Ishnin testimonial: fade in with a soft zoom and blur, fade out
    js.append(f'tl.fromTo("#b{j}", {{ opacity: 0, scale: 1.08, filter: "blur(8px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.28, ease: "power2.out" }}, {a});')
    js.append(f'tl.fromTo("#b{j}", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.22, ease: "power2.in", immediateRender: false }}, {r(b - 0.22)});')

QUIET = 0.045   # Upbeat Forever is about -11.4 LUFS: 0.045 puts it near -38 LUFS under a -13 LUFS voice
MDUR = 194.69
MSTART = r(max(0.0, MDUR - TOTAL - 0.3))    # its own ending lands on the end card
pts_ = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.4), "v": 0.22}, {"t": r(TOTAL - 0.8), "v": 0.22}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts_}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/Upbeat_Forever.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="{MSTART}"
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
      .pi, .br {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; overflow: hidden; }}
      .pi {{ z-index: 1; }}
      .br {{ z-index: 2; opacity: 0; transform-origin: 540px 960px; }}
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

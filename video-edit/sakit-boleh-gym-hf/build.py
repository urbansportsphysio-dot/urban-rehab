"""HyperFrames project generator: "Saya ada sakit, boleh tak saya pergi gym?" (Ms Yamuna, Urban Sports & Rehab Centre).

Source: five phone clips (Drive folder 1ImYlf9zD4ppmtC8THbaKDmqlawvhkYF1). She sits in front of the clinic wall (Urban
poster, spine model) in blue scrubs, framed from the waist up. WA0016/18/19 are stored landscape with a -90 rotation tag
(ffmpeg auto-rotates them to 720x1280); WA0017/48 are portrait.

Transcript (faster-whisper large-v3, BM + English; unsure words marked ?):
- WA0048 (main take, 62.6 s): "Ramai orang tanya saya, saya ada sakit, boleh tak saya pergi gym untuk buat senaman? The
  answer is yes and no. Kenapa ada yes dan no? Tapi penting pergi gym sebab movement is the best medicine for the body. Tapi
  kita kena tahu macam mana [nak] modify exercises itu supaya tak rasa beban dekat tempat yang sakit. Macam mana, katakan
  saya ada sakit dekat lutut, boleh tak saya buat squat? Boleh juga, tapi dengan modify, pakai gym ball, mungkin kita
  sandar(? Whisper: 'sadar') dekat gym ball, kita boleh squat. Tapi itu pun tengok, kalau saya guna gym ball pun saya rasa
  sakit, then you have to stop. Katakan saya angkat berat untuk shoulder, katakan 10kg saya rasa sakit, kita turunkan 5kg,
  mungkin tak rasa sakit. Kalau 5kg pun rasa sakit, then we have to stop. Katakan saya nak berjalan atas treadmill, tapi
  saya tak boleh jalan lebih daripada 20 minit, so jangan jalan lebih daripada 20 minit, kita kurangkan 15 minit. Tapi
  tetap sakit, betul tak? So maknanya kita kena pergi tengok orang profesional, siapa... Eh, tak apa."
- WA0016: "Tapi kena ingat, sakit ni tidak boleh di-ignore. So untuk rawat sakit ni, kita mesti kena cari profesional. So
  untuk sakit ni, tolong datang ke kita."
- WA0017: "So remember, always you have to seek for a professional advice. Kalau anda berada di Johor Bahru, datang ke
  Urban Sports & Rehab Centre. Kami sedia membantu anda. So jangan tunggu atau jangan berada dalam sakit sepanjang [masa?]."
- WA0019: "Kita periksa dulu dan akan bantu anda untuk return to sport atau ke gym. Thank you."
- WA0018 (English): "So remember, not just train hard, but train smart. Thank you."

Edit (under 1 minute): WA0048 up to "orang profesional" -> WA0017 (Johor Bahru / Urban) -> WA0019 (periksa,
return to sport) -> WA0018 (train hard, train smart) as the closing line.
- Cut: "Kenapa ada yes dan no?", "Macam mana," and the stumbles and pauses around them.
- Cut: the whole treadmill example (it is the third example and its logic trails off), and the "siapa... eh, tak apa"
  flub.
- Cut: the repeated professional lines in WA0016/WA0017 (WA0048 already says it) and every "Thank you".
- Every piece was checked by transcribing it on its own: all words whole.
Hook: her question "Saya ada sakit, boleh tak saya pergi gym?" answered by "The answer is yes and no."

Framing: she sits low in the frame; the MediaPipe head mask (long hair + face, head_union.py) spans x 139-900, y 840-1580
(WA0048), y 900-1580 on the end takes. The free space is the wall above her head, so everything readable goes in the TOP
band, inside the safe zone: cards y 300-570, captions y 590-712, centred on x 518, width 720 (x 158-878, above y 840 so the
right-column rule does not apply). Punch-ins scale around the top of her head, so the head never rises into the band.

Look (new): "Papan WOD Gym", a gym whiteboard with marker writing and magnets.
- Hook: "SAKIT... BOLEH PERGI GYM?" written on; YES (green tick) and NO (red cross) magnets.
- Movement: "MOVEMENT IS THE BEST MEDICINE" with a capsule.
- Modify: "MODIFY EXERCISE" -> "TAK BEBANKAN TEMPAT SAKIT".
- Lutut: "SAKIT LUTUT -> SQUAT?" -> "BOLEH, MODIFY" + gym ball drawing "SANDAR GYM BALL" -> "MASIH SAKIT? STOP" stamp.
- Bahu: "SHOULDER": 10KG crossed out -> 5KG -> crossed out -> STOP stamp (weight plate clank).
- Pro / Urban / Periksa: "JUMPA PROFESIONAL", the logo plate with JOHOR BAHRU and SEDIA MEMBANTU, then a checklist
  "PERIKSA DULU" / "RETURN TO SPORT / GYM".
- Closing: "TRAIN HARD" + "TRAIN SMART" (underlined), end card "TRAIN SMART!" with brand, WhatsApp, location.
- Transition at every clip change: a whip zoom (the frame blurs and zooms out, the next one zooms in sharp) with a swoosh.
  Jump cuts inside a clip alternate a 1.00 / 1.06 punch-in.
Palette: board #F8F9F7, frame silver, marker black #1B1F24, red #D62828, blue #1F5FBF, green #1E8E3E, magnet yellow #FFC300.
Fonts (not used before): Lilita One (board writing; v3, replacing Permanent Marker for legibility), Andika (captions and small text).

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, re, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
CX = 518            # 0.48 W
CY0, CH = 300, 270  # card top / height
CAPY = 590          # caption top
CW = 720            # cards/captions span x 158-878 (all above y 840)


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
# P4 runs to 19.50: "sakit" ends with a soft "-kit tu" burst at 19.34-19.44 (cut at 19.32 Whisper heard "satu").
# every piece ends 0.15-0.25 s after her last word has fully died away (40 ms RMS < -55 dB), so no sentence is clipped
# by the cut or the whip zoom; clip changes also get a short silent pre-roll on the incoming clip (E2, E3).
# "Kami sedia membantu anda." (WA0017 8.04-9.5) is left out: E2 says the same ("akan bantu anda") and it keeps us < 60 s.
EDIT = [("P1", "WA0048", 0.66, 4.52), ("P2", "WA0048", 4.98, 7.02), ("P3", "WA0048", 9.08, 13.42), ("P4", "WA0048", 13.62, 19.50),
        ("P5a", "WA0048", 20.20, 26.46), ("P5b", "WA0048", 26.70, 33.68),
        ("P7a", "WA0048", 34.10, 39.16), ("P7b", "WA0048", 39.30, 42.02), ("P7c", "WA0048", 42.18, 45.62),
        ("P8", "WA0048", 57.46, 60.88),
        ("E1a", "WA0017", 4.30, 6.24), ("E1b", "WA0017", 6.44, 8.02),
        ("E2", "WA0019", 0.08, 5.06),
        ("E3", "WA0018", 0.30, 4.64)]
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b in EDIT:
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(b - a)); t += b - a; ORDER.append(k)
BODY = r(t)
END = 3.1
HOLD = 0.6          # a card whose last beat lands at a cut stays this long into the next piece
TOTAL = r(BODY + END)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}
TRANS = [k for i, k in enumerate(ORDER) if i > 0 and SEG[k]["clip"] != SEG[ORDER[i - 1]]["clip"]]


def film(k, src):
    return r(S[k] + src - SEG[k]["src"])


T = dict(
    sakit=film("P1", 1.94), gym=film("P1", 3.04), yes=film("P2", 5.66), no=film("P2", 6.58),
    penting=film("P3", 9.12), movement=film("P3", 11.00), medicine=film("P3", 12.14),
    modify=film("P4", 14.90), beban=film("P4", 17.60), sakit4=film("P4", 19.08),
    lutut=film("P5a", 21.46), squat=film("P5a", 22.68), boleh=film("P5a", 22.96), ball=film("P5a", 25.54),
    sandar=film("P5b", 27.06), tengok=film("P5b", 29.94), sakit5=film("P5b", 31.96), stop1=film("P5b", 33.18),
    shoulder=film("P7a", 35.94), kg10=film("P7a", 37.00), sakit7=film("P7a", 38.54), kg5=film("P7b", 39.92),
    taksakit=film("P7b", 41.00), kg5b=film("P7c", 42.82), sakit7c=film("P7c", 43.80), stop2=film("P7c", 45.06),
    maknanya=film("P8", 57.50), pro=film("P8", 59.90),
    jb=film("E1a", 5.30), urban=film("E1b", 6.80),
    periksa=film("E2", 0.28), ret=film("E2", 2.98), gymE=film("E2", 4.48),
    hard=film("E3", 2.78), smart=film("E3", 4.04),
)

# captions: one composition per run; chunk start = source time
CAP_RUNS = {
    "a": ("P1", "P2", [("P1", 0.66, "Ramai orang tanya saya,"),
                       ("P1", 1.40, "\u201cSaya ada <em>sakit</em>, boleh tak saya pergi <em>gym</em> untuk buat senaman?\u201d"),
                       ("P2", 4.98, "The answer is <em>yes</em> and <em>no</em>.")]),
    "b": ("P3", "P4", [("P3", 9.08, "Tapi penting pergi gym sebab"), ("P3", 10.90, "<em>movement is the best medicine</em> for the body."),
                       ("P4", 13.62, "Tapi kita kena tahu macam mana <em>modify</em> exercises itu"),
                       ("P4", 16.30, "supaya tak rasa <em>beban</em> dekat tempat yang sakit.")]),
    "c": ("P5a", "P5b", [("P5a", 20.32, "Katakan saya ada sakit dekat <em>lutut</em>,"), ("P5a", 21.90, "boleh tak saya buat <em>squat</em>?"),
                         ("P5a", 22.96, "Boleh juga, tapi dengan <em>modify</em>, pakai <em>gym ball</em>."),
                         ("P5b", 26.70, "Mungkin kita sandar dekat gym ball, kita boleh squat."),
                         ("P5b", 28.86, "Tapi itu pun tengok, kalau saya guna gym ball pun"),
                         ("P5b", 31.54, "saya rasa sakit, then you have to <em>stop</em>.")]),
    "d": ("P7a", "P7c", [("P7a", 34.10, "Katakan saya angkat berat untuk <em>shoulder</em>,"), ("P7a", 36.28, "katakan <em>10kg</em> saya rasa sakit,"),
                         ("P7b", 39.30, "kita turunkan <em>5kg</em>, mungkin tak rasa sakit."), ("P7c", 42.18, "Kalau 5kg pun rasa sakit,"),
                         ("P7c", 44.32, "then we have to <em>stop</em>.")]),
    "e": ("P8", "E3", [("P8", 57.46, "So maknanya kita kena pergi tengok <em>orang profesional</em>."),
                       ("E1a", 4.30, "Kalau anda berada di <em>Johor Bahru</em>,"), ("E1b", 6.44, "datang ke <em>Urban Sports &amp; Rehab Centre</em>."),
                       ("E2", 0.18, "Kita <em>periksa</em> dulu dan akan bantu anda"),
                       ("E2", 2.54, "untuk <em>return to sport</em> atau ke gym."), ("E3", 0.40, "So remember, not just <em>train hard</em>,"),
                       ("E3", 3.30, "but <em>train smart</em>.")]),
}

# ------------------------------------------------------------------ look
BK, RD, BL, GR, YL = "#1B1F24", "#D62828", "#1F5FBF", "#1E8E3E", "#FFC300"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("PM", "lilita-one", (400,)), ("AN", "andika", (400, 700))) for w in ws)
BASE_CSS = f"""
    .pm {{ font-family: 'PM', sans-serif; font-weight: 400; }}
    .an {{ font-family: 'AN', sans-serif; font-weight: 700; }}
    .cd {{ position: absolute; left: {CX - CW // 2}px; top: {CY0}px; width: {CW}px; height: {CH}px; border-radius: 10px; overflow: visible;
          background: linear-gradient(160deg, #FFFFFF 0%, #F1F3F1 55%, #E8EBE8 100%); border: 10px solid #B8BEC4;
          box-shadow: inset 0 0 0 2px #E1E5E8, 0 0 0 2px #8D949B, 0 16px 34px rgba(0,0,0,0.4); padding: 14px 22px; opacity: 0; color: {BK}; }}
    .mg {{ position: absolute; top: -18px; width: 30px; height: 30px; border-radius: 50%; background: radial-gradient(circle at 35% 35%, #FFE680, {YL} 55%, #C99A00);
          box-shadow: 0 3px 6px rgba(0,0,0,0.35); }}
    .wr {{ clip-path: inset(0 100% 0 0); }}
    .stamp {{ position: absolute; padding: 6px 18px 2px; border: 6px solid {RD}; border-radius: 12px; color: {RD}; font-size: 64px; line-height: 1;
             white-space: nowrap; transform: rotate(-10deg); opacity: 0; background: rgba(255,255,255,0.85); }}
"""
MAGNETS = '<i class="mg" style="left: 40px;"></i><i class="mg" style="right: 40px;"></i>'


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; color: {BK}; }}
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


def card_in(sel, at):     # the board drops onto its magnets
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, y: -50, rotation: -2 }}, '
            f'{{ opacity: 1, y: 0, rotation: 0, duration: 0.36, ease: "back.out(2)" }}, {r(max(0.02, at))});')


def write(sel, at, d=0.45):   # marker write-on, left to right
    return (f'    tl.fromTo("{sel}", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: {d}, ease: "none" }}, '
            f'{r(max(0.02, at))});')


def pop_in(sel, at, s0=0.4):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2.6)" }}, {r(max(0.02, at))});'


def stamp(sel, at):
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, scale: 2.2 }}, {{ opacity: 1, scale: 1, duration: 0.16, ease: "power4.in" }}, {r(at)});\n'
            f'    tl.to("{sel}", {{ keyframes: [{{ x: 6, duration: 0.04 }}, {{ x: -5, duration: 0.05 }}, {{ x: 0, duration: 0.05 }}] }}, {r(at + 0.16)});')


def strike(sel, at, d=0.22):   # marker line through a word
    return f'    tl.fromTo("{sel}", {{ scaleX: 0, rotation: -6 }}, {{ scaleX: 1, rotation: -6, duration: {d}, ease: "power2.out" }}, {r(at)});'


def out(sel, at, d=0.16):
    return f'    tl.to("{sel}", {{ opacity: 0, duration: {d}, ease: "power2.in" }}, {r(at)});'


STRIKE_CSS = f".sk {{ position: relative; display: inline-block; }} .sk b {{ position: absolute; left: -8px; right: -8px; top: 48%; height: 9px; border-radius: 5px; background: {RD}; transform-origin: 0 50%; }}"
TICK = f'<svg width="70" height="60" viewBox="0 0 70 60"><path d="M8 32 L26 50 L62 8" fill="none" stroke="{GR}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS = f'<svg width="60" height="60" viewBox="0 0 60 60"><path d="M10 10 L50 50 M50 10 L10 50" fill="none" stroke="{RD}" stroke-width="11" stroke-linecap="round"/></svg>'

# ================================================================== 1. HOOK: SAKIT... BOLEH PERGI GYM?  YES / NO
F = 0.0
add("hook", 0, S["P3"] + HOLD, f"""
    #hk {{ text-align: center; }}
    #hk .q {{ font-size: 56px; line-height: 1.05; white-space: nowrap; }}
    #hk .q b {{ font-weight: 400; color: {BL}; }}
    #hk .yn {{ margin-top: 22px; display: flex; justify-content: center; gap: 46px; }}
    #hk .yn div {{ display: flex; align-items: center; gap: 8px; font-size: 96px; line-height: 1; opacity: 0; }}
    #hk #y {{ color: {GR}; }}
    #hk #n {{ color: {RD}; }}
    #hk .an2 {{ position: absolute; left: 0; right: 0; top: 108px; font-size: 38px; color: #3F454D; opacity: 0; }}
""", f"""
    <div class="cd" id="hk">{MAGNETS}<div class="q pm wr" id="q1">SAKIT... BOLEH PERGI <b>GYM?</b></div>
      <div class="yn"><div class="pm" id="y">YES {TICK}</div><div class="pm" id="n">NO {CROSS}</div></div></div>
""", f"""
{card_in("#hk", 0.04)}
{write("#q1", T['sakit'] - F - 0.3, 0.7)}
{pop_in("#y", T['yes'] - F - 0.1)}
{pop_in("#n", T['no'] - F - 0.1)}
""")

# ================================================================== 2. MOVEMENT IS THE BEST MEDICINE (capsule)
F = S["P3"]
CAPS = (f'<svg width="150" height="70" viewBox="0 0 150 70"><rect x="4" y="6" width="142" height="58" rx="29" fill="#fff" stroke="{BK}" stroke-width="6"/>'
        f'<path d="M75 6 L46 6 A29 29 0 0 0 46 64 L75 64 Z" fill="{RD}" stroke="{BK}" stroke-width="6"/></svg>')
add("ubat", F, E_["P3"], f"""
    #ub {{ text-align: center; }}
    #ub .l1 {{ font-size: 60px; line-height: 1; color: {BL}; }}
    #ub .l2 {{ margin-top: 10px; font-size: 56px; line-height: 1.0; white-space: nowrap; }}
    #ub .l2 b {{ font-weight: 400; color: {RD}; }}
    #ub .cp {{ margin-top: 12px; display: inline-flex; align-items: center; gap: 18px; font-size: 44px; opacity: 0; }}
""", f"""
    <div class="cd" id="ub">{MAGNETS}<div class="l1 pm wr" id="u1">GERAK = MOVEMENT</div>
      <div class="l2 pm wr" id="u2">IS THE <b>BEST MEDICINE</b></div>
      <div class="cp pm" id="u3">{CAPS}<span>FOR THE BODY</span></div></div>
""", f"""
{card_in("#ub", HOLD + 0.05)}
{write("#u1", T['movement'] - F - 0.5, 0.45)}
{write("#u2", T['movement'] - F + 0.25, 0.6)}
{pop_in("#u3", T['medicine'] - F - 0.45, 0.5)}
    tl.to("#u3 svg", {{ rotation: 12, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {r(T['medicine'] - F + 0.1)});
""")

# ================================================================== 3. MODIFY EXERCISE -> TAK BEBANKAN TEMPAT SAKIT
F = S["P4"]
DB = (f'<svg width="150" height="70" viewBox="0 0 150 70"><rect x="10" y="12" width="20" height="46" rx="5" fill="{BK}"/><rect x="30" y="20" width="12" height="30" rx="3" fill="{BK}"/>'
      f'<rect x="42" y="30" width="66" height="10" fill="{BK}"/><rect x="108" y="20" width="12" height="30" rx="3" fill="{BK}"/><rect x="120" y="12" width="20" height="46" rx="5" fill="{BK}"/></svg>')
add("modify", F, E_["P4"], f"""
    #md {{ text-align: center; }}
    #md .h {{ display: flex; align-items: center; justify-content: center; gap: 18px; font-size: 68px; line-height: 1; color: {BL}; }}
    #md .h svg {{ opacity: 0; }}
    #md .l2 {{ margin-top: 26px; font-size: 46px; line-height: 1; white-space: nowrap; }}
    #md .l2 b {{ font-weight: 400; color: {RD}; }}
    #md .ok {{ display: inline-block; vertical-align: -14px; opacity: 0; }}
""", f"""
    <div class="cd" id="md">{MAGNETS}<div class="h pm">{DB}<span class="wr" id="m1" data-layout-allow-safe-zone>MODIFY EXERCISE</span></div>
      <div class="l2 pm"><span class="wr" id="m2">TAK BEBANKAN <b>TEMPAT SAKIT</b></span> <span class="ok" id="m3">{TICK}</span></div></div>
""", f"""
{card_in("#md", 0.04)}
{pop_in("#md .h svg", T['modify'] - F - 0.4, 0.5)}
{write("#m1", T['modify'] - F - 0.2, 0.55)}
{write("#m2", T['beban'] - F - 0.4, 0.7)}
{pop_in("#m3", T['sakit4'] - F - 0.1, 0.4)}
""")

# ================================================================== 4. LUTUT: SQUAT? -> MODIFY (gym ball) -> STOP
F = S["P5a"]
BALL = (f'<svg width="120" height="120" viewBox="0 0 120 120"><circle cx="60" cy="60" r="52" fill="{BL}" stroke="{BK}" stroke-width="5"/>'
        f'<path d="M14 46 Q60 70 106 46 M20 86 Q60 60 100 86" fill="none" stroke="#fff" stroke-width="5" opacity="0.7"/></svg>')
add("lutut", F, S["P7a"] + HOLD, f"""
    #lt .h {{ font-size: 60px; line-height: 1; white-space: nowrap; }}
    #lt .h b {{ font-weight: 400; color: {BL}; }}
    #lt .r2 {{ margin-top: 16px; display: flex; align-items: center; gap: 20px; }}
    #lt .bk {{ display: flex; align-items: center; gap: 4px; font-size: 54px; color: {GR}; opacity: 0; }}
    #lt .bl {{ display: flex; align-items: center; gap: 14px; opacity: 0; }}
    #lt .bl span {{ font-size: 42px; line-height: 1.02; }}
    #lt .q2 {{ position: absolute; left: 22px; bottom: 16px; font-size: 36px; color: #3F454D; opacity: 0; }}
    #lt .stamp {{ right: 26px; bottom: 26px; }}
""", f"""
    <div class="cd" id="lt">{MAGNETS}<div class="h pm wr" id="l1">SAKIT LUTUT &#8594; <b>SQUAT?</b></div>
      <div class="r2"><div class="bk pm" id="l2">{TICK}BOLEH</div>
        <div class="bl pm" id="l3">{BALL}<span>MODIFY:<br>SANDAR GYM BALL</span></div></div>
      <div class="q2 an" id="l4">Masih sakit?</div>
      <div class="stamp pm" id="l5" data-layout-allow-overlap>STOP!</div></div>
""", f"""
{card_in("#lt", 0.04)}
{write("#l1", T['lutut'] - F - 0.4, 0.75)}
{pop_in("#l2", T['boleh'] - F - 0.05)}
{pop_in("#l3", T['ball'] - F - 0.5, 0.6)}
    tl.to("#l3 svg", {{ rotation: 360, duration: 1.2, ease: "power2.out" }}, {r(T['sandar'] - F - 0.2)});
    tl.fromTo("#l4", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {r(T['tengok'] - F)});
{stamp("#l5", T['stop1'] - F - 0.08)}
""")

# ================================================================== 5. BAHU: 10KG x -> 5KG -> x -> STOP
F = S["P7a"]
add("bahu", F, S["P8"] + HOLD, f"""
    {STRIKE_CSS}
    #bh .h {{ font-size: 60px; line-height: 1; color: {BL}; }}
    #bh .rw {{ margin-top: 20px; display: flex; align-items: center; gap: 40px; }}
    #bh .kg {{ font-size: 96px; line-height: 1; opacity: 0; }}
    #bh .ar {{ font-size: 60px; color: #3F454D; opacity: 0; }}
    #bh .stamp {{ right: 26px; bottom: 26px; }}
""", f"""
    <div class="cd" id="bh">{MAGNETS}<div class="h pm wr" id="b1">ANGKAT BERAT: SHOULDER</div>
      <div class="rw"><div class="kg pm sk" id="k10">10KG<b id="s10"></b></div><div class="ar pm" id="ar">&#8594;</div>
        <div class="kg pm sk" id="k5">5KG<b id="s5"></b></div></div>
      <div class="stamp pm" id="b5" data-layout-allow-overlap>STOP!</div></div>
""", f"""
{card_in("#bh", HOLD + 0.05)}
{write("#b1", HOLD + 0.3, 0.7)}
{pop_in("#k10", T['kg10'] - F - 0.1, 0.6)}
{strike("#s10", T['sakit7'] - F)}
{pop_in("#ar", T['kg5'] - F - 0.5, 0.6)}
{pop_in("#k5", T['kg5'] - F - 0.1, 0.6)}
{strike("#s5", T['sakit7c'] - F)}
{stamp("#b5", T['stop2'] - F - 0.08)}
""")

# ================================================================== 6. JUMPA PROFESIONAL
F = S["P8"]
add("pro", F, E_["P8"], f"""
    #pr {{ text-align: center; }}
    #pr .h {{ margin-top: 30px; font-size: 58px; line-height: 1.05; white-space: nowrap; }}
    #pr .h b {{ font-weight: 400; color: {GR}; }}
    #pr .s {{ margin-top: 18px; font-size: 42px; color: #3F454D; opacity: 0; }}
""", f"""
    <div class="cd" id="pr">{MAGNETS}<div class="h pm wr" id="p1">JUMPA <b>PROFESIONAL</b></div>
      <div class="s an" id="p2">bila masih sakit</div></div>
""", f"""
{card_in("#pr", HOLD + 0.05)}
{write("#p1", HOLD + 0.3, 0.8)}
    tl.fromTo("#p2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {r(T['pro'] - F - 0.8)});
""")

# ================================================================== 7. URBAN, JOHOR BAHRU, SEDIA MEMBANTU
F = S["E1a"]
add("urban", F, E_["E1b"], f"""
    #ur {{ text-align: center; }}
    #ur .jb {{ font-size: 56px; line-height: 1; color: {BL}; }}
    #ur .pl {{ margin: 18px auto 0; display: inline-flex; align-items: center; gap: 16px; padding: 8px 22px 8px 10px; border-radius: 12px; background: #fff;
              border: 4px solid {BK}; opacity: 0; }}
    #ur .pl img {{ width: 72px; height: 72px; }}
    #ur .pl span {{ text-align: left; font-size: 40px; line-height: 1.04; color: {GR}; }}
""", f"""
    <div class="cd" id="ur">{MAGNETS}<div class="jb pm wr" id="r1">DI JOHOR BAHRU?</div>
      <div class="pl pm" id="r2"><img src="assets/logo_urban.png" alt=""><span>URBAN SPORTS<br>&amp; REHAB CENTRE</span></div></div>
""", f"""
{card_in("#ur", 0.04)}
{write("#r1", T['jb'] - F - 0.4, 0.5)}
{pop_in("#r2", T['urban'] - F - 0.2, 0.6)}
""")

# ================================================================== 8. PERIKSA DULU -> RETURN TO SPORT / GYM (checklist)
F = S["E2"]
add("periksa", F, E_["E2"], f"""
    #pk .rw {{ margin-top: 18px; display: flex; align-items: center; gap: 18px; font-size: 50px; line-height: 1; white-space: nowrap; }}
    #pk .rw:first-child {{ margin-top: 30px; }}
    #pk .bx {{ position: relative; flex: none; width: 58px; height: 58px; border: 6px solid {BK}; border-radius: 8px; }}
    #pk .bx svg {{ position: absolute; left: -2px; top: -14px; opacity: 0; }}
    #pk .rw b {{ font-weight: 400; color: {BL}; }}
""", f"""
    <div class="cd" id="pk">{MAGNETS}<div class="rw pm"><div class="bx" id="x1">{TICK}</div><span class="wr" id="t1">PERIKSA DULU</span></div>
      <div class="rw pm"><div class="bx" id="x2">{TICK}</div><span class="wr" id="t2">RETURN TO <b>SPORT / GYM</b></span></div></div>
""", f"""
{card_in("#pk", 0.04)}
{write("#t1", T['periksa'] - F - 0.05, 0.45)}
{pop_in("#x1 svg", T['periksa'] - F + 0.5, 0.3)}
{write("#t2", T['ret'] - F - 0.1, 0.6)}
{pop_in("#x2 svg", T['gymE'] - F - 0.1, 0.3)}
""")

# ================================================================== 9. TRAIN HARD + TRAIN SMART
F = S["E3"]
add("smart", F, BODY + 0.5, f"""
    #sm {{ text-align: center; }}
    #sm .l1 {{ margin-top: 10px; font-size: 58px; line-height: 1; color: #3F454D; }}
    #sm .l2 {{ position: relative; display: inline-block; margin-top: 16px; font-size: 88px; line-height: 1; color: {GR}; opacity: 0; }}
    #sm .l2 i {{ position: absolute; left: 0; right: 0; bottom: -14px; height: 10px; border-radius: 5px; background: {RD}; transform-origin: 0 50%; }}
""", f"""
    <div class="cd" id="sm">{MAGNETS}<div class="l1 pm wr" id="h1">NOT JUST TRAIN HARD...</div>
      <div class="l2 pm" id="h2">TRAIN SMART!<i id="h3"></i></div></div>
""", f"""
{card_in("#sm", 0.04)}
{write("#h1", 0.25, 0.7)}
{pop_in("#h2", film("E3", 3.20) - F, 0.5)}
    tl.fromTo("#h3", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.3, ease: "power2.out" }}, {r(T['smart'] - F + 0.1)});
""")

# ================================================================== 10. CAPTIONS (y 590-712)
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
        body.append(f'    <div class="cpn an" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 10, clipPath: "inset(0 0 100% 0)" }}, {{ y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps_{name}", a0, a1, f"""
    .cpn {{ position: absolute; left: {CX - CW // 2}px; top: {CAPY}px; width: {CW}px; text-align: center; opacity: 0; }}
    .cpn span {{ display: inline-block; max-width: {CW}px; padding: 8px 22px 10px; border-radius: 10px; background: rgba(27,31,36,0.9);
                 font-size: 42px; line-height: 1.14; color: #fff; box-shadow: 0 8px 18px rgba(0,0,0,0.3); }}
    .cpn em {{ font-style: normal; color: {YL}; }}
""", "\n".join(body), "\n".join(js), z=8)

# ================================================================== 11. END CARD (a full whiteboard)
add("endcard", BODY, TOTAL, f"""
    #bg {{ position: absolute; inset: 0; background: linear-gradient(160deg, #FFFFFF 0%, #EEF1EE 60%, #E3E7E3 100%); }}
    #fr {{ position: absolute; inset: 0; border: 26px solid #B8BEC4; box-shadow: inset 0 0 0 4px #8D949B; }}
    .ec {{ position: absolute; left: {CX - 330}px; width: 660px; text-align: center; color: {BK}; }}
    #e1 {{ top: 330px; font-size: 96px; line-height: 1; color: {GR}; white-space: nowrap; }}
    #e1u {{ position: absolute; left: {CX - 300}px; top: 436px; width: 600px; height: 14px; border-radius: 7px; background: {RD}; transform-origin: 0 50%; }}
    #e2 {{ top: 482px; font-size: 48px; line-height: 1.1; white-space: nowrap; }}
    #e3 {{ top: 620px; opacity: 0; }}
    #e3 span {{ display: inline-flex; align-items: center; gap: 16px; padding: 12px 28px 10px 14px; border-radius: 14px; background: #fff; border: 4px solid {BK};
                color: {GR}; font-size: 36px; line-height: 1.06; text-align: left; }}
    #e3 img {{ width: 78px; height: 78px; }}
    #e4 {{ top: 768px; opacity: 0; }}
    #e4 span {{ display: inline-block; padding: 16px 30px 12px; border-radius: 14px; background: {YL}; color: {BK}; font-size: 40px; line-height: 1; white-space: nowrap; }}
    #e5 {{ top: 870px; font-size: 32px; line-height: 1.3; color: #444B54; opacity: 0; }}
""", f"""
    <div id="bg"></div><div id="fr"></div>
    <div class="ec pm wr" id="e1">TRAIN SMART!</div><div id="e1u"></div>
    <div class="ec pm wr" id="e2">Sakit? Modify, jangan paksa.</div>
    <div class="ec pm" id="e3"><span><img src="assets/logo_urban.png" alt="">URBAN SPORTS<br>&amp; REHAB CENTRE</span></div>
    <div class="ec pm" id="e4"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec an" id="e5">Taman Mount Austin, Johor Bahru<br>link di bio</div>
""", f"""
    tl.fromTo("#bg, #fr", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0.45);
{write("#e1", 0.55, 0.45)}
    tl.fromTo("#e1u", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.25, ease: "power2.out" }}, 0.95);
{write("#e2", 0.75, 0.45)}
    tl.fromTo("#e3", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "back.out(2)" }}, 0.9);
    tl.fromTo("#e4", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 1.0);
    tl.fromTo("#e5", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.85);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), few and quiet
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("write", T["sakit"] - 0.3, 0.10), ("check", T["yes"] - 0.05, 0.10), ("denied", T["no"] - 0.05, 0.05),
        ("write", T["movement"] - 0.5, 0.08), ("pop", T["medicine"] + 0.2, 0.06),
        ("write", T["modify"] - 0.2, 0.08), ("check", T["sakit4"] - 0.1, 0.08),
        ("write", T["lutut"] - 0.4, 0.08), ("check", T["boleh"], 0.08), ("pop", T["ball"] - 0.5, 0.06), ("plate", T["stop1"], 0.07),
        ("write", T["shoulder"] - 0.9, 0.08), ("tap", T["kg10"] - 0.1, 0.08), ("check", T["sakit7"], 0.07), ("tap", T["kg5"] - 0.1, 0.08),
        ("check", T["sakit7c"], 0.07), ("plate", T["stop2"], 0.07),
        ("write", T["maknanya"] + 0.2, 0.08), ("pop", T["urban"] - 0.2, 0.06),
        ("check", T["periksa"] + 0.5, 0.08), ("check", T["gymE"] - 0.1, 0.08), ("ping", T["smart"] - 0.1, 0.05)]
CUES += [("swipe", S[k] - 0.04, 0.08) for k in TRANS]   # lands in the gap, after her last word
CUES += [("whoosh_a", BODY + 0.4, 0.10), ("write", BODY + 0.6, 0.08)]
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
OX, OY = 520, 850      # punch-in origin: top of her head
WZ = 0.18              # whip zoom in
WZO = 0.12             # whip zoom out: short, and only inside the silent tail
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
    if k in TRANS:     # whip zoom in
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.25, filter: "blur(10px) brightness(1.4)" }}, {{ scale: 1, filter: "blur(0px) brightness(1)", '
                  f'duration: {WZ}, ease: "power3.out" }}, {s["start"]});')
    if i < len(ORDER) - 1 and ORDER[i + 1] in TRANS:   # whip zoom out
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1, filter: "blur(0px) brightness(1)" }}, {{ scale: 1.25, filter: "blur(10px) brightness(1.4)", duration: {WZO}, ease: "power3.in", immediateRender: false }}, {r(s["start"] + s["dur"] - WZO)});')
    if i == len(ORDER) - 1:
        js.append(f'tl.fromTo("#w{i}", {{ filter: "brightness(1)" }}, {{ filter: "brightness(1.6)", duration: 0.25, ease: "power2.in", immediateRender: false }}, {r(s["start"] + s["dur"] - 0.25)});')

QUIET = 0.022   # Take a Chance is about -8 LUFS: 0.022 puts it near -41 LUFS under a -13 LUFS voice
pts_ = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.3), "v": 0.3}, {"t": r(TOTAL - 0.9), "v": 0.3}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts_}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/chance.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #F1F3F1; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #F1F3F1; }}
      .vw, .pi {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      .vw {{ z-index: 1; }}
      .pi video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 12px; background: #fff; border: 3px solid #B8BEC4; }}
      #wm {{ position: absolute; left: 600px; top: 1700px; z-index: 10; font: 400 44px PM, sans-serif; color: rgba(255,255,255,0.6); letter-spacing: 0.2em; }}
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

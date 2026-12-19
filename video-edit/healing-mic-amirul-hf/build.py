"""HyperFrames project generator: The Healing Mic short "Dari wheelchair, sekarang dah boleh jalan" (Amirul, sports therapist).

Source (Drive 10Cw3Vd4r8oJLa93jN74a-yIYLFUPrqk2, "podcast sports therapist"): IMG_9814.MOV (17:28) + IMG_9815.MOV (10:15),
iPhone 4K HEVC portrait (2160x3840 after the -90 rotation), HLG / Dolby Vision 8.4, one handheld camera on a podcast set in
front of the clinic banners. Host: Puga (physiotherapist, blue scrubs). Guest: Amirul (sports therapist, black scrubs).
Episode: "Kenali sports therapist kami": his background, why sports therapy, coaches vs therapists, injuries in his own
football team, advice for students, sport massage (IMG_9814); the patients that touched him (an ACL badminton patient, a
stroke uncle), almost giving up, the weightlifter who lost a hand, rapid-fire questions (IMG_9815).

This short: the stroke uncle (IMG_9815 149.6-220.2 s). Strongest hook: "Daripada dulu sekarang datang dengan wheelchair
je, sekarang dah boleh jalan." It is moved to the front and cut out of its place in the story, so nothing repeats.
Transcript (faster-whisper large-v3, BM), story order:
  "Dia seorang uncle, dia kena stroke. So first time dia datang, dia pun datang dengan wheelchair. Tangan dia tak boleh
  gerak langsung. Kaki dia boleh gerak sikit je. Memang jalan memang tak boleh langsung. [Memang buah(?) dia kata] Memang
  setiap hari kena angkat nak mandikan semua kan. So dia dah 2 tahun kena stroke. Dia dah buat macam-macam rawatan lah. So
  ada perubahan tapi tak banyak. [So datang sini(?)] Dia datang hari-hari. Seminggu 5 kali, Isnin (Whisper "Ismail")
  sampai Jumaat [dia datang hari-hari]. So sekarang dah 2 bulan lebih dia datang. [hook] Walaupun tak boleh jalan macam
  normal lagi, tapi at least dah boleh berjalan, pakai tongkat. [So sekarang dia datang pakai wheelchair(?). So saya
  tengok dia punya progress pun masuk.] And then dia punya wife pun, dia punya family members pun, dia pun sendiri happy
  dengan progress. So itulah yang seronok lah untuk kita tengok patient kita punya progress. [Especially ... sangat
  happy lah.] Ada banyak lagi tapi yang ni yang paling menyentuh hati lah."
  [..] = cut. "Memang buah dia kata" is unclear (maybe "bini dia kata"); "So sekarang dia datang pakai wheelchair"
  contradicts the story (probably "tak pakai"), so both are left out. "So datang sini" (176.1-177.4) is too faint to
  transcribe on its own and is cut. The second "dia datang hari-hari" (a repeat) is cut.

Edit (48.5 s + 3.8 s end card): pauses over 0.45 s are cut (jump cuts with an alternating 1.00/1.08 punch-in); every
piece and every joined run was transcribed again (concat_check): all words whole.

Framing (MediaPipe selfie_multiclass head union, 4 fps, on the 1080x1920 proxy):
- two-shot (P3-P7, Puga left, Amirul right): heads y 315-756, full width.
- Amirul close-up (all other pieces): head x 340-990, y 30-830 (the pan in P8 included).
So every graphic sits in the chest band y 870-1382 (under the chins, inside the TikTok safe zone): cards and chips
y 870-1150, kinetic captions y 1175-1345. Healing Mic badge top-left at (112, 214), clear of the heads (x >= 340).

Look (same family as the Healing Mic ACL shorts): Inter Display Black, word-by-word kinetic captions (white with a black
outline, key words in coloured boxes), navy glass cards with a green label, solid chips with icons, name tag with a green
bar, round Healing Mic badge, thin progress bar, end card with the Healing Mic logo and WhatsApp.
Palette from the Healing Mic logo: blue #104E8C, green #2E8B2C (darker than the logo green so white text passes 3:1),
navy #0A1C36, yellow #FFD23F, red #D93030, white.
Music: Lasting Hope (Kevin MacLeod, CC BY 4.0), its ending lands on the end card. Podcast shorts get the music fairly loud,
but under the voice (voice about -13 LUFS, music bed about -27 LUFS).
SFX: the house Sonniss GDC set (whoosh, swipe, pop, tap, confirm, success, ping), few and quiet.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, re, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920
CX = 518            # 0.48 W
CW = 788            # text width: x 124-912 (0.115-0.845 W), above y 840 only
LX, LW = 124, 652   # below y 840 (TikTok like/share column): x 124-776


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ voice pieces (IMG_9815 source times), film timeline
PROXY_OFF = 148.0   # P15.mp4 = IMG_9815 148.0-222.1 s
EDIT = [("P1", 184.95, 186.35), ("P2", 186.59, 189.10),                                   # hook
        ("P3", 149.56, 151.36), ("P4", 151.70, 154.42), ("P5", 154.70, 156.50), ("P6", 157.04, 158.60),
        ("P7", 158.90, 163.95),                                                            # two-shot
        ("P8", 165.64, 169.30), ("P9", 169.72, 174.24), ("P10", 174.64, 176.03),
        ("P11", 177.76, 181.55), ("P12", 182.70, 184.75), ("P13", 189.20, 192.88),
        ("P14", 196.74, 202.56), ("P15", 203.12, 206.38), ("P16", 216.65, 220.22)]
SEG, ORDER, t = {}, [], 0.0
for k, a, b in EDIT:
    SEG[k] = dict(src=a, end=b, start=r(t), dur=r(b - a)); t += b - a; ORDER.append(k)
BODY = r(t)
END = 3.8
TOTAL = r(BODY + END)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}
TWO = {"P3", "P4", "P5", "P6", "P7"}
# cuts that skip content (not just a pause) get a zoom-blur flash and a swipe
STORY_CUTS = {"P3", "P8", "P11", "P13", "P14", "P16"}


def piece_of(src):
    return next((k for k in ORDER if SEG[k]["src"] - 0.06 <= src < SEG[k]["end"]), None)


def film(src, k=None):
    k = k or piece_of(src)
    return r(S[k] + src - SEG[k]["src"])


# ------------------------------------------------------------------ words (first pass, source times) -> film
FIX = {"Ismail": "Isnin", "strok.": "stroke.", "elit": "at least"}
RAW = json.load(open(os.path.join(HERE, "words.json")))
WORDS = []
for k in ORDER:
    a, b = SEG[k]["src"], SEG[k]["end"]
    for w in RAW:
        mid = (w["s"] + min(w["e"], w["s"] + 0.5)) / 2
        if a <= mid < b:
            WORDS.append(dict(w=FIX.get(w["w"], w["w"]), s=film(max(w["s"], a), k), k=k, src=w["s"]))
# the first pass hears "at least" as one stretched word; "pakai tongkat" sits at the end of P13
for w in WORDS:
    if w["w"] == "at":
        w["w"] = "at least"
WORDS = [w for w in WORDS if w["w"] != "least"]


def T(word, near):
    """film time of `word` (source time near `near`)"""
    c = [w for w in WORDS if w["w"].lower().strip(".,?") == word and abs(w["src"] - near) < 0.6]
    assert c, (word, near)
    return min(c, key=lambda w: abs(w["src"] - near))["s"]


# key words get a coloured box (bg, fg)
NAVY, BLUE, GREEN, YEL, RED, WH = "#0A1C36", "#104E8C", "#2E8B2C", "#FFD23F", "#D93030", "#FFFFFF"
EMPH = {"wheelchair": (RED, WH), "jalan": (GREEN, WH), "stroke": (RED, WH), "stroke.": (RED, WH), "langsung": (RED, WH),
        "angkat": (YEL, NAVY), "tahun": (YEL, NAVY), "banyak": (RED, WH), "hari-hari": (YEL, NAVY), "5": (YEL, NAVY),
        "bulan": (GREEN, WH), "berjalan": (GREEN, WH), "berjalan,": (GREEN, WH), "tongkat": (GREEN, WH), "happy": (GREEN, WH),
        "progress": (GREEN, WH), "progress.": (GREEN, WH), "menyentuh": (RED, WH), "hati": (RED, WH)}

# ------------------------------------------------------------------ look
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}') format('opentype'); font-weight: {w}; font-display: block; }}"
    for fam, f, w in (("IDB", "InterDisplay-Black.otf", 900), ("IDX", "InterDisplay-ExtraBold.otf", 800), ("IB", "Inter-Bold.otf", 700)))
BASE_CSS = f"""
    .bk {{ font-family: 'IDB', sans-serif; font-weight: 900; }}
    .xb {{ font-family: 'IDX', sans-serif; font-weight: 800; }}
    .bd7 {{ font-family: 'IB', sans-serif; font-weight: 700; }}
    .cd {{ position: absolute; left: {LX}px; width: {LW}px; border-radius: 24px; background: rgba(10,28,54,0.88); opacity: 0;
          box-shadow: 0 18px 40px rgba(0,0,0,0.42), inset 0 0 0 2px rgba(255,255,255,0.12); padding: 18px 24px 20px; }}
    .lab {{ display: inline-flex; align-items: center; gap: 10px; padding: 8px 16px 7px; border-radius: 10px; background: {GREEN};
           font-family: 'IDB', sans-serif; font-weight: 900; font-size: 28px; line-height: 1; letter-spacing: 0.06em; color: {WH}; }}
    .chip {{ display: inline-flex; align-items: center; gap: 12px; padding: 14px 24px 12px; border-radius: 18px; font-family: 'IDB', sans-serif;
            font-weight: 900; font-size: 40px; line-height: 1; color: {WH}; box-shadow: 0 10px 24px rgba(0,0,0,0.38); opacity: 0; white-space: nowrap; }}
    .red {{ background: {RED}; }} .grn {{ background: {GREEN}; }} .blu {{ background: {BLUE}; }} .yel {{ background: {YEL}; color: {NAVY}; }}
    .nav {{ background: rgba(10,28,54,0.9); }}
"""
TICK = '<svg width="{s}" height="{s}" viewBox="0 0 60 60"><path d="M8 32 L24 48 L52 12" fill="none" stroke="{c}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CROSS = '<svg width="{s}" height="{s}" viewBox="0 0 60 60"><path d="M12 12 L48 48 M48 12 L12 48" fill="none" stroke="{c}" stroke-width="11" stroke-linecap="round"/></svg>'
HEART = '<svg width="{s}" height="{s}" viewBox="0 0 24 22"><path d="M12 21s-9-5.6-9-12.2C3 5 5.6 2.6 8.6 2.6c1.6 0 2.8.8 3.4 1.9.6-1.1 1.8-1.9 3.4-1.9C18.4 2.6 21 5 21 8.8 21 15.4 12 21 12 21z" fill="{c}"/></svg>'
ARROW = '<svg width="{s}" height="{s}" viewBox="0 0 60 60"><path d="M6 30 H46 M32 14 L50 30 L32 46" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
UP = '<svg width="{s}" height="{s}" viewBox="0 0 60 60"><path d="M6 48 L22 30 L32 38 L52 14 M38 14 H52 V28" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
# wheelchair and cane pictograms (simple strokes)
WCHAIR = ('<svg width="{s}" height="{s}" viewBox="0 0 60 60"><circle cx="27" cy="9" r="5.5" fill="{c}"/>'
          '<path d="M27 18 V34 H42 L48 50" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
          '<path d="M19 27 A15 15 0 1 0 39 46" fill="none" stroke="{c}" stroke-width="5.5" stroke-linecap="round"/></svg>')
CANE = ('<svg width="{s}" height="{s}" viewBox="0 0 60 60"><circle cx="24" cy="8" r="5.5" fill="{c}"/>'
        '<path d="M24 17 L22 34 L16 54 M22 34 L28 54 M24 21 L36 30" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M36 30 L42 56 M36 30 C36 24 44 24 44 30" fill="none" stroke="{c}" stroke-width="4.5" stroke-linecap="round"/></svg>')


def ic(tpl, s, c):
    return tpl.format(s=s, c=c)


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


def card_in(sel, at):
    return (f'    tl.fromTo("{sel}", {{ opacity: 0, y: 40, scale: 0.94 }}, '
            f'{{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(1.6)" }}, {r(max(0.02, at))});')


def slam(sel, at, s0=1.7):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.out" }}, {r(max(0.02, at))});'


def pop_in(sel, at, s0=0.4):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2.6)" }}, {r(max(0.02, at))});'


def slide(sel, at, dx=-60):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, x: {dx} }}, {{ opacity: 1, x: 0, duration: 0.26, ease: "power3.out" }}, {r(max(0.02, at))});'


def out(sel, at, d=0.18):
    return f'    tl.fromTo("{sel}", {{ opacity: 1 }}, {{ opacity: 0, duration: {d}, ease: "power2.in", immediateRender: false }}, {r(at)});'


GY = 880        # top of the graphics band (cards, chips)

# ================================================================== 1. HOOK: KISAH PALING MENYENTUH HATI / WHEELCHAIR -> BOLEH JALAN
F = 0.0
t_wc, t_jl = T("wheelchair", 187.07), T("jalan", 188.41)
HOOK_OUT = r(S["P3"] + 0.55)
add("hook", 0, HOOK_OUT + 0.25, f"""
    #h0 {{ position: absolute; left: {LX}px; width: {LW}px; top: {GY}px; text-align: center; opacity: 0; }}
    #h0 span {{ display: inline-flex; align-items: center; gap: 12px; padding: 12px 22px 10px; border-radius: 14px; background: rgba(10,28,54,0.9);
               font-size: 30px; line-height: 1; letter-spacing: 0.03em; box-shadow: 0 10px 24px rgba(0,0,0,0.35); }}
    #h1 {{ position: absolute; left: {LX}px; width: {LW}px; top: {GY + 80}px; display: flex; flex-direction: column; align-items: center; gap: 4px; }}
    #h1 .chip {{ font-size: 46px; }}
    #h1 .chip small {{ font-size: 28px; letter-spacing: 0.05em; opacity: 0.9; }}
    #ar {{ opacity: 0; transform: rotate(90deg); }}
""", f"""
    <div id="h0"><span class="bk">{ic(HEART, 34, "#FF6B6B")}KISAH PALING MENYENTUH HATI</span></div>
    <div id="h1"><span class="chip red" id="c1"><small>DULU</small>{ic(WCHAIR, 50, WH)}WHEELCHAIR</span><span id="ar">{ic(ARROW, 44, WH)}</span><span class="chip grn" id="c2"><small>SEKARANG</small>BOLEH JALAN{ic(TICK, 44, WH)}</span></div>
""", f"""
{pop_in("#h0", 0.08, 0.6)}
{slam("#c1", t_wc - 0.06)}
    tl.fromTo("#ar", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power3.out" }}, {r(t_wc + 0.45)});
{slam("#c2", t_jl - 0.06)}
{out("#h0, #h1", HOOK_OUT)}
""")

# ================================================================== 2. NAME TAG (two-shot): AMIRUL, Sports Therapist
F = r(HOOK_OUT + 0.15)
NT_END = r(S["P3"] + 3.15)
add("nametag", F, NT_END, f"""
    #nt {{ position: absolute; left: 124px; top: {GY}px; display: flex; align-items: stretch; border-radius: 18px; overflow: hidden; background: #fff;
          box-shadow: 0 14px 30px rgba(0,0,0,0.4); opacity: 0; }}
    #nt .bar {{ width: 16px; background: {GREEN}; }}
    #nt .tx {{ padding: 14px 24px 14px 20px; }}
    #nt .n {{ font-size: 54px; line-height: 1; color: {BLUE}; }}
    #nt .s {{ margin-top: 8px; font-size: 30px; line-height: 1; color: #46586B; }}
""", f"""
    <div id="nt"><div class="bar"></div><div class="tx"><div class="n bk">AMIRUL</div><div class="s bd7">Sports Therapist</div></div></div>
""", f"""
{slide("#nt", 0.1)}
{out("#nt", NT_END - F - 0.25)}
""")

# ================================================================== 3. MASA MULA DATANG (two-shot): wheelchair, hands, legs, walking
F = NT_END
rows = [("r1", WCHAIR, RED, "Datang dengan <b>wheelchair</b>", T("wheelchair", 155.48)),
        ("r2", CROSS, RED, "Tangan tak boleh gerak <b>langsung</b>", T("langsung", 157.92)),
        ("r3", CROSS, YEL, "Kaki gerak <b>sikit je</b>", T("sikit", 160.98)),
        ("r4", CROSS, RED, "Jalan tak boleh <b>langsung</b>", T("langsung", 163.44))]
t_ak = T("angkat", 166.98)
add("mula", F, t_ak - 0.05, f"""
    #md {{ top: {GY - 64}px; padding: 14px 22px 16px; }}
    #md .rw {{ display: flex; align-items: center; gap: 14px; margin-top: 9px; font-size: 31px; line-height: 1.1; opacity: 0; }}
    #md .rw b {{ font-family: 'IDB', sans-serif; font-weight: 900; color: {YEL}; }}
    #md .ib {{ flex: none; width: 46px; height: 46px; border-radius: 12px; display: flex; align-items: center; justify-content: center; }}
""", f"""
    <div class="cd" id="md"><span class="lab">MASA MULA DATANG</span>
""" + "\n".join(f'      <div class="rw xb" id="{i}"><span class="ib" style="background:{c}">{ic(g, 36, NAVY if c == YEL else WH)}</span><span>{tx}</span></div>'
                for i, g, c, tx, _ in rows) + """
    </div>
""", f"""
{card_in("#md", 0.05)}
""" + "\n".join(slide(f"#{i}", tt - F - 0.08, -40) for i, _, _, _, tt in rows) + f"""
{out("#md", t_ak - F - 0.3)}
""")

# ================================================================== 4. SETIAP HARI KENA ANGKAT (P8, the camera pans to Amirul)
F = S["P8"]
add("angkat", F, E_["P8"], f"""
    #ak {{ position: absolute; left: {LX}px; width: {LW}px; top: {GY + 20}px; text-align: center; }}
""", f"""
    <div id="ak"><span class="chip yel" id="a1">SETIAP HARI KENA ANGKAT</span></div>
""", f"""
{slam("#a1", T("angkat", 166.98) - F - 0.08, 1.5)}
{out("#a1", E_['P8'] - F - 0.22)}
""")

# ================================================================== 5. 2 TAHUN: macam-macam rawatan, perubahan sikit (P9-P10)
F = S["P9"]
t_th, t_rw, t_pb = T("tahun", 170.68), T("rawatan", 173.04), T("banyak", 175.68)
add("duatahun", F, E_["P10"], f"""
    #dt {{ top: {GY}px; }}
    #dt .top {{ display: flex; align-items: center; justify-content: space-between; }}
    #dt .big {{ font-size: 76px; line-height: 1; color: {YEL}; opacity: 0; }}
    #dt .big small {{ font-size: 40px; color: {WH}; }}
    #dt .l2 {{ margin-top: 14px; font-size: 34px; line-height: 1.1; color: #C9D4E0; opacity: 0; }}
    #dt .pb {{ margin-top: 16px; display: flex; align-items: center; gap: 16px; opacity: 0; }}
    #dt .pb .tr {{ flex: 1; height: 30px; border-radius: 15px; background: rgba(255,255,255,0.16); overflow: hidden; }}
    #dt .pb .fl {{ width: 0%; height: 100%; border-radius: 15px; background: {RED}; }}
    #dt .pb .t {{ font-size: 34px; line-height: 1; color: {WH}; white-space: nowrap; }}
""", f"""
    <div class="cd" id="dt"><div class="top"><span class="lab" style="background:{RED}">KENA STROKE</span><span class="big bk" id="d1">2 <small>TAHUN</small></span></div>
      <div class="l2 xb" id="d2">Macam-macam rawatan dah buat</div>
      <div class="pb" id="d3"><span class="t xb">Perubahan</span><div class="tr"><div class="fl" id="d4"></div></div><span class="t bk" id="d5">SIKIT JE</span></div></div>
""", f"""
{card_in("#dt", 0.05)}
{slam("#d1", t_th - F - 0.1, 1.6)}
    tl.fromTo("#d2", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.24, ease: "power3.out" }}, {r(t_rw - F - 0.3)});
    tl.fromTo("#d3", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {r(t_pb - F - 0.9)});
    tl.fromTo("#d4", {{ width: "0%" }}, {{ width: "14%", duration: 0.7, ease: "power2.out" }}, {r(t_pb - F - 0.8)});
{out("#dt", E_['P10'] - F - 0.2)}
""")

# ================================================================== 6. DI URBAN: SEMINGGU 5 KALI (week row), 2 BULAN LEBIH (P11-P12)
F = S["P11"]
days = ["I", "S", "R", "K", "J", "S", "A"]
t_hh, t_mg, t_jm, t_bl = T("hari", 178.50), T("seminggu", 179.54), T("jumaat", 181.00), T("bulan", 183.44)
add("minggu", F, E_["P12"], f"""
    #mg {{ top: {GY}px; }}
    #mg .top {{ display: flex; align-items: center; justify-content: space-between; }}
    #mg .big {{ font-size: 54px; line-height: 1; color: {YEL}; opacity: 0; }}
    #mg .wk {{ margin-top: 16px; display: flex; justify-content: space-between; }}
    #mg .dy {{ width: 78px; height: 84px; border-radius: 16px; background: rgba(255,255,255,0.12); display: flex; flex-direction: column;
              align-items: center; justify-content: center; gap: 2px; font-size: 32px; line-height: 1; color: #9FB0C2; }}
    #mg .dy .tk {{ opacity: 0; }}
    #mg .bl {{ margin-top: 16px; text-align: center; }}
""", f"""
    <div class="cd" id="mg"><div class="top"><span class="lab">DI URBAN</span><span class="big bk" id="m0">5X SEMINGGU</span></div>
      <div class="wk">""" + "".join(f'<div class="dy bk" id="dy{i}"><span>{d}</span><span class="tk" id="tk{i}">{ic(TICK, 34, WH)}</span></div>' for i, d in enumerate(days)) + f"""</div>
      <div class="bl"><span class="chip grn" id="m2" style="font-size: 34px">SEKARANG: 2 BULAN LEBIH</span></div></div>
""", f"""
{card_in("#mg", 0.05)}
""" + "\n".join(
    f'    tl.fromTo("#dy{i}", {{ backgroundColor: "rgba(255,255,255,0.12)", color: "#9FB0C2" }}, {{ backgroundColor: "{GREEN}", color: "#FFFFFF", duration: 0.12, immediateRender: false }}, {r(t_mg - F + 0.1 + i * 0.22)});\n'
    f'    tl.fromTo("#tk{i}", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2.6)" }}, {r(t_mg - F + 0.1 + i * 0.22)});'
    for i in range(5)) + f"""
{slam("#m0", t_mg - F + 0.5, 1.5)}
{pop_in("#m2", t_bl - F - 0.15, 0.5)}
{out("#mg", E_['P12'] - F - 0.2)}
""")

# ================================================================== 7. DULU -> SEKARANG: wheelchair -> jalan pakai tongkat (P13)
F = S["P13"]
t_bj, t_tg = T("berjalan", 191.68), T("tongkat", 192.34)
add("sekarang", F, E_["P13"], f"""
    #sk {{ top: {GY}px; }}
    #sk .cmp {{ display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-top: 14px; }}
    #sk .bx {{ flex: 1; border-radius: 18px; padding: 14px 6px 14px; text-align: center; }}
    #sk .bx .k {{ font-size: 28px; line-height: 1; letter-spacing: 0.06em; opacity: 0.9; }}
    #sk .bx .v {{ margin-top: 8px; display: flex; align-items: center; justify-content: center; gap: 8px; font-size: 30px; white-space: nowrap; line-height: 1; }}
    #sk #b1 {{ background: rgba(217,48,48,0.9); }}
    #sk #b2 {{ background: {GREEN}; opacity: 0; }}
    #sk .ar {{ flex: none; }}
""", f"""
    <div class="cd" id="sk"><span class="lab" style="background:{BLUE}">2 BULAN DI URBAN</span>
      <div class="cmp"><div class="bx" id="b1"><div class="k bk">DULU</div><div class="v bk">{ic(WCHAIR, 38, WH)}WHEELCHAIR</div></div>
        <span class="ar">{ic(ARROW, 38, WH)}</span>
        <div class="bx" id="b2"><div class="k bk">SEKARANG</div><div class="v bk">{ic(CANE, 38, WH)}BOLEH JALAN</div></div></div></div>
""", f"""
{card_in("#sk", 0.05)}
{slam("#b2", t_bj - F - 0.08, 1.4)}
{out("#sk", E_['P13'] - F - 0.2)}
""")

# ================================================================== 8. KELUARGA PUN HAPPY (P14), PROGRESS (P15)
F = S["P14"]
t_hp = T("happy", 199.78)
add("happy", F, E_["P14"], f"""
    #hp {{ position: absolute; left: {LX}px; width: {LW}px; top: {GY + 20}px; text-align: center; }}
""", f"""
    <div id="hp"><span class="chip grn" id="h1">{ic(HEART, 44, "#FFB3B3")}KELUARGA PUN HAPPY</span></div>
""", f"""
{slam("#h1", T("family", 198.48) - F - 0.05, 1.5)}
    tl.fromTo("#h1 svg", {{ scale: 1 }}, {{ scale: 1.35, duration: 0.18, yoyo: true, repeat: 3, ease: "power1.inOut" }}, {r(t_hp - F)});
{out("#h1", E_['P14'] - F - 0.22)}
""")
F = S["P15"]
add("progress", F, E_["P15"], f"""
    #pg {{ position: absolute; left: {LX}px; width: {LW}px; top: {GY + 20}px; text-align: center; }}
""", f"""
    <div id="pg"><span class="chip blu" id="g1">{ic(UP, 44, YEL)}TENGOK PROGRESS</span></div>
""", f"""
{slam("#g1", T("tengok", 205.09) - F - 0.1, 1.5)}
{out("#g1", E_['P15'] - F - 0.22)}
""")

# ================================================================== 9. PALING MENYENTUH HATI (P16)
F = S["P16"]
t_mh = T("menyentuh", 218.61)
add("hati", F, BODY + 0.1, f"""
    #ht {{ position: absolute; left: {LX}px; width: {LW}px; top: {GY + 20}px; text-align: center; }}
""", f"""
    <div id="ht"><span class="chip red" id="t1">{ic(HEART, 40, WH)}PALING MENYENTUH HATI</span></div>
""", f"""
{slam("#t1", t_mh - F - 0.08, 1.6)}
    tl.fromTo("#t1 svg", {{ scale: 1 }}, {{ scale: 1.3, duration: 0.2, yoyo: true, repeat: 3, ease: "power1.inOut" }}, {r(t_mh - F + 0.3)});
""")

# ================================================================== 10. KINETIC CAPTIONS (word by word), y 1175-1345
CAP_TOP, LINE_H = 1168, 70


# the speaker's own words, chunked by hand (one phrase each, up to two lines); word times come from the first pass
CAPS = ["Daripada dulu sekarang", "datang dengan wheelchair je,", "sekarang dah boleh jalan.",
        "Dia seorang uncle, dia kena stroke.", "So first time dia datang,", "dia pun datang dengan wheelchair.",
        "Tangan dia tak boleh gerak langsung.", "Kaki dia boleh gerak sikit je.", "Memang jalan memang tak boleh langsung.",
        "Memang setiap hari kena angkat", "nak mandikan semua kan.", "So dia dah 2 tahun kena stroke.", "Dia dah buat macam-macam rawatan lah.", "So ada perubahan", "tapi tak banyak.", "Dia datang hari-hari.",
        "Seminggu 5 kali, Isnin sampai Jumaat.", "So sekarang dah 2 bulan", "lebih dia datang.", "Walaupun tak boleh jalan",
        "macam normal lagi, tapi at least", "dah boleh berjalan, pakai tongkat.", "And then dia punya wife pun,",
        "dia punya family members pun,", "dia pun sendiri happy dengan progress.", "So itulah yang seronok lah",
        "untuk kita tengok patient", "kita punya progress.", "Ada banyak lagi, tapi yang ni", "yang paling menyentuh hati lah."]


def norm(x):
    return re.sub(r"[^a-z0-9-]", "", x.lower())


# pool of first-pass words in film order (hyphen halves joined, "at"+"least" joined)
POOL = []
for k in ORDER:
    a_, b_ = SEG[k]["src"], SEG[k]["end"]
    for w in RAW:
        if a_ - 0.15 <= w["s"] < b_ - 0.05:
            tx = FIX.get(w["w"], w["w"])
            if tx.startswith("-") and POOL:
                POOL[-1]["n"] += norm(tx); continue
            if norm(tx) == "least" and POOL and POOL[-1]["n"] == "at":
                POOL[-1]["n"] = "atleast"; continue
            POOL.append(dict(n=norm(tx), s=film(max(w["s"], a_), k)))
CH, ptr = [], 0
for line in CAPS:
    toks = line.replace("at least", "at\u00a0least").split(" ")
    ts = []
    for tok in toks:
        n = norm(tok.replace("\u00a0", ""))
        hit = next((i for i in range(ptr, min(ptr + 5, len(POOL))) if POOL[i]["n"] == n), None)
        if hit is None:
            ts.append(None)
        else:
            ts.append(POOL[hit]["s"]); ptr = hit + 1
    for i in range(len(ts)):          # unmatched words: just after the previous word
        if ts[i] is None:
            ts[i] = r((ts[i - 1] + 0.16) if i else next(t_ for t_ in ts if t_ is not None) - 0.16)
    CH.append([dict(w=tok.replace("\u00a0", " "), s=tt) for tok, tt in zip(toks, ts)])
    miss = [tok for tok, tt in zip(toks, ts) if tt is None]


def floor_(n):
    return 0.45 + 0.225 * n


body, js = [], []
for j, c in enumerate(CH):
    a = c[0]["s"]
    nxt = CH[j + 1][0]["s"] if j + 1 < len(CH) else BODY
    b = min(nxt, max(a + floor_(len(c)), c[-1]["s"] + 0.7))
    if j + 1 < len(CH) and b < nxt - 0.05 and nxt - b < 0.25:
        b = nxt
    spans = []
    for i, w in enumerate(c):
        key = w["w"].lower().strip(",.?")
        if key in EMPH:
            bg, fg = EMPH[key]
            spans.append(f'<span class="w em" id="w{j}_{i}" style="background:{bg};color:{fg}">{w["w"]}</span>')
        else:
            spans.append(f'<span class="w" id="w{j}_{i}">{w["w"]}</span>')
    body.append(f'    <div class="cp bk" id="cp{j}">{" ".join(spans)}</div>')
    js.append(f'    tl.set("#cp{j}", {{ opacity: 1 }}, {r(a)});')
    for i, w in enumerate(c):
        js.append(f'    tl.fromTo("#w{j}_{i}", {{ opacity: 0, scale: 0.6, y: 14 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.14, ease: "back.out(2.4)" }}, {r(max(a, w["s"] - 0.03))});')
    js.append(f'    tl.set("#cp{j}", {{ opacity: 0 }}, {r(b)});')
add("captions", 0, BODY, f"""
    .cp {{ position: absolute; left: {LX}px; width: {LW}px; top: {CAP_TOP}px; text-align: center; opacity: 0; font-size: 52px; line-height: {LINE_H}px; }}
    .cp .w {{ display: inline-block; color: #fff; paint-order: stroke fill; -webkit-text-stroke: 8px #000; text-shadow: 0 6px 14px rgba(0,0,0,0.5); opacity: 0; }}
    .cp .em {{ -webkit-text-stroke: 0; text-shadow: none; padding: 2px 14px 0; border-radius: 12px; line-height: 60px; box-shadow: 0 8px 18px rgba(0,0,0,0.4); }}
""", "\n".join(body), "\n".join(js), z=8)

# ================================================================== 11. END CARD
add("endcard", BODY, TOTAL, f"""
    #bg {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 32%, #16457A 0%, {NAVY} 62%, #050E1C 100%); opacity: 0; }}
    .ec {{ position: absolute; left: {CX - 380}px; width: 760px; text-align: center; }}
    #e0 {{ top: 250px; opacity: 0; }}
    #e0 img {{ width: 290px; height: 290px; border-radius: 50%; box-shadow: 0 18px 44px rgba(0,0,0,0.5); }}
    #e1 {{ top: 570px; font-size: 40px; line-height: 1.1; color: {WH}; }}
    #e1 b {{ color: #7CD67A; }}
    #e3 {{ top: 690px; opacity: 0; }}
    #e3 span {{ display: inline-block; padding: 18px 34px 14px; border-radius: 18px; background: {GREEN}; color: #fff; font-size: 46px; line-height: 1; white-space: nowrap; }}
    #e4 {{ top: 790px; left: 258px; width: 520px; font-size: 30px; line-height: 1.35; color: #C9D4E0; }}
""", f"""
    <div id="bg"></div>
    <div class="ec" id="e0"><img src="assets/healing_mic.png" alt="The Healing Mic"></div>
    <div class="ec xb" id="e1">Podcast oleh <b>Urban Sports &amp; Rehab Centre</b></div>
    <div class="ec bk" id="e3"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec bd7" id="e4">Taman Mount Austin, Johor Bahru<br>link di bio</div>
""", f"""
    tl.fromTo("#bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 0.0);
{pop_in("#e0", 0.15, 0.5)}
    tl.fromTo("#e1", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, 0.4);
    tl.fromTo("#e3", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, 0.6);
    tl.fromTo("#e4", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.75);
""", z=9)

# ================================================================== SFX (few, quiet)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("pop", 0.08, 0.04), ("tap", t_wc - 0.06, 0.06), ("confirm", t_jl - 0.06, 0.05),
        ("pop", S["P3"] + 0.25, 0.04)]
CUES += [("tap", tt - 0.08, 0.05) for *_, tt in rows]
CUES += [("tap", T("angkat", 166.98) - 0.08, 0.05), ("tap", t_th - 0.1, 0.05)]
CUES += [("confirm", t_mg + 0.1 + i * 0.22, 0.035) for i in range(5)]
CUES += [("pop", t_bl - 0.15, 0.04), ("success", t_bj - 0.08, 0.05), ("ping", t_hp, 0.03), ("pop", T("tengok", 205.09) - 0.1, 0.04),
         ("tap", t_mh - 0.08, 0.05), ("whoosh_a", BODY + 0.05, 0.07)]
CUES += [("whoosh_a" if k == "P3" else "swipe", S[k] - 0.02, 0.05 if k == "P3" else 0.035) for k in STORY_CUTS]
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

# ================================================================== ROOT: voice pieces (picture + sound)
vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    zoom = 1.08 if i % 2 else 1.0
    ox, oy = (760, 760) if k in TWO else (600, 830)     # punch-in origin on the speaker's chin: the head moves up, not down
    vids.append(f'''      <div id="p{i}" class="pi" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/P15.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{r(s['src'] - PROXY_OFF)}"
               data-track-index="{i % 2}" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#p{i}", {{ scale: {zoom} }}, {{ scale: {r(zoom + 0.02)}, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
    if k in STORY_CUTS:
        js.append(f'tl.fromTo("#v{i}", {{ scale: 1.12, filter: "blur(10px) brightness(1.25)" }}, {{ scale: 1, filter: "blur(0px) brightness(1)", duration: 0.26, ease: "power3.out" }}, {s["start"]});')
    if i == len(ORDER) - 1:
        js.append(f'tl.fromTo("#p{i}", {{ filter: "brightness(1)" }}, {{ filter: "brightness(0.35)", duration: 0.3, ease: "power2.in", immediateRender: false }}, {r(BODY - 0.3)});')

QUIET = 0.22    # Lasting Hope is about -17 LUFS: 0.22 puts the bed near -30 LUFS under a -13 LUFS voice
MDUR = 143.93
MSTART = r(max(0.0, MDUR - 3.5 - TOTAL))     # the track's ending (fade from ~140 s) lands on the end card
pts_ = [{"t": 0, "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.4), "v": 0.55}, {"t": r(TOTAL - 0.8), "v": 0.55}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts_}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="mic" class="clip" src="assets/healing_mic.png" alt="The Healing Mic" data-start="0" data-duration="{BODY}" data-track-index="3">
      <div id="pbar" class="clip" data-start="0" data-duration="{BODY}" data-track-index="2"><i id="pfill"></i></div>
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/Lasting_Hope.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="{MSTART}"
             data-volume="1" data-track-index="15" data-audio-group="music" data-fade-in="0.5"
             data-automation="{json.dumps(mus_auto).replace('"', '&quot;')}"></audio>
{chr(10).join(sfx_tags)}"""
if not CLEAN:
    js.append(f'tl.fromTo("#pfill", {{ width: 0 }}, {{ width: {LW}, duration: {BODY}, ease: "none" }}, 0);')
    js.append(f'tl.fromTo("#mic", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, 0.05);')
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: {NAVY}; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {NAVY}; }}
      .pi {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; overflow: hidden; z-index: 1; }}
      .pi video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #mic {{ position: absolute; left: 112px; top: 214px; width: 78px; height: 78px; z-index: 7; border-radius: 50%; box-shadow: 0 6px 16px rgba(0,0,0,0.4); }}
      #pbar {{ position: absolute; left: {LX}px; top: 1366px; width: {LW}px; height: 8px; border-radius: 4px; background: rgba(255,255,255,0.25); z-index: 7; overflow: hidden; }}
      #pfill {{ position: absolute; left: 0; top: 0; height: 8px; width: 0; border-radius: 4px; background: #5DD35A; }}
      #wm {{ position: absolute; left: 600px; top: 1700px; z-index: 10; font: 900 44px IDB, sans-serif; color: rgba(255,255,255,0.6); letter-spacing: 0.2em; }}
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
print("captions", len(CH), [" ".join(w["w"] for w in c) for c in CH])

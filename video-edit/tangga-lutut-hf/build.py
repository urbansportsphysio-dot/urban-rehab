"""HyperFrames project generator: "Sakit lutut bila turun tangga?" (Urban Sports & Rehab Centre).

Source: six 720x1280 30 fps phone clips (-90 deg rotation, Drive folder 1aO2SKWYux8QgWNNFszG3h9H5pJG_w7ga):
- WA0010: a patient (black jersey) walks down the clinic's front steps, grabs his knee and bends over, then walks off.
  No speech. Whisper's "Terima kasih kerana menonton!" is invented on room tone.
- WA0011-WA0015: the physio in black scrubs talking outside the clinic.

Transcript (faster-whisper large-v3; unsure words marked with ?):
- WA0011: "Perasan tak kalau anda... [restart, cut] (Pe)rasa tak kalau anda tengah turun tangga, tiba-tiba lutut(? 'tutup misi') kadang-kadang
  akan rasa sakit?"
- WA0012: "Sebenarnya bila kita turun tangga, otot peha kita ni akan bantu untuk kawal kita punya pergerakan lutut tu lah."
- WA0013: "Tapi kalau lutut kita ni ada [first take cut] sakit ataupun ada bengkak ke apa, memang lah bila kita turun
  tangga, lutut kita akan ada banyak pressure, so akan menyebabkan lagi sakit lah."
- WA0014: "So kalau sakit lutut ni bila nak turun tangga tu mengganggu aktiviti harian anda, boleh datang untuk check dan
  kita (? 'pergi tempat')." The last words are unclear and the clip ends on them, so the caption stops at "check".
- WA0015: "Boleh tekan link dekat bio untuk book appointment. Kalau nak lebih banyak tips lebih menarik boleh follow kita
  punya account. Kalau anda ada sakit lutut boleh komen juga dekat bawah."

Edit (film order):
1. Hook: the patient on the steps (WA0010) with the WA0011 question as a voice-over (its 0.5 s pause is cut).
   "Lutut" lands as he grabs the knee.
2. WA0012 thigh muscle controls the knee. 3. WA0013 pain / swelling -> pressure. 4. WA0014 come for a check.
5. WA0015 book / follow / comment. 6. End card behind lift doors.

Look (new): "Panel Lif", a lift control panel. Amber LED floor display, brushed-steel buttons, lift doors.
- Hook: the LED counts the floors down (3, 2, 1, G) as he walks down, then flips red "LUTUT!".
- WA0012: a leg diagram card; the thigh muscle glows while the knee bends under control.
- WA0013: a lift "BEBAN" load meter that fills up to "LEBIH MUATAN!"; SAKIT / BENGKAK chips.
- WA0014: a lift call button, "DATANG CHECK", that lights up on "check".
- WA0015: three lift buttons (BOOK / FOLLOW / KOMEN) that light up as each is said.
- End card: lift doors close, ding, doors open on the brand.
Palette: panel #14171B, steel #A9B1BB, LED amber #FFB020, alarm red #FF3B30, white #F4F6F8.
Fonts (not used before): Share Tech Mono (LED / labels), Red Hat Display (headlines and captions).

Faces (track_*.json, HeadSeg every 0.2 s, unions over the used ranges):
- talk clips: x 309-741, y 531-1091
- WA0013 also has the anatomy poster's head at x 79-320, y 372-655 (kept clear)
- hook patient: x 112-734, y 182-986 (moves)
Graphics live in:
- the top band (y 300-520) on the talk clips
- the right column (x 690-880, y 390-830) on WA0013
- the lower band (y 1000-1240, x 120-780) for the hook text and the captions
All of it is inside the TikTok/IG zone.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920


def r(x):
    return round(x, 3)


# ------------------------------------------------------------------ edit (film timeline)
EDIT = [("HK", "WA0010", 1.30, 5.30), ("T1", "WA0012", 0.70, 5.45), ("T2", "WA0013", 3.05, 10.60),
        ("T3", "WA0014", 0.60, 5.80), ("T4", "WA0015", 0.68, 8.40)]
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b in EDIT:
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(b - a)); t += b - a; ORDER.append(k)
BODY = r(t)
END = 3.5
TOTAL = r(BODY + END)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}
VO_DUR = 3.478               # WA0011_vo.wav = 2.47-6.03, the second (full) take of the question, from film 0
DOOR_IN = 0.0                # the end card starts at BODY on closed doors (closing them over the speaker covered his face)


def film(k, src):
    return r(S[k] + src - SEG[k]["src"])


# hook beats (voice-over time = film time)
T_TURUN, T_LUTUT, T_SAKIT = 0.80, 1.85, 3.10
FLOORS = [(0.0, "2"), (0.55, "1"), (1.3, "G")]
# talk beats
T_TT1, T_OTOT, T_KAWAL = film("T1", 1.48), film("T1", 2.06), film("T1", 3.74)
T_SKT, T_BKK, T_TT2, T_PRS, T_LAGI = film("T2", 4.02), film("T2", 4.96), film("T2", 6.60), film("T2", 8.36), film("T2", 9.86)
T_GANG, T_CHECK = film("T3", 2.62), film("T3", 4.80)
T_BOOK, T_FOLLOW, T_KOMEN = film("T4", 1.16), film("T4", 4.46), film("T4", 7.14)

# captions: (source second, text) per talk segment; keywords in amber
CAPS = {
    "T1": [(0.76, "Sebenarnya, bila kita<br>turun tangga,"), (2.06, "<em>otot peha</em> kita ni<br>akan bantu"),
           (3.56, "untuk <em>kawal</em> pergerakan<br><em>lutut</em> tu lah.")],
    "T2": [(3.10, "Tapi kalau lutut kita<br>ni ada <em>sakit</em>"), (4.54, "ataupun ada <em>bengkak</em><br>ke apa,"),
           (5.68, "memang lah bila kita<br><em>turun tangga</em>,"), (7.54, "lutut kita akan ada<br>banyak <em>pressure</em>,"),
           (8.84, "so akan menyebabkan<br><em>lagi sakit</em> lah.")],
    "T3": [(0.62, "So kalau <em>sakit lutut</em> ni<br>bila nak turun tangga"), (2.62, "<em>mengganggu</em> aktiviti<br>harian anda,"),
           (3.78, "boleh datang<br>untuk <em>check</em>.")],
    "T4": [(0.72, "Boleh tekan <em>link di bio</em><br>untuk book appointment."), (2.44, "Nak lebih banyak<br><em>tips</em> menarik?"),
           (4.22, "Boleh <em>follow</em><br>kita punya account."), (5.26, "Ada <em>sakit lutut</em>?<br><em>Komen</em> dekat bawah!")],
}

# ------------------------------------------------------------------ look
ROOT_CSS = "--pn: #14171B; --st: #A9B1BB; --am: #FFB020; --rd: #FF3B30; --wt: #F4F6F8;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("TM", "share-tech-mono", (400,)), ("RH", "red-hat-display", (500, 700, 800, 900))) for w in ws)
BASE_CSS = """
    .tm { font-family: 'TM', monospace; font-weight: 400; letter-spacing: 0.08em; text-transform: uppercase; }
    .rh { font-family: 'RH', sans-serif; font-weight: 900; }
    .steel { background: linear-gradient(180deg, rgba(30,34,40,0.94), rgba(18,21,25,0.94)); border: 3px solid #5E6670;
             box-shadow: inset 0 2px 0 rgba(255,255,255,0.12), 0 12px 26px rgba(0,0,0,0.5); }
    .led { background: #07080A; border: 3px solid #3A4048; box-shadow: inset 0 0 18px rgba(0,0,0,0.9); color: var(--am);
           text-shadow: 0 0 10px rgba(255,176,32,0.85), 0 0 2px rgba(255,176,32,1); }
"""
DOWN = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M4 8h16l-8 11z" fill="{c}"/></svg>'
WARN = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2.5l10.5 19h-21z" fill="{c}"/><path d="M12 9v6" stroke="{k}" stroke-width="2.6" stroke-linecap="round"/><circle cx="12" cy="18.2" r="1.4" fill="{k}"/></svg>'
CAL = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="3" fill="none" stroke="{c}" stroke-width="2.4"/><path d="M3 10h18M8 3v4M16 3v4" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/></svg>'
PLUS = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/></svg>'
BUBBLE = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M4 5h16v11H10l-5 4v-4H4z" fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/></svg>'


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


# ================================================================== 1. HOOK (LED top-left y 300-400; text y 1000-1240)
fl_js = []
for i, (t_, d) in enumerate(FLOORS):
    if i:
        fl_js += [f'    tl.set("#dg", {{ innerText: "{d}" }}, {t_});',
                  f'    tl.fromTo("#dg", {{ y: -26, opacity: 0.2 }}, {{ y: 0, opacity: 1, duration: 0.14, ease: "power2.out", immediateRender: false }}, {t_});']
add("hook", 0, E_["HK"], f"""
    #fd {{ position: absolute; left: 120px; top: 300px; width: 252px; height: 100px; border-radius: 16px; overflow: hidden; }}
    #fd .sl {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; gap: 16px; }}
    #ar {{ display: flex; }}
    #dg {{ font-size: 72px; line-height: 1; display: inline-block; width: 60px; text-align: center; }}
    #fd .lb {{ font-size: 28px; }}
    #al {{ opacity: 0; background: #2A0705; color: #FF5A4E; text-shadow: 0 0 12px rgba(255,59,48,0.95); }}
    #al b {{ font-family: 'TM'; font-weight: 400; font-size: 44px; letter-spacing: 0.06em; }}
    #hl {{ position: absolute; left: 120px; top: 1000px; width: 660px; }}
    #hl > div {{ opacity: 0; white-space: nowrap; }}
    #l1 {{ display: inline-block; padding: 4px 14px; border-radius: 10px; background: rgba(7,8,10,0.85); font-size: 30px; color: var(--am); }}
    #l2 {{ margin-top: 10px; font-size: 74px; line-height: 1.02; color: #fff; text-shadow: 0 4px 0 rgba(0,0,0,0.5), 0 6px 20px rgba(0,0,0,0.7); }}
    #l3 {{ margin-top: 4px; display: flex; align-items: center; gap: 18px; font-size: 74px; line-height: 1.02; color: #fff;
           text-shadow: 0 4px 0 rgba(0,0,0,0.5), 0 6px 20px rgba(0,0,0,0.7); }}
    #chip {{ display: inline-block; padding: 4px 22px 10px; border-radius: 16px; background: var(--rd); color: #fff; font-size: 70px; line-height: 1;
             text-shadow: none; opacity: 0; box-shadow: 0 8px 0 #8E1B14, 0 14px 26px rgba(0,0,0,0.45); }}
    #vig {{ position: absolute; inset: 0; opacity: 0; background: radial-gradient(ellipse at 50% 55%, rgba(255,40,20,0) 60%, rgba(255,40,20,0.5) 100%); }}
""", f"""
    <div id="vig"></div>
    <div id="fd" class="led">
      <div class="sl" id="fl"><span id="ar">{DOWN.format(s=48, c='#FFB020')}</span><span id="dg" class="tm">2</span><span class="lb tm">Turun</span></div>
      <div class="sl" id="al">{WARN.format(s=46, c='#FF3B30', k='#2A0705')}<b>LUTUT!</b></div>
    </div>
    <div id="hl">
      <div id="l1" class="tm">Perasan tak&hellip;</div>
      <div id="l2" class="rh">Turun tangga,</div>
      <div id="l3" class="rh"><span>lutut</span><span id="chip" data-layout-allow-overlap>SAKIT?</span></div>
    </div>
""", f"""
    tl.fromTo("#fd", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)" }}, 0);
    tl.to("#ar", {{ opacity: 0.25, duration: 0.22, yoyo: true, repeat: 9, ease: "steps(1)" }}, 0.2);
{chr(10).join(fl_js)}
    tl.fromTo("#l1", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power3.out" }}, 0.05);
    tl.fromTo("#l2", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.24, ease: "power3.out" }}, {r(T_TURUN - 0.05)});
    tl.fromTo("#l3", {{ opacity: 0, scale: 1.25, transformOrigin: "0% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2)" }}, {r(T_LUTUT - 0.03)});
    tl.set("#al", {{ opacity: 1 }}, {T_LUTUT});
    tl.set("#fl", {{ opacity: 0 }}, {T_LUTUT});
    tl.to("#fd", {{ x: 10, duration: 0.04, yoyo: true, repeat: 7, ease: "none" }}, {T_LUTUT});
    tl.to("#al", {{ opacity: 0.35, duration: 0.18, yoyo: true, repeat: 5, ease: "steps(1)" }}, {r(T_LUTUT + 0.3)});
    tl.fromTo("#chip", {{ opacity: 0, scale: 2.2, rotation: -12 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.26, ease: "back.out(2.4)" }}, {r(T_SAKIT - 0.02)});
    tl.fromTo("#vig", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08 }}, {T_SAKIT});
    tl.to("#vig", {{ opacity: 0, duration: 0.3, ease: "power2.out" }}, {r(T_SAKIT + 0.1)});
    tl.to("#hl, #fd", {{ opacity: 0, duration: 0.16 }}, {r(E_["HK"] - 0.16)});
""", z=7)

# ================================================================== 2. THIGH CONTROLS THE KNEE (top band y 300-512)
add("otot", S["T1"], E_["T1"], """
    #hd { position: absolute; left: 120px; top: 300px; display: flex; align-items: center; gap: 10px; padding: 6px 16px; border-radius: 12px; font-size: 30px; }
    #cd { position: absolute; left: 120px; top: 364px; width: 768px; height: 148px; border-radius: 22px; display: flex; align-items: center; gap: 20px; padding: 0 22px; opacity: 0; }
    #lg { flex: none; width: 120px; height: 136px; }
    #lg .bone { fill: none; stroke: #C9D0D8; stroke-width: 16; stroke-linecap: round; }
    #q { fill: #FFB020; opacity: 0.35; }
    .tx .a { font-size: 58px; line-height: 1; color: #fff; }
    .tx .a em { font-style: normal; color: var(--am); }
    .tx .b { margin-top: 8px; font-family: 'RH'; font-weight: 700; font-size: 32px; color: #C9D0D8; }
    .tx .b b { color: #fff; }
""", f"""
    <div id="hd" class="led tm">{DOWN.format(s=28, c='#FFB020')}Turun tangga</div>
    <div id="cd" class="steel">
      <svg id="lg" viewBox="0 0 120 136">
        <ellipse id="q" cx="48" cy="36" rx="17" ry="34" transform="rotate(-12 48 36)"/>
        <path class="bone" d="M40 6 L58 68"/>
        <g id="shin"><path class="bone" d="M58 68 L50 124 L82 126"/></g>
        <circle cx="58" cy="68" r="10" fill="#14171B" stroke="#FFB020" stroke-width="4"/>
      </svg>
      <div class="tx"><div class="a rh"><em>OTOT PEHA</em> = brek</div><div class="b">bantu <b>kawal pergerakan lutut</b></div></div>
    </div>
""", f"""
    tl.fromTo("#hd", {{ x: -30, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.25, ease: "power3.out" }}, {r(max(0.05, T_TT1 - S['T1'] - 0.1))});
    tl.fromTo("#cd", {{ y: -24, opacity: 0, scale: 0.94 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)" }}, {r(T_OTOT - S['T1'] - 0.05)});
    tl.fromTo("#q", {{ opacity: 0.35 }}, {{ opacity: 1, duration: 0.35, yoyo: true, repeat: 7, ease: "sine.inOut" }}, {r(T_OTOT - S['T1'] + 0.2)});
    tl.fromTo("#shin", {{ rotation: 0, svgOrigin: "58 68" }}, {{ rotation: 28, svgOrigin: "58 68", duration: 0.7, yoyo: true, repeat: 4, ease: "sine.inOut" }}, {r(T_OTOT - S['T1'] + 0.2)});
    tl.fromTo("#cd .b", {{ opacity: 0.2 }}, {{ opacity: 1, duration: 0.25 }}, {r(T_KAWAL - S['T1'])});
""", z=7)

# ================================================================== 3. LOAD METER (chips y 300-364; meter x 690-880, y 392-830)
NSEG = 10
segs_html = "".join(f'<i class="sg" id="g{i}"></i>' for i in range(NSEG))
LEVELS = [(T_SKT, 4), (T_BKK, 6), (T_TT2, 7), (T_PRS, 10)]
mj = []
prev = 0
for t_, n in LEVELS:
    a = r(t_ - S["T2"])
    for i in range(prev, n):
        c = "#FF3B30" if i >= 7 else ("#FFB020" if i >= 4 else "#F4F6F8")
        mj.append(f'    tl.to("#g{i}", {{ backgroundColor: "{c}", boxShadow: "0 0 12px {c}", duration: 0.06 }}, {r(a + (i - prev) * 0.06)});')
    mj.append(f'    tl.set("#pct", {{ innerText: "{n * 10}%" }}, {a});')
    prev = n
add("beban", S["T2"], E_["T2"], """
    .chip { position: absolute; top: 300px; padding: 4px 20px 8px; border-radius: 14px; font-size: 50px; line-height: 1.05; opacity: 0;
            box-shadow: 0 6px 0 rgba(0,0,0,0.35), 0 10px 22px rgba(0,0,0,0.4); }
    #c1 { left: 120px; background: var(--rd); color: #fff; transform: rotate(-2deg); }
    #c2 { left: 338px; background: var(--am); color: #14171B; transform: rotate(2deg); }
    #mt { position: absolute; left: 690px; top: 392px; width: 190px; height: 438px; border-radius: 20px; padding: 14px 16px; opacity: 0; }
    #mt .lb { font-size: 28px; line-height: 1.1; color: var(--am); text-align: center; }
    #mt .lb.al { position: absolute; left: 0; right: 0; top: 14px; color: #FF5A4E; opacity: 0; }
    #bar { margin: 12px auto 0; width: 96px; display: flex; flex-direction: column-reverse; gap: 6px; }
    .sg { display: block; height: 22px; border-radius: 5px; background: rgba(244,246,248,0.1); }
    #pct { margin-top: 12px; font-size: 40px; line-height: 1; text-align: center; color: #fff; }
""", f"""
    <div class="chip rh" id="c1">SAKIT</div>
    <div class="chip rh" id="c2">BENGKAK</div>
    <div id="mt" class="led">
      <div class="lb tm" id="lb1">Beban<br>lutut</div>
      <div class="lb al tm" id="lb2">Lebih<br>muatan!</div>
      <div id="bar">{segs_html}</div>
      <div id="pct" class="tm">0%</div>
    </div>
""", f"""
    tl.fromTo("#mt", {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, {r(T_SKT - S['T2'] - 0.6)});
    tl.fromTo("#c1", {{ opacity: 0, scale: 2, rotation: -10 }}, {{ opacity: 1, scale: 1, rotation: -2, duration: 0.24, ease: "back.out(2.4)" }}, {r(T_SKT - S['T2'] - 0.02)});
    tl.fromTo("#c2", {{ opacity: 0, scale: 2, rotation: 10 }}, {{ opacity: 1, scale: 1, rotation: 2, duration: 0.24, ease: "back.out(2.4)" }}, {r(T_BKK - S['T2'] - 0.02)});
{chr(10).join(mj)}
    tl.set("#lb1", {{ opacity: 0 }}, {r(T_LAGI - S['T2'])});
    tl.set("#lb2", {{ opacity: 1 }}, {r(T_LAGI - S['T2'])});
    tl.to("#mt", {{ borderColor: "#FF3B30", duration: 0.08 }}, {r(T_LAGI - S['T2'])});
    tl.to("#mt", {{ x: 8, duration: 0.04, yoyo: true, repeat: 7, ease: "none" }}, {r(T_LAGI - S['T2'])});
    tl.to("#lb2", {{ opacity: 0.3, duration: 0.16, yoyo: true, repeat: 3, ease: "steps(1)" }}, {r(T_LAGI - S['T2'] + 0.3)});
""", z=7)

# ================================================================== 4. CALL BUTTON (top band y 300-508)
add("panggil", S["T3"], E_["T3"], """
    #cb { position: absolute; left: 120px; top: 300px; width: 768px; height: 208px; border-radius: 24px; padding: 18px 24px; opacity: 0; }
    #cb .k { font-size: 28px; color: var(--am); }
    #cb .q { margin-top: 8px; font-size: 52px; line-height: 1.02; color: #fff; }
    #bt { position: absolute; right: 26px; top: 26px; width: 156px; height: 156px; border-radius: 50%;
          background: radial-gradient(circle at 50% 40%, #CBD2DA, #7C858F); box-shadow: inset 0 -4px 0 rgba(0,0,0,0.35), 0 6px 14px rgba(0,0,0,0.5); }
    #rg { position: absolute; inset: 14px; border-radius: 50%; border: 6px solid #3A4048; background: #1B1F24;
          display: flex; align-items: center; justify-content: center; font-size: 30px; color: #6B737D; }
""", f"""
    <div id="cb" class="steel">
      <div class="k tm">&#9679; Panggil fisio</div>
      <div class="q rh">Ganggu aktiviti<br>harian? Datang check</div>
      <div id="bt"><div id="rg" class="tm">Check</div></div>
    </div>
""", f"""
    tl.fromTo("#cb", {{ y: -24, opacity: 0, scale: 0.94 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)" }}, {r(T_GANG - S['T3'] - 0.1)});
    tl.to("#bt", {{ scale: 0.9, duration: 0.07, yoyo: true, repeat: 1 }}, {r(T_CHECK - S['T3'])});
    tl.to("#rg", {{ borderColor: "#FFB020", color: "#14171B", backgroundColor: "#FFB020", boxShadow: "0 0 30px rgba(255,176,32,0.9)", duration: 0.1 }}, {r(T_CHECK - S['T3'] + 0.05)});
""", z=7)

# ================================================================== 5. THREE LIFT BUTTONS (top band y 300-510)
BTN = [("bk", CAL, "Book", "link di bio", T_BOOK), ("fw", PLUS, "Follow", "lagi tips", T_FOLLOW), ("km", BUBBLE, "Komen", "di bawah", T_KOMEN)]
bh, bj = [], []
for i, (bid, ic, lab, sub, t_) in enumerate(BTN):
    bh.append(f'      <div class="bt steel" id="{bid}" style="left: {120 + i * 264}px;"><div class="ic">{ic.format(s=46, c="#A9B1BB")}</div>'
              f'<div class="lb tm">{lab}</div><div class="sb rh">{sub}</div></div>')
    a = r(t_ - S["T4"])
    bj += [f'    tl.to("#{bid}", {{ scale: 0.92, duration: 0.07, yoyo: true, repeat: 1 }}, {a});',
           f'    tl.to("#{bid}", {{ borderColor: "#FFB020", boxShadow: "0 0 30px rgba(255,176,32,0.75)", duration: 0.1 }}, {r(a + 0.05)});',
           f'    tl.to("#{bid} .lb", {{ color: "#FFB020", textShadow: "0 0 10px rgba(255,176,32,0.9)", duration: 0.1 }}, {r(a + 0.05)});',
           f'    tl.to("#{bid} .ic path, #{bid} .ic rect", {{ stroke: "#FFB020", duration: 0.1 }}, {r(a + 0.05)});']
add("butang", S["T4"], E_["T4"], """
    #hd { position: absolute; left: 120px; top: 300px; padding: 4px 14px; border-radius: 10px; font-size: 28px; }
    .bt { position: absolute; top: 354px; width: 240px; height: 156px; border-radius: 22px; text-align: center; padding-top: 14px; }
    .ic { height: 48px; display: flex; justify-content: center; }
    .bt .lb { margin-top: 6px; font-size: 40px; line-height: 1; color: #fff; }
    .bt .sb { margin-top: 6px; font-weight: 700; font-size: 28px; color: #C9D0D8; }
""", f"""
    <div id="hd" class="led tm">Tekan butang</div>
{chr(10).join(bh)}
""", f"""
    tl.fromTo("#hd", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.05);
    tl.fromTo(".bt", {{ y: -24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.26, stagger: 0.08, ease: "back.out(1.8)" }}, 0.1);
{chr(10).join(bj)}
    tl.to("#hd, .bt", {{ opacity: 0, duration: 0.2 }}, {r(E_['T4'] - S['T4'] - DOOR_IN - 0.2)});
""", z=7)

# ================================================================== 6. CAPTIONS (lower band y 1104-1240, x 120-780)
for k, chunks in CAPS.items():
    end_k = E_[k] - (DOOR_IN + 0.15 if k == "T4" else 0)
    times = [film(k, a) for a, _ in chunks] + [r(end_k)]
    body, js = [], []
    for j, (_, txt) in enumerate(chunks):
        a, b = r(max(0, times[j] - S[k])), r(times[j + 1] - S[k])
        body.append(f'    <div class="cpn rh" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 16, clipPath: "inset(0 0 100% 0)" }}, {{ y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps{k}", S[k], E_[k], """
    .cpn { position: absolute; left: 120px; top: 1104px; width: 660px; text-align: center; opacity: 0; }
    .cpn span { display: inline-block; padding: 8px 24px 12px; border-radius: 14px; background: rgba(20,23,27,0.9); border: 2px solid #4A525C;
                box-shadow: inset 0 -5px 0 #FFB020; font-weight: 800; font-size: 40px; line-height: 1.16; color: #F4F6F8; white-space: nowrap; }
    .cpn em { font-style: normal; color: var(--am); }
""", "\n".join(body), "\n".join(js), z=7)

# ================================================================== 7. END CARD (lift doors)
add("endcard", BODY - DOOR_IN, TOTAL, """
    #bg { position: absolute; inset: 0; opacity: 0; background: radial-gradient(ellipse at 48% 38%, #2A3038 0%, #14171B 62%, #0A0C0E 100%); }
    .dr { position: absolute; top: 0; width: 540px; height: 1920px;
          background: repeating-linear-gradient(90deg, rgba(255,255,255,0.05) 0 2px, transparent 2px 7px), linear-gradient(90deg, #8E97A2, #C9D0D8 45%, #8E97A2);
          box-shadow: inset 0 0 40px rgba(0,0,0,0.35); }
    #dl { left: 0; border-right: 3px solid #4A525C; }
    #dr { left: 540px; border-left: 3px solid #4A525C; }
    .ctr { position: absolute; left: 148px; width: 740px; text-align: center; }
    #fd { position: absolute; left: 398px; top: 310px; width: 240px; height: 96px; border-radius: 16px; display: flex; align-items: center; justify-content: center; gap: 14px; z-index: 3; }
    #fd b { font-family: 'TM'; font-weight: 400; font-size: 70px; line-height: 1; }
    #fd span { font-size: 28px; }
    #e-t1 { top: 450px; font-size: 84px; line-height: 1.02; color: #fff; white-space: nowrap; }
    #e-t2 { top: 540px; font-size: 64px; line-height: 1.05; color: var(--am); white-space: nowrap; }
    .lo { left: 188px; width: 660px; }
    #e-brand { top: 652px; }
    #e-brand span { display: inline-flex; align-items: center; gap: 14px; padding: 10px 24px 10px 12px; border-radius: 18px; background: #F4F6F8;
                    color: #14171B; font-size: 32px; box-shadow: 0 10px 26px rgba(0,0,0,0.35); }
    #e-brand img { width: 54px; height: 54px; }
    #e-wa { top: 752px; }
    #e-wa span { display: inline-block; padding: 10px 30px 12px; border-radius: 40px; background: var(--am); color: #14171B; font-size: 44px;
                 box-shadow: 0 8px 0 #B37400, 0 16px 30px rgba(0,0,0,0.4); }
    #e-loc { top: 872px; left: 258px; width: 520px; font-size: 30px; line-height: 1.3; color: #C9D0D8; }
    #ct { position: absolute; inset: 0; opacity: 0; }
""", f"""
    <div id="bg"></div>
    <div id="ct">
      <div class="ctr rh" id="e-t1">Turun tangga</div>
      <div class="ctr rh" id="e-t2">tanpa sakit lutut.</div>
      <div class="ctr lo rh" id="e-brand"><span><img src="assets/logo_urban.png" alt="">Urban Sports &amp; Rehab Centre</span></div>
      <div class="ctr lo rh" id="e-wa"><span>WhatsApp 017-800 8083</span></div>
      <div class="ctr tm" id="e-loc">Taman Mount Austin,<br>Johor Bahru</div>
    </div>
    <div class="dr" id="dl"></div><div class="dr" id="dr"></div>
    <div id="fd" class="led">{DOWN.format(s=40, c='#FFB020')}<b id="fg">1</b><span class="tm">Lobi</span></div>
""", f"""
    tl.fromTo("#dl, #dr", {{ scale: 1.04 }}, {{ scale: 1, duration: 0.25, ease: "power2.out" }}, 0);
    tl.fromTo("#fd", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)" }}, 0.05);
    tl.set("#bg, #ct", {{ opacity: 1 }}, {DOOR_IN});
    tl.set("#fg", {{ innerText: "G" }}, {r(DOOR_IN + 0.35)});
    tl.fromTo("#fg", {{ y: -24, opacity: 0.2 }}, {{ y: 0, opacity: 1, duration: 0.14, immediateRender: false }}, {r(DOOR_IN + 0.35)});
    tl.to("#dl", {{ x: -560, duration: 0.55, ease: "power2.inOut" }}, {r(DOOR_IN + 0.6)});
    tl.to("#dr", {{ x: 560, duration: 0.55, ease: "power2.inOut" }}, {r(DOOR_IN + 0.6)});
    tl.fromTo("#e-t1", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.28, ease: "power3.out" }}, {r(DOOR_IN + 0.85)});
    tl.fromTo("#e-t2", {{ opacity: 0, scale: 1.2 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)" }}, {r(DOOR_IN + 1.0)});
    tl.fromTo("#e-brand", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, {r(DOOR_IN + 1.15)});
    tl.fromTo("#e-wa", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, {r(DOOR_IN + 1.3)});
    tl.fromTo("#e-loc", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {r(DOOR_IN + 1.2)});
    tl.to("#e-wa span", {{ scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {r(DOOR_IN + 2.4)});
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), few and quiet
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("lbutton", 0.02, 0.2)] + [("lclick", t_, 0.12) for t_, _ in FLOORS[1:]]
CUES += [("walert", T_LUTUT, 0.16), ("thud", T_SAKIT, 0.32)]
CUES += [("pop", T_OTOT, 0.14)]
CUES += [("whoosh_a", S[k], 0.12) for k in ORDER[1:]] + [("whoosh_a", BODY, 0.12)]
CUES += [("pop", T_SKT, 0.14), ("pop", T_BKK, 0.14), ("walert", T_LAGI, 0.16)]
CUES += [("lbutton", T_CHECK, 0.24)]
CUES += [("lclick", t_, 0.2) for t_ in (T_BOOK, T_FOLLOW, T_KOMEN)]
CUES += [("ldoor", BODY + 0.95, 0.3), ("chime", BODY + 0.35, 0.22)]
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
TRK = {}
for c in {s["clip"] for s in SEG.values()}:
    p = os.path.join(HERE, f"track_{c}.json")
    TRK[c] = json.load(open(p)) if os.path.exists(p) else None


def head_c(clip, src):
    tr = TRK[clip]
    if not tr:
        return 540, 800
    k = min(range(len(tr)), key=lambda i: abs(tr[i]["t"] - src))
    bs = [h["box"] for h in tr[k]["heads"] if h["box"][2] - h["box"][0] > 120] or [[340, 540, 700, 1040]]
    b = max(bs, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
    return int((b[0] + b[2]) / 2), int((b[1] + b[3]) / 2)


vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    talk = k.startswith("T")
    ox, oy = head_c(s["clip"], s["src"] + s["dur"] / 2) if talk else (540, 1300)
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="{'true' if talk else 'false'}" data-volume="{1 if talk else 0}" data-audio-group="voice"{'' if talk else ' muted'} playsinline></video>
      </div>''')
    # transition at every cut: "lift drop" whip, outgoing slides up with blur, incoming rises in from below
    if True:
        js.append(f'tl.to("#w{i}", {{ y: -280, filter: "blur(16px)", duration: 0.16, ease: "power2.in" }}, {r(s["start"] + s["dur"] - 0.16)});')
    if i > 0:
        js.append(f'tl.fromTo("#w{i}", {{ y: 320, filter: "blur(16px)" }}, {{ y: 0, filter: "blur(0px)", duration: 0.22, ease: "power3.out" }}, {s["start"]});')
    if i == 0:
        js.append(f'tl.fromTo("#w0", {{ scale: 1.0 }}, {{ scale: 1.05, duration: {s["dur"]}, ease: "none" }}, 0);')
        js.append(f'tl.fromTo("#w0", {{ x: 0 }}, {{ x: 12, duration: 0.04, yoyo: true, repeat: 7, ease: "none", immediateRender: false }}, {T_SAKIT});')
    else:
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.06 }}, {{ scale: 1.0, duration: 0.22, ease: "power2.out" }}, {s["start"]});')
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.0 }}, {{ scale: 1.035, duration: {r(s["dur"] - 0.22)}, ease: "none", immediateRender: false }}, {r(s["start"] + 0.22)});')

QUIET = 0.06
pts = [{"t": 0, "v": 0.16}, {"t": 0.4, "v": QUIET}, {"t": r(BODY - DOOR_IN), "v": QUIET},
       {"t": r(BODY + 0.2), "v": 0.8}, {"t": r(TOTAL - 0.9), "v": 0.8}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
VO = (f'      <audio id="vo" class="clip" src="assets/footage/WA0011_vo.wav" data-start="0" data-duration="{VO_DUR}" '
      f'data-volume="1" data-track-index="14" data-audio-group="voice"></audio>')
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{r(BODY - DOOR_IN)}" data-track-index="3">
{chr(10).join(hosts)}
{VO}
      <audio id="music" class="clip" src="assets/music/riley.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
             data-volume="1" data-track-index="15" data-audio-group="music" data-fade-in="0.1"
             data-automation="{json.dumps(mus_auto).replace('"', '&quot;')}"></audio>
{chr(10).join(sfx_tags)}"""
if CLEAN:
    OVER = VO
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #14171B; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 16px; background: #fff; border: 3px solid #FFB020; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 10; font: 800 44px RH, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("beats lutut/sakit", T_LUTUT, T_SAKIT, "otot", T_OTOT, "meter", [x for x, _ in LEVELS], T_LAGI, "check", T_CHECK, "btns", T_BOOK, T_FOLLOW, T_KOMEN)

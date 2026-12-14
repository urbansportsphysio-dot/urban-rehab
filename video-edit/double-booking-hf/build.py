"""HyperFrames project generator: skit "POV: Bila frontdesk book 2 patient dalam 1 masa" (Urban Sports & Rehab Centre).

Source: one 9.93 s clip, WA0048 (576x1024 30 fps, -90 rotation; proxy 1080x1920). The physio (blue scrubs) treats two
patients at once:
- one hand on the shoulder of the seated patient (maroon shirt, left)
- the other hand holds a device on the patient lying on the bed (grey shirt, right)
At 5.0-7.5 s he turns to the lying patient and raises a hand, and the lying patient laughs. From 8 s he smiles awkwardly.

Audio: no dialogue. There is a murmur at 1.4-2.1 s (Whisper guesses "Okey, tak apa", p 0.4-0.8, not reliable) and
laughter at 5.0-7.5 s. "Terima kasih kerana menonton" is Whisper inventing words on room tone. The clip audio is kept
(levelled to -16 LUFS) for the laugh.

Edit:
- 0-2.6 kept.
- 2.6-3.6 (an identical static second) cut; the jump is masked by a booking-system "glitch".
- 3.6-9.93 kept.
- The last frame is frozen for 1.4 s under the "TRIPLE BOOKING?!" alarm.
- End card.

Look (new, unlike every earlier video): "Sistem Tempahan", a booking / calendar app.
- POV title as a calendar header.
- A day-view card with the 10:00 slot holding two overlapping bookings and a red "BERTINDIH" badge. A third one drops in
  at the end.
- The story told as phone notifications (Pesakit B, Fisio, Frontdesk).
- An alarm stamp, and a "Tempahan disahkan" confirmation-screen end card.
Palette: indigo #4F46E5, ink #1E1B4B, lavender #EEF0FF, alert red #FF4D4F, amber #FFB020; booking A maroon #9B1C31,
booking B slate #64748B.
Fonts (not used before): Plus Jakarta Sans (UI), DM Mono (times).

Faces (track_WA0048.json, HeadSeg every 0.1 s):
- physio: x 376-755, y 503-987
- seated patient: x 84-565, y 1025-1399
- lying patient: x 673-913, y 1059-1370
Graphics live in the top band (y 296-492) and the left column (x 120-366, y 556-906), inside the TikTok/IG zone.

usage: python build.py <hyperframes_project_dir> [--preview] [--clean]
"""
import json, os, sys

PROJ = sys.argv[1]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, W, H = 30, 1080, 1920


def r(x):
    return round(x, 3)


EDIT = [(0.0, 2.6), (3.6, 9.93)]
SEG, t = [], 0.0
for a, b in EDIT:
    SEG.append(dict(src=a, start=r(t), dur=r(b - a))); t += b - a
VID_END = r(t)                     # 8.93
FREEZE = 1.4
BODY = r(VID_END + FREEZE)
END = 3.4
TOTAL = r(BODY + END)
T_CUT = SEG[1]["start"]


def film(src):
    for s in SEG:
        if s["src"] <= src <= s["src"] + s["dur"] + 1e-6:
            return r(s["start"] + src - s["src"])
    raise ValueError(src)


T_TITLE_OUT = 3.75
T_N1, T_N2, T_N3 = T_TITLE_OUT, r(film(6.0) + 0.25), film(7.6)      # Pesakit B / Fisio (he raises a hand at 6.0) / Frontdesk
T_THIRD = r(T_N3 + 0.45)                                  # third booking drops into the slot
T_ALARM = VID_END                                         # on the freeze

ROOT_CSS = ("--indigo: #4F46E5; --ink: #1E1B4B; --lav: #EEF0FF; --red: #FF4D4F; --amber: #FFB020; --mint: #22C55E; "
            "--bA: #9B1C31; --bB: #64748B; --bC: #FFB020; --white: #FFFFFF;")
FONT_FACE = " ".join(
    [f"@font-face {{ font-family: 'PJS'; src: url('assets/fonts/plus-jakarta-sans-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
     for w in (500, 700, 800)] +
    ["@font-face { font-family: 'DMM'; src: url('assets/fonts/dm-mono-latin-500-normal.woff2') format('woff2'); font-weight: 500; font-display: block; }"])
BASE_CSS = """
    .ui { font-family: 'PJS', sans-serif; }
    .mono { font-family: 'DMM', monospace; font-weight: 500; }
"""
CAL = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none"><rect x="3" y="5" width="18" height="16" rx="3" fill="#FFFFFF"/>'
       '<rect x="3" y="5" width="18" height="5" rx="2" fill="#FF4D4F"/><path d="M8 3v4M16 3v4" stroke="#1E1B4B" stroke-width="2" stroke-linecap="round"/>'
       '<path d="M7 14h3M11 14h3M15 14h2M7 17.5h3M11 17.5h3" stroke="#1E1B4B" stroke-width="1.8" stroke-linecap="round"/></svg>')
WARN = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 3l10 18H2z" fill="#FFFFFF"/>'
        '<path d="M12 10v5" stroke="#FF4D4F" stroke-width="2.6" stroke-linecap="round"/><circle cx="12" cy="18" r="1.5" fill="#FF4D4F"/></svg>')


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} color: var(--ink); }}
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


# ================================================================== 1. POV TITLE as a calendar header (top band, 0-3.9)
add("title", 0, T_TITLE_OUT, """
    #tt { position: absolute; left: 120px; top: 300px; width: 768px; border-radius: 26px; overflow: hidden; background: var(--white);
          box-shadow: 0 18px 40px rgba(30,27,75,0.35); }
    #tt .hd { display: flex; align-items: center; gap: 14px; padding: 12px 22px; background: var(--indigo); color: #fff; font-size: 30px; font-weight: 800; letter-spacing: 0.04em; }
    #tt .hd .mono { margin-left: auto; font-size: 30px; opacity: 0.9; }
    #tt .bd { padding: 14px 26px 18px; font-size: 54px; white-space: nowrap; line-height: 1.08; font-weight: 800; color: var(--ink); }
    #tt .bd b { color: var(--indigo); }
    #tt .bd i { font-style: normal; color: var(--red); }
""", f"""
    <div id="tt" class="ui"><div class="hd">{CAL.format(s=38)}<span>POV</span><span class="mono">ISNIN &middot; 10:00 PG</span></div>
      <div class="bd" id="tl">Bila <b>frontdesk</b> book<br><i>2 patient</i> dalam 1 masa</div></div>
""", f"""
    tl.fromTo("#tt", {{ y: -60, opacity: 0, scale: 0.94 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)" }}, 0.02);
    tl.fromTo("#tl", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, 0.2);
    tl.to("#tt", {{ x: 10, duration: 0.04, yoyo: true, repeat: 5, ease: "none" }}, {r(T_CUT)});
    tl.to("#tt", {{ y: -40, opacity: 0, duration: 0.22, ease: "power2.in" }}, {r(T_TITLE_OUT - 0.24)});
""", z=8)

# ================================================================== 2. DAY-VIEW CARD (left column x 120-366, y 556-906)
add("cal", 0.5, BODY, """
    #cd { position: absolute; left: 120px; top: 556px; width: 246px; height: 350px; border-radius: 22px; background: rgba(255,255,255,0.97);
          box-shadow: 0 10px 22px rgba(30,27,75,0.35); overflow: hidden; }
    #cd .hd { padding: 10px 16px 8px; background: var(--lav); font-size: 28px; font-weight: 800; color: var(--indigo); }
    #cd .row { position: absolute; left: 0; right: 0; height: 2px; background: #E3E5F5; }
    #cd .tm { position: absolute; left: 10px; font-size: 28px; color: #6B6E9E; }
    .ev { position: absolute; top: 100px; height: 172px; border-radius: 12px; padding: 8px 8px; color: #fff; font-weight: 800; font-size: 28px; line-height: 1.05;
          box-shadow: 0 6px 14px rgba(0,0,0,0.2); transform-origin: 50% 0%; }
    .ev small { display: block; margin-top: 4px; font-size: 28px; font-weight: 700; opacity: 0.9; }
    #eA { left: 84px; width: 78px; background: var(--bA); }
    #eB { left: 160px; width: 78px; background: var(--bB); }
    #eC { left: 84px; width: 154px; top: 186px; height: 84px; background: var(--bC); color: var(--ink); text-align: center; padding-top: 8px; }
    #bad { position: absolute; left: 10px; right: 10px; top: 288px; padding: 8px 0 10px; border-radius: 12px; background: var(--red); color: #fff;
           text-align: center; font-size: 28px; font-weight: 800; letter-spacing: 0.04em; }
""", f"""
    <div id="cd" class="ui"><div class="hd">Isnin</div>
      <div class="row" style="top: 94px;"></div><div class="row" style="top: 186px;"></div>
      <div class="tm mono" style="top: 98px;">10</div>
      <div class="ev" id="eA">A<small>Bahu</small></div><div class="ev" id="eB">B<small>Bahu</small></div>
      <div class="ev" id="eC">C ???</div>
      <div id="bad">{WARN.format(s=26)} BERTINDIH</div></div>
""", f"""
    tl.fromTo("#cd", {{ x: -60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power3.out" }}, 0);
    tl.fromTo("#eA", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.25, ease: "back.out(2)" }}, 0.2);
    tl.fromTo("#eB", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.25, ease: "back.out(2)" }}, 0.45);
    tl.fromTo("#bad", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "back.out(3)" }}, 0.6);
    tl.to("#bad", {{ backgroundColor: "#B91C1C", duration: 0.2, yoyo: true, repeat: {int((BODY - 1.6) / 0.4)}, ease: "steps(1)" }}, 0.9);
    tl.to("#cd", {{ x: 8, duration: 0.04, yoyo: true, repeat: 5, ease: "none" }}, {r(T_CUT - 0.5)});
    tl.fromTo("#eC", {{ y: -260, opacity: 0, rotation: -12 }}, {{ y: 0, opacity: 1, rotation: -4, duration: 0.35, ease: "bounce.out" }}, {r(T_THIRD - 0.5)});
    tl.to("#eA, #eB", {{ scaleX: 0.92, duration: 0.15, yoyo: true, repeat: 1 }}, {r(T_THIRD - 0.2)});
    tl.to("#cd", {{ rotation: -3, x: 6, duration: 0.06, yoyo: true, repeat: 7, ease: "none" }}, {r(T_ALARM - 0.5)});
""", z=7)

# ================================================================== 3. NOTIFICATIONS (top band, after the title)
NOTES = [("n1", T_N1, T_N2, "PB", "#64748B", "Pesakit B", "Bang, sini pun sakit!"),
         ("n2", T_N2, T_N3, "FS", "#4F46E5", "Fisio", "Sabar, tangan 2 je!"),
         ("n3", T_N3, T_ALARM, "FD", "#FF4D4F", "Frontdesk", "Bang, ada sorang lagi baru sampai!")]
nb, nj = [], []
base = T_N1
for nid, a, b, ini, col, who, msg in NOTES:
    nb.append(f'''    <div class="nt ui" id="{nid}"><div class="av" style="background: {col};">{ini}</div>
      <div class="tx"><div class="w">{who}<span class="mono">sekarang</span></div><div class="m">{msg}</div></div></div>''')
    nj += [f'    tl.set("#{nid}", {{ opacity: 1 }}, {r(a - base)});',
           f'    tl.fromTo("#{nid}", {{ y: -24, scale: 0.96 }}, {{ y: 0, scale: 1, duration: 0.32, ease: "back.out(1.7)" }}, {r(a - base)});',
           f'    tl.to("#{nid}", {{ y: -70, opacity: 0, duration: 0.18, ease: "power2.in" }}, {r(b - base - 0.18)});']
add("notes", base, T_ALARM, """
    .nt { position: absolute; left: 120px; top: 312px; width: 768px; min-height: 150px; display: flex; align-items: center; gap: 20px; padding: 18px 24px;
          border-radius: 30px; background: rgba(255,255,255,0.96); box-shadow: 0 18px 40px rgba(30,27,75,0.35); opacity: 0; }
    .av { flex: none; width: 92px; height: 92px; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: #fff;
          font-size: 34px; font-weight: 800; }
    .tx { flex: 1; }
    .w { display: flex; justify-content: space-between; align-items: baseline; font-size: 32px; font-weight: 800; color: var(--ink); }
    .w .mono { font-size: 28px; color: #6B6E9E; }
    .m { margin-top: 4px; font-size: 44px; line-height: 1.1; font-weight: 700; color: var(--ink); }
""", "\n".join(nb), "\n".join(nj), z=8)

# ================================================================== 4. ALARM STAMP (top band, through the freeze)
add("alarm", T_ALARM, BODY, """
    #al { position: absolute; left: 120px; top: 300px; width: 768px; padding: 16px 0 20px; text-align: center; border-radius: 26px; background: var(--red);
          color: #fff; box-shadow: 0 0 0 8px rgba(255,77,79,0.35), 0 18px 40px rgba(30,27,75,0.4); }
    #al .k { font-size: 30px; font-weight: 800; letter-spacing: 0.16em; opacity: 0.95; display: flex; align-items: center; justify-content: center; gap: 12px; }
    #al .b { font-size: 92px; line-height: 1; font-weight: 800; letter-spacing: -0.01em; }
""", f"""
    <div id="al" class="ui"><div class="k">{WARN.format(s=36)} AMARAN SISTEM</div><div class="b">TRIPLE BOOKING?!</div></div>
""", """
    tl.fromTo("#al", { scale: 1.6, opacity: 0, rotation: -6 }, { scale: 1, opacity: 1, rotation: -2, duration: 0.28, ease: "back.out(2.2)" }, 0);
    tl.to("#al", { backgroundColor: "#B91C1C", duration: 0.18, yoyo: true, repeat: 9, ease: "steps(1)" }, 0.3);
    tl.to("#al", { x: 7, duration: 0.05, yoyo: true, repeat: 9, ease: "none" }, 0.28);
""", z=9)

# ================================================================== 5. END CARD (booking confirmation screen)
add("endcard", BODY, TOTAL, """
    #ec { position: absolute; inset: 0; background: linear-gradient(180deg, #EEF0FF 0%, #DDE1FF 100%); }
    .ctr { position: absolute; left: 120px; width: 768px; text-align: center; }
    #e-ok { top: 300px; }
    #e-ok span { display: inline-flex; width: 140px; height: 140px; border-radius: 50%; background: var(--mint); align-items: center; justify-content: center;
                 box-shadow: 0 14px 30px rgba(34,197,94,0.4); }
    #e-k { top: 468px; font-size: 30px; font-weight: 800; letter-spacing: 0.14em; color: var(--indigo); }
    #e-t { top: 512px; font-size: 84px; line-height: 1.0; font-weight: 800; color: var(--ink); }
    #e-card { top: 712px; left: 170px; width: 668px; padding: 18px 26px; border-radius: 24px; background: #fff; text-align: left;
              box-shadow: 0 14px 34px rgba(30,27,75,0.18); }
    #e-card .r { display: flex; align-items: center; gap: 16px; font-size: 34px; font-weight: 700; color: var(--ink); }
    #e-card .r + .r { margin-top: 10px; }
    #e-card .r i { flex: none; width: 18px; height: 18px; border-radius: 50%; background: var(--indigo); }
    #e-brand { top: 920px; left: 120px; width: 660px; }
    #e-brand span { display: inline-flex; align-items: center; gap: 14px; padding: 8px 24px 8px 10px; border-radius: 18px; background: #fff; font-size: 34px; font-weight: 800;
                    box-shadow: 0 10px 24px rgba(30,27,75,0.18); }
    #e-brand img { width: 58px; height: 58px; }
    #e-wa { top: 1030px; left: 120px; width: 660px; }
    #e-wa span { display: inline-block; padding: 10px 30px 12px; border-radius: 40px; background: var(--indigo); color: #fff; font-size: 44px; font-weight: 800;
                 box-shadow: 0 10px 0 #3730A3, 0 18px 30px rgba(30,27,75,0.3); }
    #e-loc { top: 1140px; left: 120px; width: 660px; font-size: 30px; font-weight: 800; letter-spacing: 0.08em; color: #4B4F86; }
""", f"""
    <div id="ec" class="ui">
      <div class="ctr" id="e-ok"><span><svg width="90" height="90" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></span></div>
      <div class="ctr" id="e-k">TEMPAHAN DISAHKAN</div>
      <div class="ctr" id="e-t">1 slot,<br>1 pesakit.</div>
      <div class="ctr" id="e-card"><div class="r"><i></i>Fisio fokus pada anda je</div><div class="r"><i></i>Tak payah tunggu giliran</div></div>
      <div class="ctr" id="e-brand"><span><img src="assets/logo_urban.png" alt="">Urban Sports &amp; Rehab Centre</span></div>
      <div class="ctr" id="e-wa"><span>Tempah: 017-800 8083</span></div>
      <div class="ctr" id="e-loc">TAMAN MOUNT AUSTIN, JB</div>
    </div>
""", """
    tl.fromTo("#ec", { y: 1920 }, { y: 0, duration: 0.42, ease: "power3.out" }, 0);
    tl.fromTo("#e-ok span", { scale: 0 }, { scale: 1, duration: 0.35, ease: "back.out(3)" }, 0.35);
    tl.fromTo("#e-ok path", { strokeDasharray: 30, strokeDashoffset: 30 }, { strokeDashoffset: 0, duration: 0.3, ease: "power2.out" }, 0.55);
    tl.fromTo("#e-k", { opacity: 0 }, { opacity: 1, duration: 0.2 }, 0.6);
    tl.fromTo("#e-t", { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.7);
    tl.fromTo("#e-card", { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 0.85);
    tl.fromTo("#e-brand", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.28, ease: "back.out(2)" }, 1.0);
    tl.fromTo("#e-wa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 1.1);
    tl.fromTo("#e-loc", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 1.2);
    tl.to("#e-wa span", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.3);
""", z=9)

# ================================================================== SFX
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("fswipe", 0.02, 0.3), ("npebble", 0.12, 0.35), ("pop", 0.72, 0.22), ("pop", 0.97, 0.22), ("err", 1.12, 0.3),
        ("glitch6", T_CUT - 0.02, 0.4), ("sglitch", T_CUT + 0.02, 0.25),
        ("fswipe", T_TITLE_OUT - 0.2, 0.2),
        ("ngym", T_N1 + 0.05, 0.4), ("npebble", T_N2 + 0.05, 0.4), ("nbalafon", T_N3 + 0.05, 0.4),
        ("denied", T_THIRD, 0.4), ("pop", T_THIRD + 0.05, 0.2),
        ("alarm1", T_ALARM, 0.32), ("alarm1", T_ALARM + 0.95, 0.28), ("sglitch", T_ALARM - 0.02, 0.3), ("punch", T_ALARM + 0.02, 0.4), 
        ("whoosh_a", BODY - 0.08, 0.3), ("confirm", BODY + 0.4, 0.35), ("pop", BODY + 0.75, 0.22), ("ping", BODY + 1.12, 0.22),
        ("twinkle", BODY + 2.3, 0.22)]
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
vids, js = [], []
for i, s in enumerate(SEG):
    vids.append(f'''      <div id="w{i}" class="vw">
        <video id="v{i}" class="clip" src="assets/footage/WA0048.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="true" data-volume="1" data-audio-group="voice" playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#w{i}", {{ scale: 1 }}, {{ scale: 1.03, duration: {s["dur"]}, ease: "none" }}, {s["start"]});')
js.append(f'tl.fromTo("#w1", {{ x: -18, skewX: 6 }}, {{ x: 0, skewX: 0, duration: 0.2, ease: "steps(4)", immediateRender: false }}, {r(T_CUT)});')
vids.append(f'''      <div id="wf" class="vw"><img id="frz" class="clip" src="assets/footage/last.png" alt="" data-start="{VID_END}" data-duration="{FREEZE}" data-track-index="1"></div>''')
js.append(f'tl.fromTo("#wf", {{ scale: 1.03 }}, {{ scale: 1.08, duration: {FREEZE}, ease: "power2.out" }}, {VID_END});')
js.append(f'tl.fromTo("#frz", {{ filter: "saturate(1)" }}, {{ filter: "saturate(0.35) contrast(1.1)", duration: 0.2 }}, {VID_END});')

pts = [{"t": 0, "v": 0.3}, {"t": r(T_N1 - 0.2), "v": 0.3}, {"t": r(T_N1 + 0.1), "v": 0.2}, {"t": r(T_N3), "v": 0.2},
       {"t": r(T_N3 + 0.3), "v": 0.3}, {"t": r(T_ALARM - 0.05), "v": 0.3}, {"t": r(T_ALARM + 0.05), "v": 0.06}, {"t": r(BODY - 0.1), "v": 0.06},
       {"t": r(BODY + 0.3), "v": 0.6}, {"t": r(TOTAL - 0.9), "v": 0.6}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <audio id="music" class="clip" src="assets/music/hyperfun.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
             data-volume="1" data-track-index="15" data-audio-group="music" data-fade-in="0.1"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #EEF0FF; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; transform-origin: 560px 760px; }}
      .vw video, .vw img {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #wf {{ z-index: 2; }}
      #logo {{ position: absolute; left: 119px; top: 228px; width: 62px; height: 62px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid #4F46E5; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 10; font: 800 44px PJS, sans-serif; color: rgba(255,255,255,0.55); letter-spacing: 0.2em; }}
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
print("wrote project:", TOTAL, "s,", len(CUES), "sfx on", len(lanes_end), "lanes; cut", T_CUT, "notes", T_N1, T_N2, T_N3, "third", T_THIRD, "alarm", T_ALARM)

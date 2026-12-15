"""HyperFrames project generator: "Otot ketat & sore lepas workout? Sports massage untuk recovery" (Urban Sports & Rehab).

Source: Drive folder 1HGKwDpfiRLr2OKCVIvRORYvsy4t-jIss. Phone clips stored landscape with a -90 rotation (portrait
after rotation), scaled to 1080x1920 proxies, voice levelled to -16 LUFS (voice_prep.sh):
- WA0036: the physio by the wall bars with a medicine ball.
- WA0037: the physio seated in the gym, tossing the ball. WA0040 is the same take at a lower resolution (not used).
- WA0039: the physio by the machines. Two takes of the same line; the second, complete take is used.
- WA0041: the physio by the testimonial wall, CTA.
- WA0042: a patient doing medicine-ball squat throws at the wall bars (B-roll, no speech; Whisper's "Terima kasih
  kerana menonton" is invented on room tone).

Transcript (faster-whisper large-v3; unsure words marked with ?):
- WA0036: "Baru lepas finish korang punya workout(? 'hair out'). So kalau korang nak dapatkan recovery..."
- WA0037: "Of course, after dah lepas finish semua exercise(? 'aerobics'), dah berlari, dah pushing, dah pulling, buat semua
  activity, anda punya muscle(? 'masa') mesti akan rasa ketat dan mesti akan rasa sore(? 'sonos')."
- WA0039: "So kalau anda nak dapatkan sports(? 'spa/small') massage, [take 1 breaks off] ... boleh datang dekat Urban
  Sports Centre untuk kita dapatkan recovery untuk anda."
- WA0041: "So kalau nak booking (? 'berman'), boleh tekan link dekat bio. Kalau nak lebih banyak tips boleh follow kita
  punya account."

Edit (film order):
1. Hook: B-roll WA0042 (squat throw, 1.5x) under the voice "Baru lepas finish", hard cut to WA0036 "korang punya
   workout?".
2. WA0037 from "dah berlari" (the repeated "lepas finish" lead-in is cut).
3. WA0039 take 2.
4. WA0041 CTA.
5. End card.
Cut: WA0036's "so kalau korang nak dapatkan recovery" (said again, better, in WA0039), WA0039 take 1, the pauses.

Look (new, unlike every earlier video): "Bateri Otot", a phone battery for the muscles.
- Hook: big title + a LOW BATTERY 12% warning.
- WA0037: the battery drains as each activity is said (LARI / PUSH / PULL / AKTIVITI), then turns red on KETAT / SORE.
- WA0039: the battery plugs in on "sports massage" and charges to 100% on "recovery".
- WA0041: a clinic card with TEMPAH SESI (link di bio) and FOLLOW buttons that get tapped.
- End card: battery 100%, brand, WhatsApp.
Palette: charcoal #0F1217, charge green #3DDC84, low red #FF3B5C, amber #FFB547, white #F4F6F8.
Fonts (not used before): Unbounded (display), Sora (UI and captions).

Faces (track_*.json, HeadSeg every 0.1 s): talk shots y 422-1030, so the top widgets end above y 410 on WA0039 and
above y 520 elsewhere; captions sit in the lower band y 1050-1240, x 120-780.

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
EDIT = [("HB", "WA0042", 1.00, 2.40, 1.5), ("HK", "WA0036", 2.32, 4.08, 1), ("T1", "WA0037", 2.72, 8.80, 1),
        ("T2", "WA0039", 3.22, 8.08, 1), ("T3", "WA0041", 0.34, 4.72, 1)]
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b, rate in EDIT:
    d = (b - a) / rate
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(d), rate=rate); t += d; ORDER.append(k)
BODY = r(t)
END = 3.3
TOTAL = r(BODY + END)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}
VO_SRC = (1.02, 1.02 + SEG["HB"]["dur"])      # WA0036 "Baru lepas finish" under the B-roll


def film(k, src):
    return r(S[k] + (src - SEG[k]["src"]) / SEG[k]["rate"])


T_WORKOUT = film("HK", 3.62)
T_ACT = [film("T1", 2.96), film("T1", 3.60), film("T1", 4.30), film("T1", 4.98)]
T_KETAT, T_SORE = film("T1", 7.04), film("T1", 8.10)
T_MASSAGE, T_URBAN, T_RECOV = film("T2", 3.96), film("T2", 4.80), film("T2", 7.12)
T_TEKAN, T_FOLLOW = film("T3", 1.42), film("T3", 3.60)

CAPS = {
    "T1": [(2.72, "Dah <em>berlari</em>, <em>pushing</em>,<br><em>pulling</em>, semua activity,"),
           (5.40, "Otot mesti rasa <em class=\"r\">ketat</em><br><span class=\"l2\">dan <em class=\"r\">sore</em>!</span>")],
    "T2": [(3.22, "Nak dapatkan<br><em>sports massage</em>?"), (4.64, "Datang ke <em>Urban</em><br>untuk <em>recovery</em> anda.")],
    "T3": [(0.34, "<em>Booking</em>? Tekan<br><em>link di bio</em>"), (2.36, "Nak lebih <em>tips</em>?<br><em>Follow</em> kami!")],
}

# ------------------------------------------------------------------ look
ROOT_CSS = "--ch: #0F1217; --gn: #3DDC84; --rd: #FF3B5C; --am: #FFB547; --wt: #F4F6F8; --gr: #9AA3AF;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("UB", "unbounded", (700, 800, 900)), ("SO", "sora", (600, 700, 800))) for w in ws)
BASE_CSS = """
    .ub { font-family: 'UB', sans-serif; font-weight: 900; }
    .so { font-family: 'SO', sans-serif; font-weight: 700; }
    .card { background: rgba(15,18,23,0.9); border: 2px solid rgba(244,246,248,0.14); box-shadow: 0 12px 28px rgba(0,0,0,0.45); }
"""
BOLT = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M13.5 2L4 14h7l-1.5 8L20 10h-7z" fill="{c}"/></svg>'
PLUG = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M8 2v5M16 2v5" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/>'
        '<path d="M5 7h14v4a7 7 0 0 1-14 0z" fill="{c}"/><path d="M12 18v4" stroke="{c}" stroke-width="2.6" stroke-linecap="round"/></svg>')
WARN = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2.5l10.5 19h-21z" fill="{c}"/><path d="M12 9v6" stroke="{k}" stroke-width="2.6" stroke-linecap="round"/><circle cx="12" cy="18.2" r="1.4" fill="{k}"/></svg>'
CHECK = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M4.5 12.5l5 5L19.5 7" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLUS = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/></svg>'
LINK = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M7 17L17 7M9 7h8v8" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def battery(bid, w, h, pct, color):
    """A horizontal battery: shell + cap + fill (scaleX) + 4 segment ticks."""
    ticks = "".join(f'<i style="left:{round(w * j / 5)}px"></i>' for j in range(1, 5))
    return (f'<div class="bat" id="{bid}" style="width:{w}px;height:{h}px"><div class="cap"></div>'
            f'<div class="fill" style="background:{color}" data-pct="{pct / 100}"></div><div class="tk">{ticks}</div></div>')


BAT_CSS = """
    .bat { position: relative; border: 5px solid var(--wt); border-radius: 16px; padding: 6px; }
    .bat .cap { position: absolute; right: -17px; top: 50%; width: 10px; height: 40%; margin-top: -0; transform: translateY(-50%); border-radius: 0 6px 6px 0; background: var(--wt); }
    .bat .fill { position: absolute; left: 6px; top: 6px; right: 6px; bottom: 6px; border-radius: 9px; transform-origin: 0 50%; }
    .bat .tk i { position: absolute; top: 6px; bottom: 6px; width: 4px; background: rgba(15,18,23,0.55); }
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} color: var(--wt); }}
{BASE_CSS}
{BAT_CSS}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-duration="{dur}">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    document.querySelectorAll(".bat .fill").forEach(function (el) {{ tl.set(el, {{ scaleX: +el.dataset.pct }}, 0); }});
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


# ================================================================== 1. HOOK: title (top band) + LOW BATTERY (lower band)
tw = r(T_WORKOUT)
add("hook", 0, E_["HK"], f"""
    #tt {{ position: absolute; left: 120px; top: 300px; padding: 14px 26px 18px; border-radius: 26px; }}
    #l1 {{ font-family: 'SO'; font-weight: 800; font-size: 38px; color: var(--gn); }}
    #l2 {{ margin-top: 2px; font-size: 88px; line-height: 1.02; color: #fff; white-space: nowrap; }}
    #lb {{ position: absolute; left: 120px; top: 1040px; width: 660px; padding: 16px 24px 18px; border-radius: 26px; }}
    #lb .rw {{ display: flex; align-items: center; gap: 22px; }}
    #lb .tx {{ display: flex; flex-direction: column; gap: 4px; }}
    #lb .a {{ display: flex; align-items: center; gap: 10px; font-size: 30px; color: var(--rd); letter-spacing: 0.04em; }}
    #lb .b {{ font-family: 'UB'; font-weight: 800; font-size: 58px; line-height: 1; color: #fff; }}
    #l3 {{ margin-top: 12px; display: inline-block; padding: 4px 18px 8px; border-radius: 12px; background: var(--rd); font-size: 40px; color: #fff; }}
""", f"""
    <div id="tt" class="card"><div id="l1">Baru lepas finish&hellip;</div><div id="l2" class="ub">WORKOUT?</div></div>
    <div id="lb" class="card"><div class="rw">{battery("bh", 230, 96, 100, "#3DDC84")}
      <div class="tx"><div class="a so">{WARN.format(s=32, c='#FF3B5C', k='#0F1217')}BATERI OTOT</div><div class="b" id="pc">100%</div></div></div>
      <div><span id="l3" class="ub">Otot ketat &amp; sore</span></div></div>
""", f"""
    tl.fromTo("#tt", {{ opacity: 0, y: -16 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power3.out" }}, 0.0);
    tl.fromTo("#l2", {{ opacity: 0, scale: 1.35 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2)" }}, 0.1);
    tl.fromTo("#lb", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "back.out(1.8)" }}, 0.2);
    tl.to("#bh .fill", {{ scaleX: 0.12, backgroundColor: "#FF3B5C", duration: {r(tw - 0.4)}, ease: "power1.in" }}, 0.4);
    tl.fromTo("#pc", {{ innerText: 100 }}, {{ innerText: 12, duration: {r(tw - 0.4)}, ease: "power1.in", snap: {{ innerText: 1 }},
      onUpdate: function () {{ const el = this.targets()[0]; el.innerText = Math.round(+String(el.innerText).replace("%", "")) + "%"; }} }}, 0.4);
    tl.to("#pc", {{ color: "#FF3B5C", duration: 0.1 }}, {tw});
    tl.fromTo("#l3", {{ opacity: 0, scale: 1.8 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.4)" }}, 0.6);
    tl.to("#bh", {{ opacity: 0.35, duration: 0.12, yoyo: true, repeat: 3, ease: "steps(1)" }}, {r(tw + 0.05)});
    tl.to("#tt, #lb", {{ opacity: 0, duration: 0.12 }}, {r(E_['HK'] - 0.12)});
""", z=7)

# ================================================================== 2. DRAIN (WA0037, top band y 300-500)
ACTS = [("LARI", 75), ("PUSH", 50), ("PULL", 30), ("AKTIVITI", 15)]
dj = []
b0 = S["T1"]
for i, (name, pct) in enumerate(ACTS):
    a = r(T_ACT[i] - b0)
    col = "#3DDC84" if pct > 40 else ("#FFB547" if pct > 20 else "#FF3B5C")
    dj += [f'    tl.to("#bd .fill", {{ scaleX: {pct / 100}, backgroundColor: "{col}", duration: 0.3, ease: "power2.out" }}, {a});',
           f'    tl.set("#pn", {{ innerText: "{pct}%" }}, {a});',
           f'    tl.fromTo("#pn", {{ scale: 1.3 }}, {{ scale: 1, duration: 0.22, ease: "back.out(3)", immediateRender: false }}, {a});',
           f'    tl.set("#ac", {{ innerText: "−{(100 if i == 0 else ACTS[i - 1][1]) - pct}% {name}" }}, {a});',
           f'    tl.fromTo("#ac", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.18, ease: "power3.out", immediateRender: false }}, {a});']
for tt_, pct, word in ((T_KETAT, 8, "KETAT"), (T_SORE, 3, "SORE")):
    a = r(tt_ - b0)
    dj += [f'    tl.to("#bd .fill", {{ scaleX: {pct / 100}, backgroundColor: "#FF3B5C", duration: 0.2 }}, {a});',
           f'    tl.set("#pn", {{ innerText: "{pct}%", color: "#FF3B5C" }}, {a});',
           f'    tl.set("#ac", {{ innerText: "{word}!" }}, {a});',
           f'    tl.fromTo("#ac", {{ scale: 1.5 }}, {{ scale: 1, duration: 0.22, ease: "back.out(3)", immediateRender: false }}, {a});',
           f'    tl.to("#dw", {{ x: 8, duration: 0.04, yoyo: true, repeat: 5, ease: "none" }}, {a});']
dj.append(f'    tl.to("#bd", {{ opacity: 0.4, duration: 0.15, yoyo: true, repeat: 3, ease: "steps(1)" }}, {r(T_SORE - b0 + 0.25)});')
add("drain", S["T1"], E_["T1"], """
    #dw { position: absolute; left: 120px; top: 300px; width: 768px; height: 196px; border-radius: 28px; padding: 18px 26px; }
    #dw .h { display: flex; align-items: center; gap: 10px; font-size: 30px; color: var(--gr); letter-spacing: 0.06em; }
    #dw .row { margin-top: 14px; display: flex; align-items: center; gap: 30px; }
    #pn { font-family: 'UB'; font-weight: 900; font-size: 64px; line-height: 1; color: #fff; width: 190px; }
    #ac { position: absolute; right: 26px; top: 18px; padding: 6px 16px; border-radius: 12px; background: var(--rd); color: #fff;
          font-family: 'SO'; font-weight: 800; font-size: 32px; opacity: 0; transform-origin: 100% 50%; }
""", f"""
    <div id="dw" class="card"><div class="h so">{BOLT.format(s=30, c='#9AA3AF')}BATERI OTOT</div>
      <div class="row">{battery("bd", 400, 92, 100, "#3DDC84")}<div id="pn">100%</div></div>
      <div id="ac">&minus;25% LARI</div></div>
""", f"""
    tl.fromTo("#dw", {{ y: -24, opacity: 0, scale: 0.94 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.26, ease: "back.out(1.8)" }}, 0.02);
{chr(10).join(dj)}
""", z=7)

# ================================================================== 3. CHARGE (WA0039, compact strip y 300-398)
c0 = S["T2"]
add("charge", S["T2"], E_["T2"], f"""
    #cw {{ position: absolute; left: 120px; top: 300px; width: 768px; height: 98px; border-radius: 24px; padding: 0 24px; display: flex; align-items: center; gap: 22px; }}
    #pg {{ font-family: 'UB'; font-weight: 900; font-size: 46px; line-height: 1; color: #fff; width: 140px; }}
    #lbl {{ position: relative; flex: 1; height: 40px; }}
    #lbl > div {{ position: absolute; left: 0; top: 0; display: flex; align-items: center; gap: 8px; font-family: 'SO'; font-weight: 800; font-size: 30px; white-space: nowrap; }}
    #k1 {{ color: var(--gr); }}
    #k2 {{ color: var(--am); opacity: 0; }}
    #k3 {{ color: var(--gn); opacity: 0; }}
    #bolt {{ position: absolute; left: 0; top: 0; width: 196px; height: 74px; display: flex; align-items: center; justify-content: center; opacity: 0; }}
    #bw {{ position: relative; }}
""", f"""
    <div id="cw" class="card"><div id="bw">{battery("bc", 180, 74, 3, "#FF3B5C")}<div id="bolt">{BOLT.format(s=46, c='#fff')}</div></div>
      <div id="pg">3%</div>
      <div id="lbl"><div id="k1">{PLUG.format(s=30, c='#9AA3AF')}Perlu cas&hellip;</div><div id="k2">{BOLT.format(s=30, c='#FFB547')}SPORTS MASSAGE</div>
        <div id="k3">{CHECK.format(s=30, c='#3DDC84')}RECOVERED!</div></div></div>
""", f"""
    tl.fromTo("#cw", {{ y: -20, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.24, ease: "back.out(1.8)" }}, 0.02);
    tl.set("#k1", {{ opacity: 0 }}, {r(T_MASSAGE - c0)});
    tl.fromTo("#k2", {{ opacity: 0, x: -16 }}, {{ opacity: 1, x: 0, duration: 0.2 }}, {r(T_MASSAGE - c0)});
    tl.fromTo("#bolt", {{ opacity: 0, scale: 2.2 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(3)" }}, {r(T_MASSAGE - c0)});
    tl.to("#bolt", {{ opacity: 0.5, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {r(T_MASSAGE - c0 + 0.3)});
    tl.to("#bc .fill", {{ scaleX: 1, duration: {r(T_RECOV - T_MASSAGE)}, ease: "power1.inOut" }}, {r(T_MASSAGE - c0)});
    tl.to("#bc .fill", {{ backgroundColor: "#FFB547", duration: 0.6 }}, {r(T_MASSAGE - c0 + 0.6)});
    tl.to("#bc .fill", {{ backgroundColor: "#3DDC84", duration: 0.6 }}, {r(T_RECOV - c0 - 0.8)});
    tl.fromTo("#pg", {{ innerText: 3 }}, {{ innerText: 100, duration: {r(T_RECOV - T_MASSAGE)}, ease: "power1.inOut", snap: {{ innerText: 1 }},
      onUpdate: function () {{ const el = this.targets()[0]; el.innerText = Math.round(+String(el.innerText).replace("%", "")) + "%"; }} }}, {r(T_MASSAGE - c0)});
    tl.set("#k2", {{ opacity: 0 }}, {r(T_RECOV - c0)});
    tl.fromTo("#k3", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(3)" }}, {r(T_RECOV - c0)});
    tl.to("#cw", {{ borderColor: "#3DDC84", boxShadow: "0 0 34px rgba(61,220,132,0.7)", duration: 0.2 }}, {r(T_RECOV - c0)});
    tl.to("#bolt", {{ opacity: 0, duration: 0.1 }}, {r(T_RECOV - c0)});
""", z=7)

# ================================================================== 4. CTA card (WA0041, top band y 300-540)
k0 = S["T3"]
add("cta", S["T3"], E_["T3"], f"""
    #cc {{ position: absolute; left: 120px; top: 300px; width: 768px; border-radius: 28px; padding: 18px 22px 20px; }}
    #cc .tp {{ display: flex; align-items: center; gap: 16px; }}
    #cc .av {{ flex: none; width: 84px; height: 84px; border-radius: 50%; background: #fff; border: 4px solid var(--gn); display: flex; align-items: center; justify-content: center; }}
    #cc .av img {{ width: 64px; height: 64px; }}
    #cc .nm {{ font-family: 'SO'; font-weight: 800; font-size: 36px; line-height: 1.05; color: #fff; }}
    #cc .sb {{ margin-top: 4px; font-family: 'SO'; font-weight: 600; font-size: 28px; color: var(--gr); }}
    #cc .bt {{ margin-top: 16px; display: flex; gap: 16px; }}
    .btn {{ position: relative; flex: 1; height: 80px; border-radius: 40px; display: flex; align-items: center; justify-content: center; gap: 10px;
            font-family: 'UB'; font-weight: 800; font-size: 30px; }}
    #b1 {{ background: var(--gn); color: var(--ch); }}
    #b2 {{ background: #fff; color: var(--ch); }}
    #b2b {{ position: absolute; inset: 0; border-radius: 40px; background: rgba(244,246,248,0.12); border: 3px solid var(--gn); color: #fff; display: flex;
            align-items: center; justify-content: center; gap: 10px; opacity: 0; }}
    .tap {{ position: absolute; left: 50%; top: 50%; width: 80px; height: 80px; margin: -40px 0 0 -40px; border-radius: 50%; border: 6px solid #fff; opacity: 0; }}
""", f"""
    <div id="cc" class="card"><div class="tp"><div class="av"><img src="assets/logo_urban.png" alt=""></div>
      <div><div class="nm">Urban Sports &amp; Rehab Centre</div><div class="sb">Sports massage &middot; Recovery</div></div></div>
      <div class="bt"><div class="btn" id="b1">TEMPAH {LINK.format(s=30, c='#0F1217')}<i class="tap" id="tp1"></i></div>
        <div class="btn" id="b2">{PLUS.format(s=30, c='#0F1217')}FOLLOW<div id="b2b">{CHECK.format(s=30, c='#3DDC84')}FOLLOWING</div><i class="tap" id="tp2"></i></div></div></div>
""", f"""
    tl.fromTo("#cc", {{ y: -30, opacity: 0, scale: 0.94 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.28, ease: "back.out(1.8)" }}, 0.03);
    tl.to("#b1", {{ scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {r(T_TEKAN - k0 - 0.5)});
    tl.fromTo("#tp1", {{ scale: 0.4, opacity: 0.9 }}, {{ scale: 2, opacity: 0, duration: 0.45, ease: "power2.out" }}, {r(T_TEKAN - k0)});
    tl.to("#b1", {{ scale: 0.9, duration: 0.08, yoyo: true, repeat: 1 }}, {r(T_TEKAN - k0)});
    tl.fromTo("#tp2", {{ scale: 0.4, opacity: 0.9 }}, {{ scale: 2, opacity: 0, duration: 0.45, ease: "power2.out" }}, {r(T_FOLLOW - k0)});
    tl.to("#b2", {{ scale: 0.9, duration: 0.08, yoyo: true, repeat: 1 }}, {r(T_FOLLOW - k0)});
    tl.set("#b2b", {{ opacity: 1 }}, {r(T_FOLLOW - k0 + 0.1)});
    tl.set("#b2", {{ backgroundColor: "#0F1217" }}, {r(T_FOLLOW - k0 + 0.1)});
""", z=7)

# ================================================================== 5. CAPTIONS (lower band y 1060-1240, x 120-780)
for k, chunks in CAPS.items():
    times = [film(k, a) for a, _ in chunks] + [E_[k]]
    body, js = [], []
    for j, (_, txt) in enumerate(chunks):
        a, b = r(max(0, times[j] - S[k])), r(times[j + 1] - S[k])
        body.append(f'    <div class="cpn so" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ scale: 0.86, y: 14 }}, {{ scale: 1, y: 0, duration: 0.18, ease: "back.out(2.2)" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
        if "l2" in txt:
            js.append(f'    tl.fromTo("#c{j} .l2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12 }}, {r(T_SORE - 0.5 - S[k])});')
    add(f"caps{k}", S[k], E_[k], """
    .cpn { position: absolute; left: 120px; top: 1080px; width: 660px; text-align: center; opacity: 0; }
    .cpn span { display: inline-block; padding: 10px 26px 14px; border-radius: 20px; background: rgba(15,18,23,0.88);
                border-bottom: 6px solid var(--gn); font-weight: 800; font-size: 44px; line-height: 1.16; color: var(--wt); white-space: nowrap; }
    .cpn em { font-style: normal; color: var(--gn); }
    .cpn em.r { color: var(--rd); }
    .cpn .l2 { opacity: 0; }
""", "\n".join(body), "\n".join(js), z=7)

# ================================================================== 6. END CARD (battery 100%)
add("endcard", BODY, TOTAL, f"""
    #ec {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 48% 32%, #18231C 0%, #0F1217 60%, #090B0E 100%); }}
    .ctr {{ position: absolute; left: 148px; width: 740px; text-align: center; }}
    #e-bat {{ top: 330px; display: flex; justify-content: center; }}
    #e-bat .bat {{ border-width: 8px; border-radius: 26px; padding: 10px; }}
    #e-bat .bat .fill {{ left: 10px; top: 10px; right: 10px; bottom: 10px; border-radius: 14px; }}
    #e-bat .bat .cap {{ right: -26px; width: 16px; }}
    #e-pc {{ position: absolute; left: 0; right: 0; top: 0; bottom: 0; display: flex; align-items: center; justify-content: center; gap: 10px;
             font-family: 'UB'; font-weight: 900; font-size: 64px; color: var(--ch); }}
    #e-s {{ top: 520px; font-family: 'SO'; font-weight: 800; font-size: 34px; color: var(--gn); letter-spacing: 0.06em; }}
    #e-t1 {{ top: 572px; font-size: 60px; line-height: 1.05; color: #fff; white-space: nowrap; }}
    #e-t2 {{ top: 646px; font-size: 60px; line-height: 1.05; color: var(--gn); white-space: nowrap; }}
    .lo {{ left: 120px; width: 660px; }}
    #e-brand {{ top: 800px; }}
    #e-brand span {{ display: inline-flex; align-items: center; gap: 14px; padding: 10px 24px 10px 12px; border-radius: 18px; background: var(--wt);
                     color: var(--ch); font-family: 'SO'; font-weight: 800; font-size: 32px; box-shadow: 0 10px 26px rgba(0,0,0,0.35); }}
    #e-brand img {{ width: 54px; height: 54px; }}
    #e-wa {{ top: 916px; }}
    #e-wa span {{ display: inline-block; padding: 12px 30px 14px; border-radius: 40px; background: var(--gn); color: var(--ch); font-family: 'UB';
                  font-weight: 800; font-size: 36px; white-space: nowrap; box-shadow: 0 8px 0 #1E8F52, 0 16px 30px rgba(0,0,0,0.4); }}
    #e-loc {{ top: 1030px; font-family: 'SO'; font-weight: 600; font-size: 30px; line-height: 1.3; color: var(--wt); }}
""", f"""
    <div id="ec">
      <div class="ctr" id="e-bat"><div style="position:relative">{battery("be", 420, 140, 3, "#FF3B5C")}<div id="e-pc">{BOLT.format(s=56, c='#0F1217')}<span id="e-n">3%</span></div></div></div>
      <div class="ctr" id="e-s">BATERI OTOT PENUH</div>
      <div class="ctr ub" id="e-t1">Recover dengan</div>
      <div class="ctr ub" id="e-t2">sports massage</div>
      <div class="ctr lo" id="e-brand"><span><img src="assets/logo_urban.png" alt="">Urban Sports &amp; Rehab Centre</span></div>
      <div class="ctr lo" id="e-wa"><span>WhatsApp 017-800 8083</span></div>
      <div class="ctr lo" id="e-loc">Taman Mount Austin, Johor Bahru</div>
    </div>
""", """
    tl.fromTo("#ec", { clipPath: "circle(0% at 48% 22%)" }, { clipPath: "circle(150% at 48% 22%)", duration: 0.45, ease: "power2.inOut" }, 0);
    tl.fromTo("#e-bat", { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, 0.2);
    tl.to("#be .fill", { scaleX: 1, backgroundColor: "#3DDC84", duration: 0.9, ease: "power2.inOut" }, 0.35);
    tl.fromTo("#e-n", { innerText: 3 }, { innerText: 100, duration: 0.9, ease: "power2.inOut", snap: { innerText: 1 },
      onUpdate: function () { const el = this.targets()[0]; el.innerText = Math.round(+String(el.innerText).replace("%", "")) + "%"; } }, 0.35);
    tl.fromTo("#e-s", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.95);
    tl.fromTo("#e-t1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.28, ease: "power3.out" }, 0.5);
    tl.fromTo("#e-t2", { opacity: 0, scale: 1.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)" }, 0.65);
    tl.fromTo("#e-brand", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, 0.75);
    tl.fromTo("#e-wa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 0.8);
    tl.fromTo("#e-loc", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.85);
    tl.to("#e-wa span", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.0);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set), kept few and low
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("whoosh_a", 0.02, 0.2), ("chdown", 0.6, 0.18), ("walert", T_WORKOUT, 0.18)]
CUES += [("uisel", t_, 0.18) for t_ in T_ACT[:3]] + [("chdown", T_ACT[3], 0.14)]
CUES += [("warn", T_KETAT, 0.14), ("pop", T_SORE, 0.18)]
CUES += [("plug", T_MASSAGE, 0.35), ("powerup", T_RECOV, 0.18)]
CUES += [("click", T_TEKAN, 0.3), ("pop", T_FOLLOW, 0.2)]
CUES += [("whoosh_a", BODY - 0.05, 0.2), ("mconfirm", BODY + 1.25, 0.2)]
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
TRK = {c: json.load(open(os.path.join(HERE, f"track_{c}.json"))) for c in {s["clip"] for s in SEG.values()}}


def head_c(clip, src):
    tr = TRK[clip]
    k = min(range(len(tr)), key=lambda i: abs(tr[i]["t"] - src))
    bs = [h["box"] for h in tr[k]["heads"] if h["box"][2] - h["box"][0] > 100] or [[440, 600, 640, 900]]
    b = max(bs, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
    return int((b[0] + b[2]) / 2), int((b[1] + b[3]) / 2)


vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    voice = k != "HB"
    ox, oy = head_c(s["clip"], s["src"] + s["dur"] / 2)
    rate = f' data-playback-rate="{s["rate"]}"' if s["rate"] != 1 else ""
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"{rate}
               data-track-index="0" data-has-audio="{'true' if voice else 'false'}" data-volume="{1 if voice else 0}" data-audio-group="voice"{'' if voice else ' muted'} playsinline></video>
      </div>''')
    if i == 0:
        js.append(f'tl.fromTo("#w0", {{ scale: 1.12 }}, {{ scale: 1.0, duration: {s["dur"]}, ease: "power2.out" }}, 0);')
    else:
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.07 }}, {{ scale: 1.0, duration: 0.2, ease: "power2.out" }}, {s["start"]});')
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.0 }}, {{ scale: 1.035, duration: {r(s["dur"] - 0.2)}, ease: "none", immediateRender: false }}, {r(s["start"] + 0.2)});')
js.append(f'tl.fromTo("#w2", {{ x: 0 }}, {{ x: 10, duration: 0.04, yoyo: true, repeat: 5, ease: "none", immediateRender: false }}, {T_KETAT});')

QUIET, BROLL, ENDV = 0.12, 0.22, 0.45
pts = [{"t": 0, "v": BROLL}, {"t": r(E_["HB"] - 0.05), "v": BROLL}, {"t": r(E_["HB"] + 0.15), "v": QUIET},
       {"t": r(BODY - 0.1), "v": QUIET}, {"t": r(BODY + 0.3), "v": ENDV}, {"t": r(TOTAL - 0.8), "v": ENDV}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
VO = (f'      <audio id="vo" class="clip" src="assets/footage/WA0036_vo.wav" data-start="0" data-duration="{r(VO_SRC[1] - VO_SRC[0])}" '
      f'data-media-start="{VO_SRC[0]}" data-volume="0.75" data-track-index="14" data-audio-group="voice"></audio>')
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
{VO}
      <audio id="music" class="clip" src="assets/music/Funkorama.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0.5"
             data-volume="1" data-track-index="15" data-audio-group="music" data-fade-in="0.05"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0F1217; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 222px; width: 62px; height: 62px; z-index: 7; border-radius: 14px; background: #fff; border: 3px solid #3DDC84; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 10; font: 800 44px SO, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("workout", T_WORKOUT, "acts", T_ACT, "ketat/sore", T_KETAT, T_SORE, "massage/urban/recov", T_MASSAGE, T_URBAN, T_RECOV, "tekan/follow", T_TEKAN, T_FOLLOW)

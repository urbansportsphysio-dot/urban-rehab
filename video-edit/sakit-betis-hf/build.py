"""HyperFrames project generator: "Kenapa betis selalu sakit / cramp bila berlari?" (Urban Sports & Rehab Centre).

Source: seven 720x1280 30 fps phone clips (Drive folder 1P-vpbfB5MVbY5oODgnknmCD9BkiT-Nvy):
- WA0008: a runner runs toward the camera down the clinic corridor, grabs his calf and bends over. Then he stands up
  laughing (cut).
- WA0009: calf raise on both feet, filmed from behind.
- WA0010: single-leg calf raise, filmed from behind.
- WA0011-WA0014: the physio in blue scrubs talking.
- WA0008, WA0009 and WA0010 have no speech. Whisper's "Okey" and "Terima kasih kerana menonton" on these clips are
  invented on room tone.

Transcript (faster-whisper large-v3; unsure words marked with ?):
- WA0011: "Perasan tak kenapa kita punya betis(? 'betul') ni selalu sakit ataupun selalu cramp(? 'climb') bila kita
  berlari?"
- WA0012: "Sebenarnya mungkin sebabkan kita punya muscle ni [said twice; the first take is cut] kurang kuat, kita punya
  recovery tak cukup, ataupun intensiti latihan tu terlalu tinggi."
- WA0013: "So, kalau anda ada sakit betis, boleh cuba dua exercise(? 'aksan') ni untuk kuatkan anda punya betis. Kalau
  ada sakit juga, boleh datang dekat depan(?) untuk dapatkan rawatan."
- WA0014: "So kalau nak lebih banyak tips lebih menarik tentang sakit betis boleh follow kita punya account dulu."
  [said twice; the first, cleaner take is used]

Edit (film order):
1. Hook: the runner (WA0008) with the WA0011 question laid over it as a voice-over. "Sakit" lands on the calf grab.
2. WA0012, causes.
3. WA0013a, "cuba 2 exercise".
4. WA0009, exercise 1.
5. WA0010, exercise 2.
6. WA0013b, "datang dapatkan rawatan".
7. WA0014, follow.
8. End card.

Look (new, unlike every earlier video): "Jam Larian", a GPS running-watch / run-tracker app.
- Hook: a live run strip (distance, pace, heart rate) flips to a "CRAMP!" alert at the calf grab. The question builds
  word by word, with SAKIT / CRAMP? chips.
- Causes: three "lap split" tiles that unlock as each cause is said.
- Exercises: a watch workout screen with a rep ring that counts each heel raise, and a dotted "OTOT BETIS" pointer to the
  calf.
- Advice: a watch notification. Follow: a profile card whose button flips to FOLLOWING.
- End card: activity rings closing.
Palette: watch black #0B0E14, volt #C6FF00, race orange #FF5B14, cyan #22D3EE, white #F5F7FA.
Fonts (not used before): Chakra Petch (watch digits / labels), Lexend (headlines and captions).

Faces (track_*.json, HeadSeg every 0.1 s, unions over the used ranges):
- talk: x 298-728, y 496-1076
- runner: x 416-802, y 738-1152
- the demos show no head
Graphics live in:
- the top band (y 300-490 on the talk clips, y 300-705 on the runner, y 300-900 on the demos)
- the lower caption band (y 1092-1240, x 120-780)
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
EDIT = [("HK", "WA0008", 2.00, 6.30), ("T1", "WA0012", 4.10, 10.30), ("T2", "WA0013", 0.74, 4.50),
        ("X1", "WA0009", 0.60, 5.40), ("X2", "WA0010", 1.20, 8.50), ("T3", "WA0013", 4.78, 7.42), ("T4", "WA0014", 0.58, 4.88)]
SEG, ORDER, t = {}, [], 0.0
for k, clip, a, b in EDIT:
    SEG[k] = dict(clip=clip, src=a, start=r(t), dur=r(b - a)); t += b - a; ORDER.append(k)
BODY = r(t)
END = 3.2
TOTAL = r(BODY + END)
S = {k: v["start"] for k, v in SEG.items()}
E_ = {k: r(v["start"] + v["dur"]) for k, v in SEG.items()}
VO_SRC = (0.70, 4.68)        # WA0011 question, laid under the runner from film 0


def film(k, src):
    return r(S[k] + src - SEG[k]["src"])


def vo(src):                 # WA0011 voice-over time -> film
    return r(src - VO_SRC[0])


T_BETIS, T_SAKIT, T_CRAMP, T_BILA = vo(1.80), vo(2.54), vo(3.54), vo(3.70)
T_LAP = [film("T1", 5.86), film("T1", 7.06), film("T1", 8.20)]
T_DUA = film("T2", 2.40)
REPS = {"X1": [film("X1", 1.25), film("X1", 4.25)], "X2": [film("X2", 2.0), film("X2", 5.0), film("X2", 8.0)]}
T_FOLLOW = film("T4", 3.32)

# captions: (source second, text) per talk segment; keywords in volt
CAPS = {
    "T1": [(4.18, "Sebenarnya, mungkin<br>sebabkan"), (5.06, "kita punya muscle ni<br><em>kurang kuat</em>,"),
           (6.50, "kita punya <em>recovery</em><br>tak cukup, ataupun"), (8.20, "<em>intensiti latihan</em> tu<br><em>terlalu tinggi</em>.")],
    "T2": [(0.82, "So, kalau anda ada<br><em>sakit betis</em>,"), (1.82, "boleh cuba <em>2 exercise</em> ni<br>untuk <em>kuatkan betis</em>.")],
    "T3": [(4.83, "Kalau ada <em>sakit</em><br>juga,"), (5.68, "boleh datang untuk<br>dapatkan <em>rawatan</em>.")],
    "T4": [(0.62, "So, kalau nak lebih<br>banyak <em>tips</em>"), (1.44, "lebih menarik tentang<br><em>sakit betis</em>,"),
           (2.96, "boleh <em>follow</em> kita<br>punya account dulu!")],
}

# ------------------------------------------------------------------ look
ROOT_CSS = "--bk: #0B0E14; --volt: #C6FF00; --or: #FF5B14; --cy: #22D3EE; --wt: #F5F7FA; --gr: #8A93A6;"
FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; font-display: block; }}"
    for fam, f, ws in (("CP", "chakra-petch", (500, 600, 700)), ("LX", "lexend", (500, 600, 700, 800))) for w in ws)
BASE_CSS = """
    .cp { font-family: 'CP', sans-serif; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; }
    .lx { font-family: 'LX', sans-serif; font-weight: 800; }
    .glass { background: rgba(11,14,20,0.9); border: 2px solid rgba(245,247,250,0.16); box-shadow: 0 10px 24px rgba(0,0,0,0.45); }
"""
HEART = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.6 1.2 5.3 3 1.7-1.8 3.2-3 5.3-3 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z" fill="{c}"/></svg>'
WARN = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2.5l10.5 19h-21z" fill="{c}"/><path d="M12 9v6" stroke="{k}" stroke-width="2.6" stroke-linecap="round"/><circle cx="12" cy="18.2" r="1.4" fill="{k}"/></svg>'
BOLT = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M13.5 2L4 14h7l-1.5 8L20 10h-7z" fill="{c}"/></svg>'
CHECK = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M4.5 12.5l5 5L19.5 7" fill="none" stroke="{c}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
PLUS = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/></svg>'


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


# ================================================================== 1. HOOK (runner, y 300-705)
add("hook", 0, E_["HK"], f"""
    #strip {{ position: absolute; left: 120px; top: 300px; width: 768px; height: 88px; border-radius: 24px; overflow: hidden; }}
    .sl {{ position: absolute; inset: 0; display: flex; align-items: center; gap: 22px; padding: 0 26px; }}
    #s-run .lb {{ display: flex; align-items: center; gap: 10px; font-size: 28px; color: var(--volt); }}
    #s-run .lb i {{ width: 16px; height: 16px; border-radius: 50%; background: var(--volt); box-shadow: 0 0 12px var(--volt); }}
    .mt {{ display: flex; align-items: baseline; gap: 6px; line-height: 1; }}
    .mt b {{ font-family: 'CP'; font-weight: 700; font-size: 40px; color: var(--wt); }}
    .mt small {{ font-family: 'CP'; font-weight: 600; font-size: 28px; color: #C9D0DC; }}
    .hr {{ margin-left: auto; display: flex; align-items: center; gap: 8px; }}
    .hr b {{ font-family: 'CP'; font-weight: 700; font-size: 44px; }}
    #s-al {{ opacity: 0; background: linear-gradient(90deg, #FF5B14, #E8290B); }}
    #s-al .t {{ font-family: 'LX'; font-weight: 800; font-size: 44px; color: #fff; display: flex; align-items: center; gap: 12px; }}
    #s-al .hr b {{ color: #fff; }}
    #hl {{ position: absolute; left: 148px; top: 404px; width: 740px; text-align: center; }}
    #hl > div {{ opacity: 0; white-space: nowrap; }}
    #l1 {{ font-size: 34px; color: var(--volt); text-shadow: 0 3px 10px rgba(0,0,0,0.8); }}
    #l2 {{ margin-top: 4px; font-size: 76px; line-height: 1.05; color: #fff; text-shadow: 0 4px 0 rgba(0,0,0,0.45), 0 6px 18px rgba(0,0,0,0.6); }}
    #l3 {{ margin-top: 10px; display: flex; justify-content: center; gap: 18px; opacity: 1 !important; }}
    .chip {{ display: inline-block; padding: 6px 24px 10px; border-radius: 18px; font-size: 66px; line-height: 1; opacity: 0;
             box-shadow: 0 8px 0 rgba(0,0,0,0.35), 0 12px 24px rgba(0,0,0,0.4); }}
    #c-sakit {{ background: var(--or); color: #fff; transform: rotate(-3deg); }}
    #c-cramp {{ background: var(--volt); color: var(--bk); transform: rotate(2deg); }}
    #l4 {{ margin-top: 10px; font-size: 58px; line-height: 1.05; color: #fff; text-shadow: 0 4px 0 rgba(0,0,0,0.45), 0 6px 18px rgba(0,0,0,0.6); }}
    #vig {{ position: absolute; inset: 0; opacity: 0; background: radial-gradient(ellipse at 50% 50%, rgba(255,40,20,0) 62%, rgba(255,40,20,0.55) 100%); }}
""", f"""
    <div id="vig"></div>
    <div id="strip" class="glass">
      <div class="sl" id="s-run"><span class="lb cp"><i></i>Lari</span>
        <div class="mt"><b id="km">2.38</b><small>KM</small></div><div class="mt"><b>5'12"</b><small>/KM</small></div>
        <div class="hr">{HEART.format(s=36, c='#FF2E55')}<b id="bpm">152</b></div></div>
      <div class="sl" id="s-al"><span class="t">{WARN.format(s=46, c='#fff', k='#E8290B')}CRAMP! BETIS</span>
        <div class="hr">{HEART.format(s=36, c='#fff')}<b>178</b></div></div>
    </div>
    <div id="hl">
      <div id="l1" class="cp">Perasan tak kenapa&hellip;</div>
      <div id="l2" class="lx">betis selalu</div>
      <div id="l3" class="lx"><span class="chip" id="c-sakit">SAKIT</span><span class="chip" id="c-cramp">CRAMP?</span></div>
      <div id="l4" class="lx">bila berlari?</div>
    </div>
""", f"""
    tl.fromTo("#strip", {{ y: -30, opacity: 0, scaleX: 0.6 }}, {{ y: 0, opacity: 1, scaleX: 1, duration: 0.3, ease: "back.out(1.7)" }}, 0);
    tl.fromTo("#km", {{ innerText: 2.38 }}, {{ innerText: 2.41, duration: {T_SAKIT}, ease: "none", snap: {{ innerText: 0.01 }}, onUpdate: function() {{ const el = this.targets()[0]; el.innerText = (+el.innerText).toFixed(2); }} }}, 0);
    tl.to("#s-run .lb i", {{ opacity: 0.2, duration: 0.25, yoyo: true, repeat: 5, ease: "steps(1)" }}, 0.2);
    tl.fromTo("#l1", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power3.out" }}, 0.06);
    tl.fromTo("#l2", {{ opacity: 0, scale: 1.3 }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2)" }}, {r(T_BETIS - 0.05)});
    tl.set("#s-al", {{ opacity: 1 }}, {T_SAKIT});
    tl.set("#s-run", {{ opacity: 0 }}, {r(T_SAKIT + 0.16)});
    tl.fromTo("#s-al", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.16, ease: "power2.out" }}, {T_SAKIT});
    tl.to("#strip", {{ x: 12, duration: 0.04, yoyo: true, repeat: 9, ease: "none" }}, {T_SAKIT});
    tl.fromTo("#vig", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08 }}, {T_SAKIT});
    tl.to("#vig", {{ opacity: 0, duration: 0.7, ease: "power2.out" }}, {r(T_SAKIT + 0.1)});
    tl.fromTo("#c-sakit", {{ opacity: 0, scale: 2.2, rotation: -14 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.26, ease: "back.out(2.4)" }}, {r(T_SAKIT - 0.02)});
    tl.fromTo("#c-cramp", {{ opacity: 0, scale: 2.2, rotation: 12 }}, {{ opacity: 1, scale: 1, rotation: 2, duration: 0.26, ease: "back.out(2.4)" }}, {r(T_CRAMP - 0.02)});
    tl.to("#c-cramp", {{ x: 6, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {r(T_CRAMP + 0.26)});
    tl.fromTo("#l4", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power3.out" }}, {r(T_BILA - 0.03)});
    tl.to("#hl, #strip", {{ x: -900, duration: 0.25, ease: "power3.in" }}, {r(E_["HK"] - 0.25)});
""", z=7)

# ================================================================== 2. CAUSES: three lap tiles (top band y 300-478)
LAPS = [("01", "Otot<br>kurang kuat"), ("02", "Recovery<br>tak cukup"), ("03", "Intensiti<br>tinggi")]
lb, lj = [], []
for i, (n, txt) in enumerate(LAPS):
    lb.append(f'''      <div class="tile" id="t{i}"><div class="no cp">LAP {n}</div><div class="q cp">? ? ?</div><div class="tx lx">{txt}</div><i class="bar"></i></div>''')
    a = r(T_LAP[i] - S["T1"])
    lj += [f'    tl.to("#t{i} .q", {{ opacity: 0, duration: 0.08 }}, {a});',
           f'    tl.fromTo("#t{i} .tx", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(2)" }}, {a});',
           f'    tl.to("#t{i}", {{ borderColor: "#C6FF00", backgroundColor: "rgba(20,26,10,0.94)", duration: 0.12 }}, {a});',
           f'    tl.fromTo("#t{i} .bar", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.3, ease: "power2.out" }}, {a});',
           f'    tl.fromTo("#t{i}", {{ scale: 1.12 }}, {{ scale: 1, duration: 0.25, ease: "back.out(2.5)", immediateRender: false }}, {a});']
add("causes", S["T1"], E_["T1"], """
    #hd { position: absolute; left: 120px; top: 300px; display: flex; align-items: center; gap: 12px; padding: 6px 18px; border-radius: 12px;
          background: var(--volt); color: var(--bk); font-size: 28px; }
    .tile { position: absolute; top: 352px; width: 244px; height: 126px; border-radius: 18px; padding: 10px 16px 12px; overflow: hidden;
            background: rgba(11,14,20,0.88); border: 3px solid rgba(245,247,250,0.18); box-shadow: 0 4px 8px rgba(0,0,0,0.4); }
    #t0 { left: 120px; } #t1 { left: 382px; } #t2 { left: 644px; }
    .no { font-size: 28px; line-height: 1; color: #C9D0DC; }
    .q { position: absolute; left: 16px; top: 46px; font-size: 36px; color: rgba(245,247,250,0.35); }
    .tx { margin-top: 4px; font-size: 30px; line-height: 1.02; color: #fff; opacity: 0; white-space: nowrap; }
    .bar { position: absolute; left: 0; right: 0; bottom: 0; height: 6px; background: var(--volt); transform-origin: 0 50%; transform: scaleX(0); }
""", f"""
    <div id="hd" class="cp">{BOLT.format(s=26, c='#0B0E14')}Punca betis sakit</div>
{chr(10).join(lb)}
""", f"""
    tl.fromTo("#hd", {{ x: -40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.25, ease: "power3.out" }}, 0.1);
    tl.fromTo(".tile", {{ y: -24, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.25, stagger: 0.08, ease: "back.out(1.8)" }}, 0.2);
{chr(10).join(lj)}
""", z=7)

# ================================================================== 3. NEW WORKOUT card (top band y 300-540)
add("plan", S["T2"], E_["T2"], f"""
    #pc {{ position: absolute; left: 120px; top: 300px; width: 768px; border-radius: 26px; padding: 18px 24px 20px; }}
    #pc .h {{ display: flex; align-items: center; gap: 12px; font-size: 28px; color: var(--volt); }}
    #pc .t {{ margin-top: 6px; font-size: 48px; line-height: 1.05; color: #fff; }}
    .row {{ margin-top: 12px; display: flex; align-items: center; gap: 16px; padding: 8px 14px; border-radius: 14px; background: rgba(245,247,250,0.07); opacity: 0; }}
    .row .n {{ font-size: 30px; color: var(--bk); background: var(--volt); border-radius: 10px; padding: 2px 10px; }}
    .row .x {{ font-family: 'LX'; font-weight: 700; font-size: 36px; color: #fff; }}
    .row .x small {{ font-weight: 500; color: var(--gr); font-size: 30px; }}
""", f"""
    <div id="pc" class="glass">
      <div class="h cp">{BOLT.format(s=28, c='#C6FF00')}Sesi baru &middot; 2 latihan</div>
      <div class="t lx">Kuatkan betis</div>
      <div class="row" id="r1"><span class="n cp">01</span><span class="x">Calf raise <small>&middot; 2 kaki</small></span></div>
      <div class="row" id="r2"><span class="n cp">02</span><span class="x">Calf raise <small>&middot; 1 kaki</small></span></div>
    </div>
""", f"""
    tl.fromTo("#pc", {{ y: -30, opacity: 0, scale: 0.92 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)" }}, 0.05);
    tl.fromTo("#r1", {{ x: -40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.25, ease: "power3.out" }}, {r(T_DUA - S['T2'])});
    tl.fromTo("#r2", {{ x: -40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.25, ease: "power3.out" }}, {r(T_DUA - S['T2'] + 0.22)});
""", z=7)

# ================================================================== 4. EXERCISES: watch workout screen + rep ring + calf pointer
EX = {"X1": dict(n="1/2", name="Calf raise", sub="2 kaki &middot; naik hujung kaki", tip="3 set &times; 15 ulangan",
                 dots=[(290, 1150), (770, 1150)]),
      "X2": dict(n="2/2", name="Calf raise", sub="1 kaki &middot; lebih mencabar", tip="3 set &times; 15 &middot; setiap kaki",
                 dots=[(690, 1290)])}
RING_R = 58
RING_C = round(2 * 3.14159 * RING_R, 1)
for k, e in EX.items():
    reps = REPS[k]; base = S[k]; dur = r(E_[k] - S[k])
    lines = "".join(f'<path class="ln" d="M518 905 L{x} {y}" />' for x, y in e["dots"])
    dots = "".join(f'<circle class="dt" cx="{x}" cy="{y}" r="14"/><circle class="pl" cx="{x}" cy="{y}" r="14"/>' for x, y in e["dots"])
    js = [f'    tl.fromTo("#wk", {{ y: -30, opacity: 0, scale: 0.92 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)" }}, 0.02);',
          f'    tl.fromTo("#tm", {{ innerText: 0 }}, {{ innerText: {int(dur)}, duration: {dur}, ease: "none", snap: {{ innerText: 1 }}, '
          f'onUpdate: function() {{ const v = Math.round(this.targets()[0].innerText); this.targets()[0].innerText = "00:" + String(v).padStart(2, "0"); }} }}, 0);',
          '    tl.fromTo(".chp", { x: -30, opacity: 0 }, { x: 0, opacity: 1, duration: 0.25, stagger: 0.12, ease: "power3.out" }, 0.45);',
          '    tl.fromTo("#mlab", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.25 }, 0.6);',
          '    tl.fromTo(".ln", { strokeDashoffset: 400 }, { strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }, 0.7);',
          '    tl.fromTo(".dt", { scale: 0, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.2, ease: "back.out(3)" }, 0.95);',
          '    tl.fromTo(".pl", { scale: 1, opacity: 0.9, transformOrigin: "50% 50%" }, { scale: 3, opacity: 0, duration: 0.8, repeat: 4, ease: "power2.out" }, 1.0);',
          f'    tl.to("#mlab, .ln, .dt", {{ opacity: 0, duration: 0.3 }}, {r(min(dur - 0.3, 3.2))});']
    for j, t_ in enumerate(reps):
        a = r(t_ - base); frac = (j + 1) / len(reps)
        js += [f'    tl.set("#rn", {{ innerText: "{j + 1}" }}, {a});',
               f'    tl.fromTo("#rn", {{ scale: 1.6 }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)", immediateRender: false }}, {a});',
               f'    tl.to("#arc", {{ strokeDashoffset: {r(RING_C * (1 - frac))}, duration: 0.3, ease: "power2.out" }}, {a});',
               f'    tl.to("#ring", {{ boxShadow: "0 0 34px rgba(198,255,0,0.9)", duration: 0.12, yoyo: true, repeat: 1 }}, {a});']
    js.append(f'    tl.to("#wk, .chp", {{ opacity: 0, y: -20, duration: 0.2, ease: "power2.in" }}, {r(dur - 0.2)});' if k == "X2" else
              f'    tl.to("#wk .nm, #wk .sb, #wk .top", {{ opacity: 0, duration: 0.12 }}, {r(dur - 0.12)});')
    add(f"ex{k}", base, E_[k], f"""
    #wk {{ position: absolute; left: 120px; top: 300px; width: 768px; height: 252px; border-radius: 30px; padding: 20px 26px; }}
    #wk .top {{ display: flex; align-items: center; gap: 14px; font-size: 28px; color: var(--volt); }}
    #wk .top #tm {{ margin-left: auto; color: #fff; font-size: 32px; }}
    #wk .nm {{ margin-top: 12px; font-size: 74px; line-height: 1; color: #fff; }}
    #wk .sb {{ margin-top: 10px; font-family: 'LX'; font-weight: 600; font-size: 32px; color: var(--gr); }}
    #ring {{ position: absolute; right: 26px; top: 70px; width: 150px; height: 150px; border-radius: 50%; box-shadow: 0 0 0px rgba(198,255,0,0); }}
    #ring svg {{ position: absolute; inset: 0; transform: rotate(-90deg); }}
    #rn {{ position: absolute; left: 0; right: 0; top: 22px; text-align: center; font-family: 'CP'; font-weight: 700; font-size: 66px; line-height: 1; color: #fff; }}
    #rl {{ position: absolute; left: 0; right: 0; top: 92px; text-align: center; font-size: 28px; color: #C9D0DC; }}
    .chp {{ position: absolute; left: 120px; display: inline-flex; align-items: center; gap: 12px; padding: 10px 22px; border-radius: 16px;
            font-family: 'LX'; font-weight: 700; font-size: 34px; color: var(--bk); background: var(--volt); box-shadow: 0 8px 18px rgba(0,0,0,0.35); }}
    #c1 {{ top: 576px; }}
    #c2 {{ top: 654px; background: #fff; }}
    #mlab {{ position: absolute; left: 388px; top: 846px; width: 260px; text-align: center; padding: 8px 0; border-radius: 14px;
             background: rgba(11,14,20,0.88); border: 2px solid var(--volt); font-size: 28px; color: var(--volt); }}
    #pt {{ position: absolute; left: 0; top: 0; overflow: visible; }}
    .ln {{ fill: none; stroke: var(--volt); stroke-width: 4; stroke-dasharray: 10 8; stroke-dashoffset: 400; }}
    .dt {{ fill: var(--volt); stroke: var(--bk); stroke-width: 4; }}
    .pl {{ fill: none; stroke: var(--volt); stroke-width: 4; }}
""", f"""
    <svg id="pt" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{lines}{dots}</svg>
    <div id="mlab" class="cp">Otot betis</div>
    <div id="wk" class="glass">
      <div class="top cp">{BOLT.format(s=28, c='#C6FF00')}Latihan {e['n']}<span id="tm">00:00</span></div>
      <div class="nm lx">{e['name']}</div>
      <div class="sb">{e['sub']}</div>
      <div id="ring"><svg width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="75" r="{RING_R}" fill="none" stroke="rgba(245,247,250,0.15)" stroke-width="14"/>
        <circle id="arc" cx="75" cy="75" r="{RING_R}" fill="none" stroke="#C6FF00" stroke-width="14" stroke-linecap="round" stroke-dasharray="{RING_C}" stroke-dashoffset="{RING_C}"/></svg>
        <div id="rn">0</div><div id="rl" class="cp">Rep</div></div>
    </div>
    <div class="chp" id="c1">{'&#11014;'} Naik &amp; turun perlahan</div>
    <div class="chp" id="c2">{e['tip']}</div>
""", "\n".join(js), z=7)

# ================================================================== 5. ADVICE notification (top band y 300-440)
add("advice", S["T3"], E_["T3"], f"""
    #nt {{ position: absolute; left: 120px; top: 300px; width: 768px; border-radius: 28px; padding: 18px 24px; display: flex; align-items: center; gap: 20px; }}
    #nt .ic {{ flex: none; width: 96px; height: 96px; border-radius: 24px; background: var(--or); display: flex; align-items: center; justify-content: center; }}
    #nt .a {{ font-size: 28px; color: #C9D0DC; }}
    #nt .b {{ margin-top: 4px; font-size: 50px; line-height: 1.02; color: #fff; }}
    #nt .c {{ margin-top: 4px; font-family: 'LX'; font-weight: 600; font-size: 32px; color: var(--volt); }}
""", f"""
    <div id="nt" class="glass"><div class="ic">{PLUS.format(s=60, c='#fff')}</div>
      <div><div class="a cp">Recovery &middot; sekarang</div><div class="b lx">Masih sakit?</div><div class="c">Dapatkan rawatan fisio</div></div></div>
""", """
    tl.fromTo("#nt", { y: -60, opacity: 0 }, { y: 0, opacity: 1, duration: 0.32, ease: "back.out(1.6)" }, 0.05);
    tl.fromTo("#nt .ic", { rotation: -20, scale: 0.6 }, { rotation: 0, scale: 1, duration: 0.3, ease: "back.out(3)" }, 0.2);
""", z=7)

# ================================================================== 6. FOLLOW card (top band y 300-450)
add("follow", S["T4"], E_["T4"], f"""
    #fc {{ position: absolute; left: 120px; top: 300px; width: 768px; border-radius: 28px; padding: 18px 22px; display: flex; align-items: center; gap: 18px; }}
    #fc .av {{ flex: none; width: 96px; height: 96px; border-radius: 50%; background: #fff; border: 4px solid var(--volt); display: flex; align-items: center; justify-content: center; }}
    #fc .av img {{ width: 74px; height: 74px; }}
    #fc .nm {{ font-size: 34px; line-height: 1.05; color: #fff; }}
    #fc .sb {{ margin-top: 6px; font-size: 28px; color: #C9D0DC; }}
    #fb {{ margin-left: auto; position: relative; flex: none; width: 236px; height: 74px; border-radius: 37px; }}
    #fb > div {{ position: absolute; inset: 0; border-radius: 37px; display: flex; align-items: center; justify-content: center; gap: 8px;
                 font-family: 'CP'; font-weight: 700; font-size: 32px; letter-spacing: 0.04em; }}
    #f1 {{ background: var(--volt); color: var(--bk); }}
    #f2 {{ background: rgba(245,247,250,0.12); color: #fff; border: 2px solid var(--volt); opacity: 0; }}
    #tap {{ position: absolute; left: 0; top: 0; width: 70px; height: 70px; border-radius: 50%; border: 5px solid #fff; opacity: 0; }}
""", f"""
    <div id="fc" class="glass"><div class="av"><img src="assets/logo_urban.png" alt=""></div>
      <div><div class="nm lx">Urban Sports<br>&amp; Rehab</div><div class="sb cp">Tips sakit betis</div></div>
      <div id="fb"><div id="f1">{PLUS.format(s=30, c='#0B0E14')}FOLLOW</div><div id="f2">{CHECK.format(s=30, c='#C6FF00')}FOLLOWING</div>
        <div id="tap"></div></div></div>
""", f"""
    tl.fromTo("#fc", {{ y: -40, opacity: 0, scale: 0.92 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)" }}, 0.05);
    tl.to("#f1", {{ scale: 1.06, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }}, 0.5);
    tl.fromTo("#tap", {{ x: 120, y: 8, scale: 0.4, opacity: 0.9 }}, {{ scale: 1.8, opacity: 0, duration: 0.45, ease: "power2.out" }}, {r(T_FOLLOW - S['T4'])});
    tl.to("#fb", {{ scale: 0.88, duration: 0.08, yoyo: true, repeat: 1 }}, {r(T_FOLLOW - S['T4'])});
    tl.set("#f1", {{ opacity: 0 }}, {r(T_FOLLOW - S['T4'] + 0.1)});
    tl.set("#f2", {{ opacity: 1 }}, {r(T_FOLLOW - S['T4'] + 0.1)});
""", z=7)

# ================================================================== 7. CAPTIONS (lower band y 1092-1240, x 120-780)
for k, chunks in CAPS.items():
    times = [film(k, a) for a, _ in chunks] + [E_[k]]
    body, js = [], []
    for j, (_, txt) in enumerate(chunks):
        a, b = r(max(0, times[j] - S[k])), r(times[j + 1] - S[k])
        body.append(f'    <div class="cpn lx" id="c{j}"><span>{txt}</span></div>')
        js += [f'    tl.set("#c{j}", {{ opacity: 1 }}, {a});',
               f'    tl.fromTo("#c{j} span", {{ y: 18, clipPath: "inset(0 0 100% 0)" }}, {{ y: 0, clipPath: "inset(0 0 0% 0)", duration: 0.16, ease: "power3.out" }}, {a});']
        if j < len(chunks) - 1:
            js.append(f'    tl.set("#c{j}", {{ opacity: 0 }}, {b});')
    add(f"caps{k}", S[k], E_[k], """
    .cpn { position: absolute; left: 120px; top: 1096px; width: 660px; text-align: center; opacity: 0; }
    .cpn span { display: inline-block; padding: 8px 24px 12px; border-radius: 16px; background: rgba(11,14,20,0.86);
                box-shadow: inset 0 -5px 0 #C6FF00; font-weight: 700; font-size: 42px; line-height: 1.16; color: #F5F7FA; white-space: nowrap; }
    .cpn em { font-style: normal; color: var(--volt); }
""", "\n".join(body), "\n".join(js), z=7)

# ================================================================== 8. END CARD (activity rings)
RINGS = [(120, "#C6FF00", 0.0), (94, "#FF5B14", 0.12), (68, "#22D3EE", 0.24)]
rs = "".join(f'<circle cx="150" cy="150" r="{rr}" fill="none" stroke="{c}" stroke-opacity="0.18" stroke-width="22"/>'
             f'<circle class="rg" cx="150" cy="150" r="{rr}" fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round" '
             f'stroke-dasharray="{round(2 * 3.14159 * rr, 1)}" stroke-dashoffset="{round(2 * 3.14159 * rr, 1)}" data-c="{round(2 * 3.14159 * rr, 1)}"/>'
             for rr, c, _ in RINGS)
add("endcard", BODY, TOTAL, f"""
    #ec {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 30%, #1A2130 0%, #0B0E14 60%, #06080C 100%); }}
    #grid {{ position: absolute; inset: 0; opacity: 0.12; background: repeating-linear-gradient(0deg, #C6FF00 0 1px, transparent 1px 64px),
             repeating-linear-gradient(90deg, #C6FF00 0 1px, transparent 1px 64px); }}
    .ctr {{ position: absolute; left: 148px; width: 740px; text-align: center; }}
    #rings {{ top: 300px; }}
    #rings svg {{ transform: rotate(-90deg); }}
    #e-ok {{ position: absolute; left: 468px; top: 400px; width: 100px; height: 100px; display: flex; align-items: center; justify-content: center; opacity: 0; }}
    #e-s {{ top: 606px; font-size: 30px; color: var(--volt); }}
    #e-t1 {{ top: 650px; font-size: 80px; line-height: 1.05; color: #fff; white-space: nowrap; }}
    #e-t2 {{ top: 740px; font-size: 80px; line-height: 1.05; color: var(--volt); white-space: nowrap; }}
    .lo {{ left: 120px; width: 660px; }}
    #e-brand {{ top: 880px; }}
    #e-brand span {{ display: inline-flex; align-items: center; gap: 14px; padding: 10px 24px 10px 12px; border-radius: 18px; background: #F5F7FA;
                     color: var(--bk); font-size: 32px; box-shadow: 0 10px 26px rgba(0,0,0,0.35); }}
    #e-brand img {{ width: 54px; height: 54px; }}
    #e-wa {{ top: 1000px; }}
    #e-wa span {{ display: inline-block; padding: 10px 30px 12px; border-radius: 40px; background: var(--volt); color: var(--bk); font-size: 44px;
                  box-shadow: 0 8px 0 #7FA300, 0 16px 30px rgba(0,0,0,0.4); }}
    #e-loc {{ top: 1124px; font-size: 30px; line-height: 1.3; color: #F5F7FA; }}
""", f"""
    <div id="ec"><div id="grid"></div>
      <div class="ctr" id="rings"><svg width="300" height="300" viewBox="0 0 300 300">{rs}</svg></div>
      <div id="e-ok">{CHECK.format(s=90, c='#F5F7FA')}</div>
      <div class="ctr cp" id="e-s">Latihan selesai &middot; 2/2</div>
      <div class="ctr lx" id="e-t1">Kuatkan betis,</div>
      <div class="ctr lx" id="e-t2">terus berlari!</div>
      <div class="ctr lo lx" id="e-brand"><span><img src="assets/logo_urban.png" alt="">Urban Sports &amp; Rehab Centre</span></div>
      <div class="ctr lo lx" id="e-wa"><span>WhatsApp 017-800 8083</span></div>
      <div class="ctr lo cp" id="e-loc">Taman Mount Austin, Johor Bahru</div>
    </div>
""", """
    tl.fromTo("#ec", { clipPath: "circle(0% at 50% 25%)" }, { clipPath: "circle(150% at 50% 25%)", duration: 0.45, ease: "power2.inOut" }, 0);
    document.querySelectorAll(".rg").forEach(function (el, i) {
      tl.fromTo(el, { strokeDashoffset: +el.dataset.c }, { strokeDashoffset: 0, duration: 0.8, ease: "power2.out" }, 0.3 + i * 0.12);
    });
    tl.fromTo("#e-ok", { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(3)" }, 1.15);
    tl.fromTo("#e-s", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.5);
    tl.fromTo("#e-t1", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.28, ease: "power3.out" }, 0.55);
    tl.fromTo("#e-t2", { opacity: 0, scale: 1.3 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.2)" }, 0.7);
    tl.fromTo("#e-brand", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }, 0.95);
    tl.fromTo("#e-wa", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, 1.05);
    tl.fromTo("#e-loc", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.9);
    tl.to("#e-wa span", { scale: 1.05, duration: 0.25, yoyo: true, repeat: 1, ease: "sine.inOut" }, 2.2);
""", z=9)

# ================================================================== SFX (Sonniss GDC premium + house set)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("btrans", 0.0, 0.3), ("wbeep", 0.12, 0.3), ("uisel", 0.08, 0.25), ("wbeep", r(T_BETIS - 0.03), 0.25),
        ("thud", T_SAKIT, 0.6), ("walert", T_SAKIT + 0.02, 0.32), ("noisy", T_SAKIT, 0.3), ("pop", T_CRAMP, 0.28), ("wbeep", T_CRAMP + 0.03, 0.3),
        ("uisel", T_BILA, 0.2),
        ("btrans", S["T1"] - 0.2, 0.28), ("uisel", S["T1"] + 0.2, 0.22)]
CUES += [c for t_ in T_LAP for c in (("uisel", t_, 0.32), ("wbeep", t_ + 0.04, 0.28))]
CUES += [("nbeep", S["T2"] + 0.05, 0.3), ("pop", T_DUA, 0.22), ("pop", T_DUA + 0.22, 0.22)]
for k in ("X1", "X2"):
    CUES += [("btrans", S[k] - 0.15, 0.28), ("mconfirm", S[k] + 0.05, 0.3), ("tick1", S[k] + 0.7, 0.3)]
    CUES += [c for t_ in REPS[k] for c in (("wbeep", t_, 0.38), ("pop", t_ + 0.02, 0.2))]
CUES += [("btrans", S["T3"] - 0.15, 0.25), ("nbeep", S["T3"] + 0.08, 0.32),
         ("uisel", S["T4"] + 0.05, 0.25), ("click", T_FOLLOW, 0.45), ("ping", T_FOLLOW + 0.1, 0.25),
         ("whoosh_a", BODY - 0.05, 0.3), ("mconfirm", BODY + 1.15, 0.35), ("wbeep", BODY + 0.3, 0.25), ("wbeep", BODY + 0.42, 0.25),
         ("wbeep", BODY + 0.54, 0.25), ("pop", BODY + 1.05, 0.22), ("twinkle", BODY + 2.2, 0.2)]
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
        return 540, 1100
    k = min(range(len(tr)), key=lambda i: abs(tr[i]["t"] - src))
    bs = [h["box"] for h in tr[k]["heads"] if h["box"][2] - h["box"][0] > 40] or [[440, 700, 640, 1000]]
    b = max(bs, key=lambda b: (b[2] - b[0]) * (b[3] - b[1]))
    return int((b[0] + b[2]) / 2), int((b[1] + b[3]) / 2)


vids, js = [], []
for i, k in enumerate(ORDER):
    s = SEG[k]
    talk = k.startswith("T")
    ox, oy = head_c(s["clip"], s["src"] + s["dur"] / 2)
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{s['clip']}.mp4" data-start="{s['start']}" data-duration="{s['dur']}" data-media-start="{s['src']}"
               data-track-index="0" data-has-audio="{'true' if talk else 'false'}" data-volume="{1 if talk else 0}" data-audio-group="voice"{'' if talk else ' muted'} playsinline></video>
      </div>''')
    if i == 0:
        js.append(f'tl.fromTo("#w0", {{ scale: 1.0 }}, {{ scale: 1.06, duration: {s["dur"]}, ease: "none" }}, 0);')
        js.append(f'tl.fromTo("#w0", {{ x: 0 }}, {{ x: 14, duration: 0.04, yoyo: true, repeat: 7, ease: "none", immediateRender: false }}, {T_SAKIT});')
    else:
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.06 }}, {{ scale: 1.0, duration: 0.22, ease: "power2.out" }}, {s["start"]});')
        js.append(f'tl.fromTo("#w{i}", {{ scale: 1.0 }}, {{ scale: {1.035 if talk else 1.03}, duration: {r(s["dur"] - 0.22)}, ease: "none", immediateRender: false }}, {r(s["start"] + 0.22)});')

QUIET, DEMO = 0.075, 0.3
pts = [{"t": 0, "v": 0.18}, {"t": 0.3, "v": QUIET}, {"t": r(S["X1"] - 0.3), "v": QUIET}, {"t": r(S["X1"] + 0.1), "v": DEMO},
       {"t": r(S["T3"] - 0.25), "v": DEMO}, {"t": r(S["T3"] + 0.1), "v": QUIET}, {"t": r(BODY - 0.1), "v": QUIET},
       {"t": r(BODY + 0.3), "v": 0.42}, {"t": r(TOTAL - 0.9), "v": 0.42}, {"t": r(TOTAL - 0.05), "v": 0.0}]
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": pts}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
         for k, (n, s, d, z) in enumerate(SC)]
VO = (f'      <audio id="vo" class="clip" src="assets/footage/WA0011_vo.wav" data-start="0" data-duration="{r(VO_SRC[1] - VO_SRC[0])}" '
      f'data-media-start="{VO_SRC[0]}" data-volume="1" data-track-index="14" data-audio-group="voice"></audio>')
OVER = "" if CLEAN else f"""      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
{VO}
      <audio id="music" class="clip" src="assets/music/volatile.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="28.0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0B0E14; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #logo {{ position: absolute; left: 119px; top: 228px; width: 62px; height: 62px; z-index: 7; border-radius: 16px; background: #fff; border: 3px solid #C6FF00; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 10; font: 800 44px LX, sans-serif; color: rgba(255,255,255,0.5); letter-spacing: 0.2em; }}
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
print("hook betis/sakit/cramp/bila", T_BETIS, T_SAKIT, T_CRAMP, T_BILA, "laps", T_LAP, "reps", REPS, "follow", T_FOLLOW)

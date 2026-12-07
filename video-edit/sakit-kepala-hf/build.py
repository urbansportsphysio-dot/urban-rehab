"""HyperFrames project generator: "Sakit kepala? Mungkin punca dari leher" (talking head, Malay).

Look ("clinic notebook", different from earlier videos): off-white paper cards with a hard black border and offset
shadow, violet ink #6C4BFF, pain red #FF3B2F, Archivo Black + JetBrains Mono, hand-drawn SVG marks.
Writes index.html (footage, punch-ins, logo, music, SFX), one sub-composition per beat and the captions composition.

usage: python build.py <hyperframes_project_dir> words.json [--preview] [--clean]
"""
import json, os, sys

PROJ, WORDS = sys.argv[1:3]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920

SEGS = [  # (clip, media in, duration)
    ("WA0005", 1.15, 4.20),   # HOOK (patient holding head): "Kenapa selalu sakit kepala ni? ... kerja ataupun ... girlfriend?"
    ("WA0006", 2.65, 4.10),   # retake only: "Tapi sebenarnya, kalau anda tak tahu, sakit kepala ni boleh disebabkan oleh ... leher"
    ("WA0007", 0.40, 7.05),   # "Kondisi ni kita panggil cervicogenic headache ... tegang ... saraf yang tersepit"
    ("WA0008", 0.80, 7.85),   # "jangan ingat nak urut je ... Urban Sports & Rehab Centre ... follow"
]
STARTS, t = [], 0.0
for _, _, d in SEGS:
    STARTS.append(round(t, 3)); t += d
BODY = round(t, 3)
END = 3.4
TOTAL = round(BODY + END, 3)
# head boxes (MediaPipe union over each segment, 1080x1920): WA0005 456-666 x 1012-1236 y; WA0006 350-602 x 420-734;
# WA0007 397-644 x 443-741; WA0008 405-661 x 540-846.  Punch-in origins = face centres.
FACE = [(561, 1110), (476, 560), (520, 590), (533, 690)]
CAP_Y = [886, 1196, 1196, 1206]     # caption centre: above the patient's head in the hook, under the cards otherwise
CAP_X0, CAP_W = 120, 660


def A(i, src_t):  # absolute film time of a source time in segment i
    return round(STARTS[i] + src_t - SEGS[i][1], 3)


def L(i, src_t):  # scene-local time
    return round(src_t - SEGS[i][1], 3)


# ------------------------------------------------------------------ captions
words = json.load(open(WORDS))
groups = []
for i, (clip, m0, d) in enumerate(SEGS):
    ws = [dict(w, s=A(i, w["s"]), e=A(i, min(w["e"], m0 + d))) for w in words[clip] if m0 - 0.05 <= w["s"] < m0 + d - 0.05]
    cur = []
    for k, w in enumerate(ws):
        cur.append(w)
        nxt = ws[k + 1] if k + 1 < len(ws) else None
        if len(cur) >= 3 or w["w"][-1] in ".,?!" or not nxt or nxt["s"] - w["e"] >= 0.15:
            groups.append({"seg": i, "words": cur}); cur = []
for g in groups:
    g["start"] = round(max(STARTS[g["seg"]], g["words"][0]["s"] - 0.05), 3)
for k, g in enumerate(groups):
    seg_end = STARTS[g["seg"]] + SEGS[g["seg"]][2]
    nxt = groups[k + 1]["start"] if k + 1 < len(groups) and groups[k + 1]["seg"] == g["seg"] else seg_end
    g["end"] = round(min(nxt, max(g["words"][-1]["e"] + 0.22, g["start"] + 0.5), seg_end), 3)

# ------------------------------------------------------------------ look
ROOT_CSS = """
  --paper: #F4F1EA; --ink: #121018; --violet: #6C4BFF; --red: #FF3B2F; --lilac: #CFC4FF; --muted: #5d5868;
"""
PAPER = "background: var(--paper); border: 4px solid var(--ink); border-radius: 18px; box-shadow: 10px 10px 0 var(--ink);"


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'Archivo Black', sans-serif; color: var(--ink); }}
    .paper {{ {PAPER} }}
    .mono {{ font-family: 'JetBrains Mono', monospace; font-weight: 700; }}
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


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)


BRIEFCASE = ('<svg width="54" height="46" viewBox="0 0 54 46"><rect x="3" y="12" width="48" height="31" rx="6" fill="#6C4BFF" stroke="#121018" stroke-width="4"/>'
             '<path d="M19 12 V6 a3 3 0 0 1 3 -3 h10 a3 3 0 0 1 3 3 V12" fill="none" stroke="#121018" stroke-width="4"/><path d="M3 26 H51" stroke="#121018" stroke-width="4"/></svg>')
HEART = ('<svg width="52" height="46" viewBox="0 0 52 46"><path d="M26 43 C 8 30, 2 22, 2 13 A 11 11 0 0 1 26 8 A 11 11 0 0 1 50 13 C 50 22, 44 30, 26 43 Z" '
         'fill="#FF3B2F" stroke="#121018" stroke-width="4" stroke-linejoin="round"/></svg>')

# ================================================================== HOOK (seg 0) head low (y 1012+)
t_kerja, t_gf = L(0, 3.22), L(0, 4.86)
hook = scene("hook", SEGS[0][2], """
    #hk-strip { position: absolute; left: 120px; top: 330px; padding: 10px 18px; background: var(--red); color: #fff; border: 4px solid var(--ink);
                font-size: 30px; letter-spacing: 0.04em; transform: rotate(-2deg); }
    #hk-t1, #hk-t2 { position: absolute; left: 120px; padding: 6px 22px 10px; background: var(--paper); border: 4px solid var(--ink);
                     box-shadow: 10px 10px 0 var(--ink); line-height: 1.02; }
    #hk-t1 { top: 404px; font-size: 80px; }
    #hk-t2 { top: 520px; font-size: 80px; color: var(--violet); }
    #hk-bolt { position: absolute; left: 556px; top: 300px; overflow: visible; }
    .hk-st { position: absolute; top: 726px; height: 92px; padding: 0 24px; display: flex; align-items: center; gap: 16px; font-size: 40px; }
    #hk-s1 { left: 120px; } #hk-s2 { left: 400px; }
    #hk-wav { position: absolute; left: 700px; top: 1010px; overflow: visible; }
""", f"""
    <div id="hk-strip">SAKIT KEPALA LAGI?</div>
    <div id="hk-t1">KENAPA SELALU</div>
    <div id="hk-t2">SAKIT KEPALA?</div>
    <svg id="hk-bolt" width="56" height="84" viewBox="0 0 80 120"><path id="hk-bolt-p" d="M48 4 L 14 66 L 40 66 L 28 116 L 70 46 L 44 46 Z" fill="#FF3B2F"
         stroke="#121018" stroke-width="5" stroke-linejoin="round"/></svg>
    <div id="hk-s1" class="hk-st paper">{BRIEFCASE}<span>KERJA?</span></div>
    <div id="hk-s2" class="hk-st paper">{HEART}<span>GIRLFRIEND?</span></div>
    <svg id="hk-wav" width="90" height="150" viewBox="0 0 90 150"><g fill="none" stroke="#FF3B2F" stroke-width="8" stroke-linecap="round">
      <path id="hk-w1" d="M14 30 Q 34 75 14 120"/><path id="hk-w2" d="M40 14 Q 70 75 40 136"/></g></svg>
""", f"""
    tl.fromTo("#hk-strip", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, 0);
    tl.fromTo("#hk-t1", {{ y: 26, scaleY: 0.85 }}, {{ y: 0, scaleY: 1, duration: 0.3, ease: "back.out(2)" }}, 0);
    tl.fromTo("#hk-t2", {{ y: 26, scaleY: 0.85 }}, {{ y: 0, scaleY: 1, duration: 0.3, ease: "back.out(2)" }}, 0.08);
    tl.fromTo("#hk-bolt", {{ scale: 0, rotation: -30 }}, {{ scale: 1, rotation: 0, duration: 0.3, ease: "back.out(3)" }}, 0.35);
    tl.to("#hk-bolt", {{ rotation: 8, duration: 0.12, yoyo: true, repeat: 5, ease: "sine.inOut" }}, 0.7);
    tl.fromTo("#hk-wav", {{ opacity: 0, x: -10 }}, {{ opacity: 1, x: 0, duration: 0.2 }}, 0.1);
    tl.to("#hk-wav", {{ x: 10, duration: 0.35, yoyo: true, repeat: 7, ease: "sine.inOut" }}, 0.3);
    tl.fromTo("#hk-s1", {{ opacity: 0, scale: 0.5, rotation: -10 }}, {{ opacity: 1, scale: 1, rotation: -4, duration: 0.3, ease: "back.out(2.6)" }}, {t_kerja});
    tl.fromTo("#hk-s2", {{ opacity: 0, scale: 0.5, rotation: 10 }}, {{ opacity: 1, scale: 1, rotation: 3, duration: 0.3, ease: "back.out(2.6)" }}, {t_gf});
    tl.to(["#hk-strip", "#hk-t1", "#hk-t2", "#hk-bolt", "#hk-s1", "#hk-s2", "#hk-wav"], {{ opacity: 0, y: -24, duration: 0.2, ease: "power2.in" }}, {SEGS[0][2] - 0.22});
""")

# ================================================================== PUNCA (seg 1) head 420-734: cards on the chest band
t_card, t_leher = L(1, 3.86), L(1, 6.00)
punca = scene("punca", SEGS[1][2], """
    #pc-card { position: absolute; left: 120px; top: 784px; width: 660px; height: 318px; padding: 24px 28px; }
    #pc-lab { font-size: 28px; color: var(--muted); letter-spacing: 0.08em; }
    .pc-row { position: relative; display: flex; align-items: center; gap: 16px; font-size: 46px; margin-top: 10px; }
    .pc-x { width: 46px; height: 46px; }
    .pc-strike { position: absolute; left: 60px; top: 28px; overflow: visible; }
    #pc-r3 { color: var(--violet); font-size: 70px; margin-top: 14px; }
    #pc-neck { position: absolute; right: 26px; top: 40px; overflow: visible; }
""", """
    <div id="pc-card" class="paper">
      <div id="pc-lab" class="mono">PUNCA SEBENAR?</div>
      <div id="pc-r1" class="pc-row"><span>Kerja</span><svg class="pc-strike" width="200" height="20" viewBox="0 0 200 20"><path id="pc-k1" d="M2 12 C 60 4, 130 18, 196 8"
           fill="none" stroke="#FF3B2F" stroke-width="8" stroke-linecap="round" stroke-dasharray="220" stroke-dashoffset="220"/></svg></div>
      <div id="pc-r2" class="pc-row"><span>Girlfriend</span><svg class="pc-strike" width="290" height="20" viewBox="0 0 290 20"><path id="pc-k2" d="M2 10 C 90 18, 190 2, 286 12"
           fill="none" stroke="#FF3B2F" stroke-width="8" stroke-linecap="round" stroke-dasharray="310" stroke-dashoffset="310"/></svg></div>
      <div id="pc-r3" class="pc-row"><span id="pc-leher">LEHER!</span></div>
      <svg id="pc-neck" width="150" height="250" viewBox="0 0 150 250">
        <circle cx="75" cy="44" r="38" fill="#CFC4FF" stroke="#121018" stroke-width="5"/>
        <g id="pc-spine" fill="#F4F1EA" stroke="#121018" stroke-width="4">
          <rect x="58" y="92" width="34" height="16" rx="5"/><rect x="58" y="112" width="34" height="16" rx="5"/><rect x="58" y="132" width="34" height="16" rx="5"/>
          <rect x="58" y="152" width="34" height="16" rx="5"/><rect x="58" y="172" width="34" height="16" rx="5"/><rect x="58" y="192" width="34" height="16" rx="5"/>
          <rect x="58" y="212" width="34" height="16" rx="5"/></g>
        <circle id="pc-glow" cx="75" cy="150" r="58" fill="none" stroke="#FF3B2F" stroke-width="7" opacity="0"/>
        <path id="pc-arrow" d="M120 150 C 150 110, 140 70, 112 52" fill="none" stroke="#6C4BFF" stroke-width="7" stroke-linecap="round" stroke-dasharray="140" stroke-dashoffset="140"/>
      </svg>
    </div>
""", f"""
    tl.fromTo("#pc-card", {{ opacity: 0, y: 60, rotation: -3 }}, {{ opacity: 1, y: 0, rotation: 0, duration: 0.35, ease: "back.out(1.8)" }}, 0.15);
    tl.fromTo("#pc-k1", {{ strokeDashoffset: 220 }}, {{ strokeDashoffset: 0, duration: 0.28, ease: "power2.out" }}, {t_card});
    tl.fromTo("#pc-k2", {{ strokeDashoffset: 310 }}, {{ strokeDashoffset: 0, duration: 0.3, ease: "power2.out" }}, {t_card + 0.45});
    tl.to(["#pc-r1", "#pc-r2"], {{ opacity: 0.45, duration: 0.2 }}, {t_card + 0.8});
    tl.fromTo("#pc-r3", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.8)" }}, {t_leher});
    tl.fromTo("#pc-glow", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", transformOrigin: "75px 150px" }}, {t_leher});
    tl.fromTo("#pc-arrow", {{ strokeDashoffset: 140 }}, {{ strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }}, {t_leher + 0.1});
    tl.to("#pc-card", {{ opacity: 0, y: 30, duration: 0.2, ease: "power2.in" }}, {SEGS[1][2] - 0.22});
""")

# ================================================================== ISTILAH (seg 2) head 443-741
t_term, t_maks, t_tegang, t_saraf, t_sepit = L(2, 1.42), L(2, 2.38), L(2, 3.96), L(2, 5.26), L(2, 6.16)
TERM = "CERVICOGENIC HEADACHE"
istilah = scene("istilah", SEGS[2][2], f"""
    #is-card {{ position: absolute; left: 120px; top: 800px; width: 660px; height: 300px; padding: 24px 28px; }}
    #is-lab {{ font-size: 28px; color: var(--muted); letter-spacing: 0.08em; }}
    #is-term {{ position: relative; margin-top: 10px; font-size: 52px; line-height: 1.02; color: var(--violet); }}
    #is-term span {{ display: inline-block; opacity: 0; }}
    #is-mean {{ margin-top: 18px; font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 30px; line-height: 1.25; opacity: 0; }}
    #is-mean b {{ background: var(--lilac); padding: 0 6px; }}
    .is-chip {{ position: absolute; left: 120px; width: 660px; height: 128px; padding: 0 26px; display: flex; align-items: center; gap: 22px;
                font-size: 44px; opacity: 0; }}
    #is-c1 {{ top: 806px; }} #is-c2 {{ top: 962px; }}
    .is-ico {{ flex: none; width: 92px; height: 92px; border-radius: 14px; border: 4px solid var(--ink); background: var(--lilac); display: flex;
               align-items: center; justify-content: center; }}
    #is-c2 .is-ico {{ background: #FFD1CC; }}
""", f"""
    <div id="is-card" class="paper">
      <div id="is-lab" class="mono">ISTILAH FISIO</div>
      <div id="is-term">{'<br>'.join(''.join(f'<span>{c}</span>' for c in w) for w in TERM.split())}</div>
      <div id="is-mean">= sakit kepala yang <b>berpunca dari leher</b></div>
    </div>
    <div id="is-c1" class="is-chip paper"><div class="is-ico"><svg width="64" height="64" viewBox="0 0 64 64"><path d="M6 40 C 18 20, 26 56, 34 32 S 52 22, 58 34"
         fill="none" stroke="#121018" stroke-width="6" stroke-linecap="round"/><path d="M6 22 L 58 22" stroke="#6C4BFF" stroke-width="6" stroke-linecap="round" stroke-dasharray="6 9"/></svg></div>
      <span>Otot leher tegang</span></div>
    <div id="is-c2" class="is-chip paper"><div class="is-ico"><svg width="70" height="64" viewBox="0 0 70 64"><path id="is-nerve" d="M2 32 C 14 32, 18 20, 26 32 L 30 32 L 35 24 L 40 40 L 44 32 C 52 44, 56 32, 68 32"
         fill="none" stroke="#FF3B2F" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M30 10 L 30 22 M40 54 L 40 42" stroke="#121018" stroke-width="6" stroke-linecap="round"/></svg></div>
      <span>Saraf tersepit</span></div>
""", f"""
    tl.fromTo("#is-card", {{ opacity: 0, y: 60, rotation: 3 }}, {{ opacity: 1, y: 0, rotation: 0, duration: 0.35, ease: "back.out(1.8)" }}, {t_term - 0.3});
    tl.to("#is-term span", {{ opacity: 1, duration: 0.01, stagger: 0.045 }}, {t_term});
    tl.fromTo("#is-mean", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {round(t_term + 0.7, 3)});
    tl.to("#is-card", {{ opacity: 0, x: -40, duration: 0.16, ease: "power2.in" }}, {round(t_tegang - 0.06, 3)});
    tl.fromTo("#is-c1", {{ opacity: 0, x: 60, rotation: 2 }}, {{ opacity: 1, x: 0, rotation: -1.5, duration: 0.32, ease: "back.out(2)" }}, {round(t_tegang + 0.1, 3)});
    tl.fromTo("#is-c2", {{ opacity: 0, x: 60, rotation: -2 }}, {{ opacity: 1, x: 0, rotation: 1.5, duration: 0.32, ease: "back.out(2)" }}, {t_saraf});
    tl.to("#is-c2", {{ x: 7, duration: 0.05, yoyo: true, repeat: 7, ease: "none" }}, {t_sepit});
    tl.fromTo("#is-nerve", {{ scaleY: 1 }}, {{ scaleY: 0.45, duration: 0.12, yoyo: true, repeat: 3, transformOrigin: "35px 32px" }}, {t_sepit});
    tl.to(["#is-c1", "#is-c2"], {{ opacity: 0, y: 30, duration: 0.2, ease: "power2.in" }}, {SEGS[2][2] - 0.22});
""")

# ================================================================== RAWATAN (seg 3) head 540-846: cards from y 880
t_jangan, t_urut, t_urban, t_follow = L(3, 2.20), L(3, 2.72), L(3, 3.72), L(3, 7.34)
rawatan = scene("rawatan", SEGS[3][2], """
    #rw-no { position: absolute; left: 120px; top: 880px; height: 118px; padding: 0 28px; display: flex; align-items: center; gap: 20px; font-size: 52px; opacity: 0; }
    #rw-no-strike { position: absolute; left: 110px; top: 50px; overflow: visible; }
    #rw-loc { position: absolute; left: 120px; top: 880px; width: 660px; height: 200px; padding: 22px 26px; display: flex; gap: 22px; align-items: center; opacity: 0; }
    #rw-loc img { width: 120px; height: 114px; border-radius: 16px; border: 4px solid var(--ink); }
    #rw-name { font-size: 38px; line-height: 1.05; }
    #rw-name small { display: block; margin-top: 8px; font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 28px; color: var(--muted); }
    #rw-pin { position: absolute; right: 22px; top: -54px; overflow: visible; }
    #rw-follow { position: absolute; left: 120px; top: 900px; height: 74px; padding: 0 26px; display: flex; align-items: center; gap: 14px;
                 background: var(--violet); color: #fff; border: 4px solid var(--ink); border-radius: 18px; box-shadow: 8px 8px 0 var(--ink);
                 font-size: 34px; opacity: 0; }
    #rw-done { position: absolute; left: 120px; top: 900px; height: 74px; padding: 0 26px; display: flex; align-items: center;
               background: var(--paper); color: var(--violet); border: 4px solid var(--ink); border-radius: 18px; font-size: 34px; opacity: 0; }
""", """
    <div id="rw-no" class="paper"><svg width="64" height="64" viewBox="0 0 64 64"><path d="M14 40 C 10 26, 20 14, 32 16 C 44 18, 50 30, 46 42 L 40 54 L 22 54 Z"
         fill="#FFD1CC" stroke="#121018" stroke-width="4" stroke-linejoin="round"/><path d="M24 24 V36 M32 22 V36 M40 26 V38" stroke="#121018" stroke-width="4" stroke-linecap="round"/></svg>
      <span>URUT JE?</span>
      <svg id="rw-no-strike" width="260" height="30" viewBox="0 0 260 30"><path id="rw-k" d="M4 18 C 80 6, 170 26, 256 10" fill="none" stroke="#FF3B2F"
           stroke-width="10" stroke-linecap="round" stroke-dasharray="270" stroke-dashoffset="270"/></svg></div>
    <div id="rw-loc" class="paper"><img src="assets/logo_urban.png" alt="">
      <div id="rw-name">Urban Sports &amp; Rehab Centre<small>Rawatan punca sakit kepala</small></div>
      <svg id="rw-pin" width="64" height="84" viewBox="0 0 64 84"><path d="M32 80 C 32 80, 4 48, 4 30 A 28 28 0 0 1 60 30 C 60 48, 32 80, 32 80 Z" fill="#FF3B2F"
           stroke="#121018" stroke-width="5"/><circle cx="32" cy="30" r="10" fill="#F4F1EA" stroke="#121018" stroke-width="4"/></svg></div>
    <div id="rw-follow">+ Follow untuk tips</div>
    <div id="rw-done">✓ Following</div>
""", f"""
    tl.fromTo("#rw-no", {{ opacity: 0, y: 50, rotation: -3 }}, {{ opacity: 1, y: 0, rotation: -1.5, duration: 0.3, ease: "back.out(2)" }}, {t_jangan - 0.05});
    tl.fromTo("#rw-k", {{ strokeDashoffset: 270 }}, {{ strokeDashoffset: 0, duration: 0.28, ease: "power2.out" }}, {t_urut + 0.05});
    tl.to("#rw-no", {{ opacity: 0, x: -50, duration: 0.2, ease: "power2.in" }}, {t_urban - 0.3});
    tl.fromTo("#rw-loc", {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.32, ease: "back.out(1.8)" }}, {t_urban - 0.1});
    tl.fromTo("#rw-pin", {{ y: -60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "bounce.out" }}, {t_urban + 0.15});
    tl.to("#rw-loc", {{ opacity: 0, y: -20, duration: 0.2, ease: "power2.in" }}, {round(t_follow - 1.1, 3)});
    tl.fromTo("#rw-follow", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "back.out(2)" }}, {round(t_follow - 0.9, 3)});
    tl.to("#rw-follow", {{ scale: 0.92, duration: 0.08, yoyo: true, repeat: 1 }}, {t_follow});
    tl.to("#rw-follow", {{ opacity: 0, duration: 0.06 }}, {t_follow + 0.16});
    tl.fromTo("#rw-done", {{ opacity: 0, scale: 0.85 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.4)" }}, {t_follow + 0.14});
    tl.to(["#rw-done"], {{ opacity: 0, y: 30, duration: 0.2, ease: "power2.in" }}, {SEGS[3][2] - 0.22});
""")

# ================================================================== END CARD ("prescription")
endcard = scene("endcard", END, """
    #ec-bg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: var(--paper);
             background-image: linear-gradient(rgba(108,75,255,0.10) 2px, transparent 2px); background-size: 100% 56px; }
    #ec-rx { position: absolute; left: 120px; top: 330px; width: 660px; padding: 30px 32px; background: #fff; border: 4px solid var(--ink);
             border-radius: 18px; box-shadow: 12px 12px 0 var(--violet); }
    #ec-head { display: flex; align-items: center; gap: 18px; }
    #ec-head img { width: 110px; height: 105px; border-radius: 16px; border: 4px solid var(--ink); }
    #ec-name { font-size: 34px; line-height: 1.05; }
    #ec-name small { display: block; margin-top: 6px; font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 28px; color: var(--muted); }
    #ec-lab { margin-top: 26px; font-family: 'JetBrains Mono', monospace; font-weight: 700; font-size: 28px; color: var(--violet); letter-spacing: 0.06em; }
    #ec-line { margin-top: 6px; font-size: 56px; line-height: 1.04; }
    #ec-line b { color: var(--red); }
    #ec-wa { position: absolute; left: 120px; top: 900px; width: 660px; height: 104px; display: flex; align-items: center; justify-content: center; gap: 16px;
             background: var(--ink); color: var(--paper); border-radius: 18px; font-size: 40px; box-shadow: 10px 10px 0 var(--violet); }
    #ec-wa b { color: var(--lilac); }
    #ec-loc { position: absolute; left: 120px; top: 1050px; width: 660px; text-align: center; font-family: 'JetBrains Mono', monospace; font-weight: 700;
              font-size: 28px; color: var(--muted); }
""", """
    <div id="ec-bg"></div>
    <div id="ec-rx">
      <div id="ec-head"><img src="assets/logo_urban.png" alt=""><div id="ec-name">Urban Sports &amp; Rehab Centre<small>Fisioterapi · JB</small></div></div>
      <div id="ec-lab">NOTA FISIO:</div>
      <div id="ec-line">Sakit kepala?<br><b>Check leher</b> dulu.</div>
    </div>
    <div id="ec-wa"><b>WhatsApp</b> 017-800 8083</div>
    <div id="ec-loc">Taman Mount Austin, Johor Bahru</div>
""", """
    tl.fromTo("#ec-bg", { xPercent: -100 }, { xPercent: 0, duration: 0.4, ease: "power4.out" }, 0);
    tl.fromTo("#ec-rx", { opacity: 0, y: 60, rotation: -4 }, { opacity: 1, y: 0, rotation: -1, duration: 0.45, ease: "back.out(1.7)" }, 0.25);
    tl.fromTo("#ec-line", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.65);
    tl.fromTo("#ec-wa", { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.2)" }, 0.9);
    tl.fromTo("#ec-loc", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 1.1);
    tl.to("#ec-wa", { scale: 1.04, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, 1.5);
""")

# ================================================================== CAPTIONS (active word on a violet block)
cap_html, cap_js = [], []
for k, g in enumerate(groups):
    y = CAP_Y[g["seg"]]
    spans = " ".join(f'<span id="cw{k}_{j}" class="cw">{w["w"].replace("&", "&amp;")}</span>' for j, w in enumerate(g["words"]))
    pos = f'top: {y - 40}px;' if g['seg'] == 0 else f'bottom: {H - 1240}px;'
    cap_html.append(f'    <div id="cg{k}" class="cg" style="{pos}">{spans}</div>')
    cap_js.append(f'tl.fromTo("#cg{k}", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.1, ease: "power2.out" }}, {g["start"]});')
    for j, w in enumerate(g["words"]):
        cap_js.append(f'tl.fromTo("#cw{k}_{j}", {{ backgroundColor: "rgba(108,75,255,0)", rotation: 0 }}, {{ backgroundColor: "rgba(108,75,255,1)", rotation: -2, duration: 0.06 }}, {w["s"]});')
        cap_js.append(f'tl.to("#cw{k}_{j}", {{ backgroundColor: "rgba(108,75,255,0)", rotation: 0, duration: 0.1 }}, {max(w["e"], w["s"] + 0.12)});')
    cap_js.append(f'tl.to("#cg{k}", {{ opacity: 0, duration: 0.08, ease: "power2.in" }}, {round(g["end"] - 0.08, 3)});')
    cap_js.append(f'tl.set("#cg{k}", {{ opacity: 0, visibility: "hidden" }}, {g["end"]});')
captions = scene("captions", BODY, f"""
    .cg {{ position: absolute; left: {CAP_X0}px; width: {CAP_W}px; text-align: center; opacity: 0; line-height: 1.22; overflow: visible; }}
    .cw {{ display: inline-block; padding: 0 10px; border-radius: 8px; font-size: 52px; color: #fff; letter-spacing: 0.005em;
           -webkit-text-stroke: 3px #121018; paint-order: stroke fill; text-shadow: 4px 4px 0 #121018; }}
""", "\n".join(cap_html), "\n".join("    " + j for j in cap_js))

for name, txt in [("hook", hook), ("punca", punca), ("istilah", istilah), ("rawatan", rawatan), ("endcard", endcard), ("captions", captions)]:
    write(os.path.join(PROJ, "compositions", f"{name}.html"), txt)

# ================================================================== SFX (peak lands one frame after the picture)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [
    ("hf_whoosh-short", 0.02, 0.40, None), ("heartbeat", 0.25, 0.42, None), ("heartbeat", 0.95, 0.38, None), ("heartbeat", 1.65, 0.32, None),
    ("pop", A(0, 3.22), 0.42, None), ("pop", A(0, 4.86), 0.45, None),
    ("whoosh2", STARTS[1], 0.40, None), ("swipe", STARTS[1] + 0.15, 0.40, None),
    ("scribble", A(1, 3.86), 0.50, 0.9), ("hf_impact-bass-2", A(1, 6.00), 0.30, None),
    ("whoosh1", STARTS[2], 0.36, None), ("typing", A(2, 1.42), 0.30, 0.95), ("tick", A(2, 2.38), 0.30, None),
    ("swipe", A(2, 3.96), 0.40, None), ("pop", A(2, 3.96), 0.30, None), ("swipe", A(2, 5.26), 0.40, None), ("hf_glitch-1", A(2, 6.16), 0.30, 0.9),
    ("whoosh2", STARTS[3], 0.40, None), ("swipe", A(3, 2.15), 0.40, None), ("scribble", A(3, 2.77), 0.50, 0.8),
    ("whoosh1", A(3, 3.62), 0.34, None), ("hf_ping", A(3, 3.87), 0.30, None), ("pop", A(3, 6.44), 0.32, None),
    ("click", A(3, 7.34), 0.50, None), ("success", A(3, 7.48), 0.34, None),
    ("whoosh1", BODY, 0.45, None), ("pop", BODY + 0.7, 0.36, None), ("success", BODY + 0.95, 0.30, None),
]
sfx_tags, lanes_end = [], []
for n, (f, t_pic, vol, cut) in enumerate(CUES):
    peak = 0.0 if f == "typing" else (0.05 if f.startswith("hf_glitch") else info[f]["peak"])
    start = round(max(0.0, t_pic + 1 / FPS - peak), 3)
    dur = round(min(info[f]["dur"], cut) if cut else info[f]["dur"], 3)
    dur = round(min(dur, TOTAL - start), 3)
    lane = next((i for i, e in enumerate(lanes_end) if e <= start), None)
    if lane is None:
        lanes_end.append(0); lane = len(lanes_end) - 1
    lanes_end[lane] = start + dur
    media = ' data-media-start="0.6"' if f == "typing" else ""
    fade = ' data-fade-out="0.2"' if cut else ""
    sfx_tags.append(f'      <audio id="sfx{n:02d}" class="clip" src="assets/sfx/{f}.wav" data-start="{start}" data-duration="{dur}"{media}'
                    f' data-volume="{vol}"{fade} data-track-index="{20 + lane}" data-audio-group="sfx"></audio>')

# ================================================================== ROOT
vids, js = [], []
for i, (clip, m0, d) in enumerate(SEGS):
    fx, fy = FACE[i]
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {fx}px {fy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{clip}.mp4" data-start="{STARTS[i]}" data-duration="{d}" data-media-start="{m0}"
               data-track-index="0" data-has-audio="true" data-audio-group="voice" playsinline></video>
      </div>''')
js.append(f'tl.fromTo("#w0", {{ scale: 1.12 }}, {{ scale: 1.0, duration: {SEGS[0][2]}, ease: "power1.out" }}, 0);')       # slow pull-out on the hook
js.append(f'tl.to("#w0", {{ x: 6, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }}, {A(0, 4.86)});')               # "girlfriend?" jolt
js.append(f'tl.fromTo("#w1", {{ scale: 1.0 }}, {{ scale: 1.08, duration: 0.25, ease: "power3.out" }}, {A(1, 6.00)});')     # "leher"
js.append(f'tl.fromTo("#w2", {{ scale: 1.0 }}, {{ scale: 1.06, duration: 0.25, ease: "power3.out" }}, {A(2, 1.42)});')     # the term
js.append(f'tl.to("#w2", {{ scale: 1.0, duration: 0.4, ease: "power2.inOut" }}, {A(2, 3.70)});')
js.append(f'tl.to("#w2", {{ x: 8, duration: 0.04, yoyo: true, repeat: 7, ease: "none" }}, {A(2, 6.16)});')                # "tersepit" shake
js.append(f'tl.fromTo("#w3", {{ scale: 1.0 }}, {{ scale: 1.07, duration: 0.25, ease: "power3.out" }}, {A(3, 2.72)});')     # "urut"
js.append(f'tl.to("#w3", {{ scale: 1.0, duration: 0.35, ease: "power2.inOut" }}, {A(3, 3.50)});')

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.12}, {"t": round(BODY - 0.1, 2), "v": 0.12}, {"t": round(BODY + 0.4, 2), "v": 0.5},
    {"t": round(TOTAL - 1.2, 2), "v": 0.5}, {"t": round(TOTAL - 0.05, 2), "v": 0.0}]}]}
hosts = []
for name, st, du in [("hook", STARTS[0], SEGS[0][2]), ("punca", STARTS[1], SEGS[1][2]), ("istilah", STARTS[2], SEGS[2][2]),
                     ("rawatan", STARTS[3], SEGS[3][2]), ("endcard", BODY, END)]:
    hosts.append(f'      <div id="{name}" data-composition-id="{name}" data-composition-src="compositions/{name}.html" data-start="{st}" '
                 f'data-duration="{du}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" '
                 f'style="z-index: {6 if name == "endcard" else 4};"></div>')
OVER = "" if CLEAN else f"""      <div id="grain"></div>
      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{BODY}"
           data-track-index="5" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index: 5;"></div>
      <audio id="music" class="clip" src="assets/music/hiphop1.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0.005"
             data-volume="1" data-track-index="10" data-audio-group="music"
             data-automation="{json.dumps(mus_auto).replace('"', '&quot;')}"></audio>
{chr(10).join(sfx_tags)}"""
if PREVIEW and not CLEAN:
    OVER += f'\n      <div id="wm" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="4" data-layout-ignore>PREVIEW</div>'

index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #121018; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #grain {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 3; pointer-events: none;
                background: linear-gradient(180deg, rgba(18,16,24,0.42) 0%, rgba(18,16,24,0.0) 20%); }}
      #logo {{ position: absolute; left: 120px; top: 232px; width: 92px; height: 87px; z-index: 5; border: 4px solid #121018; border-radius: 18px; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 9; font: 700 44px 'JetBrains Mono', monospace; color: rgba(255,255,255,0.45); letter-spacing: 0.2em; }}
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
write(os.path.join(PROJ, "index_clean.html" if CLEAN else "index.html"), index)
json.dump({"segments": [{"clip": c, "media_start": m, "duration": d, "start": s} for (c, m, d), s in zip(SEGS, STARTS)],
           "total": TOTAL, "groups": groups}, open(os.path.join(PROJ, "edit.json"), "w"), indent=1, ensure_ascii=False)
print("wrote project:", TOTAL, "s,", len(groups), "caption groups,", len(CUES), "sfx on", len(lanes_end), "lanes")

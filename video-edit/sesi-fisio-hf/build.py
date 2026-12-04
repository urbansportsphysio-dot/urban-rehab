"""Writes the HyperFrames project for "Sekali fisio, terus sembuh?" (talking head, Malay).

Generates index.html (footage, punch-ins, logo, music, SFX), one sub-composition per beat in compositions/
and the captions composition from the word timings. Everything is static HTML (no elements made by script).

usage: python build.py <hyperframes_project_dir> <words_p.json> <w12_words.json>
"""
import json, os, sys

PROJ, WORDS, W12 = sys.argv[1:4]
PREVIEW = "--preview" in sys.argv   # adds a PREVIEW watermark
CLEAN = "--clean" in sys.argv       # footage + punch-ins only (for the face audit), written to index_clean.html
FPS = 30
W, H = 1080, 1920

# ---------------------------------------------------------------- edit (source clip, media in, duration)
SEGS = [
    ("WA0007", 1.50, 4.32),   # hook: "Baru sekali buat fisio, tapi expect sakit terus hilang? Sebenarnya tak semestinya macam tu."
    ("WA0008", 0.52, 10.90),  # "Ada pesakit ... beberapa sesi, tapi ada juga ... recover, bergantung kepada ..."
    ("WA0009", 1.15, 3.15),   # "Setiap orang, dia punya badan ni ada proses pemulihan yang berbeza."
    ("WA0010", 0.78, 4.80),   # "So, jangan fokus untuk berapa kali kena datang. Fokus untuk cara pemulihan yang betul dulu."
    ("WA0011", 1.10, 5.95),   # "So kalau anda ada sebarang sakit, boleh komen ... rawatan."
    ("WA0012", 4.80, 4.70),   # 2nd take only: "kalau anda nak book appointment boleh tekan ni dekat bio. Boleh follow ..."
]
STARTS = []
t = 0.0
for _, _, d in SEGS:
    STARTS.append(round(t, 3)); t += d
BODY = round(t, 3)            # 33.82
END = 3.4
TOTAL = round(BODY + END, 3)
BROLL = ("WA0014", 0.30, STARTS[1] + 0.10, 3.20)   # treatment B-roll over "Ada pesakit ... beberapa sesi"
# face centre per segment (HeadSeg, 1080x1920): punch-in origin, caption y (centre) under / above the head
FACE = [(466, 730), (520, 850), (567, 780), (613, 1150), (533, 850), (567, 910)]
CAP_Y = [1040, 1140, 1080, 968, 1100, 1150]
CAP_X0, CAP_W = 120, 660          # below y 840 the safe zone is x 120..780 (TikTok action rail)

# ---------------------------------------------------------------- captions (word timings -> absolute)
words = json.load(open(WORDS))
w12 = json.load(open(W12))
FIX = {"Sebabnya": "Sebenarnya", "prosesi,": "sesi,", "kecerahan,": "kecederaan,", "So,": None}


def seg_words(i):
    clip, m0, d = SEGS[i]
    src = words[f"VID-20261204-{clip}"] if clip != "WA0012" else w12
    out = []
    for w in src:
        if m0 - 0.05 <= w["s"] < m0 + d - 0.05:
            txt = FIX.get(w["w"], w["w"])
            if txt is None:
                continue
            s = STARTS[i] + w["s"] - m0; e = STARTS[i] + min(w["e"], m0 + d) - m0
            out.append({"w": txt, "s": round(s, 3), "e": round(e, 3)})
    return out


groups = []
for i in range(len(SEGS)):
    ws = seg_words(i); cur = []
    for k, w in enumerate(ws):
        cur.append(w)
        nxt = ws[k + 1] if k + 1 < len(ws) else None
        if len(cur) >= 4 or w["w"][-1] in ".,?!" or not nxt or nxt["s"] - w["e"] >= 0.15:
            groups.append({"seg": i, "words": cur}); cur = []
for g in groups:
    g["start"] = round(max(STARTS[g["seg"]], g["words"][0]["s"] - 0.06), 3)
for k, g in enumerate(groups):
    seg_end = STARTS[g["seg"]] + SEGS[g["seg"]][2]
    nxt = groups[k + 1]["start"] if k + 1 < len(groups) and groups[k + 1]["seg"] == g["seg"] else seg_end
    g["end"] = round(min(nxt, max(g["words"][-1]["e"] + 0.25, g["start"] + 0.5), seg_end), 3)

# ---------------------------------------------------------------- shared look
CSS_VARS = """
  --teal-glass: rgba(9, 36, 34, 0.86);
  --teal-line: rgba(127, 224, 194, 0.55);
  --mint: #7FE0C2;
  --coral: #FF7A5C;
  --cream: #FFF6EA;
  --muted: rgba(255, 246, 234, 0.72);
  --ink: #0F2A28;
"""
GLASS = ("background: var(--teal-glass); border: 2px solid var(--teal-line); border-radius: 30px; "
         "backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px); box-shadow: 0 18px 50px rgba(0,0,0,0.35);")


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; {CSS_VARS} font-family: 'Outfit', sans-serif; color: var(--cream); }}
    .glass {{ {GLASS} }}
    .mono {{ font-family: 'Space Mono', monospace; }}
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


def rel(i, abs_t):
    return round(abs_t - STARTS[i], 3)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(text)


# ================================================================= HOOK (seg 0)
hook = scene("hook", SEGS[0][2], """
    #hk-row { position: absolute; left: 120px; top: 338px; width: 768px; height: 56px; }
    #hk-pill { position: absolute; left: 0; top: 0; padding: 10px 22px; border-radius: 999px; font-size: 28px; font-weight: 700;
               color: var(--mint); letter-spacing: 0.08em; }
    #hk-tag { position: absolute; right: 0; top: 0; padding: 10px 24px; border-radius: 999px; background: var(--coral);
              color: #fff; font-size: 30px; font-weight: 800; opacity: 0; box-shadow: 0 10px 30px rgba(255,122,92,0.45); }
    #hk-title { position: absolute; left: 120px; top: 404px; width: 768px; text-align: left; line-height: 0.98; }
    .hk-l { display: block; font-size: 84px; font-weight: 900; letter-spacing: -0.02em; text-shadow: 0 6px 26px rgba(0,0,0,0.55); }
    #hk-l1 { color: var(--cream); }
    #hk-l2 { color: var(--mint); position: relative; }
    #hk-swash, #hk-strike { position: absolute; left: 0; overflow: visible; }
    #hk-swash { top: 564px; left: 122px; }
    #hk-strike { top: 458px; left: 112px; }
""", """
    <div id="hk-row">
      <div id="hk-pill" class="glass mono">SESI 01</div>
      <div id="hk-tag">Tak semestinya ✕</div>
    </div>
    <div id="hk-title"><span id="hk-l1" class="hk-l">SEKALI FISIO,</span><span id="hk-l2" class="hk-l">TERUS SEMBUH?</span></div>
    <svg id="hk-swash" width="600" height="40" viewBox="0 0 640 40"><path id="hk-swash-p" d="M4 26 C 160 6, 420 6, 636 22"
         fill="none" stroke="#7FE0C2" stroke-width="10" stroke-linecap="round" stroke-dasharray="700" stroke-dashoffset="700"/></svg>
    <svg id="hk-strike" width="720" height="96" viewBox="0 0 720 110" preserveAspectRatio="none"><path id="hk-strike-p"
         d="M10 62 C 120 40, 240 78, 360 52 S 600 40, 708 58 M 30 82 C 200 60, 420 92, 690 70" fill="none" stroke="#FF7A5C"
         stroke-width="11" stroke-linecap="round" stroke-dasharray="1600" stroke-dashoffset="1600"/></svg>
""", f"""
    tl.fromTo("#hk-title", {{ y: 14, scale: 0.985 }}, {{ y: 0, scale: 1, duration: 0.5, ease: "power3.out" }}, 0);
    tl.fromTo("#hk-pill", {{ x: -12 }}, {{ x: 0, duration: 0.4, ease: "power3.out" }}, 0);
    tl.fromTo("#hk-swash-p", {{ strokeDashoffset: 700 }}, {{ strokeDashoffset: 0, duration: 0.55, ease: "power2.out" }}, 0.15);
    tl.fromTo("#hk-strike-p", {{ strokeDashoffset: 1600 }}, {{ strokeDashoffset: 0, duration: 0.55, ease: "power1.inOut" }}, {rel(0, 3.36)});
    tl.fromTo("#hk-l2", {{ opacity: 1 }}, {{ opacity: 0.5, duration: 0.3 }}, {rel(0, 3.40)});
    tl.fromTo("#hk-swash-p", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.2 }}, {rel(0, 3.36)});
    tl.fromTo("#hk-tag", {{ opacity: 0, scale: 0.6, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.35, ease: "back.out(2.4)" }}, {rel(0, 3.50)});
    tl.to(["#hk-row", "#hk-title", "#hk-strike", "#hk-swash"], {{ opacity: 0, y: -18, duration: 0.25, ease: "power2.in" }}, {SEGS[0][2] - 0.27});
""")

# ================================================================= COMPARE (seg 1)
c_in, c_out = rel(1, STARTS[1] + 0.10 + 3.20), rel(1, 10.40)
compare = scene("compare", SEGS[1][2], """
    #cp-card { position: absolute; left: 120px; top: 340px; width: 768px; height: 330px; padding: 30px 34px; opacity: 0; }
    #cp-title { font-size: 38px; font-weight: 800; letter-spacing: -0.01em; }
    #cp-title b { color: var(--mint); }
    .cp-row { position: absolute; left: 34px; width: 700px; }
    #cp-ra { top: 112px; } #cp-rb { top: 214px; opacity: 0; }
    .cp-lab { font-size: 28px; font-weight: 700; letter-spacing: 0.06em; color: var(--muted); }
    .cp-track { position: relative; margin-top: 10px; width: 700px; height: 30px; border-radius: 999px; background: rgba(255,246,234,0.12); }
    .cp-fill { position: absolute; left: 0; top: 0; height: 30px; border-radius: 999px; width: 700px; transform-origin: 0 50%; }
    #cp-fa { background: linear-gradient(90deg, #4fc9a6, #7FE0C2); }
    #cp-fb { background: linear-gradient(90deg, #ff9a7f, #FF7A5C); }
    .cp-end { position: absolute; right: 0; top: -4px; font-size: 28px; font-weight: 800; }
    #cp-ea { color: var(--mint); opacity: 0; } #cp-eb { color: var(--coral); opacity: 0; }
    #cp-head { position: absolute; left: 120px; top: 340px; padding: 12px 26px; border-radius: 999px; font-size: 32px; font-weight: 800;
               color: var(--ink); background: var(--mint); opacity: 0; }
    .cp-chip { position: absolute; left: 120px; width: 620px; height: 96px; display: flex; align-items: center; gap: 22px; padding: 0 28px;
               font-size: 44px; font-weight: 800; opacity: 0; }
    .cp-chip .mono { font-size: 30px; color: var(--mint); }
    #cp-c1 { top: 410px; } #cp-c2 { top: 520px; }
""", f"""
    <div id="cp-card" class="glass">
      <div id="cp-title">Tempoh pulih <b>tak sama</b></div>
      <div id="cp-ra" class="cp-row"><div class="cp-lab mono">PESAKIT A <span id="cp-ea" class="cp-end">beberapa sesi ✓</span></div>
        <div class="cp-track"><div id="cp-fa" class="cp-fill"></div></div></div>
      <div id="cp-rb" class="cp-row"><div class="cp-lab mono">PESAKIT B <span id="cp-eb" class="cp-end">ambil masa lebih lama</span></div>
        <div class="cp-track"><div id="cp-fb" class="cp-fill"></div></div></div>
    </div>
    <div id="cp-head">Bergantung kepada</div>
    <div id="cp-c1" class="cp-chip glass"><span class="mono">01</span><span>Jenis kecederaan</span></div>
    <div id="cp-c2" class="cp-chip glass"><span class="mono">02</span><span>Tahap kesakitan</span></div>
""", f"""
    tl.fromTo("#cp-card", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {c_in});
    tl.fromTo("#cp-fa", {{ scaleX: 0 }}, {{ scaleX: 0.9, duration: 0.55, ease: "power3.out" }}, {c_in + 0.15});
    tl.fromTo("#cp-ea", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {c_in + 0.6});
    tl.fromTo("#cp-rb", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, {c_in + 0.35});
    tl.fromTo("#cp-fb", {{ scaleX: 0 }}, {{ scaleX: 0.36, duration: 2.4, ease: "steps(6)" }}, {c_in + 0.55});
    tl.fromTo("#cp-eb", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {c_in + 1.2});
    tl.to("#cp-card", {{ opacity: 0, y: -30, duration: 0.35, ease: "power2.in" }}, {rel(1, 10.42)});
    tl.fromTo("#cp-head", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, {rel(1, 10.62)});
    tl.fromTo("#cp-c1", {{ opacity: 0, x: -40, scale: 0.92 }}, {{ opacity: 1, x: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }}, {rel(1, 12.10)});
    tl.fromTo("#cp-c2", {{ opacity: 0, x: -40, scale: 0.92 }}, {{ opacity: 1, x: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }}, {rel(1, 13.70)});
    tl.to(["#cp-head", "#cp-c1", "#cp-c2"], {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {SEGS[1][2] - 0.28});
""")

# ================================================================= BERBEZA (seg 2)
bz_word = rel(2, 17.85)
berbeza = scene("berbeza", SEGS[2][2], """
    #bz-card { position: absolute; left: 120px; top: 334px; width: 768px; height: 238px; padding: 20px 32px; opacity: 0; }
    #bz-title { font-size: 34px; font-weight: 700; color: var(--muted); }
    #bz-svg { position: absolute; left: 32px; top: 70px; overflow: visible; }
    #bz-word { position: absolute; right: 32px; top: 140px; font-size: 68px; font-weight: 900; color: var(--coral); opacity: 0;
               letter-spacing: -0.02em; text-shadow: 0 8px 28px rgba(255,122,92,0.35); }
    .bz-lab { font-family: 'Space Mono', monospace; font-size: 38px; font-weight: 700; }
""", """
    <div id="bz-card" class="glass">
      <div id="bz-title">Proses pemulihan setiap badan</div>
      <svg id="bz-svg" width="700" height="148" viewBox="0 0 700 190" preserveAspectRatio="none">
        <line x1="0" y1="180" x2="700" y2="180" stroke="rgba(255,246,234,0.25)" stroke-width="2"/>
        <path id="bz-p1" d="M0 178 C 80 170, 150 40, 300 22" fill="none" stroke="#7FE0C2" stroke-width="7" stroke-linecap="round" stroke-dasharray="420" stroke-dashoffset="420"/>
        <path id="bz-p2" d="M0 178 C 60 150, 90 120, 140 140 S 230 70, 290 110 S 390 40, 450 52" fill="none" stroke="#FFF6EA" stroke-width="7" stroke-linecap="round" stroke-dasharray="620" stroke-dashoffset="620"/>
        <path id="bz-p3" d="M0 178 C 200 172, 340 150, 470 120 S 610 70, 690 58" fill="none" stroke="#FF7A5C" stroke-width="7" stroke-linecap="round" stroke-dasharray="760" stroke-dashoffset="760"/>
        <text id="bz-a" class="bz-lab" x="312" y="26" fill="#7FE0C2" opacity="0">A</text>
        <text id="bz-b" class="bz-lab" x="462" y="56" fill="#FFF6EA" opacity="0">B</text>
        <text id="bz-c" class="bz-lab" x="660" y="44" fill="#FF7A5C" opacity="0">C</text>
      </svg>
      <div id="bz-word">BERBEZA</div>
    </div>
""", f"""
    tl.fromTo("#bz-card", {{ opacity: 0, y: 36 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.05);
    tl.fromTo("#bz-p1", {{ strokeDashoffset: 420 }}, {{ strokeDashoffset: 0, duration: 0.9, ease: "power2.out" }}, 0.3);
    tl.fromTo("#bz-p2", {{ strokeDashoffset: 620 }}, {{ strokeDashoffset: 0, duration: 1.6, ease: "sine.inOut" }}, 0.35);
    tl.fromTo("#bz-p3", {{ strokeDashoffset: 760 }}, {{ strokeDashoffset: 0, duration: 2.2, ease: "power1.in" }}, 0.4);
    tl.fromTo("#bz-a", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.2);
    tl.fromTo("#bz-b", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 1.95);
    tl.fromTo("#bz-c", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 2.6);
    tl.fromTo("#bz-word", {{ opacity: 0, scale: 1.45 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power4.out" }}, {bz_word});
    tl.to("#bz-card", {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {SEGS[2][2] - 0.27});
""")

# ================================================================= FOKUS (seg 3) wide shot, head at y 1095..1214
fk_slash, fk_card, fk_betul = rel(3, 20.69), rel(3, 21.05), rel(3, 22.65)
digits = "".join(f'<div class="fk-d">{n}</div>' for n in range(1, 13))
fokus = scene("fokus", SEGS[3][2], f"""
    #fk-no {{ position: absolute; left: 120px; top: 340px; padding: 12px 26px; border-radius: 999px; background: var(--coral); color: #fff;
              font-size: 32px; font-weight: 800; opacity: 0; }}
    #fk-box {{ position: absolute; left: 120px; top: 418px; width: 768px; height: 220px; display: flex; align-items: center; gap: 34px;
               padding: 0 40px; opacity: 0; }}
    #fk-win {{ position: relative; width: 190px; height: 150px; overflow: hidden; border-radius: 24px; background: rgba(255,246,234,0.08); }}
    #fk-reel {{ position: absolute; left: 0; top: 0; width: 190px; }}
    .fk-d {{ height: 150px; line-height: 150px; text-align: center; font-family: 'Space Mono', monospace; font-size: 112px; font-weight: 700;
             color: var(--cream); }}
    #fk-txt {{ font-size: 44px; font-weight: 800; line-height: 1.08; }}
    #fk-txt small {{ display: block; font-family: 'Space Mono', monospace; font-size: 28px; color: var(--muted); letter-spacing: 0.08em; margin-bottom: 8px; }}
    #fk-slash {{ position: absolute; left: 110px; top: 412px; overflow: visible; }}
    #fk-good {{ position: absolute; left: 120px; top: 668px; width: 768px; height: 200px; padding: 28px 36px; display: flex; gap: 28px;
                align-items: center; opacity: 0; }}
    #fk-check {{ flex: none; width: 96px; height: 96px; border-radius: 50%; background: var(--mint); display: flex; align-items: center;
                 justify-content: center; }}
    #fk-goodtxt {{ font-size: 52px; font-weight: 800; line-height: 1.05; position: relative; }}
    #fk-goodtxt small {{ display: block; font-family: 'Space Mono', monospace; font-size: 28px; color: var(--mint); letter-spacing: 0.1em; }}
    #fk-betul {{ color: var(--mint); position: relative; }}
    #fk-under {{ position: absolute; left: 318px; top: 152px; overflow: visible; }}
""", f"""
    <div id="fk-no">✕ Jangan fokus</div>
    <div id="fk-box" class="glass">
      <div id="fk-win"><div id="fk-reel" data-layout-ignore>{digits}</div></div>
      <div id="fk-txt"><small>SESI KE-?</small>Berapa kali<br>kena datang</div>
    </div>
    <svg id="fk-slash" width="790" height="232" viewBox="0 0 790 232"><path id="fk-slash-p" d="M14 216 L 776 16" stroke="#FF7A5C"
         stroke-width="14" stroke-linecap="round" stroke-dasharray="820" stroke-dashoffset="820"/></svg>
    <div id="fk-good" class="glass">
      <div id="fk-check"><svg width="56" height="56" viewBox="0 0 56 56"><path d="M10 29 L 23 42 L 46 15" fill="none" stroke="#0F2A28"
           stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div id="fk-goodtxt"><small>FOKUS</small>Cara pemulihan<br>yang <span id="fk-betul">betul</span></div>
      <svg id="fk-under" width="190" height="30" viewBox="0 0 190 30"><path id="fk-under-p" d="M4 18 C 60 6, 130 6, 186 16" fill="none"
           stroke="#7FE0C2" stroke-width="8" stroke-linecap="round" stroke-dasharray="210" stroke-dashoffset="210"/></svg>
    </div>
""", f"""
    tl.fromTo("#fk-no", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {rel(3, 19.05)});
    tl.fromTo("#fk-box", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, {rel(3, 19.12)});
    tl.fromTo("#fk-reel", {{ y: 0 }}, {{ y: -1650, duration: {round(fk_slash - rel(3, 19.2), 2)}, ease: "steps(11)" }}, {rel(3, 19.2)});
    tl.fromTo("#fk-slash-p", {{ strokeDashoffset: 820 }}, {{ strokeDashoffset: 0, duration: 0.22, ease: "power2.out" }}, {fk_slash});
    tl.to(["#fk-box", "#fk-no"], {{ opacity: 0.38, duration: 0.25 }}, {fk_slash + 0.1});
    tl.fromTo("#fk-good", {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.5)" }}, {fk_card});
    tl.fromTo("#fk-check", {{ scale: 0.4 }}, {{ scale: 1, duration: 0.35, ease: "back.out(2.6)" }}, {fk_card + 0.1});
    tl.fromTo("#fk-under-p", {{ strokeDashoffset: 210 }}, {{ strokeDashoffset: 0, duration: 0.35, ease: "power2.out" }}, {fk_betul});
    tl.fromTo("#fk-betul", {{ scale: 1 }}, {{ scale: 1.12, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }}, {fk_betul});
    tl.to(["#fk-box", "#fk-no", "#fk-slash", "#fk-good"], {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {SEGS[3][2] - 0.27});
""")

# ================================================================= KOMEN (seg 4) head top y 727
km_in, km_send = rel(4, 25.02), rel(4, 26.92)
phr = [("Sakit lutut…", km_in + 0.12, 0.45), ("Sakit bahu…", km_in + 0.82, 0.4), ("Sakit pinggang…", km_in + 1.42, 0.5)]
km_spans = "".join(f'<span id="km-t{i}" class="km-t">{p}</span>' for i, (p, _, _) in enumerate(phr))
km_js = []
for i, (p, t0, d) in enumerate(phr):
    km_js.append(f'tl.fromTo("#km-t{i}", {{ clipPath: "inset(0 100% 0 0)", opacity: 1 }}, {{ clipPath: "inset(0 0% 0 0)", duration: {d}, ease: "steps({len(p)})" }}, {round(t0, 3)});')
    if i < len(phr) - 1:
        km_js.append(f'tl.to("#km-t{i}", {{ opacity: 0, duration: 0.08 }}, {round(phr[i + 1][1] - 0.1, 3)});')
komen = scene("komen", SEGS[4][2], """
    #km-card { position: absolute; left: 120px; top: 340px; width: 768px; height: 230px; padding: 26px 30px; opacity: 0; }
    #km-head { display: flex; align-items: center; gap: 16px; font-size: 34px; font-weight: 800; }
    #km-input { position: absolute; left: 30px; top: 104px; width: 610px; height: 92px; border-radius: 22px; background: var(--cream);
                color: var(--ink); font-size: 38px; font-weight: 700; padding: 0 26px; }
    .km-t { position: absolute; left: 26px; top: 22px; white-space: nowrap; clip-path: inset(0 100% 0 0); }
    #km-caret { position: absolute; left: 26px; top: 24px; width: 4px; height: 44px; background: var(--coral); opacity: 0; }
    #km-send { position: absolute; left: 656px; top: 104px; width: 82px; height: 92px; border-radius: 22px; background: var(--mint);
               display: flex; align-items: center; justify-content: center; }
    #km-reply { position: absolute; left: 120px; top: 592px; width: 700px; height: 112px; padding: 0 26px; display: flex; align-items: center;
                gap: 20px; font-size: 34px; font-weight: 800; opacity: 0; }
    #km-reply img { width: 74px; height: 70px; border-radius: 18px; }
    #km-reply b { color: var(--mint); }
""", f"""
    <div id="km-card" class="glass">
      <div id="km-head"><svg width="44" height="40" viewBox="0 0 44 40"><path d="M6 4 H38 A4 4 0 0 1 42 8 V26 A4 4 0 0 1 38 30 H18 L8 38 V30 H6
           A4 4 0 0 1 2 26 V8 A4 4 0 0 1 6 4 Z" fill="none" stroke="#7FE0C2" stroke-width="3.5" stroke-linejoin="round"/></svg>
        Komen sakit anda di bawah</div>
      <div id="km-input">{km_spans}<div id="km-caret"></div></div>
      <div id="km-send"><svg width="40" height="40" viewBox="0 0 40 40"><path d="M5 20 L 35 6 L 26 35 L 19 23 Z" fill="#0F2A28"/></svg></div>
    </div>
    <div id="km-reply" class="glass"><img src="assets/logo_urban.png" alt=""><span>Kami <b>bantu anda</b> dapatkan rawatan ✓</span></div>
""", f"""
    tl.fromTo("#km-card", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {km_in - 0.1});
    tl.fromTo("#km-caret", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.05 }}, {km_in + 0.05});
    {chr(10).join('    ' + j for j in km_js).strip()}
    tl.to("#km-caret", {{ opacity: 0, duration: 0.05 }}, {round(phr[-1][1] + phr[-1][2] + 0.05, 3)});
    tl.fromTo("#km-send", {{ scale: 1 }}, {{ scale: 0.86, duration: 0.1, yoyo: true, repeat: 1, ease: "power2.inOut" }}, {km_send - 0.05});
    tl.fromTo("#km-reply", {{ opacity: 0, y: 26, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.7)" }}, {km_send + 0.2});
    tl.to(["#km-card", "#km-reply"], {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {SEGS[4][2] - 0.27});
""")

# ================================================================= BIO (seg 5) head top y 787
b_tap1, b_tap2, b_tips = rel(5, 30.30), rel(5, 31.25), rel(5, 32.32)
bio = scene("bio", SEGS[5][2], """
    #bi-card { position: absolute; left: 120px; top: 340px; width: 768px; height: 270px; padding: 26px 30px; opacity: 0; }
    #bi-top { display: flex; align-items: center; gap: 22px; }
    #bi-top img { width: 104px; height: 99px; border-radius: 26px; }
    #bi-name { font-size: 36px; font-weight: 800; line-height: 1.1; }
    #bi-name small { display: block; font-size: 28px; font-weight: 600; color: var(--muted); margin-top: 4px; }
    .bi-btn { position: absolute; top: 160px; height: 84px; border-radius: 20px; display: flex; align-items: center; justify-content: center;
              gap: 12px; font-size: 32px; font-weight: 800; }
    #bi-book { left: 30px; width: 420px; background: var(--mint); color: var(--ink); }
    #bi-follow { left: 470px; width: 268px; border: 3px solid var(--cream); color: var(--cream); }
    #bi-following { left: 470px; width: 268px; background: var(--coral); color: #fff; opacity: 0; }
    #bi-ripple { position: absolute; width: 90px; height: 90px; border-radius: 50%; border: 6px solid #fff; opacity: 0; }
    #bi-finger { position: absolute; left: 330px; top: 662px; width: 74px; height: 74px; border-radius: 50%; background: rgba(255,255,255,0.92);
                 box-shadow: 0 8px 24px rgba(0,0,0,0.35); opacity: 0; }
    #bi-link { position: absolute; left: 120px; top: 632px; padding: 12px 24px; border-radius: 999px; background: var(--cream); color: var(--ink);
               font-size: 30px; font-weight: 800; opacity: 0; }
    #bi-tips { position: absolute; left: 400px; top: 632px; padding: 12px 24px; border-radius: 999px; font-size: 30px; font-weight: 800;
               color: var(--mint); opacity: 0; }
""", """
    <div id="bi-card" class="glass">
      <div id="bi-top"><img src="assets/logo_urban.png" alt=""><div id="bi-name">Urban Sports &amp; Rehab Centre<small>Fisioterapi · Taman Mount Austin, JB</small></div></div>
      <div id="bi-book" class="bi-btn"><svg width="34" height="34" viewBox="0 0 34 34"><rect x="3" y="6" width="28" height="25" rx="5" fill="none"
           stroke="#0F2A28" stroke-width="3.5"/><path d="M3 14 H31 M11 2 V9 M23 2 V9" stroke="#0F2A28" stroke-width="3.5" stroke-linecap="round"/></svg>Book appointment</div>
      <div id="bi-follow" class="bi-btn">+ Follow</div>
      <div id="bi-following" class="bi-btn">✓ Following</div>
    </div>
    <div id="bi-ripple"></div>
    <div id="bi-finger"></div>
    <div id="bi-link">↑ Link di bio</div>
    <div id="bi-tips" class="glass">+ Lagi banyak tips</div>
""", f"""
    tl.fromTo("#bi-card", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.15);
    tl.fromTo("#bi-finger", {{ opacity: 0, x: 120, y: 60 }}, {{ opacity: 1, x: 0, y: -110, duration: 0.45, ease: "power3.out" }}, {b_tap1 - 0.5});
    tl.fromTo("#bi-book", {{ scale: 1 }}, {{ scale: 0.94, duration: 0.09, yoyo: true, repeat: 1 }}, {b_tap1});
    tl.fromTo("#bi-ripple", {{ opacity: 0.9, scale: 0.3, x: 322, y: 502 }}, {{ opacity: 0, scale: 2.2, x: 322, y: 502, duration: 0.5, ease: "power2.out" }}, {b_tap1});
    tl.fromTo("#bi-link", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, {b_tap1 + 0.12});
    tl.to("#bi-finger", {{ x: 330, y: -110, duration: 0.45, ease: "power3.inOut" }}, {b_tap2 - 0.5});
    tl.fromTo("#bi-follow", {{ scale: 1 }}, {{ scale: 0.94, duration: 0.09, yoyo: true, repeat: 1 }}, {b_tap2});
    tl.fromTo("#bi-ripple", {{ opacity: 0.9, scale: 0.3, x: 652, y: 502 }}, {{ opacity: 0, scale: 2.2, x: 652, y: 502, duration: 0.5, ease: "power2.out", immediateRender: false }}, {b_tap2});
    tl.to("#bi-follow", {{ opacity: 0, duration: 0.08 }}, {b_tap2 + 0.04});
    tl.fromTo("#bi-following", {{ opacity: 0, scale: 0.85 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.4)" }}, {b_tap2 + 0.06});
    tl.to("#bi-finger", {{ opacity: 0, duration: 0.2 }}, {b_tap2 + 0.35});
    tl.fromTo("#bi-tips", {{ opacity: 0, x: -16 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {b_tips});
    tl.to(["#bi-card", "#bi-link", "#bi-tips"], {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {SEGS[5][2] - 0.27});
""")

# ================================================================= END CARD
endcard = scene("endcard", END, """
    #ec-bg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: var(--cream); }
    #ec-glow { position: absolute; left: 110px; top: 300px; width: 680px; height: 680px; border-radius: 50%;
               background: radial-gradient(circle, rgba(127,224,194,0.45), rgba(127,224,194,0) 70%); }
    #ec-logo { position: absolute; left: 290px; top: 380px; width: 320px; height: 304px; }
    .ec-t { position: absolute; left: 120px; width: 660px; text-align: center; }
    #ec-name { top: 712px; color: var(--ink); font-size: 50px; font-weight: 900; letter-spacing: -0.01em; line-height: 1.05; }
    #ec-sub { top: 832px; color: #2f6b63; font-size: 32px; font-weight: 600; }
    #ec-wa { position: absolute; left: 150px; top: 900px; width: 600px; height: 96px; border-radius: 999px; background: var(--ink); color: var(--cream);
             display: flex; align-items: center; justify-content: center; gap: 16px; font-size: 40px; font-weight: 800; }
    #ec-wa b { color: var(--mint); }
    #ec-loc { top: 1030px; color: #2f6b63; font-size: 30px; font-weight: 600; }
""", """
    <div id="ec-bg"></div>
    <div id="ec-glow"></div>
    <img id="ec-logo" src="assets/logo_urban.png" alt="">
    <div id="ec-name" class="ec-t">Urban Sports &amp; Rehab Centre</div>
    <div id="ec-sub" class="ec-t">Fisioterapi &amp; rehabilitasi sukan</div>
    <div id="ec-wa"><b>WhatsApp</b> 017-800 8083</div>
    <div id="ec-loc" class="ec-t">Taman Mount Austin, Johor Bahru</div>
""", """
    tl.fromTo("#ec-bg", { yPercent: 100 }, { yPercent: 0, duration: 0.45, ease: "power4.out" }, 0);
    tl.fromTo("#ec-glow", { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.8, ease: "power2.out" }, 0.25);
    tl.fromTo("#ec-logo", { opacity: 0, scale: 0.8, y: 30 }, { opacity: 1, scale: 1, y: 0, duration: 0.5, ease: "back.out(1.8)" }, 0.35);
    tl.fromTo("#ec-name", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 0.6);
    tl.fromTo("#ec-sub", { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 0.75);
    tl.fromTo("#ec-wa", { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, 0.95);
    tl.fromTo("#ec-loc", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 1.15);
    tl.to("#ec-wa", { scale: 1.04, duration: 0.35, yoyo: true, repeat: 3, ease: "sine.inOut" }, 1.5);
""")

# ================================================================= CAPTIONS
cap_html, cap_js = [], []
for k, g in enumerate(groups):
    y = CAP_Y[g["seg"]]
    spans = " ".join(f'<span id="cw{k}_{j}" class="cw">{w["w"]}</span>' for j, w in enumerate(g["words"]))
    cap_html.append(f'    <div id="cg{k}" class="cg" style="top: {y - 46}px;"><span class="cb">{spans}</span></div>')
    cap_js.append(f'tl.fromTo("#cg{k}", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.12, ease: "power2.out" }}, {g["start"]});')
    for j, w in enumerate(g["words"]):
        cap_js.append(f'tl.fromTo("#cw{k}_{j}", {{ color: "rgba(255,246,234,0.62)", scale: 1 }}, {{ color: "#7FE0C2", scale: 1.08, duration: 0.08 }}, {w["s"]});')
        cap_js.append(f'tl.to("#cw{k}_{j}", {{ color: "#FFF6EA", scale: 1, duration: 0.12 }}, {max(w["e"], w["s"] + 0.12)});')
    cap_js.append(f'tl.to("#cg{k}", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {round(g["end"] - 0.1, 3)});')
    cap_js.append(f'tl.set("#cg{k}", {{ opacity: 0, visibility: "hidden" }}, {g["end"]});')
captions = scene("captions", BODY, f"""
    .cg {{ position: absolute; left: {CAP_X0}px; width: {CAP_W}px; text-align: center; opacity: 0; line-height: 1.12; overflow: visible; }}
    .cb {{ background: rgba(8, 30, 28, 0.46); border-radius: 20px; padding: 4px 10px; -webkit-box-decoration-break: clone; box-decoration-break: clone; }}
    .cw {{ display: inline-block; margin: 0 0.11em; font-size: 62px; font-weight: 800; color: rgba(255,246,234,0.62); letter-spacing: -0.01em;
           text-shadow: 0 3px 14px rgba(0,0,0,0.75), 0 0 2px rgba(0,0,0,0.9); }}
""", "\n".join(cap_html), "\n".join("    " + j for j in cap_js))

for name, txt in [("hook", hook), ("compare", compare), ("berbeza", berbeza), ("fokus", fokus), ("komen", komen), ("bio", bio),
                  ("endcard", endcard), ("captions", captions)]:
    write(os.path.join(PROJ, "compositions", f"{name}.html"), txt)

# ================================================================= SFX plan (picture time -> start so the peak lands 1 frame after)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [
    ("hf_impact-bass-1", 0.02, 0.30, None), ("scribble", 3.36, 0.55, 1.0), ("pop", 3.50, 0.45, None),
    ("whoosh2", 4.32, 0.40, None), ("whoosh1", BROLL[2], 0.32, None), ("whoosh2", BROLL[2] + BROLL[3], 0.32, None),
    ("swipe", BROLL[2] + BROLL[3] + 0.04, 0.42, None), ("tick", 8.45, 0.35, None), ("tick", 9.05, 0.35, None), ("tick", 9.65, 0.35, None),
    ("pop", 10.62, 0.35, None), ("pop", 12.10, 0.45, None), ("pop", 13.70, 0.45, None),
    ("whoosh1", 15.22, 0.38, None), ("hf_sparkle", 17.85, 0.32, None),
    ("whoosh2", 18.37, 0.38, None), ("tick", 19.20, 0.28, None), ("tick", 19.46, 0.28, None), ("tick", 19.72, 0.28, None),
    ("tick", 19.98, 0.28, None), ("tick", 20.24, 0.28, None), ("tick", 20.50, 0.28, None),
    ("hf_impact-bass-1", 20.69, 0.28, None), ("swipe", 21.05, 0.42, None), ("success", 22.65, 0.38, None),
    ("whoosh1", 23.17, 0.34, None), ("swipe", 24.92, 0.40, None), ("typing", 25.14, 0.32, 1.85), ("send", 26.87, 0.45, None),
    ("pop", 27.12, 0.40, None), ("whoosh2", 29.12, 0.38, None), ("swipe", 29.27, 0.38, None), ("click", 30.30, 0.50, None),
    ("pop", 30.42, 0.32, None), ("click", 31.25, 0.50, None), ("success", 31.31, 0.32, None), ("pop", 32.32, 0.32, None),
    ("whoosh1", BODY, 0.45, None), ("hf_sparkle", BODY + 0.40, 0.30, None),
]
sfx_tags, lanes_end = [], []
for n, (f, t_pic, vol, cut) in enumerate(CUES):
    peak = 0.0 if f == "typing" else info[f]["peak"]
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

# ================================================================= ROOT
vids, wraps, punch = [], [], []
for i, (clip, m0, d) in enumerate(SEGS):
    fx, fy = FACE[i]
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {fx}px {fy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{clip}.mp4" data-start="{STARTS[i]}" data-duration="{d}" data-media-start="{m0}"
               data-track-index="0" data-has-audio="true" data-audio-group="voice" playsinline></video>
      </div>''')
    punch.append(f'tl.fromTo("#w{i}", {{ scale: 1.045 }}, {{ scale: 1, duration: 0.4, ease: "power3.out" }}, {STARTS[i]});')
PUNCH_AT = [(0, 3.36, 1.07), (1, 12.10, 1.06), (2, 17.85, 1.08), (4, 25.05, 1.06), (5, 31.06, 1.06)]
for i, t_, s in PUNCH_AT:
    punch.append(f'tl.to("#w{i}", {{ scale: {s}, duration: 0.22, ease: "power3.out" }}, {t_});')
punch.append(f'tl.to("#w3", {{ scale: 1.1, duration: {round(SEGS[3][2] - 0.45, 2)}, ease: "none" }}, {STARTS[3] + 0.42});')
bclip, bm0, bstart, bdur = BROLL
vids.append(f'''      <div id="wb" class="vw" style="transform-origin: 560px 560px; z-index: 2;">
        <video id="vb" class="clip" src="assets/footage/{bclip}.mp4" data-start="{round(bstart, 3)}" data-duration="{bdur}" data-media-start="{bm0}"
               data-track-index="1" muted playsinline></video>
      </div>''')
punch.append(f'tl.fromTo("#wb", {{ scale: 1.0 }}, {{ scale: 1.08, duration: {bdur}, ease: "none" }}, {round(bstart, 3)});')
# the top shade only backs the logo / cards: off while the B-roll (its head sits high in frame) is up
punch.append(f'tl.to("#shade", {{ opacity: 0, duration: 0.15 }}, {round(bstart, 3)});')
punch.append(f'tl.to("#shade", {{ opacity: 1, duration: 0.15 }}, {round(bstart + bdur, 3)});')

# music: full groove from the downbeat at 7.525 s; voice on top almost the whole time
mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.13}, {"t": round(BODY - 0.1, 2), "v": 0.13}, {"t": round(BODY + 0.4, 2), "v": 0.55},
    {"t": round(TOTAL - 1.2, 2), "v": 0.55}, {"t": round(TOTAL - 0.05, 2), "v": 0.0}]}]}
hosts = []
for name, st, du in [("hook", STARTS[0], SEGS[0][2]), ("compare", STARTS[1], SEGS[1][2]), ("berbeza", STARTS[2], SEGS[2][2]),
                     ("fokus", STARTS[3], SEGS[3][2]), ("komen", STARTS[4], SEGS[4][2]), ("bio", STARTS[5], SEGS[5][2]), ("endcard", BODY, END)]:
    z = 6 if name == "endcard" else 4
    hosts.append(f'      <div id="{name}" data-composition-id="{name}" data-composition-src="compositions/{name}.html" data-start="{st}" '
                 f'data-duration="{du}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>')

OVER = "" if CLEAN else f"""      <div id="shade"></div>
      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{BODY}"
           data-track-index="5" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index: 5;"></div>
      <audio id="music" class="clip" src="assets/music/inspiring_progress.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="7.525"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0b1d1c; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #shade {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 3; pointer-events: none;
                background: linear-gradient(180deg, rgba(5,20,19,0.7) 0%, rgba(5,20,19,0.58) 20%, rgba(5,20,19,0.34) 27%, rgba(5,20,19,0.0) 31%); }}
      #logo {{ position: absolute; left: 120px; top: 232px; width: 96px; height: 91px; z-index: 5; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 9; font: 700 44px Outfit, sans-serif; color: rgba(255,255,255,0.45); letter-spacing: 0.2em; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{chr(10).join(vids)}
{OVER}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join('      ' + p for p in punch)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
write(os.path.join(PROJ, "index_clean.html" if CLEAN else "index.html"), index)
json.dump({"segments": [{"clip": c, "media_start": m, "duration": d, "start": s} for (c, m, d), s in zip(SEGS, STARTS)],
           "broll": BROLL, "total": TOTAL, "groups": groups}, open(os.path.join(PROJ, "edit.json"), "w"), indent=1, ensure_ascii=False)
print("wrote project:", TOTAL, "s,", len(groups), "caption groups,", len(CUES), "sfx on", len(lanes_end), "lanes")

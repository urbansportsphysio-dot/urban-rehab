"""HyperFrames project generator: patient testimonial "Dulu susah nak tidur & duduk, sekarang dah selesa" (Malay, < 60 s).

Look ("warm review", different from earlier videos): plum #2A1631 cards with rose/peach gradient accents, Playfair Display
italic for the patient's own words, Montserrat for UI, gold stars, rounded "app" pills, line-icons drawn in SVG.
Single static camera: jump cuts are hidden by alternating zoom levels on the face; B-roll over "22 sesi ... selesa".

usage: python build.py <hyperframes_project_dir> edl.json assembled_words.json [--preview] [--clean]
"""
import json, os, sys

PROJ, EDL, WORDS = sys.argv[1:4]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
edl = json.load(open(EDL))
SEGS = [(s["in"], round(s["out"] - s["in"], 3)) for s in edl]
STARTS, t = [], 0.0
for _, d in SEGS:
    STARTS.append(round(t, 3)); t += d
BODY = round(t, 3)
END = 3.6
TOTAL = round(BODY + END, 3)
FACE = (520, 900)                      # face centre in the 1080x1920 proxy (static camera); head box 430-615 x 795-1023
ZOOM = [1.22, 1.38, 1.22, 1.30, 1.16, 1.0, 1.0, 1.32, 1.20, 1.36, 1.18, 1.30, 1.22, 1.34, 1.20, 1.28, 1.16]
BROLL_SEGS = (5, 6)                    # "Saya ambil 22 sesi" + "... Disember saya dah merasa selesa" over WA0041 (exercise, back view)
CAP_BOTTOM = 1236                      # captions grow upward from here (head bottom at 1.38x zoom: ~1070)
CARD_TOP, CARD_BOTTOM = 300, 740       # card band above the head (head top at 1.38x: ~755)


# ------------------------------------------------------------------ captions from the assembled-voice alignment
FIX = {"U.": "Urban.", "setika": "sila", "terapi": "terapis", "mengagalkan": "menggagalkan", "Mas": "Maswati."}  # name confirmed by client
DROP = {"Disini", "Then", "Mati."}
words = []
for w in json.load(open(WORDS)):
    if w["w"] in DROP:
        continue
    words.append(dict(w, w=FIX.get(w["w"], w["w"])))
for k in range(len(words) - 1):  # whisper ends are loose: clamp each word to the next start
    words[k]["e"] = min(words[k]["e"], words[k + 1]["s"])
groups, cur = [], []
for k, w in enumerate(words):
    cur.append(w)
    nxt = words[k + 1] if k + 1 < len(words) else None
    if len(cur) >= 4 or w["w"][-1] in ".,?!" or not nxt or nxt["s"] - w["e"] >= 0.2:
        groups.append(cur); cur = []
G = []
for k, g in enumerate(groups):
    st = round(max(0.0, g[0]["s"] - 0.05), 3)
    nxt = groups[k + 1][0]["s"] - 0.05 if k + 1 < len(groups) else BODY
    en = round(min(nxt, max(g[-1]["e"] + 0.25, st + 0.6), BODY), 3)
    G.append({"start": st, "end": en, "words": g})


def wt(text, n=0):
    """time of the n-th occurrence of a caption word (punctuation ignored)"""
    hits = [w["s"] for w in words if w["w"].strip(".,?!").lower() == text.lower()]
    return hits[n]


# ------------------------------------------------------------------ look
ROOT_CSS = "--plum: #2A1631; --plum2: #3B2045; --rose: #F2637E; --peach: #FFB38A; --cream: #FFF4EC; --gold: #FFC857; --muted: rgba(255,244,236,0.72);"
CARD = ("background: linear-gradient(160deg, rgba(59,32,69,0.94), rgba(42,22,49,0.94)); border-radius: 34px; "
        "border: 2px solid rgba(255,179,138,0.45); box-shadow: 0 24px 60px rgba(20,8,24,0.45);")
GRAD = "linear-gradient(90deg, #F2637E, #FFB38A)"


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'Montserrat', sans-serif; color: var(--cream); }}
    .card {{ {CARD} }}
    .serif {{ font-family: 'Playfair Display', serif; font-style: italic; }}
    .pill {{ display: inline-flex; align-items: center; gap: 12px; padding: 10px 22px; border-radius: 999px; font-weight: 800; }}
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


ICON = {  # 56px line icons
    "tidur": '<path d="M6 40 V18 M6 32 H50 V40 M6 26 H22 a6 6 0 0 1 6 6" fill="none" stroke="#FFF4EC" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="16" cy="22" r="4" fill="#FFF4EC"/>',
    "duduk": '<path d="M16 6 V30 H40 V48 M16 30 V48 M40 30 H16" fill="none" stroke="#FFF4EC" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
    "aktiviti": '<circle cx="30" cy="9" r="5" fill="#FFF4EC"/><path d="M28 18 L 22 32 L 30 38 L 26 50 M28 18 L 38 28 L 46 26 M22 32 L 12 34" fill="none" stroke="#FFF4EC" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
}


def icon(name):
    return f'<svg width="56" height="56" viewBox="0 0 56 56">{ICON[name]}</svg>'


# ================================================================== SEBELUM (hook): pain state, 0 .. seg 3 start
s_end = STARTS[3]
t_tidur, t_duduk, t_akt = wt("tidur"), wt("duduk"), wt("aktiviti")
rows = "".join(f'''<div id="sb-{k}" class="sb-row"><div class="sb-ico">{icon(k)}</div><span>{lab}</span>
        <div id="sb-{k}-x" class="sb-x"><svg width="34" height="34" viewBox="0 0 34 34"><path d="M7 7 L27 27 M27 7 L7 27" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg></div></div>'''
               for k, lab in (("tidur", "Susah tidur"), ("duduk", "Susah duduk"), ("aktiviti", "Semua aktiviti terganggu")))
sebelum = scene("sebelum", s_end, """
    #sb-q { position: absolute; left: 120px; top: 312px; width: 740px; font-size: 62px; line-height: 1.08; text-shadow: 0 4px 18px rgba(20,8,24,0.9), 0 0 3px rgba(20,8,24,0.9); }
    #sb-q .mark { color: var(--rose); font-size: 120px; line-height: 0.6; vertical-align: -0.38em; margin-right: 6px; }
    #sb-q b { font-style: italic; color: #FF8FA3; }
    #sb-card { position: absolute; left: 120px; top: 470px; width: 660px; padding: 22px 26px; }
    #sb-lab { font-size: 28px; font-weight: 800; letter-spacing: 0.16em; color: var(--peach); margin-bottom: 8px; }
    .sb-row { position: relative; display: flex; align-items: center; gap: 18px; height: 70px; font-size: 34px; font-weight: 700; opacity: 0; }
    .sb-ico { width: 56px; height: 56px; }
    .sb-x { position: absolute; right: 0; top: 13px; width: 44px; height: 44px; border-radius: 50%; background: var(--rose); display: flex;
            align-items: center; justify-content: center; }
""", f"""
    <div id="sb-q" class="serif"><span class="mark" data-layout-ignore>“</span>Saya datang dalam keadaan <b>amat sakit</b></div>
    <div id="sb-card" class="card"><div id="sb-lab">SEBELUM RAWATAN</div>{rows}</div>
""", f"""
    tl.fromTo("#sb-q", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, 0.05);
    tl.fromTo("#sb-card", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {round(t_tidur - 0.6, 2)});
    tl.fromTo("#sb-tidur", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {t_tidur});
    tl.fromTo("#sb-duduk", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {t_duduk});
    tl.fromTo("#sb-aktiviti", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {t_akt});
    tl.to("#sb-q", {{ opacity: 0, y: -16, duration: 0.3 }}, {round(t_tidur - 0.7, 2)});
    tl.to(["#sb-card"], {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {round(s_end - 0.27, 2)});
""")

# ================================================================== PERJALANAN (intro, segs 3-4): name card + timeline Okt -> Dis
p0, p1 = STARTS[3], STARTS[5]
t_urban, t_okt = round(wt("Urban") - p0, 2), round(wt("Oktober") - p0, 2)
perjalanan = scene("perjalanan", round(p1 - p0, 3), """
    #pj-card { position: absolute; left: 120px; top: 300px; width: 700px; padding: 26px 30px; }
    #pj-stars { display: flex; gap: 8px; }
    #pj-role { margin-top: 10px; font-size: 40px; font-weight: 800; line-height: 1.1; }
    #pj-role span { background: linear-gradient(90deg, #F2637E, #FFB38A); -webkit-background-clip: text; background-clip: text; color: transparent; }
    #pj-sub { margin-top: 6px; font-size: 28px; font-weight: 600; color: var(--muted); }
    #pj-line { position: absolute; left: 150px; top: 610px; width: 640px; height: 90px; }
    #pj-track { position: absolute; left: 0; top: 40px; width: 640px; height: 8px; border-radius: 4px; background: rgba(255,244,236,0.25); }
    #pj-fill { position: absolute; left: 0; top: 40px; width: 640px; height: 8px; border-radius: 4px; background: linear-gradient(90deg, #F2637E, #FFB38A); transform-origin: 0 50%; }
    .pj-dot { position: absolute; top: 28px; width: 32px; height: 32px; border-radius: 50%; border: 4px solid var(--cream); background: var(--plum); }
    .pj-lab { position: absolute; top: -8px; font-size: 28px; font-weight: 800; }
    #pj-d1 { left: -16px; background: var(--rose); } #pj-l1 { left: -26px; }
    #pj-d2 { left: 624px; } #pj-l2 { left: 584px; }
    #pj-now { position: absolute; left: 0; top: 62px; font-size: 28px; font-weight: 700; color: var(--peach); opacity: 0; }
""", f"""
    <div id="pj-card" class="card">
      <div id="pj-stars">{''.join(f'<svg class="pj-star" width="40" height="40" viewBox="0 0 40 40"><path d="M20 3 L25 15 L38 15.5 L28 24 L31.5 37 L20 29.5 L8.5 37 L12 24 L2 15.5 L15 15 Z" fill="#FFC857"/></svg>' for _ in range(5))}</div>
      <div id="pj-role">Pesakit <span>Urban Sports</span></div>
      <div id="pj-sub">Testimoni sebenar · sakit belakang</div>
    </div>
    <div id="pj-line"><div id="pj-track"></div><div id="pj-fill"></div>
      <div id="pj-d1" class="pj-dot"></div><div id="pj-l1" class="pj-lab">OKT</div>
      <div id="pj-d2" class="pj-dot"></div><div id="pj-l2" class="pj-lab">DIS</div>
      <div id="pj-now">Mula rawatan</div></div>
""", f"""
    tl.fromTo("#pj-card", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 0.1);
    tl.fromTo(".pj-star", {{ scale: 0, rotation: -40 }}, {{ scale: 1, rotation: 0, duration: 0.3, ease: "back.out(3)", stagger: 0.08 }}, 0.35);
    tl.fromTo("#pj-role span", {{ opacity: 0.3 }}, {{ opacity: 1, duration: 0.3 }}, {t_urban});
    tl.fromTo("#pj-line", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, {round(t_okt - 1.2, 2)});
    tl.fromTo("#pj-fill", {{ scaleX: 0 }}, {{ scaleX: 0.06, duration: 0.3 }}, {round(t_okt - 0.9, 2)});
    tl.fromTo("#pj-now", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {t_okt});
    tl.fromTo("#pj-d1", {{ scale: 1 }}, {{ scale: 1.3, duration: 0.15, yoyo: true, repeat: 1 }}, {t_okt});
    tl.to(["#pj-card", "#pj-line"], {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {round(p1 - p0 - 0.27, 2)});
""")

# ================================================================== SESI (B-roll, segs 5-6): 22-session counter + progress Okt->Dis
q0, q1 = STARTS[5], STARTS[7]
t_22, t_dis, t_selesa = round(wt("22") - q0, 2), round(wt("Disember") - q0, 2), round(wt("selesa") - q0, 2)
digits = "".join(f'<div class="ss-d">{n}</div>' for n in range(1, 23))
sesi = scene("sesi", round(q1 - q0, 3), f"""
    #ss-card {{ position: absolute; left: 120px; top: 300px; width: 660px; height: 210px; padding: 22px 28px; display: flex; align-items: center; gap: 26px; }}
    #ss-win {{ position: relative; width: 170px; height: 150px; overflow: hidden; border-radius: 26px; background: rgba(255,244,236,0.08); }}
    #ss-reel {{ position: absolute; left: 0; top: 0; width: 170px; }}
    .ss-d {{ height: 150px; line-height: 150px; text-align: center; font-size: 110px; font-weight: 900; color: var(--cream); }}
    #ss-txt {{ font-size: 42px; font-weight: 800; line-height: 1.05; }}
    #ss-txt small {{ display: block; font-size: 28px; font-weight: 700; color: var(--peach); letter-spacing: 0.1em; margin-bottom: 6px; }}
    #ss-bar {{ position: absolute; left: 120px; top: 524px; width: 660px; height: 120px; padding: 20px 28px; }}
    #ss-track {{ position: absolute; left: 28px; top: 76px; width: 604px; height: 12px; border-radius: 6px; background: rgba(255,244,236,0.2); }}
    #ss-fill {{ position: absolute; left: 28px; top: 76px; width: 604px; height: 12px; border-radius: 6px; background: {GRAD}; transform-origin: 0 50%; }}
    #ss-a {{ position: absolute; left: 28px; top: 18px; font-size: 30px; font-weight: 800; }}
    #ss-b {{ position: absolute; right: 28px; top: 18px; font-size: 30px; font-weight: 800; color: var(--peach); }}
    #ss-ok {{ position: absolute; left: 120px; top: 656px; background: var(--cream); color: var(--plum); font-size: 36px; opacity: 0; }}
    #ss-ok i {{ font-family: 'Playfair Display', serif; font-style: italic; color: var(--rose); }}
""", f"""
    <div id="ss-card" class="card"><div id="ss-win"><div id="ss-reel" data-layout-ignore>{digits}</div></div>
      <div id="ss-txt"><small>JUMLAH RAWATAN</small>sesi fisioterapi</div></div>
    <div id="ss-bar" class="card"><div id="ss-a">Oktober</div><div id="ss-b">Disember</div><div id="ss-track"></div><div id="ss-fill"></div></div>
    <div id="ss-ok" class="pill">✓ Dah rasa <i>selesa</i></div>
""", f"""
    tl.fromTo("#ss-card", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.05);
    tl.fromTo("#ss-reel", {{ y: 0 }}, {{ y: -3150, duration: {max(0.6, t_22 - 0.15)}, ease: "power2.inOut" }}, 0.15);
    tl.fromTo("#ss-win", {{ scale: 1 }}, {{ scale: 1.1, duration: 0.15, yoyo: true, repeat: 1 }}, {t_22});
    tl.fromTo("#ss-bar", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, {round(t_22 + 0.5, 2)});
    tl.fromTo("#ss-fill", {{ scaleX: 0.04 }}, {{ scaleX: 1, duration: {round(t_dis - t_22 - 0.4, 2)}, ease: "power1.inOut" }}, {round(t_22 + 0.7, 2)});
    tl.fromTo("#ss-ok", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {round(t_dis - 0.1, 2)});
    tl.to(["#ss-card", "#ss-bar", "#ss-ok"], {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {round(q1 - q0 - 0.27, 2)});
""")

# ================================================================== SEKARANG (segs 7-9): the same three rows flip to ticks, then thanks
r0, r1 = STARTS[7], STARTS[10]
t_skrg, t_kasih = round(wt("sekarang", 1) - r0, 2), round(wt("berterima") - r0, 2)
rows2 = "".join(f'''<div id="sk-{k}" class="sb-row"><div class="sb-ico">{icon(k)}</div><span>{lab}</span>
        <div id="sk-{k}-v" class="sk-v"><svg width="34" height="34" viewBox="0 0 34 34"><path d="M6 18 L14 26 L28 9" fill="none" stroke="#2A1631" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>'''
                for k, lab in (("tidur", "Boleh tidur"), ("duduk", "Boleh duduk"), ("aktiviti", "Aktiviti macam dulu")))
sekarang = scene("sekarang", round(r1 - r0, 3), """
    #sk-card { position: absolute; left: 120px; top: 300px; width: 660px; padding: 22px 26px; }
    #sk-lab { font-size: 28px; font-weight: 800; letter-spacing: 0.16em; color: var(--peach); margin-bottom: 8px; }
    .sb-row { position: relative; display: flex; align-items: center; gap: 18px; height: 70px; font-size: 34px; font-weight: 700; }
    .sb-ico { width: 56px; height: 56px; }
    .sk-v { position: absolute; right: 0; top: 13px; width: 44px; height: 44px; border-radius: 50%; background: var(--peach); display: flex;
            align-items: center; justify-content: center; }
    #sk-thanks { position: absolute; left: 120px; top: 610px; padding: 16px 28px; border-radius: 999px; background: linear-gradient(90deg, #F2637E, #FFB38A);
                 color: var(--plum); font-size: 38px; font-weight: 900; display: flex; align-items: center; gap: 14px; opacity: 0; }
""", f"""
    <div id="sk-card" class="card"><div id="sk-lab">SEKARANG</div>{rows2}</div>
    <div id="sk-thanks"><svg width="40" height="36" viewBox="0 0 40 36"><path d="M20 34 C 6 24, 2 17, 2 10 A 9 9 0 0 1 20 6 A 9 9 0 0 1 38 10 C 38 17, 34 24, 20 34 Z" fill="#2A1631"/></svg>Terima kasih, Urban!</div>
""", f"""
    tl.fromTo("#sk-card", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.05);
    tl.fromTo(".sk-v", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)", stagger: 0.18 }}, {t_skrg});
    tl.fromTo("#sk-thanks", {{ opacity: 0, y: 20, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(2)" }}, {t_kasih});
    tl.to(["#sk-card", "#sk-thanks"], {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {round(r1 - r0 - 0.27, 2)});
""")

# ================================================================== SYOR (segs 10-14): back pain + trained therapists
u0, u1 = STARTS[10], STARTS[15]
t_back, t_sebab, t_guide = round(wt("back") - u0, 2), round(wt("Sebab") - u0, 2), round(wt("guide") - u0, 2)
syor = scene("syor", round(u1 - u0, 3), f"""
    #sy-q {{ position: absolute; left: 120px; top: 300px; width: 700px; font-size: 52px; line-height: 1.1; }}
    #sy-q b {{ font-family: 'Montserrat', sans-serif; font-style: normal; font-weight: 900; color: var(--rose); }}
    #sy-badge {{ position: absolute; left: 120px; top: 520px; width: 660px; padding: 22px 28px; display: flex; align-items: center; gap: 22px; opacity: 0; }}
    #sy-medal {{ flex: none; width: 96px; height: 96px; border-radius: 50%; background: {GRAD}; display: flex; align-items: center; justify-content: center; }}
    #sy-btxt {{ font-size: 38px; font-weight: 800; line-height: 1.1; }}
    #sy-btxt small {{ display: block; font-size: 28px; font-weight: 600; color: var(--muted); margin-top: 6px; }}
""", """
    <div id="sy-q" class="serif">Ada masalah <b>BACK PAIN</b>? Saya syorkan datang sini.</div>
    <div id="sy-badge" class="card"><div id="sy-medal"><svg width="56" height="56" viewBox="0 0 56 56"><path d="M12 29 L23 40 L44 16" fill="none" stroke="#2A1631"
         stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div id="sy-btxt">Terapis terlatih<small id="sy-guide">Dibimbing sampai betul-betul sihat</small></div></div>
""", f"""
    tl.fromTo("#sy-q", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, 0.1);
    tl.fromTo("#sy-q b", {{ scale: 1 }}, {{ scale: 1.1, duration: 0.15, yoyo: true, repeat: 1, display: "inline-block" }}, {t_back});
    tl.fromTo("#sy-badge", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.8)" }}, {t_sebab});
    tl.fromTo("#sy-medal", {{ rotation: -90, scale: 0.4 }}, {{ rotation: 0, scale: 1, duration: 0.45, ease: "back.out(2)" }}, {round(t_sebab + 0.1, 2)});
    tl.fromTo("#sy-guide", {{ opacity: 0.2 }}, {{ opacity: 1, duration: 0.3 }}, {t_guide});
    tl.to(["#sy-q", "#sy-badge"], {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {round(u1 - u0 - 0.27, 2)});
""")

# ================================================================== CARA (segs 15-16): call / appointment / walk-in
v0 = STARTS[15]
t_call, t_appt, t_walk = round(wt("call") - v0, 2), round(wt("appointment") - v0, 2), round(wt("walk") - v0, 2)
OPTS = [("call", "Call", '<path d="M14 8 L22 8 L26 18 L20 22 C 23 29, 27 33, 34 36 L38 30 L48 34 L48 42 C 48 46, 44 48, 40 48 C 22 46, 10 34, 8 16 C 8 12, 10 8, 14 8 Z" fill="none" stroke="#2A1631" stroke-width="4" stroke-linejoin="round"/>'),
        ("appt", "Appointment", '<rect x="8" y="12" width="40" height="36" rx="6" fill="none" stroke="#2A1631" stroke-width="4"/><path d="M8 22 H48 M18 6 V16 M38 6 V16" stroke="#2A1631" stroke-width="4" stroke-linecap="round"/>'),
        ("walk", "Walk-in", '<circle cx="30" cy="9" r="5" fill="#2A1631"/><path d="M28 18 L 22 32 L 30 38 L 26 50 M28 18 L 38 28 L 46 26 M22 32 L 12 34" fill="none" stroke="#2A1631" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>')]
opts = "".join(f'<div id="ca-{k}" class="ca-opt"><div class="ca-ic"><svg width="56" height="56" viewBox="0 0 56 56">{svg}</svg></div><span>{lab}</span></div>' for k, lab, svg in OPTS)
cara = scene("cara", round(BODY - v0, 3), """
    #ca-head { position: absolute; left: 120px; top: 300px; font-size: 44px; font-weight: 900; }
    #ca-head small { display: block; font-size: 28px; font-weight: 700; color: var(--peach); letter-spacing: 0.12em; margin-bottom: 4px; }
    #ca-row { position: absolute; left: 120px; top: 430px; width: 700px; display: flex; gap: 18px; }
    .ca-opt { flex: 1; height: 190px; border-radius: 28px; background: var(--cream); color: var(--plum); display: flex; flex-direction: column;
              align-items: center; justify-content: center; gap: 12px; font-size: 30px; font-weight: 800; opacity: 0; box-shadow: 0 18px 40px rgba(20,8,24,0.4); }
    .ca-ic { width: 76px; height: 76px; border-radius: 50%; background: linear-gradient(135deg, #FFB38A, #F2637E); display: flex; align-items: center; justify-content: center; }
""", f"""
    <div id="ca-head"><small>NAK DATANG?</small>Pilih cara anda</div>
    <div id="ca-row">{opts}</div>
""", f"""
    tl.fromTo("#ca-head", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.05);
    tl.fromTo("#ca-call", {{ opacity: 0, y: 40, scale: 0.85 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(2)" }}, {t_call});
    tl.fromTo("#ca-appt", {{ opacity: 0, y: 40, scale: 0.85 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(2)" }}, {t_appt});
    tl.fromTo("#ca-walk", {{ opacity: 0, y: 40, scale: 0.85 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(2)" }}, {t_walk});
    tl.to(["#ca-head", "#ca-row"], {{ opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }}, {round(BODY - v0 - 0.27, 2)});
""")

# ================================================================== END CARD
endcard = scene("endcard", END, f"""
    #ec-bg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: radial-gradient(circle at 50% 30%, #4A2650, #2A1631 60%); }}
    #ec-q {{ position: absolute; left: 120px; top: 330px; width: 680px; font-size: 56px; line-height: 1.12; }}
    #ec-q .mark {{ color: var(--rose); font-size: 130px; line-height: 0.6; vertical-align: -0.38em; }}
    #ec-q b {{ background: {GRAD}; -webkit-background-clip: text; background-clip: text; color: transparent; }}
    #ec-who {{ position: absolute; left: 120px; top: 590px; font-size: 28px; font-weight: 700; color: var(--muted); }}
    #ec-brand {{ position: absolute; left: 120px; top: 690px; display: flex; align-items: center; gap: 20px; }}
    #ec-brand img {{ width: 110px; height: 105px; border-radius: 26px; }}
    #ec-brand span {{ font-size: 36px; font-weight: 900; line-height: 1.1; }}
    #ec-wa {{ position: absolute; left: 120px; top: 860px; width: 660px; height: 104px; border-radius: 999px; background: {GRAD}; color: var(--plum);
              display: flex; align-items: center; justify-content: center; font-size: 40px; font-weight: 900; }}
    #ec-loc {{ position: absolute; left: 120px; top: 1000px; width: 660px; text-align: center; font-size: 28px; font-weight: 600; color: var(--muted); }}
""", """
    <div id="ec-bg"></div>
    <div id="ec-q" class="serif"><span class="mark" data-layout-ignore>“</span>Sekarang saya dah <b>boleh lakukan</b> semua aktiviti.</div>
    <div id="ec-who">— Pesakit Urban Sports, 22 sesi</div>
    <div id="ec-brand"><img src="assets/logo_urban.png" alt=""><span>Urban Sports &amp;<br>Rehab Centre</span></div>
    <div id="ec-wa">WhatsApp 017-800 8083</div>
    <div id="ec-loc">Taman Mount Austin, Johor Bahru</div>
""", """
    tl.fromTo("#ec-bg", { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power2.out" }, 0);
    tl.fromTo("#ec-q", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0.25);
    tl.fromTo("#ec-who", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.6);
    tl.fromTo("#ec-brand", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 0.8);
    tl.fromTo("#ec-wa", { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }, 1.0);
    tl.fromTo("#ec-loc", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 1.2);
    tl.to("#ec-wa", { scale: 1.04, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut" }, 1.6);
""")

# ================================================================== CAPTIONS (gradient underline under the active word)
cap_html, cap_js = [], []
for k, g in enumerate(G):
    spans = " ".join(f'<span id="cw{k}_{j}" class="cw">{w["w"]}<i id="cu{k}_{j}" class="cu"></i></span>' for j, w in enumerate(g["words"]))
    cap_html.append(f'    <div id="cg{k}" class="cg">{spans}</div>')
    cap_js.append(f'tl.fromTo("#cg{k}", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.12, ease: "power2.out" }}, {g["start"]});')
    for j, w in enumerate(g["words"]):
        cap_js.append(f'tl.fromTo("#cu{k}_{j}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.12, ease: "power2.out" }}, {w["s"]});')
        cap_js.append(f'tl.to("#cu{k}_{j}", {{ scaleX: 0, duration: 0.1 }}, {round(max(w["e"], w["s"] + 0.14), 3)});')
    cap_js.append(f'tl.to("#cg{k}", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {round(g["end"] - 0.1, 3)});')
    cap_js.append(f'tl.set("#cg{k}", {{ opacity: 0, visibility: "hidden" }}, {g["end"]});')
captions = scene("captions", BODY, f"""
    .cg {{ position: absolute; left: 120px; width: 660px; bottom: {H - CAP_BOTTOM}px; text-align: center; opacity: 0; line-height: 1.3; overflow: visible; }}
    .cw {{ position: relative; display: inline-block; margin: 0 0.12em; font-size: 50px; font-weight: 800; color: #fff;
           text-shadow: 0 3px 12px rgba(20,8,24,0.85), 0 0 2px rgba(20,8,24,0.9); }}
    .cu {{ position: absolute; left: 0; right: 0; bottom: -2px; height: 8px; border-radius: 4px; background: {GRAD}; transform-origin: 0 50%; transform: scaleX(0); }}
""", "\n".join(cap_html), "\n".join("    " + j for j in cap_js))

for name, txt in [("sebelum", sebelum), ("perjalanan", perjalanan), ("sesi", sesi), ("sekarang", sekarang), ("syor", syor), ("cara", cara),
                  ("endcard", endcard), ("captions", captions)]:
    write(os.path.join(PROJ, "compositions", f"{name}.html"), txt)

# ================================================================== SFX (soft, testimonial)
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("hf_whoosh-short", 0.02, 0.30), ("pop", t_tidur, 0.30), ("pop", t_duduk, 0.30), ("pop", t_akt, 0.30),
        ("whoosh2", STARTS[3], 0.32), ("hf_sparkle", STARTS[3] + 0.4, 0.26), ("tick", STARTS[3] + t_okt, 0.30),
        ("whoosh1", STARTS[5], 0.34), ("tick", STARTS[5] + 0.3, 0.22), ("tick", STARTS[5] + 0.6, 0.22), ("tick", STARTS[5] + 0.9, 0.22),
        ("pop", STARTS[5] + t_22, 0.40), ("success", STARTS[5] + t_dis - 0.1, 0.34),
        ("whoosh2", STARTS[7], 0.32), ("pop", STARTS[7] + t_skrg, 0.30), ("pop", STARTS[7] + t_skrg + 0.18, 0.28), ("pop", STARTS[7] + t_skrg + 0.36, 0.28),
        ("hf_sparkle", STARTS[7] + t_kasih, 0.28),
        ("whoosh1", STARTS[10], 0.30), ("hf_ping", STARTS[10] + t_sebab + 0.1, 0.26),
        ("whoosh2", STARTS[15], 0.32), ("click", STARTS[15] + t_call, 0.40), ("click", STARTS[15] + t_appt, 0.40), ("click", STARTS[15] + t_walk, 0.40),
        ("whoosh1", BODY, 0.40), ("success", BODY + 1.0, 0.30)]
sfx_tags, lanes_end = [], []
for n, (f, t_pic, vol) in enumerate(CUES):
    start = round(max(0.0, t_pic + 1 / FPS - info[f]["peak"]), 3)
    dur = round(min(info[f]["dur"], TOTAL - start), 3)
    lane = next((i for i, e in enumerate(lanes_end) if e <= start), None)
    if lane is None:
        lanes_end.append(0); lane = len(lanes_end) - 1
    lanes_end[lane] = start + dur
    sfx_tags.append(f'      <audio id="sfx{n:02d}" class="clip" src="assets/sfx/{f}.wav" data-start="{start}" data-duration="{dur}" data-volume="{vol}" '
                    f'data-track-index="{20 + lane}" data-audio-group="sfx"></audio>')

# ================================================================== ROOT
vids, js = [], []
for i, (m0, d) in enumerate(SEGS):
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {FACE[0]}px {FACE[1]}px;">
        <video id="v{i}" class="clip" src="assets/footage/WA0039.mp4" data-start="{STARTS[i]}" data-duration="{d}" data-media-start="{m0}"
               data-track-index="0" data-has-audio="true" data-audio-group="voice" playsinline></video>
      </div>''')
    z = ZOOM[i]
    js.append(f'tl.fromTo("#w{i}", {{ scale: {z} }}, {{ scale: {round(z * 1.025, 3)}, duration: {d}, ease: "none" }}, {STARTS[i]});')
b0, b1 = STARTS[BROLL_SEGS[0]], STARTS[BROLL_SEGS[1]] + SEGS[BROLL_SEGS[1]][1]
vids.append(f'''      <div id="wb" class="vw" style="transform-origin: 540px 900px; z-index: 2;">
        <video id="vb" class="clip" src="assets/footage/WA0041.mp4" data-start="{b0}" data-duration="{round(b1 - b0, 3)}" data-media-start="0.1"
               data-track-index="1" muted playsinline></video>
      </div>''')
js.append(f'tl.fromTo("#wb", {{ scale: 1.0 }}, {{ scale: 1.08, duration: {round(b1 - b0, 3)}, ease: "none" }}, {b0});')

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.11}, {"t": round(BODY - 0.1, 2), "v": 0.11}, {"t": round(BODY + 0.4, 2), "v": 0.5},
    {"t": round(TOTAL - 1.2, 2), "v": 0.5}, {"t": round(TOTAL - 0.05, 2), "v": 0.0}]}]}
SCN = [("sebelum", 0, STARTS[3]), ("perjalanan", STARTS[3], STARTS[5] - STARTS[3]), ("sesi", STARTS[5], STARTS[7] - STARTS[5]),
       ("sekarang", STARTS[7], STARTS[10] - STARTS[7]), ("syor", STARTS[10], STARTS[15] - STARTS[10]), ("cara", STARTS[15], BODY - STARTS[15]),
       ("endcard", BODY, END)]
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{round(s, 3)}" data-duration="{round(d, 3)}" '
         f'data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {6 if n == "endcard" else 4};"></div>'
         for n, s, d in SCN]
OVER = "" if CLEAN else f"""      <div id="veil"></div>
      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{BODY}"
           data-track-index="5" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index: 5;"></div>
      <audio id="music" class="clip" src="assets/music/lucky_acoustic.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="2.0"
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
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #2A1631; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #veil {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 3; pointer-events: none;
               background: linear-gradient(180deg, rgba(42,22,49,0.62) 0%, rgba(42,22,49,0.42) 30%, rgba(42,22,49,0.0) 40%, rgba(42,22,49,0.0) 56%,
                           rgba(42,22,49,0.45) 64%, rgba(42,22,49,0.0) 74%); }}
      #logo {{ position: absolute; left: 120px; top: 222px; width: 70px; height: 67px; z-index: 5; border-radius: 16px; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 9; font: 800 44px Montserrat, sans-serif; color: rgba(255,255,255,0.45); letter-spacing: 0.2em; }}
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
print("wrote project:", TOTAL, "s,", len(G), "caption groups,", len(CUES), "sfx on", len(lanes_end), "lanes; starts", STARTS)

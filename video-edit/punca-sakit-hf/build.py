"""HyperFrames project generator: Yamuna Ganesan, "Kenapa sakit belakang tak pergi-pergi lepas urut?" (Malay, < 60 s).

Reference: client's podcast reel (WA0046): cream/yellow set, yellow + black "stamp" boxes (TAPI FOUNDER, FOUNDER -> BISNES),
a cream panel dropping from the top with concentric rings, yellow spotlight big words (PENGHALANG / CEILING), and a black
"TINDAKAN:" checklist with the speaker in a round PIP at the end.
Look (new for this client): "highlighter" yellow #FFD400 / ink #0E0E0E / cream #F6F0DC, Anton (local woff2) for the stamps,
Inter for captions; captions use a yellow highlight box on the active word.

Layout (TikTok/IG safe zone x 0.10-0.86, y 0.12-0.72, centre 0.48):
 * WA0042/43 (close shots): heads y 630-1266 -> graphics in the top band y 290-550, captions one line just above the head (bottom 628).
 * WA0044/45 + B-roll (wide shots): heads y 735-1080 -> graphics top band up to ~700, captions below the head from y 1118.

usage: python build.py <hyperframes_project_dir> edl_snapped.json words.json [--preview] [--clean]
"""
import json, os, sys

PROJ, EDL, WORDS = sys.argv[1:4]
PREVIEW, CLEAN = "--preview" in sys.argv, "--clean" in sys.argv
FPS, W, H = 30, 1080, 1920
edl = json.load(open(EDL))
SEGS = [(s["clip"], s["in"], round(s["out"] - s["in"], 3)) for s in edl]
STARTS, t = [], 0.0
for _, _, d in SEGS:
    STARTS.append(round(t, 3)); t += d
BODY = round(t, 3)
END = 4.6
TOTAL = round(BODY + END, 3)
HEADS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(EDL)), "heads.json")))
CLOSE = [c in ("WA0042", "WA0043") for c, _, _ in SEGS]     # caption above the head (top) vs below it (low)
ZOOM = [1.0, 1.1, 1.0, 1.08, 1.12, 1.0, 1.08, 1.14, 1.0, 1.08, 1.0, 1.0, 1.0, 1.0, 1.05, 1.0]
CAP_TOP_BOTTOM, CAP_LOW_TOP = 628, 1118

# ------------------------------------------------------------------ words -> film time
FIX = {"Yemuna": "Yamuna", "nerf,": "nerve,", "tengkau,": "tengkuk,", "pasien": "pesakit", "tak?": "tak", "Pergi": "pergi", "17": "17"}
ADD = {5: [("Saya,", 0.05, 0.4)], 14: [("Untuk", 0.06, 0.4)], 15: [("Tolong", 0.03, 0.4)]}   # whisper missed these (heard clearly)
raw = json.load(open(WORDS))
words = []
for i, (clip, m0, d) in enumerate(SEGS):
    seg = [dict(w=w, s=round(STARTS[i] + a, 3), e=round(STARTS[i] + b, 3)) for w, a, b in ADD.get(i, [])]
    for w in raw["VID-20261208-" + clip]:
        if w["s"] >= m0 - 0.08 and w["s"] < m0 + d - 0.2:
            s = max(STARTS[i], STARTS[i] + w["s"] - m0)
            seg.append(dict(w=FIX.get(w["w"], w["w"]), s=round(s, 3), e=round(min(STARTS[i] + d, STARTS[i] + w["e"] - m0), 3), seg=i))
    for x in seg:
        x["seg"] = i
    words += sorted(seg, key=lambda x: x["s"])
for k in range(len(words) - 1):
    words[k]["e"] = min(words[k]["e"], words[k + 1]["s"])
    if words[k]["w"].startswith("-"):
        pass
# glue "pergi -pergi" / "lega -lega" / "tengah -tengah" / "apa -apa"
merged = []
for w in words:
    if w["w"].startswith("-") and merged:
        merged[-1]["w"] += w["w"]; merged[-1]["e"] = w["e"]
    else:
        merged.append(dict(w))
words = merged


def wt(text, n=0, after=0.0):
    q = text.strip(".,?!").lower()
    hits = [w["s"] for w in words if w["w"].strip(".,?!").lower() == q and w["s"] >= after - 0.1]
    return hits[n]


# caption groups: one line (<= 20 chars), never across a segment boundary
groups, cur = [], []
for k, w in enumerate(words):
    cur.append(w)
    nxt = words[k + 1] if k + 1 < len(words) else None
    ln = sum(len(x["w"]) + 1 for x in cur)
    if (not nxt or nxt["seg"] != w["seg"] or w["w"][-1] in ".,?!" or nxt["s"] - w["e"] >= 0.25
            or ln + len(nxt["w"]) > 20 or len(cur) >= 4):
        groups.append(cur); cur = []
G = []
for k, g in enumerate(groups):
    st = round(max(STARTS[g[0]["seg"]], g[0]["s"] - 0.05), 3)
    seg_end = STARTS[g[0]["seg"]] + SEGS[g[0]["seg"]][2]
    nxt = groups[k + 1][0]["s"] - 0.05 if k + 1 < len(groups) else BODY
    en = round(min(nxt, max(g[-1]["e"] + 0.3, st + 0.6), seg_end if CLOSE[g[0]["seg"]] != CLOSE[min(g[0]["seg"] + 1, 15)] else BODY), 3)
    G.append({"start": st, "end": en, "words": g, "top": CLOSE[g[0]["seg"]]})
KEY0 = {"sakit", "belakang", "tengkuk,", "leher", "urut", "pergi-pergi", "lega-lega", "yamuna", "ganesan,", "17", "otot", "tulang", "disk,", "disk", "disk.",
       "nerve,", "terkeluar", "tersepit.", "berbeza.", "bandingkan", "hilang.", "recover.", "sepenuhnya", "assessment", "consultation", "balik"}
KEY = {k.strip(".,?!") for k in KEY0}


def iskey(w):
    return w.strip(".,?!").lower() in KEY

ROOT_CSS = "--y: #FFD400; --ink: #0E0E0E; --cream: #F6F0DC; --mute: #8A8577;"
FONT_FACE = "@font-face { font-family: 'Anton'; src: url('assets/fonts/Anton.woff2') format('woff2'); font-weight: 400; font-display: block; }"


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; {ROOT_CSS} font-family: 'Inter', sans-serif; color: #fff; }}
    .stamp {{ font-family: 'Anton', sans-serif; font-weight: 400; text-transform: uppercase; line-height: 1.0; letter-spacing: 0.01em; }}
    .yb {{ background: var(--y); color: var(--ink); border: 4px solid var(--ink); box-shadow: 8px 8px 0 var(--ink); }}
    .kb {{ background: var(--ink); color: #fff; border: 4px solid var(--y); box-shadow: 8px 8px 0 rgba(0,0,0,0.55); }}
    .lab {{ font-family: 'Inter', sans-serif; font-weight: 800; letter-spacing: 0.16em; text-transform: uppercase; }}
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


def r(x):
    return round(x, 3)


SC = []   # (name, start, duration)


def add(name, a, b, css, body, js):
    SC.append((name, r(a), r(b - a)))
    write(os.path.join(PROJ, "compositions", f"{name}.html"), scene(name, r(b - a), css, body, js))


IN = 'opacity: 0, y: -24, scale: 1.12'
# ================================================================== 1 HOOK (seg 0-1): KENAPA / SAKIT BELAKANG / TAK PERGI-PERGI?
a, b = 0, STARTS[2]
t_tk, t_lh = wt("tengkuk,") - a, wt("leher") - a
add("hook", a, b, """
    #h-tag { position: absolute; left: 132px; top: 298px; padding: 6px 16px; font-size: 28px; background: var(--ink); color: var(--y); }
    #h-a { position: absolute; left: 132px; top: 348px; padding: 4px 22px 8px; font-size: 100px; transform-origin: 0% 50%; }
    #h-b { position: absolute; left: 132px; top: 490px; padding: 4px 18px 8px; font-size: 56px; transform-origin: 0% 50%; }
    #h-arrow { position: absolute; left: 800px; top: 360px; width: 96px; height: 110px; }
    .h-chip { position: absolute; top: 490px; padding: 4px 18px 8px; font-size: 56px; opacity: 0; }
    #h-c1 { left: 132px; } #h-c2 { left: 470px; }
""", """
    <div id="h-tag" class="lab">Pernah rasa?</div>
    <div id="h-a" class="stamp yb">Sakit belakang</div>
    <div id="h-b" class="stamp kb">tak pergi-pergi?</div>
    <svg id="h-arrow" viewBox="0 0 96 110"><path d="M48 6 L48 84 M18 56 L48 92 L78 56" fill="none" stroke="#FFD400" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <div id="h-c1" class="h-chip stamp kb">+ tengkuk</div>
    <div id="h-c2" class="h-chip stamp kb">+ leher</div>
""", f"""
    tl.fromTo("#h-tag", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, 0.05);
    tl.fromTo("#h-a", {{ opacity: 0, scale: 1.5, rotation: -4 }}, {{ opacity: 1, scale: 1, rotation: -2, duration: 0.3, ease: "back.out(2.2)" }}, {r(wt("sakit") - a - 0.05)});
    tl.fromTo("#h-b", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.28, ease: "power3.out" }}, {r(wt("pergi-pergi") - a - 0.35)});
    tl.fromTo("#h-arrow", {{ opacity: 0, y: -20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out" }}, {r(wt("pergi-pergi") - a)});
    tl.to("#h-arrow", {{ y: 18, duration: 0.35, yoyo: true, repeat: 5, ease: "sine.inOut" }}, {r(wt("pergi-pergi") - a + 0.3)});
    tl.to("#h-b", {{ opacity: 0, x: 40, duration: 0.18 }}, {r(t_tk - 0.25)});
    tl.fromTo("#h-c1", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.5)" }}, {r(t_tk)});
    tl.fromTo("#h-c2", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.5)" }}, {r(t_lh)});
    tl.to(["#h-tag", "#h-a", "#h-c1", "#h-c2", "#h-arrow"], {{ opacity: 0, y: -20, duration: 0.2, ease: "power2.in" }}, {r(b - a - 0.2)});
""")
T_HOOK, T_TK, T_LH = wt("sakit"), wt("tengkuk,"), wt("leher")

# ================================================================== 2 URUT -> BALIK (seg 2-3)
a, b = STARTS[2], STARTS[4]
t_urut, t_tr, t_balik = wt("urut") - a, wt("treatment") - a, wt("datang") - a
add("urut", a, b, """
    .bx { position: absolute; top: 300px; height: 176px; padding: 14px 22px; }
    .bx .lab { font-size: 28px; }
    .bx .stamp { font-size: 108px; margin-top: 4px; }
    #u1 { left: 132px; width: 300px; }
    #u2 { left: 560px; width: 340px; }
    #u-arr { position: absolute; left: 452px; top: 352px; width: 92px; height: 72px; }
    #u-sub { position: absolute; left: 132px; top: 500px; padding: 4px 14px; font-size: 30px; font-weight: 800; background: var(--cream); color: var(--ink); white-space: nowrap; }
    #u-loop { position: absolute; left: 828px; top: 268px; width: 76px; height: 76px; }
""", """
    <div id="u1" class="bx yb"><div class="lab">Saya pergi</div><div class="stamp">Urut</div></div>
    <svg id="u-arr" viewBox="0 0 92 72"><path d="M6 36 L74 36 M50 10 L80 36 L50 62" fill="none" stroke="#FFD400" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <div id="u2" class="bx kb"><div class="lab" style="color: #FFD400;">Tapi sakit</div><div class="stamp">Balik!</div></div>
    <div id="u-sub">+ rawatan lain di luar</div>
    <svg id="u-loop" viewBox="0 0 76 76"><circle cx="38" cy="38" r="34" fill="#FFD400" stroke="#0E0E0E" stroke-width="4"/>
      <path d="M54 30 A18 18 0 1 0 56 44 M54 16 L54 30 L40 30" fill="none" stroke="#0E0E0E" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>
""", f"""
    tl.fromTo("#u1", {{ {IN} }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {r(t_urut - 0.1)});
    tl.fromTo("#u-sub", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, {r(t_tr - 0.05)});
    tl.fromTo("#u-arr", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, {r(t_balik - 0.45)});
    tl.fromTo("#u2", {{ {IN} }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {r(t_balik - 0.1)});
    tl.fromTo("#u-loop", {{ opacity: 0, rotation: -180, scale: 0.4 }}, {{ opacity: 1, rotation: 0, scale: 1, duration: 0.45, ease: "back.out(1.8)" }}, {r(t_balik + 0.15)});
    tl.to("#u2", {{ x: 8, duration: 0.05, yoyo: true, repeat: 7, ease: "none" }}, {r(t_balik + 0.25)});
    tl.to(["#u1", "#u2", "#u-arr", "#u-sub", "#u-loop"], {{ opacity: 0, y: -20, duration: 0.2, ease: "power2.in" }}, {r(b - a - 0.2)});
""")
T_URUT, T_TR, T_BALIK = wt("urut"), wt("treatment"), wt("datang")

# ================================================================== 3 KENAPA TAK LEGA? (seg 4)
a, b = STARTS[4], STARTS[5]
t_lega = wt("lega-lega") - a
add("lega", a, b, """
    #l-k { position: absolute; left: 132px; top: 300px; padding: 4px 18px 8px; font-size: 64px; }
    #l-l { position: absolute; left: 132px; top: 390px; font-size: 140px; color: var(--y); -webkit-text-stroke: 5px var(--ink); paint-order: stroke fill;
           text-shadow: 8px 8px 0 var(--ink); transform-origin: 0% 60%; }
""", """
    <div id="l-k" class="stamp kb">Kenapa tak rasa</div>
    <div id="l-l" class="stamp">Lega?</div>
""", f"""
    tl.fromTo("#l-k", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, 0.02);
    tl.fromTo("#l-l", {{ opacity: 0, scale: 1.9 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power4.out" }}, {r(t_lega - 0.08)});
    tl.to("#l-l", {{ rotation: -3, duration: 0.08, yoyo: true, repeat: 3, ease: "none" }}, {r(t_lega + 0.2)});
    tl.to(["#l-k", "#l-l"], {{ opacity: 0, duration: 0.15 }}, {r(b - a - 0.15)});
""")
T_LEGA = wt("lega-lega")

# ================================================================== 4 NAME CARD + 17 TAHUN (seg 5-7)
a, b = STARTS[5], STARTS[8]
t_name, t_fisio, t_17 = wt("Yamuna") - a, wt("fisioterapi") - a, wt("17") - a
nums = [1, 3, 5, 7, 9, 11, 13, 15, 17]
add("intro", a, b, """
    #n-name { position: absolute; left: 132px; top: 306px; padding: 6px 20px 10px; font-size: 68px; white-space: nowrap; }
    #n-role { position: absolute; left: 132px; top: 420px; padding: 8px 18px; font-size: 30px; background: var(--ink); color: #fff; white-space: nowrap; }
    #n-role b { color: var(--y); }
    #n-cnt { position: absolute; left: 672px; top: 300px; width: 234px; height: 236px; background: var(--y); border: 4px solid var(--ink); box-shadow: 8px 8px 0 var(--ink);
             overflow: hidden; }
    #n-win { position: absolute; left: 0; top: 10px; width: 226px; height: 150px; overflow: hidden; }
    #n-col { position: absolute; left: 0; top: 0; width: 226px; }
    #n-col div { height: 150px; font-family: 'Anton', sans-serif; font-size: 140px; line-height: 150px; text-align: center; color: var(--ink); }
    #n-yr { position: absolute; left: 0; top: 160px; width: 226px; text-align: center; font-size: 28px; letter-spacing: 0.02em; color: var(--ink); line-height: 1.1; }
""", f"""
    <div id="n-name" class="stamp yb">Yamuna Ganesan</div>
    <div id="n-role" class="lab"><b>Fisioterapis</b></div>
    <div id="n-cnt"><div id="n-win"><div id="n-col">{''.join(f'<div>{n}</div>' for n in nums)}</div></div>
      <div id="n-yr" class="lab">tahun<br>pengalaman</div></div>
""", f"""
    tl.fromTo("#n-name", {{ opacity: 0, clipPath: "inset(0 100% 0 0)" }}, {{ opacity: 1, clipPath: "inset(0 0% 0 0)", duration: 0.4, ease: "power3.out" }}, {r(t_name - 0.1)});
    tl.fromTo("#n-role", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {r(t_fisio - 0.1)});
    tl.fromTo("#n-cnt", {{ opacity: 0, scale: 0.5, rotation: 6 }}, {{ opacity: 1, scale: 1, rotation: 3, duration: 0.3, ease: "back.out(2.2)" }}, {r(t_17 - 0.5)});
    tl.fromTo("#n-col", {{ y: 0 }}, {{ y: {-(len(nums) - 1) * 150}, duration: 0.55, ease: "steps({len(nums) - 1})" }}, {r(t_17 - 0.45)});
    tl.to(["#n-name", "#n-role", "#n-cnt"], {{ opacity: 0, y: -20, duration: 0.2, ease: "power2.in" }}, {r(b - a - 0.2)});
""")
T_NAME, T_17 = wt("Yamuna"), wt("17")

# ================================================================== 5 PUNCA SAKIT rings (seg 8-9): OTOT / TULANG / DISK / SARAF
a, b = STARTS[8], STARTS[10]
hl = [("Otot", wt("otot", after=a)), ("Tulang", wt("tulang", after=a)), ("Disk", wt("disk", after=a)), ("Saraf", wt("nerve", after=a))]
t_semua = wt("semua", after=a)
rings = [(132, "r0"), (100, "r1"), (68, "r2"), (36, "r3")]
add("punca", a, b, """
    #p-pan { position: absolute; left: 124px; top: 298px; width: 788px; height: 264px; background: var(--cream); border: 4px solid var(--ink); box-shadow: 10px 10px 0 var(--ink); }
    #p-svg { position: absolute; left: 150px; top: 305px; width: 250px; height: 250px; }
    #p-h { position: absolute; left: 428px; top: 308px; font-size: 28px; color: var(--ink); }
    #p-h b { background: var(--ink); color: var(--y); padding: 0 10px; }
    .p-row { position: absolute; left: 428px; width: 460px; height: 50px; padding-left: 16px; font-family: 'Anton', sans-serif; font-size: 40px; line-height: 50px;
             color: var(--mute); text-transform: uppercase; border-left: 8px solid var(--mute); }
    .p-row i { font-style: normal; font-family: 'Inter', sans-serif; font-weight: 800; font-size: 28px; letter-spacing: 0.1em; margin-left: 12px; }
""", f"""
    <div id="p-pan"></div>
    <svg id="p-svg" viewBox="0 0 270 270">{''.join(f'<circle id="{rid}" cx="135" cy="135" r="{rad}" fill="{c}" stroke="#0E0E0E" stroke-width="5"/>' for (rad, rid), c in zip(rings, ["#2A2A2A", "#3A3A3A", "#4A4A4A", "#5A5A5A"]))}</svg>
    <div id="p-h" class="lab"><b>Bukan otot saja!</b></div>
    {''.join(f'<div id="p{k}" class="p-row" style="top: {352 + k * 51}px;">{n}<i>{s}</i></div>' for k, (n, s) in enumerate(zip([x[0] for x in hl], ["luar", "struktur", "kusyen", "urat"])))}
""", "\n".join([
    f'    tl.fromTo("#p-pan", {{ opacity: 0, y: -60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, 0.05);',
    f'    tl.fromTo("#p-svg", {{ opacity: 0, scale: 0.6, rotation: -90 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.6)" }}, 0.2);',
    f'    tl.fromTo("#p-h", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {r(wt("bukan", after=a) - a - 0.1)});',
    f'    tl.fromTo(".p-row", {{ opacity: 0, x: 20 }}, {{ opacity: 1, x: 0, duration: 0.25, stagger: 0.08, ease: "power2.out" }}, {r(wt("bukan", after=a) - a)});'] +
    [x for k, (n, t0) in enumerate(hl) for x in (
        f'    tl.to("#{rings[k][1]}", {{ fill: "#FFD400", duration: 0.2 }}, {r(t0 - a)});',
        f'    tl.to("#p{k}", {{ color: "#0E0E0E", borderLeftColor: "#FFD400", backgroundColor: "#FFD400", duration: 0.15 }}, {r(t0 - a)});',
        f'    tl.fromTo("#p{k}", {{ x: 0 }}, {{ x: 10, duration: 0.1, yoyo: true, repeat: 1 }}, {r(t0 - a)});')] +
    [f'    tl.to("#p-svg", {{ scale: 1.06, duration: 0.15, yoyo: true, repeat: 1 }}, {r(t_semua - a)});',
     f'    tl.to(["#p-pan", "#p-svg", "#p-h", ".p-row"], {{ opacity: 0, y: -30, duration: 0.22, ease: "power2.in" }}, {r(b - a - 0.22)});']))
T_RINGS = [x[1] for x in hl]

# ================================================================== 6 DISK spotlight (seg 10): DISK / TERKELUAR / TERSEPIT
a, b = STARTS[10], STARTS[11]
t_d1, t_mid, t_kel, t_urat, t_sep = wt("Disk", after=a) - a, wt("tengah-tengah") - a, wt("terkeluar") - a, wt("urat") - a, wt("tersepit.") - a
add("disk", a, b, """
    #d-glow { position: absolute; left: 0; top: 0; width: 1080px; height: 600px; opacity: 0;
              background: radial-gradient(ellipse 60% 70% at 48% 30%, rgba(255,212,0,0.55), rgba(255,212,0,0.0) 70%); }
    #d-chip { position: absolute; left: 132px; top: 300px; padding: 10px 18px; font-size: 30px; }
    #d-chip b { font-family: 'Anton', sans-serif; font-weight: 400; font-size: 44px; letter-spacing: 0.02em; margin-right: 10px; }
    .d-big { position: absolute; left: 132px; top: 366px; font-size: 150px; color: var(--y); -webkit-text-stroke: 5px var(--ink); paint-order: stroke fill;
             text-shadow: 8px 8px 0 var(--ink); opacity: 0; transform-origin: 30% 60%; white-space: nowrap; }
    #d-or { position: absolute; left: 132px; top: 300px; padding: 6px 16px; font-size: 30px; background: var(--ink); color: var(--y); opacity: 0; }
""", """
    <div id="d-glow"></div>
    <div id="d-chip" class="lab yb"><b>DISK</b>= kusyen antara tulang</div>
    <div id="d-or" class="lab">Atau urat...</div>
    <div id="d-k" class="d-big stamp">Terkeluar</div>
    <div id="d-s" class="d-big stamp">Tersepit!</div>
""", f"""
    tl.fromTo("#d-chip", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {r(max(0.05, t_d1))});
    tl.fromTo("#d-chip", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.12, yoyo: true, repeat: 1 }}, {r(t_mid + 0.9)});
    tl.to("#d-glow", {{ opacity: 1, duration: 0.3 }}, {r(t_kel - 0.2)});
    tl.fromTo("#d-k", {{ opacity: 0, scale: 2.2 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.out" }}, {r(t_kel - 0.06)});
    tl.to("#d-k", {{ x: 40, duration: 0.5, ease: "power1.out" }}, {r(t_kel + 0.22)});
    tl.to("#d-chip", {{ opacity: 0, duration: 0.15 }}, {r(t_urat - 0.2)});
    tl.to("#d-k", {{ opacity: 0, duration: 0.15 }}, {r(t_urat - 0.2)});
    tl.fromTo("#d-or", {{ opacity: 0, x: -24 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {r(t_urat - 0.05)});
    tl.fromTo("#d-s", {{ opacity: 0, scaleX: 1.6, scaleY: 0.5 }}, {{ opacity: 1, scaleX: 1, scaleY: 1, duration: 0.25, ease: "back.out(2)" }}, {r(t_sep - 0.06)});
    tl.to("#d-s", {{ scaleX: 0.94, duration: 0.08, yoyo: true, repeat: 3, ease: "none" }}, {r(t_sep + 0.25)});
    tl.to(["#d-glow", "#d-s", "#d-or"], {{ opacity: 0, duration: 0.2 }}, {r(b - a - 0.2)});
""")
T_DISK, T_KEL, T_SEP = wt("Disk", after=STARTS[10]), wt("terkeluar"), wt("tersepit.")

# ================================================================== 7 SEMUA BERBEZA / JANGAN BANDINGKAN A B C (seg 11-12)
a, b = STARTS[11], STARTS[13]
t_bz, t_jg = wt("berbeza.") - a, wt("jangan") - a
t_abc = [wt("A,") - a, wt("B,") - a, wt("C.") - a]
add("banding", a, b, """
    #b-1 { position: absolute; left: 132px; top: 300px; padding: 6px 22px 10px; font-size: 84px; white-space: nowrap; }
    #b-1 b { color: var(--y); font-weight: 400; }
    #b-2 { position: absolute; left: 132px; top: 300px; padding: 6px 22px 10px; font-size: 84px; opacity: 0; white-space: nowrap; }
    .b-sq { position: absolute; top: 450px; width: 168px; height: 168px; font-size: 120px; line-height: 160px; text-align: center; opacity: 0; }
    #b-a { left: 132px; } #b-b { left: 432px; } #b-c { left: 732px; }
    .b-ne { position: absolute; top: 478px; width: 100px; text-align: center; font-family: 'Anton', sans-serif; font-size: 100px; line-height: 110px; color: var(--y);
            -webkit-text-stroke: 4px var(--ink); paint-order: stroke fill; opacity: 0; }
    #b-n1 { left: 316px; } #b-n2 { left: 616px; }
""", """
    <div id="b-1" class="stamp kb">Semua pesakit <b>berbeza</b></div>
    <div id="b-2" class="stamp yb">Jangan bandingkan</div>
    <div id="b-a" class="b-sq stamp yb">A</div><div id="b-n1" class="b-ne">≠</div>
    <div id="b-b" class="b-sq stamp kb">B</div><div id="b-n2" class="b-ne">≠</div>
    <div id="b-c" class="b-sq stamp yb" style="background: var(--cream);">C</div>
""", f"""
    tl.fromTo("#b-1", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, 0.05);
    tl.fromTo("#b-1 b", {{ opacity: 0.2 }}, {{ opacity: 1, duration: 0.15 }}, {r(t_bz)});
    tl.to("#b-1", {{ opacity: 0, y: -20, duration: 0.18 }}, {r(t_jg - 0.25)});
    tl.fromTo("#b-2", {{ opacity: 0, scale: 1.5, rotation: -3 }}, {{ opacity: 1, scale: 1, rotation: -1.5, duration: 0.28, ease: "back.out(2.2)" }}, {r(t_jg - 0.05)});
    tl.fromTo("#b-a", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(2.5)" }}, {r(t_abc[0] - 0.05)});
    tl.fromTo("#b-b", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(2.5)" }}, {r(t_abc[1] - 0.05)});
    tl.fromTo("#b-c", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "back.out(2.5)" }}, {r(t_abc[2] - 0.05)});
    tl.fromTo(["#b-n1", "#b-n2"], {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.2, stagger: 0.08, ease: "back.out(3)" }}, {r(t_abc[2] + 0.15)});
    tl.to(["#b-2", ".b-sq", ".b-ne"], {{ opacity: 0, y: -20, duration: 0.2, ease: "power2.in" }}, {r(b - a - 0.2)});
""")
T_BZ, T_JG, T_ABC = wt("berbeza."), wt("jangan"), [wt("A,"), wt("B,"), wt("C.")]

# ================================================================== 8 SAKIT HILANG != PULIH + bar (seg 13-14)
a, b = STARTS[13], STARTS[15]
t_hil, t_bukan, t_pen, t_q, t_belum = wt("hilang.") - a, wt("bukan", after=a) - a, wt("sepenuhnya") - a, wt("Untuk") - a, wt("belum") - a
add("pulih", a, b, """
    #q-1 { position: absolute; left: 132px; top: 300px; padding: 12px 18px; }
    #q-2 { position: absolute; left: 520px; top: 300px; padding: 12px 18px; opacity: 0; }
    .q-l { font-size: 28px; }
    .q-s { font-size: 64px; margin-top: 4px; white-space: nowrap; }
    #q-ne { position: absolute; left: 392px; top: 316px; width: 108px; text-align: center; font-family: 'Anton', sans-serif; font-size: 130px; line-height: 130px;
            color: var(--y); -webkit-text-stroke: 5px var(--ink); paint-order: stroke fill; opacity: 0; }
    #q-bar { position: absolute; left: 132px; top: 520px; width: 768px; opacity: 0; }
    #q-bl { font-size: 28px; text-shadow: 0 2px 8px rgba(0,0,0,0.8); }
    #q-tr { position: relative; margin-top: 10px; width: 768px; height: 44px; background: rgba(14,14,14,0.75); border: 4px solid var(--ink); }
    #q-fi { position: absolute; left: 0; top: 0; width: 100%; height: 100%; background: var(--y); transform-origin: 0 50%; transform: scaleX(0); }
    #q-pc { position: absolute; left: 0; top: 104px; padding: 4px 14px; font-size: 28px; background: var(--ink); color: var(--y); white-space: nowrap; }
    #q-qq { position: absolute; left: 132px; top: 300px; padding: 8px 22px 12px; font-size: 80px; opacity: 0; white-space: nowrap; }
    #q-qq b { color: var(--y); font-weight: 400; }
""", """
    <div id="q-1" class="kb"><div class="q-l lab" style="color: #FFD400;">Sakit</div><div class="q-s stamp">Hilang</div></div>
    <div id="q-ne">≠</div>
    <div id="q-2" class="yb"><div class="q-l lab">Dah</div><div class="q-s stamp">Pulih 100%</div></div>
    <div id="q-bar"><div id="q-bl" class="lab">Tahap pemulihan</div><div id="q-tr"><div id="q-fi"></div></div><div id="q-pc" class="lab">Belum 100%!</div></div>
    <div id="q-qq" class="stamp kb">Dah pulih ke <b>belum?</b></div>
""", f"""
    tl.fromTo("#q-1", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.28, ease: "power3.out" }}, {r(max(0.02, t_hil - 0.35))});
    tl.fromTo("#q-ne", {{ opacity: 0, scale: 0.3, rotation: -40 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(3)" }}, {r(t_bukan - 0.05)});
    tl.fromTo("#q-2", {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.28, ease: "power3.out" }}, {r(t_bukan + 0.2)});
    tl.fromTo("#q-bar", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {r(t_pen - 0.5)});
    tl.fromTo("#q-fi", {{ scaleX: 0 }}, {{ scaleX: 0.62, duration: 0.7, ease: "power2.out" }}, {r(t_pen - 0.35)});
    tl.fromTo("#q-pc", {{ opacity: 0, x: 0 }}, {{ opacity: 1, x: 300, duration: 0.7, ease: "power2.out" }}, {r(t_pen - 0.35)});
    tl.to(["#q-1", "#q-2", "#q-ne", "#q-bar"], {{ opacity: 0, y: -20, duration: 0.2, ease: "power2.in" }}, {r(t_q - 0.2)});
    tl.fromTo("#q-qq", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {r(t_q + 0.05)});
    tl.fromTo("#q-qq b", {{ opacity: 0.25 }}, {{ opacity: 1, duration: 0.12 }}, {r(t_belum)});
    tl.to("#q-qq", {{ rotation: -2, duration: 0.08, yoyo: true, repeat: 3 }}, {r(t_belum + 0.05)});
    tl.to("#q-qq", {{ opacity: 0, duration: 0.15 }}, {r(b - a - 0.15)});
""")
T_HIL, T_BUKAN, T_PEN, T_Q, T_BELUM = wt("hilang."), wt("bukan", 1), wt("sepenuhnya"), wt("Untuk"), wt("belum")

# ================================================================== 9 CTA (seg 15): DATANG KE URBAN / LANGKAH PERTAMA
a, b = STARTS[15], BODY
t_dt, t_first = wt("datang", 1) - a, wt("first") - a
add("cta", a, b, """
    #c-1 { position: absolute; left: 132px; top: 300px; padding: 6px 20px 10px; font-size: 80px; white-space: nowrap; }
    #c-k { position: absolute; left: 132px; top: 300px; padding: 6px 16px; font-size: 28px; background: var(--ink); color: var(--y); opacity: 0; }
    #c-2 { position: absolute; left: 132px; top: 356px; padding: 6px 20px 10px; font-size: 92px; opacity: 0; white-space: nowrap; }
    #c-3 { position: absolute; left: 132px; top: 482px; padding: 4px 18px 8px; font-size: 64px; opacity: 0; white-space: nowrap; }
""", """
    <div id="c-1" class="stamp kb">Datang ke <span style="color: #FFD400;">Urban</span></div>
    <div id="c-k" class="lab">Langkah pertama</div>
    <div id="c-2" class="stamp yb">First assessment</div>
    <div id="c-3" class="stamp kb">+ konsultasi</div>
""", f"""
    tl.fromTo("#c-1", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.28, ease: "power3.out" }}, {r(t_dt - 0.1)});
    tl.to("#c-1", {{ opacity: 0, y: -20, duration: 0.18 }}, {r(t_first - 0.3)});
    tl.fromTo("#c-k", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.22 }}, {r(t_first - 0.12)});
    tl.fromTo("#c-2", {{ {IN} }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {r(t_first - 0.05)});
    tl.fromTo("#c-3", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "power3.out" }}, {r(wt("consultation") - a - 0.1)});
""")
T_DT, T_FIRST, T_CONS = wt("datang", 1), wt("first"), wt("consultation")

# ================================================================== END: TINDAKAN checklist + round PIP + contact
ITEMS = ["Bukan otot saja", "Cari punca sebenar", "Jangan banding pesakit", "Buat assessment dulu"]
T_TICK = [0.7 + 0.42 * k for k in range(len(ITEMS))]
add("endcard", BODY, TOTAL, """
    #e-bg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: #0E0E0E; }
    #e-h { position: absolute; left: 132px; top: 292px; font-size: 104px; color: var(--y); }
    #e-s { position: absolute; left: 136px; top: 402px; font-size: 28px; color: #9A9486; }
    .e-it { position: absolute; left: 132px; width: 560px; font-family: 'Anton', sans-serif; font-size: 46px; line-height: 56px; text-transform: uppercase; color: #5C584E; white-space: nowrap; }
    .e-bx { display: inline-block; position: relative; width: 40px; height: 40px; margin-right: 16px; vertical-align: -4px; border: 4px solid #5C584E; }
    .e-ck { position: absolute; left: 2px; top: -10px; width: 44px; height: 44px; }
    #e-pip { position: absolute; left: 640px; top: 590px; width: 270px; height: 270px; border-radius: 50%; overflow: hidden; border: 6px solid var(--y); }
    #e-pip video { position: absolute; left: -41px; top: -230px; width: 540px; height: 960px; object-fit: cover; }
    #e-brand { position: absolute; left: 132px; top: 900px; display: flex; align-items: center; gap: 18px; }
    #e-brand img { width: 92px; height: 88px; border-radius: 18px; }
    #e-brand span { font-size: 34px; font-weight: 800; line-height: 1.1; color: #fff; }
    #e-wa { position: absolute; left: 132px; top: 1030px; width: 772px; height: 104px; display: flex; align-items: center; justify-content: center; gap: 16px;
            font-family: 'Anton', sans-serif; font-size: 58px; letter-spacing: 0.02em; }
    #e-wa i { font-style: normal; font-family: 'Inter', sans-serif; font-weight: 800; font-size: 28px; letter-spacing: 0.14em; }
    #e-loc { position: absolute; left: 132px; top: 1162px; width: 772px; text-align: center; font-size: 28px; color: #C9C2AE; }
""", f"""
    <div id="e-bg"></div>
    <div id="e-h" class="stamp">Tindakan:</div>
    <div id="e-s" class="lab">Simpan &amp; ingat</div>
    {''.join(f'<div id="e-i{k}" class="e-it" style="top: {450 + k * 72}px;"><span id="e-b{k}" class="e-bx"><svg id="e-c{k}" class="e-ck" viewBox="0 0 44 44"><path d="M6 22 L18 34 L40 6" fill="none" stroke="#FFD400" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg></span>{it}</div>' for k, it in enumerate(ITEMS))}
    <div id="e-pip"><video id="e-v" class="clip" src="assets/footage/WA0047.mp4" data-start="0" data-duration="{END}" data-media-start="4.0" muted playsinline></video></div>
    <div id="e-brand"><img src="assets/logo_urban.png" alt=""><span>Urban Sports &amp;<br>Rehab Centre</span></div>
    <div id="e-wa" class="yb"><i>WhatsApp</i> 017-800 8083</div>
    <div id="e-loc" class="lab">Taman Mount Austin, JB</div>
""", "\n".join([
    '    tl.fromTo("#e-bg", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0);',
    '    tl.fromTo("#e-h", { opacity: 0, scale: 1.4 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", transformOrigin: "0% 50%" }, 0.15);',
    '    tl.fromTo("#e-s", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 0.35);',
    '    tl.fromTo(".e-it", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.2, stagger: 0.06 }, 0.35);',
    '    tl.fromTo("#e-pip", { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)" }, 0.4);'] +
    [x for k, tk in enumerate(T_TICK) for x in (
        f'    tl.fromTo("#e-c{k}", {{ opacity: 0, scale: 0.2 }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "back.out(3)" }}, {r(tk)});',
        f'    tl.to("#e-i{k}", {{ color: "#FFD400", duration: 0.12 }}, {r(tk)});',
        f'    tl.to("#e-b{k}", {{ borderColor: "#FFD400", duration: 0.12 }}, {r(tk)});')] +
    ['    tl.fromTo("#e-brand", { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, 2.05);',
     '    tl.fromTo("#e-wa", { opacity: 0, scale: 0.85 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, 2.2);',
     '    tl.fromTo("#e-loc", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 2.35);',
     '    tl.to("#e-wa", { scale: 1.04, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }, 2.7);']))

# ================================================================== CAPTIONS (yellow highlight box on the active word)
cap_html, cap_js = [], []
for k, g in enumerate(G):
    spans = " ".join(f'<span id="cw{k}_{j}" class="cw{" ky" if iskey(w["w"]) else ""}">{w["w"]}</span>' for j, w in enumerate(g["words"]))
    pos = f"bottom: {H - CAP_TOP_BOTTOM}px;" if g["top"] else f"top: {CAP_LOW_TOP}px;"
    cap_html.append(f'    <div id="cg{k}" class="cg" style="{pos}">{spans}</div>')
    cap_js.append(f'tl.fromTo("#cg{k}", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.1, ease: "power2.out" }}, {g["start"]});')
    for j, w in enumerate(g["words"]):
        cap_js.append(f'tl.set("#cw{k}_{j}", {{ backgroundColor: "#FFD400", color: "#0E0E0E", WebkitTextStrokeWidth: "0px", textShadow: "none" }}, {w["s"]});')
        cap_js.append(f'tl.set("#cw{k}_{j}", {{ backgroundColor: "rgba(255,212,0,0)", color: "{"#FFD400" if iskey(w["w"]) else "#ffffff"}", WebkitTextStrokeWidth: "7px", '
                      f'textShadow: "0 3px 10px rgba(0,0,0,0.9)" }}, {r(max(w["e"], w["s"] + 0.16))});')
    cap_js.append(f'tl.to("#cg{k}", {{ opacity: 0, duration: 0.08 }}, {r(g["end"] - 0.08)});')
    cap_js.append(f'tl.set("#cg{k}", {{ opacity: 0, visibility: "hidden" }}, {g["end"]});')
write(os.path.join(PROJ, "compositions", "captions.html"), scene("captions", BODY, """
    .cg { position: absolute; left: 112px; width: 812px; text-align: center; opacity: 0; line-height: 1.2; white-space: nowrap; transform-origin: 50% 50%; }
    .cw { display: inline-block; margin: 0 0.06em; padding: 0 10px 2px; font-size: 50px; font-weight: 900; color: #fff; border-radius: 6px;
          background-color: rgba(255,212,0,0); -webkit-text-stroke: 7px #0E0E0E; paint-order: stroke fill; text-shadow: 0 3px 10px rgba(0,0,0,0.9); }
    .cw.ky { color: var(--y); }
""", "\n".join(cap_html), "\n".join("    " + j for j in cap_js)))

# ================================================================== SFX
info = json.load(open(os.path.join(PROJ, "assets", "sfx_info.json")))
CUES = [("hf_impact-bass-1", T_HOOK - 0.05, 0.42), ("whoosh2", wt("pergi-pergi") - 0.35, 0.30), ("pop", T_TK, 0.36), ("pop", T_LH, 0.36),
        ("whoosh1", STARTS[2], 0.30), ("pop", T_URUT - 0.1, 0.38), ("swipe", T_TR - 0.05, 0.28), ("pop", T_BALIK - 0.1, 0.38),
        ("hf_whoosh-cinematic", T_BALIK + 0.15, 0.26),
        ("hf_impact-bass-2", T_LEGA - 0.08, 0.40),
        ("whoosh2", T_NAME - 0.1, 0.28), ("tick", T_17 - 0.45, 0.26), ("tick", T_17 - 0.3, 0.26), ("tick", T_17 - 0.15, 0.26), ("hf_ping", T_17 + 0.1, 0.30),
        ("whoosh1", STARTS[8] + 0.05, 0.30)] + [("click", tr, 0.40) for tr in T_RINGS] + [
        ("hf_sparkle", wt("semua", after=STARTS[9]), 0.24),
        ("pop", T_DISK, 0.32), ("hf_impact-bass-1", T_KEL - 0.06, 0.42), ("swipe", wt("urat") - 0.05, 0.24), ("hf_impact-bass-2", T_SEP - 0.06, 0.40),
        ("whoosh2", STARTS[11], 0.30), ("pop", T_JG - 0.05, 0.34)] + [("pop", x - 0.05, 0.34) for x in T_ABC] + [("hf_ping", T_ABC[2] + 0.15, 0.26),
        ("whoosh1", STARTS[13], 0.28), ("hf_ping", T_BUKAN - 0.05, 0.30), ("scribble", T_PEN - 0.35, 0.26), ("pop", T_Q + 0.05, 0.34),
        ("whoosh2", T_DT - 0.1, 0.30), ("whoosh1", T_FIRST - 0.1, 0.30), ("pop", T_FIRST - 0.05, 0.36), ("pop", T_CONS - 0.1, 0.34),
        ("hf_whoosh-cinematic", BODY, 0.34)] + [("click", BODY + tk, 0.40) for tk in T_TICK] + [("success", BODY + 2.2, 0.32)]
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

# ================================================================== ROOT: talking clips (voice) + B-roll
BROLL = [("WA0048", STARTS[11], STARTS[12], 1.0, (594, 780)), ("WA0047", T_FIRST - 0.08, BODY, 0.5, (350, 547))]
vids, js = [], []
for i, (clip, m0, d) in enumerate(SEGS):
    x0, y0, x1, _ = HEADS[i]
    ox, oy = (x0 + x1) // 2, y0
    vids.append(f'''      <div id="w{i}" class="vw" style="transform-origin: {ox}px {oy}px;">
        <video id="v{i}" class="clip" src="assets/footage/{clip}.mp4" data-start="{STARTS[i]}" data-duration="{d}" data-media-start="{m0}"
               data-track-index="0" data-has-audio="true" data-audio-group="voice" playsinline></video>
      </div>''')
    z = ZOOM[i]
    js.append(f'tl.fromTo("#w{i}", {{ scale: {z} }}, {{ scale: {r(z * 1.03)}, duration: {d}, ease: "none" }}, {STARTS[i]});')
for k, (clip, s0, s1, m0, (ox, oy)) in enumerate(BROLL):
    vids.append(f'''      <div id="wb{k}" class="vw" style="transform-origin: {ox}px {oy}px; z-index: 2;">
        <video id="vb{k}" class="clip" src="assets/footage/{clip}.mp4" data-start="{r(s0)}" data-duration="{r(s1 - s0)}" data-media-start="{m0}"
               data-track-index="{1 + k}" muted playsinline></video>
      </div>''')
    js.append(f'tl.fromTo("#wb{k}", {{ scale: 1.0 }}, {{ scale: 1.06, duration: {r(s1 - s0)}, ease: "none" }}, {r(s0)});')

mus_auto = {"version": 1, "lanes": [{"target": "volume", "points": [
    {"t": 0, "v": 0.22}, {"t": round(BODY - 0.1, 2), "v": 0.22}, {"t": round(BODY + 0.4, 2), "v": 0.7},
    {"t": round(TOTAL - 1.0, 2), "v": 0.7}, {"t": round(TOTAL - 0.05, 2), "v": 0.0}]}]}
hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
         f'data-track-index="{5 if n == "endcard" else 4}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {8 if n == "endcard" else 5};"></div>'
         for n, s, d in SC]
OVER = "" if CLEAN else f"""      <div id="scrim"></div>
      <img id="logo" class="clip" src="assets/logo_urban.png" alt="Urban Sports &amp; Rehab Centre" data-start="0" data-duration="{BODY}" data-track-index="3">
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{BODY}"
           data-track-index="6" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index: 6;"></div>
      <audio id="music" class="clip" src="assets/music/lofy.mp3" data-start="0" data-duration="{TOTAL}" data-media-start="0"
             data-volume="1" data-track-index="10" data-audio-group="music" data-fade-in="0.3"
             data-automation="{json.dumps(mus_auto).replace('"', '&quot;')}"></audio>
{chr(10).join(sfx_tags)}"""
if PREVIEW and not CLEAN:
    OVER += f'\n      <div id="wm" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="7" data-layout-ignore>PREVIEW</div>'

index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      {FONT_FACE}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0E0E0E; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; }}
      .vw {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 1; }}
      .vw video {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; object-fit: cover; }}
      #scrim {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; z-index: 3; pointer-events: none;
               background: linear-gradient(180deg, rgba(14,14,14,0.55) 0%, rgba(14,14,14,0.35) 18%, rgba(14,14,14,0.0) 31%); }}
      #logo {{ position: absolute; left: 119px; top: 234px; width: 56px; height: 53px; z-index: 7; border-radius: 12px; }}
      #wm {{ position: absolute; left: 560px; top: 1700px; z-index: 9; font: 800 44px Inter, sans-serif; color: rgba(255,255,255,0.45); letter-spacing: 0.2em; }}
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
print("wrote project:", TOTAL, "s,", len(G), "caption groups,", len(CUES), "sfx on", len(lanes_end), "lanes")
print("scenes", SC)

"""Skit "Sakit bahu asyik datang balik? Dry needling" (patient asks, therapist answers, Iron Man punchline).
Reel style as the earlier Urban reels: kinetic captions, chips above the heads, punch-in on whoever speaks,
SFX + music, Urban end card.
usage: python render_skit.py <raw_dir> <work_dir> <build_dir> <out.mp4> [--final]
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import (W, H, FPS, FINAL, px, chip, title, plain, place, pop, env, chunk_captions, layout_chunk, Reader, framed,  # noqa: E402
                 ease_out, ease_out_back, NAVY, YELLOW, RED, WHITE, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP)
import render_ref as R  # noqa: E402
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402  (duck only)
import skit_music as SKM  # noqa: E402

SR = 48000
PREFIX = "VID-20261125-"
END_CARD = 3.6
MAXGAP, PRE, POST = 0.35, 0.07, 0.14
GREEN, BLUE, AMBER = (40, 170, 90), (18, 150, 205), (245, 150, 30)
# faces measured by hand (profile faces defeat the Haar detector); x, y as fraction of the 720x1280 source
FACES = {"WA0013": {"P": (0.17, 0.42), "T": (0.77, 0.43)}, "WA0014": {"P": (0.17, 0.42), "T": (0.77, 0.43)},
         "WA0015": {"T": (0.28, 0.38), "P": (0.92, 0.39)}, "WA0016": {"T": (0.14, 0.31), "P": (0.89, 0.32)},
         "WA0017": {"T": (0.30, 0.30), "P": (0.92, 0.28)}}
# (line, speaker, clip, first word@t, last word@t, extra tail seconds)
LINES = [
    ("L1", "P", "WA0013", "saya@1.20", "kenapa?@6.93", 0.0),
    ("L2", "T", "WA0014", "mungkin@0.94", "needling?@4.11", 0.0),
    ("L3", "P", "WA0014", "dry@5.02", "lah.@6.28", 0.0),
    ("L4", "P", "WA0015", "oh@1.06", "ke?@2.83", 0.0),
    ("L5", "T", "WA0015", "oh@3.57", "otot.@10.52", 0.0),
    ("L6", "P", "WA0016", "so@2.00", "mana?@4.64", 0.0),
    ("L7", "T", "WA0016", "oh@5.02", "dulu.@10.97", 0.0),
    ("L8", "P", "WA0017", "oh,@0.80", "man.@3.30", 0.0),
    ("L9", "T", "WA0017", "kalau@4.47", "woman.@6.17", 0.9),
]
# caption text fixes (audio untouched); None = hide the word in captions
FIX = {("WA0013", "scrub"): None, ("WA0013", "waktu"): None, ("WA0013", "uruk"): "urut",
       ("WA0015", "meransang"): "merangsang", ("WA0016", "tu@4.40"): "ke"}
# stutters cut from the audio as well ("dah kira-kira dah datang balik" -> "dah datang balik")
DROP = {("WA0013", 5.97), ("WA0013", 6.09), ("WA0013", 6.27), ("WA0017", 2.62)}  # + "jadi iron macam Iron Man"
EMPH = {"bahu": (RED, WHITE), "sakit": (RED, WHITE), "urut": (AMBER, WHITE), "balik": (RED, WHITE), "trigger": (YELLOW, NAVY),
        "point": (YELLOW, NAVY), "dry": (BLUE, WHITE), "needling?": (BLUE, WHITE), "needling": (BLUE, WHITE), "jarum": (AMBER, WHITE),
        "ubat": (AMBER, WHITE), "bukan": (RED, WHITE), "halus": (GREEN, WHITE), "merangsang": (GREEN, WHITE), "ketegangan": (GREEN, WHITE),
        "sembuh": (YELLOW, NAVY), "punca": (GREEN, WHITE), "iron": (RED, WHITE), "man": (RED, WHITE), "woman": (RED, WHITE)}


def norm(w):
    return w.lower().strip(".,?!")


def main(raw, work, build, out_path):
    os.makedirs(build, exist_ok=True)
    import soundfile as sf
    K.EMPH = EMPH
    segs, words, f = [], [], 0
    for lid, spk, clip, a, b, tail in LINES:
        ws = R.load_words(work, clip)
        def idx(ref):
            txt, t = ref.rsplit("@", 1); t = float(t)
            c = [i for i, w in enumerate(ws) if norm(w["w"]) == norm(txt) and abs(w["s"] - t) < 0.4]
            assert c, (ref, [w["w"] for w in ws]); return c[0]
        ia, ib = idx(a), idx(b)
        keep = [i for i in range(ia, ib + 1) if (clip, round(ws[i]["s"], 2)) not in DROP]; pieces, cur = [], [keep[0]]
        for i in keep[1:]:
            if ws[i]["s"] - ws[cur[-1]]["e"] > MAXGAP or i != cur[-1] + 1:
                pieces.append(cur); cur = [i]
            else:
                cur.append(i)
        pieces.append(cur)
        for pi, p in enumerate(pieces):
            pe = ws[p[0] - 1]["e"] if p[0] > 0 else 0.0
            ns = ws[p[-1] + 1]["s"] if p[-1] + 1 < len(ws) else ws[p[-1]]["e"] + 2
            s_in = max(ws[p[0]]["s"] - PRE, (pe + ws[p[0]]["s"]) / 2, 0)
            s_out = min(ws[p[-1]]["e"] + POST, max((ws[p[-1]]["e"] + ns) / 2, ws[p[-1]]["e"] + 0.1), ns - 0.03)
            if pi == len(pieces) - 1 and tail:
                s_out = ws[p[-1]]["e"] + tail
            n = round((s_out - s_in) * FPS)
            segs.append({"line": lid, "spk": spk, "clip": clip, "in": s_in, "n": n, "o0": f / FPS, "o1": (f + n) / FPS})
            for i in p:
                w = ws[i]; t = w["w"].strip(); k1 = (clip, norm(t)); k2 = (clip, f"{norm(t)}@{w['s']:.2f}")
                rep = FIX.get(k2, FIX.get(k1, t)) if (k2 in FIX or k1 in FIX) else t
                if rep is None:
                    continue
                if rep.startswith("-") and words and words[-1]["src"][0] == clip:  # "Kadang" + "-kadang"
                    words[-1]["w"] += rep; words[-1]["e"] = f / FPS + w["e"] - s_in; continue
                if rep != t and t[-1] in ".,?":
                    rep += t[-1]
                words.append({"w": rep, "s": f / FPS + w["s"] - s_in, "e": f / FPS + w["e"] - s_in, "seg": lid, "src": (clip, w["s"])})
            f += n
    body = f; total = body + round(END_CARD * FPS); T = total / FPS
    caps = chunk_captions(words)
    LS = {}
    for s in segs:
        LS.setdefault(s["line"], [s["o0"], s["o1"]]); LS[s["line"]][1] = s["o1"]

    def A(line, txt, occ=1):
        c = [w for w in words if w["seg"] == line and norm(w["w"]) == txt]
        return c[occ - 1]["s"]

    # ---- graphics schedule: (t0, t1, row, builder)
    G = []
    def add(t0, t1, row, img):
        G.append((t0, t1, row, img))
    add(A("L1", "bahu") - 0.1, LS["L1"][1], 1, ("emoji", "\U0001F62B", "SAKIT BAHU", RED, WHITE))
    add(A("L1", "urut") - 0.1, LS["L1"][1], 2, ("emoji", "\U0001F486", "DAH URUT MACAM-MACAM", AMBER, WHITE))
    add(A("L1", "balik") - 0.05, LS["L1"][1], 3, ("emoji", "\U0001F501", "TAPI DATANG BALIK?", NAVY, WHITE))
    add(A("L2", "trigger") - 0.1, LS["L2"][1], 1, ("emoji", "\U0001F3AF", "TRIGGER POINT DALAM OTOT", YELLOW, NAVY))
    add(A("L2", "pernah") - 0.05, LS["L3"][1], 2, ("title", "DRY NEEDLING?", BLUE))
    add(A("L3", "jarum") - 0.1, LS["L3"][1], 3, ("emoji", "\U0001F489", "JARUM?!", AMBER, WHITE))
    add(A("L4", "jarum") - 0.1, LS["L4"][1], 1, ("emoji", "\U0001F489", "JARUM CUCUK...", AMBER, WHITE))
    add(A("L4", "ubat") - 0.1, LS["L4"][1], 2, ("emoji", "\U0001F48A", "MASUK UBAT?", AMBER, WHITE))
    add(A("L5", "bukan") - 0.05, LS["L5"][1], 1, ("chip", "BUKAN SUNTIK UBAT", RED, WHITE, "x"))
    steps = [("halus", "1  JARUM HALUS"), ("cucuk", "2  CUCUK DI OTOT"), ("merangsang", "3  RANGSANG OTOT"), ("kurangkan", "4  KURANG KETEGANGAN")]
    for k, (w, txt) in enumerate(steps):
        add(A("L5", w) - 0.08, LS["L5"][1], 0.475 + k * 0.044,  # below the therapist's chin
            ("chip", txt, WHITE, NAVY, None))
    add(A("L6", "sembuh") - 0.1, LS["L6"][1], 1, ("emoji", "\U0001F914", "TERUS SEMBUH?", YELLOW, NAVY))
    add(A("L7", "bukan") - 0.05, LS["L7"][1], 1, ("chip", "BUKAN TERUS SEMBUH", RED, WHITE, "x"))
    add(A("L7", "kenal") - 0.08, LS["L7"][1], 2, ("chip", "KENAL PASTI PUNCA", GREEN, WHITE, "check"))
    add(A("L7", "dry") - 0.08, LS["L7"][1], 3, ("chip", "DRY NEEDLING DULU", BLUE, WHITE, "check"))
    add(A("L8", "man") - 0.2, LS["L8"][1], 1, ("emoji", "\U0001F9BE", "JADI IRON MAN?", RED, WHITE))
    t_punch = A("L9", "woman") - 0.15
    add(t_punch, LS["L9"][1] + 0.01, 1, ("punch",))

    def make(spec):
        kind = spec[0]
        if kind == "emoji":
            return R.emoji_chip(spec[1], spec[2], spec[3], spec[4], 0.048)
        if kind == "chip":
            return chip(spec[1], 0.05, spec[2], spec[3], icon=spec[4])
        if kind == "title":
            return title(spec[1], 0.1, YELLOW, 0.011)
    ROWY = lambda r: H * (r if r < 1 else 0.09 + 0.075 * (r - 1))  # r < 1: absolute y fraction

    # ---- audio
    voice = np.zeros(int(T * SR) + SR, np.float32); fade = int(0.012 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
    ac = {}
    for s in segs:
        if s["clip"] not in ac:
            ac[s["clip"]] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(raw, f"{PREFIX}{s['clip']}.mp4"), "-ac", "1", "-ar", str(SR),
                                                         "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
        a = ac[s["clip"]]; i0 = int(round(s["in"] * SR)); p = a[i0:i0 + int(round(s["n"] / FPS * SR))].copy()
        p *= 0.45 / (np.percentile(np.abs(a[int(1 * SR):]), 99.5) + 1e-9)  # per-clip level match (same mic per clip)
        p[:fade] *= ramp; p[-fade:] *= ramp[::-1]; o = int(round(s["o0"] * SR)); voice[o:o + len(p)] += p
    mix = voice.copy()
    cues = [(0.0, "impact", 0.3)] + [(t0, "pop", 0.13) for t0, _, _, sp in G if sp[0] in ("emoji", "chip")]
    cues = [c for c in cues if True]
    cues += [(t0, "impact", 0.16) for t0, _, _, sp in G if sp[0] == "title"]
    cues += [(t_punch, "impact", 0.42), (t_punch + 0.05, "sparkle", 0.14), (A("L8", "man") - 0.2, "riser", 0.08)]
    cues += [(s["o0"] - 0.18, "swoosh", 0.09) for a_, s in zip(segs, segs[1:]) if a_["clip"] != s["clip"]]
    cues += [(body / FPS - 0.3, "whoosh", 0.18), (body / FPS + 0.35, "ding", 0.1)]
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * SR)); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    bed = MUSIC.duck(SKM.generate(T, LS["L9"][0], t_punch), voice, floor_db=-12.0)
    mix[:len(bed)] += bed * 0.15
    st = SKM.stab(); i0 = int(t_punch * SR); mix[i0:i0 + len(st)] += st[:len(mix) - i0] * 0.16  # "ta-da" on the punchline
    mix = mix[:int(T * SR)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), SR)

    # ---- assets
    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    big_logo = ul.resize((px(0.56), int(px(0.56) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
    badge = Image.new("RGBA", (px(0.15), int(px(0.13) * ul.height / ul.width) + px(0.02)), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, badge.width - 1, badge.height - 1], radius=px(0.016), fill=(255, 255, 255, 235))
    badge.alpha_composite(ul.resize((px(0.13), int(px(0.13) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA"), (px(0.01), px(0.01)))
    iron_woman = title("IRON WOMAN", 0.13, RED, 0.013)

    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "16" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp], stdin=subprocess.PIPE)
    last = None; rng = np.random.default_rng(4)
    for s in segs:
        rd = Reader(os.path.join(raw, f"{PREFIX}{s['clip']}.mp4"), s["in"], s["n"])
        fx, fy = FACES[s["clip"]][s["spk"]]
        for k in range(s["n"]):
            t = s["o0"] + k / FPS; prog = k / max(s["n"] - 1, 1)
            z = (1.28 if 0.15 < fx < 0.85 else 1.08) + 0.05 * ease_out(prog)  # face near the edge: zoom less so it stays in frame
            foc = (fx, fy)
            if t >= t_punch and s["line"] == "L9":  # punchline punch-in + shake
                q = min(1, (t - t_punch) / 0.1); z = 1.33 + 0.3 * q
                if t - t_punch < 0.25:
                    a_ = 0.01 * (1 - (t - t_punch) / 0.25); foc = (fx + rng.uniform(-a_, a_), fy + rng.uniform(-a_, a_))
            img = framed(rd.next(), z, foc, 0.42)
            last = img; frame = img.convert("RGBA")
            for t0, t1, row, sp in G:
                if t0 <= t < t1:
                    if sp[0] == "punch":
                        p = t - t0
                        place(frame, iron_woman, W / 2, H * 0.14, ease_out_back(p / 0.2))
                        place(frame, R.emoji("\U0001F602", px(0.16)), W * 0.82, H * 0.24, ease_out_back((p - 0.15) / 0.25))
                        place(frame, R.emoji("\U0001F4AA", px(0.14)), W * 0.18, H * 0.24, ease_out_back((p - 0.22) / 0.25))
                        continue
                    a_ = min(1, (t1 - t) / 0.1)
                    place(frame, make(sp), W / 2, ROWY(row), pop(t, t0), a_)
            for c in caps:
                if c["s"] <= t < c["e"]:
                    imgs, pos = layout_chunk(c)
                    for kk, w in enumerate(c["words"]):
                        if w["s"] <= t + 0.02:
                            place(frame, imgs[kk], pos[kk][0], pos[kk][1], 0.6 + 0.4 * ease_out_back((t - w["s"]) / 0.12))
                    break
            place(frame, badge, px(0.03), px(0.03), 1, 1, anchor="topleft")
            if not FINAL:
                wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB); place(frame, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
            ff.stdin.write(frame.convert("RGB").tobytes())
        rd.close()
    for k in range(total - body):
        p = k / FPS; frame = last.convert("RGBA")
        rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
        if rad < math.hypot(W, H) * 0.55:
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([W / 2 - rad, H / 2 - rad, W / 2 + rad, H / 2 + rad], fill=255)
            frame.paste(Image.new("RGBA", (W, H), logo_bg + (255,)), (0, 0), m)
        else:
            frame = Image.new("RGBA", (W, H), logo_bg + (255,))
        place(frame, big_logo, W / 2, H * 0.28, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
        place(frame, plain("Sakit bahu asyik datang balik?", 0.054, NAVY, K.FB), W / 2, H * 0.53, 1, ease_out((p - 0.5) / 0.3))
        place(frame, plain("Tanya kami tentang dry needling.", 0.042, (70, 90, 110)), W / 2, H * 0.58, 1, ease_out((p - 0.65) / 0.3))
        place(frame, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.67, pop(p, 0.9, 0.35) * (1 + 0.035 * math.sin(max(p - 1.3, 0) * 5.5)))
        place(frame, plain("Taman Mount Austin, Johor Bahru", 0.034, (90, 105, 120)), W / 2, H * 0.74, 1, ease_out((p - 1.2) / 0.3))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB); place(frame, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    json.dump({"segments": segs, "captions": [" ".join(w["w"] for w in c["words"]) for c in caps]}, open(os.path.join(build, "timeline.json"), "w"), indent=0)
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "|", [(l, round(v[0], 2), round(v[1], 2)) for l, v in LS.items()])


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:4])

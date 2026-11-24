"""Reel "Tidur atas sofa = sakit leher & belakang?" in the same reference style as the stroke reel
(huzeifastudio CapCut 'EDITED' look): white caption pills, jump-cut zooms, emoji cards, title behind the person,
green full-screen insert, blur transitions; plus a J-cut hook (voice over the bad-posture shot), pain B-roll,
correct-sleep demo with a checklist and a wrong-vs-right split screen.
usage: python render_sofa.py <raw_dir> <work_dir> <seg_model.tflite> <build_dir> <out.mp4> [--final]
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import W, H, FPS, FINAL, px, chip, plain, place, pop, Reader, framed, ease_out, ease_out_back, NAVY, YELLOW, RED, WHITE, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP  # noqa: E402
import render_ref as R  # noqa: E402  (caption_pill, emoji, emoji_chip, collage_word, grunge_bg, Seg, load_words)
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

SR = 48000
PREFIX = "VID-20261124-"
END_CARD = 3.6
GREEN_OK = (40, 175, 90)
# kind: talk (video+audio same clip) | jcut (video v@vin, audio a@ain) | broll (video only) | split (two videos stacked)
SEGS = [
    dict(id="hook", kind="jcut", v="WA0017", vin=0.8, a="WA0017", ain=7.38, aout=10.36, focus=(0.42, 0.42), zoom=(1.0, 1.14)),
    dict(id="sakit", kind="talk", v="WA0017", ain=10.62, aout=13.30, focus=(0.525, 0.43)),
    dict(id="tengok1", kind="talk", v="WA0017", ain=13.28, aout=13.92, focus=(0.525, 0.43)),
    dict(id="pain1", kind="broll", v="WA0018", vin=1.2, dur=3.4, focus=(0.42, 0.42), zoom=(1.05, 1.15)),
    dict(id="pain2", kind="broll", v="WA0018", vin=5.6, dur=2.0, focus=(0.5, 0.4), zoom=(1.1, 1.18)),
    dict(id="tanya", kind="talk", v="WA0019", ain=1.75, aout=5.40, focus=(0.5, 0.48), fy=0.47),
    dict(id="tengok2", kind="talk", v="WA0019", ain=5.58, aout=6.45, focus=(0.5, 0.48), fy=0.47),
    dict(id="demo", kind="broll", v="WA0019", vin=8.2, dur=3.5, focus=(0.5, 0.5), zoom=(1.05, 1.14)),
    dict(id="split", kind="split", top=("WA0017", 2.0), bot=("WA0019", 9.2), dur=2.3),
    dict(id="cta", kind="talk", v="WA0020", ain=1.15, aout=4.85, focus=(0.523, 0.41)),
]
ZOOMS = (1.06, 1.3)          # jump-cut zoom pair for talking segments (wide, tight)
WIDE_SHOT = {"WA0019": 1.55}  # WA0019 is a far shot: multiply its zooms


def main(raw, work, model, build, out_path):
    os.makedirs(build, exist_ok=True)
    import soundfile as sf
    path = lambda c: os.path.join(raw, f"{PREFIX}{c}.mp4")
    # ---- timeline + words
    words, f = [], 0
    for s in SEGS:
        if s["kind"] in ("talk", "jcut"):
            s["dur"] = s["aout"] - s["ain"]
            if s["kind"] == "talk":
                s["vin"] = s["ain"]; s["a"] = s["v"]
            for w in R.load_words(work, s["a"]):
                if s["ain"] - 0.02 <= w["s"] and w["e"] <= s["aout"] + 0.05 and w["w"].lower().strip(".,?") not in ("ok", "okay"):
                    words.append({"w": w["w"], "s": f / FPS + w["s"] - s["ain"], "e": f / FPS + w["e"] - s["ain"], "seg": s["id"]})
        s["n"] = round(s["dur"] * FPS); s["o0"] = f / FPS; s["o1"] = (f + s["n"]) / FPS; f += s["n"]
    body = f; total = body + round(END_CARD * FPS); T = total / FPS
    S = {s["id"]: s for s in SEGS}

    def A(seg, txt, occ=1):
        c = [w for w in words if w["seg"] == seg and w["w"].lower().strip(".,?") == txt]
        return c[occ - 1]["s"]

    # caption pills (2-4 words), stay until the next starts
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w); nx = words[i + 1] if i + 1 < len(words) else None
        if nx is None or len(cur) >= 4 or len(" ".join(x["w"] for x in cur)) >= 20 or w["w"][-1] in ".,?" or nx["seg"] != w["seg"] or nx["s"] - w["e"] > 0.25:
            chunks.append(cur); cur = []
    caps = []
    for i, c in enumerate(chunks):
        e = c[-1]["e"] + 0.25
        if i + 1 < len(chunks) and chunks[i + 1][0]["seg"] == c[0]["seg"]:
            e = max(c[-1]["e"], chunks[i + 1][0]["s"])
        e = min(e, S[c[0]["seg"]]["o1"])
        caps.append((c[0]["s"], e, " ".join(x["w"].strip(".,") for x in c).lower(), i))

    def talk_zoom(t, s):
        k = max([c[3] for c in caps if c[0] <= t and c[1] > s["o0"]] or [0])
        z = ZOOMS[k % 2]
        return z * WIDE_SHOT.get(s["v"], 1.0)

    # ---- graphic timings
    t_leher, t_bel = A("sakit", "leher"), A("sakit", "belakang")
    t_cara, t_betul = A("tanya", "cara"), A("tanya", "betul")
    BEHIND = (t_cara - 0.1, S["tanya"]["o1"])
    p1, p2, demo, split = S["pain1"], S["pain2"], S["demo"], S["split"]
    CHECKS = [("BARING TERLENTANG", demo["o0"] + 0.35), ("BANTAL SOKONG LEHER", demo["o0"] + 1.3), ("BANTAL BAWAH LUTUT", demo["o0"] + 2.25)]
    t_follow = A("cta", "follow")
    INSERT = (t_follow - 0.05, t_follow + 1.05)
    BLURS = [s["o0"] for a, s in zip(SEGS, SEGS[1:]) if a.get("v") != s.get("v") or s["kind"] in ("broll", "split") or a["kind"] in ("broll", "split")]

    # ---- audio
    voice = np.zeros(int(T * SR) + SR, np.float32); fade = int(0.012 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
    acache = {}
    for s in SEGS:
        if s["kind"] not in ("talk", "jcut"):
            continue
        if s["a"] not in acache:
            acache[s["a"]] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path(s["a"]), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                                          capture_output=True, check=True).stdout, np.float32)
        a = acache[s["a"]]; i0 = int(round(s["ain"] * SR)); p = a[i0:i0 + int(round(s["n"] / FPS * SR))].copy()
        p *= 0.45 / (np.percentile(np.abs(p), 99.5) + 1e-9); p[:fade] *= ramp; p[-fade:] *= ramp[::-1]
        o = int(round(s["o0"] * SR)); voice[o:o + len(p)] += p
    mix = voice.copy()
    cues = [(0.0, "impact", 0.32), (t_leher - 0.05, "pop", 0.16), (t_bel - 0.05, "pop", 0.16), (p1["o0"] + 0.3, "impact", 0.2),
            (p1["o0"] + 0.35, "pop", 0.14), (p2["o0"] + 0.1, "pop", 0.14), (BEHIND[0], "impact", 0.2), (demo["o0"] - 0.1, "sparkle", 0.12),
            (split["o0"], "whoosh", 0.16), (split["o0"] + 0.35, "tick", 0.16), (split["o0"] + 0.75, "ding", 0.14), (INSERT[0], "ding", 0.13),
            (body / FPS - 0.3, "whoosh", 0.18), (body / FPS + 0.35, "ding", 0.1)]
    cues += [(t, "tick", 0.16) for _, t in CHECKS]
    cues += [(t0 - 0.18, "whoosh", 0.12) for t0 in BLURS]
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * SR)); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    bed = MUSIC.duck(MUSIC.generate(T, 0.0), voice, floor_db=-11.0)
    mix[:len(bed)] += bed * 0.15
    mix = mix[:int(T * SR)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), SR)

    # ---- assets
    seg_model = R.Seg(model)
    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    big_logo = ul.resize((px(0.56), int(px(0.56) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
    badge = Image.new("RGBA", (px(0.15), int(px(0.13) * ul.height / ul.width) + px(0.02)), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, badge.width - 1, badge.height - 1], radius=px(0.016), fill=(255, 255, 255, 235))
    badge.alpha_composite(ul.resize((px(0.13), int(px(0.13) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA"), (px(0.01), px(0.01)))
    tt1 = K.title("CARA TIDUR", 0.14, WHITE, 0.0); tt2 = K.title("YANG BETUL", 0.14, YELLOW, 0.0)

    def label(text, col):
        f_ = K.font(R.FB, px(0.05)); l, t, r, b = f_.getbbox(text); pad = px(0.02)
        im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=px(0.015), fill=col); d.text((pad - l, pad - t), text, font=f_, fill=WHITE)
        return K.shadowed(im)

    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "16" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp], stdin=subprocess.PIPE)
    last = None
    for s in SEGS:
        if s["kind"] == "split":
            rt, rb = Reader(path(s["top"][0]), s["top"][1], s["n"]), Reader(path(s["bot"][0]), s["bot"][1], s["n"])
        else:
            rd = Reader(path(s["v"]), s["vin"], s["n"])
        for k in range(s["n"]):
            t = s["o0"] + k / FPS; prog = k / max(s["n"] - 1, 1)
            if s["kind"] == "split":
                half_h = H // 2
                def half(img, z):
                    full = framed(img, z, (0.45, 0.5), 0.5)
                    y0 = int(H * 0.25); return full.crop((0, y0, W, y0 + half_h))
                img = Image.new("RGB", (W, H), (0, 0, 0))
                off = int(W * (1 - ease_out(prog / 0.18)))
                img.paste(half(rt.next(), 1.3), (-off, 0)); img.paste(half(rb.next(), 1.3), (off, half_h))
                ImageDraw.Draw(img).rectangle([0, half_h - px(0.006), W, half_h + px(0.006)], fill=WHITE)
            else:
                src = rd.next()
                if s["kind"] == "talk":
                    z = talk_zoom(t, s)
                else:
                    z = s["zoom"][0] + (s["zoom"][1] - s["zoom"][0]) * ease_out(prog)
                img = framed(src, z, s["focus"], s.get("fy", 0.42))
                if BEHIND[0] <= t < BEHIND[1] and s["id"] == "tanya":
                    m = seg_model.person(img); p = t - BEHIND[0]
                    bg = R.grunge_bg().convert("RGBA")
                    place(bg, tt1, W / 2, H * 0.17, ease_out_back(p / 0.25)); place(bg, tt2, W / 2, H * 0.265, ease_out_back((p - 0.12) / 0.25))
                    img = Image.composite(img, bg.convert("RGB"), m)
            for t0 in BLURS:
                dt = abs(t - t0)
                if dt < 0.16:
                    img = img.filter(ImageFilter.GaussianBlur(px(0.03) * (1 - dt / 0.16)))
            last = img; frame = img.convert("RGBA")
            # ---- graphics
            if s["id"] == "hook":
                place(frame, R.emoji_chip("\U0001F6CB\uFE0F", "SUKA TIDUR ATAS SOFA?", RED, WHITE, 0.05), W / 2, H * 0.13, pop(t, 0.15), 1 if t > 0.15 else 0)
            if s["id"] in ("sakit", "tengok1"):
                if t >= t_leher - 0.05:
                    place(frame, R.emoji_chip("\U0001F623", "SAKIT LEHER", RED, WHITE), W / 2, H * 0.12, pop(t, t_leher - 0.05))
                if t >= t_bel - 0.05:
                    place(frame, R.emoji_chip("\U0001F62B", "SAKIT BELAKANG", RED, WHITE), W / 2, H * 0.2, pop(t, t_bel - 0.05))
            if s["id"] == "pain1":
                place(frame, R.emoji_chip("\U0001F623", "BANGUN TIDUR... LEHER SAKIT", (25, 25, 28), WHITE, 0.044), W / 2, H * 0.12, pop(t, s["o0"] + 0.3), 1 if t > s["o0"] + 0.3 else 0)
            if s["id"] == "pain2":
                place(frame, R.emoji_chip("\U0001F62B", "BELAKANG PUN SAKIT", (25, 25, 28), WHITE, 0.048), W / 2, H * 0.12, pop(t, s["o0"] + 0.1), 1 if t > s["o0"] + 0.1 else 0)
            if s["id"] == "demo":
                place(frame, R.emoji_chip("\U0001F6CC", "CARA TIDUR YANG BETUL", GREEN_OK, WHITE, 0.046), W / 2, H * 0.12, pop(t, s["o0"]))
                for k2, (txt, t0) in enumerate(CHECKS):
                    if t >= t0:
                        place(frame, chip(txt, 0.046, WHITE, NAVY, icon="check"), W / 2, H * (0.195 + 0.068 * k2), pop(t, t0))
            if s["id"] == "split":
                if t >= s["o0"] + 0.35:
                    lb = label("×  SOFA", RED); place(frame, lb, W - px(0.04) - lb.width / 2, H * 0.06, pop(t, s["o0"] + 0.35))
                if t >= s["o0"] + 0.75:
                    lb = label("✓  CARA BETUL", GREEN_OK); place(frame, lb, W - px(0.04) - lb.width / 2, H * 0.56, pop(t, s["o0"] + 0.75))
            if s["id"] == "cta" and t < A("cta", "follow") - 0.05:
                place(frame, R.icon_card("❓", "ADA SOALAN?"), W / 2, H * 0.14, pop(t, s["o0"] + 0.1, 0.2), 1 if t > s["o0"] + 0.1 else 0)
            if INSERT[0] <= t < INSERT[1]:
                p = t - INSERT[0]; g = Image.new("RGBA", (W, H), (32, 150, 92, 255))
                place(g, R.emoji("\U0001F514", px(0.32)), W / 2, H * 0.4, ease_out_back(p / 0.25))
                place(g, R.collage_word("FOLLOW", 0.13, [(235, 60, 60), (250, 200, 50), (40, 40, 40)]), W / 2, H * 0.58, ease_out_back((p - 0.08) / 0.25))
                place(g, plain("kami di TikTok", 0.05, WHITE, K.FB), W / 2, H * 0.68, 1, ease_out((p - 0.2) / 0.2))
                frame = g
            elif s["kind"] in ("talk", "jcut"):
                for c0, c1, txt, _ in caps:
                    if c0 <= t < c1:
                        place(frame, R.caption_pill(txt), W / 2, H * 0.635, 0.92 + 0.08 * ease_out_back((t - c0) / 0.12)); break
            place(frame, badge, px(0.03), px(0.03), 1, 1, anchor="topleft")
            if not FINAL:
                wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB); place(frame, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
            ff.stdin.write(frame.convert("RGB").tobytes())
        if s["kind"] == "split":
            rt.close(); rb.close()
        else:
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
        place(frame, plain("Selalu sakit leher & belakang?", 0.054, NAVY, K.FB), W / 2, H * 0.53, 1, ease_out((p - 0.5) / 0.3))
        place(frame, plain("Jumpa fisioterapi kami.", 0.042, (70, 90, 110)), W / 2, H * 0.58, 1, ease_out((p - 0.65) / 0.3))
        place(frame, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.67, pop(p, 0.9, 0.35) * (1 + 0.035 * math.sin(max(p - 1.3, 0) * 5.5)))
        place(frame, plain("Taman Mount Austin, Johor Bahru", 0.034, (90, 105, 120)), W / 2, H * 0.74, 1, ease_out((p - 1.2) / 0.3))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB); place(frame, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    json.dump({"segments": SEGS, "captions": caps}, open(os.path.join(build, "timeline.json"), "w"), indent=0, default=str)
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "|", [(s["id"], round(s["o0"], 2), round(s["o1"], 2)) for s in SEGS])


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:5])

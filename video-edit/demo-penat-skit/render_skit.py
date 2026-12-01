"""Funny content: "POV: Bila kena tunjuk exercise susah kat pesakit" (text in Malay).

Follows the client's reference reel (VID-20261201-WA0014, screen recording of another clinic's reel):
patient gets it wrong -> "That wasn't it. No, no, no. Let me demonstrate." -> therapist demos ("Pop, jump, side, side")
-> "Good?" -> therapist walks off exhausted, drinks water, collapses. One POV caption on top the whole time.
Our raw clips have no usable speech (mouthing + background chatter), so the dialogue is overlay text.
Added: step words on the demo, a draining "TENAGA THERAPIST" battery, K.O. stamp, SFX, music, end card.

usage: python render_skit.py <raw_dir> <build_dir> <out.mp4> [--final] [--music] [--seg=selfie_multiclass.tflite] [--audit]
"""
import math, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import (W, H, FPS, FINAL, px, chip, plain, place, pop, Reader, framed, ease_out, ease_out_back,  # noqa: E402
                 NAVY, WHITE, RED, YELLOW, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP)
import sfx as SFX  # noqa: E402
import skit_music as MUS  # noqa: E402

PREFIX = "VID-20261201-"
FBD = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
SR = 48000
WITH_MUSIC = "--music" in sys.argv  # default: SFX only, client adds their own background music
CAPTION = "POV: Bila kena tunjuk exercise susah kat pesakit"
# (clip, src_in, src_out, speed, zoom, focus(x, y), [(t0, t1, text, style)], battery (from, to) or None)
#   style "say" = dialogue (white, outline), "step" = demo cue (big yellow pop)
SHOTS = [
    ("WA0015", 33.0, 38.6, 1.25, 1.10, (0.50, 0.42), [(3.1, 9, "Bukan macam tu...", "say")], None),
    ("WA0015", 38.6, 41.0, 1.00, 1.10, (0.55, 0.42), [(0.05, 9, "Tak, tak, tak. Meh saya tunjuk.", "say")], None),
    ("WA0015", 41.0, 48.5, 1.50, 1.10, (0.45, 0.42), [(0.35, 1.5, "NAIK!", "step"), (1.5, 2.65, "TAHAN!", "step"),
                                                       (2.65, 3.8, "TURUN!", "step"), (3.8, 9, "ULANG!", "step")], None),
    ("WA0015", 48.5, 50.0, 1.00, 1.10, (0.45, 0.42), [(0.1, 9, "Faham?", "say")], None),
    ("WA0015", 50.0, 51.8, 1.00, 1.04, (0.50, 0.40), [], (100, 15)),  # ends before his head walks up into the caption
    ("WA0016", 0.3, 2.6, 1.30, 1.04, (0.50, 0.40), [], (15, 8)),
    ("WA0016", 3.4, 6.3, 1.60, 1.04, (0.50, 0.40), [], (8, 5)),
    ("WA0016", 6.4, 9.4, 1.00, 1.04, (0.55, 0.40), [(0.3, 9, "Sekejap... nak minum air...", "say")], (5, 3)),
    ("WA0020", 0.3, 4.0, 1.00, 1.00, (0.50, 0.45), [], (3, 1)),
]
COLLAPSE = 2.55     # seconds into the last shot when he lands on the bed
KO_HOLD = 1.1
END_CARD = 3.0
CAP_Y = 0.105
SAY_Y = 0.60
STEP_Y = 0.62
BAT_Y = 0.80


def wrap(text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if f.getlength(t) > maxw and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    return lines + [cur]


def outline_text(text, size, fill=WHITE, maxw=0.88):
    f = K.font(FBD, px(size)); sw = max(2, px(size * 0.085)); lines = wrap(text, f, W * maxw)
    lh = int(px(size) * 1.2)
    img = Image.new("RGBA", (W, lh * len(lines) + 2 * sw + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        d.text((W / 2, sw + 4 + i * lh + lh / 2), ln, font=f, fill=fill, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))
    return img


def step_word(text):
    f = K.font(K.FB, px(0.12)); sw = max(3, px(0.012))
    l, t, r, b = f.getbbox(text, stroke_width=sw)
    img = Image.new("RGBA", (r - l + 10, b - t + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.text((5 - l, 5 - t), text, font=f, fill=YELLOW, stroke_width=sw, stroke_fill=(0, 0, 0))
    return img.rotate(-4, expand=True, resample=Image.BICUBIC)


def battery(level):
    """'TENAGA THERAPIST' label + battery that goes green -> amber -> red."""
    bw, bh = px(0.42), px(0.11); pad = px(0.012); lw = max(3, px(0.008))
    lab = K.font(K.FB, px(0.038)); pct = K.font(K.FB, px(0.05))
    img = Image.new("RGBA", (bw + px(0.04) + 4, bh + px(0.065)), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.text((bw / 2, px(0.02)), "TENAGA THERAPIST", font=lab, fill=WHITE, anchor="mm", stroke_width=max(2, px(0.004)), stroke_fill=(0, 0, 0))
    y0 = px(0.05)
    d.rounded_rectangle([0, y0, bw, y0 + bh], radius=px(0.02), fill=(20, 24, 32, 200), outline=WHITE, width=lw)
    d.rounded_rectangle([bw + 2, y0 + bh * 0.3, bw + px(0.03), y0 + bh * 0.7], radius=px(0.008), fill=WHITE)
    col = (58, 190, 80) if level > 50 else ((245, 170, 30) if level > 20 else (232, 52, 52))
    fw = max(0, (bw - 2 * pad - 2 * lw) * level / 100)
    if fw > 2:
        d.rounded_rectangle([lw + pad, y0 + lw + pad, lw + pad + fw, y0 + bh - lw - pad], radius=px(0.012), fill=col)
    d.text((bw / 2, y0 + bh / 2), f"{int(round(level))}%", font=pct, fill=WHITE, anchor="mm", stroke_width=max(2, px(0.004)), stroke_fill=(0, 0, 0))
    return img


def ko_stamp():
    f = K.font(K.FB, px(0.16)); l, t, r, b = f.getbbox("K.O."); pw, ph = px(0.05), px(0.03); lw = max(3, px(0.01))
    w, h = r - l + 2 * pw, b - t + 2 * ph
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.025), fill=(232, 52, 52, 240), outline=WHITE, width=lw)
    d.text((pw - l, ph - t), "K.O.", font=f, fill=WHITE)
    return K.shadowed(img.rotate(-8, expand=True, resample=Image.BICUBIC))


def main(raw, build, out_path, seg_model=None, audit=False):
    os.makedirs(build, exist_ok=True); os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    plan, f0 = [], 0
    for sh in SHOTS:
        n = round((sh[2] - sh[1]) / sh[3] * FPS); plan.append(sh + (n, f0)); f0 += n
    body = f0; hold = round(KO_HOLD * FPS); total = body + hold + round(END_CARD * FPS); T = total / FPS
    cap = outline_text(CAPTION, 0.058)
    imgs = {}
    for p in plan:
        for _, _, s, st in p[6]:
            imgs[s] = outline_text(s, 0.062) if st == "say" else step_word(s)
    ko = ko_stamp()

    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    big_logo = ul.resize((px(0.55), int(px(0.55) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
    badge = Image.new("RGBA", (px(0.15), int(px(0.13) * ul.height / ul.width) + px(0.02)), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, badge.width - 1, badge.height - 1], radius=px(0.018), fill=(255, 255, 255, 235))
    badge.alpha_composite(ul.resize((px(0.13), int(px(0.13) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA"), (px(0.01), px(0.01)))

    seg = None
    if seg_model:
        sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
        from render_short import HeadSeg  # noqa: E402
        seg = HeadSeg(seg_model)
    hits, events = [], []
    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "16" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
                          + enc + [tmp], stdin=subprocess.PIPE)

    def wm(fr):
        if not FINAL:
            w_ = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
            place(fr, w_, W - px(0.04) - w_.width, H - px(0.06), anchor="topleft")

    def write(fr, clean, fi):
        wm(fr)
        if seg is not None and audit and fi % 3 == 0:
            m = seg.head_mask(clean)
            diff = np.abs(np.asarray(fr.convert("RGB"), np.int16) - np.asarray(clean, np.int16)).sum(-1) > 24
            o = int((diff & m).sum())
            if o > 0.002 * max(1, int(m.sum())):
                hits.append((round(fi / FPS, 2), round(o / max(1, int(m.sum())), 3)))
                fr.convert("RGB").save(os.path.join(build, f"audit_{fi:04d}.png"))
        ff.stdin.write(fr.convert("RGB").tobytes())

    def common(fr, t_abs):
        fr.alpha_composite(cap, (0, int(H * CAP_Y)))
        place(fr, badge, px(0.03), px(0.03), 1, 1, anchor="topleft")

    last, bat_level = None, 100
    for i, (clip, s_in, s_out, speed, z, foc, lines, bat, n, start) in enumerate(plan):
        ts = start / FPS
        if i:
            events.append((ts - 0.1, "swoosh", 0.35))
        for t0, _, s, st in lines:
            events.append((ts + t0 + 0.02, "ding" if st == "step" else "pop", 0.22 if st == "step" else 0.35))
        if bat and bat[0] == 100:
            events += [(ts + 0.1, "riser", 0.25)]
        if bat:  # descending beeps while the battery drains
            for k in range(int(n / FPS / 0.7) + 1):
                events.append((ts + 0.2 + 0.7 * k, "lowbeep", 0.22))
        if i == len(plan) - 1:
            events.append((ts + COLLAPSE, "impact", 0.7))
        need = int(math.ceil(n * speed)) + 2
        rd = Reader(os.path.join(raw, f"{PREFIX}{clip}.mp4"), s_in, need)
        cur, got = None, 0
        for k in range(n):
            want = int(round(k * speed))  # monotonic: keep only the newest decoded frame
            while got <= want:
                cur = rd.next(); got += 1
            t = k / FPS
            last = framed(cur, z * (1 + 0.015 * k / n), foc)
            fr = last.convert("RGBA")
            common(fr, ts + t)
            for t0, t1, s, st in lines:
                if t0 <= t < t1:
                    if st == "say":
                        place(fr, imgs[s], W / 2, H * SAY_Y, 0.85 + 0.15 * ease_out_back((t - t0) / 0.2), ease_out((t - t0) / 0.08))
                    else:
                        place(fr, imgs[s], W / 2, H * STEP_Y, 0.4 + 0.6 * ease_out_back((t - t0) / 0.22), ease_out((t - t0) / 0.06))
            if bat:
                bat_level = bat[0] + (bat[1] - bat[0]) * min(1, t / (n / FPS))
                place(fr, battery(bat_level), W / 2, H * BAT_Y, pop(t, 0, 0.3) if bat[0] == 100 else 1, 1)
            write(fr, last, start + k)
        rd.close()
    # K.O. freeze
    events += [(body / FPS + 0.02, "impact", 0.45)]
    for k in range(hold):
        t = k / FPS
        fr = last.convert("RGBA"); common(fr, 0)
        place(fr, ko, W / 2, H * 0.55, 1.8 - 0.8 * ease_out(t / 0.16), ease_out(t / 0.06))
        place(fr, battery(0), W / 2, H * BAT_Y, 1, 1)
        write(fr, last, body + k)
    e0 = body + hold
    events += [(e0 / FPS + 0.02, "whoosh", 0.4), (e0 / FPS + 0.55, "ding", 0.35), (e0 / FPS + 1.15, "pop", 0.4)]
    for k in range(total - e0):
        p = k / FPS
        fr = last.convert("RGBA")
        rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
        if rad < math.hypot(W, H) * 0.55:
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([W / 2 - rad, H / 2 - rad, W / 2 + rad, H / 2 + rad], fill=255)
            fr.paste(Image.new("RGBA", (W, H), logo_bg + (255,)), (0, 0), m)
        else:
            fr = Image.new("RGBA", (W, H), logo_bg + (255,))
        place(fr, big_logo, W / 2, H * 0.3, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
        place(fr, plain("Exercise susah? Kami tunjuk", 0.05, NAVY, K.FB), W / 2, H * 0.545, 1, ease_out((p - 0.45) / 0.3))
        place(fr, plain("step by step sampai anda faham.", 0.05, NAVY, K.FB), W / 2, H * 0.585, 1, ease_out((p - 0.6) / 0.3))
        place(fr, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.68, pop(p, 1.0, 0.35) * (1 + 0.035 * math.sin(max(p - 1.4, 0) * 5.5)))
        wm(fr)
        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()

    n_s = int(T * SR) + SR
    bank = dict(SFX.BANK); bank["lowbeep"] = lambda: SFX.pop(620, 300)
    collapse_t = plan[-1][9] / FPS + COLLAPSE
    mus = MUS.groove(n_s, 0.0, collapse_t, 0.0)
    i0 = int(collapse_t * SR); g = int(0.05 * SR); mus[i0 - g:i0] *= np.linspace(1, 0, g); mus[i0:] = 0
    mus2 = MUS.groove(n_s, e0 / FPS + 0.3, T, e0 / FPS + 0.3)
    music = 0.42 * (mus + 0.8 * mus2) / (np.max(np.abs(mus)) + 1e-9)
    fx = np.zeros(n_s)
    for t0, name, gain in events:
        x = bank[name](); a = int(max(t0, 0) * SR); fx[a:a + len(x)] += gain * x[:max(0, n_s - a)]
    music, fx = music[:int(T * SR)], fx[:int(T * SR)]
    fo = int(0.8 * SR); music[-fo:] *= np.linspace(1, 0, fo)
    import soundfile as sf
    full = os.path.join(build, "mix_full.wav")
    sf.write(full, np.stack([music + fx] * 2, 1).astype(np.float32), SR)
    if WITH_MUSIC:
        mix, af = music + fx, "loudnorm=I=-14:TP=-1.5:LRA=11"
    else:
        # SFX only (client adds their own music in-app). Keep the SFX at exactly the level they had in the
        # music mix: apply the same gain loudnorm would have given the full mix, then a peak limiter.
        meas = subprocess.run(["ffmpeg", "-i", full, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", meas)[-1])
        mix = fx * 10 ** ((-14 - lufs) / 20)
        mix, af = 0.7 * np.tanh(mix / 0.7), "anull"  # soft-clip the two impacts so peaks stay under -3 dBFS
    wav = os.path.join(build, "mix.wav")
    sf.write(wav, np.stack([mix, mix], 1).astype(np.float32), SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", wav, "-c:v", "copy", "-af", af,
                    "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out_path], check=True)
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "cuts at", [round(p[9] / FPS, 2) for p in plan] + [round(body / FPS, 2), round(e0 / FPS, 2)])
    if seg is not None and audit:
        print("AUDIT", "0 frames with graphics on a head" if not hits else f"{len(hits)} frames: {hits}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    opt = {x.split("=")[0]: (x.split("=", 1)[1] if "=" in x else True) for x in sys.argv[1:] if x.startswith("--")}
    main(*a[:3], seg_model=opt.get("--seg"), audit=bool(opt.get("--audit")))

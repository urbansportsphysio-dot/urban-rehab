"""Funny content: "Wah, cepatnya awak pulih! Siapa fisioterapi awak?" (lip-sync meme, text in Malay).

Follows the client's reference reel (VID-20261130-WA0025, screen recording of another clinic's reel) shot-for-shot:
therapist seated asks "Wow, you recovered so fast! Who's your physical therapist?" -> patient points "You are..."
-> therapist puts on glasses -> confident strut. Cut points measured on the reference with scene detection
(3.73 s patient, 5.23 s glasses, 6.60 s strut), so the same trending sound lines up if added in-app.
Raw clips have no speech (mouthing only / room tone), so there is nothing to subtitle.

usage: python render_skit.py <raw_dir> <build_dir> <out.mp4> [--final] [--seg=selfie_multiclass.tflite] [--audit]
"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import (W, H, FPS, FINAL, px, chip, plain, place, pop, Reader, framed, ease_out, ease_out_back,  # noqa: E402
                 NAVY, WHITE, RED, YELLOW, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP)
import sfx as SFX  # noqa: E402
import skit_music as MUS  # noqa: E402

PREFIX = "VID-20261130-"
FBD = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
SR = 48000
# (clip, src_in, out_len_s, speed, zoom, focus(x, y), [(t0, t1, dialogue)], pulse)
SHOTS = [
    ("WA0022", 0.00, 3.58, 1.0, 1.06, (0.50, 0.36), [(0.0, 2.35, "Wah, cepatnya awak pulih!"), (2.35, 9, "Siapa fisioterapi awak?")], False),
    ("WA0026", 1.10, 1.50, 1.0, 1.10, (0.48, 0.36), [(0.0, 9, "Awak lah...")], False),
    ("WA0023", 0.30, 1.37, 1.0, 1.06, (0.50, 0.36), [(0.25, 9, "Eh... saya ke?")], False),
    ("WA0024", 2.00, 1.00, 1.4, 1.04, (0.50, 0.36), [], True),
    ("WA0024", 3.50, 1.60, 2.0, 1.04, (0.50, 0.36), [(0.0, 9, "Biasa lah...")], True),
]
HOOK = "LEPAS 3 BULAN REHAB..."   # context chip on the first shot
END_CARD = 3.0
TEXT_Y = 0.57
TEXT_Y_AT = {1: 0.33, 2: 0.31}  # patient / glasses shots: heads sit lower, dialogue goes above the head
FLASH_AT = {2: 0.75, 3: 0.0}  # white flash: glasses on, strut starts


def overlay_text(text):
    f = K.font(FBD, px(0.064)); sw = max(2, px(0.005))
    img = Image.new("RGBA", (W, int(px(0.064) * 1.5)), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.text((W / 2, img.height / 2), text, font=f, fill=WHITE, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))
    return img


def main(raw, build, out_path, seg_model=None, audit=False):
    os.makedirs(build, exist_ok=True); os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    plan, f0 = [], 0
    for sh in SHOTS:
        n = round(sh[2] * FPS); plan.append(sh + (n, f0)); f0 += n
    body = f0; total = body + round(END_CARD * FPS); T = total / FPS
    texts = {}
    for p in plan:
        for _, _, s in p[6]:
            texts[s] = overlay_text(s)
    hook = chip(HOOK, 0.05, RED, WHITE)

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
    hits = []
    events = []
    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "16" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
                          + enc + [tmp], stdin=subprocess.PIPE)

    def wm(fr):
        if not FINAL:
            w_ = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
            place(fr, w_, W - px(0.04) - w_.width, H - px(0.06), anchor="topleft")

    def write(fr, clean, fi, flash=False):
        wm(fr)
        if seg is not None and audit and fi % 3 == 0 and not flash:  # full-frame flash is a transition, not a graphic
            m = seg.head_mask(clean)
            diff = np.abs(np.asarray(fr.convert("RGB"), np.int16) - np.asarray(clean, np.int16)).sum(-1) > 24
            o = int((diff & m).sum())
            if o > 0.002 * max(1, int(m.sum())):
                hits.append((round(fi / FPS, 2), round(o / max(1, int(m.sum())), 3)))
                fr.convert("RGB").save(os.path.join(build, f"audit_{fi:04d}.png"))
        ff.stdin.write(fr.convert("RGB").tobytes())

    last = None
    for i, (clip, s_in, _, speed, z, foc, lines, pulse, n, start) in enumerate(plan):
        ts = start / FPS
        if i:
            events.append((ts - 0.1, "swoosh", 0.4))
        for t0, _, _ in lines:
            events.append((ts + t0 + 0.02, "pop", 0.35))
        if clip == "WA0023":
            events += [(ts + 0.75, "sparkle", 0.45), (ts + 0.55, "riser", 0.35)]
        if i == 3:
            events.append((ts, "impact", 0.55))
        need = int(math.ceil(n * speed)) + 2
        rd = Reader(os.path.join(raw, f"{PREFIX}{clip}.mp4"), s_in, need)
        frames, got = [], 0
        for k in range(n):
            want = int(round(k * speed))
            while got <= want:
                frames.append(rd.next()); got += 1
            src = frames[want]
            t = k / FPS
            zz = z * (1 + 0.012 * k / n)
            if pulse:  # beat punch-ins on the strut (reference has rapid cuts here)
                ph = ((start + k) / FPS * MUS.BPM / 60) % 1.0
                zz *= 1 + 0.07 * math.exp(-ph * 6)
            last = framed(src, zz, foc)
            fr = last.convert("RGBA")
            for t0, t1, s in lines:
                if t0 <= t < t1:
                    place(fr, texts[s], W / 2, H * TEXT_Y_AT.get(i, TEXT_Y), 0.85 + 0.15 * ease_out_back((t - t0) / 0.2), ease_out((t - t0) / 0.08))
            if i == 0:
                place(fr, hook, W / 2, H * 0.14, pop(t, 0.0, 0.25), 1)
            flash = i in FLASH_AT and 0 <= t - FLASH_AT[i] < 0.2
            if flash:
                a = int(170 * (1 - (t - FLASH_AT[i]) / 0.2))
                fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, a)))
            place(fr, badge, px(0.03), px(0.03), 1, 1, anchor="topleft")
            write(fr, last, start + k, flash)
        rd.close()
    events += [(body / FPS + 0.02, "whoosh", 0.4), (body / FPS + 0.55, "ding", 0.35), (body / FPS + 1.15, "pop", 0.4)]
    for k in range(total - body):
        p = k / FPS
        fr = last.convert("RGBA")
        rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
        if rad < math.hypot(W, H) * 0.55:
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([W / 2 - rad, H / 2 - rad, W / 2 + rad, H / 2 + rad], fill=255)
            fr.paste(Image.new("RGBA", (W, H), logo_bg + (255,)), (0, 0), m)
        else:
            fr = Image.new("RGBA", (W, H), logo_bg + (255,))
        place(fr, big_logo, W / 2, H * 0.3, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
        place(fr, plain("Nak pulih cepat macam ni?", 0.054, NAVY, K.FB), W / 2, H * 0.545, 1, ease_out((p - 0.45) / 0.3))
        place(fr, plain("Rehab dengan physio kami.", 0.046, (70, 90, 110)), W / 2, H * 0.59, 1, ease_out((p - 0.6) / 0.3))
        place(fr, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.68, pop(p, 1.0, 0.35) * (1 + 0.035 * math.sin(max(p - 1.4, 0) * 5.5)))
        wm(fr)
        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()

    n = int(T * SR) + SR
    mus = MUS.groove(n, 0.0, T, 0.0)
    mix = 0.42 * mus / (np.max(np.abs(mus)) + 1e-9)
    for t0, name, g in events:
        x = SFX.BANK[name](); a = int(max(t0, 0) * SR); mix[a:a + len(x)] += g * x[:max(0, n - a)]
    mix = mix[:int(T * SR)]
    fo = int(0.8 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
    wav = os.path.join(build, "mix.wav")
    import soundfile as sf
    sf.write(wav, np.stack([mix, mix], 1).astype(np.float32), SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", wav, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out_path], check=True)
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "cuts at", [round(p[9] / FPS, 2) for p in plan] + [round(body / FPS, 2)])
    if seg is not None and audit:
        print("AUDIT", "0 frames with graphics on a head" if not hits else f"{len(hits)} frames: {hits}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    opt = {x.split("=")[0]: (x.split("=", 1)[1] if "=" in x else True) for x in sys.argv[1:] if x.startswith("--")}
    main(*a[:3], seg_model=opt.get("--seg"), audit=bool(opt.get("--audit")))

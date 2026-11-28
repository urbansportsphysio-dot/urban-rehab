"""Funny content: "Bila pesakit cerita kisah hidup dia..." (therapist waiting with each piece of equipment).

Format follows the client's reference reel (VID-20261128-WA0025, screen recording of another clinic's reel):
one fixed meme caption on top, the therapist standing with a band / dumbbells / bike, quick cuts.
Our version (text in Malay) adds what the reference doesn't have: the off-camera patient's story in speech
bubbles, "time passing" chips, SFX, a light music bed, a punchline stamp and the Urban end card.
Raw clips have no speech (room tone only), so there is nothing to subtitle; WA0023 is a lower-res copy of WA0018.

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

PREFIX = "VID-20261128-"
FBD = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
SR = 48000
CAPTION = "Bila pesakit cerita kisah hidup dia, dan kau tengah tunggu nak tunjuk exercise seterusnya"
# (clip, src_in, length_s, zoom, focus(x, y), patient bubble, time chip)
SHOTS = [
    ("WA0018", 0.30, 2.50, 1.04, (0.42, 0.40), "Dulu masa saya kecil kan...", None),
    ("WA0020", 0.80, 2.40, 1.04, (0.45, 0.45), "...lepas tu saya pindah JB...", "10 MINIT KEMUDIAN"),
    ("WA0022", 2.50, 2.50, 1.04, (0.40, 0.40), "...anak saudara saya pulak kahwin...", "25 MINIT KEMUDIAN"),
    ("WA0024", 1.50, 2.50, 1.04, (0.40, 0.45), "...kucing jiran saya pun sakit lutut tau!", "40 MINIT KEMUDIAN"),
    ("WA0020", 3.60, 2.40, 1.04, (0.45, 0.42), "Eh, tadi saya cerita sampai mana?", "1 JAM KEMUDIAN"),
    ("WA0018", 6.90, 0.90, 1.04, (0.42, 0.40), None, None),
]
PUNCH_HOLD = 0.9   # freeze on the last frame with the stamp
END_CARD = 3.0
CAP_Y = 0.115      # top of the meme caption (heads start below ~0.27H in every shot)
BUBBLE_Y = 0.60
CHIP_Y = 0.775
BUBBLE_AT = {2: (0.64, 0.665)}  # WA0022: head sits lower (chin ~0.56H), bubble goes under it
CHIP_AT = {2: 0.8}


def overlay_text(text):
    """Instagram-style meme caption: white, black outline, centred, wrapped."""
    f = K.font(FBD, px(0.056)); sw = max(2, px(0.0045))
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if f.getlength(t) > W * 0.88 and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    lines.append(cur)
    lh = int(px(0.056) * 1.2)
    img = Image.new("RGBA", (W, lh * len(lines) + 2 * sw + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        d.text((W / 2, sw + 4 + i * lh + lh / 2), ln, font=f, fill=WHITE, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))
    return img


def bubble(text):
    """Speech bubble for the off-camera patient (tail points down to the camera, where the patient sits)."""
    f = K.font(K.FBOLD, px(0.046)); words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if f.getlength(t) > W * 0.58 and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    lines.append(cur)
    lh = int(px(0.046) * 1.25); pw, ph = px(0.04), px(0.028); tail = px(0.05)
    tw = max(int(f.getlength(l)) for l in lines)
    w, h = tw + 2 * pw, lh * len(lines) + 2 * ph
    img = Image.new("RGBA", (w + 4, h + tail + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w, h], radius=px(0.035), fill=(255, 255, 255, 248), outline=(20, 30, 50), width=max(2, px(0.004)))
    tx = w * 0.72
    d.polygon([(tx - tail * 0.6, h - 3), (tx + tail * 0.25, h - 3), (tx + tail * 0.55, h + tail)], fill=(255, 255, 255, 248))
    d.line([(tx - tail * 0.6, h - 1), (tx + tail * 0.55, h + tail), (tx + tail * 0.25, h - 1)], fill=(20, 30, 50), width=max(2, px(0.004)))
    for i, ln in enumerate(lines):
        d.text((w / 2, ph + i * lh + lh / 2), ln, font=f, fill=NAVY, anchor="mm")
    return K.shadowed(img)


def time_chip(text):
    """Yellow chip with a small clock icon."""
    f = K.font(K.FB, px(0.05)); l, t, r, b = f.getbbox(text); th = b - t
    pw, ph = px(0.035), px(0.02); ic = int(th * 1.3); gap = int(th * 0.45)
    w, h = r - l + 2 * pw + ic + gap, th + 2 * ph
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.03), fill=YELLOW)
    cx, cy, rr = pw + ic / 2, h / 2, ic / 2; lw = max(2, ic // 9)
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=NAVY, width=lw)
    d.line([(cx, cy), (cx, cy - rr * 0.62)], fill=NAVY, width=lw); d.line([(cx, cy), (cx + rr * 0.5, cy)], fill=NAVY, width=lw)
    d.text((pw + ic + gap - l, ph - t), text, font=f, fill=NAVY)
    return K.shadowed(img)


def stamp(text):
    f = K.font(K.FB, px(0.085)); l, t, r, b = f.getbbox(text); pw, ph = px(0.04), px(0.025); lw = max(3, px(0.009))
    w, h = r - l + 2 * pw, b - t + 2 * ph
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.02), fill=(232, 52, 52, 235), outline=WHITE, width=lw)
    d.text((pw - l, ph - t), text, font=f, fill=WHITE)
    return K.shadowed(img.rotate(-6, expand=True, resample=Image.BICUBIC))


def main(raw, build, out_path, seg_model=None, audit=False):
    os.makedirs(build, exist_ok=True); os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    plan, f0 = [], 0
    for sh in SHOTS:
        n = round(sh[2] * FPS); plan.append(sh + (n, f0)); f0 += n
    hold = round(PUNCH_HOLD * FPS); body = f0 + hold; total = body + round(END_CARD * FPS); T = total / FPS
    cap = overlay_text(CAPTION)
    bubbles = {i: bubble(p[5]) for i, p in enumerate(plan) if p[5]}
    chips = {i: time_chip(p[6]) for i, p in enumerate(plan) if p[6]}
    st = stamp("SESI DAH HABIS")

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

    events = []  # (time, sfx name, gain)
    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "16" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
                          + enc + [tmp], stdin=subprocess.PIPE)

    def finish(fr, clean, fi):
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
            place(fr, wm, W - px(0.04) - wm.width, H - px(0.06), anchor="topleft")
        if seg is not None and audit and fi % 3 == 0:
            m = seg.head_mask(clean)
            diff = np.abs(np.asarray(fr.convert("RGB"), np.int16) - np.asarray(clean, np.int16)).sum(-1) > 24
            o = int((diff & m).sum())
            if o > 0.002 * max(1, int(m.sum())):
                hits.append((round(fi / FPS, 2), round(o / max(1, int(m.sum())), 3)))
                fr.convert("RGB").save(os.path.join(build, f"audit_{fi:04d}.png"))
        ff.stdin.write(fr.convert("RGB").tobytes())

    last = None
    for i, (clip, s_in, _, z, foc, btxt, ctxt, n, start) in enumerate(plan):
        if i:
            events.append((start / FPS - 0.12, "swoosh", 0.35))
        if btxt:
            events.append((start / FPS + 0.35, "pop", 0.45))
        if ctxt:
            events += [(start / FPS + 0.05 + 0.25 * k, "tick", 0.32) for k in range(3)]
        rd = Reader(os.path.join(raw, f"{PREFIX}{clip}.mp4"), s_in, n)
        for k in range(n):
            t = k / FPS
            last = framed(rd.next(), z * (1 + 0.02 * k / n), foc)
            fr = last.convert("RGBA")
            fr.alpha_composite(cap, (0, int(H * CAP_Y)))
            if ctxt:
                place(fr, chips[i], W / 2, H * CHIP_AT.get(i, CHIP_Y), pop(t, 0.0, 0.25), 1)
            if btxt:
                b = bubbles[i]
                bx, by = BUBBLE_AT.get(i, (0.6, BUBBLE_Y))
                place(fr, b, W * bx, H * by, 0.6 + 0.4 * ease_out_back((t - 0.35) / 0.3), ease_out((t - 0.35) / 0.12))
            place(fr, badge, px(0.03), px(0.03), 1, 1, anchor="topleft")
            finish(fr, last, start + k)
        rd.close()
    events += [(f0 / FPS + 0.05, "impact", 0.6)]
    for k in range(hold):  # punchline: freeze + stamp
        t = k / FPS
        fr = last.convert("RGBA")
        fr.alpha_composite(cap, (0, int(H * CAP_Y)))
        place(fr, st, W / 2, H * 0.66, 1.6 - 0.6 * ease_out(t / 0.18), ease_out(t / 0.08))
        place(fr, badge, px(0.03), px(0.03), 1, 1, anchor="topleft")
        finish(fr, last, f0 + k)
    events += [(body / FPS + 0.05, "whoosh", 0.4), (body / FPS + 0.55, "ding", 0.35), (body / FPS + 1.15, "pop", 0.4)]
    for k in range(total - body):  # end card (circle reveal)
        p = k / FPS
        fr = last.convert("RGBA")
        rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
        if rad < math.hypot(W, H) * 0.55:
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([W / 2 - rad, H / 2 - rad, W / 2 + rad, H / 2 + rad], fill=255)
            fr.paste(Image.new("RGBA", (W, H), logo_bg + (255,)), (0, 0), m)
        else:
            fr = Image.new("RGBA", (W, H), logo_bg + (255,))
        place(fr, big_logo, W / 2, H * 0.3, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
        place(fr, plain("Kami sabar dengar cerita anda,", 0.05, NAVY, K.FB), W / 2, H * 0.545, 1, ease_out((p - 0.45) / 0.3))
        place(fr, plain("dan rawat sampai pulih.", 0.05, NAVY, K.FB), W / 2, H * 0.585, 1, ease_out((p - 0.6) / 0.3))
        place(fr, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.68, pop(p, 1.15, 0.35) * (1 + 0.035 * math.sin(max(p - 1.5, 0) * 5.5)))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
            place(fr, wm, W - px(0.04) - wm.width, H - px(0.06), anchor="topleft")
        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()

    # audio: light marimba groove (stops on the punchline) + SFX
    n = int(T * SR) + SR
    mus = MUS.groove(n, 0.0, f0 / FPS, 0.0)
    i0 = int(f0 / FPS * SR); mus[i0 - int(0.06 * SR):i0] *= np.linspace(1, 0, int(0.06 * SR)); mus[i0:] = 0
    mus2 = MUS.groove(n, body / FPS + 0.3, T, body / FPS + 0.3)
    mix = 0.42 * (mus + 0.8 * mus2) / (np.max(np.abs(mus)) + 1e-9)
    for t0, name, g in events:
        x = SFX.BANK[name](); a = int(max(t0, 0) * SR); mix[a:a + len(x)] += g * x[:max(0, n - a)]
    mix = mix[:int(T * SR)]
    fo = int(0.8 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
    wav = os.path.join(build, "mix.wav")
    import soundfile as sf
    sf.write(wav, np.stack([mix, mix], 1).astype(np.float32), SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", wav, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out_path], check=True)
    cuts = [round(p[8] / FPS, 2) for p in plan] + [round(f0 / FPS, 2), round(body / FPS, 2)]
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "cuts at", cuts)
    if seg is not None and audit:
        print("AUDIT", "0 frames with graphics on a head" if not hits else f"{len(hits)} frames: {hits}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    opt = {x.split("=")[0]: (x.split("=", 1)[1] if "=" in x else True) for x in sys.argv[1:] if x.startswith("--")}
    main(*a[:3], seg_model=opt.get("--seg"), audit=bool(opt.get("--audit")))

"""Funny content 1: "POV: you're teaching a hip hinge" skit, recreated with Urban's own footage.

Timing follows the client's reference reel (VID-20261112-WA0038, a screen recording of another creator's
reel) cut-for-cut, so the same trending sound can be added in Instagram/TikTok and the cuts land on it.
The reference audio is NOT embedded (it belongs to someone else): the export has a silent audio track.

usage: python render_skit.py <raw_dir> <build_dir> <out.mp4> [--final]
"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import W, H, FPS, FINAL, px, chip, plain, place, pop, Reader, framed, ease_out, ease_out_back, NAVY, WHITE, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP  # noqa: E402

PREFIX = "VID-20261112-"
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
# reference reel cut points (s, measured by scene detection, ad frame removed): slot lengths
# (clip, src_in, slot_len, zoom, focus(x, y), overlay text)
SLOTS = [
    ("WA0030", 2.70, 3.12, 1.18, (0.40, 0.48), "POV: you're teaching a hip hinge"),
    ("WA0033", 0.90, 2.57, 1.12, (0.50, 0.42), "“try keeping your back a bit straighter”"),
    ("WA0031", 2.90, 3.47, 1.18, (0.40, 0.48), None),
    ("WA0034", 0.20, 4.10, 1.12, (0.50, 0.42), "“try bending your knees just a little bit more”"),
    ("WA0032", 0.90, 3.70, 1.18, (0.40, 0.48), None),
    ("WA0035", 0.40, 2.90, 1.12, (0.50, 0.42), "“can i touch you for one moment”"),
    ("WA0036_slowmo", 0.00, 3.90, 1.00, (0.50, 0.45), None),  # 0.5x slow mo of WA0036 0.6-2.6 s: interpolated to 1.85 s, plain frames for the fast camera grab
]
END_CARD = 3.3  # makes the total match the reference reel (~27.1 s) so the sound runs to the end


def overlay_text(text):
    """Instagram-style overlay: white, thin black outline, centred, wrapped to 2 lines."""
    f = K.font(FB, px(0.052)); sw = max(2, px(0.004))
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if f.getlength(t) > W * 0.84 and cur:
            lines.append(cur); cur = w_
        else:
            cur = t
    lines.append(cur)
    lh = int(px(0.052) * 1.18)
    img = Image.new("RGBA", (W, lh * len(lines) + 2 * sw + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for i, ln in enumerate(lines):
        d.text((W / 2, sw + 4 + i * lh + lh / 2), ln, font=f, fill=WHITE, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))
    return img


def main(raw, build, out_path):
    os.makedirs(build, exist_ok=True)
    plan, f0 = [], 0
    for clip, s_in, slot, z, foc, txt in SLOTS:
        n = round(slot * FPS); plan.append((clip, s_in, n, z, foc, txt, f0)); f0 += n
    body_frames = f0; total = body_frames + round(END_CARD * FPS); T = total / FPS
    texts = {i: overlay_text(p[5]) for i, p in enumerate(plan) if p[5]}

    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    big_logo = ul.resize((px(0.6), int(px(0.6) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
    badge = Image.new("RGBA", (px(0.17), int(px(0.15) * ul.height / ul.width) + px(0.02)), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, badge.width - 1, badge.height - 1], radius=px(0.018), fill=(255, 255, 255, 235))
    badge.alpha_composite(ul.resize((px(0.15), int(px(0.15) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA"), (px(0.01), px(0.01)))

    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "17" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp], stdin=subprocess.PIPE)
    last = None
    for i, (clip, s_in, n, z, foc, txt, start) in enumerate(plan):
        rd = Reader(os.path.join(raw, f"{PREFIX}{clip}.mp4"), s_in, n)
        for k in range(n):
            src = rd.next()
            last = framed(src, z * (1 + 0.015 * k / n), foc)
            fr = last.convert("RGBA")
            if txt:
                fr.alpha_composite(texts[i], (0, int(H * 0.17)))
            place(fr, badge, px(0.035), px(0.035), 1, 1, anchor="topleft")
            if not FINAL:
                wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
                place(fr, wm, W - px(0.04) - wm.width, H - px(0.06), anchor="topleft")
            ff.stdin.write(fr.convert("RGB").tobytes())
        rd.close()
    for k in range(total - body_frames):  # end card (circle reveal)
        p = k / FPS
        fr = last.convert("RGBA")
        rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
        if rad < math.hypot(W, H) * 0.55:
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([W / 2 - rad, H / 2 - rad, W / 2 + rad, H / 2 + rad], fill=255)
            fr.paste(Image.new("RGBA", (W, H), logo_bg + (255,)), (0, 0), m)
        else:
            fr = Image.new("RGBA", (W, H), logo_bg + (255,))
        place(fr, big_logo, W / 2, H * 0.3, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
        place(fr, plain("Susah nak buat hip hinge?", 0.056, NAVY, K.FB), W / 2, H * 0.56, 1, ease_out((p - 0.5) / 0.3))
        place(fr, plain("Physio kami ajar step by step.", 0.042, (70, 90, 110)), W / 2, H * 0.61, 1, ease_out((p - 0.65) / 0.3))
        place(fr, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.69, pop(p, 0.9, 0.35) * (1 + 0.035 * math.sin(max(p - 1.3, 0) * 5.5)))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
            place(fr, wm, W - px(0.04) - wm.width, H - px(0.06), anchor="topleft")
        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    # silent stereo track (add the trending sound in-app)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    cuts = [round(p[6] / FPS, 2) for p in plan] + [round(body_frames / FPS, 2)]
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "cuts at", cuts)


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:3])

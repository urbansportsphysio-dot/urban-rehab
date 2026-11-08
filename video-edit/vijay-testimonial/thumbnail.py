"""Cover / thumbnail for IG Reels + TikTok (1080x1920).

All key text sits inside the centre 3:4 band (y 240..1680) so the IG profile-grid
crop and TikTok profile tiles still show the full headline.

usage: python thumbnail.py <aroll.mp4> <out.png> [frame_time]
"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
BLACK_F = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
BOLD_F = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
NAVY, CYAN, RED, GREEN, YELLOW, WHITE = (10, 28, 54), (25, 195, 230), (240, 58, 58), (43, 213, 118), (255, 210, 63), (255, 255, 255)
FACE = (360, 550)  # face centre in the 720x1280 source at the chosen frame


def F(path, size):
    return ImageFont.truetype(path, size)


def grab(src, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return Image.frombuffer("RGB", (720, 1280), raw, "raw", "RGB", 0, 1)


def centered_text(d, y, text, font, fill, stroke=0, stroke_fill=(0, 0, 0)):
    l, t, r, b = d.textbbox((0, 0), text, font=font, stroke_width=stroke)
    d.text(((W - (r - l)) / 2 - l, y - t), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
    return b - t


def pill(d, cx, y, text, font, fg, bg, padx=34, pady=16):
    l, t, r, b = d.textbbox((0, 0), text, font=font)
    w, h = r - l + 2 * padx, b - t + 2 * pady
    x0 = cx - w / 2
    d.rounded_rectangle([x0, y, x0 + w, y + h], radius=h / 2, fill=bg)
    d.text((x0 + padx - l, y + pady - t), text, font=font, fill=fg)
    return h


def star(d, cx, cy, r, fill):
    import math
    pts = [(cx + (r if i % 2 == 0 else r * 0.42) * math.cos(-math.pi / 2 + i * math.pi / 5),
            cy + (r if i % 2 == 0 else r * 0.42) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)]
    d.polygon(pts, fill=fill, outline=(0, 0, 0), width=4)


def main(src, out, t=24.2):
    # ---- background: navy, person placed low so headline sits above the face
    canvas = Image.new("RGB", (W, H), NAVY)
    fr = grab(src, t)
    fr = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.15)).enhance(1.06)).enhance(1.08)
    scale = 1.62  # face large + sharp enough at 1080 wide
    pw, ph = int(720 * scale), int(1280 * scale)
    person = fr.resize((pw, ph), Image.LANCZOS)
    face_target = (W / 2, 1215)
    ox, oy = int(face_target[0] - FACE[0] * scale), int(face_target[1] - FACE[1] * scale)
    canvas.paste(person, (ox, oy))
    # fade the photo into navy at the top (headline area) and bottom (logo area)
    grad = np.zeros((H, 1), np.float32)
    ys = np.arange(H)
    grad[:, 0] = np.clip(1 - (ys - 890) / 200, 0, 1) ** 1.5 + np.clip((ys - 1420) / 200, 0, 1) * 0.88
    g = Image.fromarray((np.clip(grad, 0, 1) * 255).astype(np.uint8)).resize((W, H))
    canvas = Image.composite(Image.new("RGB", (W, H), NAVY), canvas, g)
    # soft cyan glow behind the head
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse([W / 2 - 420, 860, W / 2 + 420, 1560], fill=70)
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    canvas = Image.composite(Image.new("RGB", (W, H), CYAN), canvas, glow.point(lambda v: v // 3))

    d = ImageDraw.Draw(canvas)
    # ---- headline block (inside 3:4 safe band)
    y = 270
    y += pill(d, W / 2, y, "TESTIMONI PESAKIT", F(BLACK_F, 40), NAVY, CYAN) + 26
    # before line
    f_big = F(BLACK_F, 118)
    pill(d, W / 2, y, "SEBELUM", F(BLACK_F, 36), WHITE, RED, 28, 12)
    y += 74
    y += centered_text(d, y, "SAKIT TUMIT TERUK", F(BLACK_F, 96), WHITE, 9) + 22
    # arrow
    d.polygon([(W / 2 - 44, y), (W / 2 + 44, y), (W / 2, y + 46)], fill=YELLOW)
    y += 66
    pill(d, W / 2, y, "SEKARANG", F(BLACK_F, 36), NAVY, GREEN, 28, 12)
    y += 74
    centered_text(d, y, "BANYAK DAH", f_big, GREEN, 10)
    y += 124
    centered_text(d, y, "TURUN!", f_big, GREEN, 10)

    # ---- bottom block: stars + quote + logo badge (still inside safe band)
    yb = 1530
    for k in range(5):
        star(d, W / 2 + (k - 2) * 92, yb, 38, YELLOW)
    centered_text(d, yb + 56, "“Memang puas hati!”", F(BLACK_F, 60), WHITE, 6)

    logo = Image.open(os.path.join(HERE, "assets", "logo_src.jpg")).convert("RGB").crop((145, 155, 1070, 1030))
    lw = 190
    logo = logo.resize((lw, int(lw * logo.height / logo.width)), Image.LANCZOS)
    pad = 16
    badge = Image.new("RGBA", (logo.width + 2 * pad, logo.height + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, badge.width - 1, badge.height - 1], radius=28, fill=(255, 255, 255, 255))
    badge.paste(logo, (pad, pad))
    canvas.paste(badge, ((W - badge.width) // 2, 1700), badge)  # below grid-safe band: shows on full cover only
    canvas.save(out, quality=95)
    # grid preview (centre 3:4) for QA
    canvas.crop((0, 240, 1080, 1680)).save(out.replace(".png", "_grid34.png"))
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 24.2)

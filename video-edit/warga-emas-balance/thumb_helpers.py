"""Cover / thumbnail for the Healing Mic ACL clip (1080x1920).
Key text stays inside the centre 3:4 band (y 240..1680) so IG grid / TikTok profile crops keep the headline.
usage: python thumbnail.py <aroll.mp4> <out.png> [frame_time]
"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FBOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
MIC_BLUE, MIC_GREEN = (16, 78, 140), (58, 164, 54)
BG = (8, 30, 58)
YELLOW, RED, WHITE, BLACK, NAVY = (255, 210, 63), (232, 52, 52), (255, 255, 255), (0, 0, 0), (10, 28, 54)
FACE = (187, 592)  # Yamuna's face centre at 66.5 s (Haar detection), source 720x1280
SCALE = 1.6


def F(p, s):
    return ImageFont.truetype(p, s)


def grab(src, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return Image.frombuffer("RGB", (720, 1280), raw, "raw", "RGB", 0, 1)


def shadow_text(canvas, xy, text, font, fill, stroke=10, anchor="mm"):
    d = ImageDraw.Draw(canvas)
    d.text(xy, text, font=font, fill=fill, stroke_width=stroke, stroke_fill=BLACK, anchor=anchor)


def chip(canvas, cx, cy, text, font, bg, fg, padx=40, pady=22, icon=None, rot=0):
    d0 = ImageDraw.Draw(canvas)
    l, t, r, b = d0.textbbox((0, 0), text, font=font)
    th = b - t; ic = int(th * 1.1) if icon else 0; gap = int(th * 0.4) if icon else 0
    w, h = r - l + 2 * padx + ic + gap, th + 2 * pady
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=28, fill=bg)
    if icon == "x":
        lw = max(6, ic // 6); cx0, cy0 = padx, h / 2
        d.line([(cx0 + ic * .12, cy0 - ic * .38), (cx0 + ic * .88, cy0 + ic * .38)], fill=fg, width=lw)
        d.line([(cx0 + ic * .12, cy0 + ic * .38), (cx0 + ic * .88, cy0 - ic * .38)], fill=fg, width=lw)
    if icon == "check":
        lw = max(6, ic // 6); cx0, cy0 = padx, h / 2
        d.line([(cx0 + ic * .08, cy0), (cx0 + ic * .38, cy0 + ic * .3), (cx0 + ic * .92, cy0 - ic * .34)], fill=fg, width=lw, joint="curve")
    d.text((padx + ic + gap - l, pady - t), text, font=font, fill=fg)
    if rot:
        img = img.rotate(rot, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh.putalpha(img.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: v // 2))
    canvas.alpha_composite(sh, (int(cx - img.width / 2) + 6, int(cy - img.height / 2) + 10))
    canvas.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))


def mic_badge(size):
    im = Image.open(os.path.join(HERE, "assets", "healing_mic_logo.jpg")).convert("RGB")
    s = min(im.size); im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
    im = im.resize((size, size), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([0, 0, size - 1, size - 1], fill=255); im.putalpha(m)
    return im


def main(src, out, t=66.5):
    canvas = Image.new("RGB", (W, H), BG)
    fr = grab(src, t)
    fr = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.12)).enhance(1.06)).enhance(1.05)
    person = fr.resize((int(720 * SCALE), int(1280 * SCALE)), Image.LANCZOS)
    fx, fy = 330, 1200  # face lands on the left third, below the headline
    ox, oy = int(fx - FACE[0] * SCALE), int(fy - FACE[1] * SCALE)
    canvas.paste(person, (ox, oy))
    ys = np.arange(H)[:, None]; xs = np.arange(W)[None, :]
    top = np.clip(1 - (ys - 930) / 190, 0, 1) ** 1.4          # solid brand blue behind the headline
    bot = np.clip((ys - 1440) / 220, 0, 1) * 0.9                # darken under the bottom chips
    left = np.clip(1 - (xs - ox) / 60, 0, 1) if ox > 0 else 0  # hide the photo edge if it starts inside the frame
    m = np.clip(np.maximum(np.maximum(top, bot), left), 0, 1)
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas, Image.fromarray((m * 255).astype(np.uint8)))
    canvas = canvas.convert("RGBA")
    # soft green glow behind the face
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([fx - 380, fy - 420, fx + 380, fy + 360], fill=60)
    glow = glow.filter(ImageFilter.GaussianBlur(140))
    gl = Image.new("RGBA", (W, H), MIC_GREEN + (0,)); gl.putalpha(glow.point(lambda v: v // 2))
    canvas.alpha_composite(gl)

    # ---- headline block (inside the 3:4 safe band)
    b = mic_badge(170); canvas.alpha_composite(b, ((W - b.width) // 2, 255))
    chip(canvas, W / 2, 485, "AFTER ACL SURGERY", F(FB, 54), RED, WHITE)
    shadow_text(canvas, (W / 2, 610), "CAN YOU REHAB", F(FB, 104), WHITE, 10)
    shadow_text(canvas, (W / 2, 735), "ALONE?", F(FB, 150), YELLOW, 12)

    # ---- right-hand hook next to the face (clear of it)
    chip(canvas, 815, 1040, "YOUTUBE", F(FB, 54), RED, WHITE, icon="x", rot=-6)
    chip(canvas, 790, 1165, "REHAB PHYSIO", F(FB, 52), MIC_GREEN, WHITE, icon="check", rot=-6)

    # ---- bottom block
    shadow_text(canvas, (W / 2, 1530), "ARE YOU FIT TO DO IT?", F(FB, 74), WHITE, 8)
    chip(canvas, W / 2, 1625, "Yamuna  ·  Principal Physiotherapist", F(FBOLD, 34), WHITE, MIC_BLUE, padx=30, pady=14)
    d = ImageDraw.Draw(canvas)
    d.text((W / 2, 1790), "THE HEALING MIC PODCAST", font=F(FB, 40), fill=WHITE, anchor="mm")
    d.text((W / 2, 1845), "by Urban Sports & Rehab Centre", font=F(FBOLD, 32), fill=(190, 205, 220), anchor="mm")
    canvas = canvas.convert("RGB")
    canvas.save(out, quality=95)
    canvas.crop((0, 240, 1080, 1680)).save(out.replace(".png", "_grid34.png"))
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 66.5)

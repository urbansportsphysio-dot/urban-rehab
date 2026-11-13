"""Cover for the hip-hinge POV skit (1080x1920): meme split screen.
Top = patient's rounded-back hinge (WA0031 @ 5.75 s), bottom = therapist's facepalm (WA0033 @ 2.5 s),
caption band on the seam. Faces stay clear of all text; key text sits inside the 3:4 grid band (y 240..1680).
usage: python thumbnail.py <raw_dir> <out.png>
"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FBOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
NAVY, YELLOW, RED, WHITE, BLACK = (10, 28, 54), (255, 210, 63), (232, 52, 52), (255, 255, 255), (0, 0, 0)
SEAM = 1000


def grab(path, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", path, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return Image.frombuffer("RGB", (720, 1280), raw, "raw", "RGB", 0, 1)


def crop_fill(img, box, size):
    return ImageEnhance.Contrast(ImageEnhance.Color(img.crop(box)).enhance(1.12)).enhance(1.06).resize(size, Image.LANCZOS)


def main(raw, out):
    pat = grab(os.path.join(raw, "VID-20261112-WA0031.mp4"), 5.75)
    thr = grab(os.path.join(raw, "VID-20261112-WA0033.mp4"), 2.5)
    canvas = Image.new("RGB", (W, H), NAVY)
    # top: patient (source x 0..720, y 300..967 -> 1080x1000)
    canvas.paste(crop_fill(pat, (0, 300, 720, 967), (W, SEAM)), (0, 0))
    # bottom: therapist, face (~330,570 src) kept low in the panel (src x 50..610, y 440..906 -> 1080x920)
    canvas.paste(crop_fill(thr, (50, 440, 610, 917), (W, H - SEAM)), (0, SEAM))
    canvas = canvas.convert("RGBA")
    d = ImageDraw.Draw(canvas)
    # caption band on the seam
    band_h = 230; y0 = SEAM - band_h // 2
    d.rectangle([0, y0, W, y0 + band_h], fill=(255, 255, 255, 255))
    f = ImageFont.truetype(FB, 88)
    d.text((W / 2, y0 + 70), "POV: you're teaching", font=f, fill=BLACK, anchor="mm")
    d.text((W / 2, y0 + 165), "a hip hinge", font=f, fill=RED, anchor="mm")
    # small labels in the corners of each panel (clear of faces)
    def tag(x, y, text, bg, fg):
        ft = ImageFont.truetype(FB, 46); l, t, r, b = d.textbbox((0, 0), text, font=ft)
        pad = 18; box = [x, y, x + (r - l) + 2 * pad, y + (b - t) + 2 * pad]
        d.rounded_rectangle(box, radius=20, fill=bg); d.text((x + pad - l, y + pad - t), text, font=ft, fill=fg)
    tag(40, 300, "PATIENT", (0, 0, 0, 200), WHITE)
    tag(40, SEAM + band_h // 2 + 30, "PHYSIO", (0, 0, 0, 200), WHITE)
    # Urban logo badge (top-left, above the grid-safe band) + name at the bottom
    lg = Image.open(os.path.join(HERE, "assets", "logo_src.jpg")).convert("RGB").crop((145, 155, 1070, 1030))
    lg = lg.resize((170, int(170 * lg.height / lg.width)), Image.LANCZOS)
    card = Image.new("RGBA", (lg.width + 24, lg.height + 24), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=22, fill=(255, 255, 255, 245))
    card.paste(lg, (12, 12)); canvas.alpha_composite(card, (40, 40))
    grad = Image.new("L", (1, 260)); grad.putdata([int(200 * (i / 259) ** 1.4) for i in range(260)])
    shade = Image.new("RGBA", (W, 260), (0, 0, 0, 255)); shade.putalpha(grad.resize((W, 260)))
    canvas.alpha_composite(shade, (0, H - 260))
    d = ImageDraw.Draw(canvas)
    d.text((W / 2, H - 70), "Urban Sports & Rehab Centre", font=ImageFont.truetype(FB, 44), fill=WHITE, anchor="mm")
    canvas = canvas.convert("RGB"); canvas.save(out, quality=95)
    canvas.crop((0, 240, 1080, 1680)).save(out.replace(".png", "_grid34.png"))
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

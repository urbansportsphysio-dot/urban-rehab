"""Cover for the guess-the-muscle quiz (1080x1920), same look as the other reel covers.
Frame: source @ 13.6 s (therapist points at abs, admin grabs her thigh). Full frame fills the canvas (720x1280 x1.5);
faces sit at ~y 780/880, so headline goes above the heads and the score chips over the legs.
usage: python thumbnail.py <VID-20261113-WA0017.mp4> <out.png>
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from thumb_helpers import F, FB, FBOLD, YELLOW, RED, WHITE, NAVY, chip, shadow_text, grab  # noqa: E402

W, H = 1080, 1920
BG = (10, 34, 52)
GREEN = (40, 180, 90)
ST_X, AD_X = 0.245, 0.70


def main(src, out, t=13.6):
    fr = grab(src, t)
    fr = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.1)).enhance(1.08)).enhance(1.04)
    canvas = fr.resize((W, H), Image.LANCZOS)
    ys = np.arange(H)[:, None] * np.ones((1, W))
    m = np.maximum(np.clip(1 - (ys - 520) / 200, 0, 1) ** 1.2 * 0.92, np.clip((ys - 1640) / 200, 0, 1) * 0.9)
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas, Image.fromarray((m * 255).astype(np.uint8))).convert("RGBA")

    lg = Image.open(os.path.join(HERE, "assets", "logo_src.jpg")).convert("RGB").crop((145, 155, 1070, 1030))
    lw = 170; lg = lg.resize((lw, int(lw * lg.height / lg.width)), Image.LANCZOS)
    card = Image.new("RGBA", (lg.width + 24, lg.height + 24), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=24, fill=(255, 255, 255, 250))
    card.paste(lg, (12, 12)); canvas.alpha_composite(card, ((W - card.width) // 2, 36))

    chip(canvas, W / 2, 300, "SPORTS THERAPIST vs ADMIN", F(FB, 50), RED, WHITE)
    shadow_text(canvas, (W / 2, 425), "CAN THEY GUESS", F(FB, 104), WHITE, 11)
    shadow_text(canvas, (W / 2, 545), "ALL THE MUSCLES?", F(FB, 98), YELLOW, 11)

    chip(canvas, W * ST_X, 1480, "6/6", F(FB, 84), GREEN, WHITE, icon="check", rot=-4)
    chip(canvas, W * AD_X, 1480, "1/6", F(FB, 84), RED, WHITE, icon="x", rot=4)
    d = ImageDraw.Draw(canvas)
    for x, name in ((ST_X, "SPORTS THERAPIST"), (AD_X, "ADMIN")):
        f = F(FB, 38); l, tt, r, b = d.textbbox((0, 0), name, font=f); pad = 14
        cx = min(max(W * x, (r - l) / 2 + pad + 20), W - (r - l) / 2 - pad - 20)
        d.rounded_rectangle([cx - (r - l) / 2 - pad, 1580, cx + (r - l) / 2 + pad, 1580 + (b - tt) + 2 * pad], radius=14, fill=(255, 255, 255, 240))
        d.text((cx - (r - l) / 2 - l, 1580 + pad - tt), name, font=f, fill=NAVY)
    d.text((W / 2, 1800), "Urban Sports & Rehab Centre", font=F(FB, 46), fill=WHITE, anchor="mm")
    d.text((W / 2, 1858), "WhatsApp 017-800 8083", font=F(FBOLD, 34), fill=(190, 210, 225), anchor="mm")
    canvas = canvas.convert("RGB"); canvas.save(out, quality=95)
    canvas.crop((0, 240, 1080, 1680)).save(out.replace(".png", "_grid34.png"))
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

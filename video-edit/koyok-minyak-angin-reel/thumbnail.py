"""Cover for the koyok & minyak angin reel (1080x1920). Frame: WA0015 @ 3.3 s (hook take, looking at camera).
Headline above the head, chips beside/below; key text inside the 3:4 grid band (y 240..1680).
usage: python thumbnail.py <VID-20261120-WA0015.mp4> <out.png>
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from thumb_helpers import F, FB, FBOLD, YELLOW, RED, WHITE, NAVY, chip, shadow_text, grab  # noqa: E402

W, H = 1080, 1920
BG = (10, 34, 52)
URBAN_GREEN = (46, 160, 90)
FACE = (289, 435)  # face centre in source 720x1280 (Haar 200,346,179)
SCALE = 1.5


def main(src, out, t=3.3):
    fr = grab(src, t)
    fr = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.1)).enhance(1.08)).enhance(1.04)
    person = fr.resize((int(720 * SCALE), int(1280 * SCALE)), Image.LANCZOS)
    fx, fy = W / 2, 1030
    ox, oy = int(fx - FACE[0] * SCALE), int(fy - FACE[1] * SCALE)
    ox = min(0, max(W - person.width, ox))  # never leave an empty strip at the sides
    canvas = Image.new("RGB", (W, H), BG); canvas.paste(person, (ox, oy))
    ys = np.arange(H)[:, None] * np.ones((1, W))
    m = np.maximum(np.clip(1 - (ys - 640) / 220, 0, 1) ** 1.3, np.clip((ys - 1360) / 260, 0, 1) * 0.9)
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas, Image.fromarray((m * 255).astype(np.uint8))).convert("RGBA")

    # Urban logo badge
    lg = Image.open(os.path.join(HERE, "assets", "logo_src.jpg")).convert("RGB").crop((145, 155, 1070, 1030))
    lw = 190; lg = lg.resize((lw, int(lw * lg.height / lg.width)), Image.LANCZOS)
    card = Image.new("RGBA", (lg.width + 28, lg.height + 28), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=26, fill=(255, 255, 255, 250))
    card.paste(lg, (14, 14)); canvas.alpha_composite(card, ((W - card.width) // 2, 40))

    chip(canvas, W / 2, 330, "DAH BANYAK KOYOK & MINYAK ANGIN?", F(FB, 46), YELLOW, NAVY)
    shadow_text(canvas, (W / 2, 462), "TAPI SAKIT", F(FB, 118), WHITE, 11)
    shadow_text(canvas, (W / 2, 590), "MASIH SAMA?", F(FB, 118), RED, 12)

    chip(canvas, W / 2, 1450, "LEGA SEMENTARA JE", F(FB, 62), RED, WHITE, icon="x", rot=-3)
    shadow_text(canvas, (W / 2, 1585), "CARI PUNCA SEBENAR", F(FB, 84), WHITE, 8)
    d = ImageDraw.Draw(canvas)
    d.text((W / 2, 1800), "Urban Sports & Rehab Centre", font=F(FB, 46), fill=WHITE, anchor="mm")
    d.text((W / 2, 1858), "WhatsApp 017-800 8083", font=F(FBOLD, 34), fill=(190, 210, 225), anchor="mm")
    canvas = canvas.convert("RGB"); canvas.save(out, quality=95)
    canvas.crop((0, 240, 1080, 1680)).save(out.replace(".png", "_grid34.png"))
    print("wrote", out, "face at", (int(fx), fy))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

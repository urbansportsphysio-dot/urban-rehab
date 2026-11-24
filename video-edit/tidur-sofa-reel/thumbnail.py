"""Cover for the sleeping-on-the-sofa reel (1080x1920). Frame: WA0017 @ 11.3 s (therapist pointing at his neck).
Headline above the head, chips beside/below; key text inside the 3:4 grid band (y 240..1680).
usage: python thumbnail.py <VID-20261124-WA0017.mp4> <out.png>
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
FACE = (380, 554)  # face centre in source 720x1280 (Haar 323,497,115) @ 11.3 s
SCALE = 2.0


def main(src, out, t=11.3):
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

    chip(canvas, W / 2, 330, "SUKA TIDUR ATAS SOFA?", F(FB, 56), RED, WHITE)
    shadow_text(canvas, (W / 2, 462), "PUNCA SAKIT", F(FB, 112), WHITE, 11)
    shadow_text(canvas, (W / 2, 590), "LEHER & BELAKANG!", F(FB, 96), YELLOW, 11)

    chip(canvas, W / 2, 1450, "CARA TIDUR YANG BETUL", F(FB, 60), URBAN_GREEN, WHITE, icon="check", rot=-3)
    shadow_text(canvas, (W / 2, 1585), "TENGOK SAMPAI HABIS", F(FB, 70), WHITE, 8)
    d = ImageDraw.Draw(canvas)
    d.text((W / 2, 1800), "Urban Sports & Rehab Centre", font=F(FB, 46), fill=WHITE, anchor="mm")
    d.text((W / 2, 1858), "WhatsApp 017-800 8083", font=F(FBOLD, 34), fill=(190, 210, 225), anchor="mm")
    canvas = canvas.convert("RGB"); canvas.save(out, quality=95)
    canvas.crop((0, 240, 1080, 1680)).save(out.replace(".png", "_grid34.png"))
    print("wrote", out, "face at", (int(fx), fy))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

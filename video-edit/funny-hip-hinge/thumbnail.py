"""Cover for the hip-hinge POV skit (1080x1920), same format as the other reel covers. Frame: WA0033 @ 2.5 s (physio facepalm).
Headline above the head, chips beside/below; key text inside the 3:4 grid band (y 240..1680).
usage: python thumbnail.py <WA0033.mp4> <out.png>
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
FACE = (330, 572)  # face centre in source 720x1280 (Haar @2.25 s: 273,534,111; hand across face @2.5 s)
SCALE = 1.9


def main(src, out, t=2.5):
    fr = grab(src, t)
    fr = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.1)).enhance(1.08)).enhance(1.04)
    person = fr.resize((int(720 * SCALE), int(1280 * SCALE)), Image.LANCZOS)
    fx, fy = W / 2, 1030
    ox, oy = int(fx - FACE[0] * SCALE), int(fy - FACE[1] * SCALE)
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

    chip(canvas, W / 2, 330, "POV:", F(FB, 66), RED, WHITE)
    shadow_text(canvas, (W / 2, 462), "YOU'RE TEACHING", F(FB, 100), WHITE, 11)
    shadow_text(canvas, (W / 2, 590), "A HIP HINGE", F(FB, 128), YELLOW, 12)

    chip(canvas, W / 2, 1450, "\u201ctry keeping your back straighter\u201d", F(FB, 50), WHITE, NAVY, rot=-3)
    shadow_text(canvas, (W / 2, 1585), "PHYSIO LIFE", F(FB, 100), WHITE, 9)
    d = ImageDraw.Draw(canvas)
    d.text((W / 2, 1800), "Urban Sports & Rehab Centre", font=F(FB, 46), fill=WHITE, anchor="mm")
    d.text((W / 2, 1858), "WhatsApp 017-800 8083", font=F(FBOLD, 34), fill=(190, 210, 225), anchor="mm")
    canvas = canvas.convert("RGB"); canvas.save(out, quality=95)
    canvas.crop((0, 240, 1080, 1680)).save(out.replace(".png", "_grid34.png"))
    print("wrote", out, "face at", (int(fx), fy))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

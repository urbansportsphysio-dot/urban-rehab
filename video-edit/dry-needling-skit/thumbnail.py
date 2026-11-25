"""Cover for the dry-needling skit (1080x1920). Frame: WA0013 @ 2.1 s (patient holding his shoulder, therapist listening).
Full frame fills the canvas (720x1280 x1.5), faces at y ~800-860, so the headline sits above the heads and the chip over the bodies;
key text inside the 3:4 grid band (y 240..1680).
usage: python thumbnail.py <VID-20261125-WA0013.mp4> <out.png>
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


def main(src, out, t=2.1):
    fr = grab(src, t)
    fr = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.12)).enhance(1.1)).enhance(1.02)
    canvas = fr.resize((W, H), Image.LANCZOS)
    ys = np.arange(H)[:, None] * np.ones((1, W))
    m = np.maximum(np.clip(1 - (ys - 560) / 200, 0, 1) ** 1.2 * 0.93, np.clip((ys - 1300) / 260, 0, 1) * 0.9)
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas, Image.fromarray((m * 255).astype(np.uint8))).convert("RGBA")

    # Urban logo badge
    lg = Image.open(os.path.join(HERE, "assets", "logo_src.jpg")).convert("RGB").crop((145, 155, 1070, 1030))
    lw = 190; lg = lg.resize((lw, int(lw * lg.height / lg.width)), Image.LANCZOS)
    card = Image.new("RGBA", (lg.width + 28, lg.height + 28), (0, 0, 0, 0))
    ImageDraw.Draw(card).rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=26, fill=(255, 255, 255, 250))
    card.paste(lg, (14, 14)); canvas.alpha_composite(card, ((W - card.width) // 2, 40))

    chip(canvas, W / 2, 330, "SAKIT BAHU ASYIK DATANG BALIK?", F(FB, 50), RED, WHITE)
    shadow_text(canvas, (W / 2, 460), "DRY NEEDLING", F(FB, 118), WHITE, 11)
    shadow_text(canvas, (W / 2, 585), "TU APA SEBENARNYA?", F(FB, 90), YELLOW, 11)

    chip(canvas, W / 2, 1460, "BUKAN JARUM SUNTIK UBAT", F(FB, 58), RED, WHITE, icon="x", rot=-3)
    shadow_text(canvas, (W / 2, 1595), "TENGOK SAMPAI HABIS", F(FB, 70), WHITE, 8)
    d = ImageDraw.Draw(canvas)
    d.text((W / 2, 1800), "Urban Sports & Rehab Centre", font=F(FB, 46), fill=WHITE, anchor="mm")
    d.text((W / 2, 1858), "WhatsApp 017-800 8083", font=F(FBOLD, 34), fill=(190, 210, 225), anchor="mm")
    canvas = canvas.convert("RGB"); canvas.save(out, quality=95)
    canvas.crop((0, 240, 1080, 1680)).save(out.replace(".png", "_grid34.png"))
    print("wrote", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

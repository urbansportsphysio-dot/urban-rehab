"""ACL ep.3 cover using the client's duo photo (Puganesheswary left, Yamuna right), 1080x1920.
Headline sits above both heads; name tags on chests; key text inside the 3:4 grid band (y 240..1680).
usage: python thumbnail_duo.py <out.png>
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from thumbnail import F, FB, FBOLD, BG, YELLOW, RED, WHITE, MIC_BLUE, MIC_GREEN, chip, shadow_text, mic_badge  # noqa: E402

W, H = 1080, 1920
PHOTO = os.path.join(HERE, "assets", "thumb_photo.jpg")
HAIR_TOP = 110  # highest hair pixel in the source photo (Puganesheswary), measured
FACES = {"P": (279, 229, 178), "Y": (773, 275, 197)}  # Haar: centre x, centre y, size (source px)


def tag(canvas, cx, cy, name, role):
    fn, fr = F(FB, 40), F(FBOLD, 27)
    d0 = ImageDraw.Draw(canvas)
    nl, nt, nr, nb = d0.textbbox((0, 0), name, font=fn); rl, rt, rr, rb = d0.textbbox((0, 0), role, font=fr)
    pad, bar = 22, 12
    w = max(nr - nl, rr - rl) + 2 * pad + bar; h = (nb - nt) + (rb - rt) + 2 * pad + 10
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=18, fill=(255, 255, 255, 248))
    d.rounded_rectangle([0, 0, bar * 2, h - 1], radius=18, fill=MIC_GREEN); d.rectangle([bar, 0, bar * 2, h - 1], fill=(255, 255, 255, 248))
    d.text((bar + pad - nl, pad - nt), name, font=fn, fill=MIC_BLUE)
    d.text((bar + pad - rl, pad + (nb - nt) + 10 - rt), role, font=fr, fill=(70, 90, 110))
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh.putalpha(img.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: v // 2))
    canvas.alpha_composite(sh, (int(cx - w / 2) + 5, int(cy - h / 2) + 8)); canvas.alpha_composite(img, (int(cx - w / 2), int(cy - h / 2)))


VARIANTS = {
    "A": dict(pill=("ACL RECOVERY", RED), l1="NO PAIN", l2="= HEALED?", l2col=YELLOW,
              chip=("NOT ALWAYS!", RED, "x"), bottom="YOU DON'T HAVE X-RAY EYES"),
    "B": dict(pill=("ACL & SPORTS INJURY", RED), l1="JOGGING", l2="\u2260 STRENGTHENING", l2col=YELLOW,
              chip=("JOGGING = CARDIO", MIC_BLUE, None), bottom="KNOW YOUR EXERCISE TYPE"),
}


def main(out, variant="A"):
    v = VARIANTS[variant]
    ph = Image.open(PHOTO).convert("RGB")
    ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.08)).enhance(1.04)
    s = W / ph.width
    ph = ph.resize((W, int(ph.height * s)), Image.LANCZOS)
    oy = int(650 - HAIR_TOP * s)  # hair starts at y=650, under the headline
    canvas = Image.new("RGB", (W, H), BG); canvas.paste(ph, (0, oy))
    ys = np.arange(H)[:, None] * np.ones((1, W))
    m = np.maximum(np.clip(1 - (ys - oy) / 100, 0, 1), np.clip((ys - 1330) / 260, 0, 1) * 0.92)
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas, Image.fromarray((m * 255).astype(np.uint8))).convert("RGBA")

    face_y = {k: oy + v[1] * s for k, v in FACES.items()}
    chin = {k: face_y[k] + 0.62 * FACES[k][2] * s for k in FACES}

    b = mic_badge(150); canvas.alpha_composite(b, ((W - b.width) // 2, 70))
    chip(canvas, W / 2, 300, v["pill"][0], F(FB, 52), v["pill"][1], WHITE)
    shadow_text(canvas, (W / 2, 412), v["l1"], F(FB, 120), WHITE, 10)
    f2 = 120
    while F(FB, f2).getlength(v["l2"]) > W * 0.9:
        f2 -= 4
    shadow_text(canvas, (W / 2, 540), v["l2"], F(FB, f2), v["l2col"], 12)

    tag(canvas, FACES["P"][0] * s, chin["P"] + 150, "PUGANESHESWARY", "Senior Physiotherapist")
    tag(canvas, FACES["Y"][0] * s, chin["Y"] + 150, "YAMUNA", "Principal Physiotherapist")

    chip(canvas, W / 2, 1420, v["chip"][0], F(FB, 60), v["chip"][1], WHITE, icon=v["chip"][2], rot=-3)
    fb = 76
    while F(FB, fb).getlength(v["bottom"]) > W * 0.92:
        fb -= 2
    shadow_text(canvas, (W / 2, 1560), v["bottom"], F(FB, fb), WHITE, 8)
    d = ImageDraw.Draw(canvas)
    d.text((W / 2, 1790), "THE HEALING MIC PODCAST", font=F(FB, 40), fill=WHITE, anchor="mm")
    d.text((W / 2, 1845), "by Urban Sports & Rehab Centre", font=F(FBOLD, 32), fill=(190, 205, 220), anchor="mm")
    canvas = canvas.convert("RGB"); canvas.save(out, quality=95)
    canvas.crop((0, 240, 1080, 1680)).save(out.replace(".png", "_grid34.png"))
    print("wrote", out, "faces y:", {k: int(v) for k, v in face_y.items()}, "chins:", {k: int(v) for k, v in chin.items()})


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "A")

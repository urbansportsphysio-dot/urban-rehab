"""YouTube 16:9 thumbnail (1280x720) for the full ACL episode, from the client's duo photo.
Photo on the right (faces kept clear), title block on the left; bottom-right kept free for YouTube's timestamp.
usage: python youtube_thumb.py <out.png>
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from thumbnail import F, FB, FBOLD, BG, YELLOW, RED, WHITE, MIC_BLUE, MIC_GREEN, chip, shadow_text, mic_badge  # noqa: E402

W, H = 1280, 720
FACES = {"P": (279, 229, 178), "Y": (773, 275, 197)}


def main(out):
    ph = Image.open(os.path.join(HERE, "assets", "thumb_photo.jpg")).convert("RGB")
    ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.1)).enhance(1.06)
    s = 0.74; ph = ph.resize((int(ph.width * s), int(ph.height * s)), Image.LANCZOS)
    ox, oy = W - ph.width + 10, -40
    canvas = Image.new("RGB", (W, H), BG); canvas.paste(ph, (ox, oy))
    xs = np.arange(W)[None, :] * np.ones((H, 1))
    m = np.clip(1 - (xs - ox) / 200, 0, 1) * (xs < ox + 200) + (xs < ox)  # fade the photo's left edge into navy
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas, Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))).convert("RGBA")
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([-200, 120, 560, 760], fill=50)
    gl = Image.new("RGBA", (W, H), MIC_GREEN + (0,)); gl.putalpha(glow.filter(ImageFilter.GaussianBlur(120))); canvas.alpha_composite(gl)

    b = mic_badge(150); canvas.alpha_composite(b, (40, 30))
    d = ImageDraw.Draw(canvas)
    d.text((205, 72), "THE HEALING MIC", font=F(FB, 38), fill=WHITE, anchor="lm")
    d.text((205, 116), "PODCAST", font=F(FBOLD, 26), fill=(170, 200, 225), anchor="lm")
    chip(canvas, 205, 238, "FULL EPISODE", F(FB, 38), RED, WHITE, padx=28, pady=14)
    shadow_text(canvas, (40, 350), "ACL", F(FB, 150), WHITE, 10, anchor="lm")
    shadow_text(canvas, (40, 475), "INJURY", F(FB, 128), WHITE, 10, anchor="lm")
    shadow_text(canvas, (44, 568), "Recovery · Rehab · Return to Sport", F(FB, 36), YELLOW, 6, anchor="lm")
    d.text((128, 684), "Urban Sports & Rehab Centre", font=F(FB, 30), fill=WHITE, anchor="lm")
    urb = Image.open(os.path.join(HERE, "assets", "badge_urban.png")).convert("RGBA")
    urb = urb.resize((70, int(70 * urb.height / urb.width)), Image.LANCZOS); canvas.alpha_composite(urb, (44, H - urb.height - 16))

    d.text((44, 615), "with Yamuna & Puganesheswary", font=F(FBOLD, 28), fill=(200, 215, 230), anchor="lm")
    canvas.convert("RGB").save(out, quality=95)
    print("wrote", out, "faces at", {k: (int(ox + v[0] * s), int(oy + v[1] * s)) for k, v in FACES.items()})


if __name__ == "__main__":
    main(sys.argv[1])

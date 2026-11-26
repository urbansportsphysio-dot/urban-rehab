"""YouTube 16:9 thumbnail (1280x720) for "ACL Injury: Why Recovery Takes 1 Year" (Yamuna & Amirul).
Photo: IMG_9013.MOV @ 398.93 s (both smiling), 4K portrait frame. Photo on the right with faces kept clear of
the title block on the left; bottom-right only holds legs/chairs, so YouTube's duration badge covers nothing important.
usage: python youtube_thumb_amirul.py <frame_4k.png | assets/thumb_photo_amirul.jpg> <out.png>
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from thumbnail import F, FB, FBOLD, BG, YELLOW, RED, WHITE, MIC_GREEN, chip, shadow_text, mic_badge  # noqa: E402

W, H = 1280, 720
CROP = (100, 900, 2160, 2846)  # in the 2160x3840 frame: both people, head to knee
FACES = {"Yamuna": (405, 1600, 414), "Amirul": (1800, 1326, 432)}  # Haar centre + size in the 4K frame
TEXT_MAX_W = 500


def fit(text, font_path, size, max_w):
    while size > 20:
        f = F(font_path, size)
        l, _, r, _ = f.getbbox(text)
        if r - l <= max_w:
            return f
        size -= 2
    return F(font_path, size)


def main(src, out):
    ph = Image.open(src).convert("RGB")
    if ph.size == (2160, 3840):
        ph = ph.crop(CROP)
        ph.save(os.path.join(HERE, "assets", "thumb_photo_amirul.jpg"), quality=92)
    ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.08)).enhance(1.06)
    s = H / ph.height
    ph = ph.resize((int(ph.width * s), H), Image.LANCZOS)
    ox = W - ph.width + 18
    canvas = Image.new("RGB", (W, H), BG); canvas.paste(ph, (ox, 0))
    xs = np.arange(W)[None, :] * np.ones((H, 1))
    fade = 120
    m = np.clip(1 - (xs - ox) / fade, 0, 1) * (xs < ox + fade) + (xs < ox)  # fade the photo's left edge into navy
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas,
                             Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))).convert("RGBA")
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([-260, 100, 520, 800], fill=55)
    gl = Image.new("RGBA", (W, H), MIC_GREEN + (0,)); gl.putalpha(glow.filter(ImageFilter.GaussianBlur(120)))
    canvas.alpha_composite(gl)

    b = mic_badge(118); canvas.alpha_composite(b, (36, 26))
    d = ImageDraw.Draw(canvas)
    d.text((168, 64), "THE HEALING MIC", font=F(FB, 34), fill=WHITE, anchor="lm")
    d.text((168, 104), "PODCAST", font=F(FBOLD, 24), fill=(170, 200, 225), anchor="lm")
    chip(canvas, 150, 196, "FULL EPISODE", F(FB, 30), RED, WHITE, padx=24, pady=12)

    shadow_text(canvas, (36, 318), "ACL", fit("ACL", FB, 150, TEXT_MAX_W), WHITE, 9, anchor="lm")
    shadow_text(canvas, (38, 430), "RECOVERY", fit("RECOVERY", FB, 120, TEXT_MAX_W), WHITE, 8, anchor="lm")
    shadow_text(canvas, (38, 522), "TAKES 1 YEAR?", fit("TAKES 1 YEAR?", FB, 100, TEXT_MAX_W), YELLOW, 7, anchor="lm")
    d.text((40, 592), "with Yamuna & Amirul", font=F(FBOLD, 30), fill=(205, 218, 232), anchor="lm")

    urb = Image.open(os.path.join(HERE, "assets", "badge_urban.png")).convert("RGBA")
    urb = urb.resize((66, int(66 * urb.height / urb.width)), Image.LANCZOS)
    canvas.alpha_composite(urb, (38, H - urb.height - 18))
    d.text((118, H - 18 - urb.height / 2), "Urban Sports & Rehab Centre", font=F(FB, 28), fill=WHITE, anchor="lm")
    canvas.convert("RGB").save(out, quality=95)
    print("wrote", out, "photo x0", ox, "faces", {k: (int(ox + (x - CROP[0]) * s), int((y - CROP[1]) * s), int(z * s))
                                                   for k, (x, y, z) in FACES.items()})


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

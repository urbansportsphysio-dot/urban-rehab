"""TikTok covers for the skit "Bila Fisio & Pesakit terserempak kat luar...", in the video's sticker-comic look
(ink / cream / Fisio blue / Pesakit coral / sun yellow, Baloo 2 + Caveat + Inter).
Sizes: 1080x1440 (3:4, the clinic's usual cover) and 1080x1920 (9:16, same as the video; key text inside the centre 3:4
band y 240..1680).
Photo: WA0029 @ 8.4 s, original 720x1280 clip. Both are smiling at the camera; this is the sharpest frame of that moment
(Laplacian variance on both faces).
Graphics are checked against the MediaPipe head mask of each person (overlap must be 0 px).
usage: python thumbnail.py VID-20261209-WA0029.mp4 selfie_multiclass.tflite <fonts_dir> <logo_urban.png> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402

W, T, SCALE, OX = 1080, 8.4, 1.9, -177         # source 720x1280 -> 1368x2432, both people centred and big
INK, CREAM, BLUE, CORAL, SUN, WHITE = (23, 21, 28), (255, 246, 229), (46, 107, 255), (255, 90, 95), (255, 210, 63), (255, 255, 255)
LAYOUTS = {   # oy: photo offset; y: centre lines of each block
    "34": dict(H=1440, oy=-410, chip=100, l1=236, l2=372, grin=1090, cta=1290, logo=None, footer=None),
    "916": dict(H=1920, oy=-190, chip=318, l1=454, l2=590, grin=1260, cta=1450, logo=80, footer=1770),
}
HEAD_CROPS = [(20, 360, 360, 780), (400, 360, 720, 780)]   # source-frame boxes for the head audit (patient, physio)


def font(d, name, size):
    f = ImageFont.truetype(os.path.join(d, name + ".woff2"), size)
    if name.startswith("Inter"):
        f.set_variation_by_axes([int(name.split("-")[1])])
    return f


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")


def sticker(over, cx, cy, parts, f, bg=WHITE, rot=0.0, padx=34, pady=18, border=6, shadow=9, radius=26):
    """comic sticker: rounded box, thick ink border, hard offset ink shadow; parts = [(text, colour)]"""
    asc, desc = f.getbbox("Hgy")[1], f.getbbox("Hgy")[3]
    tw = sum(f.getlength(t) for t, _ in parts); th = desc - asc
    w, h = int(tw + 2 * padx), int(th + 2 * pady)
    img = Image.new("RGBA", (w + shadow + 2, h + shadow + 2), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([shadow, shadow, w - 1 + shadow, h - 1 + shadow], radius=radius, fill=INK)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=radius, fill=bg, outline=INK, width=border)
    x = padx
    for t, col in parts:
        d.text((x, pady - asc), t, font=f, fill=col); x += f.getlength(t)
    if rot:
        img = img.rotate(rot, expand=True, resample=Image.BICUBIC)
    over.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))
    return w


def fit(fd, name, parts, size, maxw):
    while font(fd, name, size).getlength("".join(t for t, _ in parts)) + 70 > maxw:
        size -= 2
    return font(fd, name, size)


def main(src, model, fd, logo, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]
    seg = HeadSeg(model)
    fr = grab(src, T)
    ph = fr.resize((int(fr.width * SCALE), int(fr.height * SCALE)), Image.LANCZOS)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2.2, percent=65, threshold=2))
    ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.1)).enhance(1.04)
    canvas = Image.new("RGB", (W, H), CREAM); canvas.paste(ph, (OX, L["oy"])); photo = canvas.copy()
    # soft cream wash behind the headline so the stickers sit on a calm wall
    ys = np.arange(H)[:, None] * np.ones((1, W))
    m = np.clip(1 - (ys - (L["l2"] + 40)) / 160, 0, 1) * 0.55
    canvas = Image.composite(Image.new("RGB", (W, H), CREAM), canvas, Image.fromarray((m * 255).astype(np.uint8))).convert("RGBA")

    over = Image.new("RGBA", (W, H), (0, 0, 0, 0)); CX, MAXW = W * 0.5, W * 0.9
    sticker(over, CX, L["chip"], [("BILA TERSEREMPAK KAT LUAR...", INK)], font(fd, "Inter-900", 40), bg=SUN, rot=1.5, pady=16, radius=18)
    p1 = [("Fisio lupa ", INK), ("NAMA,", BLUE)]
    p2 = [("Pesakit lupa ", INK), ("SENAMAN!", CORAL)]
    f12 = min(fit(fd, "Baloo2-800", p1, 96, MAXW), fit(fd, "Baloo2-800", p2, 96, MAXW), key=lambda f: f.size)
    sticker(over, CX, L["l1"], p1, f12, rot=-2)
    sticker(over, CX, L["l2"], p2, f12, rot=1.5)
    # handwritten aside on the bodies (not on a face)
    hw = font(fd, "Caveat-700", 86); txt = "*senyum je la...*"
    tl = Image.new("RGBA", (W, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(tl)
    for dx, dy in ((5, 5),):
        d.text((W / 2 + dx, 80 + dy), txt, font=hw, fill=INK, anchor="mm")
    d.text((W / 2, 80), txt, font=hw, fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=INK)
    tl = tl.rotate(-4, resample=Image.BICUBIC); over.alpha_composite(tl, (0, int(L["grin"] - 80)))
    sticker(over, CX, L["cta"], [("TENGOK SAMPAI HABIS", WHITE)], font(fd, "Baloo2-800", 64), bg=CORAL, rot=-1.5, padx=40)
    if L["logo"] is not None:
        lg = Image.open(logo).convert("RGB").resize((130, 129), Image.LANCZOS)
        card = Image.new("RGBA", (lg.width + 28, lg.height + 28), (0, 0, 0, 0)); dc = ImageDraw.Draw(card)
        dc.rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=24, fill=WHITE, outline=INK, width=5)
        card.paste(lg, (14, 14)); over.alpha_composite(card, ((W - card.width) // 2, L["logo"]))
    if L["footer"]:
        sticker(over, CX, L["footer"], [("WHATSAPP ", CORAL), ("017-800 8083", WHITE)], font(fd, "Inter-900", 44), bg=INK, padx=36)
        d = ImageDraw.Draw(over)
        d.text((W / 2, L["footer"] + 78), "Urban Sports & Rehab Centre, Taman Mount Austin JB", font=font(fd, "Inter-800", 30),
               fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=INK)
    canvas.alpha_composite(over)

    # head audit on the photo, one crop per person
    head = np.zeros((H, W), bool)
    for bx in HEAD_CROPS:
        x0, y0, x1, y1 = (int(v * SCALE) + o for v, o in zip(bx, (OX, L["oy"], OX, L["oy"])))
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        head[y0:y1, x0:x1] |= seg.head_mask(photo.crop((x0, y0, x1, y1)))
    hit = int(((np.asarray(over.getchannel("A")) > 40) & head).sum())
    canvas.convert("RGB").save(out, quality=94)
    hy = np.where(head.any(1))[0]; hx = np.where(head.any(0))[0]
    print("wrote", out, "head box", (int(hx.min()), int(hy.min()), int(hx.max()), int(hy.max())), "overlap px", hit)


if __name__ == "__main__":
    main(*sys.argv[1:7])

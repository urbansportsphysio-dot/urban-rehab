"""TikTok covers for "Slip disk? Kena operasi ke?" (Yamuna Ganesan), in the video's clinical-card look (navy / electric blue /
alert red / mint, Bricolage Grotesque + Inter): 1080x1440 (3:4, the clinic's usual cover) and 1080x1920 (9:16, same as the
video; key text inside the centre 3:4 band y 240..1680).
Photo: WA0009 @ 72.646 s (smiling to camera, holding the spine model; sharpest frame of that smile).
Graphics are checked against the MediaPipe head mask of the photo (overlap must be 0 px).
usage: python -I thumbnail.py VID-20261209-WA0009.mp4 selfie_multiclass.tflite <fonts_dir> <logo_src.jpg> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402

W, T = 1080, 72.646
NAVY, BLUE, RED, MINT, WHITE = (11, 30, 63), (47, 107, 255), (255, 59, 59), (16, 201, 143), (255, 255, 255)
SCALE = 1.8                      # source 720x1280 -> 1296x2304
FACE_SRC = (240, 650)            # face centre in the source frame (measured from the head mask)
LAYOUTS = {
    "34": dict(H=1440, face=(430, 760), tag=92, l1=212, l2=352, bub=(820, 560), card=1170, more=1335, logo=None, footer=None),
    "916": dict(H=1920, face=(430, 1000), tag=330, l1=452, l2=592, bub=(820, 800), card=1410, more=1575, logo=60, footer=1790),
}


def font(d, name, size):
    f = ImageFont.truetype(os.path.join(d, name + ".woff2"), size)
    if name.startswith("Inter"):                     # variable font (600-900): pick the weight in the file name
        f.set_variation_by_axes([int(name.split("-")[1])])
    return f


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")


def shadowed(canvas, img, x, y, blur=12, alpha=0.45, dy=10):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sh.putalpha(img.getchannel("A").filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * alpha)))
    pad = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); pad.alpha_composite(sh, (int(x), int(y + dy))); pad.alpha_composite(img, (int(x), int(y)))
    canvas.alpha_composite(pad)


def pill(canvas, cx, cy, text, f, bg, fg, padx=30, pady=16, radius=999, rot=0, icon=None):
    l, t, r, b = f.getbbox(text); th = b - t
    ic = int(th * 1.25) if icon else 0; gap = int(th * 0.45) if icon else 0
    w, h = r - l + 2 * padx + ic + gap, th + 2 * pady
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=min(radius, h // 2), fill=bg)
    if icon == "check":
        cx0, cy0, rr = padx + ic / 2, h / 2, ic / 2
        d.ellipse([cx0 - rr, cy0 - rr, cx0 + rr, cy0 + rr], fill=MINT)
        lw = max(5, ic // 8)
        d.line([(cx0 - rr * 0.45, cy0 + rr * 0.02), (cx0 - rr * 0.1, cy0 + rr * 0.38), (cx0 + rr * 0.48, cy0 - rr * 0.35)], fill=WHITE, width=lw, joint="curve")
    d.text((padx + ic + gap - l, pady - t), text, font=f, fill=fg)
    if rot:
        img = img.rotate(rot, expand=True, resample=Image.BICUBIC)
    shadowed(canvas, img, cx - img.width / 2, cy - img.height / 2)
    return img.size


def card_line(canvas, cx, cy, parts, size, fd, icon=True):
    """white rounded card with a mint check and mixed-colour text parts [(text, colour, font_name)]"""
    fs = [font(fd, n, size) for _, _, n in parts]
    widths = [f.getlength(tx) for (tx, _, _), f in zip(parts, fs)]
    asc = max(f.getbbox("Hg")[1] for f in fs); desc = max(f.getbbox("Hg")[3] for f in fs); th = desc - asc
    ic = int(th * 1.15); gap = 22; padx, pady = 34, 26
    w, h = int(sum(widths) + ic + gap + 2 * padx), th + 2 * pady
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=30, fill=WHITE)
    cx0, cy0, rr = padx + ic / 2, h / 2, ic / 2
    d.ellipse([cx0 - rr, cy0 - rr, cx0 + rr, cy0 + rr], fill=MINT)
    d.line([(cx0 - rr * 0.45, cy0 + rr * 0.02), (cx0 - rr * 0.1, cy0 + rr * 0.38), (cx0 + rr * 0.48, cy0 - rr * 0.35)], fill=WHITE, width=max(6, ic // 8), joint="curve")
    x = padx + ic + gap
    for (tx, col, _), f, wd in zip(parts, fs, widths):
        d.text((x, pady - asc), tx, font=f, fill=col); x += wd
    shadowed(canvas, img, cx - w / 2, cy - h / 2, blur=16, alpha=0.5, dy=12)


def bubble(canvas, cx, cy, text, f):
    lines = text.split("\n"); lh = int(f.size * 1.18); padx, pady, tail = 30, 22, 40
    tw = max(int(f.getlength(l)) for l in lines); w, h = tw + 2 * padx, lh * len(lines) + 2 * pady
    img = Image.new("RGBA", (w + 4, h + tail + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w, h], radius=30, fill=BLUE)
    tx = w * 0.22
    d.polygon([(tx - 8, h - 4), (tx + 34, h - 4), (tx - 34, h + tail)], fill=BLUE)
    for i, ln in enumerate(lines):
        d.text((w / 2, pady + i * lh + lh / 2), ln, font=f, fill=WHITE, anchor="mm")
    img = img.rotate(4, expand=True, resample=Image.BICUBIC)
    shadowed(canvas, img, cx - img.width / 2, cy - img.height / 2)


def main(src, model, fd, logo, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]
    seg = HeadSeg(model)
    fr = grab(src, T)
    ph = fr.resize((int(fr.width * SCALE), int(fr.height * SCALE)), Image.LANCZOS)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2.4, percent=70, threshold=2))
    ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.08)).enhance(1.05)
    fx, fy = FACE_SRC[0] * SCALE, FACE_SRC[1] * SCALE
    ox = int(min(0, max(W - ph.width, L["face"][0] - fx))); oy = int(min(0, max(H - ph.height, L["face"][1] - fy)))
    canvas = Image.new("RGB", (W, H), NAVY); canvas.paste(ph, (ox, oy)); photo = canvas.copy()
    # navy fades: headline band on top, card band at the bottom
    ys = np.arange(H)[:, None] * np.ones((1, W))
    top_end = L["l2"] + 120
    m = np.maximum(np.clip(1 - (ys - top_end) / 190, 0, 1) * 0.9, np.clip((ys - (L["card"] - 170)) / 220, 0, 1) * 0.88)
    canvas = Image.composite(Image.new("RGB", (W, H), NAVY), canvas, Image.fromarray((m * 255).astype(np.uint8))).convert("RGBA")

    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    CX = W * 0.5
    pill(over, CX, L["tag"], "DOKTOR KATA SLIP DISK...", font(fd, "Inter-900", 44), RED, WHITE, padx=34, pady=18)
    for txt, col, y in (("SLIP DISK =", WHITE, L["l1"]), ("WAJIB OPERASI?", RED, L["l2"])):
        sz = 150
        while font(fd, "BricolageGrotesque-800", sz).getlength(txt) > W * 0.9:
            sz -= 4
        fnt = font(fd, "BricolageGrotesque-800", sz)
        tl = Image.new("RGBA", (W, sz + 60), (0, 0, 0, 0))
        ImageDraw.Draw(tl).text((W / 2, (sz + 60) / 2), txt, font=fnt, fill=col, anchor="mm")
        shadowed(over, tl, 0, y - (sz + 60) / 2, blur=14, alpha=0.6, dy=8)
    bubble(over, *L["bub"], "Tak\nsemestinya!", font(fd, "BricolageGrotesque-800", 50))
    card_line(over, CX, L["card"], [("Ramai pulih ", NAVY, "Inter-900"), ("TANPA operasi", BLUE, "Inter-900")], 54, fd)
    tm = Image.new("RGBA", (W, 120), (0, 0, 0, 0))
    ImageDraw.Draw(tm).text((W / 2, 60), "TENGOK SAMPAI HABIS", font=font(fd, "Inter-900", 60), fill=WHITE, anchor="mm")
    shadowed(over, tm, 0, L["more"] - 60, blur=10, alpha=0.6, dy=5)
    if L["logo"] is not None:
        lg = Image.open(logo).convert("RGB").crop((145, 155, 1070, 1030))
        lg = lg.resize((150, int(150 * lg.height / lg.width)), Image.LANCZOS)
        card = Image.new("RGBA", (lg.width + 24, lg.height + 24), (0, 0, 0, 0))
        ImageDraw.Draw(card).rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=24, fill=WHITE)
        card.paste(lg, (12, 12)); shadowed(over, card, (W - card.width) // 2, L["logo"])
    if L["footer"]:
        d = ImageDraw.Draw(over)
        d.text((W / 2, L["footer"]), "Urban Sports & Rehab Centre", font=font(fd, "Inter-900", 46), fill=WHITE, anchor="mm")
        d.text((W / 2, L["footer"] + 58), "WhatsApp 017-800 8083", font=font(fd, "Inter-800", 34), fill=(184, 200, 238), anchor="mm")
    canvas.alpha_composite(over)

    # head audit on the photo
    hx0, hy0 = max(0, int(L["face"][0] - 400)), max(0, int(L["face"][1] - 460))
    hsub = photo.crop((hx0, hy0, min(W, hx0 + 800), min(H, hy0 + 920)))
    head = np.zeros((H, W), bool)
    head[hy0:hy0 + hsub.height, hx0:hx0 + hsub.width] = seg.head_mask(hsub)
    hit = int(((np.asarray(over.getchannel("A")) > 40) & head).sum())
    canvas.convert("RGB").save(out, quality=94)
    hy = np.where(head.any(1))[0]; hx = np.where(head.any(0))[0]
    print("wrote", out, "head box", (int(hx.min()), int(hy.min()), int(hx.max()), int(hy.max())), "overlap px", hit)


if __name__ == "__main__":
    main(*sys.argv[1:7])

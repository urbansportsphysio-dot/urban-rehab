"""TikTok covers for "Sekali fisio, terus sembuh?" in the video's own look (teal glass, mint/coral, Outfit + Space Mono).
Photo: VID-20261204-WA0007 @ 3.3 s (looking into the lens, one finger up: "sekali").
Writes 1080x1440 (3:4) and 1080x1920 (9:16, same as the video; key text inside the TikTok safe zone).
Graphics are checked against the MediaPipe head mask (overlap must be 0).

usage: python -I cover.py VID-20261204-WA0007.mp4 logo_urban.png selfie_multiclass.tflite out_dir
"""
import io, os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402

T = 3.3
W = 1080
TEAL, MINT, CORAL, CREAM, INK = (9, 36, 34), (127, 224, 194), (255, 122, 92), (255, 246, 234), (15, 42, 40)
LAYOUTS = {   # face centre / width on the cover; y of each block
    "34": dict(H=1440, face=(560, 820, 270), pill=150, l1=226, l2=318, tag=150, card=1262, logo=None, footer=None, fade=(560, 170)),
    "916": dict(H=1920, face=(540, 1150, 260), pill=420, l1=496, l2=588, tag=420, card=1380, logo=340, footer=1620, fade=(840, 180)),
}


def outfit(size, weight="Black"):
    f = ImageFont.truetype(os.path.join(HERE, "fonts", "Outfit-var.woff2"), size)
    f.set_variation_by_name(weight)
    return f


def mono(size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", "SpaceMono-Bold.woff2"), size)


def grab(src, t):
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                         capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGB")


def shadowed(canvas, img, xy, blur=16, alpha=110, off=(0, 12)):
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
    sh.putalpha(img.getchannel("A").point(lambda v: v * alpha // 255).filter(ImageFilter.GaussianBlur(blur)))
    canvas.alpha_composite(sh, (int(xy[0] + off[0]), int(xy[1] + off[1])))
    canvas.alpha_composite(img, (int(xy[0]), int(xy[1])))


def glass(w, h, r=30, fill=TEAL + (224,), line=MINT + (140,)):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(img).rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=fill, outline=line, width=3)
    return img


def text_line(txt, font, fill, stroke=0):
    l, t, r, b = font.getbbox(txt, stroke_width=stroke)
    img = Image.new("RGBA", (r - l + 8, b - t + 8), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((4 - l, 4 - t), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=(5, 20, 19))
    return img


def main(src, logo, model, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    seg = HeadSeg(model)
    fr = grab(src, T)
    p = seg.probs(fr)
    n, _, st, cen = cv2.connectedComponentsWithStats((p[..., 3] > 0.5).astype(np.uint8))
    k = max(range(1, n), key=lambda i: st[i][4])
    fx, fy, fw = cen[k][0] * fr.width / 256, cen[k][1] * fr.height / 256, st[k][2] * fr.width / 256
    for name, L in LAYOUTS.items():
        H = L["H"]; cx, cy, cw = L["face"]
        s = max(cw / fw, W / fr.width)
        ph = fr.resize((int(fr.width * s), int(fr.height * s)), Image.LANCZOS)
        ph = ph.filter(ImageFilter.UnsharpMask(radius=2.4, percent=80, threshold=2))
        ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.08)).enhance(1.05)
        ox = int(min(0, max(W - ph.width, cx - fx * s))); oy = int(min(0, max(H - ph.height, cy - fy * s)))
        canvas = Image.new("RGB", (W, H), (11, 29, 28)); canvas.paste(ph, (ox, oy)); photo = canvas.copy()
        # teal scrims: top (title) and bottom (card)
        ys = np.arange(H)[:, None] * np.ones((1, W))
        f0, fl = L["fade"]
        m = np.maximum(np.clip(1 - (ys - f0) / fl, 0, 1) * 0.86, np.clip((ys - (L["card"] - 140)) / 220, 0, 1) * 0.82)
        canvas = Image.composite(Image.new("RGB", (W, H), (7, 26, 25)), canvas, Image.fromarray((m * 255).astype(np.uint8))).convert("RGBA")
        over = Image.new("RGBA", (W, H), (0, 0, 0, 0))

        X0 = 120  # left edge of every block (TikTok side crop + matches the video)
        if L["logo"]:
            lg = Image.open(logo).convert("RGBA"); lg = lg.resize((112, int(112 * lg.height / lg.width)), Image.LANCZOS)
            over.alpha_composite(lg, (X0, L["logo"] - lg.height // 2 - 60))
        # pill + coral tag (same row)
        pf = mono(32); pt = text_line("SESI 01", pf, MINT)
        pill = glass(pt.width + 44, 62, r=31); pill.alpha_composite(pt, (22, (62 - pt.height) // 2))
        shadowed(over, pill, (X0, L["pill"]))
        tf = outfit(36, "ExtraBold"); tt = text_line("Tak semestinya", tf, (255, 255, 255))
        tag = Image.new("RGBA", (tt.width + 96, 66), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
        td.rounded_rectangle([0, 0, tag.width - 1, 65], radius=33, fill=CORAL)
        tag.alpha_composite(tt, (24, (66 - tt.height) // 2)); xx = tt.width + 44
        td.line([(xx, 22), (xx + 22, 44)], fill=(255, 255, 255), width=6); td.line([(xx, 44), (xx + 22, 22)], fill=(255, 255, 255), width=6); tag = tag.rotate(-4, expand=True, resample=Image.BICUBIC)
        shadowed(over, tag, (X0 + 768 - tag.width, L["tag"] - 4), alpha=140)
        # title
        size = 112
        while outfit(size).getlength("TERUS SEMBUH?") > 740:
            size -= 2
        l1 = text_line("SEKALI FISIO,", outfit(size), CREAM, stroke=3)
        l2 = text_line("TERUS SEMBUH?", outfit(size), MINT, stroke=3)
        shadowed(over, l1, (X0 - 4, L["l1"]), blur=20, alpha=150)
        shadowed(over, l2, (X0 - 4, L["l2"]), blur=20, alpha=150)
        # coral hand-drawn strike through line 2
        d = ImageDraw.Draw(over); y = L["l2"] + l2.height * 0.55; x1 = X0 + l2.width - 6
        pts = [(X0 + 4, y + 6), (X0 + 160, y - 8), (X0 + 330, y + 6), (X0 + 500, y - 6), (x1, y + 2)]
        d.line(pts, fill=CORAL + (255,), width=13, joint="curve")
        d.line([(X0 + 24, y + 30), (X0 + 260, y + 16), (X0 + 520, y + 34), (x1 - 20, y + 22)], fill=CORAL + (235,), width=9, joint="curve")
        # bottom card: check + promise
        card = glass(768, 150, r=34)
        cd = ImageDraw.Draw(card)
        cd.ellipse([30, 30, 120, 120], fill=MINT)
        cd.line([(52, 76), (69, 93), (99, 59)], fill=INK, width=9, joint="curve")
        card.alpha_composite(text_line("FOKUS", mono(28), MINT), (148, 24))
        card.alpha_composite(text_line("Cara pemulihan yang betul", outfit(46, "ExtraBold"), CREAM), (146, 64))
        shadowed(over, card, (X0, L["card"]), alpha=140)
        if L["footer"]:
            d.text((X0 + 330, L["footer"]), "Urban Sports & Rehab Centre", font=outfit(40, "Bold"), fill=CREAM, anchor="mm")
            d.text((X0 + 330, L["footer"] + 52), "WhatsApp 017-800 8083", font=outfit(32, "Medium"), fill=MINT, anchor="mm")
        canvas.alpha_composite(over)

        head = seg.head_mask(photo)
        hit = int(((np.asarray(over.getchannel("A")) > 40) & head).sum())
        out = os.path.join(out_dir, f"UrbanRehab_SekaliFisio_cover_{name}.jpg")
        canvas.convert("RGB").save(out, quality=94)
        hy, hx = np.where(head.any(1))[0], np.where(head.any(0))[0]
        print("wrote", out, "scale", round(s, 2), "head", (int(hx.min()), int(hy.min()), int(hx.max()), int(hy.max())), "overlap px", hit)


if __name__ == "__main__":
    main(*sys.argv[1:5])

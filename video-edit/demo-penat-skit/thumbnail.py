"""TikTok covers: 1080x1440 (3:4, same layout as the clinic's earlier covers) and 1080x1920 (9:16, same as the video) for the "POV: tunjuk exercise susah" skit.
Photo: WA0016 @ 8.8 s (therapist catching his breath with a cup of water; sharp, face clear).
(First version used WA0015 @ 51.6 s; client asked for a more proper photo.)
Face found with the MediaPipe face-skin blob; graphics checked against the head mask (overlap must be 0).
usage: python -I thumbnail.py VID-20261201-WA0016.mp4 selfie_multiclass.tflite out.jpg [34|916]
"""
import os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-st-physio-acl"))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
from thumbnail import F, FB, FBOLD, BG, YELLOW, RED, WHITE, NAVY, MIC_GREEN, chip, shadow_text  # noqa: E402
from render_short import HeadSeg  # noqa: E402

W = 1080
T = 8.8
PICK_X = 0.6  # only the therapist is in this shot
# 3:4 cover (TikTok grid) and 9:16 cover (same shape as the video; key text kept inside the centre 3:4 band y 240..1680)
LAYOUTS = {
    "34": dict(H=1440, face=(640, 800, 175), top=430, bot=1100, pill=92, l1=228, l2=352, bub=(255, 690), chip=1210, more=1335, footer=None),
    "916": dict(H=1920, face=(640, 1050, 175), top=680, bot=1350, pill=330, l1=466, l2=590, bub=(255, 940), chip=1460, more=1585, footer=1800),
}


def grab(src, t):
    out = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                         capture_output=True, check=True).stdout
    import io
    return Image.open(io.BytesIO(out)).convert("RGB")  # ffmpeg applies the rotation -> 720x1280 portrait


def face(seg, img):
    p = seg.probs(img)
    n, _, st, cen = cv2.connectedComponentsWithStats((p[..., 3] > 0.5).astype(np.uint8))
    big = max(st[i][4] for i in range(1, n))
    k = min((i for i in range(1, n) if st[i][4] >= 0.25 * big), key=lambda i: abs(cen[i][0] / 256 - PICK_X))
    return cen[k][0] * img.width / 256, cen[k][1] * img.height / 256, st[k][2] * img.width / 256


def bubble(canvas, cx, cy, text, size=46):
    f = F(FBOLD, size); lines = text.split("\n")
    lh = int(size * 1.25); pw, ph, tail = 34, 24, 46
    tw = max(int(f.getlength(l)) for l in lines); w, h = tw + 2 * pw, lh * len(lines) + 2 * ph
    img = Image.new("RGBA", (w + 6, h + tail + 6), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w, h], radius=34, fill=(255, 255, 255, 250), outline=(20, 30, 50), width=4)
    tx = w * 0.3
    d.polygon([(tx - 26, h - 3), (tx + 16, h - 3), (tx - 34, h + tail)], fill=(255, 255, 255, 250))
    d.line([(tx - 26, h - 1), (tx - 34, h + tail), (tx + 16, h - 1)], fill=(20, 30, 50), width=4)
    for i, ln in enumerate(lines):
        d.text((w / 2, ph + i * lh + lh / 2), ln, font=f, fill=NAVY, anchor="mm")
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh.putalpha(img.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: v // 2))
    canvas.alpha_composite(sh, (int(cx - w / 2) + 5, int(cy - h / 2) + 8)); canvas.alpha_composite(img, (int(cx - w / 2), int(cy - h / 2)))


def clock_chip(canvas, cx, cy, text, size=58):
    f = F(FB, size); l, t, r, b = f.getbbox(text); th = b - t
    pw, ph = 36, 22; ic = int(th * 1.3); gap = int(th * 0.45)
    w, h = r - l + 2 * pw + ic + gap, th + 2 * ph
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=28, fill=YELLOW)
    ccx, ccy, rr = pw + ic / 2, h / 2, ic / 2; lw = max(4, ic // 9)
    d.ellipse([ccx - rr, ccy - rr, ccx + rr, ccy + rr], outline=NAVY, width=lw)
    d.line([(ccx, ccy), (ccx, ccy - rr * 0.62)], fill=NAVY, width=lw); d.line([(ccx, ccy), (ccx + rr * 0.5, ccy)], fill=NAVY, width=lw)
    d.text((pw + ic + gap - l, ph - t), text, font=f, fill=NAVY)
    img = img.rotate(-3, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh.putalpha(img.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: v // 2))
    canvas.alpha_composite(sh, (int(cx - img.width / 2) + 6, int(cy - img.height / 2) + 10))
    canvas.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))


def battery(canvas, cx, cy, level):
    """Red 'TENAGA THERAPIST' battery, same look as in the video."""
    bw, bh, lw, pad = 440, 112, 8, 12
    img = Image.new("RGBA", (bw + 40, bh + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([4, 4, bw, bh], radius=22, fill=(20, 24, 32, 225), outline=WHITE, width=lw)
    d.rounded_rectangle([bw + 4, bh * 0.32, bw + 30, bh * 0.72], radius=8, fill=WHITE)
    fw = max(14, (bw - 2 * pad - 2 * lw) * level / 100)
    d.rounded_rectangle([4 + lw + pad, 4 + lw + pad, 4 + lw + pad + fw, bh - lw - pad], radius=10, fill=RED)
    d.text(((bw + 4) / 2, (bh + 4) / 2), f"{level}%", font=F(FB, 62), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    img = img.rotate(-3, expand=True, resample=Image.BICUBIC)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh.putalpha(img.getchannel("A").filter(ImageFilter.GaussianBlur(10)).point(lambda v: v // 2))
    canvas.alpha_composite(sh, (int(cx - img.width / 2) + 6, int(cy - img.height / 2) + 10))
    canvas.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))


def main(src, model, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; FACE_X, FACE_Y, FACE_W = L["face"]
    seg = HeadSeg(model)
    fr = grab(src, T)
    fx, fy, fw = face(seg, fr)
    s = max(FACE_W / fw, W / fr.width)  # always fill the width
    ph = fr.resize((int(fr.width * s), int(fr.height * s)), Image.LANCZOS)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.1)).enhance(1.06)
    ox = int(min(0, max(W - ph.width, FACE_X - fx * s))); oy = int(max(H - ph.height, FACE_Y - fy * s))  # may start below the top: the gap sits under the dark headline band
    canvas = Image.new("RGB", (W, H), BG); canvas.paste(ph, (ox, oy)); photo = canvas.copy()
    ys = np.arange(H)[:, None] * np.ones((1, W))
    m = np.maximum(np.clip(1 - (ys - L["top"]) / 170, 0, 1) * 0.88, np.clip((ys - L["bot"]) / 200, 0, 1) * 0.85)
    if oy > 0:
        m = np.maximum(m, np.clip(1 - (ys - oy) / 90, 0, 1))  # hide the photo's top edge
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas, Image.fromarray((m * 255).astype(np.uint8))).convert("RGBA")

    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    chip(over, W / 2, L["pill"], "POV: TUNJUK EXERCISE SUSAH...", F(FB, 46), RED, WHITE, padx=34, pady=18)
    for txt, col, y in (("TENAGA THERAPIST", WHITE, L["l1"]), ("TINGGAL 1%!", YELLOW, L["l2"])):
        size = 140
        while F(FB, size).getlength(txt) > W * 0.92:
            size -= 4
        shadow_text(over, (W / 2, y), txt, F(FB, size), col, 11)
    bubble(over, *L["bub"], "Sekejap...\nnak minum air...")
    battery(over, W / 2, L["chip"], 1)
    shadow_text(over, (W / 2, L["more"]), "TENGOK SAMPAI HABIS", F(FB, 66), WHITE, 8)
    if L["footer"]:
        lg = Image.open(os.path.join(HERE, "assets", "logo_src.jpg")).convert("RGB").crop((145, 155, 1070, 1030))
        lg = lg.resize((170, int(170 * lg.height / lg.width)), Image.LANCZOS)
        card = Image.new("RGBA", (lg.width + 26, lg.height + 26), (0, 0, 0, 0))
        ImageDraw.Draw(card).rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=24, fill=(255, 255, 255, 250))
        card.paste(lg, (13, 13)); over.alpha_composite(card, ((W - card.width) // 2, 50))
        d = ImageDraw.Draw(over)
        d.text((W / 2, L["footer"]), "Urban Sports & Rehab Centre", font=F(FB, 46), fill=WHITE, anchor="mm")
        d.text((W / 2, L["footer"] + 58), "WhatsApp 017-800 8083", font=F(FBOLD, 34), fill=(190, 210, 225), anchor="mm")
    canvas.alpha_composite(over)

    head = seg.head_mask(photo)
    hit = int(((np.asarray(over.getchannel("A")) > 40) & head).sum())
    canvas.convert("RGB").save(out, quality=94)
    hy = np.where(head.any(1))[0]; hx = np.where(head.any(0))[0]
    print("wrote", out, "scale", round(s, 2), "head box", (int(hx.min()), int(hy.min()), int(hx.max()), int(hy.max())), "overlap px", hit)


if __name__ == "__main__":
    main(*sys.argv[1:5])

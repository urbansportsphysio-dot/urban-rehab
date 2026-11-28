"""TikTok cover (1080x1440, 3:4, same layout as the clinic's earlier covers) for the "pesakit cerita" skit.
Photo: WA0020 @ 2.0 s (therapist frozen half-bent with the kettlebell, looking at the camera).
Face found with the MediaPipe face-skin blob; graphics checked against the head mask (overlap must be 0).
usage: python -I thumbnail.py VID-20261128-WA0020.mp4 selfie_multiclass.tflite out.jpg
"""
import os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-st-physio-acl"))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
from thumbnail import F, FB, FBOLD, BG, YELLOW, RED, WHITE, NAVY, chip, shadow_text  # noqa: E402
from render_short import HeadSeg  # noqa: E402

W, H = 1080, 1440
T = 2.0
FACE_X, FACE_Y, FACE_W = 690, 760, 210  # where the face lands on the cover


def grab(src, t):
    out = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                         capture_output=True, check=True).stdout
    import io
    return Image.open(io.BytesIO(out)).convert("RGB")  # ffmpeg applies the rotation -> 720x1280 portrait


def face(seg, img):
    p = seg.probs(img)
    n, _, st, cen = cv2.connectedComponentsWithStats((p[..., 3] > 0.5).astype(np.uint8))
    k = max(range(1, n), key=lambda i: st[i][4])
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


def main(src, model, out):
    seg = HeadSeg(model)
    fr = grab(src, T)
    fx, fy, fw = face(seg, fr)
    s = FACE_W / fw
    ph = fr.resize((int(fr.width * s), int(fr.height * s)), Image.LANCZOS)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.1)).enhance(1.06)
    ox = int(min(0, max(W - ph.width, FACE_X - fx * s))); oy = int(min(0, max(H - ph.height, FACE_Y - fy * s)))
    canvas = Image.new("RGB", (W, H), BG); canvas.paste(ph, (ox, oy)); photo = canvas.copy()
    ys = np.arange(H)[:, None] * np.ones((1, W))
    m = np.maximum(np.clip(1 - (ys - 430) / 170, 0, 1) * 0.88, np.clip((ys - 1100) / 200, 0, 1) * 0.85)
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas, Image.fromarray((m * 255).astype(np.uint8))).convert("RGBA")

    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    chip(over, W / 2, 92, "BILA PESAKIT CERITA KISAH HIDUP...", F(FB, 46), RED, WHITE, padx=34, pady=18)
    for txt, col, y in (("1 JAM KEMUDIAN", WHITE, 228), ("BELUM EXERCISE!", YELLOW, 352)):
        size = 140
        while F(FB, size).getlength(txt) > W * 0.92:
            size -= 4
        shadow_text(over, (W / 2, y), txt, F(FB, size), col, 11)
    bubble(over, 290, 640, "Dulu masa saya\nkecil kan...")
    clock_chip(over, W / 2, 1210, "THERAPIST KENA SABAR")
    shadow_text(over, (W / 2, 1335), "TENGOK SAMPAI HABIS", F(FB, 66), WHITE, 8)
    canvas.alpha_composite(over)

    head = seg.head_mask(photo)
    hit = int(((np.asarray(over.getchannel("A")) > 40) & head).sum())
    canvas.convert("RGB").save(out, quality=94)
    hy = np.where(head.any(1))[0]; hx = np.where(head.any(0))[0]
    print("wrote", out, "scale", round(s, 2), "head box", (int(hx.min()), int(hy.min()), int(hx.max()), int(hy.max())), "overlap px", hit)


if __name__ == "__main__":
    main(*sys.argv[1:4])

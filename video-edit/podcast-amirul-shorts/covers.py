"""TikTok covers (1080x1920) for the 7 Amirul/Yamuna ACL shorts, from 4K frames of IMG_9013.
Face found with the MediaPipe face-skin blobs and placed under the headline; key text stays in the centre 3:4 band
(y 240..1680) so the TikTok profile grid keeps it. After drawing, the MediaPipe head mask of the photo is compared
with the text pixels and any overlap is reported (must be 0 on the face).
usage: python -I covers.py IMG_9013.MOV selfie_multiclass.tflite out_dir [s1 s2 ...]
"""
import os, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "podcast-st-physio-acl"))
from thumbnail import F, FB, FBOLD, BG, YELLOW, RED, WHITE, MIC_BLUE, MIC_GREEN, chip, shadow_text, mic_badge  # noqa: E402
from render_short import HeadSeg  # noqa: E402

W, H = 1080, 1920
OFF = 388.2667  # IMG_9013 starts here in the joined timeline
PEOPLE = {"A": ("AMIRUL", "Senior Sports Therapist"), "Y": ("YAMUNA", "Principal Physiotherapist")}

# t = joined-timeline time; who = speaker to frame; face_w = face width on the cover (px)
COVERS = {
    "s1_tiga_kali": dict(t=584.0, who="A", pill=("PESAKIT ACL", RED), l1=("3 KALI", YELLOW), l2=("KENA ACL!", WHITE),
                         bottom=("BUKAN SEBAB SUKAN", RED, "x"), sub="Sebab apa? Tengok sampai habis"),
    "s2_satu_tahun": dict(t=1223.5, who="Y", fw=250, fy=1080, pill=("LEPAS KENA ACL", RED), l1=("1 TAHUN", YELLOW), l2=("BARU PULIH?", WHITE),
                          bottom=("TAK BOLEH KURANG!", RED, None), sub="Walaupun bukan atlet"),
    "s3_lima_otot": dict(t=1040.0, who="A", pill=("LEPAS KENA ACL", RED), l1=("5 OTOT", YELLOW), l2=("WAJIB KUAT", WHITE),
                         bottom=("FOKUS QUADS JE?", RED, "x"), sub="Calf & glutes selalu diabaikan"),
    "s4_sakit_pinggang": dict(t=850.5, who="A", pill=("ACL 10 TAHUN LEPAS", RED), l1=("SAKIT", WHITE), l2=("PINGGANG?", YELLOW),
                              bottom=("PUNCA DARI LUTUT", MIC_BLUE, None), sub="Otot lutut lemah, otot lain compensate"),
    "s5_jangan_youtube": dict(t=1755.0, who="A", pill=("REHAB ACL", RED), l1=("JANGAN IKUT", WHITE), l2=("YOUTUBE!", YELLOW),
                              bottom=("BUAT ASSESSMENT DULU", MIC_GREEN, "check"), sub="Exercise salah = lagi lambat pulih"),
    "s6_bengkak": dict(t=1889.0, who="Y", pill=("6 BULAN LEPAS ACL", RED), l1=("LUTUT MASIH", WHITE), l2=("BENGKAK?", YELLOW),
                       bottom=("OTOT TAK KUAT", RED, None), sub="Sendi tanggung beban lebih"),
    "s7_boleh_jalan": dict(t=1342.0, who="Y", pill=("LEPAS KENA ACL", RED), l1=("BOLEH JALAN", WHITE), l2=("= DAH PULIH?", YELLOW),
                           bottom=("SALAH!", RED, "x"), sub="Ramai orang silap faham"),
}
FACE_Y = 1010  # face centre on the cover
HEAD_TOP_MIN = 760  # hair must start below the headline block


def grab4k(src, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t - OFF:.3f}", "-i", src, "-frames:v", "1", "-f", "rawvideo",
                          "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return Image.frombuffer("RGB", (2160, 3840), raw, "raw", "RGB", 0, 1).copy()


def faces(seg, img):
    """Face-skin blobs from the MediaPipe model (centre x, centre y, width in 4K px); banner photos are skipped by size."""
    p = seg.probs(img)
    n, _, st, cen = cv2.connectedComponentsWithStats((p[..., 3] > 0.5).astype(np.uint8))
    big = max([st[k][4] for k in range(1, n)], default=0)
    sx, sy = img.width / 256, img.height / 256
    return [(cen[k][0] * sx, cen[k][1] * sy, st[k][2] * sx) for k in range(1, n) if st[k][4] >= max(20, 0.25 * big)]


def pick(fs, who):
    if len(fs) == 1:
        return fs[0]
    return max(fs, key=lambda f: f[0]) if who == "A" else min(fs, key=lambda f: f[0])  # Amirul sits right, Yamuna left


def compose(src, seg, key, v):
    fr = grab4k(src, v["t"])
    fs = faces(seg, fr)
    fx, fy, fw = pick(fs, v["who"])
    s = min(1.0, v.get("fw", 300) / fw)  # face ~300 px wide on the cover, never upscale beyond the 4K source... (s<=1 keeps it sharp)
    cx = min(max(fx * s, W / 2), 2160 * s - W / 2) if 2160 * s >= W else 2160 * s / 2  # keep the frame filled sideways
    ox, oy = int(W / 2 - cx), int(FACE_Y - fy * s)
    ph = fr.resize((int(2160 * s), int(3840 * s)), Image.LANCZOS)
    ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.08)).enhance(1.05)
    canvas = Image.new("RGB", (W, H), BG); canvas.paste(ph, (ox, oy))
    photo = canvas.copy()
    ys = np.arange(H)[:, None] * np.ones((1, W))
    top = np.clip(1 - (ys - 640) / 200, 0, 1) * 0.86  # dark band behind the headline (photo still faintly visible)
    edge = np.clip(1 - (ys - oy) / 80, 0, 1) if oy > 0 else 0  # hide the photo's top edge when it starts inside the frame
    bot = np.clip((ys - 1330) / 260, 0, 1) * 0.88
    m = np.clip(np.maximum(np.maximum(top, edge), bot), 0, 1)
    canvas = Image.composite(Image.new("RGB", (W, H), BG), canvas, Image.fromarray((m * 255).astype(np.uint8))).convert("RGBA")

    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))  # all graphics drawn here, so they can be audited against the head mask
    b = mic_badge(140); over.alpha_composite(b, ((W - b.width) // 2, 60))
    chip(over, W / 2, 285, v["pill"][0], F(FB, 50), v["pill"][1], WHITE)
    for (txt, col), y, size in ((v["l1"], 418, 150), (v["l2"], 560, 150)):
        while F(FB, size).getlength(txt) > W * 0.9:
            size -= 4
        shadow_text(over, (W / 2, y), txt, F(FB, size), col, 12)
    bt, bc, bi = v["bottom"]
    chip(over, W / 2, 1450, bt, F(FB, 66), bc, WHITE, icon=bi, rot=-3)
    fsz = 48
    while F(FBOLD, fsz).getlength(v["sub"]) > W * 0.88:
        fsz -= 2
    shadow_text(over, (W / 2, 1565), v["sub"], F(FBOLD, fsz), WHITE, 5)
    name, role = PEOPLE[v["who"]]
    chip(over, W / 2, 1660, f"{name}  ·  {role}", F(FBOLD, 32), WHITE, MIC_BLUE, padx=28, pady=12)
    d = ImageDraw.Draw(over)
    d.text((W / 2, 1790), "THE HEALING MIC PODCAST", font=F(FB, 40), fill=WHITE, anchor="mm")
    d.text((W / 2, 1845), "by Urban Sports & Rehab Centre", font=F(FBOLD, 32), fill=(190, 205, 220), anchor="mm")
    canvas.alpha_composite(over)

    head = seg.head_mask(photo)
    hit = (np.asarray(over.getchannel("A")) > 40) & head
    hy = np.where(head.any(1))[0]
    return canvas.convert("RGB"), dict(scale=round(s, 3), face=(int(fx), int(fy), int(fw)), n_faces=len(fs),
                                       head_rows=(int(hy.min()), int(hy.max())) if len(hy) else None, overlap_px=int(hit.sum()))


def main(src, model, out_dir, *keys):
    os.makedirs(out_dir, exist_ok=True)
    seg = HeadSeg(model)
    for k in keys or COVERS:
        img, info = compose(src, seg, k, COVERS[k])
        p = os.path.join(out_dir, f"HealingMic_ACL_{k}_cover.jpg")
        img.save(p, quality=94)
        print(k, info)


if __name__ == "__main__":
    main(*sys.argv[1:])

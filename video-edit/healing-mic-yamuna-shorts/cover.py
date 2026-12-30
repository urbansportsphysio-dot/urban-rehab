# TikTok / IG covers for the 15 Yamuna shorts, in the shorts' "simple & elegant" style.
#   python cover.py <frames_dir> <out_dir> [ids...]
# Rendering uses Node Playwright (shot.js). frames_dir holds f_<id>.jpg (1080x1920 mezz frames, picked by $S/yshorts/cov/pick.py).
# Writes <out_dir>/HMY_Short_<id>_cover_916.png (1080x1920, also the video's first frames) and _cover_34.jpg (1080x1440).
# Text sits inside the TikTok safe zone (x 0.10-0.86, y 0.12-0.72), centred on x 0.48 and above the head (MediaPipe head
# mask + 30 px). The face audit is printed for each cover and must read 0 px.
import os, sys, json
import numpy as np
from PIL import Image
import cv2

S = "/tmp/claude-0/s/957686053644/scratchpad"
ASSETS = os.path.join(S, "hf", "v13", "assets")
W, H = 1080, 1920
CX, SAFE_W = int(0.48 * W), int(0.73 * W)
GOLD = "#FFD25E"

# *word* = gold keyword. Titles in BM; the eyebrow names the podcast and the guest.
TITLES = {
    "01_singapura": "Fresh grad,<br>*setiap hari* menangis",
    "02_housecall": "Mula klinik dengan<br>*house call* je",
    "03_nama": "Kenapa nama<br>*URBAN*?",
    "04_atoz": "Buka klinik:<br>*semua* buat sendiri",
    "05_suami": "Suami,<br>*tiang* utama saya",
    "06_why": "Ingat *kenapa*<br>anda mula",
    "07_juggle": "Ibu, isteri, bos<br>&amp; *gym* 6 pagi",
    "08_sesi": "Berapa *sesi*<br>fisio perlu?",
    "09_google": "Pesakit *diagnose*<br>sendiri guna Google",
    "10_student": "Nak jadi *fisio*?<br>Dengar ni dulu",
    "11_gerak": "Ubat terbaik:<br>*bergerak*",
    "12_complain": "Makin *complain*,<br>makin negatif",
    "13_amirul": "Cara kenal<br>*potensi* staf",
    "14_feeldown": "Rasa down?<br>*It's okay.*",
    "15_tidur": "Saat paling *gembira*<br>sebagai fisio",
}


def head_mask(img):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=os.path.join(S, "models", "selfie_multiclass.tflite")), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def html(title, top, size):
    t = title
    while "*" in t:
        t = t.replace("*", '<em>', 1).replace("*", '</em>', 1)
    ff = "".join(f"@font-face {{ font-family: '{n}'; src: url('file://{ASSETS}/fonts/{f}'); }}"
                 for n, f in (("IDB", "InterDisplay-Black.otf"), ("IDX", "InterDisplay-ExtraBold.otf"), ("IB", "Inter-Bold.otf")))
    return f"""<!doctype html><html><head><style>{ff}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; background: transparent; overflow: hidden; }}
#logo {{ position: absolute; left: 119px; top: 240px; width: 92px; height: 92px; border-radius: 50%; box-shadow: 0 6px 18px rgba(0,0,0,0.45); }}
#eb {{ position: absolute; left: {CX - SAFE_W // 2}px; width: {SAFE_W}px; top: {top}px; text-align: center; }}
#eb span {{ display: inline-block; padding: 13px 26px 11px; border-radius: 30px; background: rgba(11,31,58,0.88); color: #fff;
          font-family: 'IDB'; font-size: 27px; letter-spacing: 0.14em; line-height: 1; }}
#tt {{ position: absolute; left: {CX - SAFE_W // 2}px; width: {SAFE_W}px; top: {top + 72}px; text-align: center; color: #fff;
      font-family: 'IDB'; font-size: {size}px; line-height: 1.06; letter-spacing: -0.01em; padding: 34px 30px 30px;
      background: rgba(11,31,58,0.86); border-radius: 30px; box-shadow: 0 18px 44px rgba(0,0,0,0.35); }}
#tt em {{ font-style: normal; color: {GOLD}; }}
#sub {{ margin: 24px auto 0; padding-top: 20px; width: 78%; border-top: 3px solid rgba(255,255,255,0.22); font-family: 'IDX';
       font-size: 30px; letter-spacing: 0.02em; line-height: 1.2; color: rgba(255,255,255,0.86); }}
#eb span {{ box-shadow: 0 8px 20px rgba(0,0,0,0.3); }}
</style></head><body>
<img id="logo" src="file://{ASSETS}/healing_mic.png">
<div id="eb"><span>THE HEALING MIC &nbsp;·&nbsp; PUAN YAMUNA</span></div>
<div id="tt">{t}<div id="sub">Pengasas Urban Sports &amp; Rehab Centre</div></div>
</body></html>"""


def render_overlay(page, title, top, size):
    import subprocess, tempfile
    d = tempfile.mkdtemp()
    open(os.path.join(d, "c.html"), "w").write(html(title, top, size))
    r = subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "shot.js"), os.path.join(d, "c.html"),
                        os.path.join(d, "c.png")], capture_output=True, text=True, check=True)
    box = json.loads(r.stdout.strip().splitlines()[-1])
    return np.asarray(Image.open(os.path.join(d, "c.png")).convert("RGBA")), box


def main():
    frames, out = sys.argv[1], sys.argv[2]
    ids = sys.argv[3:] or list(TITLES)
    os.makedirs(out, exist_ok=True)
    page = None
    if True:
        for sid in ids:
            img = np.asarray(Image.open(os.path.join(frames, f"f_{sid}.jpg")).convert("RGB"))
            head = head_mask(img)
            ys = np.nonzero(head.any(1))[0]; htop = int(ys.min()) if len(ys) else H
            limit = min(htop - 30 - 44, int(0.72 * H))      # 44 px: the card shadow
            # biggest title (112 -> 84 px) that fits between the eyebrow (y 330) and the head
            for size in (100, 94, 88, 82, 76):
                ov, box = render_overlay(page, TITLES[sid], 330, size)
                if box[3] <= limit and box[2] - box[0] <= SAFE_W + 2:
                    break
            # soft navy fade behind the text (top of frame), then the overlay
            g = np.clip(1 - np.arange(H) / max(box[3] + 120, 1), 0, 1) ** 1.4 * 0.40
            base = img.astype(np.float32) * (1 - g[:, None, None]) + np.array([11, 31, 58], np.float32) * g[:, None, None]
            a = ov[..., 3:4].astype(np.float32) / 255
            comp = (base * (1 - a) + ov[..., :3].astype(np.float32) * a).clip(0, 255).astype(np.uint8)
            # audit: overlay alpha vs head mask (+30 px)
            ga = ov[..., 3] > 40
            near = cv2.dilate(head.astype(np.uint8), np.ones((61, 61), np.uint8)) > 0
            hit, hit30 = int((ga & head).sum()), int((ga & near).sum())
            Image.fromarray(comp).save(os.path.join(out, f"HMY_Short_{sid}_cover_916.png"))
            # 3:4: crop 1440 rows; keep the logo/eyebrow/title, cut the floor
            y0 = int(np.clip(min(htop - 700, 200), 160, H - 1440))
            Image.fromarray(comp[y0:y0 + 1440]).save(os.path.join(out, f"HMY_Short_{sid}_cover_34.jpg"), quality=94)
            print(f"{sid}: title {size}px y {int(box[1])}-{int(box[3])}, head top {htop}, 3:4 crop y {y0}, "
                  f"audit head {hit} px, head+30 {hit30} px", flush=True)


if __name__ == "__main__":
    main()

"""TikTok covers for "POV: 24 jam kena pantau dengan bos", in the video's "Mata Bos" iOS-widget look
(white glass, ink #111318, red #FF3B30, green #34C759; Figtree + Archivo Black).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0071 at 4.40 s. The physio looks straight at the camera (the boss) with the phone in one hand and the
probe on the patient in the other: the kantoi moment. Sharp, eyes open.

Head mask: hair + face skin (selfie_multiclass.tflite). The overlay is rendered again on a transparent background and
checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0071.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 4.40
LAYOUTS = {
    # oy: photo offset; nt: top of the notification card; ring: phone ring centre (x, y); wg: top of the widget
    "34": dict(H=1440, oy=-330, nt=36, ring=(540, 862), wg=1080, brand=None),
    "916": dict(H=1920, oy=-40, nt=250, ring=(540, 1152), wg=1330, brand=1696),
}
EYE = ('<svg width="{s}" height="{s}" viewBox="0 0 48 48"><path d="M3 24C10 12 38 12 45 24C38 36 10 36 3 24Z" fill="#fff"/>'
       '<circle cx="24" cy="24" r="8.5" fill="#111318"/><circle cx="27" cy="21" r="2.6" fill="#fff"/></svg>')


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB").resize((W, 1920), Image.LANCZOS)


def polish(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=80, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.12)).enhance(1.06)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def page(L, assets, photo, overlay_only):
    H = L["H"]; rx, ry = L["ring"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'FT'; src: url('{assets}/fonts/figtree-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
@font-face {{ font-family: 'FT'; src: url('{assets}/fonts/figtree-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
@font-face {{ font-family: 'FT'; src: url('{assets}/fonts/figtree-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
@font-face {{ font-family: 'AB'; src: url('{assets}/fonts/archivo-black-latin-400-normal.woff2') format('woff2'); font-weight: 400; }}
:root {{ --ik: #111318; --gr: #6B7280; --rd: #FF3B30; --gn: #34C759; --of: #D1D5DB; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#111318'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 45% 48%, rgba(17,19,24,0) 55%, rgba(17,19,24,0.4) 100%); }}
.glass {{ background: rgba(255,255,255,0.95); color: var(--ik); box-shadow: 0 18px 40px rgba(0,0,0,0.3); }}
.ic {{ flex: none; display: flex; align-items: center; justify-content: center; background: var(--rd); }}
#nt {{ position: absolute; left: 40px; width: 1000px; border-radius: 46px; padding: 24px 36px 30px; }}
#nt .hd {{ display: flex; align-items: center; gap: 16px; font: 800 36px/1.2 'FT'; letter-spacing: 0.06em; color: var(--gr); }}
#nt .hd .ic {{ width: 70px; height: 70px; border-radius: 18px; }}
#nt .nw {{ margin-left: auto; font-weight: 700; letter-spacing: 0; }}
#nt .tx {{ margin-top: 12px; font: 900 98px/1.02 'FT'; letter-spacing: -0.015em; }}
#nt .tx b {{ color: var(--rd); font-weight: 900; }}
#ring {{ position: absolute; left: {rx - 95}px; top: {ry - 80}px; width: 190px; height: 160px; border-radius: 50%; border: 9px solid var(--rd);
         box-shadow: 0 0 0 4px rgba(255,255,255,0.85), 0 8px 20px rgba(0,0,0,0.35); transform: rotate(-8deg); }}
#tag {{ position: absolute; left: {rx - 330}px; top: {ry + 58}px; padding: 8px 20px 10px; border-radius: 16px; background: var(--rd); color: #fff;
        font: 400 40px/1.1 'AB'; transform: rotate(-4deg); box-shadow: 0 8px 18px rgba(0,0,0,0.35); white-space: nowrap; }}
#wg {{ position: absolute; left: 40px; width: 1000px; border-radius: 46px; padding: 24px 36px 30px; box-shadow: 0 18px 40px rgba(0,0,0,0.3), 0 0 0 8px var(--rd) inset; }}
#wg .r1 {{ display: flex; align-items: center; gap: 18px; }}
#wg .r1 .ic {{ width: 76px; height: 76px; border-radius: 20px; }}
#wg .al {{ flex: 1; font: 400 58px/1.1 'AB'; color: var(--rd); }}
#wg .kt {{ padding: 8px 24px; border-radius: 999px; background: #F1F2F4; font: 800 40px/1.2 'FT'; }}
#wg .kt b {{ color: var(--rd); font-weight: 900; }}
#wg .r2 {{ margin-top: 20px; display: flex; align-items: center; gap: 26px; }}
#wg .sw {{ flex: none; position: relative; width: 168px; height: 96px; border-radius: 48px; background: var(--of); }}
#wg .sw i {{ position: absolute; left: 8px; top: 8px; width: 80px; height: 80px; border-radius: 50%; background: #fff; box-shadow: 0 3px 8px rgba(0,0,0,0.25); }}
#wg .md {{ font: 900 84px/1.1 'FT'; color: var(--gr); white-space: nowrap; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px; border-radius: 999px; background: #fff; color: var(--ik);
              font: 800 30px/1 'FT'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: var(--gn); }}
</style></head><body>{bg}
  <div id="nt" class="glass" style="top:{L['nt']}px"><div class="hd"><span class="ic">{EYE.format(s=54)}</span><span>MATA BOS</span><span class="nw">sekarang</span></div>
    <div class="tx">POV: <b>24 jam</b> kena<br>pantau dengan bos</div></div>
  <div id="ring"></div><div id="tag">KANTOI!</div>
  <div id="wg" class="glass" style="top:{L['wg']}px"><div class="r1"><span class="ic">{EYE.format(s=60)}</span><span class="al">BOS NAMPAK!</span><span class="kt">KANTOI <b>1</b>/4</span></div>
    <div class="r2"><span class="sw"><i></i></span><span class="md">MOD SANTAI</span></div></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T_PHOTO)
    mask = head_mask(fr, model)
    canvas = Image.new("RGB", (W, H)); canvas.paste(polish(fr), (0, L["oy"]))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    head = np.zeros((H, W), bool)
    s0, s1 = max(0, -L["oy"]), min(1920, H - L["oy"])
    head[s0 + L["oy"]:s1 + L["oy"]] = mask[s0:s1]
    ys, xs = np.nonzero(head)
    print("head box", xs.min(), xs.max(), ys.min(), ys.max())
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(page(L, os.path.abspath(assets), os.path.abspath(photo), kind == "over"))
        png = os.path.join(work, f"cover_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js"), html, png, str(W), str(H)]
                       + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=94)
    alpha = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    print("wrote", out, "head px", int(head.sum()), "overlap px with head", int((alpha & head).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:7])

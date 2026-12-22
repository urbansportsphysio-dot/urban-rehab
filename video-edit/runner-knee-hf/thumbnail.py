"""TikTok / Reels covers for "Runner's knee" (Amirul), in the video's "Trek Larian" look (race bib + track red + lime):
track red #D9472B, ink #111418, lime #C6F432; Anybody (black italic) + Albert Sans.

Sizes:
- 34:  1080x1440 (3:4, the clinic's usual cover)
- 916: 1080x1920 (9:16). Key text sits inside the centre 3:4 band (y 240-1680), with brand and WhatsApp pills below.

Photo (v2, the client asked for a smiling one): the original WA0119 (720x1280, rotated) at 10.300 s.
- Picked from every 2nd frame of all four clips with face landmarks, scored on the smile blendshape, eyes open, facing
  the camera and sharpness, with a bonus for the yellow knee model in shot.
- Then refined frame by frame around the best moment: smile 0.40, blink 0.06, the sharpest frame of that smile.
- He smiles (teeth showing) in the gym, holding the knee model at the left.
- The model's base reaches low in the frame, so both covers stack the bib and a two-line stamp in the column right of
  the model.
v1 used WA0121 at 1.133 s (mouth closed, neutral). It is scaled straight from the original with lanczos (no proxy).

Nothing may cover the face or the knee model (the client asked for the model to stay clear in the video too):
- head mask: hair + face skin (selfie_multiclass.tflite) on the final canvas, also grown by 30 px;
- model mask: model3lib.mmask (the yellow model + its white base), also grown by 20 px.
The overlay is rendered again on a transparent background and checked against all four masks (all must be 0 px).

usage: python thumbnail.py <WA0119.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from model3lib import mmask  # noqa: E402

W = 1080
T_PHOTO = 10.300
LAYOUTS = {
    # zoom on the 1080x1920 fit; hx/hy: where the head centre goes; cd: top of the side bib; st: top of the stamp; brand: pills
    "34": dict(H=1440, zoom=1.25, hx=518, hy=330, cd=640, st=1096, brand=None),
    "916": dict(H=1920, zoom=1.15, hx=518, hy=560, cd=850, st=1306, brand=1716),
}
TRK, INK, LIM, RED2 = "#D9472B", "#111418", "#C6F432", "#E5332A"
RUN = ('<circle cx="62" cy="14" r="10" fill="{c}"/><path d="M58 28 L46 56 L28 62 M46 56 L58 72 L50 94 M54 34 L34 40 L24 54 M56 34 L72 48 L86 46" '
       'fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')


def grab(src, t, scale):
    w, h = int(W * scale), int(1920 * scale)
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", f"scale={w}:{h}:flags=lanczos",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(b)).convert("RGB")
    im = im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.05)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def grow(mask, px):
    return np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * px + 1))) > 0


def page(L, assets, photo, overlay_only):
    H, cd, st = L["H"], L["cd"], L["st"]
    fnt = "".join(f"@font-face {{ font-family: '{fa}'; src: url('{assets}/fonts/{f}-latin-{w}-{s}.woff2') format('woff2'); font-weight: {w}; font-style: {s}; }}"
                  for fa, f, w, s in (("AY", "anybody", 900, "italic"), ("AL", "albert-sans", 800, "normal")))
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    pins = "".join(f'<i class="pn" style="{p}"></i>' for p in ("left:14px;top:62px", "right:14px;top:62px", "left:14px;bottom:14px", "right:14px;bottom:14px"))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fnt}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else INK}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(17,20,24,0) 0%, rgba(17,20,24,0) 62%, rgba(17,20,24,0.5) 82%, rgba(17,20,24,0.8) 100%); }}
.ay {{ font-family: 'AY'; font-weight: 900; font-style: italic; }}
.al {{ font-family: 'AL'; font-weight: 800; }}
#cd {{ position: absolute; left: 556px; top: {cd}px; width: 470px; border-radius: 20px; overflow: hidden; background: #fff; color: {INK};
       padding: 76px 26px 26px; box-shadow: 0 20px 44px rgba(0,0,0,0.55); transform: rotate(2deg); }}
#cd .bn {{ position: absolute; left: 0; right: 0; top: 0; height: 52px; background: {TRK}; color: #fff; font-size: 30px; line-height: 55px; text-align: center;
           letter-spacing: 0.06em; }}
#cd .bn b {{ color: {LIM}; }}
#cd .pn {{ position: absolute; width: 16px; height: 16px; border-radius: 50%; background: #D7DADF; box-shadow: inset 0 2px 2px rgba(0,0,0,0.35); }}
#cd .l {{ display: block; font-size: 84px; line-height: 0.98; white-space: nowrap; }}
#cd .l.rd {{ color: {TRK}; font-size: 66px; margin-top: 6px; }}
#cd .k {{ display: inline-block; margin-top: 18px; padding: 12px 16px 9px; border-radius: 12px; background: {INK}; color: {LIM}; font-size: 36px; line-height: 1; white-space: nowrap; }}
#st {{ position: absolute; left: 560px; width: 470px; top: {st}px; text-align: center; }}
#st span {{ display: inline-flex; align-items: center; gap: 12px; padding: 16px 22px 10px; border: 10px solid {TRK}; border-radius: 20px; background: #fff;
            color: {TRK}; font-size: 62px; line-height: 0.98; white-space: nowrap; text-align: left; transform: rotate(-3deg); box-shadow: 0 18px 40px rgba(0,0,0,0.5); }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 12px; padding-right: 40px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #fff; color: {INK};
              font: italic 900 27px/1 'AY'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 40px; height: 40px; }}
#brand .wa {{ background: #128C3E; color: #fff; }}
</style></head><body>{bg}
  <div id="cd"><div class="bn ay">TIPS FISIO · <b>LARI</b></div>{pins}
    <span class="l ay">SAKIT</span><span class="l ay">LUTUT</span><span class="l rd ay">LEPAS LARI?</span>
    <span class="k ay">3 PUNCA + NASIHAT</span></div>
  <div id="st"><span class="ay"><svg width="80" height="80" viewBox="0 0 100 100">{RUN.replace("{c}", TRK)}</svg><span style="transform:none;border:0;padding:0;box-shadow:none;background:none">RUNNER'S<br>KNEE!</span></span></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; Z = L["zoom"]; os.makedirs(work, exist_ok=True)
    base = grab(src, T_PHOTO, 1.0)
    hm = head_mask(base, model); yy, xx = np.nonzero(hm)
    hx, hy = (xx.min() + xx.max()) / 2, (yy.min() + yy.max()) / 2
    big = grab(src, T_PHOTO, Z)
    ox = int(np.clip(L["hx"] - hx * Z, W - big.width, 0)); oy = int(np.clip(L["hy"] - hy * Z, H - big.height, 0))
    canvas = Image.new("RGB", (W, H)); canvas.paste(big, (ox, oy))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    head = head_mask(canvas, model); mdl, _ = mmask(np.asarray(canvas))
    from scipy import ndimage           # keep only the model itself: blobs of the mask that touch the yellow (drops white wall bits)
    lab, _ = ndimage.label(ndimage.binary_closing(mdl, iterations=3))
    f_ = np.asarray(canvas).astype(np.float32) / 255; mx_ = f_.max(-1); s_ = (mx_ - f_.min(-1)) / (mx_ + 1e-6)
    yel = (s_ > 0.62) & (f_[..., 0] > 0.6) & (f_[..., 1] > 0.55 * f_[..., 0]) & (f_[..., 2] < 0.35 * f_[..., 0])
    keep = [k for k in np.unique(lab[yel]) if k and (yel & (lab == k)).sum() > 500]
    mdl = np.isin(lab, keep)
    ys, xs = np.nonzero(head); my, mx = np.nonzero(mdl)
    print("head box", xs.min(), xs.max(), ys.min(), ys.max(), "| model box", mx.min(), mx.max(), my.min(), my.max())
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(page(L, os.path.abspath(assets), os.path.abspath(photo), kind == "over"))
        png = os.path.join(work, f"cover_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js"), html, png, str(W), str(H)]
                       + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=97, subsampling=0)
    a = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    print("wrote", out, "| head overlap", int((a & head).sum()), "+30px", int((a & grow(head, 30)).sum()),
          "| model overlap", int((a & mdl).sum()), "+20px", int((a & grow(mdl, 20)).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:7])

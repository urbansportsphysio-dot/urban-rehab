"""TikTok / Reels covers for "Lutut tiba-tiba terlock? Apa nak buat?" (Amirul), in the video's "Mangga Kunci" (padlock) look:
steel #1B2430 / #2E3A4A, brass #F2B632, red #E5484D, green #2BC46B; Gabarito + Schibsted Grotesk.

Sizes:
- 34:  1080x1440 (3:4, the clinic's usual cover)
- 916: 1080x1920 (9:16). Key text sits inside the centre 3:4 band (y 240-1680), with brand and WhatsApp pills below.

Photo: the original WA0078 (720x1280) at 1.00 s, picked from every frame of all four clips with face landmarks:
- mouth closed (lip gap 0.007 of face height), eyes open, a slight smile, facing the camera;
- the sharpest face of the lot (Laplacian variance 525);
- the knee/joint poster on the clinic window behind him.
It is scaled straight from the original with lanczos and zoomed 1.35x around the head, with light contrast and saturation
and a mild unsharp mask. No proxy (no re-encode in between).

Head mask: hair + face skin (selfie_multiclass.tflite), run on the final canvas. The overlay is rendered again on a
transparent background and checked against the mask and the mask grown by 30 px (both must be 0 px).

usage: python thumbnail.py <WA0078.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 1.00
ZOOM = 1.35           # on top of the 1080x1920 fit
LAYOUTS = {
    # hy: head centre; cd: top of the plate; brand: top of the pills
    "34": dict(H=1440, hy=320, cd=690, brand=None),
    "916": dict(H=1920, hy=540, cd=920, brand=1580),
}
ST, ST2, BR, RED, GRN = "#1B2430", "#2E3A4A", "#F2B632", "#E5484D", "#2BC46B"
LOCK = ('<path d="M31 48 V32 A19 19 0 0 1 69 32 V48" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round"/>'
        '<rect x="16" y="44" width="68" height="50" rx="9" fill="{c}"/>'
        '<circle cx="50" cy="64" r="7" fill="' + ST + '"/><rect x="46.5" y="66" width="7" height="15" rx="3" fill="' + ST + '"/>')


def lock(size, col):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100">{LOCK.replace("{c}", col)}</svg>'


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
    H, cd = L["H"], L["cd"]
    fnt = "".join(f"@font-face {{ font-family: '{fa}'; src: url('{assets}/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; }}"
                  for fa, f, w in (("GB", "gabarito", 900), ("SG", "schibsted-grotesk", 800)))
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fnt}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else ST}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(27,36,48,0) 0%, rgba(27,36,48,0) 40%, rgba(27,36,48,0.55) 75%, rgba(27,36,48,0.85) 100%); }}
.gb {{ font-family: 'GB'; font-weight: 900; }}
.sg {{ font-family: 'SG'; font-weight: 800; }}
#tg {{ position: absolute; left: 0; right: 0; top: {cd - 76}px; text-align: center; }}
#tg span {{ display: inline-flex; align-items: center; gap: 12px; padding: 12px 26px 10px; border-radius: 14px; background: rgba(27,36,48,0.94);
            border: 3px solid {BR}; color: #fff; font-size: 34px; line-height: 1; letter-spacing: 0.04em; box-shadow: 0 10px 24px rgba(0,0,0,0.4); }}
#tg i {{ width: 14px; height: 14px; border-radius: 50%; background: {RED}; }}
#cd {{ position: absolute; left: 54px; top: {cd}px; width: 972px; height: 330px; border-radius: 26px;
       background: linear-gradient(160deg, {ST2} 0%, {ST} 70%); border: 6px solid {BR}; box-shadow: 0 20px 44px rgba(0,0,0,0.55); }}
#cd .rv {{ position: absolute; width: 18px; height: 18px; border-radius: 50%; background: radial-gradient(circle at 35% 35%, #FFE39A, {BR} 60%, #8A6410); }}
#cd .pl {{ position: absolute; left: 40px; top: 52px; }}
#cd .a {{ position: absolute; left: 290px; top: 52px; font-size: 76px; line-height: 1; color: #fff; white-space: nowrap; }}
#cd .b {{ position: absolute; left: 280px; top: 146px; white-space: nowrap; }}
#cd .b span {{ display: inline-block; padding: 14px 26px 8px; border: 8px solid {RED}; border-radius: 16px; color: {RED}; font-size: 112px; line-height: 1;
              background: rgba(229,72,77,0.14); transform: rotate(-4deg); }}
#sq {{ position: absolute; left: 0; right: 0; top: {cd + 370}px; text-align: center; }}
#sq span {{ display: inline-block; padding: 16px 34px 12px; border-radius: 16px; background: {BR}; color: {ST}; font-size: 58px; line-height: 1; white-space: nowrap;
            box-shadow: 0 8px 0 #8A6410, 0 18px 34px rgba(0,0,0,0.45); }}
#sq b {{ color: {RED}; }}
#sb {{ position: absolute; left: 0; right: 0; top: {cd + 480}px; text-align: center; font-size: 44px; line-height: 1.1; color: #fff;
       paint-order: stroke fill; -webkit-text-stroke: 9px {ST}; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #fff; color: {ST};
              font: 900 32px/1 'GB'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: #128C3E; color: #fff; }}
</style></head><body>{bg}
  <div id="tg"><span class="gb"><i></i>TIPS FISIO · LUTUT</span></div>
  <div id="cd"><i class="rv" style="left:14px;top:14px"></i><i class="rv" style="right:14px;top:14px"></i>
    <i class="rv" style="left:14px;bottom:14px"></i><i class="rv" style="right:14px;bottom:14px"></i>
    <div class="pl">{lock(220, BR)}</div>
    <div class="a gb">LUTUT TIBA-TIBA</div><div class="b gb"><span>TERLOCK?</span></div></div>
  <div id="sq"><span class="gb"><b>JANGAN PAKSA!</b> Buat ni dulu</span></div>
  <div id="sb" class="sg">Main bola · turun tangga · tak boleh lurus</div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    base = grab(src, T_PHOTO, 1.0)
    hm = head_mask(base, model); yy, xx = np.nonzero(hm)
    hx, hy = (xx.min() + xx.max()) / 2, (yy.min() + yy.max()) / 2
    big = grab(src, T_PHOTO, ZOOM)
    ox = int(np.clip(W * 0.48 - hx * ZOOM, W - big.width, 0)); oy = int(np.clip(L["hy"] - hy * ZOOM, H - big.height, 0))
    canvas = Image.new("RGB", (W, H)); canvas.paste(big, (ox, oy))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    head = head_mask(canvas, model); zone = grow(head, 30)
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
    shots["full"].convert("RGB").save(out, quality=97, subsampling=0)
    a = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    ay = np.where(a.any(1))[0]
    print("wrote", out, "overlay y", ay.min(), ay.max(), "head px", int(head.sum()), "overlap", int((a & head).sum()), "overlap+30px", int((a & zone).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:7])

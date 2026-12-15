"""TikTok covers for "POV: Bagitahu pesakit, senaman ni 'functional'", in the video's "Resit Senaman" look
(paper #FBF8F1, ink #1B1B1B, receipt red #D7263D, highlight yellow #FFE45C; Space Mono + Bricolage Grotesque).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0080 at 9.30 s. Filmed into the wall mirror: the patient stands on the aerobic step, one hand on her hip,
and wipes the mirror high with two cloths. Her reflection faces the camera. This is the sharpest frame of the wipe.

Head mask: hair + face skin (selfie_multiclass.tflite). The overlay is rendered again on a transparent background and
checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0080.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 9.30
LAYOUTS = {
    # oy: photo offset; tt: top of the title; rc: (left, top) of the receipt
    "34": dict(H=1440, oy=-40, tt=30, rc=(34, 930), brand=None),
    "916": dict(H=1920, oy=60, tt=250, rc=(34, 1180), brand=1700),
}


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
    H = L["H"]; rx, ry = L["rc"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    rows = "".join(f'<div class="ln"><span>{a}</span><span class="b">{b}</span></div>' for a, b in
                   (("MOP SLALOM", "3 SET"), ("STEP-UP", "12 REP"), ("OVERHEAD", "2 KAIN"), ("LAP CERMIN", "BERKILAT")))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'SM'; src: url('{assets}/fonts/space-mono-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
@font-face {{ font-family: 'BG'; src: url('{assets}/fonts/bricolage-grotesque-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
:root {{ --pp: #FBF8F1; --ik: #1B1B1B; --rd: #D7263D; --mt: #2EC4B6; --yl: #FFE45C; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#1B1B1B'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 45%, rgba(27,27,27,0) 55%, rgba(27,27,27,0.4) 100%); }}
#tt {{ position: absolute; left: 40px; width: 1000px; }}
#tt .pv {{ display: inline-block; padding: 6px 20px 10px; border-radius: 14px; background: var(--rd); color: #fff; font: 800 52px/1 'BG'; transform: rotate(-3deg); }}
#tt .tx {{ display: inline-block; margin-left: 10px; padding: 12px 26px 18px; border-radius: 24px; background: rgba(27,27,27,0.92); color: #fff;
           font: 800 70px/1.02 'BG'; letter-spacing: -0.01em; box-shadow: 0 14px 30px rgba(0,0,0,0.35); }}
#tt .hl {{ display: inline-block; margin: -14px 0 0 300px; padding: 4px 20px 12px; border-radius: 14px; background: var(--yl); color: var(--ik);
           font: 800 78px/1.05 'BG'; transform: rotate(-3deg); box-shadow: 0 12px 26px rgba(0,0,0,0.35); }}
#rc {{ position: absolute; left: {rx}px; top: {ry}px; width: 500px; padding: 18px 26px 34px; background: var(--pp); color: var(--ik);
       box-shadow: 0 18px 40px rgba(0,0,0,0.45); transform: rotate(-2deg);
       -webkit-mask: linear-gradient(#000, #000) top/100% calc(100% - 14px) no-repeat, conic-gradient(from -45deg at bottom, #0000, #000 1deg 89deg, #0000 90deg) bottom/28px 14px repeat-x; }}
#rc .hd {{ text-align: center; font: 700 34px/1.2 'SM'; }}
#rc .dv {{ margin: 8px 0; border-top: 4px dashed #9A9A9A; }}
#rc .ln {{ display: flex; justify-content: space-between; font: 700 32px/1.3 'SM'; white-space: nowrap; }}
#rc .ln .b {{ color: var(--rd); }}
#rc .tl {{ display: flex; justify-content: space-between; font: 700 32px/1.3 'SM'; white-space: nowrap; }}
#rc .tl .b {{ padding: 0 8px; background: var(--ik); color: var(--yl); }}
#st {{ position: absolute; left: {rx + 250}px; top: {ry - 70}px; padding: 8px 22px 6px; border: 9px solid var(--rd); border-radius: 16px; color: var(--rd);
       background: rgba(251,248,241,0.55); font: 800 64px/1 'BG'; letter-spacing: 0.03em; transform: rotate(-10deg); white-space: nowrap; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px; border-radius: 999px; background: #fff; color: var(--ik);
              font: 800 30px/1 'BG'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: var(--mt); }}
</style></head><body>{bg}
  <div id="tt" style="top:{L['tt']}px"><span class="pv">POV:</span><span class="tx">Bagitahu pesakit,<br>senaman ni</span><br><span class="hl">&ldquo;functional&rdquo;</span></div>
  <div id="rc"><div class="hd">RESIT SENAMAN #1225</div><div class="dv"></div>{rows}<div class="dv"></div>
    <div class="tl"><span>TOTAL</span><span class="b">KLINIK BERSIH!</span></div></div>
  <div id="st">FUNCTIONAL&#10003;</div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T_PHOTO)
    mask = head_mask(fr, model)
    canvas = Image.new("RGB", (W, H)); canvas.paste(polish(fr), (0, L["oy"]))
    if L["oy"] > 0:   # fill the strip above the photo with its top row (plain wall)
        top = canvas.crop((0, L["oy"], W, L["oy"] + 1)).resize((W, L["oy"])); canvas.paste(top, (0, 0))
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

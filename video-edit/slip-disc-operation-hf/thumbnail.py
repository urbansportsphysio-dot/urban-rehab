"""TikTok covers for "Slip disc = mesti operation?", in the video's "Papan Neon" look
(board #101114, neon pink #FF2E88, red #FF3B3B, green #3DFF9A; Monoton + Outfit).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0022 at 7.00 s (sharp, eyes open, facing the camera, hands together mid-explanation). The physio stands in
the clinic gym in front of the power rack and the shelves.

Head mask: hair/hijab + face skin (selfie_multiclass.tflite). The overlay is rendered again on a transparent
background and checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0022.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 7.00
LAYOUTS = {
    # oy: photo offset; tt: top of the title; fl: (left, top) of the red-flag card; st: top of the stamp
    "34": dict(H=1440, oy=-250, tt=26, fl=(600, 640), st=1150, brand=None),
    "916": dict(H=1920, oy=40, tt=250, fl=(600, 930), st=1450, brand=1712),
}


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB").resize((W, 1920), Image.LANCZOS)


def polish(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=80, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.1)).enhance(1.06)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def page(L, assets, photo, overlay_only):
    H = L["H"]; fx, fy = L["fl"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'MN'; src: url('{assets}/fonts/monoton-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'OF'; src: url('{assets}/fonts/outfit-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
@font-face {{ font-family: 'OF'; src: url('{assets}/fonts/outfit-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#101114'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(16,17,20,0.6) 0%, rgba(16,17,20,0) 30%, rgba(16,17,20,0) 70%, rgba(16,17,20,0.55) 100%); }}
.board {{ background: rgba(16,17,20,0.94); border: 5px solid #FF2E88; box-shadow: 0 0 0 3px rgba(255,46,136,0.25), 0 0 34px rgba(255,46,136,0.55), 0 16px 34px rgba(0,0,0,0.5); }}
#tt {{ position: absolute; left: 40px; width: 1000px; text-align: center; border-radius: 34px; padding: 20px 20px 26px; }}
#tt .k {{ font: 700 48px/1 'OF'; color: #fff; letter-spacing: 0.02em; }}
#tt .n {{ margin-top: 10px; font: 400 150px/1.05 'MN'; color: #FFE3F0; text-shadow: 0 0 8px #FF2E88, 0 0 22px #FF2E88, 0 0 46px #FF2E88; white-space: nowrap; }}
#tt .q {{ margin-top: 8px; font: 900 84px/1 'OF'; color: #fff; }}
#tt .q span {{ display: inline-block; padding: 6px 22px 12px; border-radius: 16px; background: #FF3B3B; transform: rotate(-2deg);
              box-shadow: 0 8px 0 #8A1717, 0 0 26px rgba(255,59,59,0.6); }}
#fl {{ position: absolute; left: {fx}px; top: {fy}px; width: 440px; border-radius: 26px; padding: 18px 20px 20px; }}
#fl .h {{ font: 700 32px/1 'OF'; color: #FFB3D6; text-align: center; letter-spacing: 0.06em; text-transform: uppercase; }}
#fl .r {{ margin-top: 14px; display: flex; align-items: center; gap: 12px; padding: 12px 14px; border-radius: 16px; font: 900 34px/1.08 'OF'; color: #fff; }}
#fl .r i {{ flex: none; width: 52px; height: 52px; border-radius: 50%; display: grid; place-items: center; font: 900 34px/1 'OF'; font-style: normal; color: #101114; }}
#fl .g {{ border: 4px solid #3DFF9A; background: rgba(61,255,154,0.12); }}
#fl .g i {{ background: #3DFF9A; }}
#fl .x {{ border: 4px solid #FF3B3B; background: rgba(255,59,59,0.14); }}
#fl .x i {{ background: #FF3B3B; color: #fff; }}
#fl .r em {{ font-style: normal; display: block; font-size: 28px; font-weight: 700; color: #C9CCD4; }}
#st {{ position: absolute; left: 40px; top: {L['st']}px; transform: rotate(-5deg); transform-origin: left center; padding: 10px 30px 16px; border-radius: 22px;
       border: 8px solid #3DFF9A; background: rgba(16,17,20,0.9); color: #3DFF9A; font: 900 92px/1 'OF'; white-space: nowrap;
       text-shadow: 0 0 18px rgba(61,255,154,0.8); box-shadow: 0 0 34px rgba(61,255,154,0.5), 0 16px 30px rgba(0,0,0,0.5); }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px; border-radius: 999px; background: #fff; color: #101114;
              font: 900 30px/1 'OF'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: #FF2E88; color: #fff; }}
</style></head><body>{bg}
  <div id="tt" class="board" style="top:{L['tt']}px">
    <div class="k">Ada</div>
    <div class="n">SLIP DISC</div>
    <div class="q">= mesti <span>OPERATION?</span></div>
  </div>
  <div id="fl" class="board">
    <div class="h">Check dulu</div>
    <div class="r g"><i>&#10003;</i><span>Tiada red flag<em>&rarr; rawatan fisio</em></span></div>
    <div class="r x"><i>!</i><span>Ada red flag<em>&rarr; refer doktor</em></span></div>
  </div>
  <div id="st">TAK SEMESTINYA!</div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T_PHOTO)
    mask = head_mask(fr, model)
    canvas = Image.new("RGB", (W, H)); canvas.paste(polish(fr), (0, L["oy"]))
    if L["oy"] + 1920 < H:   # fill the strip below the photo with its bottom row (floor)
        b = L["oy"] + 1920; canvas.paste(canvas.crop((0, b - 1, W, b)).resize((W, H - b)), (0, b))
    if L["oy"] > 0:          # fill the strip above the photo with its top row (clinic wall)
        canvas.paste(canvas.crop((0, L["oy"], W, L["oy"] + 1)).resize((W, L["oy"])), (0, 0))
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

"""TikTok covers for "Sakit lutut bila turun tangga?", in the video's "Panel Lif" look
(panel #14171B, steel #A9B1BB, LED amber #FFB020, alarm red #FF3B30; Share Tech Mono + Red Hat Display).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0010 at 4.00 s (a keyframe, the sharpest of the knee grab). The patient stands at the foot of the clinic's
front steps, bent over with both hands on his knee. The clinic sign and the steps are behind him.

Head mask: hair + face skin (selfie_multiclass.tflite). The overlay is rendered again on a transparent background and
checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0010.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 4.00
LAYOUTS = {
    # oy: photo offset; tt: top of the title; mt: (left, top) of the load meter; kn: knee ring centre; tip: top of the tip card
    "34": dict(H=1440, oy=-190, tt=24, mt=(846, 720), kn=(560, 1090), tip=1272, brand=None),
    "916": dict(H=1920, oy=50, tt=250, mt=(846, 1000), kn=(560, 1360), tip=1540, brand=1712),
}
DOWN = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M4 8h16l-8 11z" fill="{c}"/></svg>'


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
    H = L["H"]; mx, my = L["mt"]; kx, ky = L["kn"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    segs = "".join(f'<i style="background:{c};box-shadow:0 0 12px {c}"></i>' for c in
                   ["#F4F6F8"] * 4 + ["#FFB020"] * 3 + ["#FF3B30"] * 3)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'TM'; src: url('{assets}/fonts/share-tech-mono-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'RH'; src: url('{assets}/fonts/red-hat-display-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
@font-face {{ font-family: 'RH'; src: url('{assets}/fonts/red-hat-display-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#14171B'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(20,23,27,0.55) 0%, rgba(20,23,27,0) 28%, rgba(20,23,27,0) 72%, rgba(20,23,27,0.6) 100%); }}
.led {{ background: #07080A; border: 4px solid #3A4048; color: #FFB020; text-shadow: 0 0 12px rgba(255,176,32,0.9); font-family: 'TM'; text-transform: uppercase; }}
#tt {{ position: absolute; left: 44px; width: 992px; }}
#tt .k {{ display: inline-flex; align-items: center; gap: 12px; padding: 8px 20px; border-radius: 14px; font-size: 40px; letter-spacing: 0.08em; }}
#tt .a {{ margin-top: 14px; display: flex; align-items: center; gap: 22px; }}
#tt .a b {{ font: 900 118px/0.95 'RH'; color: #fff; text-shadow: 0 6px 0 rgba(0,0,0,0.45), 0 10px 30px rgba(0,0,0,0.6); }}
#tt .a span {{ display: inline-block; padding: 6px 26px 16px; border-radius: 22px; background: #FF3B30; color: #fff; font: 900 102px/1 'RH';
              transform: rotate(-3deg); box-shadow: 0 10px 0 #8E1B14, 0 18px 34px rgba(0,0,0,0.45); }}
#tt .c {{ margin-top: 10px; display: inline-block; padding: 8px 24px 14px; border-radius: 18px; background: rgba(20,23,27,0.9); color: #FFB020;
          font: 900 64px/1.02 'RH'; box-shadow: 0 12px 26px rgba(0,0,0,0.4); }}
#kn {{ position: absolute; left: {kx - 120}px; top: {ky - 120}px; width: 240px; height: 240px; border-radius: 50%; border: 10px solid #FF3B30;
       box-shadow: 0 0 0 6px rgba(255,59,48,0.3), 0 0 40px rgba(255,59,48,0.7); }}
#mt {{ position: absolute; left: {mx}px; top: {my}px; width: 196px; border-radius: 22px; padding: 16px 0 18px; text-align: center; }}
#mt .l {{ font-size: 32px; line-height: 1.1; }}
#mt .bar {{ margin: 12px auto 0; width: 100px; display: flex; flex-direction: column-reverse; gap: 6px; }}
#mt .bar i {{ display: block; height: 24px; border-radius: 6px; }}
#mt .p {{ margin-top: 12px; font-size: 48px; color: #fff; text-shadow: none; }}
#mt .w {{ margin-top: 6px; font-size: 30px; line-height: 1.1; color: #FF5A4E; text-shadow: 0 0 12px rgba(255,59,48,0.9); }}
#tip {{ position: absolute; left: 44px; top: {L['tip']}px; display: flex; align-items: center; gap: 18px; padding: 16px 28px 18px 18px; border-radius: 24px;
        background: linear-gradient(180deg, rgba(30,34,40,0.96), rgba(18,21,25,0.96)); border: 4px solid #5E6670; box-shadow: 0 14px 30px rgba(0,0,0,0.45); }}
#tip .ic {{ flex: none; padding: 8px 14px; border-radius: 12px; font-size: 34px; }}
#tip .t {{ font: 900 54px/1 'RH'; color: #fff; white-space: nowrap; }}
#tip .t em {{ font-style: normal; color: #FFB020; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px; border-radius: 999px; background: #fff; color: #14171B;
              font: 900 30px/1 'RH'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: #FFB020; }}
</style></head><body>{bg}
  <div id="kn"></div>
  <div id="tt" style="top:{L['tt']}px">
    <div class="k led">{DOWN.format(s=40, c='#FFB020')}Turun tangga</div>
    <div class="a"><b>Lutut</b><span>SAKIT?</span></div>
    <div class="c">Ini puncanya&hellip;</div>
  </div>
  <div id="mt" class="led"><div class="l">Beban<br>lutut</div><div class="bar">{segs}</div><div class="p">100%</div><div class="w">Lebih<br>muatan!</div></div>
  <div id="tip"><span class="ic led">TIP</span><span class="t"><em>Otot peha</em> = brek lutut</span></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T_PHOTO)
    mask = head_mask(fr, model)
    canvas = Image.new("RGB", (W, H)); canvas.paste(polish(fr), (0, L["oy"]))
    if L["oy"] + 1920 < H:   # fill the strip below the photo with its bottom row (paving)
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

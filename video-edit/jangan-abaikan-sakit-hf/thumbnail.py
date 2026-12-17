"""TikTok covers for "Sakit? Jangan ignore!", in the video's "Papan Tanda Jalan" look
(asphalt #1E2023, sign yellow #FFC20E, green #00704A, blue #0B4EA2, red #D7262E; Overpass + Overpass Mono).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0018 at 5.00 s (the sharpest frame of her smile after "train smart"). Eyes open, facing the camera, with the
clinic sign and the spine model behind her.

Head mask: hair + face skin (selfie_multiclass.tflite). The overlay is rendered again on a transparent background and
checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0018.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 5.00
LAYOUTS = {
    # oy: photo offset; tt: top of the title; dr: (left, top) of the direction sign; jt: top of the "jangan tunggu" row
    "34": dict(H=1440, oy=-240, tt=24, dr=(708, 760), jt=350, brand=None),
    "916": dict(H=1920, oy=0, tt=250, dr=(708, 1050), jt=580, brand=1712),
}
ARR_R = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M22 12l-9 8v-5H2V9h11V4z" fill="{c}"/></svg>'
ARR_UR = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M7 4h13v13l-4.6-4.6L7.8 20 4 16.2l7.6-7.6z" fill="{c}"/></svg>'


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
    H = L["H"]; dx, dy = L["dr"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'OV'; src: url('{assets}/fonts/overpass-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
@font-face {{ font-family: 'OV'; src: url('{assets}/fonts/overpass-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
@font-face {{ font-family: 'OV'; src: url('{assets}/fonts/overpass-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
@font-face {{ font-family: 'OM'; src: url('{assets}/fonts/overpass-mono-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#1E2023'}; font-family: 'OV'; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(30,32,35,0.35) 0%, rgba(30,32,35,0) 30%, rgba(30,32,35,0) 70%, rgba(30,32,35,0.5) 100%); }}
.sh {{ box-shadow: 0 16px 34px rgba(0,0,0,0.45); }}
#tt {{ position: absolute; left: 40px; width: 1000px; display: flex; align-items: center; gap: 34px; }}
#dm {{ position: relative; flex: none; width: 230px; height: 230px; margin: 40px 10px; }}
#dm .sq {{ position: absolute; inset: 0; background: #FFC20E; border: 12px solid #111; border-radius: 22px; transform: rotate(45deg);
          box-shadow: 0 0 0 7px #FFC20E, 0 18px 36px rgba(0,0,0,0.45); }}
#dm .in {{ position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #111; font-weight: 900; }}
#dm .in .x {{ font-size: 80px; line-height: 0.9; }}
#dm .in .s {{ font-size: 52px; line-height: 1; }}
#tt .r {{ flex: 1; }}
#tt .a {{ display: inline-block; padding: 10px 26px 2px; border-radius: 16px; background: #fff; border: 7px solid #111; color: #111; font-size: 70px; line-height: 1; font-weight: 900; }}
#tt .b {{ margin-top: 16px; display: flex; align-items: center; gap: 18px; padding: 14px 22px 8px 16px; border-radius: 20px; background: #D7262E; color: #fff; }}
#tt .b .ng {{ position: relative; flex: none; width: 112px; height: 112px; border-radius: 50%; background: #fff; border: 13px solid #8E1219; }}
#tt .b .ng i {{ position: absolute; left: 50%; top: 50%; width: 100px; height: 13px; margin: -6.5px 0 0 -50px; background: #8E1219; transform: rotate(-45deg); }}
#tt .b .t {{ font-size: 88px; line-height: 0.92; font-weight: 900; }}
#dr {{ position: absolute; left: {dx}px; top: {dy}px; width: 336px; padding: 16px 18px 18px; border-radius: 18px; background: #00704A; border: 5px solid #fff;
       outline: 4px solid #00704A; color: #fff; }}
#dr .r1 {{ display: flex; align-items: center; gap: 12px; font-size: 44px; line-height: 1; font-weight: 900; }}
#dr .r1 .n {{ flex: none; width: 52px; height: 52px; border-radius: 50%; background: #fff; color: #00704A; display: flex; align-items: center; justify-content: center; font-size: 36px; }}
#dr .ex {{ position: relative; margin-top: 18px; border: 4px solid #fff; border-radius: 12px; padding: 34px 14px 12px; }}
#dr .ex .tg {{ position: absolute; left: 12px; top: -4px; padding: 6px 10px 2px; border-radius: 0 0 10px 10px; background: #FFC20E; color: #111;
              font: 700 28px/1 'OM'; letter-spacing: 0.04em; }}
#dr .ex .ar {{ position: absolute; right: 10px; top: 10px; }}
#dr .ex .t {{ font-size: 46px; line-height: 0.98; font-weight: 900; }}
#jt {{ position: absolute; left: 40px; top: {L['jt']}px; display: flex; align-items: center; gap: 22px; }}
#jt .ns {{ position: relative; flex: none; width: 190px; height: 190px; border-radius: 50%; background: #0B4EA2; border: 22px solid #D7262E; overflow: hidden;
          box-shadow: 0 0 0 6px #fff, 0 16px 30px rgba(0,0,0,0.45); }}
#jt .ns i {{ position: absolute; left: 50%; top: 50%; width: 200px; height: 20px; margin: -10px 0 0 -100px; background: #D7262E; }}
#jt .pl {{ padding: 16px 30px 6px; border-radius: 18px; background: #fff; border: 7px solid #111; color: #111; text-align: center; }}
#jt .pl .a {{ font-size: 36px; line-height: 1; font-weight: 800; color: #D7262E; letter-spacing: 0.1em; }}
#jt .pl .b {{ font-size: 86px; line-height: 1; font-weight: 900; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 8px; border-radius: 999px; background: #fff; color: #1E2023;
              font: 900 30px/1 'OV'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; margin-top: -4px; }}
#brand .wa {{ background: #FFC20E; }}
</style></head><body>{bg}
  <div id="tt" style="top:{L['tt']}px">
    <div id="dm"><div class="sq"></div><div class="in"><span class="x">!</span><span class="s">SAKIT?</span></div></div>
    <div class="r"><div class="a sh">Jangan</div>
      <div class="b sh"><span class="ng"><i></i></span><span class="t">IGNORE!</span></div></div>
  </div>
  <div id="dr" class="sh"><div class="r1"><span class="n">1</span>PERIKSA DULU</div>
    <div class="ex"><span class="tg">KELUAR</span><span class="ar">{ARR_UR.format(s=52, c='#fff')}</span><div class="t">RETURN<br>TO SPORT</div></div></div>
  <div id="jt"><div class="ns"><i style="transform: rotate(45deg);"></i><i style="transform: rotate(-45deg);"></i></div>
    <div class="pl sh"><div class="a">JANGAN</div><div class="b">TUNGGU</div></div></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T_PHOTO)
    mask = head_mask(fr, model)
    canvas = Image.new("RGB", (W, H)); canvas.paste(polish(fr), (0, L["oy"]))
    if L["oy"] + 1920 < H:   # fill the strip below the photo with its bottom row
        b = L["oy"] + 1920; canvas.paste(canvas.crop((0, b - 1, W, b)).resize((W, H - b)), (0, b))
    if L["oy"] > 0:          # fill the strip above the photo with its top row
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

"""TikTok covers for "Bersin, batuk, tiba-tiba sakit belakang?", in the video's "Amaran Gempa" (seismograph) look
(card #15171C, paper #F5F0E1, orange #FF6B1A, red #E63B2E; Bebas Neue + Sofia Sans Condensed).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0028 at 6.90 s (sharp, mouth closed, eyes open with a concerned look). She holds the spine model upright in front of
the certificate wall. The strip above the photo is filled with a blurred, darkened mirror of the photo's top.

Head mask: hair + face skin (selfie_multiclass.tflite). The overlay is rendered again on a transparent background and
checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0028.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 6.90
LAYOUTS = {
    # oy: photo offset; tt: top of the title board; bb: top of the bubbles; kc: top of the "punca" card
    "34": dict(H=1440, oy=110, tt=24, bb=560, kc=1050, brand=None),
    "916": dict(H=1920, oy=290, tt=250, bb=780, kc=1300, brand=1712),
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


def trace():
    rnd = random.Random(4); pts = []
    for i in range(0, 961, 4):
        y = rnd.uniform(-2, 2)
        for x0, amp in ((300, 30), (560, 26)):
            d = (i - x0) / 100
            if 0 <= d < 1.6:
                y += amp * math.sin(2 * math.pi * 6 * d) * math.exp(-d * 2.6)
        pts.append(f"{i},{round(36 + y, 1)}")
    return "M" + " L".join(pts)


def page(L, assets, photo, overlay_only):
    H = L["H"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'BN'; src: url('{assets}/fonts/bebas-neue-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'SC'; src: url('{assets}/fonts/sofia-sans-condensed-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
@font-face {{ font-family: 'SC'; src: url('{assets}/fonts/sofia-sans-condensed-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#15171C'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(21,23,28,0.45) 0%, rgba(21,23,28,0) 34%, rgba(21,23,28,0) 72%, rgba(21,23,28,0.5) 100%); }}
.bn {{ font-family: 'BN'; font-weight: 400; letter-spacing: 0.02em; }}
.sc {{ font-family: 'SC'; font-weight: 800; }}
#tt {{ position: absolute; left: 40px; width: 1000px; border-radius: 26px; background: rgba(21,23,28,0.94); border: 5px solid #FF6B1A;
       box-shadow: 0 16px 34px rgba(0,0,0,0.5); padding: 18px 30px 0; overflow: hidden; }}
#tt .a {{ font-size: 50px; line-height: 1; color: #F5F0E1; }}
#tt .a b {{ color: #FF6B1A; font-weight: 900; }}
#tt .b {{ margin-top: 6px; font-size: 126px; line-height: 0.88; color: #fff; }}
#tt .b em {{ font-style: normal; color: #FF6B1A; }}
#tt .sm {{ margin: 12px -30px 0; height: 76px; background: repeating-linear-gradient(90deg, rgba(20,20,20,0.1) 0 1px, transparent 1px 24px), #F5F0E1;
          border-top: 4px solid #141414; position: relative; }}
#tt .sm svg {{ position: absolute; left: 30px; top: 2px; }}
#tt .sm .lb {{ position: absolute; right: 22px; top: 12px; font-size: 44px; line-height: 1; color: #E63B2E; }}
.bb {{ position: absolute; padding: 10px 24px 2px; border-radius: 22px; font-size: 110px; line-height: 1; box-shadow: 0 14px 28px rgba(0,0,0,0.45); }}
#b1 {{ left: 40px; top: {L['bb']}px; background: #FF6B1A; color: #141414; transform: rotate(-5deg); }}
#b2 {{ left: 80px; top: {L['bb'] + 170}px; background: #F5F0E1; color: #141414; border: 6px solid #141414; transform: rotate(4deg); }}
#kc {{ position: absolute; left: 40px; top: {L['kc']}px; width: 400px; border-radius: 22px; background: rgba(21,23,28,0.94); border: 4px solid #FF6B1A;
       padding: 16px 22px 10px; box-shadow: 0 14px 28px rgba(0,0,0,0.45); }}
#kc .a {{ font-size: 40px; line-height: 1; color: #F5F0E1; }}
#kc .b {{ margin-top: 4px; display: flex; align-items: center; gap: 12px; font-size: 84px; line-height: 0.95; color: #FF6B1A; }}
#kc .b svg {{ flex: none; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #F5F0E1; color: #15171C;
              font: 900 32px/1 'SC'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: #FF6B1A; }}
</style></head><body>{bg}
  <div id="tt" style="top:{L['tt']}px"><div class="a sc"><b>Bersin</b>, <b>batuk</b>&hellip; tiba-tiba</div>
    <div class="b bn"><em>SAKIT BELAKANG?</em></div>
    <div class="sm"><svg width="700" height="72" viewBox="0 0 960 72" preserveAspectRatio="none"><path d="{trace()}" fill="none" stroke="#141414" stroke-width="3.4"/></svg>
      <div class="lb bn">&#9679; GEGARAN!</div></div></div>
  <div class="bb bn" id="b1">ACHOO!</div>
  <div class="bb bn" id="b2">UHUK!</div>
  <div id="kc"><div class="a sc">Ada kaitan dengan</div>
    <div class="b bn">SPINE! <svg width="70" height="70" viewBox="0 0 24 24"><path d="M2 12l9-8v5h11v6H11v5z" fill="#FF6B1A" transform="rotate(180 12 12)"/></svg></div></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; oy = L["oy"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T_PHOTO)
    mask = head_mask(fr, model)
    ph = polish(fr)
    canvas = Image.new("RGB", (W, H)); canvas.paste(ph, (0, oy))
    if oy > 0:   # above the photo: blurred, darkened mirror of its top
        top = ImageOps.flip(ph.crop((0, 0, W, oy))).filter(ImageFilter.GaussianBlur(18))
        canvas.paste(ImageEnhance.Brightness(top).enhance(0.55), (0, 0))
    if oy + 1920 < H:
        b = oy + 1920; canvas.paste(canvas.crop((0, b - 1, W, b)).resize((W, H - b)), (0, b))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    head = np.zeros((H, W), bool)
    s0, s1 = max(0, -oy), min(1920, H - oy)
    head[s0 + oy:s1 + oy] = mask[s0:s1]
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

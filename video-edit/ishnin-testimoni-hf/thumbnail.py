"""TikTok covers for the Pakcik Ishnin testimonial, in the video's "Kad Kemajuan Pesakit" look: a cream card with a teal
header strip, coral for "dulu", green for "sekarang". Fonts: Fredoka + Hanken Grotesk + Lora Italic, the same as the video.
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: IMG_9941.MOV at 4.20 s, from the 4K original, downscaled with lanczos and not sharpened. Both are smiling at the
camera. The v1 frame (110.30 s, mid-laugh) had twice the clip's median face motion, and with sharpening it looked
compressed, so the client asked for another. 4.20 s is one of the stillest moments of the clip (frame difference on the
faces, 10 fps), and its faces are sharp (Laplacian variance). The card goes above their heads, over the banner; the chip sits on their clothes.

Head mask: hair + face skin (selfie_multiclass.tflite), run on the placed photo, plus a 30 px margin around it. The overlay
is rendered again on a transparent background and checked against that mask (overlap must be 0 px).

usage: python thumbnail.py <IMG_9941.MOV> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 4.20
LAYOUTS = {
    # oy: vertical offset of the 1080x1920 photo; cd: top of the card; ch: top of the chip; brand: top of the brand pills
    "34": dict(H=1440, oy=-150, cd=48, ch=1262, brand=None),
    "916": dict(H=1920, oy=0, cd=246, ch=1556, brand=1742),
}
CR, TL, CO, GN, SU, INK = "#FFF8EC", "#0F5C63", "#E8684A", "#2E9E5B", "#FFC857", "#1D2A30"
TICK = (f'<svg width="96" height="84" viewBox="0 0 70 60"><path d="M8 32 L26 50 L62 8" fill="none" stroke="{GN}" stroke-width="12" '
        f'stroke-linecap="round" stroke-linejoin="round"/></svg>')
STAR = (f'<svg width="46" height="44" viewBox="0 0 24 23"><path d="M12 1.5l3.1 6.6 7.2.9-5.3 5 1.4 7.1L12 17.6 5.6 21.1 7 14 1.7 9l7.2-.9z" '
        f'fill="{SU}" stroke="#C98A12" stroke-width="1"/></svg>')
HEART = ('<svg width="34" height="31" viewBox="0 0 24 22"><path d="M12 21s-9-5.6-9-12.2C3 5 5.6 2.6 8.6 2.6c1.6 0 2.8.8 3.4 1.9.6-1.1 '
         '1.8-1.9 3.4-1.9C18.4 2.6 21 5 21 8.8 21 15.4 12 21 12 21z" fill="#FF8C7A"/></svg>')


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", "scale=1080:1920:flags=lanczos",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB").resize((W, 1920), Image.LANCZOS)


def polish(im):
    # no sharpening: it brings out the phone's compression noise
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.04)).enhance(1.03)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def grow(mask, px):
    im = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * px + 1))
    return np.asarray(im) > 0


def page(L, assets, photo, overlay_only):
    H = L["H"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    fnt = "".join(f"@font-face {{ font-family: '{fa}'; src: url('{assets}/fonts/{f}.woff2') format('woff2'); font-weight: {w}; font-style: {st}; }}"
                  for fa, f, w, st in (("FR", "fredoka-latin-700-normal", 700, "normal"), ("HG", "hanken-grotesk-latin-800-normal", 800, "normal"),
                                       ("LO", "lora-latin-600-italic", 600, "italic")))
    stars = "".join(STAR for _ in range(5))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fnt}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#EDE7DC'}; }}
#ph {{ position: absolute; left: 0; top: {L['oy']}px; width: {W}px; height: 1920px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(15,30,35,0.30) 0%, rgba(15,30,35,0) 34%, rgba(15,30,35,0) 66%, rgba(15,30,35,0.45) 100%); }}
.fr {{ font-family: 'FR'; font-weight: 700; }}
.hg {{ font-family: 'HG'; font-weight: 800; }}
#cd {{ position: absolute; left: 64px; top: {L['cd']}px; width: 952px; border-radius: 28px; overflow: hidden; background: {CR}; text-align: center;
       box-shadow: 0 0 0 5px #fff, 0 22px 44px rgba(0,0,0,0.45); }}
#cd .hd {{ display: flex; justify-content: center; align-items: center; gap: 12px; padding: 14px 20px 12px; background: {TL}; color: #fff;
           font-size: 36px; line-height: 1; letter-spacing: 0.04em; }}
#cd .bd {{ padding: 18px 24px 24px; }}
#cd .st {{ display: flex; justify-content: center; gap: 6px; }}
#cd .l1 {{ margin-top: 10px; font-size: 66px; line-height: 1; color: {INK}; white-space: nowrap; }}
#cd .l1 b {{ font-weight: 700; color: {CO}; }}
#cd .l2 {{ margin-top: 12px; display: flex; justify-content: center; align-items: center; gap: 18px; font-size: 112px; line-height: 1; color: {GN}; white-space: nowrap; }}
#cd .l2 i {{ font-style: normal; font-size: 62px; color: {INK}; }}
#ch {{ position: absolute; left: 0; right: 0; top: {L['ch']}px; text-align: center; }}
#ch span {{ display: inline-block; padding: 16px 34px 14px; border-radius: 18px; background: {CR}; color: {TL}; font: italic 600 50px/1 'LO'; white-space: nowrap;
            box-shadow: 0 0 0 4px {SU}, 0 14px 28px rgba(0,0,0,0.45); }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #fff; color: {TL};
              font: 800 32px/1 'HG'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: {GN}; color: #fff; }}
</style></head><body>{bg}
  <div id="cd"><div class="hd hg">{HEART}TESTIMONI PAKCIK ISHNIN</div>
    <div class="bd"><div class="st">{stars}</div>
      <div class="l1 fr">DULU: <b>TAK BOLEH BERDIRI</b></div>
      <div class="l2 fr"><i>SEKARANG?</i>BOLEH! {TICK}</div></div></div>
  <div id="ch"><span>“Saya sangat recommend!”</span></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = polish(grab(src, T_PHOTO))
    assert L["oy"] <= 0 and L["oy"] + 1920 >= H, "photo does not fill the frame"
    canvas = Image.new("RGB", (W, H)); canvas.paste(fr, (0, L["oy"]))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    head = head_mask(canvas, model)
    ys, xs = np.nonzero(head)
    print("head box", xs.min(), xs.max(), ys.min(), ys.max())
    zone = grow(head, 30)
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(page(L, os.path.abspath(assets), os.path.abspath(photo), kind == "over"))
        png = os.path.join(work, f"cover_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js"), html, png, str(W), str(H)]
                       + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=97, subsampling=0)
    alpha = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    ay, ax = np.nonzero(alpha)
    print("wrote", out, "overlay box", ax.min(), ax.max(), ay.min(), ay.max(),
          "overlap px with head", int((alpha & head).sum()), "with head+30px", int((alpha & zone).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:7])

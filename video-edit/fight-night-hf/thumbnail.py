"""TikTok covers for "Jadi fisio bulan Disember... appointment back-to-back be like...", in the video's "Fight Night"
boxing-broadcast look (fight black #0B0B0D, gold #F5B700, corner red #E1062C; Alfa Slab One + Teko).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0057 at 10.40 s, the corner. The physio sits with the towel on his shoulders and the cup in his hand, cheeks
full of water, while the crew rubs his shoulders (sharp, both faces clear, URBAN poster on the door behind).

Head mask: hair + face skin (selfie_multiclass.tflite). The overlay is rendered again on a transparent background and
checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0057.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 10.40
LAYOUTS = {
    # oy: photo offset; title: top of the title card; bar: top of the broadcast card
    "34": dict(H=1440, oy=-200, title=34, bar=1092, brand=None),
    "916": dict(H=1920, oy=0, title=250, bar=1300, brand=1690),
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


BELL = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 3a6 6 0 0 0-6 6v4l-2 3h16l-2-3V9a6 6 0 0 0-6-6z" fill="{c}"/>'
        '<circle cx="12" cy="19.5" r="2" fill="{c}"/></svg>')
GLOVE = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M7 4h7a5 5 0 0 1 5 5v5a5 5 0 0 1-5 5H9l-3-3V9a2 2 0 0 1 1-2z" fill="{c}"/>'
         '<path d="M6 12h4" stroke="{k}" stroke-width="2" stroke-linecap="round"/><rect x="8" y="19" width="8" height="3" rx="1" fill="{c}"/></svg>')


def page(L, assets, photo, overlay_only):
    H = L["H"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'AS'; src: url('{assets}/fonts/alfa-slab-one-latin-400-normal.woff2') format('woff2'); font-weight: 400; }}
@font-face {{ font-family: 'TK'; src: url('{assets}/fonts/teko-latin-600-normal.woff2') format('woff2'); font-weight: 600; }}
@font-face {{ font-family: 'TK'; src: url('{assets}/fonts/teko-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
:root {{ --bk: #0B0B0D; --gd: #F5B700; --rd: #E1062C; --wt: #F7F7F7; --gr: #A7A7AE; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0B0B0D'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 45% 50%, rgba(11,11,13,0) 52%, rgba(11,11,13,0.5) 100%); }}
.plate {{ background: linear-gradient(180deg, rgba(23,23,27,0.96) 0%, rgba(11,11,13,0.96) 100%); border: 4px solid var(--gd);
          box-shadow: 0 16px 36px rgba(0,0,0,0.55); }}
.tk {{ font-family: 'TK'; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; }}
#tt {{ position: absolute; left: 40px; width: 1000px; border-radius: 30px; padding: 16px 34px 24px; }}
#tt .hd {{ display: flex; align-items: center; justify-content: space-between; font-size: 52px; line-height: 1.2; color: var(--gd); }}
#tt .hd .rn {{ display: flex; align-items: center; gap: 10px; padding: 0 16px; border-radius: 12px; background: var(--rd); color: #fff; }}
#tt .a {{ margin-top: 4px; font: 400 92px/1.05 'AS'; color: #fff; }}
#tt .b {{ font: 400 132px/1.02 'AS'; color: var(--gd); letter-spacing: 0.01em; text-shadow: 0 7px 0 var(--rd); white-space: nowrap; }}
#bar {{ position: absolute; left: 40px; width: 1000px; }}
#bar .ln {{ display: flex; align-items: center; gap: 14px; margin: 0 auto 16px; width: max-content; padding: 10px 28px 12px; border-radius: 18px;
            background: var(--gd); color: var(--bk); font: 400 54px/1.1 'AS'; box-shadow: 0 10px 0 #A87D00, 0 18px 30px rgba(0,0,0,0.45); white-space: nowrap; }}
#br {{ display: flex; height: 176px; border-radius: 26px; overflow: hidden; }}
#br .cn {{ flex: none; width: 330px; background: var(--rd); padding: 16px 24px; display: flex; flex-direction: column; justify-content: center; }}
#br .cn .a {{ font-size: 38px; line-height: 1; color: rgba(255,255,255,0.88); }}
#br .cn .b {{ margin-top: 6px; font: 400 54px/0.95 'AS'; color: #fff; }}
#br .tm {{ flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; background: var(--bk); }}
#br .tm .a {{ font-size: 40px; line-height: 1; color: var(--gd); }}
#br .tm .b {{ font-family: 'TK'; font-weight: 700; font-size: 118px; line-height: 0.85; color: var(--rd); }}
#br .pc {{ flex: none; width: 220px; background: #1C1C21; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
#br .pc .a {{ font-size: 38px; line-height: 1; color: var(--gr); }}
#br .pc .b {{ font-family: 'TK'; font-weight: 700; font-size: 86px; line-height: 0.9; color: #fff; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 10px 24px 6px; border-radius: 999px; background: var(--wt); color: var(--bk);
              font: 600 38px/1 'TK'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; margin-top: -4px; }}
#brand .wa {{ background: var(--gd); }}
</style></head><body>{bg}
  <div id="tt" class="plate" style="top:{L['title']}px"><div class="hd tk"><span>POV</span><span class="rn">{BELL.format(s=44, c='#fff')}Round 9 &middot; Tamat</span></div>
    <div class="a">Jadi fisio bulan</div><div class="b">DISEMBER&hellip;</div></div>
  <div id="bar" style="top:{L['bar']}px"><div class="ln">{BELL.format(s=50, c='#0B0B0D')}Appointment back-to-back!</div>
    <div id="br" class="plate"><div class="cn tk"><span class="a">Sudut merah</span><span class="b">Fisio<br>Urban</span></div>
      <div class="tm tk"><span class="a">Rehat</span><span class="b">0:05</span></div>
      <div class="pc tk"><span class="a">Pesakit</span><span class="b">9/18</span></div></div></div>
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

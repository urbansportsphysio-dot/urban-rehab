"""TikTok covers for "Sakit hilang dalam 1 sesi? Itu gimmick.", in the video's "Iklan Tipu vs Realiti" look
(navy #0E1A3A, yellow #FFD60A, red #E5232B, green #1FB97A; Bungee + Onest).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0009 at 8.80 s (sharp, eyes open, eyebrows up with a knowing "betul ke?" look, mouth nearly closed).
The photo is moved down (60 px on 3:4, 260 px on 9:16, as in the video) under a navy dotted header. Her long hair reaches
the bottom of the frame, so the REALITI chip sits between the GIMMICK! stamp and the top of her head, and the 9:16 brand
pills sit below the photo's hair line.

Head mask: hair + face skin (selfie_multiclass.tflite). The overlay is rendered again on a transparent background and
checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0009.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 8.80
LAYOUTS = {
    # oy: photo offset; tt: top of the title board; ch: top of the bottom chip; brand: top of the brand pills
    "34": dict(H=1440, oy=60, tt=26, ch=490, brand=None),
    "916": dict(H=1920, oy=260, tt=250, ch=700, brand=1768),
}
STAR = ("M150 0 L176 52 L232 26 L222 86 L282 92 L240 136 L292 172 L232 186 L254 242 L196 226 L180 286 L150 240 L120 286 "
        "L104 226 L46 242 L68 186 L8 172 L60 136 L18 92 L78 86 L68 26 L124 52 Z")


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB").resize((W, 1920), Image.LANCZOS)


def polish(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=80, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.06)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def page(L, assets, photo, overlay_only):
    H, oy = L["H"], L["oy"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    hdr = f'<div id="hdr" style="height:{oy}px"></div>' if oy > 0 else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>{hdr}'
    tt = L["tt"]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'BG'; src: url('{assets}/fonts/bungee-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'ON'; src: url('{assets}/fonts/onest-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
@font-face {{ font-family: 'ON'; src: url('{assets}/fonts/onest-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0E1A3A'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(14,26,58,0.5) 0%, rgba(14,26,58,0) 30%, rgba(14,26,58,0) 74%, rgba(14,26,58,0.55) 100%); }}
#hdr {{ position: absolute; left: 0; top: 0; width: {W}px; background: radial-gradient(circle, rgba(255,214,10,0.16) 2px, transparent 2.5px) 0 0 / 22px 22px,
        linear-gradient(180deg, #0B1530, #14244F); border-bottom: 6px solid #FFD60A; box-shadow: 0 10px 24px rgba(0,0,0,0.45); }}
.bg {{ font-family: 'BG'; font-weight: 400; }}
.on {{ font-family: 'ON'; font-weight: 900; }}
#tt {{ position: absolute; left: 40px; top: {tt}px; width: 1000px; border-radius: 26px; background: rgba(14,26,58,0.95); border: 5px solid #FFD60A;
       box-shadow: 0 16px 34px rgba(0,0,0,0.5); padding: 22px 30px 26px 330px; height: 300px; }}
#tt .a {{ font-size: 58px; line-height: 1; color: #fff; }}
#tt .b {{ margin-top: 16px; display: inline-block; position: relative; padding: 14px 30px 4px 58px; background: #FFD60A; color: #0E1A3A; font-size: 104px; line-height: 1;
          clip-path: polygon(34px 0, 100% 0, 100% 100%, 34px 100%, 0 50%); }}
#tt .b i {{ position: absolute; left: 26px; top: 50%; margin-top: -10px; width: 20px; height: 20px; border-radius: 50%; background: #0E1A3A; }}
#st {{ position: absolute; left: 52px; top: {tt + 6}px; width: 290px; height: 290px; transform: rotate(-8deg); }}
#st svg {{ position: absolute; inset: 0; }}
#st .tx {{ position: absolute; left: 0; top: 84px; width: 290px; text-align: center; color: #E5232B; }}
#st .x {{ font-size: 40px; line-height: 1; color: #0E1A3A; }}
#st .y {{ font-size: 62px; line-height: 1.05; }}
#gk {{ position: absolute; left: 380px; top: {tt + 262}px; padding: 14px 34px 4px; border: 10px double #E5232B; border-radius: 18px; color: #E5232B;
       background: rgba(255,255,255,0.95); font-size: 104px; line-height: 1; transform: rotate(-7deg); box-shadow: 0 14px 30px rgba(0,0,0,0.4); white-space: nowrap; }}
#ch {{ position: absolute; left: 0; right: 0; top: {L['ch']}px; text-align: center; }}
#ch span {{ display: inline-flex; align-items: center; gap: 14px; padding: 16px 30px 14px; border-radius: 18px; background: rgba(14,26,58,0.95);
            border-bottom: 6px solid #FFD60A; color: #fff; font-size: 44px; line-height: 1; box-shadow: 0 12px 26px rgba(0,0,0,0.45); }}
#ch b {{ color: #FFD60A; font-weight: 900; }}
#ch em {{ font-style: normal; padding: 8px 14px 6px; border-radius: 10px; background: #1FB97A; font-size: 38px; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #fff; color: #0E1A3A;
              font: 900 32px/1 'ON'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: #FFD60A; }}
</style></head><body>{bg}
  <div id="tt"><div class="a bg">SAKIT HILANG<br>DALAM</div><div class="b bg"><i></i>1 SESI?</div></div>
  <div id="st"><svg viewBox="0 0 300 290" width="290" height="290"><path d="{STAR}" fill="#FFD60A" stroke="#0E1A3A" stroke-width="6" stroke-linejoin="round"/></svg>
    <div class="tx bg"><div class="x">SEMBUH</div><div class="y">CEPAT!</div></div></div>
  <div id="gk" class="bg">GIMMICK!</div>
  <div id="ch"><span class="on"><em>REALITI</em>Fisio <b>17 tahun</b> terangkan</span></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; oy = L["oy"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T_PHOTO)
    mask = head_mask(fr, model)
    ph = polish(fr)
    canvas = Image.new("RGB", (W, H), (14, 26, 58)); canvas.paste(ph, (0, oy))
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

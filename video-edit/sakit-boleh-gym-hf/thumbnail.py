"""TikTok covers for "Saya ada sakit, boleh tak saya pergi gym?" (Ms Yamuna), in the video's "Papan WOD Gym" look
(gym whiteboard with a silver frame and yellow magnets): marker black #1B1F24, red #D62828, blue #1F5FBF, green #1E8E3E,
magnet yellow #FFC300. Fonts: Lilita One + Andika, the same as the video.
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0048 at 33.60 s, the pause after "...then you have to stop." Her eyes are open, her lips are pressed in a
"boleh ke?" look, and her hands rest still. It was the sharpest frame of the pauses (edge variance on the face). The frame
is scaled 1.1x (3:4) or 1.0x (9:16, so the photo fills the frame) around her head (the head centre comes from the mask).
The whiteboard card and the red answer tag go above her head (over the clinic sign); the chip goes on the scrubs below her hair.

Head mask: hair + face skin (selfie_multiclass.tflite), run on the scaled photo. The overlay is rendered again on a
transparent background and checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0048.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 33.60
LAYOUTS = {
    # s: photo zoom; hy: where the head centre lands (the mask includes her long hair down to the shoulders, so the
    # "head" box is tall); cd: top of the whiteboard card; tg: top of the red tag (between the card and her head);
    # ch: top of the chip (below the hair, on the scrubs)
    "34": dict(H=1440, s=1.1, hy=940, cd=40, tg=446, ch=1336, brand=None),
    "916": dict(H=1920, s=1.0, hy=1215, cd=262, tg=692, ch=1596, brand=1740),
}
BK, RD, BL, GR, YL = "#1B1F24", "#D62828", "#1F5FBF", "#1E8E3E", "#FFC300"
TICK = (f'<svg width="74" height="64" viewBox="0 0 70 60"><path d="M8 32 L26 50 L62 8" fill="none" stroke="{GR}" stroke-width="12" '
        f'stroke-linecap="round" stroke-linejoin="round"/></svg>')
CROSS = (f'<svg width="62" height="62" viewBox="0 0 60 60"><path d="M10 10 L50 50 M50 10 L10 50" fill="none" stroke="{RD}" stroke-width="12" '
         f'stroke-linecap="round"/></svg>')


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB").resize((W, 1920), Image.LANCZOS)


def polish(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2.4, percent=90, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.05)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def page(L, assets, photo, overlay_only):
    H = L["H"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    fnt = "".join(f"@font-face {{ font-family: '{fa}'; src: url('{assets}/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; }}"
                  for fa, f, w in (("PM", "lilita-one", 400), ("AN", "andika", 700)))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fnt}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#E9ECEA'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(20,24,30,0.25) 0%, rgba(20,24,30,0) 30%, rgba(20,24,30,0) 62%, rgba(20,24,30,0.5) 100%); }}
.pm {{ font-family: 'PM'; font-weight: 400; }}
.an {{ font-family: 'AN'; font-weight: 700; }}
#cd {{ position: absolute; left: 70px; top: {L['cd']}px; width: 940px; border-radius: 12px; text-align: center; color: {BK};
       background: linear-gradient(160deg, #FFFFFF 0%, #F1F3F1 55%, #E8EBE8 100%); border: 14px solid #B8BEC4;
       box-shadow: inset 0 0 0 3px #E1E5E8, 0 0 0 3px #8D949B, 0 20px 40px rgba(0,0,0,0.45); padding: 34px 24px 26px; }}
.mg {{ position: absolute; top: -26px; width: 44px; height: 44px; border-radius: 50%; background: radial-gradient(circle at 35% 35%, #FFE680, {YL} 55%, #C99A00);
       box-shadow: 0 4px 8px rgba(0,0,0,0.35); }}
#cd .q1 {{ font-size: 66px; line-height: 1; }}
#cd .q2 {{ margin-top: 8px; font-size: 104px; line-height: 1; white-space: nowrap; }}
#cd .q2 b {{ font-weight: 400; color: {BL}; }}
#cd .yn {{ margin-top: 18px; display: flex; justify-content: center; gap: 70px; }}
#cd .yn div {{ display: flex; align-items: center; gap: 10px; font-size: 92px; line-height: 1; }}
#cd #y {{ color: {GR}; }}
#cd #n {{ color: {RD}; }}
#tg {{ position: absolute; left: 0; right: 0; top: {L['tg']}px; text-align: center; }}
#tg span {{ display: inline-block; padding: 16px 40px 10px; border-radius: 16px; background: {RD}; color: #fff; font-size: 72px; line-height: 1; white-space: nowrap;
            transform: rotate(-2deg); box-shadow: 0 0 0 6px #fff, 0 16px 30px rgba(0,0,0,0.45); }}
#ch {{ position: absolute; left: 0; right: 0; top: {L['ch']}px; text-align: center; }}
#ch span {{ display: inline-block; padding: 14px 30px 12px; border-radius: 14px; background: {YL}; color: {BK}; font-size: 46px; line-height: 1; white-space: nowrap;
            box-shadow: 0 12px 26px rgba(0,0,0,0.45); }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #fff; color: {GR};
              font: 400 34px/1 'PM'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: {YL}; color: {BK}; }}
</style></head><body>{bg}
  <div id="cd"><i class="mg" style="left: 60px;"></i><i class="mg" style="right: 60px;"></i>
    <div class="q1 pm">ADA SAKIT...</div>
    <div class="q2 pm">BOLEH PERGI <b>GYM?</b></div>
    <div class="yn"><div class="pm" id="y">YES {TICK}</div><div class="pm" id="n">NO {CROSS}</div></div></div>
  <div id="tg"><span class="pm">BOLEH, TAPI MODIFY!</span></div>
  <div id="ch"><span class="an">Bila kena modify? Bila kena STOP?</span></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = polish(grab(src, T_PHOTO))
    hm = head_mask(fr, model); yy, xx = np.nonzero(hm)
    HEAD = ((xx.min() + xx.max()) / 2, (yy.min() + yy.max()) / 2)
    print("source head centre", HEAD)
    sc = L["s"]
    sw, sh = int(W * sc), int(1920 * sc)
    big = fr.resize((sw, sh), Image.LANCZOS)
    ox = int(min(0, max(W - sw, W / 2 - HEAD[0] * sc)))
    oy = int(L["hy"] - HEAD[1] * sc)
    assert oy <= 0 and oy + sh >= H, ("photo does not fill the frame", oy, sh)
    canvas = Image.new("RGB", (W, H), (233, 236, 234)); canvas.paste(big, (ox, oy))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    head = head_mask(canvas, model)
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

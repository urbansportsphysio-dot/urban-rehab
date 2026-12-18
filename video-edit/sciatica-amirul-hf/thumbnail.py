"""TikTok covers for "Sakit pinggang macam kena electric shock sampai ke kaki: sciatica ke?" (Amirul), in the video's
"Litar Saraf" (circuit board) look: PCB green #0B2B22, copper #E39A4C, cyan #3DF2FF, LED red #FF3D3D; Orbitron + Kanit.
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0019 at 17.90 s. This is the sharpest frame of his closing smile: eyes open, mouth closed, mic at his chin, after
"…sebarang soalan". He stands full-body in the source, so the frame is scaled 1.3x around his head. The head sits at the
top and all text goes on the scrubs below it.

Head mask: hair + face skin (selfie_multiclass.tflite), run on the scaled photo. The overlay is rendered again on a
transparent background and checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0019.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 17.90
SCALE = 1.3
HEAD = (540, 460)       # head centre in the 1080x1920 source frame
LAYOUTS = {
    # hy: where the head centre lands; tt: top of the title board; ch: top of the bottom chip; brand: top of the pills
    "34": dict(H=1440, hy=330, tt=690, ch=1300, brand=None),
    "916": dict(H=1920, hy=560, tt=920, ch=1540, brand=1740),
}
TRACE = "M20 40 L260 40 L300 80 L640 80 L680 40 L900 40"


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB").resize((W, 1920), Image.LANCZOS)


def polish(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2.4, percent=90, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.06)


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
    tt = L["tt"]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'OB'; src: url('{assets}/fonts/orbitron-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
@font-face {{ font-family: 'KN'; src: url('{assets}/fonts/kanit-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
@font-face {{ font-family: 'KN'; src: url('{assets}/fonts/kanit-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0B2B22'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(11,43,34,0) 0%, rgba(11,43,34,0) 40%, rgba(11,43,34,0.55) 100%); }}
.ob {{ font-family: 'OB'; font-weight: 900; }}
.kn {{ font-family: 'KN'; font-weight: 800; }}
#tt {{ position: absolute; left: 40px; top: {tt}px; width: 1000px; border-radius: 26px; overflow: hidden; text-align: center;
       background: radial-gradient(circle, rgba(227,154,76,0.22) 2px, transparent 2.5px) 0 0 / 30px 30px, rgba(11,43,34,0.95);
       border: 5px solid #E39A4C; box-shadow: 0 0 0 5px rgba(11,43,34,0.9), 0 18px 36px rgba(0,0,0,0.5); padding: 22px 30px 26px; }}
#tt .a {{ font-size: 50px; line-height: 1.05; color: #fff; }}
#tt .b {{ margin-top: 8px; font-size: 92px; line-height: 1; color: #3DF2FF; text-shadow: 0 0 22px rgba(61,242,255,0.75); white-space: nowrap; }}
#tt .c {{ margin-top: 8px; font-size: 50px; line-height: 1.05; color: #fff; }}
#tt .c b {{ color: #E39A4C; }}
#tt svg {{ display: block; margin: 14px auto 0; }}
#sq {{ position: absolute; left: 0; right: 0; top: {tt + 420}px; text-align: center; }}
#sq span {{ display: inline-block; padding: 18px 40px 12px; border-radius: 18px; background: #FF3D3D; color: #fff; font-size: 96px; line-height: 1;
            transform: rotate(-3deg); box-shadow: 0 0 0 6px #0B2B22, 0 0 30px rgba(255,61,61,0.7), 0 16px 30px rgba(0,0,0,0.45); }}
#ch {{ position: absolute; left: 0; right: 0; top: {L['ch']}px; text-align: center; }}
#ch span {{ display: inline-flex; align-items: center; gap: 14px; padding: 14px 28px 12px; border-radius: 16px; background: rgba(11,43,34,0.95);
            border: 3px solid #E39A4C; color: #fff; font-size: 42px; line-height: 1; box-shadow: 0 12px 26px rgba(0,0,0,0.45); }}
#ch b {{ color: #3DF2FF; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #fff; color: #0B2B22;
              font: 800 32px/1 'KN'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: #E39A4C; }}
</style></head><body>{bg}
  <div id="tt"><div class="a kn">Sakit pinggang macam kena</div><div class="b ob">ELECTRIC SHOCK</div>
    <div class="c kn">sampai ke <b>kaki</b>?</div>
    <svg width="920" height="110" viewBox="0 0 920 110"><path d="{TRACE}" fill="none" stroke="rgba(227,154,76,0.45)" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M20 40 L260 40 L300 80 L520 80" fill="none" stroke="#3DF2FF" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
      <circle cx="520" cy="80" r="16" fill="#fff"/><circle cx="520" cy="80" r="30" fill="rgba(61,242,255,0.35)"/>
      <rect x="0" y="20" width="40" height="40" rx="8" fill="#FF3D3D"/><rect x="880" y="20" width="40" height="40" rx="8" fill="#FF3D3D"/>
      <text x="0" y="104" font-family="OB" font-size="22" fill="#D5DEDA">PINGGANG</text><text x="920" y="104" text-anchor="end" font-family="OB" font-size="22" fill="#D5DEDA">KAKI</text></svg></div>
  <div id="sq"><span class="ob">SCIATICA KE?</span></div>
  <div id="ch"><span class="kn">Fisio terangkan: <b>bukan semua sama</b></span></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = polish(grab(src, T_PHOTO))
    sw, sh = int(W * SCALE), int(1920 * SCALE)
    big = fr.resize((sw, sh), Image.LANCZOS)
    ox, oy = int(W / 2 - HEAD[0] * SCALE), int(L["hy"] - HEAD[1] * SCALE)
    canvas = Image.new("RGB", (W, H), (11, 43, 34)); canvas.paste(big, (ox, oy))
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

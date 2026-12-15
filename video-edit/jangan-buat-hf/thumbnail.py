"""TikTok covers for the skit "Jangan buat" (sakit betis), in the video's "Borang Penilaian Fisio" look
(paper #FBF7EC, ink blue #1D3FAF, stamp red #D7263D, clipboard brown; Patrick Hand + Courier Prime + Black Ops One).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0026 at 2.50 s, the patient on the couch, smiling and looking at the camera (sharp, eyes open).
Polaroid: WA0027 at 3.10 s, the physio's deadpan look (the same frame as the video's freeze).

Head mask: hair + face skin (selfie_multiclass.tflite) on the main photo. The overlay is rendered again on a
transparent background and checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <footage_dir> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
MAIN = ("WA0026", 2.50)
POLA = ("WA0027", 3.10, (270, 430, 790, 1080))   # crop box x0, y0, x1, y1 in the 1080x1920 frame
LAYOUTS = {
    # oy: photo offset; slip: top of the speech slip; pol: (left, top) of the polaroid; form: top of the clipboard
    "34": dict(H=1440, oy=-210, slip=26, pol=(40, 296), form=846, brand=None),
    "916": dict(H=1920, oy=0, slip=244, pol=(40, 520), form=1090, brand=1676),
}


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB").resize((W, 1920), Image.LANCZOS)


def polish(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2.0, percent=70, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.05)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def page(L, assets, photo, pola, overlay_only):
    H = L["H"]; px, py = L["pol"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'PH'; src: url('{assets}/fonts/patrick-hand-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'CR'; src: url('{assets}/fonts/courier-prime-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
@font-face {{ font-family: 'BO'; src: url('{assets}/fonts/black-ops-one-latin-400-normal.woff2') format('woff2'); }}
:root {{ --pp: #FBF7EC; --ink: #1D3FAF; --red: #D7263D; --brn: #8B5A2B; --dk: #1B1A17; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#E9E6DF'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 55% 40%, rgba(27,26,23,0) 55%, rgba(27,26,23,0.3) 100%); }}
.paper {{ background: var(--pp); background-image: repeating-linear-gradient(0deg, rgba(29,63,175,0.08) 0 2px, transparent 2px 52px);
          box-shadow: 0 8px 0 rgba(0,0,0,0.12), 0 16px 34px rgba(0,0,0,0.4); }}
.tape {{ position: absolute; width: 170px; height: 40px; background: rgba(255,236,170,0.85); box-shadow: 0 2px 5px rgba(0,0,0,0.18); }}
.cr {{ font-family: 'CR'; font-weight: 700; letter-spacing: 0.04em; text-transform: uppercase; }}
#slip {{ position: absolute; left: 40px; width: 1000px; padding: 20px 30px 22px; border-radius: 8px; transform: rotate(-1.2deg); }}
#slip .tape {{ left: 415px; top: -18px; transform: rotate(-3deg); }}
#slip .tag {{ display: inline-block; padding: 4px 14px; border-radius: 6px; background: var(--brn); color: #fff; font-size: 34px; }}
#slip .q {{ margin-top: 6px; font-family: 'PH'; font-size: 78px; line-height: 1.02; color: var(--dk); white-space: nowrap; }}
#slip .q b {{ font-weight: 400; color: var(--red); }}
#pol {{ position: absolute; width: 360px; padding: 16px 16px 0; background: #fff; transform: rotate(-4deg);
        box-shadow: 0 14px 30px rgba(0,0,0,0.45); }}
#pol img {{ display: block; width: 328px; height: 410px; object-fit: cover; }}
#pol .c {{ padding: 8px 0 12px; text-align: center; font-family: 'PH'; font-size: 52px; line-height: 1; color: var(--ink); }}
#pol .tape {{ left: 95px; top: -20px; transform: rotate(4deg); }}
#cb {{ position: absolute; left: 40px; width: 1000px; height: 500px; border-radius: 30px;
       background: linear-gradient(160deg, #9C6A38 0%, #7A4C22 100%); box-shadow: 0 16px 36px rgba(0,0,0,0.45); transform: rotate(1deg); }}
#clip {{ position: absolute; left: 370px; top: -14px; width: 260px; height: 56px; border-radius: 14px; background: linear-gradient(180deg, #E1E4EA, #9DA2AC);
         box-shadow: 0 4px 8px rgba(0,0,0,0.35); z-index: 2; }}
#pg {{ position: absolute; left: 22px; right: 22px; top: 26px; bottom: 20px; border-radius: 8px; padding: 34px 34px 0; }}
#hd {{ display: flex; justify-content: space-between; font-size: 36px; color: var(--ink); border-bottom: 4px solid var(--ink); padding-bottom: 4px; }}
.row {{ display: flex; align-items: baseline; gap: 20px; height: 84px; border-bottom: 3px dashed rgba(29,63,175,0.35); }}
.row .lb {{ flex: none; width: 230px; font-size: 36px; color: #5A5650; }}
.row .vl {{ font-family: 'PH'; font-size: 68px; line-height: 1.1; color: var(--ink); white-space: nowrap; }}
#stamp {{ position: absolute; left: 110px; top: 214px; width: 780px; height: 196px; transform: rotate(-6deg);
          border: 12px solid var(--red); border-radius: 18px; outline: 5px solid var(--red); outline-offset: -26px;
          display: flex; align-items: center; justify-content: center; font-family: 'BO'; font-size: 86px; line-height: 1; white-space: nowrap;
          color: var(--red); background: rgba(251,247,236,0.6); }}
#stamp span {{ filter: url(#grit); }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: var(--pp); color: var(--dk);
              font: 700 27px/1 'CR'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.3); }}
#brand .pl img {{ width: 44px; height: 44px; }}
#brand .wa {{ background: var(--ink); color: #fff; }}
</style></head><body>{bg}
  <svg width="0" height="0" style="position:absolute"><filter id="grit"><feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="2" seed="7"/>
    <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 1.7"/><feComposite in="SourceGraphic" operator="in"/></filter></svg>
  <div id="slip" class="paper" style="top:{L['slip']}px"><i class="tape"></i><span class="tag cr">Pesakit</span>
    <div class="q">&ldquo;Betis saya <b>sakit</b>&hellip;<br>bila saya buat ni je.&rdquo;</div></div>
  <div id="pol" style="left:{px}px; top:{py}px"><i class="tape"></i><img src="{pola}"><div class="c">Fisio: &hellip;</div></div>
  <div id="cb" style="top:{L['form']}px"><div id="clip"></div>
    <div id="pg" class="paper"><div id="hd" class="cr"><span>Borang Penilaian</span><span>No. 0815</span></div>
      <div class="row"><span class="lb cr">Aduan:</span><span class="vl">Sakit betis</span></div>
      <div class="row"><span class="lb cr">Bila:</span><span class="vl">Bila buat ni je</span></div>
      <div class="row"><span class="lb cr">Rawatan:</span><span class="vl">&nbsp;</span></div></div>
    <div id="stamp"><span>JANGAN BUAT!</span></div></div>
  {brand}
</body></html>"""


def main(footage, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(os.path.join(footage, MAIN[0] + ".mp4"), MAIN[1])
    mask = head_mask(fr, model)
    canvas = Image.new("RGB", (W, H)); canvas.paste(polish(fr), (0, L["oy"]))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    pf = grab(os.path.join(footage, POLA[0] + ".mp4"), POLA[1]).crop(POLA[2])
    pola = os.path.join(work, "pola.png"); polish(pf).save(pola)
    head = np.zeros((H, W), bool)
    s0, s1 = max(0, -L["oy"]), min(1920, H - L["oy"])
    head[s0 + L["oy"]:s1 + L["oy"]] = mask[s0:s1]
    ys, xs = np.nonzero(head)
    print("head box", xs.min(), xs.max(), ys.min(), ys.max())
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(page(L, os.path.abspath(assets), os.path.abspath(photo), os.path.abspath(pola), kind == "over"))
        png = os.path.join(work, f"cover_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js"), html, png, str(W), str(H)]
                       + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=94)
    alpha = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    print("wrote", out, "head px", int(head.sum()), "overlap px with head", int((alpha & head).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:7])

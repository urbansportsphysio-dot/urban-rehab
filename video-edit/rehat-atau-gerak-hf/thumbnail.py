"""TikTok covers for "Sakit pinggang: rehat baring je, atau kena bergerak?" (Amirul), in the video's "Papan Tanda Jalan"
(Malaysian road sign) look: sign green #00703C, sign blue #0B4EA2, red #D7262E, warning yellow #FFC72C, asphalt #2B2E33;
Fira Sans Condensed + Atkinson Hyperlegible.
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0023 at 6.90 s, the short pause after "...untuk rehat." and before "Tapi". It is one of the sharpest frames, with
eyes open, the mouth closed and both hands still: one holds the mic at his chin and the other is out of frame. Frames from
WA0024 had a waving hand that blurs under the sign. The frame is scaled 1.2x around his head (the head centre comes from the
mask). The head sits at the top and the junction sign goes on the scrubs below it.

Head mask: hair + face skin (selfie_multiclass.tflite), run on the scaled photo. The overlay is rendered again on a
transparent background and checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <WA0023.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 6.90
SCALE = 1.2
LAYOUTS = {
    # hy: where the head centre lands; tt: top of the junction sign; ch: top of the bottom chip; brand: top of the pills
    "34": dict(H=1440, hy=300, tt=640, ch=1330, brand=None),
    "916": dict(H=1920, hy=540, tt=880, ch=1560, brand=1740),
}
GRN, BLU, RED, YEL, ASP = "#00703C", "#0B4EA2", "#D7262E", "#FFC72C", "#2B2E33"
ICON = {
    "bed": '<rect x="10" y="56" width="80" height="12" rx="3" fill="#fff"/><path d="M12 48 L12 82 M88 62 L88 82" stroke="#fff" stroke-width="8" stroke-linecap="round"/>'
           '<circle cx="26" cy="44" r="9" fill="#fff"/><rect x="38" y="40" width="44" height="14" rx="6" fill="#fff"/>',
    "walk": '<circle cx="54" cy="14" r="10" fill="#fff"/><path d="M52 30 L46 58 L30 86 M46 58 L62 72 L66 90 M50 36 L34 50 L30 62 M50 36 L64 50 L76 54" '
            'fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
}


def icon(name, size):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100">{ICON[name]}</svg>'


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
    fnt = "".join(f"@font-face {{ font-family: '{fa}'; src: url('{assets}/fonts/{f}-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; }}"
                  for fa, f, w in (("FS", "fira-sans-condensed", 800), ("FS", "fira-sans-condensed", 900), ("AH", "atkinson-hyperlegible", 700)))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fnt}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else ASP}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(43,46,51,0) 0%, rgba(43,46,51,0) 45%, rgba(43,46,51,0.6) 100%); }}
.fs {{ font-family: 'FS'; font-weight: 900; }}
.ah {{ font-family: 'AH'; font-weight: 700; }}
#tt {{ position: absolute; left: 44px; top: {tt}px; width: 992px; border-radius: 26px; text-align: center; background: {GRN}; border: 6px solid {GRN};
       box-shadow: inset 0 0 0 7px #fff, 0 18px 36px rgba(0,0,0,0.5); padding: 26px 30px 24px; color: #fff; }}
#tt .a {{ font-size: 78px; line-height: 1; white-space: nowrap; }}
#tt .a b {{ color: {YEL}; }}
.dia {{ position: relative; display: inline-block; width: 74px; height: 74px; vertical-align: -10px; margin-right: 8px; }}
.dia:before {{ content: ""; position: absolute; left: 11px; top: 11px; width: 52px; height: 52px; transform: rotate(45deg); background: {YEL};
              border: 5px solid #111; border-radius: 6px; }}
.dia i {{ position: absolute; left: 0; right: 0; top: 14px; font-style: normal; font-size: 44px; line-height: 1; color: #111; }}
#tt .jn {{ position: relative; height: 270px; margin-top: 10px; }}
#tt .jn svg.y {{ position: absolute; left: 50%; margin-left: -110px; top: 0; }}
#tt .pl {{ position: absolute; top: 6px; width: 360px; display: flex; flex-direction: column; align-items: center; font-size: 60px; line-height: 0.98; }}
#tt .pl b {{ color: {YEL}; }}
#sq {{ position: absolute; left: 0; right: 0; top: {tt + 420}px; text-align: center; }}
#sq span {{ display: inline-block; padding: 16px 40px 10px; border-radius: 16px; background: {RED}; color: #fff; font-size: 84px; line-height: 1; white-space: nowrap;
            transform: rotate(-3deg); box-shadow: 0 0 0 6px #fff, 0 16px 30px rgba(0,0,0,0.45); }}
#ch {{ position: absolute; left: 0; right: 0; top: {L['ch']}px; text-align: center; }}
#ch span {{ display: inline-block; padding: 14px 28px 12px; border-radius: 14px; background: {YEL}; color: #111; font-size: 44px; line-height: 1;
            box-shadow: 0 12px 26px rgba(0,0,0,0.45); }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #fff; color: {GRN};
              font: 900 34px/1 'FS'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: {YEL}; color: #111; }}
</style></head><body>{bg}
  <div id="tt"><div class="a fs"><span class="dia"><i class="fs">!</i></span>SAKIT <b>PINGGANG?</b></div>
    <div class="jn"><svg class="y" width="220" height="200" viewBox="0 0 220 200">
        <path d="M110 190 L110 110 M110 110 L22 40 M110 110 L198 40" fill="none" stroke="#fff" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M2 66 L14 22 L58 26 M218 66 L206 22 L162 26" fill="none" stroke="#fff" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/></svg>
      <div class="pl fs" style="left: -10px;">{icon("bed", 110)}<span>REHAT<br><b>BARING JE?</b></span></div>
      <div class="pl fs" style="right: -10px;">{icon("walk", 110)}<span>KENA<br><b>BERGERAK?</b></span></div></div></div>
  <div id="sq"><span class="fs">MANA SATU BETUL?</span></div>
  <div id="ch"><span class="ah">Fisio jawab dalam 30 saat</span></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = polish(grab(src, T_PHOTO))
    hm = head_mask(fr, model); yy, xx = np.nonzero(hm)
    HEAD = ((xx.min() + xx.max()) / 2, (yy.min() + yy.max()) / 2)
    print("source head centre", HEAD)
    sw, sh = int(W * SCALE), int(1920 * SCALE)
    big = fr.resize((sw, sh), Image.LANCZOS)
    ox, oy = int(W / 2 - HEAD[0] * SCALE), int(L["hy"] - HEAD[1] * SCALE)
    canvas = Image.new("RGB", (W, H), (43, 46, 51)); canvas.paste(big, (ox, oy))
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

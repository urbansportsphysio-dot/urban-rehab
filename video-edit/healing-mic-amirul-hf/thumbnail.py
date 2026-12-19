"""TikTok covers for the Healing Mic stroke short (Amirul), in the video's own look: navy cards, Healing Mic blue/green,
yellow and red chips, Inter Display Black. Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: IMG_9815.MOV (4K HLG, portrait) at 202.90 s, scaled to 1080x1920 with lanczos, with the same light
contrast/saturation lift as the video proxy and no sharpening. Amirul has a calm closed-mouth smile between two sentences.
It is the stillest closed-mouth frame there and nearly as sharp as the talking frames after it (Laplacian variance over the face).

Head mask: hair + face skin (selfie_multiclass.tflite), run on the placed photo, plus a 30 px margin around it. The overlay
is rendered again on a transparent background and checked against that mask (overlap must be 0 px).

usage: python thumbnail.py <IMG_9815.MOV> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_PHOTO = 202.90
LAYOUTS = {
    # oy: vertical offset of the 1080x1920 photo; top: top of the badge row; cd: top of the card; brand: top of the brand pills
    "34": dict(H=1440, oy=-110, top=34, cd=818, brand=None),
    "916": dict(H=1920, oy=0, top=110, cd=930, brand=1560),
}
NAVY, BLUE, GREEN, YEL, RED, WH = "#0A1C36", "#104E8C", "#2E8B2C", "#FFD23F", "#D93030", "#FFFFFF"
TICK = '<svg width="{s}" height="{s}" viewBox="0 0 60 60"><path d="M8 32 L24 48 L52 12" fill="none" stroke="{c}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg>'
HEART = '<svg width="{s}" height="{s}" viewBox="0 0 24 22"><path d="M12 21s-9-5.6-9-12.2C3 5 5.6 2.6 8.6 2.6c1.6 0 2.8.8 3.4 1.9.6-1.1 1.8-1.9 3.4-1.9C18.4 2.6 21 5 21 8.8 21 15.4 12 21 12 21z" fill="{c}"/></svg>'
DOWN = '<svg width="{s}" height="{s}" viewBox="0 0 60 60"><path d="M30 6 V46 M14 32 L30 50 L46 32" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WCHAIR = ('<svg width="{s}" height="{s}" viewBox="0 0 60 60"><circle cx="27" cy="9" r="5.5" fill="{c}"/>'
          '<path d="M27 18 V34 H42 L48 50" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
          '<path d="M19 27 A15 15 0 1 0 39 46" fill="none" stroke="{c}" stroke-width="5.5" stroke-linecap="round"/></svg>')


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1",
                        "-vf", "scale=1080:1920:flags=lanczos,eq=contrast=1.06:saturation=1.06",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")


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
    fnt = " ".join(f"@font-face {{ font-family: '{fa}'; src: url('{assets}/fonts/{f}') format('opentype'); font-weight: {w}; }}"
                   for fa, f, w in (("IDB", "InterDisplay-Black.otf", 900), ("IDX", "InterDisplay-ExtraBold.otf", 800), ("IB", "Inter-Bold.otf", 700)))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fnt}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else NAVY}; }}
#ph {{ position: absolute; left: 0; top: {L['oy']}px; width: {W}px; height: 1920px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,28,54,0.55) 0%, rgba(10,28,54,0) 22%, rgba(10,28,54,0) 52%, rgba(10,28,54,0.55) 100%); }}
#top {{ position: absolute; left: 44px; right: 44px; top: {L['top']}px; display: flex; align-items: center; gap: 22px; }}
#top img {{ width: 128px; height: 128px; border-radius: 50%; box-shadow: 0 0 0 5px #fff, 0 10px 24px rgba(0,0,0,0.45); }}
#top .pt {{ display: flex; flex-direction: column; gap: 10px; }}
#top .ep {{ font: 800 30px/1 'IDX'; letter-spacing: 0.08em; color: #fff; text-shadow: 0 2px 8px rgba(0,0,0,0.7); }}
#top .pl {{ display: inline-flex; align-items: center; gap: 12px; padding: 14px 22px 12px; border-radius: 16px; background: {RED};
            font: 900 44px/1 'IDB'; color: #fff; white-space: nowrap; box-shadow: 0 10px 24px rgba(0,0,0,0.4); }}
#cd {{ position: absolute; left: 60px; width: 960px; top: {L['cd']}px; border-radius: 30px; background: rgba(10,28,54,0.93);
       box-shadow: 0 22px 48px rgba(0,0,0,0.5), inset 0 0 0 3px rgba(255,255,255,0.14); padding: 30px 34px 30px; text-align: center; }}
.row {{ display: flex; justify-content: center; align-items: center; gap: 20px; }}
.lb {{ font: 900 46px/1 'IDB'; letter-spacing: 0.04em; color: #fff; }}
.ch {{ display: inline-flex; align-items: center; gap: 14px; border-radius: 20px; font: 900 1px/1 'IDB'; color: #fff; white-space: nowrap; }}
.c1 {{ background: {RED}; font-size: 74px; padding: 14px 28px 10px; }}
.c2 {{ background: {GREEN}; font-size: 104px; padding: 16px 30px 12px; }}
.dn {{ margin: 10px 0 8px; }}
.sb {{ margin-top: 22px; font: 800 40px/1.15 'IDX'; color: {YEL}; }}
.nm {{ margin-top: 18px; font: 700 32px/1 'IB'; color: rgba(255,255,255,0.85); }}
.nm b {{ font-family: 'IDB'; font-weight: 900; color: #fff; letter-spacing: 0.04em; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #fff; color: {BLUE};
              font: 800 32px/1 'IDX'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: {GREEN}; color: #fff; }}
</style></head><body>{bg}
  <div id="top"><img src="{assets}/healing_mic.png"><div class="pt"><div class="ep">THE HEALING MIC PODCAST</div>
    <div><span class="pl">{HEART.format(s=40, c='#fff')}KISAH PALING MENYENTUH HATI</span></div></div></div>
  <div id="cd">
    <div class="row"><span class="lb">DULU</span><span class="ch c1">{WCHAIR.format(s=72, c='#fff')}WHEELCHAIR</span></div>
    <div class="row dn">{DOWN.format(s=64, c=YEL)}</div>
    <div class="row"><span class="ch c2">BOLEH JALAN {TICK.format(s=92, c='#fff')}</span></div>
    <div class="sb">Kena stroke 2 tahun · 2 bulan di Urban</div>
    <div class="nm">bersama <b>AMIRUL</b>, Sports Therapist</div>
  </div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T_PHOTO)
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

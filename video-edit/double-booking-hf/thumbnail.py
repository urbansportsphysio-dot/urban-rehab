"""TikTok covers for "POV: Bila frontdesk book 2 patient dalam 1 masa", in the video's "Sistem Tempahan" look
(booking app: indigo / ink / lavender, alert red, amber; Plus Jakarta Sans + DM Mono).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680)

Photo: WA0048 at 8.00 s (1080x1920 proxy). It is the sharpest frame of the smiling stretch (Laplacian 46 on the physio's
face). The physio is fully in frame, smiling, with one hand on each patient, so the story reads at a glance. All three
people look down, so the face landmarker finds nobody; the frame was picked from a sharpness contact sheet.

Head mask: hair + face skin (selfie_multiclass.tflite).
- physio: x 430-628, y 615-881
- seated patient: x 168-470, y 1043-1408
- The lying patient's head (side profile) is not segmented, so a fixed box x 650-840, y 1150-1330 is added.
The overlay is rendered again on a transparent background and checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <proxy WA0048.mp4> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T = 8.00
LYING = (650, 840, 1150, 1330)   # x0, x1, y0, y1 in the 1080x1920 frame
LAYOUTS = {
    # oy: photo offset; title: top of the title card; cal: (left, top) of the day card; stamp: top of the alarm stamp
    "34": dict(H=1440, oy=-250, title=36, cal=(712, 372), stamp=1206, brand=None),
    "916": dict(H=1920, oy=0, title=250, cal=(712, 630), stamp=1440, brand=1676),
}


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB").resize((W, 1920), Image.LANCZOS)


def polish(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2.0, percent=70, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.1)).enhance(1.05)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    head = np.isin(m, [1, 3])
    x0, x1, y0, y1 = LYING
    head[y0:y1, x0:x1] = True
    return head


WARN = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 3l10 18H2z" fill="{c}"/>'
        '<path d="M12 9v5" stroke="{k}" stroke-width="2.6" stroke-linecap="round"/><circle cx="12" cy="17.4" r="1.4" fill="{k}"/></svg>')


def page(L, assets, photo, overlay_only):
    H = L["H"]; cx, cy = L["cal"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">Tempah: 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'PJS'; src: url('{assets}/fonts/plus-jakarta-sans-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
@font-face {{ font-family: 'PJS'; src: url('{assets}/fonts/plus-jakarta-sans-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
@font-face {{ font-family: 'DMM'; src: url('{assets}/fonts/dm-mono-latin-500-normal.woff2') format('woff2'); font-weight: 500; }}
:root {{ --indigo: #4F46E5; --ink: #1E1B4B; --lav: #EEF0FF; --red: #FF4D4F; --amber: #FFB020; --bA: #9B1C31; --bB: #64748B; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#EEF0FF'}; font-family: 'PJS'; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 55%, rgba(30,27,75,0) 55%, rgba(30,27,75,0.28) 100%); }}
#tt {{ position: absolute; left: 40px; width: 1000px; border-radius: 30px; overflow: hidden; background: #fff;
       box-shadow: 0 18px 40px rgba(30,27,75,0.38); }}
#tt .hd {{ display: flex; align-items: center; gap: 16px; padding: 12px 22px; background: var(--indigo); color: #fff; font: 800 34px/1 'PJS'; }}
#tt .hd img {{ width: 54px; height: 54px; border-radius: 12px; background: #fff; padding: 3px; }}
#tt .hd .tm {{ margin-left: auto; font: 500 30px/1 'DMM'; opacity: 0.92; }}
#tt .bd {{ padding: 16px 30px 22px; font: 800 86px/1.04 'PJS'; color: var(--ink); white-space: nowrap; letter-spacing: -0.01em; }}
#tt .bd b {{ color: var(--indigo); }}
#tt .bd i {{ font-style: normal; color: var(--red); }}
#cd {{ position: absolute; width: 330px; height: 470px; border-radius: 26px; background: rgba(255,255,255,0.97); overflow: hidden;
       box-shadow: 0 14px 30px rgba(30,27,75,0.38); transform: rotate(3deg); }}
#cd .hd {{ padding: 12px 20px; background: var(--lav); font: 800 36px/1 'PJS'; color: var(--indigo); }}
#cd .row {{ position: absolute; left: 0; right: 0; height: 2px; background: #E3E5F5; }}
#cd .tm {{ position: absolute; left: 14px; font: 500 34px/1 'DMM'; color: #6B6E9E; }}
.ev {{ position: absolute; top: 96px; height: 228px; width: 108px; border-radius: 14px; padding: 10px; color: #fff; font: 800 40px/1 'PJS';
       box-shadow: 0 6px 14px rgba(0,0,0,0.2); }}
.ev small {{ display: block; margin-top: 6px; font-size: 30px; font-weight: 700; opacity: 0.92; }}
#eA {{ left: 86px; background: var(--bA); }}
#eB {{ left: 204px; background: var(--bB); }}
#eC {{ left: 92px; top: 214px; width: 222px; height: 100px; background: var(--amber); color: var(--ink); text-align: center; padding-top: 16px;
       transform: rotate(-6deg); font-size: 46px; }}
#bad {{ position: absolute; left: 14px; right: 14px; top: 352px; padding: 12px 0 14px; border-radius: 14px; background: var(--red); color: #fff;
        text-align: center; font: 800 36px/1 'PJS'; letter-spacing: 0.03em; display: flex; justify-content: center; align-items: center; gap: 10px; }}
#al {{ position: absolute; left: 60px; width: 960px; padding: 18px 0 24px; border-radius: 28px; text-align: center; color: #fff;
       background: linear-gradient(180deg, #FF5A5C, #D9262A); border: 6px solid #fff; transform: rotate(-2.5deg);
       box-shadow: 0 10px 0 #8F1416, 0 22px 44px rgba(0,0,0,0.42); }}
#al .s {{ font: 800 36px/1 'PJS'; letter-spacing: 0.16em; display: flex; justify-content: center; align-items: center; gap: 12px; opacity: 0.95; }}
#al .b {{ margin-top: 8px; font: 800 96px/0.95 'PJS'; letter-spacing: -0.01em; white-space: nowrap; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 12px; padding: 12px 26px; border-radius: 999px; background: #fff; color: var(--ink);
              font: 800 32px/1 'PJS'; box-shadow: 0 8px 20px rgba(30,27,75,0.3); }}
#brand .pl img {{ width: 44px; height: 44px; }}
#brand .wa {{ background: var(--indigo); color: #fff; }}
</style></head><body>{bg}
  <div id="tt" style="top:{L['title']}px"><div class="hd"><img src="{assets}/logo_urban.png">POV<span class="tm">ISNIN &middot; 10:00 PG</span></div>
    <div class="bd">Bila <b>frontdesk</b> book<br><i>2 patient</i> dalam 1 masa</div></div>
  <div id="cd" style="left:{cx}px; top:{cy}px"><div class="hd">Isnin</div>
    <div class="row" style="top: 86px;"></div><div class="row" style="top: 206px;"></div>
    <div class="tm" style="top: 98px;">10</div>
    <div class="ev" id="eA">A<small>Bahu</small></div><div class="ev" id="eB">B<small>Bahu</small></div>
    <div class="ev" id="eC">C ???</div>
    <div id="bad">{WARN.format(s=34, c='#fff', k='#FF4D4F')}BERTINDIH</div></div>
  <div id="al" style="top:{L['stamp']}px"><div class="s">{WARN.format(s=36, c='#fff', k='#D9262A')}AMARAN SISTEM</div>
    <div class="b">TRIPLE BOOKING?!</div></div>
  {brand}
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T)
    mask = head_mask(fr, model)
    canvas = Image.new("RGB", (W, H)); canvas.paste(polish(fr), (0, L["oy"]))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    head = np.zeros((H, W), bool)
    s0, s1 = max(0, -L["oy"]), min(1920, H - L["oy"])
    head[s0 + L["oy"]:s1 + L["oy"]] = mask[s0:s1]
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

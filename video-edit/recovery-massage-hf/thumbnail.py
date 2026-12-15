"""TikTok covers for "Baru lepas finish Hyrox? Sports massage untuk recovery", in the video's "Bateri Otot" look
(charcoal #0F1217, charge green #3DDC84, low red #FF3B5C; Unbounded + Sora).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, plus brand pills)

Photo: WA0039 at 8.50 s, the physio smiling at the camera with the medicine ball under his arm (sharp, eyes open,
mouth closed; face landmarker smile 0.50, blink 0.25).

Head mask: hair + face skin (selfie_multiclass.tflite). The overlay is rendered again on a transparent background and
checked against the mask (overlap must be 0 px).

usage: python thumbnail.py <footage_dir> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
MAIN = ("WA0039", 8.50)
LAYOUTS = {
    # oy: photo offset; title: top of the title card; bat: top of the battery card
    "34": dict(H=1440, oy=-170, title=34, bat=1000, brand=None),
    "916": dict(H=1920, oy=10, title=240, bat=1150, brand=1676),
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
    return np.isin(m, [1, 3])


BOLT = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M13.5 2L4 14h7l-1.5 8L20 10h-7z" fill="{c}"/></svg>'
WARN = ('<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2.5l10.5 19h-21z" fill="{c}"/><path d="M12 9v6" stroke="{k}" '
        'stroke-width="2.6" stroke-linecap="round"/><circle cx="12" cy="18.2" r="1.4" fill="{k}"/></svg>')


def bat(pct, color, inner=""):
    ticks = "".join(f'<i style="left:{round(300 * j / 5)}px"></i>' for j in range(1, 5))
    return (f'<div class="bat"><div class="cap"></div><div class="fill" style="width:calc({pct}% - 12px);background:{color}"></div>'
            f'<div class="tk">{ticks}</div><div class="in">{inner}</div></div>')


def page(L, assets, photo, overlay_only):
    H = L["H"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'UB'; src: url('{assets}/fonts/unbounded-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
@font-face {{ font-family: 'UB'; src: url('{assets}/fonts/unbounded-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
@font-face {{ font-family: 'SO'; src: url('{assets}/fonts/sora-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
@font-face {{ font-family: 'SO'; src: url('{assets}/fonts/sora-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
:root {{ --ch: #0F1217; --gn: #3DDC84; --rd: #FF3B5C; --am: #FFB547; --wt: #F4F6F8; --gr: #9AA3AF; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0F1217'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 40%, rgba(15,18,23,0) 50%, rgba(15,18,23,0.45) 100%); }}
.card {{ background: rgba(15,18,23,0.92); border: 3px solid rgba(244,246,248,0.14); box-shadow: 0 16px 36px rgba(0,0,0,0.5); }}
#tt {{ position: absolute; left: 40px; padding: 18px 34px 24px; border-radius: 34px; }}
#tt .a {{ font: 800 50px/1.1 'SO'; color: var(--gn); }}
#tt .b {{ font: 900 132px/1 'UB'; color: #fff; white-space: nowrap; letter-spacing: -0.01em; }}
#bc {{ position: absolute; left: 40px; width: 1000px; border-radius: 36px; padding: 26px 34px 30px; }}
#bc .h {{ display: flex; align-items: center; gap: 12px; font: 800 36px/1 'SO'; color: var(--gr); letter-spacing: 0.06em; }}
#bc .rw {{ margin-top: 22px; display: flex; align-items: center; justify-content: space-between; }}
.st {{ display: flex; flex-direction: column; align-items: center; gap: 12px; }}
.st .l {{ font: 800 34px/1 'SO'; letter-spacing: 0.04em; }}
.bat {{ position: relative; width: 300px; height: 120px; border: 8px solid var(--wt); border-radius: 22px; }}
.bat .cap {{ position: absolute; right: -24px; top: 50%; width: 14px; height: 44px; margin-top: -22px; border-radius: 0 8px 8px 0; background: var(--wt); }}
.bat .fill {{ position: absolute; left: 6px; top: 6px; bottom: 6px; border-radius: 12px; }}
.bat .tk i {{ position: absolute; top: 6px; bottom: 6px; width: 5px; background: rgba(15,18,23,0.5); }}
.bat .in {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; gap: 4px; font: 900 48px/1 'UB'; }}
#ar {{ margin-top: -46px; }}
#bc .ft {{ margin-top: 24px; text-align: center; font: 900 58px/1.05 'UB'; color: #fff; }}
#bc .ft b {{ color: var(--gn); font-weight: 900; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 22px; border-radius: 999px; background: var(--wt); color: var(--ch);
              font: 800 27px/1 'SO'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 44px; height: 44px; }}
#brand .wa {{ background: var(--gn); }}
</style></head><body>{bg}
  <div id="tt" class="card" style="top:{L['title']}px"><div class="a">Baru lepas finish&hellip;</div><div class="b">HYROX?</div></div>
  <div id="bc" class="card" style="top:{L['bat']}px"><div class="h">{BOLT.format(s=36, c='#9AA3AF')}BATERI OTOT</div>
    <div class="rw"><div class="st">{bat(12, '#FF3B5C', '<span style="color:#fff">12%</span>')}<div class="l" style="color:#FF3B5C">{WARN.format(s=30, c='#FF3B5C', k='#0F1217')} KETAT &amp; SORE</div></div>
      <div id="ar"><svg width="96" height="60" viewBox="0 0 96 60"><path d="M6 30h74M58 8l24 22-24 22" fill="none" stroke="#3DDC84" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
      <div class="st">{bat(100, '#3DDC84', BOLT.format(s=46, c='#0F1217') + '<span style="color:#0F1217">100%</span>')}<div class="l" style="color:#3DDC84">RECOVERED!</div></div></div>
    <div class="ft">Cas semula dengan<br><b>sports massage</b></div></div>
  {brand}
</body></html>"""


def main(footage, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(os.path.join(footage, MAIN[0] + ".mp4"), MAIN[1])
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

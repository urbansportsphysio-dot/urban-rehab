"""TikTok covers for "Kenapa betis selalu sakit / cramp bila berlari?", in the video's "Jam Larian" look
(running-watch UI: watch black / volt / race orange, Chakra Petch + Lexend).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680)

Main photo: WA0012 at 8.87 s. The physio is smiling, frontal and sharp (face_landmarker: smile 0.63, blink 0.09,
yaw 0.06, Laplacian 111), with an empty wall on his left for the cards.

Watch cards (each the sharpest frame of its window):
- WA0008 6.0 s, runner bent over holding his calf: "CRAMP!" (crop on the hand + calf)
- WA0009 1.9 s, heels up on both feet: "Latihan 1/2"
- WA0010 5.0 s, single-leg heel raise: "Latihan 2/2"

The head mask (hair + face skin, selfie_multiclass.tflite) comes from the main photo. The overlay is rendered again on a
transparent background and checked against it (overlap must be 0 px).

usage: python thumbnail.py <footage_dir> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
MAIN = ("WA0012", 8.87)
CARDS = [("WA0008", 6.0, (200, 860, 1000, 1460), "c-or", "&#9888; Cramp!", "Bila berlari"),
         ("WA0009", 1.9, (140, 1060, 940, 1660), "", "Latihan 1/2", "Calf raise &middot; 2 kaki"),
         ("WA0010", 5.0, (300, 1040, 1020, 1580), "", "Latihan 2/2", "Calf raise &middot; 1 kaki")]
LAYOUTS = {
    # oy: photo offset; strip / title / cards: tops; brand: top of the brand row (9:16 only)
    "34": dict(H=1440, oy=-120, strip=40, title=150, cards=484, gap=20, ch=300, brand=None),
    "916": dict(H=1920, oy=0, strip=240, title=346, cards=690, gap=18, ch=276, brand=1590),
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


HEART = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.6 1.2 5.3 3 1.7-1.8 3.2-3 5.3-3 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z" fill="{c}"/></svg>'
WARN = '<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2.5l10.5 19h-21z" fill="{c}"/><path d="M12 9v6" stroke="{k}" stroke-width="2.6" stroke-linecap="round"/><circle cx="12" cy="18.2" r="1.4" fill="{k}"/></svg>'


def page(L, assets, photo, cards, overlay_only):
    H = L["H"]
    ch = L["ch"]
    cb = "".join(f'''<div class="cd {cls}" style="top:{L['cards'] + i * (ch + L['gap'])}px; height:{ch}px"><img src="{p}"><div class="lb"><b class="cp">{a}</b><span>{b}</span></div>
      {'<div class="rg"><svg width="92" height="92" viewBox="0 0 92 92"><circle cx="46" cy="46" r="36" fill="none" stroke="rgba(245,247,250,0.2)" stroke-width="10"/><circle cx="46" cy="46" r="36" fill="none" stroke="#C6FF00" stroke-width="10" stroke-linecap="round" stroke-dasharray="226" stroke-dashoffset="0" transform="rotate(-90 46 46)"/></svg><i class="cp">' + str(i) + '</i></div>' if i else ''}</div>'''
                 for i, (p, cls, a, b) in enumerate(cards))
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="shade"></div>'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'CP'; src: url('{assets}/fonts/chakra-petch-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
@font-face {{ font-family: 'LX'; src: url('{assets}/fonts/lexend-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
@font-face {{ font-family: 'LX'; src: url('{assets}/fonts/lexend-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
:root {{ --bk: #0B0E14; --volt: #C6FF00; --or: #FF5B14; --wt: #F5F7FA; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0B0E14'}; font-family: 'LX'; }}
.cp {{ font-family: 'CP'; font-weight: 700; letter-spacing: 0.06em; text-transform: uppercase; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#shade {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(11,14,20,0.55) 0%, rgba(11,14,20,0.1) 34%, rgba(11,14,20,0) 60%, rgba(11,14,20,0.35) 100%); }}
#strip {{ position: absolute; left: 40px; width: 1000px; height: 92px; border-radius: 26px; display: flex; align-items: center; gap: 16px; padding: 0 18px;
          background: linear-gradient(90deg, #FF5B14, #E8290B); box-shadow: 0 12px 26px rgba(0,0,0,0.45); color: #fff; }}
#strip img {{ width: 62px; height: 62px; border-radius: 16px; background: #fff; padding: 4px; }}
#strip .t {{ font: 800 46px/1 'LX'; display: flex; align-items: center; gap: 12px; }}
#strip .hr {{ margin-left: auto; display: flex; align-items: center; gap: 8px; font: 700 50px/1 'CP'; }}
#tt {{ position: absolute; left: 48px; width: 1000px; }}
#tt .a {{ font: 800 92px/1.02 'LX'; color: #fff; text-shadow: 0 5px 0 rgba(0,0,0,0.45), 0 8px 24px rgba(0,0,0,0.55); white-space: nowrap; }}
#tt .b {{ margin-top: 12px; display: flex; gap: 18px; }}
.chip {{ display: inline-block; padding: 6px 26px 12px; border-radius: 20px; font: 800 86px/1 'LX'; box-shadow: 0 9px 0 rgba(0,0,0,0.35), 0 14px 28px rgba(0,0,0,0.4); }}
#tt .c {{ margin-top: 12px; font: 800 72px/1.02 'LX'; color: #fff; text-shadow: 0 5px 0 rgba(0,0,0,0.45), 0 8px 24px rgba(0,0,0,0.55); white-space: nowrap; }}
#k1 {{ background: var(--or); color: #fff; transform: rotate(-3deg); }}
#k2 {{ background: var(--volt); color: var(--bk); transform: rotate(2deg); }}
.cd {{ position: absolute; left: 650px; width: 392px; height: 300px; border-radius: 26px; overflow: hidden; border: 4px solid var(--volt);
       background: var(--bk); box-shadow: 0 14px 30px rgba(0,0,0,0.5); }}
.cd.c-or {{ border-color: var(--or); }}
.cd img {{ width: 100%; height: 100%; object-fit: cover; }}
.cd .lb {{ position: absolute; left: 0; right: 0; bottom: 0; padding: 30px 16px 12px; background: linear-gradient(180deg, rgba(11,14,20,0), rgba(11,14,20,0.92) 45%); }}
.cd .lb b {{ display: block; font-size: 34px; color: var(--volt); }}
.cd.c-or .lb b {{ color: #FF7A3D; }}
.cd .lb span {{ display: block; margin-top: 2px; font: 700 30px/1.1 'LX'; color: #fff; white-space: nowrap; }}
.rg {{ position: absolute; right: 12px; top: 12px; width: 92px; height: 92px; border-radius: 50%; background: rgba(11,14,20,0.82); }}
.rg svg {{ position: absolute; inset: 0; }}
.rg i {{ position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; font-style: normal; font-size: 40px; color: #fff; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 16px; }}
#brand .pl {{ display: flex; align-items: center; gap: 12px; padding: 12px 24px; border-radius: 999px; background: #fff; color: var(--bk);
              font: 800 32px/1 'LX'; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 44px; height: 44px; }}
#brand .wa {{ background: var(--volt); }}
</style></head><body>{bg}
  <div id="strip" style="top:{L['strip']}px"><img src="{assets}/logo_urban.png"><span class="t">{WARN.format(s=48, c='#fff', k='#E8290B')}CRAMP! BETIS</span>
    <span class="hr">{HEART.format(s=44, c='#fff')}178</span></div>
  <div id="tt" style="top:{L['title']}px"><div class="a">Betis selalu</div>
    <div class="b"><span class="chip" id="k1">SAKIT</span><span class="chip" id="k2">CRAMP?</span></div>
    <div class="c">bila berlari?</div></div>
  {cb}
  {brand}
</body></html>"""


def main(foot, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    clip = lambda k: os.path.join(foot, f"{k}.mp4")
    fr = grab(clip(MAIN[0]), MAIN[1])
    mask = head_mask(fr, model)
    canvas = Image.new("RGB", (W, H)); canvas.paste(polish(fr), (0, L["oy"]))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    cards = []
    for k, t, box, cls, a, b in CARDS:
        p = os.path.join(work, f"card_{k}_{t}.png")
        polish(grab(clip(k), t).crop(box).resize((392 * 2, 300 * 2), Image.LANCZOS)).save(p)
        cards.append((os.path.abspath(p), cls, a, b))
    head = np.zeros((H, W), bool)
    s0, s1 = max(0, -L["oy"]), min(1920, H - L["oy"])
    head[s0 + L["oy"]:s1 + L["oy"]] = mask[s0:s1]
    ys, xs = np.where(head)
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(page(L, os.path.abspath(assets), os.path.abspath(photo), cards, kind == "over"))
        png = os.path.join(work, f"cover_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js"), html, png, str(W), str(H)]
                       + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=94)
    alpha = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    print("wrote", out, "head box", xs.min(), ys.min(), xs.max(), ys.max(), "overlap px with head", int((alpha & head).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:7])

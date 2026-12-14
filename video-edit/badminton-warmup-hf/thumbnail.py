"""TikTok covers for "4 warm up sebelum main badminton", in the video's "Papan Skor Badminton" look (TV score bug,
court green / board black / band yellow, Big Shoulders Display + Manrope, the same shuttlecock).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680)
Photos (raw 720x1280 clips, upscaled with lanczos):
- Main: WA0034 at 2.87 s, move 4 with both arms overhead and the band taut, symmetric and centred. Of the overhead
  frames it is the clearest pose. The talk clips have no frame with a closed-mouth smile (he talks throughout), so the
  action frame is used.
- Tiles, one per move:
  - WA0030 3.4 s (diagonal)
  - WA0031 3.8 s (pull-apart)
  - WA0032 2.5 s (wrist twist)
  - WA0034 8.23 s (overhead)
The head mask (hair + face skin, selfie_multiclass.tflite) comes from the main photo. The overlay is rendered again on a
transparent background and checked against it (overlap must be 0 px).
usage: python thumbnail.py <raw_clip_dir> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
MAIN = ("WA0034", 2.87)
TILES = [("WA0030", 3.4, "Tarik<br>serong"), ("WA0031", 3.8, "Tarik<br>ke sisi"), ("WA0032", 2.5, "Pusing<br>pergelangan"), ("WA0034", 8.23, "Angkat atas<br>kepala")]
TILE_CROP = (90, 220, 990, 1420)   # 3:4 crop of the 1080x1920 frame
LAYOUTS = {
    "34": dict(H=1440, oy=-110, logo=(40, 40), board=744, tiles=1040, brand=None),
    "916": dict(H=1920, oy=0, logo=(56, 248), board=850, tiles=1150, brand=1500),
}


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB").resize((W, 1920), Image.LANCZOS)


def polish(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2.0, percent=80, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.08)).enhance(1.05)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def shuttle(w, rot=0):
    h = round(w * 0.6)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 100 60" style="transform: rotate({rot}deg); overflow: visible;">'
            '<path d="M70 19 L8 3 Q3 30 8 57 L70 41 Z" fill="#FFFFFF" stroke="#C9D2DA" stroke-width="1.5"/>'
            '<path d="M70 24 L10 12 M70 30 L6 30 M70 36 L10 48 M30 9 Q26 30 30 51 M48 14 Q45 30 48 46" stroke="#C9D2DA" stroke-width="1.6" fill="none"/>'
            '<rect x="64" y="18" width="8" height="24" rx="2" fill="#FFD60A"/>'
            '<circle cx="80" cy="30" r="13" fill="#F4F1EA" stroke="#C9D2DA" stroke-width="1.5"/></svg>')


def page(L, assets, photo, tiles, overlay_only):
    H = L["H"]; lx, ly = L["logo"]; by, ty = L["board"], L["tiles"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px">Urban Sports &amp; Rehab Centre &middot; Taman Mount Austin, JB<br>'
             f'<b>WhatsApp 017-800 8083</b></div>') if L["brand"] else ""
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="fade" style="top:{by - 40}px"></div>'
    tl = "".join(f'<div class="tl"><img src="{p}"><b class="n">{i + 1}<small>/4</small></b><span>{nm}</span></div>'
                 for i, (p, nm) in enumerate(tiles))
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'BigS'; src: url('{assets}/fonts/big-shoulders-display-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
@font-face {{ font-family: 'BigS'; src: url('{assets}/fonts/big-shoulders-display-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
@font-face {{ font-family: 'Man'; src: url('{assets}/fonts/manrope-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
:root {{ --court: #0B7A4B; --board: #0D1117; --yellow: #FFD60A; --line: #F4F7F5; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0D1117'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#fade {{ position: absolute; left: 0; right: 0; bottom: 0; background: linear-gradient(180deg, rgba(13,17,23,0) 0%, rgba(13,17,23,0.75) 22%, rgba(13,17,23,0.95) 45%); }}
.logo {{ position: absolute; width: 108px; height: 108px; border-radius: 24px; background: #fff; border: 4px solid var(--yellow);
         display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 22px rgba(0,0,0,0.45); }}
.logo img {{ width: 90px; height: 90px; }}
#bd {{ position: absolute; left: 44px; width: 992px; height: 196px; border-radius: 22px; overflow: hidden; border: 4px solid var(--line);
       background: linear-gradient(180deg, #1A212B 0%, #0D1117 55%); box-shadow: 0 16px 36px rgba(0,0,0,0.55); }}
#bd .lb {{ position: absolute; left: 0; top: 0; bottom: 0; width: 220px; display: flex; align-items: center; justify-content: center;
          background: linear-gradient(180deg, #11A063, #0B7A4B 60%, #0A6A41); }}
#bd .lb::after {{ content: ''; position: absolute; inset: 12px; border: 4px solid rgba(244,247,245,0.55); border-radius: 8px; }}
#bd .dg {{ font: 900 190px/0.8 'BigS'; color: var(--yellow); text-shadow: 0 6px 0 rgba(0,0,0,0.35); margin-top: 14px; }}
#bd .rb {{ position: absolute; left: 252px; right: 20px; top: 0; bottom: 0; display: flex; flex-direction: column; justify-content: center; }}
#bd .t1 {{ font: 900 112px/0.88 'BigS'; color: var(--line); text-transform: uppercase; white-space: nowrap; }}
#bd .t2 {{ margin-top: 10px; font: 800 40px/1 'Man'; color: var(--yellow); white-space: nowrap; display: flex; align-items: center; gap: 14px; }}
#pill {{ position: absolute; right: 52px; padding: 6px 22px 8px; border-radius: 14px; background: var(--yellow); color: var(--board);
         font: 900 44px/1 'BigS'; text-transform: uppercase; transform: rotate(-3deg); box-shadow: 0 8px 0 #B58F00, 0 14px 26px rgba(0,0,0,0.45); }}
#row {{ position: absolute; left: 44px; width: 992px; display: flex; gap: 16px; }}
.tl {{ position: relative; width: 236px; height: 316px; border-radius: 18px; overflow: hidden; border: 3px solid rgba(244,247,245,0.9);
       box-shadow: 0 10px 24px rgba(0,0,0,0.5); }}
.tl img {{ width: 100%; height: 100%; object-fit: cover; }}
.tl .n {{ position: absolute; left: 10px; top: 10px; padding: 2px 12px 0; border-radius: 10px; background: var(--court); border: 2px solid var(--line);
          font: 900 44px/1 'BigS'; color: var(--yellow); }}
.tl .n small {{ font-size: 24px; color: var(--line); }}
.tl span {{ position: absolute; left: 0; right: 0; bottom: 0; padding: 26px 8px 10px; text-align: center;
            background: linear-gradient(180deg, rgba(13,17,23,0), rgba(13,17,23,0.92) 40%); font: 800 34px/0.95 'BigS'; color: var(--line);
            text-transform: uppercase; white-space: nowrap; }}
#brand {{ position: absolute; left: 44px; width: 992px; text-align: center; font: 800 32px/1.3 'Man'; color: var(--line); }}
#brand b {{ color: var(--yellow); }}
</style></head><body>{bg}
  <div class="logo" style="left:{lx}px; top:{ly}px"><img src="{assets}/logo_urban.png"></div>
  <div id="bd" style="top:{by}px"><div class="lb"><span class="dg">4</span></div>
    <div class="rb"><div class="t1">Warm up</div><div class="t2">{shuttle(64, -20)}sebelum main badminton</div></div></div>
  <div id="pill" style="top:{by + 176}px">Guna resistance band je!</div>
  <div id="row" style="top:{ty}px">{tl}</div>
  {brand}
</body></html>"""


def main(raw, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    clip = lambda k: os.path.join(raw, f"VID-20261214-{k}.mp4")
    fr = grab(clip(MAIN[0]), MAIN[1])
    mask = head_mask(fr, model)
    canvas = Image.new("RGB", (W, H)); canvas.paste(polish(fr), (0, L["oy"]))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    tiles = []
    for k, t, nm in TILES:
        p = os.path.join(work, f"tile_{k}_{t}.png")
        polish(grab(clip(k), t).crop(TILE_CROP).resize((300, 400), Image.LANCZOS)).save(p)
        tiles.append((os.path.abspath(p), nm))
    head = np.zeros((H, W), bool)
    s0, s1 = max(0, -L["oy"]), min(1920, H - L["oy"])
    head[s0 + L["oy"]:s1 + L["oy"]] = mask[s0:s1]
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(page(L, os.path.abspath(assets), os.path.abspath(photo), tiles, kind == "over"))
        png = os.path.join(work, f"cover_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js"), html, png, str(W), str(H)]
                       + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=94)
    alpha = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    print("wrote", out, "head px", int(head.sum()), "overlap px with head", int((alpha & head).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:7])

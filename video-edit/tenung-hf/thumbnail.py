"""TikTok covers for "POV: Bila patient tengah tunggu tapi suka tenung orang", in the video's "Dokumentari Hidupan Liar"
look (binocular view, rangefinder HUD, field-guide card; jungle / khaki / paper / orange / red; DM Serif Display, IBM
Plex Mono, Kalam).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680)
Photos (raw 720x1280 60fps clip, upscaled to 1080x1920 with lanczos), chosen with MediaPipe face-landmarker
(sharpness = Laplacian variance of the face crop, plus blendshapes):
- main: the patient at 8.85 s (shot E, closest stare): the sharpest face frame of the shot, eyes open (blink 0.11),
  frontal (yaw 0.01)
- inset: the physio at 10.00 s (the forced smile): the sharpest smiling frame, smile 0.76, blink 0.19, yaw 0.07
The head mask (hair + face skin) comes from selfie_multiclass.tflite on the main photo. The overlay is rendered again
on a transparent background and checked against that mask (overlap must be 0 px).
usage: python thumbnail.py WA0021_raw.mp4 <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
T_MAIN, T_PHYSIO = 8.85, 10.00
PHYSIO_CROP = (246, 394, 696, 844)  # square around the physio's head box (357, 464, 586, 774) at 10.00 s
LAYOUTS = {
    # oy = where the 1920-tall frame sits; ring = binocular circle (cx, cy, r) in cover pixels
    "34": dict(H=1440, oy=-270, logo=(44, 40), hud=(540, 40), ring=(620, 630, 440), note=(40, 600), card=1020),
    "916": dict(H=1920, oy=0, logo=(56, 248), hud=(540, 252), ring=(620, 900, 440), note=(40, 870), card=1336),
}


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")


def polish(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2.0, percent=80, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.06)).enhance(1.05)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])  # hair, face skin


def page(L, assets, photo, inset, overlay_only):
    H = L["H"]; lx, ly = L["logo"]; hx, hy = L["hud"]; cx, cy, r = L["ring"]; nx, ny = L["note"]; cy0 = L["card"]
    ticks = "".join(f'<line x1="{cx}" y1="{cy - r - 34}" x2="{cx}" y2="{cy - r - 8}" transform="rotate({a} {cx} {cy})"/>'
                    for a in range(0, 360, 30))
    bins = "".join(f'<i class="{"on" if k < 10 else ""}"></i>' for k in range(10))
    bg = "" if overlay_only else f'<img id="ph" src="{photo}">'
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'DMS'; src: url('{assets}/fonts/dm-serif-display-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'DMS'; src: url('{assets}/fonts/dm-serif-display-latin-400-italic.woff2') format('woff2'); font-style: italic; }}
@font-face {{ font-family: 'Plex'; src: url('{assets}/fonts/ibm-plex-mono-latin-500-normal.woff2') format('woff2'); font-weight: 500; }}
@font-face {{ font-family: 'Plex'; src: url('{assets}/fonts/ibm-plex-mono-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
@font-face {{ font-family: 'Kalam'; src: url('{assets}/fonts/kalam-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
:root {{ --jungle: #0E2418; --moss: #2F5D3A; --khaki: #D8C79E; --paper: #F4ECD6; --orange: #F07F2B; --rust: #B4530F; --red: #E5383B; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0E2418'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
svg.fx {{ position: absolute; left: 0; top: 0; }}
.logo {{ position: absolute; width: 104px; height: 104px; border-radius: 22px; background: #fff; border: 4px solid var(--khaki);
         display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 22px rgba(0,0,0,0.45); }}
.logo img {{ width: 86px; height: 86px; }}
.hud {{ position: absolute; width: 496px; padding: 14px 0 16px; text-align: center; background: rgba(14,36,24,0.92);
        border: 3px solid rgba(216,199,158,.7); border-radius: 20px; box-shadow: 0 10px 26px rgba(0,0,0,.45); }}
.warn {{ display: inline-block; padding: 4px 20px; border-radius: 12px; background: var(--red); color: #fff;
         font: 700 34px 'Plex'; letter-spacing: .04em; }}
.dist {{ margin-top: 6px; font: 700 52px 'Plex'; color: var(--paper); letter-spacing: .02em; }}
.dist b {{ font-size: 76px; color: var(--red); }}
.bar {{ display: flex; gap: 6px; justify-content: center; margin-top: 4px; }}
.bar i {{ width: 36px; height: 14px; border-radius: 4px; background: rgba(216,199,158,.25); }}
.bar i.on {{ background: var(--red); }}
.note {{ position: absolute; width: 300px; padding: 14px 18px 18px; background: var(--paper); border-radius: 6px; transform: rotate(-5deg);
         font: 700 50px/1.0 'Kalam'; color: var(--jungle); box-shadow: 0 12px 24px rgba(0,0,0,.45); text-align: center; }}
.note::before {{ content: ''; position: absolute; left: 105px; top: -16px; width: 90px; height: 30px; background: rgba(240,127,43,.85);
                 transform: rotate(4deg); }}
.card {{ position: absolute; left: 40px; width: 1000px; height: 360px; background: rgba(14,36,24,0.96); border: 3px solid var(--khaki);
         border-radius: 26px; box-shadow: 0 16px 36px rgba(0,0,0,.5); }}
.card .txt {{ position: absolute; left: 40px; top: 30px; width: 640px; }}
.tag {{ display: inline-block; padding: 4px 18px; border-radius: 10px; background: var(--orange); color: var(--jungle);
        font: 700 34px 'Plex'; letter-spacing: .12em; }}
.l1 {{ margin-top: 12px; font: 58px/1.02 'DMS'; color: var(--paper); white-space: nowrap; }}
.l2 {{ font: 58px/1.0 'DMS'; color: var(--paper); white-space: nowrap; }}
.l2 i {{ font-size: 118px; color: var(--orange); line-height: 0.9; }}
.ins {{ position: absolute; right: 34px; top: 34px; width: 268px; height: 268px; border-radius: 50%; overflow: hidden;
        border: 6px solid var(--orange); box-shadow: 0 0 0 4px var(--jungle); }}
.ins img {{ width: 100%; height: 100%; }}
.lab {{ position: absolute; right: 64px; top: 282px; padding: 2px 16px 6px; background: var(--paper); border-radius: 6px; transform: rotate(3deg);
        font: 700 40px 'Kalam'; color: var(--jungle); box-shadow: 0 8px 18px rgba(0,0,0,.45); }}
</style></head><body>{bg}
  <svg class="fx" width="{W}" height="{H}">
    <defs><mask id="m"><rect width="{W}" height="{H}" fill="#fff"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="#000"/></mask></defs>
    <rect width="{W}" height="{H}" fill="rgba(5,14,9,0.78)" mask="url(#m)"/>
    <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#D8C79E" stroke-width="5" stroke-opacity=".85"/>
    <g stroke="#F07F2B" stroke-width="6" stroke-linecap="round">{ticks}</g>
  </svg>
  <div class="logo" style="left:{lx}px; top:{ly}px"><img src="{assets}/logo_urban.png"></div>
  <div class="hud" style="left:{hx}px; top:{hy}px"><span class="warn">&#9888; TERLALU DEKAT!</span>
    <div class="dist">JARAK <b>0.3</b> m</div><div class="bar">{bins}</div></div>
  <div class="note" style="left:{nx}px; top:{ny}px">Tak berkelip langsung!</div>
  <div class="card" style="top:{cy0}px">
    <div class="txt"><span class="tag">POV</span>
      <div class="l1">Bila patient tunggu,</div>
      <div class="l2">tapi suka <i>tenung</i></div>
      <div class="l2">orang...</div></div>
    <div class="ins"><img src="{inset}"></div>
    <div class="lab">Mangsa: Fisio</div>
  </div>
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T_MAIN).resize((W, 1920), Image.LANCZOS)
    mask = head_mask(fr, model)
    fr = polish(fr)
    canvas = Image.new("RGB", (W, H)); canvas.paste(fr, (0, L["oy"]))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    ph = polish(grab(src, T_PHYSIO).resize((W, 1920), Image.LANCZOS).crop(PHYSIO_CROP).resize((300, 300), Image.LANCZOS))
    inset = os.path.join(work, "inset_physio.png"); ph.save(inset)
    head = np.zeros((H, W), bool)
    s0, s1 = max(0, -L["oy"]), min(1920, H - L["oy"])
    head[s0 + L["oy"]:s1 + L["oy"]] = mask[s0:s1]
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(page(L, os.path.abspath(assets), os.path.abspath(photo), os.path.abspath(inset), kind == "over"))
        png = os.path.join(work, f"cover_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js"), html, png, str(W), str(H)]
                       + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=94)
    alpha = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    print("wrote", out, "head px", int(head.sum()), "overlap px with head", int((alpha & head).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:7])

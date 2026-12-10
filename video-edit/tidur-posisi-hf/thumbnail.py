"""TikTok covers for "3 posisi tidur", in the video's night-mode sleep-app look (indigo glass, moonlight yellow, Fraunces
italic + Nunito): 1080x1440 (3:4, the clinic's usual cover) and 1080x1920 (9:16; key text inside the centre 3:4 band).
Photo: WA0012 @ 0.4 s (original 720x1280 clip): standing straight, mouth closed, eyes on camera, mic down on the chest,
clinic logo on the scrubs. A MediaPipe FaceLandmarker scan of all six clips found no smiling frame (he talks in every take),
so the client was asked for a smiling photo. Earlier pick: WA0013 @ 2.733 (face 323,495), finger pointing up.
The page is rendered as HTML with Playwright (shot.js), so the SVG icons and fonts match the video. The overlay is rendered
again on a transparent background and checked against the MediaPipe head mask of the photo (overlap must be 0 px).
usage: python thumbnail.py VID-20261210-WA0012.mp4 selfie_multiclass.tflite <assets_dir> <work_dir> out.jpg [34|916] [t fx fy]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402

W, T, SCALE = 1080, 0.4, 1.7
FACE_SRC = (348, 493)                 # face centre in the source frame (landmark box 290-407 x 416-571)
LAYOUTS = {
    "34": dict(H=1440, face=(540, 930), fade=(300, 600), tag=78, ttl=160, sub=318, card=1190, logo=None, foot=None),
    "916": dict(H=1920, face=(540, 1080), fade=(470, 790), tag=290, ttl=372, sub=530, card=1395, logo=88, foot=1716),
}
TILES = [("Terlentang", '<path d="M14 66h172" stroke="#B9B4FF" stroke-width="6" stroke-linecap="round" opacity="0.5"/>'
          '<circle cx="34" cy="44" r="12" fill="none" stroke="#F7F5FF" stroke-width="7"/><path d="M50 50h60l26-18 26 22" FIG/>'
          '<ellipse cx="136" cy="54" rx="22" ry="9" fill="#FFD98A"/>'),
         ("Mengiring", '<path d="M14 66h172" stroke="#B9B4FF" stroke-width="6" stroke-linecap="round" opacity="0.5"/>'
          '<circle cx="34" cy="42" r="12" fill="none" stroke="#F7F5FF" stroke-width="7"/><path d="M50 48h60l30-16 28 18M110 52l28 4 28 2" FIG/>'
          '<ellipse cx="140" cy="45" rx="12" ry="7" fill="#FFD98A"/>'),
         ("Bantal leher", '<path d="M14 66h172" stroke="#B9B4FF" stroke-width="6" stroke-linecap="round" opacity="0.5"/>'
          '<rect x="22" y="48" width="56" height="14" rx="7" fill="#FFD98A"/><circle cx="50" cy="34" r="13" fill="none" stroke="#F7F5FF" stroke-width="7"/>'
          '<path d="M66 40h110" FIG/>')]
FIG = 'fill="none" stroke="#F7F5FF" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"'
STAR = '<svg class="st" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px" viewBox="0 0 24 24"><path d="M12 0l3 9 9 3-9 3-3 9-3-9-9-3 9-3z" fill="#FFD98A"/></svg>'


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")


def page(L, assets, photo, overlay_only):
    H = L["H"]
    tiles = "".join(f'<div class="tile"><svg viewBox="0 0 200 80" width="200" height="80">{svg.replace("FIG", FIG)}</svg><b>0{k + 1}</b>{name}</div>'
                    for k, (name, svg) in enumerate(TILES))
    stars = "".join(STAR.format(x=x, y=y, s=s) for x, y, s in [(110, 70, 26), (940, 120, 20), (70, 330, 18), (990, 380, 26), (860, 40, 14)]) \
        if L["logo"] is None else "".join(STAR.format(x=x, y=y, s=s) for x, y, s in [(110, 300, 26), (950, 250, 20), (70, 560, 18), (990, 620, 26), (880, 120, 16)])
    logo = (f'<div class="logo" style="top:{L["logo"]}px"><img src="{assets}/logo_urban.png"></div>' if L["logo"] is not None else "")
    foot = (f'<div class="ctr" style="top:{L["foot"]}px"><div class="wa"><b>WHATSAPP</b>017-800 8083</div></div>'
            f'<div class="ctr" style="top:{L["foot"] + 98}px"><div class="loc">URBAN SPORTS &amp; REHAB CENTRE · MOUNT AUSTIN, JB</div></div>' if L["foot"] else "")
    bg = "" if overlay_only else f"""
  <div id="sky"></div><img id="ph" src="{photo}">"""
    f0, f1 = L["fade"]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'Fraunces'; src: url('{assets}/fonts/Fraunces-800i.woff2') format('woff2'); font-weight: 800; font-style: italic; }}
@font-face {{ font-family: 'Nunito'; src: url('{assets}/fonts/Nunito-900.woff2') format('woff2'); font-weight: 900; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0E1033'}; }}
#sky {{ position: absolute; inset: 0; background: radial-gradient(ellipse 90% 60% at 50% 10%, #2E2B84 0%, #16164C 55%, #0E1033 100%); }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px;
       -webkit-mask-image: linear-gradient(to bottom, transparent {f0}px, #000 {f1}px); }}
.st {{ position: absolute; }}
.ctr {{ position: absolute; left: 54px; width: 972px; text-align: center; }}
.tag {{ display: inline-block; padding: 10px 30px 8px; border-radius: 999px; background: #FF7AA2; color: #0E1033; font: 900 42px Nunito, sans-serif;
        letter-spacing: 0.03em; box-shadow: 0 10px 30px rgba(255,122,162,0.4); }}
.ttl {{ font: italic 800 150px Fraunces, serif; line-height: 1.0; color: #F7F5FF; text-shadow: 0 10px 40px rgba(5,6,25,0.7); letter-spacing: -0.01em; }}
.ttl span {{ color: #FFD98A; text-shadow: 0 0 40px rgba(255,217,138,0.55); }}
.sub {{ font: italic 800 56px Fraunces, serif; color: #B9B4FF; text-shadow: 0 6px 24px rgba(5,6,25,0.8); }}
.card {{ display: inline-flex; gap: 14px; padding: 18px 20px 16px; border-radius: 36px; background: linear-gradient(160deg, rgba(40,37,108,0.94), rgba(14,16,51,0.94));
         border: 2px solid rgba(185,180,255,0.5); box-shadow: 0 18px 44px rgba(5,6,25,0.55); }}
.tile {{ width: 262px; display: flex; flex-direction: column; align-items: center; gap: 2px; font: 900 34px Nunito, sans-serif; color: #F7F5FF; }}
.tile b {{ font: 900 26px Nunito, sans-serif; letter-spacing: 0.14em; color: #0E1033; background: #FFD98A; border-radius: 999px; padding: 2px 14px 0; margin: 4px 0 4px; }}
.logo {{ position: absolute; left: {W // 2 - 62}px; width: 124px; height: 124px; border-radius: 28px; background: #fff; border: 3px solid rgba(185,180,255,0.8);
         display: flex; align-items: center; justify-content: center; box-shadow: 0 10px 30px rgba(5,6,25,0.5); }}
.logo img {{ width: 104px; height: 104px; }}
.wa {{ display: inline-block; padding: 14px 36px 12px; border-radius: 999px; background: #FFD98A; color: #0E1033; font: 900 50px Nunito, sans-serif; }}
.wa b {{ font-size: 32px; letter-spacing: 0.1em; margin-right: 14px; }}
.loc {{ display: inline-block; white-space: nowrap; padding: 6px 18px; border-radius: 14px; background: rgba(14,16,51,0.82); font: 900 28px Nunito, sans-serif; letter-spacing: 0.06em; color: #F7F5FF; }}
</style></head><body>{bg}
  {stars}{logo}
  <div class="ctr" style="top:{L['tag']}px"><div class="tag">BANGUN PAGI SAKIT LEHER?</div></div>
  <div class="ctr" style="top:{L['ttl']}px"><div class="ttl"><span>3</span> posisi tidur</div></div>
  <div class="ctr" style="top:{L['sub']}px"><div class="sub">yang fisio cadangkan</div></div>
  <div class="ctr" style="top:{L['card']}px"><div class="card">{tiles}</div></div>
  {foot}
</body></html>"""


def main(src, model, assets, work, out, fmt="34", t=None, fx=None, fy=None):
    global T, FACE_SRC
    if t: T, FACE_SRC = float(t), (int(fx), int(fy))
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T)
    ph = fr.resize((int(fr.width * SCALE), int(fr.height * SCALE)), Image.LANCZOS)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.06)).enhance(1.04)
    ox = int(L["face"][0] - FACE_SRC[0] * SCALE); oy = int(L["face"][1] - FACE_SRC[1] * SCALE)
    ox = min(0, max(W - ph.width, ox))
    canvas = Image.new("RGB", (W, H), (14, 16, 51)); canvas.paste(ph, (ox, oy))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(page(L, os.path.abspath(assets), os.path.abspath(photo), kind == "over"))
        png = os.path.join(work, f"cover_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "shot.js"), html, png, str(W), str(H)] + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=94)
    # head audit: MediaPipe head mask of the photo (square crop around the face) vs overlay alpha
    seg = HeadSeg(model)
    fx, fy = L["face"]; x0, y0 = max(0, fx - 360), max(0, fy - 420)
    sub = canvas.crop((x0, y0, min(W, x0 + 720), min(H, y0 + 720)))
    head = np.zeros((H, W), bool); head[y0:y0 + sub.height, x0:x0 + sub.width] = seg.head_mask(sub)
    alpha = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    hy = np.where(head.any(1))[0]; hx = np.where(head.any(0))[0]
    print("wrote", out, "head box", (int(hx.min()), int(hy.min()), int(hx.max()), int(hy.max())), "overlap px", int((alpha & head).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:10])

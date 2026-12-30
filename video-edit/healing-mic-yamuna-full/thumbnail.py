"""Covers for the full Healing Mic episode "Founder of Urban Sports & Rehab Centre: Perjalanan, Cabaran dan Impian"
(Puan Yamuna with Puganesheswary), in the video's own look (same design as healing-mic-amirul-full): navy card, Healing
Mic badge, red / green chips, Inter Display Black. Both heads sit low in this shot (y ~1020-1300), so the title card goes
ABOVE the heads (on the banners) and the brand pills go on the table. Sizes:
- 34:  1080x1440 (3:4, the clinic's usual TikTok cover)
- 916: 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680, brand pills on the table)
- yt:  1280x720  (YouTube 16:9: photo on the right, title on the left)

Photo: IMG_0132.MOV (portrait) at 265.633 s, in the "always remember why we started" laugh: both laugh with open eyes.
Candidates came from a 1 fps face-blendshape scan of the whole episode (mouthSmile, eyeBlink); this frame was then
picked from the sharpest frames of that laugh (Laplacian variance over both faces), scaled to 1080x1920 with lanczos,
with the video's light contrast/saturation lift and no sharpening.

Head mask: hair + face skin (selfie_multiclass.tflite) on the placed photo, plus a 30 px margin around it. The overlay is
rendered again on a transparent background and checked against that mask (overlap must be 0 px).

usage: python thumbnail.py <IMG_0132.MOV> <assets_dir> <selfie_multiclass.tflite> <work_dir> out.jpg [34|916|yt]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
T_PHOTO = 265.633
# s: photo scale (of 1080x1920), ox/oy: photo offset; the rest are tops (px) of the blocks
LAYOUTS = {
# k: font scale of the card
    "34": dict(W=1080, H=1440, s=1.0, ox=0, oy=-396, top=24, cd=158, k=0.82, brand=1330),
    "916": dict(W=1080, H=1920, s=1.0, ox=0, oy=0, top=110, cd=300, k=1.06, brand=1700),
    "yt": dict(W=1280, H=720, s=0.62, ox=610, oy=-330, top=28, cd=None, k=1.0, brand=None),
}
NAVY, BLUE, GREEN, YEL, RED = "#0A1C36", "#104E8C", "#2E8B2C", "#FFD23F", "#D93030"
MIC = ('<svg width="{s}" height="{s}" viewBox="0 0 60 60"><rect x="21" y="5" width="18" height="30" rx="9" fill="{c}"/>'
       '<path d="M13 28 A17 17 0 0 0 47 28 M30 45 V55 M20 55 H40" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/></svg>')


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


def fonts(assets):
    return " ".join(f"@font-face {{ font-family: '{fa}'; src: url('{assets}/fonts/{f}') format('opentype'); font-weight: {w}; }}"
                    for fa, f, w in (("IDB", "InterDisplay-Black.otf", 900), ("IDX", "InterDisplay-ExtraBold.otf", 800),
                                     ("IB", "Inter-Bold.otf", 700)))


BASE = """* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {bg}; }}
#ph {{ position: absolute; left: {ox}px; top: {oy}px; width: {pw}px; height: {ph}px; }}
.pl {{ display: inline-flex; align-items: center; gap: 12px; border-radius: 16px; background: {RED}; font-family: 'IDB';
       font-weight: 900; color: #fff; white-space: nowrap; box-shadow: 0 10px 24px rgba(0,0,0,0.4); }}
.ch {{ display: inline-block; border-radius: 20px; background: {GREEN}; font-family: 'IDB'; font-weight: 900; color: #fff;
       white-space: nowrap; box-shadow: 0 12px 28px rgba(0,0,0,0.4); }}
"""


def page_vertical(L, assets, photo, overlay_only):
    W, H, k = L["W"], L["H"], L["k"]
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="bp"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="bp wa">WhatsApp 017-800 8083</span></div>')
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    css = BASE.format(W=W, H=H, bg="transparent" if overlay_only else NAVY, ox=L["ox"], oy=L["oy"], pw=1080, ph=1920,
                      RED=RED, GREEN=GREEN)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fonts(assets)}
{css}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,28,54,0.55) 0%, rgba(10,28,54,0) 22%, rgba(10,28,54,0) 72%, rgba(10,28,54,0.55) 100%); }}
#top {{ position: absolute; left: 44px; top: {L['top']}px; display: flex; align-items: center; gap: 22px; }}
#top img {{ width: 128px; height: 128px; border-radius: 50%; box-shadow: 0 0 0 5px #fff, 0 10px 24px rgba(0,0,0,0.45); }}
#top .pt {{ display: flex; flex-direction: column; gap: 10px; align-items: flex-start; }}
#top .ep {{ font: 800 30px/1 'IDX'; letter-spacing: 0.08em; color: #fff; text-shadow: 0 2px 8px rgba(0,0,0,0.75); }}
#top .pl {{ font-size: 44px; padding: 14px 22px 12px; }}
#cd {{ position: absolute; left: 50px; width: 980px; top: {L['cd']}px; border-radius: 30px; background: rgba(10,28,54,0.93);
       box-shadow: 0 22px 48px rgba(0,0,0,0.5), inset 0 0 0 3px rgba(255,255,255,0.14); padding: {28*k:.0f}px 26px {30*k:.0f}px; text-align: center; }}
.lb {{ font: 900 {64*k:.0f}px/1 'IDB'; letter-spacing: 0.04em; color: #fff; }}
#cd .ch {{ margin-top: {18*k:.0f}px; font-size: {80*k:.0f}px; line-height: 1.02; padding: {16*k:.0f}px 30px {12*k:.0f}px; }}
.sb {{ margin-top: {22*k:.0f}px; font: 800 {50*k:.0f}px/1.1 'IDX'; color: {YEL}; }}
.nm {{ margin-top: {18*k:.0f}px; font: 700 {32*k:.0f}px/1 'IB'; color: rgba(255,255,255,0.85); }}
.nm b {{ font-family: 'IDB'; font-weight: 900; color: #fff; letter-spacing: 0.03em; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 18px; }}
#brand .bp {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #fff; color: {BLUE};
              font: 800 32px/1 'IDX'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .bp img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: {GREEN}; color: #fff; }}
</style></head><body>{bg}
  <div id="top"><img src="{assets}/healing_mic.png"><div class="pt"><div class="ep">THE HEALING MIC PODCAST</div>
    <span class="pl">{MIC.format(s=40, c='#fff')}FULL EPISOD</span></div></div>
  <div id="cd">
    <div class="lb">FOUNDER OF</div>
    <div class="ch">URBAN SPORTS &amp;<br>REHAB CENTRE</div>
    <div class="sb">Perjalanan, Cabaran dan Impian</div>
    <div class="nm">bersama <b>PUAN YAMUNA</b> &amp; <b>PUGANESHESWARY</b></div>
  </div>
  {brand}
</body></html>"""


def page_yt(L, assets, photo, overlay_only):
    W, H = L["W"], L["H"]
    pw, ph = round(1080 * L["s"]), round(1920 * L["s"])
    bg = "" if overlay_only else (f'<img id="ph" src="{photo}"><div id="fade"></div><div id="glow"></div>')
    css = BASE.format(W=W, H=H, bg="transparent" if overlay_only else NAVY, ox=L["ox"], oy=L["oy"], pw=pw, ph=ph,
                      RED=RED, GREEN=GREEN)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fonts(assets)}
{css}
#fade {{ position: absolute; top: 0; bottom: 0; left: {L['ox'] - 2}px; width: 24px;
         background: linear-gradient(90deg, {NAVY} 0%, rgba(10,28,54,0) 100%); }}
#glow {{ position: absolute; left: -260px; top: 120px; width: 820px; height: 820px; border-radius: 50%;
         background: radial-gradient(circle, rgba(46,139,44,0.32) 0%, rgba(46,139,44,0) 65%); }}
#top {{ position: absolute; left: 40px; top: {L['top']}px; display: flex; align-items: center; gap: 18px; }}
#top img {{ width: 108px; height: 108px; border-radius: 50%; box-shadow: 0 0 0 4px #fff, 0 8px 20px rgba(0,0,0,0.45); }}
#top .ep {{ font: 900 34px/1 'IDB'; letter-spacing: 0.04em; color: #fff; }}
#top .ps {{ margin-top: 8px; font: 800 22px/1 'IDX'; letter-spacing: 0.12em; color: rgba(190,215,240,0.95); }}
#tt {{ position: absolute; left: 40px; top: 170px; width: 460px; }}
#tt .pl {{ font-size: 30px; padding: 10px 18px 8px; border-radius: 12px; gap: 10px; }}
.l1 {{ margin-top: 20px; font: 900 54px/1 'IDB'; color: #fff; letter-spacing: 0.01em; text-shadow: 0 4px 14px rgba(0,0,0,0.5); }}
#tt .ch {{ margin-top: 14px; font-size: 54px; line-height: 1.02; padding: 14px 20px 10px; }}
.sb {{ margin-top: 18px; font: 800 38px/1.12 'IDX'; color: {YEL}; text-shadow: 0 3px 10px rgba(0,0,0,0.5); }}
#ft {{ position: absolute; left: 40px; bottom: 24px; display: flex; align-items: center; gap: 12px;
       font: 800 26px/1 'IDX'; color: #fff; }}
#ft img {{ width: 54px; height: 54px; }}
</style></head><body>{bg}
  <div id="top"><img src="{assets}/healing_mic.png"><div><div class="ep">THE HEALING MIC</div><div class="ps">PODCAST · URBAN</div></div></div>
  <div id="tt">
    <span class="pl">{MIC.format(s=28, c='#fff')}FULL EPISOD</span>
    <div class="l1">FOUNDER OF</div>
    <div class="ch">URBAN SPORTS &amp;<br>REHAB CENTRE</div>
    <div class="sb">Perjalanan, Cabaran<br>dan Impian</div>
  </div>
  <div id="ft"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre, JB</div>
</body></html>"""


def main(src, assets, model, work, out, fmt="34"):
    L = LAYOUTS[fmt]; W, H = L["W"], L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T_PHOTO)
    if L["s"] != 1.0:
        fr = fr.resize((round(1080 * L["s"]), round(1920 * L["s"])), Image.LANCZOS)
    assert L["oy"] <= 0 and L["oy"] + fr.height >= H and L["ox"] + fr.width >= W, "photo does not fill the frame"
    canvas = Image.new("RGB", (W, H), NAVY); canvas.paste(fr, (L["ox"], L["oy"]))
    photo = os.path.join(work, f"photo_{fmt}.png"); fr.save(photo)
    head = head_mask(canvas, model)
    if L["ox"] > 0:
        head[:, :L["ox"]] = False  # navy panel, nothing to segment there
    ys, xs = np.nonzero(head)
    print("head box", xs.min(), xs.max(), ys.min(), ys.max())
    zone = grow(head, 30)
    build = page_yt if fmt == "yt" else page_vertical
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(build(L, os.path.abspath(assets), os.path.abspath(photo), kind == "over"))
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

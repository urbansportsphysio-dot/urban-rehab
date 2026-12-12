"""TikTok covers for "Bangun pagi sakit belakang", in the video's "Ramalan Cuaca Pagi" look (TV weather forecast: navy
glass, storm red / sun yellow / sky blue, Rubik 800-900, the same weather icons as the video).
Sizes:
- 1080x1440 (3:4, the clinic's usual cover)
- 1080x1920 (9:16, key text inside the centre 3:4 band y 240-1680)
Photo: WA0053 at 13.00 s (the CTA, "Urban Sports & Rehab"). The client asked for a proper, smiling photo (12 Dec).
The frame was chosen with MediaPipe face-landmarker blendshapes over every 0.1 s of the talking clips:
- mouthSmile 0.80 (the top score)
- eyeBlink 0.08 (eyes open)
- yaw 0.05 (frontal, facing the camera)
- one of the sharper frames of that clip
Head box (hair + face, HeadSeg tracking, 1080x1920): [215, 143, 822, 1011], padded to [185, 113, 852, 1041].
Rendered as HTML with Playwright (../tidur-posisi-hf/shot.js). The overlay is rendered again on a transparent background
and checked against the head box (overlap must be 0 px).
usage: python thumbnail.py WA0053.mp4 <assets_dir> <work_dir> out.jpg [34|916]
"""
import io, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, T = 1080, 13.00
HEAD = (185, 113, 852, 1041)
LAYOUTS = {
    # oy = where the 1920-tall frame sits (3:4 shows frame rows 110..1550)
    "34": dict(H=1440, oy=-110, logo=(44, 40), blk=944, fade=760),
    "916": dict(H=1920, oy=0, logo=(56, 248), blk=1062, fade=900),
}
# the weather icon set, shared with the video
_src = open(os.path.join(HERE, "build.py")).read()
exec(re.search(r"^CLOUD = .*?^\}\n", _src, re.S | re.M).group(0))


def ic(name, s=40):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" overflow="visible">{I[name]}</svg>'


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")


def page(L, assets, photo, overlay_only):
    H = L["H"]; lx, ly = L["logo"]; b = L["blk"]
    bg = "" if overlay_only else f"""<img id="ph" src="{photo}"><div id="fade" style="top:{L['fade']}px"></div><div id="vig"></div>"""
    fc = [("storm", "st", "06:30", "Sakit"), ("walk", "", "4 langkah", "Bangun"), ("sun", "sn", "07:00", "Lega")]
    tiles = '<i class="ar">&#9654;</i>'.join(
        f'<div class="fc {c}"><div class="wb">{ic(n, 46)}</div><b><span>{h}</span>{l}</b></div>' for n, c, h, l in fc)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'Rubik'; src: url('{assets}/fonts/rubik-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
@font-face {{ font-family: 'Rubik'; src: url('{assets}/fonts/rubik-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
@font-face {{ font-family: 'Rubik'; src: url('{assets}/fonts/rubik-latin-900-italic.woff2') format('woff2'); font-weight: 900; font-style: italic; }}
:root {{ --navy: #0A1640; --cobalt: #1D4ED8; --sky: #38BDF8; --sun: #FFC83D; --storm: #FF4D5E; --mint: #34D399; --ice: #FFFFFF; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0A1640'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#fade {{ position: absolute; left: 0; right: 0; bottom: 0; background: linear-gradient(180deg, rgba(10,22,64,0) 0%, rgba(10,22,64,0.8) 28%, rgba(10,22,64,0.95) 100%); }}
#vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 30%, transparent 55%, rgba(4,10,40,0.45) 100%); }}
.logo {{ position: absolute; width: 112px; height: 112px; border-radius: 24px; background: #fff; border: 4px solid var(--sun);
         display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 22px rgba(0,0,0,0.45); }}
.logo img {{ width: 94px; height: 94px; }}
.blk {{ position: absolute; left: 123px; width: 790px; text-align: center; font-family: 'Rubik', sans-serif; }}
.tab {{ display: inline-flex; align-items: center; gap: 12px; padding: 6px 22px 6px 12px; border-radius: 14px; background: var(--storm);
        font: 800 40px 'Rubik'; letter-spacing: 0.06em; color: var(--ice); text-transform: uppercase; box-shadow: 0 8px 22px rgba(0,0,0,0.35); }}
.big {{ display: block; margin-top: 12px; font: 900 118px 'Rubik'; line-height: 0.95; color: var(--ice); text-transform: uppercase;
        text-shadow: 0 6px 0 rgba(4,10,40,0.85), 0 0 30px rgba(4,10,40,0.6); white-space: nowrap; }}
.big2 {{ display: inline-block; margin-top: 10px; padding: 4px 22px 10px; border-radius: 16px; background: var(--sun); color: var(--navy);
         font: 900 italic 92px 'Rubik'; line-height: 1; text-transform: uppercase; white-space: nowrap; transform: rotate(-2deg);
         box-shadow: 0 10px 0 #B45309, 0 18px 30px rgba(0,0,0,0.4); }}
.row {{ display: flex; justify-content: center; align-items: center; gap: 6px; margin-top: 34px; }}
.fc {{ display: flex; align-items: center; gap: 10px; padding: 10px 16px 10px 10px; border-radius: 18px; background: rgba(10,22,64,0.94);
       border: 3px solid rgba(255,255,255,0.85); box-shadow: 0 10px 26px rgba(0,0,0,0.4); }}
.fc .wb {{ flex: none; width: 66px; height: 66px; border-radius: 14px; display: flex; align-items: center; justify-content: center;
           background: linear-gradient(160deg, #3B82F6, #1D4ED8 60%, #1E3A8A); }}
.fc.st .wb {{ background: linear-gradient(160deg, #FF7A85, #E11D48 65%, #9F1239); }}
.fc.sn .wb {{ background: linear-gradient(160deg, #FFE08A, #F59E0B 65%, #B45309); }}
.fc b {{ text-align: left; font: 900 36px 'Rubik'; line-height: 1.0; text-transform: uppercase; color: var(--ice); white-space: nowrap; }}
.fc b span {{ display: block; font: 800 26px 'Rubik'; color: var(--sun); }}
.fc.st {{ border-color: var(--storm); }} .fc.sn {{ border-color: var(--sun); }}
.ar {{ font-style: normal; font-size: 30px; color: var(--sun); }}
</style></head><body>{bg}
  <div class="logo" style="left:{lx}px; top:{ly}px"><img src="{assets}/logo_urban.png"></div>
  <div class="blk" style="top:{b}px">
    <span class="tab">{ic("storm", 46)}Ramalan pagi: ribut</span>
    <span class="big">Bangun pagi</span>
    <span class="big2">Sakit belakang?</span>
    <div class="row">{tiles}</div>
  </div>
</body></html>"""


def main(src, assets, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T).resize((W, 1920), Image.LANCZOS)
    fr = fr.filter(ImageFilter.UnsharpMask(radius=2.0, percent=70, threshold=2))
    fr = ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.05)).enhance(1.06)
    canvas = Image.new("RGB", (W, H)); canvas.paste(fr, (0, L["oy"]))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    head = np.zeros((H, W), bool)
    x0, y0, x1, y1 = HEAD
    head[max(0, y0 + L["oy"]):max(0, y1 + L["oy"]), x0:x1] = True
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(page(L, os.path.abspath(assets), os.path.abspath(photo), kind == "over"))
        png = os.path.join(work, f"cover_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js"), html, png, str(W), str(H)] + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=94)
    alpha = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    print("wrote", out, "overlap px with head", int((alpha & head).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:6])

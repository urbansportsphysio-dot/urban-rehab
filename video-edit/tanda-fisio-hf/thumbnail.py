"""TikTok covers for "3 tanda kena jumpa fisio", in the video's "dashboard warning lights" look (carbon glass, amber/red/teal
tell-tales, Saira Extra Condensed / Saira Condensed): 1080x1440 (3:4, the clinic's usual cover) and 1080x1920 (9:16; key
text inside the centre 3:4 band y 240-1680).
Photo: WA0037 @ 1.00 s (the hook: "Pernah tak sakit belakang ni berulang-ulang?"). It is one of the sharpest frames of the
shoot (Laplacian variance top 12 of ~300 sampled) and her look is concerned, not a grimace or mid-blink.
Head box (hair + face, HeadSeg tracking, 1080x1920): [295, 390, 805, 951], padded to [265, 360, 835, 985].
Rendered as HTML with Playwright (../tidur-posisi-hf/shot.js). The overlay is rendered again on a transparent background
and checked against the head box (overlap must be 0 px).
usage: python thumbnail.py WA0037.mp4 <assets_dir> <work_dir> out.jpg [34|916]
"""
import io, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, T = 1080, 1.00
HEAD = (265, 360, 835, 985)
LAYOUTS = {
    # oy = where the 1920-tall frame sits (3:4 shows frame rows 150..1590)
    "34": dict(H=1440, oy=-150, logo=(56, 44), chip=(196, 58), blk=846, fade=660),
    "916": dict(H=1920, oy=0, logo=(70, 242), chip=(210, 254), blk=1012, fade=860),
}
# the dashboard icon set, shared with the video
_src = open(os.path.join(HERE, "build.py")).read()
exec(re.search(r"^I = \{.*?^\}\n", _src, re.S | re.M).group(0))


def ic(name, s=40, c="#FFB020"):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}">{I[name].format(c=c)}</svg>'


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")


def page(L, assets, photo, overlay_only):
    H = L["H"]; lx, ly = L["logo"]; cx, cy = L["chip"]; b = L["blk"]
    bg = "" if overlay_only else f"""<img id="ph" src="{photo}"><div id="fade" style="top:{L['fade']}px"></div><div id="vig"></div>"""
    lights = [("repeat", "#FFB020", "Sakit", "berulang"), ("moon", "#FF3B30", "Ganggu", "tidur"), ("run", "#22E3C4", "Aktiviti", "terbatas")]
    tiles = "".join(f'<div class="lt" style="--c:{c}"><div class="lamp">{ic(n, 58, c)}</div><b>{a}<br><span>{z}</span></b></div>' for n, c, a, z in lights)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'SX'; src: url('{assets}/fonts/saira-extra-condensed-latin-900-normal.woff2') format('woff2'); font-weight: 900; }}
@font-face {{ font-family: 'SC'; src: url('{assets}/fonts/saira-condensed-latin-800-normal.woff2') format('woff2'); font-weight: 800; }}
:root {{ --carbon: #0B0D10; --glass: rgba(12,15,20,0.9); --amber: #FFB020; --red: #FF3B30; --teal: #22E3C4; --ice: #E8F1FF; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0B0D10'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#fade {{ position: absolute; left: 0; right: 0; bottom: 0; background: linear-gradient(180deg, rgba(11,13,16,0) 0%, rgba(11,13,16,0.78) 30%, rgba(11,13,16,0.94) 100%); }}
#vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 35%, transparent 55%, rgba(0,0,0,0.45) 100%); }}
.logo {{ position: absolute; width: 112px; height: 112px; border-radius: 24px; background: #fff; border: 4px solid var(--amber);
         display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 22px rgba(0,0,0,0.5); }}
.logo img {{ width: 94px; height: 94px; }}
.chip {{ position: absolute; display: inline-flex; align-items: center; gap: 14px; padding: 8px 24px 10px 12px; border-radius: 16px; background: var(--glass);
         border: 3px solid rgba(255,176,32,0.65); box-shadow: 0 10px 30px rgba(0,0,0,0.45); }}
.chip .tag {{ display: inline-flex; align-items: center; padding: 4px 10px; border-radius: 10px; background: var(--amber); }}
.chip b {{ font: 900 54px 'SX', sans-serif; line-height: 1; text-transform: uppercase; color: var(--ice); white-space: nowrap; }}
.chip b i {{ font-style: normal; color: var(--amber); }}
.blk {{ position: absolute; left: 123px; width: 790px; text-align: center; }}
.kick {{ display: inline-flex; align-items: center; gap: 10px; padding: 4px 18px 2px; border-radius: 10px; background: var(--red); color: var(--ice);
         font: 800 40px 'SC', sans-serif; letter-spacing: 0.06em; }}
.big {{ display: block; margin-top: 8px; font: 900 212px 'SX', sans-serif; line-height: 0.86; color: var(--amber); text-transform: uppercase;
        text-shadow: 0 0 28px rgba(255,176,32,0.55), 0 6px 0 #7A4B00; }}
.big2 {{ display: block; margin-top: 6px; font: 900 112px 'SX', sans-serif; line-height: 0.95; color: var(--ice); text-transform: uppercase; white-space: nowrap; }}
.big2 i {{ font-style: normal; color: var(--teal); }}
.row {{ display: flex; justify-content: center; gap: 14px; margin-top: 22px; }}
.lt {{ width: 250px; display: flex; align-items: center; gap: 12px; padding: 10px 14px; border-radius: 16px; background: rgba(20,24,30,0.92);
       border: 3px solid var(--c); box-shadow: 0 0 22px color-mix(in srgb, var(--c) 55%, transparent); }}
.lamp {{ flex: none; width: 74px; height: 74px; border-radius: 14px; display: flex; align-items: center; justify-content: center;
         background: color-mix(in srgb, var(--c) 18%, #0B0D10); }}
.lamp svg {{ filter: drop-shadow(0 0 8px var(--c)); }}
.lt b {{ text-align: left; font: 800 32px 'SC', sans-serif; line-height: 1.0; text-transform: uppercase; color: var(--ice); }}
.lt b span {{ color: var(--c); }}
</style></head><body>{bg}
  <div class="logo" style="left:{lx}px; top:{ly}px"><img src="{assets}/logo_urban.png"></div>
  <div class="chip" style="left:{cx}px; top:{cy}px"><span class="tag">{ic("spine", 40, "#0B0D10")}</span><b>Sakit belakang <i>berulang?</i></b></div>
  <div class="blk" style="top:{b}px">
    <span class="kick">{ic("warn", 34, "#E8F1FF")}LAMPU AMARAN BADAN</span>
    <span class="big">3 Tanda</span>
    <span class="big2">Kena jumpa <i>fisio</i></span>
    <div class="row">{tiles}</div>
  </div>
</body></html>"""


def main(src, assets, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T).resize((W, 1920), Image.LANCZOS)
    fr = fr.filter(ImageFilter.UnsharpMask(radius=2.0, percent=60, threshold=2))
    fr = ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(1.04)).enhance(1.06)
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

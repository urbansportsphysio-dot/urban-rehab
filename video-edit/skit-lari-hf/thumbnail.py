"""TikTok covers for the skit "Tak siap, tak boleh balik", in the video's CCTV-escape look (VT323 HUD, caution-tape chip,
red GAGAL rubber stamp, Bowlby One, black/yellow): 1080x1440 (3:4, the clinic's usual cover) and 1080x1920 (9:16; key
text inside the centre 3:4 band y 240-1680).
Photo: WA0091 @ 1.40 s (the hook shot: patient already climbing onto his motorbike, physio still holding his calf). It is
the sharpest frame of the take (Laplacian variance rank 1) and the physio is looking at the leg, not the camera.
Head boxes (1080x1920 proxy): physio from HeadSeg tracking [135, 790, 340, 1004]. The patient's head is seen from behind,
so the face model cannot find it; it is boxed by hand as [960, 460, 1080, 660].
Rendered as HTML with Playwright (../tidur-posisi-hf/shot.js). The overlay is rendered again on a transparent background
and checked against those head boxes (overlap must be 0 px).
usage: python thumbnail.py WA0091.mp4 <assets_dir> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W, T = 1080, 1.40
HEADS = [(135, 790, 340, 1004), (960, 460, 1080, 660)]      # in the 1080x1920 frame
LAYOUTS = {
    # oy = where the 1920-tall frame sits (3:4 shows frame rows 300..1740)
    "34": dict(H=1440, oy=-300, logo=None, hud=None, ttl=46, chip=346, stamp=(500, 500), card=1186, tc=None),
    "916": dict(H=1920, oy=0, logo=(70, 214), hud=238, ttl=352, chip=646, stamp=(500, 800), card=1452, tc=1716),
}


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")


def page(L, assets, photo, overlay_only):
    H = L["H"]
    logo = ""
    if L["logo"]:
        x, y = L["logo"]
        logo = f'<div class="logo" style="left:{x}px; top:{y}px"><img src="{assets}/logo_urban.png"></div>'
    hud = ""
    if L["hud"] is not None:
        hud = f"""<div class="hud" style="top:{L['hud']}px"><div class="rec"><i></i>REC 14:37:51</div><div class="cam">CAM 05 · PARKING</div></div>"""
    bg = "" if overlay_only else f"""<img id="ph" src="{photo}"><div id="scan"></div><div id="vig"></div>
  <i class="cb tl"></i><i class="cb tr"></i><i class="cb bl"></i><i class="cb br"></i>"""
    sx, sy = L["stamp"]
    tc = f'<div class="tc" style="top:{L["tc"]}px">◼ CCTV · 11/12/26</div>' if L["tc"] else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'Bowlby'; src: url('{assets}/fonts/bowlby-one-latin-400-normal.woff2') format('woff2'); }}
@font-face {{ font-family: 'SG'; src: url('{assets}/fonts/space-grotesk-latin-700-normal.woff2') format('woff2'); font-weight: 700; }}
@font-face {{ font-family: 'VT'; src: url('{assets}/fonts/vt323-latin-400-normal.woff2') format('woff2'); }}
:root {{ --ink: #0A0A0A; --tape: #FFD60A; --rec: #FF3B30; --white: #FFFFFF; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#0A0A0A'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#scan {{ position: absolute; inset: 0; background: repeating-linear-gradient(0deg, rgba(0,0,0,0.10) 0 2px, transparent 2px 5px); }}
#vig {{ position: absolute; inset: 0; background: radial-gradient(ellipse at 50% 55%, transparent 55%, rgba(0,0,0,0.55) 100%); }}
.cb {{ position: absolute; width: 70px; height: 70px; border: 0 solid rgba(255,255,255,0.85); }}
.cb.tl {{ left: 30px; top: 30px; border-left-width: 6px; border-top-width: 6px; }}
.cb.tr {{ right: 30px; top: 30px; border-right-width: 6px; border-top-width: 6px; }}
.cb.bl {{ left: 30px; bottom: 30px; border-left-width: 6px; border-bottom-width: 6px; }}
.cb.br {{ right: 30px; bottom: 30px; border-right-width: 6px; border-bottom-width: 6px; }}
.ctr {{ position: absolute; left: 123px; width: 790px; text-align: center; }}
.logo {{ position: absolute; width: 110px; height: 110px; border-radius: 22px; background: #fff; border: 5px solid var(--tape);
         display: flex; align-items: center; justify-content: center; box-shadow: 0 8px 20px rgba(0,0,0,0.45); }}
.logo img {{ width: 92px; height: 92px; }}
.hud {{ position: absolute; left: 200px; width: 700px; display: flex; align-items: center; }}
.hud > div {{ padding: 2px 14px 0; background: rgba(10,10,10,0.78); font: 46px 'VT', monospace; color: var(--white); }}
.hud .cam {{ margin-left: auto; color: var(--tape); }}
.hud .rec i {{ display: inline-block; width: 22px; height: 22px; border-radius: 50%; background: var(--rec); margin-right: 12px; vertical-align: 1px; }}
.q {{ display: inline-block; padding: 14px 30px 20px; background: var(--ink); color: var(--white); font: 66px 'Bowlby', sans-serif; line-height: 1.06;
      transform: rotate(-2deg); box-shadow: 10px 10px 0 var(--tape); white-space: nowrap; }}
.q b {{ color: var(--tape); font-weight: 400; }}
.chip {{ position: absolute; left: 123px; display: inline-flex; align-items: stretch; background: var(--ink); border: 7px solid transparent;
         border-image: repeating-linear-gradient(-45deg, #FFD60A 0 18px, #0A0A0A 18px 36px) 7; transform: rotate(-2deg); }}
.chip .no {{ display: flex; align-items: center; padding: 0 18px; background: var(--tape); color: var(--ink); font: 72px 'Bowlby', sans-serif; line-height: 1; }}
.chip .tx {{ display: flex; flex-direction: column; justify-content: center; padding: 6px 20px 10px; color: var(--white); font: 700 46px 'SG', sans-serif; line-height: 1.02; white-space: nowrap; }}
.chip .tx small {{ font: 38px 'VT', monospace; color: var(--tape); letter-spacing: 0.04em; }}
.stp {{ position: absolute; padding: 0 26px; border: 9px solid var(--rec); border-radius: 14px; color: var(--rec); font: 88px 'Bowlby', sans-serif;
        line-height: 1.05; background: rgba(255,255,255,0.9); transform: rotate(-10deg); box-shadow: 0 12px 30px rgba(0,0,0,0.4); }}
.card {{ display: inline-block; text-align: center; transform: rotate(-1.5deg); box-shadow: 10px 10px 0 var(--tape); }}
.card .k {{ display: block; padding: 6px 20px 4px; background: var(--ink); color: var(--white); font: 700 40px 'SG', sans-serif; }}
.card .v {{ display: block; padding: 8px 30px 14px; background: var(--white); color: var(--ink); font: 74px 'Bowlby', sans-serif; line-height: 1.04; white-space: nowrap; }}
.tc {{ position: absolute; right: 172px; padding: 0 12px; background: rgba(10,10,10,0.7); font: 40px 'VT', monospace; color: var(--white); }}
</style></head><body>{bg}
  {logo}{hud}
  <div class="ctr" style="top:{L['ttl']}px"><div class="q">DAH NAIK MOTOR<br><b>PUN KENA TARIK?!</b></div></div>
  <div class="chip" style="top:{L['chip']}px"><div class="no">#5</div><div class="tx"><small>PERCUBAAN LARI</small>Dah naik motor!</div></div>
  <div class="stp" style="left:{sx}px; top:{sy}px">GAGAL</div>
  <div class="ctr" style="top:{L['card']}px"><div class="card"><span class="k">Muscle release di Urban:</span><span class="v">“Tak siap,<br>tak boleh balik”</span></div></div>
  {tc}
</body></html>"""


def main(src, assets, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T).resize((W, 1920), Image.LANCZOS)
    fr = fr.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    fr = ImageEnhance.Contrast(ImageEnhance.Color(fr).enhance(0.92)).enhance(1.08)
    canvas = Image.new("RGB", (W, H)); canvas.paste(fr, (0, L["oy"]))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    head = np.zeros((H, W), bool)
    for x0, y0, x1, y1 in HEADS:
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
    print("wrote", out, "overlap px with heads", int((alpha & head).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:6])

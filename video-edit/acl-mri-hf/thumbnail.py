"""TikTok covers for "Suspek ACL? Perlu MRI / X-ray dulu?", in the video's radiology-viewer look (graphite panels, teal
corner brackets, teal MRI / amber X-ray, Outfit + Space Mono, the same SVG knee scans): 1080x1440 (3:4, the clinic's usual
cover) and 1080x1920 (9:16; key text inside the centre 3:4 band y 240-1680).
Photo: WA0043 @ 0.533 s, the clearest smile in the takes (FaceLandmarker mouthSmile 0.45, eyes open), Urban logo on the scrubs.
Rendered as HTML with Playwright (../tidur-posisi-hf/shot.js). The overlay is rendered again on a transparent background and
checked against the MediaPipe head mask of the photo (overlap must be 0 px).
usage: python thumbnail.py VID-20261210-WA0043.mp4 selfie_multiclass.tflite <assets_dir> <work_dir> out.jpg [34|916]
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
import knees  # noqa: E402
from render_short import HeadSeg  # noqa: E402

W, T, SCALE = 1080, 0.533, 1.8
FACE_SRC = (385, 590)                 # face centre in the 720x1280 frame (landmark box 328-442 x 515-666)
LAYOUTS = {
    "34": dict(H=1440, face=(540, 880), shade=(0, 640), chip=60, ttl=142, sub=432, tiles=640, card=1150, logo=None, foot=None),
    "916": dict(H=1920, face=(540, 1090), shade=(150, 850), chip=256, ttl=340, sub=630, tiles=850, card=1370, logo=72, foot=1716),
}
CORN = '<i class="cb tl"></i><i class="cb tr"></i><i class="cb bl"></i><i class="cb br"></i>'
CHECK = '<svg viewBox="0 0 24 24" width="46" height="46"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#070B10" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def grab(src, t):
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")


def page(L, assets, photo, overlay_only, head):
    H = L["H"]; s0, s1 = L["shade"]
    tw, th = 220, 270
    tl_x, tr_x = head[0] - 34 - tw, head[2] + 34
    logo = (f'<div class="logo" style="top:{L["logo"]}px"><img src="{assets}/logo_urban.png"></div>' if L["logo"] is not None else "")
    foot = (f'<div class="ctr" style="top:{L["foot"]}px"><div class="wa"><b>WHATSAPP</b>017-800 8083</div></div>'
            f'<div class="ctr" style="top:{L["foot"] + 100}px"><div class="loc">URBAN SPORTS &amp; REHAB CENTRE · MOUNT AUSTIN, JB</div></div>' if L["foot"] else "")
    bg = "" if overlay_only else f"""
  <img id="ph" src="{photo}"><div id="shade"></div><div id="grid"></div>"""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: 'Outfit'; src: url('{assets}/fonts/Outfit-var.woff2') format('woff2'); font-weight: 100 900; }}
@font-face {{ font-family: 'Space Mono'; src: url('{assets}/fonts/SpaceMono-Bold.woff2') format('woff2'); font-weight: 700; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else '#070B10'}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#shade {{ position: absolute; left: 0; right: 0; top: 0; height: {s1}px;
          background: linear-gradient(to bottom, rgba(7,11,16,0.96) 0px, rgba(7,11,16,0.92) {s0 + int((s1 - s0) * 0.55)}px, rgba(7,11,16,0) {s1}px); }}
#grid {{ position: absolute; left: 0; right: 0; top: 0; height: {s1}px; opacity: 0.6;
         background: repeating-linear-gradient(90deg, rgba(57,243,208,0.06) 0 1px, transparent 1px 60px), repeating-linear-gradient(0deg, rgba(57,243,208,0.06) 0 1px, transparent 1px 60px);
         -webkit-mask-image: linear-gradient(to bottom, #000 40%, transparent); }}
.ctr {{ position: absolute; left: 70px; width: 940px; text-align: center; }}
.chip {{ display: inline-block; padding: 8px 26px 6px; border-radius: 14px; background: #FF5C6C; color: #070B10; font: 700 40px 'Space Mono', monospace; letter-spacing: 0.02em; }}
.t1 {{ font: 900 96px Outfit, sans-serif; color: #EAF6FF; line-height: 1.0; }}
.t2 {{ font: 900 170px Outfit, sans-serif; line-height: 0.95; letter-spacing: -0.01em; white-space: nowrap; }}
.t2 .m {{ color: #39F3D0; text-shadow: 0 0 40px rgba(57,243,208,0.45); }} .t2 .x {{ color: #FFB547; text-shadow: 0 0 40px rgba(255,181,71,0.4); }}
.t2 .s {{ color: #EAF6FF; opacity: 0.8; font-size: 110px; margin: 0 8px; vertical-align: 18px; }}
.sub {{ font: 800 62px Outfit, sans-serif; color: #EAF6FF; }}
.tile {{ position: absolute; width: {tw}px; }}
.tile .img {{ position: relative; height: {th - 70}px; border-radius: 16px; overflow: hidden; border: 2px solid rgba(143,166,186,0.45); background: #000; }}
.tile .lab {{ margin-top: 8px; padding: 6px 0 4px; border-radius: 12px; background: rgba(7,11,16,0.9); text-align: center; font: 900 40px Outfit, sans-serif; line-height: 1.05; }}
.pan {{ position: relative; display: inline-flex; align-items: center; gap: 22px; padding: 22px 34px 24px 24px; border-radius: 24px; background: rgba(9,15,22,0.94);
        border: 2px solid rgba(57,243,208,0.4); box-shadow: 0 20px 50px rgba(0,0,0,0.5); text-align: left; }}
.cb {{ position: absolute; width: 30px; height: 30px; border: 0 solid #39F3D0; }}
.cb.tl {{ left: -9px; top: -9px; border-left-width: 5px; border-top-width: 5px; border-top-left-radius: 9px; }}
.cb.tr {{ right: -9px; top: -9px; border-right-width: 5px; border-top-width: 5px; border-top-right-radius: 9px; }}
.cb.bl {{ left: -9px; bottom: -9px; border-left-width: 5px; border-bottom-width: 5px; border-bottom-left-radius: 9px; }}
.cb.br {{ right: -9px; bottom: -9px; border-right-width: 5px; border-bottom-width: 5px; border-bottom-right-radius: 9px; }}
.ok {{ width: 84px; height: 84px; border-radius: 50%; background: #39F3D0; display: flex; align-items: center; justify-content: center; flex: none; }}
.pan b {{ display: block; font: 900 64px Outfit, sans-serif; color: #39F3D0; line-height: 1.0; }}
.pan span {{ font: 800 42px Outfit, sans-serif; color: #EAF6FF; }}
.logo {{ position: absolute; left: {W // 2 - 62}px; width: 124px; height: 124px; border-radius: 28px; background: #fff; border: 3px solid #39F3D0;
         display: flex; align-items: center; justify-content: center; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }}
.logo img {{ width: 104px; height: 104px; }}
.wa {{ display: inline-block; padding: 14px 36px 12px; border-radius: 999px; background: #FFB547; color: #070B10; font: 900 52px Outfit, sans-serif; }}
.wa b {{ font: 700 32px 'Space Mono', monospace; margin-right: 14px; }}
.loc {{ display: inline-block; white-space: nowrap; padding: 6px 18px; border-radius: 12px; background: rgba(7,11,16,0.86); font: 700 28px 'Space Mono', monospace; color: #EAF6FF; }}
</style></head><body>{bg}
  {logo}
  <div class="ctr" style="top:{L['chip']}px"><div class="chip">SUSPEK KECEDERAAN ACL?</div></div>
  <div class="ctr" style="top:{L['ttl']}px"><div class="t1">Perlu buat</div></div>
  <div class="ctr" style="top:{L['ttl'] + 104}px"><div class="t2"><span class="m">MRI</span><span class="s">/</span><span class="x">X-RAY</span></div></div>
  <div class="ctr" style="top:{L['sub']}px"><div class="sub">dulu sebelum rehab?</div></div>
  <div class="tile" style="left:{tl_x}px; top:{L['tiles']}px"><div class="img">{knees.mri('cm')}</div><div class="lab" style="color:#39F3D0">MRI</div></div>
  <div class="tile" style="left:{tr_x}px; top:{L['tiles']}px"><div class="img">{knees.xray('cx')}</div><div class="lab" style="color:#FFB547">X-RAY</div></div>
  <div class="ctr" style="top:{L['card']}px"><div class="pan">{CORN}<div class="ok">{CHECK}</div><div><b>TAK SEMESTINYA!</b><span>fisio boleh assess dulu</span></div></div></div>
  {foot}
</body></html>"""


def main(src, model, assets, work, out, fmt="34"):
    L = LAYOUTS[fmt]; H = L["H"]; os.makedirs(work, exist_ok=True)
    fr = grab(src, T)
    ph = fr.resize((int(fr.width * SCALE), int(fr.height * SCALE)), Image.LANCZOS)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2.4, percent=80, threshold=2))
    ph = ImageEnhance.Contrast(ImageEnhance.Color(ph).enhance(1.05)).enhance(1.05)
    ox = int(L["face"][0] - FACE_SRC[0] * SCALE); oy = int(L["face"][1] - FACE_SRC[1] * SCALE)
    ox = min(0, max(W - ph.width, ox)); oy = min(0, max(H - ph.height, oy))
    canvas = Image.new("RGB", (W, H), (7, 11, 16)); canvas.paste(ph, (ox, oy))
    photo = os.path.join(work, f"photo_{fmt}.png"); canvas.save(photo)
    # head mask first, so the scan tiles can sit beside the head
    seg = HeadSeg(model)
    fx, fy = L["face"]; x0, y0 = max(0, fx - 380), max(0, fy - 440)
    sub = canvas.crop((x0, y0, min(W, x0 + 760), min(H, y0 + 760)))
    head = np.zeros((H, W), bool); head[y0:y0 + sub.height, x0:x0 + sub.width] = seg.head_mask(sub)
    hy = np.where(head.any(1))[0]; hx = np.where(head.any(0))[0]
    hb = (int(hx.min()), int(hy.min()), int(hx.max()), int(hy.max()))
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{fmt}_{kind}.html")
        open(html, "w").write(page(L, os.path.abspath(assets), os.path.abspath(photo), kind == "over", hb))
        png = os.path.join(work, f"cover_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js"), html, png, str(W), str(H)] + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=94)
    alpha = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    print("wrote", out, "head box", hb, "overlap px", int((alpha & head).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:7])

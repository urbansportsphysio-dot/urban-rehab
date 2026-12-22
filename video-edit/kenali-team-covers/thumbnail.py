"""TikTok / Reels covers for two "Behind the scenes" staff intro videos (already edited by the client).

Source: Drive folder 1097_So_gzGHM3YeCy9XX17RPe8kWGKcI ("Roshini video").
- WA0032 (720x1280, 52.8 s), "EP.01": Roshni introduces therapist Encik Amirul (3 years as a sports therapist). They
  cover knee, ankle, shoulder, back and neck pain, and end waving "Okey, bye!".
- WA0033 (576x1024, 29.2 s): "Pernah mesej Urban tak? Kalau pernah, mesti kenal saya." Roshni, Patient Care &
  Operations Executive, handles questions, bookings and follow-ups.

Both videos already carry burned-in captions, so each cover's main panel is placed over the caption band (checked by
eye on every cover). Nothing may sit on a head: the head mask is hair + face skin (selfie_multiclass.tflite) on the final
canvas, also grown by 30 px; both must be 0 px.

Photos (frames scored with face landmarks/blendshapes: smile, eyes open, facing the camera, sharpness):
- A, WA0032 at 51.567 s: Amirul smile 0.88 and Roshni smile 0.97, both waving, eyes open, no "URBAN / EP.01" top tag.
- B, WA0033 at 29.033 s: Roshni smile 0.77, blink 0.08, the sharpest frame of her end smile ("Jangan malu-malu, eh!"),
  pointing.
They are scaled straight from the originals with lanczos (no re-encode), plus a mild unsharp mask.

Look: a shared "Behind the scenes" series look, picking up the lime of the videos' own titles:
- palette: navy #0E1B3D, lime #C8F03C, white;
- font: Montserrat 800/900.

usage: python thumbnail.py <video.mp4> <A|B> <assets_dir (fonts/, logo_urban.png)> <selfie_multiclass.tflite> <work_dir> out.jpg <34|916>
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
W = 1080
NV, LM = "#0E1B3D", "#C8F03C"
COVERS = {
    # t: frame; zoom on the 1080x1920 fit; hx/hy: where the heads' centre goes; tag/panel/brand: tops
    "A": dict(t=51.567, L={"34": dict(H=1440, zoom=1.45, hx=530, hy=400, tag=58, panel=930, brand=None),
                           "916": dict(H=1920, zoom=1.30, hx=530, hy=660, tag=262, panel=1130, brand=1722)}),
    "B": dict(t=29.033, L={"34": dict(H=1440, zoom=1.30, hx=540, hy=450, tag=50, panel=1010, brand=None),
                           "916": dict(H=1920, zoom=1.20, hx=540, hy=640, tag=262, panel=1110, brand=1722)}),
}


def body(cid):
    if cid == "A":
        return ("BEHIND THE SCENES · <b>EP.01</b>",
                '<div class="a">KENALI</div><div class="b">TERAPIS KAMI!</div>'
                '<div class="c"><span class="ch">&#128075; Encik Amirul</span><span class="ch dk">Senior Sports Therapist</span></div>'
                '<div class="d">Sakit lutut · buku lali · bahu · belakang · leher</div>')
    return ("BEHIND THE SCENES · <b>URBAN</b>",
            '<div class="a">PERNAH MESEJ</div><div class="b">URBAN? &#128172;</div>'
            '<div class="c"><span class="ch">&#128075; Ini Roshni yang balas!</span></div>'
            '<div class="d">Patient Care &amp; Operations Executive</div>')


def grab(src, t, scale):
    w, h = int(W * scale), int(1920 * scale)
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", f"scale={w}:{h}:flags=lanczos",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
    im = Image.open(io.BytesIO(b)).convert("RGB")
    im = im.filter(ImageFilter.UnsharpMask(radius=2.0, percent=70, threshold=2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.06)).enhance(1.04)


def head_mask(img, model):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=model), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def grow(mask, px):
    return np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * px + 1))) > 0


def page(cid, L, assets, photo, overlay_only):
    H = L["H"]
    tag, main = body(cid)
    fnt = "".join(f"@font-face {{ font-family: 'MS'; src: url('{assets}/fonts/montserrat-latin-{w}-normal.woff2') format('woff2'); font-weight: {w}; }}"
                  for w in (700, 800, 900))
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    brand = (f'<div id="brand" style="top:{L["brand"]}px"><span class="pl"><img src="{assets}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>') if L["brand"] else ""
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fnt}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else NV}; font-family: 'MS', sans-serif; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(14,27,61,0.35) 0%, rgba(14,27,61,0) 14%, rgba(14,27,61,0) 55%,
        rgba(14,27,61,0.55) 78%, rgba(14,27,61,0.9) 100%); }}
#tg {{ position: absolute; left: 0; right: 0; top: {L["tag"]}px; text-align: center; }}
#tg span {{ display: inline-flex; align-items: center; gap: 14px; padding: 14px 28px 12px; border-radius: 999px; background: {NV}; color: #fff;
            font-weight: 900; font-size: 34px; line-height: 1; letter-spacing: 0.06em; box-shadow: 0 10px 26px rgba(0,0,0,0.35); }}
#tg span:before {{ content: ""; width: 16px; height: 16px; border-radius: 50%; background: #FF4D4D; box-shadow: 0 0 0 5px rgba(255,77,77,0.3); }}
#tg b {{ color: {LM}; }}
#pn {{ position: absolute; left: 20px; right: 20px; top: {L["panel"]}px; padding: 30px 34px 32px; border-radius: 30px; background: linear-gradient(180deg, #14275A 0%, {NV} 100%);
       border: 5px solid {LM}; text-align: center; color: #fff; box-shadow: 0 24px 50px rgba(0,0,0,0.5); }}
#pn .a {{ font-weight: 900; font-size: 74px; line-height: 1; letter-spacing: 0.01em; white-space: nowrap; }}
#pn .b {{ font-weight: 900; font-size: 98px; line-height: 1.02; color: {LM}; white-space: nowrap; margin-top: 4px; }}
#pn .c {{ margin-top: 22px; display: flex; justify-content: center; flex-wrap: wrap; gap: 12px; }}
#pn .ch {{ display: inline-block; padding: 12px 22px 10px; border-radius: 14px; background: #fff; color: {NV}; font-weight: 900; font-size: 36px; line-height: 1;
           white-space: nowrap; }}
#pn .ch.dk {{ background: {LM}; }}
#pn .d {{ margin-top: 18px; font-weight: 700; font-size: 32px; line-height: 1.2; color: #DDE3F0; white-space: nowrap; }}
#brand {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; gap: 14px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 22px 10px; border-radius: 999px; background: #fff; color: {NV};
              font-weight: 900; font-size: 28px; line-height: 1; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 42px; height: 42px; }}
#brand .wa {{ background: #128C3E; color: #fff; }}
</style></head><body>{bg}
  <div id="tg"><span>{tag}</span></div>
  <div id="pn">{main}</div>
  {brand}
</body></html>"""


def main(src, cid, assets, model, work, out, fmt="34"):
    C = COVERS[cid]; L = C["L"][fmt]; H = L["H"]; Z = L["zoom"]; os.makedirs(work, exist_ok=True)
    base = grab(src, C["t"], 1.0)
    hm = head_mask(base, model); yy, xx = np.nonzero(hm[:1300])       # heads only (ignore anything low in the frame)
    hx, hy = (xx.min() + xx.max()) / 2, (yy.min() + yy.max()) / 2
    big = grab(src, C["t"], Z)
    ox = int(np.clip(L["hx"] - hx * Z, W - big.width, 0)); oy = int(np.clip(L["hy"] - hy * Z, H - big.height, 0))
    canvas = Image.new("RGB", (W, H)); canvas.paste(big, (ox, oy))
    photo = os.path.join(work, f"photo_{cid}_{fmt}.png"); canvas.save(photo)
    head = head_mask(canvas, model); zone = grow(head, 30)
    ys, xs = np.nonzero(head)
    print("head box", xs.min(), xs.max(), ys.min(), ys.max())
    shots = {}
    for kind in ("full", "over"):
        html = os.path.join(work, f"cover_{cid}_{fmt}_{kind}.html")
        open(html, "w").write(page(cid, L, os.path.abspath(assets), os.path.abspath(photo), kind == "over"))
        png = os.path.join(work, f"cover_{cid}_{fmt}_{kind}.png")
        subprocess.run(["node", os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js"), html, png, str(W), str(H)]
                       + (["transparent"] if kind == "over" else []), check=True)
        shots[kind] = Image.open(png)
    shots["full"].convert("RGB").save(out, quality=97, subsampling=0)
    a = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
    print("wrote", out, "| head overlap", int((a & head).sum()), "+30px", int((a & zone).sum()))


if __name__ == "__main__":
    main(*sys.argv[1:8])

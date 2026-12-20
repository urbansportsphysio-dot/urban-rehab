"""TikTok / Reels covers for the 10 Healing Mic shorts in format 2 ("Studio Pop") look: black tag pill, white and yellow
tilted stickers, ink-stroked white sub line, black name plate with a yellow underline, Inter Display Black.

Sizes per short:
- 34:  1080x1440 (3:4, the clinic's usual TikTok cover)
- 916: 1080x1920 (9:16; key text inside the centre 3:4 band y 240-1680, brand + WhatsApp pills under the stack)

Photo: the 4K HLG original (IMG_9814 / IMG_9815) at the chosen timeline time, scaled to 1080x1920 with lanczos and the
same light lift as the videos (contrast 1.06, saturation 1.10), no sharpening. Frames were picked from each short's own
pieces with face-landmark blendshapes (mouth closed or smiling, eyes open) plus face sharpness and stillness.

Layout follows the head: the 3:4 crop puts the top of the head near y 110, and the sticker stack starts 40 px under the
lowest head pixel (hair + face skin, selfie_multiclass). The overlay is rendered again on a transparent background and
checked against the head mask plus a 30 px margin (must be 0 px). Only mask blobs that touch a face found by the face
landmarker count as heads, because the banner posters behind them contain people too.

usage: python covers_v2.py <out_dir> [ids...]      (paths below point at the session scratchpad)
"""
import io, json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
S = "/tmp/claude-0/s/957686053644/scratchpad"
SRC = os.path.join(S, "dl", "v13", "podcast sports therapist")
ASSETS = os.path.join(S, "hf", "v13", "assets")
MODEL = os.path.join(S, "models", "selfie_multiclass.tflite")
SHOT = os.path.join(HERE, "..", "tidur-posisi-hf", "shot.js")
OFF = 31443 / 30                       # IMG_9815 starts here in the joined timeline
W = 1080
INK, YEL, GRN, RED, BLU, WH = "#0B1220", "#FFD23F", "#1FA64A", "#E5484D", "#2563EB", "#FFFFFF"

# t: joined-timeline time of the photo; l1 (white sticker), l2 (yellow sticker), sub (white line)
COVERS = {
    "01_bola": dict(t=268.073, l1="DULU NAK JADI", l2="PEMAIN BOLA", sub="Sekarang tolong atlet pulih"),
    "02_lifestyle": dict(t=342.53, l1="DAH MULA BERSUKAN?", l2="KENA TAHU NI!", sub="Bila nak push, bila nak stop"),
    "03_coach": dict(t=509.337, l1="COACH VS", l2="SPORTS THERAPIST", sub="Siapa tentukan bila boleh main balik?"),
    "04_cedera": dict(t=687.303, l1="THERAPIST PUN", l2="BOLEH CEDERA!", sub="Kisah ankle terseliuh di padang"),
    "05_student": dict(t=770.083, l1="NASIHAT UNTUK STUDENT", l2="MASTER OTOT DULU!", sub="Kenal otot, baru faham sakit"),
    "06_mesin": dict(t=880.833, l1="JANGAN BERGANTUNG", l2="PADA MESIN!", sub="Hands-on & exercise lagi penting"),
    "07_massage": dict(t=1047.7, l1="FUNGSI SPORT MASSAGE", l2="KURANG RISIKO INJURY", sub="Buat setiap 2 minggu - 1 bulan"),
    "08_acl": dict(t=1164.217, l1="LEPAS OPERATION ACL", l2="DAH MAIN BADMINTON!", sub="1 tahun rehab konsisten di Urban"),
    "09_giveup": dict(t=1352.903, l1="PERNAH RASA", l2="NAK GIVE UP?", sub="Ini yang buat Amirul terus semangat"),
    "10_rapid": dict(t=1610.327, l1="RAPID FIRE", l2="NASI LEMAK / ROTI CANAI?", sub="6 soalan, jawab laju!"),
}
PLATE = {k: v for k, v in (("01_bola", "KENAPA JADI SPORTS THERAPIST?"), ("02_lifestyle", "RAMAI DAH MULA BERSUKAN"),
                           ("03_coach", "COACH VS SPORTS THERAPIST"), ("04_cedera", "KISAH DI PADANG BOLA"),
                           ("05_student", "NASIHAT UNTUK STUDENT"), ("06_mesin", "PESANAN SPORTS THERAPIST"),
                           ("07_massage", "FUNGSI SPORT MASSAGE"), ("08_acl", "PESAKIT ACL PERTAMA SAYA"),
                           ("09_giveup", "PERNAH RASA NAK GIVE UP?"), ("10_rapid", "RAPID FIRE BERSAMA AMIRUL"))}


def font(px):
    return ImageFont.truetype(os.path.join(ASSETS, "fonts", "InterDisplay-Black.otf"), px)


def fit(text, px, width, minpx=40):
    while px > minpx and font(px).getlength(text) > width:
        px -= 2
    return px


def grab(t):
    src, ts = (os.path.join(SRC, "IMG_9814.MOV"), t) if t < OFF else (os.path.join(SRC, "IMG_9815.MOV"), t - OFF)
    b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{ts:.3f}", "-i", src, "-frames:v", "1",
                        "-vf", "scale=1080:1920:flags=lanczos,eq=contrast=1.06:saturation=1.10",
                        "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(b)).convert("RGB")


def head_mask(img):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
        base_options=BaseOptions(model_asset_path=MODEL), output_category_mask=True))
    m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img))).category_mask.numpy_view().squeeze()
    return np.isin(m, [1, 3])


def real_heads(img, mask):
    """Keep only the mask blobs that touch a face found by the face landmarker (drops people in the banner posters)."""
    import cv2, mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    lm = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=os.path.join(S, "models", "face_landmarker.task")), num_faces=4, min_face_detection_confidence=0.3, min_face_presence_confidence=0.3))
    r = lm.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.asarray(img)))
    h, w = mask.shape; keep = np.zeros_like(mask)
    n, lab = cv2.connectedComponents(mask.astype(np.uint8))
    area = np.bincount(lab.ravel())
    for k in range(1, n):                           # big blobs are the guests even when a face is turned away
        if area[k] > 0.012 * h * w:
            keep |= lab == k
    for f in r.face_landmarks:
        xs = [int(l.x * w) for l in f]; ys = [int(l.y * h) for l in f]
        if (max(xs) - min(xs)) < 0.06 * w:          # tiny faces = posters / background
            continue
        box = lab[max(0, min(ys)):max(ys), max(0, min(xs)):max(xs)]
        for k in np.unique(box[box > 0]):
            keep |= lab == k
    return keep, len(r.face_landmarks)


def grow(mask, px):
    return np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * px + 1))) > 0


def page(fmt, H, oy, st, v, plate, photo, overlay_only, bx=44):
    f1 = fit(v["l1"], 84, 900); f2 = fit(v["l2"], 108, 900); fs = fit(v["sub"], 46, 940, 30); ft = fit(f"HEALING MIC · {plate}", 30, 880, 22)
    fnt = " ".join(f"@font-face {{ font-family: '{fa}'; src: url('{ASSETS}/fonts/{f}') format('opentype'); font-weight: {w}; }}"
                   for fa, f, w in (("IDB", "InterDisplay-Black.otf", 900), ("IDX", "InterDisplay-ExtraBold.otf", 800), ("IB", "Inter-Bold.otf", 700)))
    bg = "" if overlay_only else f'<img id="ph" src="{photo}"><div id="vig"></div>'
    badge = f'<img id="bd" style="left:{bx}px" src="{ASSETS}/healing_mic.png">' if (fmt == "34" and bx is not None) else ""
    brand = ("" if fmt == "34" else
             f'<div id="brand"><span class="pl"><img src="{ASSETS}/logo_urban.png">Urban Sports &amp; Rehab Centre</span>'
             f'<span class="pl wa">WhatsApp 017-800 8083</span></div>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
{fnt}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {'transparent' if overlay_only else INK}; }}
#ph {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}   /* photo is already cropped to the canvas */
#vig {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(11,18,32,0.35) 0%, rgba(11,18,32,0) 16%,
        rgba(11,18,32,0) 40%, rgba(11,18,32,0.5) 75%, rgba(11,18,32,0.8) 100%); }}
#bd {{ position: absolute; left: 44px; top: 44px; width: 120px; height: 120px; border-radius: 50%;
       box-shadow: 0 0 0 5px #fff, 0 10px 24px rgba(0,0,0,0.45); }}
#st {{ position: absolute; left: 40px; width: 1000px; top: {st}px; display: flex; flex-direction: column; align-items: center; }}
.tg {{ display: inline-flex; align-items: center; gap: 12px; padding: 13px 24px 12px; border-radius: 32px; background: rgba(11,18,32,0.94);
       font: 900 {ft}px/1 'IDB'; letter-spacing: 0.05em; color: #fff; white-space: nowrap; box-shadow: 0 10px 24px rgba(0,0,0,0.35); }}
.tg i {{ width: 16px; height: 16px; border-radius: 50%; background: {RED}; }}
.tg em {{ font-style: normal; color: {YEL}; }}
.sk {{ display: inline-block; border-radius: 22px; font-family: 'IDB'; font-weight: 900; line-height: 1; color: {INK}; white-space: nowrap;
       box-shadow: 0 14px 30px rgba(0,0,0,0.45); }}
.s1 {{ margin-top: 26px; background: #fff; font-size: {f1}px; padding: 18px 30px 14px; transform: rotate(-2deg); }}
.s2 {{ margin-top: 16px; background: {YEL}; font-size: {f2}px; padding: 20px 34px 16px; transform: rotate(1.6deg); }}
.sb {{ margin-top: 30px; font: 800 {fs}px/1.15 'IDX'; color: #fff; paint-order: stroke fill; -webkit-text-stroke: 10px {INK};
       text-shadow: 0 6px 0 rgba(0,0,0,0.35); white-space: nowrap; }}
.nm {{ margin-top: 26px; padding: 16px 30px 14px; border-radius: 16px; background: rgba(11,18,32,0.94); text-align: left;
       box-shadow: 0 12px 26px rgba(0,0,0,0.4); }}
.nm .n {{ font: 900 40px/1 'IDB'; color: #fff; }}
.nm .u {{ margin-top: 9px; height: 6px; border-radius: 3px; background: {YEL}; }}
.nm .r {{ margin-top: 9px; font: 900 22px/1 'IDB'; letter-spacing: 0.14em; color: {YEL}; }}
#brand {{ position: absolute; left: 0; right: 0; top: 1560px; display: flex; justify-content: center; gap: 18px; }}
#brand .pl {{ display: flex; align-items: center; gap: 10px; padding: 12px 24px 10px; border-radius: 999px; background: #fff; color: {INK};
              font: 800 32px/1 'IDX'; white-space: nowrap; box-shadow: 0 8px 20px rgba(0,0,0,0.35); }}
#brand .pl img {{ width: 46px; height: 46px; }}
#brand .wa {{ background: {GRN}; color: #fff; }}
</style></head><body>{bg}{badge}
  <div id="st">
    <span class="tg"><i></i><em>HEALING MIC</em> · {plate}</span>
    <span class="sk s1">{v['l1']}</span>
    <span class="sk s2">{v['l2']}</span>
    <div class="sb">{v['sub']}</div>
    <div class="nm"><div class="n">AMIRUL AKMAL</div><div class="u"></div><div class="r">SPORTS THERAPIST</div></div>
  </div>
  {brand}
</body></html>"""


def make(sid, out_dir, work):
    v = COVERS[sid]; fr = grab(v["t"]); head0, nf = real_heads(fr, head_mask(fr))
    ys = np.where(head0.any(1))[0]; ht, hbm = int(ys.min()), int(ys.max())
    res = {}
    for fmt, H in (("34", 1440), ("916", 1920)):
        oy = 0 if fmt == "916" else int(np.clip(110 - ht, H - 1920, 0))
        canvas = Image.new("RGB", (W, H)); canvas.paste(fr, (0, oy))
        photo = os.path.join(work, f"{sid}_photo_{fmt}.png"); canvas.save(photo)
        raw = head_mask(canvas); head, _ = real_heads(canvas, raw); zone = grow(head, 30)
        st = hbm + oy + 40
        bx = next((x for x in (44, W - 164) if not zone[14:194, max(0, x - 30):x + 150].any()), None)   # badge corner clear of heads
        shots = {}
        for kind in ("full", "over"):
            html = os.path.join(work, f"{sid}_{fmt}_{kind}.html")
            open(html, "w").write(page(fmt, H, oy, st, v, PLATE[sid], photo, kind == "over", bx))
            png = os.path.join(work, f"{sid}_{fmt}_{kind}.png")
            subprocess.run(["node", SHOT, html, png, str(W), str(H)] + (["transparent"] if kind == "over" else []), check=True)
            shots[kind] = Image.open(png)
        out = os.path.join(out_dir, f"HealingMic_Short_{sid}_cover_{fmt}.jpg")
        shots["full"].convert("RGB").save(out, quality=97, subsampling=0)
        a = np.asarray(shots["over"].convert("RGBA").getchannel("A")) > 40
        ay = np.where(a.any(1))[0]
        stack_bottom = int(ay.max()) if fmt == "34" else int(np.where(a[:1540].any(1))[0].max())
        res[fmt] = dict(badge=bx, oy=oy, stack_top=st, stack_bottom=stack_bottom, faces=nf, head=int((a & head).sum()), head30=int((a & zone).sum()),
                        any_mask=int((a & raw).sum()))
    print(sid, json.dumps(res))
    return res


if __name__ == "__main__":
    out_dir = os.path.abspath(sys.argv[1]); work = os.path.join(out_dir, "work"); os.makedirs(work, exist_ok=True)
    for sid in (sys.argv[2:] or sorted(COVERS)):
        make(sid, out_dir, work)

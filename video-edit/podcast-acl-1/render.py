"""The Healing Mic, ACL clip (v2, short cut): render frames + kinetic captions + motion graphics + SFX + music.

usage: python render.py <raw_dir> <broll_dir> <build_dir> <aligned.json> <faces.json> <out.mp4> [--final]
  default = PREVIEW 540x960 + watermark;  --final = 1080x1920

Layout rules (client feedback: graphics big & clear, never on faces):
  * talking-head framing puts the face on the upper third (FACE_Y), so the TOP BAND (y <= 0.28H)
    is always above the head -> overlay graphics live there.
  * the biggest graphics are full-screen BEATS over a blurred background (no face visible).
  * kinetic captions sit at 0.64-0.76H (chest), name tags at 0.585H.
Captions come from forced-aligned SOURCE words mapped through edl.json (exact text + timing).
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

FINAL = "--final" in sys.argv
W, H = (1080, 1920) if FINAL else (540, 960)
FPS = 30
END_CARD = 3.8
WHATSAPP = "017-800 8083"
URBAN_LOGO, URBAN_CROP = os.path.join(HERE, "assets", "logo_src.jpg"), (145, 155, 1070, 1030)
MIC_LOGO = os.path.join(HERE, "assets", "healing_mic_logo.jpg")

FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FX = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
FBOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
# palette from The Healing Mic logo
MIC_BLUE, MIC_GREEN = (16, 78, 140), (58, 164, 54)
NAVY, YELLOW, RED, WHITE, BLACK = (10, 28, 54), (255, 210, 63), (232, 52, 52), (255, 255, 255), (0, 0, 0)
GREY = (190, 196, 206)
BAND_GREEN, BAND_BLUE, BAND_BLACK = (52, 180, 80), (36, 104, 224), (28, 28, 32)
WA_GREEN = (37, 211, 102)

PEOPLE = {"P": ("PUGANESHESWARY", "Senior Physiotherapist"), "Y": ("YAMUNA", "Principal Physiotherapist")}
def region(t):  # single handheld shot: Pugan close-up -> two-shot (Yamuna left) -> Yamuna close-up
    return "P" if t < 17.2 else ("TWO" if t < 50.6 else "Y")
DEFAULT_FACE = {"P": (0.62, 0.36), "TWO": (0.32, 0.42), "Y": (0.31, 0.46)}
TIGHT = {"P": 1.22, "TWO": 1.2, "Y": 1.22}
FACE_Y = 0.40  # where the face sits vertically in the output frame

CAP_FIX = [("acs", 0.92, "ACL"), ("booster", 62.85, "BOSU"), ("resisted", 49.15, "resistance"),
           ("resisted", 53.93, "resistance"), ("resist", 52.27, "resistance"), ("the", 52.55, None),
           ("you", 116.04, "YouTube"), ("a", 68.31, None), ("i", 0.28, "I"), ("i", 45.85, "I"), ("i", 28.25, "I"),
           ("i", 116.44, "I")]
EMPH = {"acl": (RED, WHITE), "surgery": (RED, WHITE), "myself": (YELLOW, NAVY), "fit": (YELLOW, NAVY),
        "rehab": (MIC_GREEN, WHITE), "misconception": (RED, WHITE), "10": (YELLOW, NAVY), "new": (MIC_GREEN, WHITE),
        "challenging": (MIC_GREEN, WHITE), "green": (BAND_GREEN, WHITE), "blue": (BAND_BLUE, WHITE),
        "black": (BAND_BLACK, WHITE), "bosu": (YELLOW, NAVY), "home": (RED, WHITE), "upgrading": (MIC_GREEN, WHITE),
        "modifying": (YELLOW, NAVY), "professional": (MIC_GREEN, WHITE), "youtube": (RED, WHITE),
        "strengthen": (YELLOW, NAVY), "never": (YELLOW, NAVY)}
FILLERS = {"uh", "um"}


def ease_out_back(x, s=1.7):
    x = min(max(x, 0), 1) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def ease_out(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3


def px(v):
    return int(round(v * W))


_fc = {}
def font(p, s):
    return _fc.setdefault((p, s), ImageFont.truetype(p, s))


_cache = {}
def cached(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


# ---------------------------------------------------------------- graphic elements
def shadowed(img, r=0.008, op=0.45):
    sh = img.getchannel("A").filter(ImageFilter.GaussianBlur(px(r)))
    out = Image.new("RGBA", (img.width + px(r) * 2, img.height + px(r) * 3), (0, 0, 0, 0))
    s = Image.new("RGBA", img.size, (0, 0, 0, 0)); s.putalpha(sh.point(lambda v: int(v * op)))
    out.alpha_composite(s, (px(r), px(r) * 2)); out.alpha_composite(img, (px(r), px(r)))
    return out


def chip(text, size, bg, fg, icon=None, width=None, pad=(0.04, 0.022)):
    """Big rounded label. icon: 'check' | 'x' | 'up' | None"""
    def mk():
        f = font(FB, px(size)); l, t, r, b = f.getbbox(text)
        th = b - t; pw, ph = px(pad[0]), px(pad[1]); ic = int(th * 1.15) if icon else 0
        gap = int(th * 0.45) if icon else 0
        w = width and px(width) or (r - l + 2 * pw + ic + gap)
        h = th + 2 * ph
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.03), fill=bg)
        x0 = (w - (r - l + ic + gap)) // 2
        if icon:
            cy, s = h / 2, ic; lw = max(3, s // 6); cx = x0
            fgc = fg
            if icon == "check":
                d.line([(cx + s * .1, cy), (cx + s * .38, cy + s * .3), (cx + s * .92, cy - s * .32)], fill=fgc, width=lw, joint="curve")
            elif icon == "x":
                d.line([(cx + s * .12, cy - s * .38), (cx + s * .88, cy + s * .38)], fill=fgc, width=lw)
                d.line([(cx + s * .12, cy + s * .38), (cx + s * .88, cy - s * .38)], fill=fgc, width=lw)
            elif icon == "up":
                d.polygon([(cx + s * .5, cy - s * .45), (cx + s * .95, cy + s * .05), (cx + s * .05, cy + s * .05)], fill=fgc)
                d.rectangle([cx + s * .32, cy, cx + s * .68, cy + s * .45], fill=fgc)
            elif icon == "loop":
                d.arc([cx + s * .05, cy - s * .45, cx + s * .95, cy + s * .45], 30, 330, fill=fgc, width=lw)
                d.polygon([(cx + s * .95, cy - s * .05), (cx + s * .72, cy - s * .3), (cx + s * .98, cy - s * .38)], fill=fgc)
        d.text((x0 + ic + gap - l, ph - t), text, font=f, fill=fg)
        return shadowed(img)
    return cached(("chip", text, size, bg, fg, icon, width, pad), mk)


def title(text, size, fg, stroke=0.012):
    def mk():
        f = font(FB, px(size)); sw = px(stroke)
        l, t, r, b = f.getbbox(text, stroke_width=sw)
        img = Image.new("RGBA", (r - l + 4, b - t + 4), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((2 - l, 2 - t), text, font=f, fill=fg, stroke_width=sw, stroke_fill=BLACK)
        return shadowed(img, 0.006, 0.5)
    return cached(("title", text, size, fg, stroke), mk)


def plain(text, size, fg, fnt=FBOLD):
    def mk():
        f = font(fnt, px(size)); l, t, r, b = f.getbbox(text)
        img = Image.new("RGBA", (r - l + 4, b - t + 4), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((2 - l, 2 - t), text, font=f, fill=fg)
        return img
    return cached(("plain", text, size, fg, fnt), mk)


def name_tag(name, sub):
    def mk():
        fn, fs = font(FB, px(0.056)), font(FBOLD, px(0.033))
        nl, nt, nr, nb = fn.getbbox(name); sl, st, sr, sb = fs.getbbox(sub)
        pad, bar = px(0.028), px(0.016)
        w = max(nr - nl, sr - sl) + 2 * pad + bar; h = (nb - nt) + (sb - st) + 2 * pad + px(0.014)
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.02), fill=(255, 255, 255, 248))
        d.rounded_rectangle([0, 0, bar * 2, h - 1], radius=px(0.02), fill=MIC_GREEN); d.rectangle([bar, 0, bar * 2, h - 1], fill=(255, 255, 255, 248))
        d.text((bar + pad - nl, pad - nt), name, font=fn, fill=MIC_BLUE)
        d.text((bar + pad - sl, pad + (nb - nt) + px(0.014) - st), sub, font=fs, fill=(70, 90, 110))
        return shadowed(img)
    return cached(("tag", name, sub), mk)


def stamp(text, col=RED):
    def mk():
        return chip(text, 0.085, col, WHITE, icon="x", pad=(0.045, 0.026)).rotate(-5, expand=True, resample=Image.BICUBIC)
    return cached(("stamp", text, col), mk)


def mic_badge(size):
    def mk():
        im = Image.open(MIC_LOGO).convert("RGB")
        s = min(im.size); im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2))
        im = im.resize((px(size), px(size)), Image.LANCZOS).convert("RGBA")
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([0, 0, im.width - 1, im.height - 1], fill=255)
        im.putalpha(m)
        return shadowed(im, 0.006, 0.35)
    return cached(("mic", size), mk)


def place(frame, img, cx, cy, scale=1.0, alpha=1.0, anchor="center"):
    if scale <= 0.01 or alpha <= 0.01:
        return
    if abs(scale - 1) > 1e-3:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.BILINEAR)
    if alpha < 0.999:
        img = img.copy(); img.putalpha(img.getchannel("A").point(lambda v: int(v * alpha)))
    x, y = (int(cx - img.width / 2), int(cy - img.height / 2)) if anchor == "center" else \
        ((int(cx), int(cy - img.height / 2)) if anchor == "left" else (int(cx), int(cy)))
    frame.alpha_composite(img, (max(x, 0), max(y, 0)), (max(-x, 0), max(-y, 0)))


def pop(t, t0, d=0.22):
    return ease_out_back((t - t0) / d)


def env(t, a, b, fi=0.18, fo=0.15):
    if t < a or t >= b:
        return None
    return min((t - a) / fi, 1.0), min((b - t) / fo, 1.0)


def blur_bg(img, dark=0.55):
    small = img.resize((W // 8, H // 8), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3))
    big = small.resize((W, H), Image.BILINEAR)
    return Image.blend(big, Image.new("RGB", (W, H), (8, 18, 34)), dark)


# ---------------------------------------------------------------- captions (kinetic, reference style)
def build_words(aligned, segs):
    src = json.load(open(aligned)); fixes = {}
    for w0, t0, rep in CAP_FIX:
        c = [i for i, w in enumerate(src) if w["s"] is not None and w["w"].lower().strip(".,") == w0 and abs(w["s"] - t0) < 0.3]
        if c:
            fixes[c[0]] = rep
    out = []
    for seg in segs:
        for i, w in enumerate(src):
            if w["s"] is None or w["w"].lower().strip(".,") in FILLERS:
                continue
            if w["s"] >= seg["src_in"] - 0.02 and w["e"] <= seg["src_in"] + seg["frames"] / FPS + 0.04:
                txt = fixes.get(i, w["w"].strip())
                if txt is None:
                    continue
                os_ = seg["out_start"] + w["s"] - seg["src_in"]
                out.append({"w": txt, "s": round(os_, 3), "e": round(os_ + w["e"] - w["s"], 3), "src": w["s"], "seg": seg["id"]})
    return sorted(out, key=lambda x: x["s"])


def chunk_captions(words):
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        txt = " ".join(x["w"] for x in cur)
        newp = nxt is not None and nxt["seg"].split(".")[0] != w["seg"].split(".")[0]
        if nxt is None or newp or len(cur) >= 4 or len(txt) >= 20 or nxt["s"] - w["e"] > 0.25 or w["w"].lower() in EMPH and len(cur) >= 2:
            chunks.append(cur); cur = []
    res = []
    for i, c in enumerate(chunks):
        end = c[-1]["e"] + 0.3
        if i + 1 < len(chunks):
            end = min(end, chunks[i + 1][0]["s"])
        res.append({"words": c, "s": c[0]["s"], "e": max(end, c[-1]["e"])})
    return res


def word_img(txt):
    key = txt.lower().strip(",.?")
    def mk():
        if key in EMPH:
            bg, fg = EMPH[key]
            f = font(FB, px(0.088)); l, t, r, b = f.getbbox(txt)
            pw, ph = px(0.018), px(0.01)
            img = Image.new("RGBA", (r - l + 2 * pw, b - t + 2 * ph), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
            d.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=px(0.014), fill=bg)
            d.text((pw - l, ph - t), txt, font=f, fill=fg)
            return shadowed(img, 0.006, 0.5)
        f = font(FB, px(0.072)); sw = px(0.008); l, t, r, b = f.getbbox(txt, stroke_width=sw)
        img = Image.new("RGBA", (r - l + 4, b - t + 4), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((2 - l, 2 - t), txt, font=f, fill=WHITE, stroke_width=sw, stroke_fill=BLACK)
        return shadowed(img, 0.006, 0.5)
    return cached(("w", txt), mk)


def layout_chunk(c):
    """word positions (x, y centre) for a chunk, wrapped into lines, centred at CAP_Y"""
    if "lay" in c:
        return c["lay"]
    imgs = [word_img(w["w"]) for w in c["words"]]
    gap, maxw = px(0.018), W * 0.86
    lines, cur, cw = [], [], 0
    for k, im in enumerate(imgs):
        if cur and cw + gap + im.width > maxw:
            lines.append(cur); cur, cw = [], 0
        cw += (gap if cur else 0) + im.width; cur.append(k)
    lines.append(cur)
    lh = [max(imgs[k].height for k in ln) for ln in lines]
    total = sum(lh) - px(0.01) * (len(lines) - 1)
    y = H * 0.70 - total / 2; pos = {}
    for ln, h in zip(lines, lh):
        lw = sum(imgs[k].width for k in ln) + gap * (len(ln) - 1); x = (W - lw) / 2
        for k in ln:
            pos[k] = (x + imgs[k].width / 2, y + h / 2); x += imgs[k].width + gap
        y += h - px(0.01)
    c["lay"] = (imgs, pos)
    return c["lay"]


# ---------------------------------------------------------------- video io
class Reader:
    def __init__(self, path, start, n):
        pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                        "stream=width,height:stream_side_data=rotation", "-of", "json", path],
                                       capture_output=True, text=True).stdout)["streams"][0]
        self.w, self.h = pr["width"], pr["height"]
        if any(abs(sd.get("rotation", 0)) == 90 for sd in pr.get("side_data_list", [])):
            self.w, self.h = self.h, self.w  # ffmpeg auto-rotates phone clips on decode
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", path, "-t", f"{n / FPS + 0.5:.3f}",
                                   "-vf", f"fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.last = None

    def next(self):
        buf = self.p.stdout.read(self.w * self.h * 3)
        if len(buf) == self.w * self.h * 3:
            self.last = Image.frombuffer("RGB", (self.w, self.h), buf, "raw", "RGB", 0, 1)
        return self.last

    def close(self):
        self.p.stdout.close(); self.p.kill()


def framed(img, zoom, focus, face_y=FACE_Y):
    iw, ih = img.size
    tgt = W / H
    cw, ch = (ih * tgt, ih) if iw / ih > tgt else (iw, iw / tgt)
    cw, ch = cw / zoom, ch / zoom
    x0 = min(max(focus[0] * iw - cw / 2, 0), iw - cw)
    y0 = min(max(focus[1] * ih - face_y * ch, 0), ih - ch)
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def landscape_framed(img, push=0.0):
    """landscape clip: blurred cover background + full-width foreground in the middle band"""
    bg = blur_bg(framed(img, 1.0, (0.5, 0.5), 0.5), 0.45)
    fw = W; fh = int(img.height * fw / img.width)
    z = 1 + push
    fg = img.resize((int(fw * z), int(fh * z)), Image.BICUBIC).crop((int(fw * (z - 1) / 2), int(fh * (z - 1) / 2), int(fw * (z - 1) / 2) + fw, int(fh * (z - 1) / 2) + fh))
    bg.paste(fg, (0, int(H * 0.465 - fh / 2)))
    return bg


def face_for(seg, faces):
    if region(seg["src_in"]) == "TWO":
        return None
    good = [f for f in faces.get(seg["id"], []) if 0.25 < f[1] < 0.62 and f[2] > 0.14]
    return (good[0][0], good[0][1]) if good else None


# ---------------------------------------------------------------- main
def main(raw, broll, build, aligned, faces_path, out_path):
    edl = json.load(open(os.path.join(HERE, "edl.json")))
    tl = json.load(open(os.path.join(build, "timeline.json"))); segs = tl["segments"]
    faces = json.load(open(faces_path))
    words = build_words(aligned, segs); caps = chunk_captions(words)
    gstart = lambda g: min(s["out_start"] for s in segs if s["id"].split(".")[0] == g)
    gend = lambda g: max(s["out_end"] for s in segs if s["id"].split(".")[0] == g)

    def A(src_t, txt=None):
        c = [w for w in words if txt is None or w["w"].lower().strip(".,?") == txt.lower()]
        w = min(c, key=lambda w: abs(w["src"] - src_t)); assert abs(w["src"] - src_t) < 0.6, (src_t, txt, w)
        return w["s"]

    # framing plan
    last_face, flip, plan = dict(DEFAULT_FACE), {}, []
    for s in segs:
        reg = region(s["src_in"]); f = face_for(s, faces)
        if f:
            last_face[reg] = f
        k = flip.get(reg, 0); flip[reg] = k + 1
        z = TIGHT[reg] if k % 2 else 1.0
        if s["id"].startswith("H1"):
            z = (1.04, 1.18)
        elif s["id"].startswith("H2"):
            z = 1.28
        elif s["id"] == "B2b.1":
            z = 1.0
        plan.append((s, z, last_face[reg]))

    voice_end = tl["frames"] / FPS
    total_frames = tl["frames"] + int(END_CARD * FPS); T_END = total_frames / FPS
    body_t = gstart("B1a"); end_card_t = voice_end - 0.1

    # ---- anchors
    t_fit = A(121.66, "fit"); t_rehab = A(5.72, "rehab"); t_mis = A(16.7, "misconception")
    t_ptag, t_ytag = A(4.76, "people"), A(19.9, "because")
    t_10, t_keep = A(26.18, "10"), A(28.3, "keep")
    t_new, t_chal = A(39.77, "new"), A(41.87, "challenging")
    t_noband, t_band = A(48.57, "without"), A(52.27)
    t_green, t_blue, t_black, t_bosu, t_home = A(54.79, "green"), A(59.39, "blue"), A(61.13, "black"), A(62.85), A(64.59, "home")
    t_upg, t_mod = A(68.45, "upgrading"), A(74.65, "modifying")
    t_pro, t_not, t_home2, t_yt = A(107.54, "professional"), A(114.6, "not"), A(115.3, "home"), A(116.04)

    # ---- visual modes (output-time windows)
    MODES = [  # (t0, t1, kind, clip, clip_src_start)
        (gstart("B3"), gend("B3"), "blur_aroll", None, 0),
        (gstart("B4a"), gend("B4b"), "vert", "VID-20261109-WA0004.mp4", 0.3),
        (gstart("B5b"), gend("B5c"), "vert", "VID-20261109-WA0002.mp4", 0.4),
        (gstart("B5d"), gend("B5e") + 0.55, "blur_broll", "VID-20261109-WA0002.mp4", 3.0),
        (t_not - 0.05, voice_end, "blur_aroll", None, 0),
    ]

    cues = [(0.0, "impact", 0.40), (A(0.92), "pop", 0.10), (gstart("H2a") - 0.28, "whoosh", 0.16), (t_fit, "impact", 0.22),
            (body_t - 0.3, "whoosh", 0.18), (t_ptag - 0.05, "swoosh", 0.12), (t_rehab, "pop", 0.14), (t_mis, "impact", 0.14),
            (t_ytag - 0.05, "swoosh", 0.12), (t_10, "pop", 0.15), (t_keep, "tick", 0.12), (t_new, "tick", 0.15),
            (t_chal, "tick", 0.15), (t_noband, "pop", 0.13), (t_band, "pop", 0.13), (t_green, "tick", 0.16),
            (t_blue, "tick", 0.16), (t_black, "tick", 0.16), (t_bosu, "ding", 0.12), (t_home, "impact", 0.16),
            (t_upg, "pop", 0.15), (t_mod, "pop", 0.15), (t_pro, "ding", 0.12), (t_home2, "impact", 0.12), (t_yt, "impact", 0.2),
            (end_card_t - 0.3, "whoosh", 0.18), (end_card_t + 0.35, "ding", 0.10)]
    for t0, t1, kind, clip, _ in MODES:
        cues.append((t0 - 0.22, "swoosh", 0.10))

    # ---- audio
    import soundfile as sf
    voice, sr = sf.read(os.path.join(build, "voice.wav"), dtype="float32")
    voice = voice / (np.max(np.abs(voice)) + 1e-9) * 0.5
    mix = np.zeros(int(T_END * sr) + sr, np.float32); mix[:len(voice)] += voice
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * sr))
        mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    bed = MUSIC.duck(MUSIC.generate(T_END, body_t), voice, floor_db=-16.0)
    mix[:len(bed)] += bed * 0.11
    mix = mix[:int(T_END * sr)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), sr)

    # ---- end card assets
    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    urban_img = ul.resize((px(0.30), int(px(0.30) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")

    tmp_video = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "17" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp_video], stdin=subprocess.PIPE)
    rng = np.random.default_rng(3)
    readers = {}
    pi, left, rd, last = -1, 0, None, None
    for fn in range(total_frames):
        t = fn / FPS
        if fn < tl["frames"]:
            if left == 0:
                if rd:
                    rd.close()
                pi += 1; s, z, foc = plan[pi]
                rd = Reader(os.path.join(raw, edl["aroll"]), s["src_in"], s["frames"]); left = s["frames"]
            src = rd.next(); left -= 1
            prog = 1 - left / s["frames"]
            zz = z[0] + (z[1] - z[0]) * ease_out(prog) if isinstance(z, tuple) else z * (1 + 0.02 * prog)
            fo = foc
            if t < 0.22:
                a = (1 - t / 0.22) * 0.012; fo = (foc[0] + rng.uniform(-a, a), foc[1] + rng.uniform(-a, a))
            base = framed(src, zz, fo)
            for k, (t0, t1, kind, clip, cs) in enumerate(MODES):
                if t0 <= t < t1:
                    if kind == "blur_aroll":
                        base = blur_bg(base)
                    else:
                        if k not in readers:
                            readers[k] = Reader(os.path.join(broll, clip), cs, int((t1 - t0) * FPS) + 2)
                        bf = readers[k].next(); p = (t - t0) / max(t1 - t0, 0.1)
                        if kind == "land":
                            base = landscape_framed(bf, 0.05 * p)
                        elif kind == "vert":
                            base = framed(bf, 1.0, (0.5, 0.5), 0.5)
                        else:
                            base = blur_bg(framed(bf, 1.05, (0.5, 0.5), 0.5), 0.5)
                    break
            last = base; frame = base.convert("RGBA")
        else:
            frame = last.convert("RGBA")

        if body_t - 0.02 <= t < body_t + 0.2:
            frame.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - (t - body_t + 0.02) / 0.22)))))

        TOP1, TOP2 = H * 0.125, H * 0.215  # top-band rows (above the head)
        # ---- HOOK
        e = env(t, 0, gstart("H2a"), 0.12, 0.08)
        if e:
            place(frame, chip("AFTER ACL SURGERY", 0.05, RED, WHITE), W / 2, TOP1 - H * 0.01, pop(t, 0), e[1])
            place(frame, title("CAN I REHAB ALONE?", 0.083, YELLOW), W / 2, TOP2, pop(t, 0.25), e[1])
        e = env(t, gstart("H2a"), body_t, 0.12, 0.06)
        if e:
            place(frame, title("ARE YOU", 0.08, WHITE), W / 2, TOP1 - H * 0.01, pop(t, gstart("H2a")), e[1])
            place(frame, title("FIT TO DO IT?", 0.105, YELLOW), W / 2, TOP2, pop(t, t_fit - 0.1), e[1])

        # ---- name tags (just above captions)
        for who, t0 in (("P", t_ptag), ("Y", t_ytag)):
            e = env(t, t0 - 0.05, t0 + 2.6, 0.3, 0.25)
            if e:
                img = name_tag(*PEOPLE[who]); x = -img.width + (px(0.045) + img.width) * ease_out(e[0])
                place(frame, img, x, H * 0.565, 1, e[1], anchor="left")

        # ---- B1/B2: myth
        e = env(t, t_rehab, gend("B2a"), 0.2, 0.12)
        if e:
            if t < t_mis:
                place(frame, chip("REHAB = JUST EXERCISE?", 0.058, WHITE, MIC_BLUE), W / 2, TOP1 + H * 0.03, pop(t, t_rehab), e[1])
            else:
                place(frame, stamp("MISCONCEPTION"), W / 2, TOP1 + H * 0.03, 1.35 - 0.35 * ease_out((t - t_mis) / 0.14), e[1] * ease_out((t - t_mis) / 0.08))

        # ---- B3 beat: exercise on repeat (full-screen, blurred bg)
        e = env(t, gstart("B3"), gend("B3"), 0.2, 0.12)
        if e:
            place(frame, chip("JUST EXERCISE", 0.06, GREY, NAVY), W / 2, H * 0.17, pop(t, gstart("B3")), e[1])
            if t >= t_10:
                place(frame, title("SAME 10", 0.16, WHITE, 0.014), W / 2, H * 0.31, pop(t, t_10), e[1])
                place(frame, title("EXERCISES", 0.09, WHITE, 0.012), W / 2, H * 0.405, pop(t, t_10 + 0.1), e[1])
            if t >= t_keep:
                place(frame, chip("ON REPEAT", 0.06, YELLOW, NAVY, icon="loop"), W / 2, H * 0.515, pop(t, t_keep), e[1])

        # ---- B4: rehab centre b-roll (landscape, top band free)
        e = env(t, gstart("B4a"), gend("B4b"), 0.2, 0.15)
        if e:
            hdr = "AT A REHAB CENTRE" if t < t_new else "EVERY SESSION:"
            place(frame, chip(hdr, 0.056, MIC_BLUE, WHITE), W / 2, H * 0.095, pop(t, gstart("B4a") if t < t_new else t_new), e[1])
            if t >= t_new:
                place(frame, chip("NEW EXERCISES", 0.058, MIC_GREEN, WHITE, icon="check"), W / 2, H * 0.172, pop(t, t_new), e[1])
            if t >= t_chal:
                place(frame, chip("MORE CHALLENGING", 0.058, MIC_GREEN, WHITE, icon="up"), W / 2, H * 0.247, pop(t, t_chal), e[1])

        # ---- B5a: day 1 no band (A-roll, top band)
        e = env(t, t_noband, gend("B5a") + 0.05, 0.2, 0.1)
        if e:
            place(frame, chip("DAY 1: NO BAND", 0.062, GREY, NAVY), W / 2, TOP1 + H * 0.03, pop(t, t_noband), e[1])
        # ---- B5b/c: band b-roll
        e = env(t, t_band, gend("B5c"), 0.2, 0.1)
        if e:
            col, txt = (BAND_GREEN, "GREEN BAND") if t >= t_green else (MIC_BLUE, "+ RESISTANCE BAND")
            place(frame, chip(txt, 0.05, col, WHITE), W / 2, H * 0.058, pop(t, t_green if t >= t_green else t_band), e[1])
        # ---- B5d/e beat: progression ladder (full-screen)
        e = env(t, gstart("B5d"), gend("B5e") + 0.55, 0.2, 0.12)
        if e:
            place(frame, chip("LEVEL UP", 0.055, YELLOW, NAVY, icon="up"), W / 2, H * 0.085, pop(t, gstart("B5d")), e[1])
            steps = [("GREEN BAND", BAND_GREEN, WHITE, gstart("B5d")), ("BLUE BAND", BAND_BLUE, WHITE, t_blue),
                     ("BLACK BAND", BAND_BLACK, WHITE, t_black), ("BOSU BALL", YELLOW, NAVY, t_bosu)]
            dim = 1 - 0.65 * ease_out((t - t_home) / 0.2) if t >= t_home else 1
            for k, (lab, bg, fg, tk) in enumerate(steps):
                if t >= tk:
                    y = H * (0.53 - 0.105 * k); x = W / 2 + (k - 1.5) * px(0.035)
                    place(frame, chip(lab, 0.062, bg, fg, width=0.74), x, y, pop(t, tk), e[1] * dim)
            if t >= t_home:
                place(frame, stamp("NOT AT HOME"), W / 2, H * 0.34, 1.35 - 0.35 * ease_out((t - t_home) / 0.14), e[1] * ease_out((t - t_home) / 0.08))

        # ---- B6: upgrade / modify (A-roll, top band)
        e = env(t, t_upg, gend("B6c") + 0.1, 0.2, 0.15)
        if e:
            place(frame, chip("ALWAYS UPGRADING", 0.058, MIC_GREEN, WHITE, icon="up"), W / 2, TOP1 - H * 0.005, pop(t, t_upg), e[1])
            if t >= t_mod:
                place(frame, chip("ALWAYS MODIFYING", 0.058, YELLOW, NAVY, icon="check"), W / 2, TOP2 + H * 0.005, pop(t, t_mod), e[1])

        # ---- B8: professional (A-roll top band) -> YouTube beat
        e = env(t, t_pro, t_not, 0.2, 0.1)
        if e:
            place(frame, chip("PROFESSIONAL", 0.066, MIC_GREEN, WHITE, icon="check"), W / 2, TOP1 - H * 0.005, pop(t, t_pro), e[1])
            place(frame, chip("REHAB PHYSIO", 0.066, MIC_BLUE, WHITE), W / 2, TOP2 + H * 0.005, pop(t, t_pro + 0.25), e[1])
        e = env(t, t_not - 0.05, end_card_t, 0.15, 0.1)
        if e:
            place(frame, chip("PROFESSIONAL REHAB PHYSIO", 0.05, MIC_GREEN, WHITE, icon="check"), W / 2, H * 0.17, 1, e[1])
            if t >= t_home2:
                place(frame, stamp("AT HOME"), W / 2, H * 0.32, 1.35 - 0.35 * ease_out((t - t_home2) / 0.14), e[1] * ease_out((t - t_home2) / 0.08))
            if t >= t_yt:
                place(frame, stamp("YOUTUBE"), W / 2, H * 0.47, 1.35 - 0.35 * ease_out((t - t_yt) / 0.14), e[1] * ease_out((t - t_yt) / 0.08))

        # ---- kinetic captions
        if t < end_card_t:
            for c in caps:
                if c["s"] <= t < c["e"]:
                    imgs, pos = layout_chunk(c)
                    for k, w in enumerate(c["words"]):
                        if w["s"] <= t + 0.02:
                            place(frame, imgs[k], pos[k][0], pos[k][1], 0.6 + 0.4 * ease_out_back((t - w["s"]) / 0.12))
                    break

        # ---- brand badge
        if t < end_card_t:
            place(frame, mic_badge(0.15), px(0.035), px(0.035), 1, 1, anchor="topleft")

        # ---- end card
        if t >= end_card_t:
            p = t - end_card_t
            rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
            if rad < math.hypot(W, H) * 0.55:
                m = Image.new("L", (W, H), 0)
                ImageDraw.Draw(m).ellipse([W / 2 - rad, H / 2 - rad, W / 2 + rad, H / 2 + rad], fill=255)
                frame.paste(Image.new("RGBA", (W, H), logo_bg + (255,)), (0, 0), m)
            else:
                frame = Image.new("RGBA", (W, H), logo_bg + (255,))
            place(frame, mic_badge(0.58), W / 2, H * 0.25, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
            place(frame, plain("by", 0.032, (110, 120, 135)), W / 2, H * 0.43, 1, ease_out((p - 0.4) / 0.3))
            place(frame, urban_img, W / 2, H * 0.505, 1, ease_out((p - 0.45) / 0.3))
            place(frame, plain("Full episode on YouTube", 0.042, NAVY, FB), W / 2, H * 0.615, 1, ease_out((p - 0.7) / 0.3))
            pulse = 1 + 0.035 * math.sin(max(p - 1.3, 0) * 5.5)
            place(frame, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.705, pop(t, end_card_t + 0.9, 0.35) * pulse)
            place(frame, plain("Book your session now", 0.036, (90, 105, 120)), W / 2, H * 0.775, 1, ease_out((p - 1.2) / 0.3))

        d = ImageDraw.Draw(frame)
        d.rectangle([0, 0, int(W * t / T_END), max(3, px(0.007))], fill=MIC_GREEN + (255,))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), FB)
            place(frame, wm, W - px(0.04) - wm.width, H - px(0.06), anchor="topleft")
        ff.stdin.write(frame.convert("RGB").tobytes())
    rd.close()
    for r in readers.values():
        r.close()
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp_video, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", "48000", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest",
                    "-movflags", "+faststart", out_path], check=True)
    json.dump([{"t": round(t, 2), "sfx": n} for t, n, g in sorted(cues)], open(os.path.join(build, "sfx_cues.json"), "w"), indent=0)
    json.dump([{"s": c["s"], "e": c["e"], "text": " ".join(w["w"] for w in c["words"])} for c in caps], open(os.path.join(build, "captions.json"), "w"), indent=0)
    print("wrote", out_path, f"{T_END:.2f}s", f"{W}x{H}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:6])

"""Stage 3: render video (frames + captions + motion graphics + SFX) from the built voice track.

usage: python render.py <raw_dir> <build_dir> <out.mp4> [--final]
  default  = PREVIEW: 540x960, fast encode, "PREVIEW" watermark
  --final  = 1080x1920, high quality, no watermark

Everything time-based is anchored to WORDS in build/words.json (output timeline), so
re-cutting edl.json + re-running build_audio.py keeps captions/graphics/SFX in sync.
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FINAL = "--final" in sys.argv
W, H = (1080, 1920) if FINAL else (540, 960)
FPS = 30
END_CARD = 4.2  # seconds appended after the last word (time to read the WhatsApp number)
WHATSAPP = "017-800 8083"
LOGO = os.path.join(HERE, "assets", "logo_src.jpg")
LOGO_CROP = (145, 155, 1070, 1030)  # trims the scan border off the supplied logo
WA_GREEN = (37, 211, 102)

FONT_BLACK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FONT_XBOLD = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
FONT_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"

# brand-ish palette (shirt trim cyan + navy); tweak here
CYAN = (25, 195, 230)
NAVY = (10, 28, 54)
YELLOW = (255, 210, 63)
RED = (240, 58, 58)
GREEN = (43, 213, 118)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# ---------------------------------------------------------------- shot plan
# per A-roll segment: (zoom_start, zoom_end); alternate framing hides jump cuts
ZOOM = {"H1": (1.10, 1.30), "H2": (1.45, 1.52), "I1": (1.0, 1.04), "I2": (1.22, 1.24), "I3": (1.0, 1.02),
        "S1": (1.12, 1.16), "S2": (1.35, 1.38), "V1": (1.0, 1.03), "V2b": (1.25, 1.28), "V3a": (1.0, 1.0),
        "V3b": (1.15, 1.15), "T1": (1.12, 1.15), "T2": (1.0, 1.04), "T3": (1.45, 1.5), "C1": (1.0, 1.05),
        "C2a": (1.2, 1.22), "C2b": (1.32, 1.36), "E1": (1.0, 1.03)}
FOCUS = (0.5, 0.46)  # face position in the A-roll frame (x, y as fraction)

# caption text fixes: whisper hears "I" for "saya" on some cuts (checked against full-context pass)
CAPTION_FIX = {("I", "datang"): "saya", ("I", "dah"): "saya"}
DROP_SHORT = {"so", "dia"}  # <0.12 s tokens at cut boundaries = whisper prior, not speech
KEY_COLOUR = {"SAKIT": RED, "TERUK": RED, "TURUN": GREEN, "BEZA": GREEN, "PERUBAHAN": GREEN, "BAGUS": GREEN,
              "PUAS": GREEN, "HATI": GREEN, "AMIRUL": CYAN, "VIJAY": CYAN, "URBAN": CYAN, "SPORTS": CYAN,
              "5": YELLOW, "2": YELLOW, "HAPPY": YELLOW, "REHAT": YELLOW, "EXERCISE": YELLOW}


def ease_out_back(x, s=1.8):
    x = min(max(x, 0), 1) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def ease_out(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3


def px(v):
    return int(round(v * W))


_font_cache = {}


def font(path, size):
    k = (path, size)
    if k not in _font_cache:
        _font_cache[k] = ImageFont.truetype(path, size)
    return _font_cache[k]


# ---------------------------------------------------------------- words / captions
def load_words(build):
    raw = json.load(open(os.path.join(build, "words.json")))
    words = []
    for w in raw:
        txt = w["w"].strip()
        if txt.lower().strip(".,") in DROP_SHORT and w["e"] - w["s"] < 0.12:
            continue
        if txt.startswith("-") and words:  # dekat -dekat -> dekat-dekat
            words[-1]["w"] += txt
            words[-1]["e"] = w["e"]
            continue
        words.append({"w": txt, "s": w["s"], "e": w["e"]})
    for i in range(len(words) - 1):
        key = (words[i]["w"].strip(".,"), words[i + 1]["w"].strip(".,"))
        if key in CAPTION_FIX:
            words[i]["w"] = CAPTION_FIX[key]
    for w in words:
        w["w"] = w["w"].replace("hatilah", "hati lah")
    return words


def find(words, text, occ=1):
    n = 0
    for w in words:
        if w["w"].lower().strip(".,") == text.lower():
            n += 1
            if n == occ:
                return w
    raise KeyError(f"anchor word '{text}' #{occ} not found")


def chunk_captions(words):
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        txt = " ".join(x["w"] for x in cur)
        brk = (nxt is None or len(cur) >= 3 or len(txt) >= 15 or w["w"][-1] in ".,?!"
               or (nxt and nxt["s"] - w["e"] > 0.25))
        if brk:
            chunks.append(cur)
            cur = []
    out = []
    for i, c in enumerate(chunks):
        end = c[-1]["e"] + 0.25
        if i + 1 < len(chunks):
            end = min(end, chunks[i + 1][0]["s"])
        out.append({"words": c, "s": c[0]["s"], "e": max(end, c[-1]["e"])})
    return out


_cap_cache = {}


def caption_img(chunk_i, chunk, active):
    key = (chunk_i, active)
    if key in _cap_cache:
        return _cap_cache[key]
    size = px(0.074)
    toks = [w["w"].upper().strip(",.") for w in chunk["words"]]
    while True:
        f = font(FONT_BLACK, size)
        sw = max(2, px(0.0095))
        space = f.getlength(" ")
        widths = [f.getlength(t) for t in toks]
        total = sum(widths) + space * (len(toks) - 1) + 2 * sw
        if total <= W * 0.88 or size < px(0.045):
            break
        size -= 2
    asc, desc = f.getmetrics()
    img = Image.new("RGBA", (int(total) + 4, asc + desc + 2 * sw + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x = sw + 2
    for i, t in enumerate(toks):
        col = KEY_COLOUR.get(t, WHITE)
        if i == active:
            col = YELLOW if col == WHITE else col
        d.text((x, sw + 2), t, font=f, fill=col, stroke_width=sw, stroke_fill=BLACK)
        x += widths[i] + space
    # soft drop shadow
    sh = img.getchannel("A").filter(ImageFilter.GaussianBlur(px(0.006)))
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0))
    shadow.putalpha(sh.point(lambda v: v * 0.55))
    base = Image.new("RGBA", (img.width, img.height + px(0.006)), (0, 0, 0, 0))
    base.alpha_composite(shadow, (0, px(0.006)))
    base.alpha_composite(img, (0, 0))
    _cap_cache[key] = base
    return base


# ---------------------------------------------------------------- drawing helpers
_el_cache = {}


def pill(text, fnt, size, fg, bg, pad=(0.035, 0.016), radius=None):
    key = ("pill", text, fnt, size, fg, bg, pad)
    if key in _el_cache:
        return _el_cache[key]
    f = font(fnt, px(size))
    l, t, r, b = f.getbbox(text)
    pw, ph = px(pad[0]), px(pad[1])
    img = Image.new("RGBA", (r - l + 2 * pw, b - t + 2 * ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=radius or img.height // 2, fill=bg)
    d.text((pw - l, ph - t), text, font=f, fill=fg)
    _el_cache[key] = img
    return img


def text_block(text, fnt, size, fg, stroke=0.0, stroke_fill=BLACK):
    key = ("txt", text, fnt, size, fg, stroke)
    if key in _el_cache:
        return _el_cache[key]
    f = font(fnt, px(size))
    sw = px(stroke)
    l, t, r, b = f.getbbox(text, stroke_width=sw)
    img = Image.new("RGBA", (r - l + 4, b - t + 4), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((2 - l, 2 - t), text, font=f, fill=fg, stroke_width=sw, stroke_fill=stroke_fill)
    _el_cache[key] = img
    return img


def star_img(size, col):
    key = ("star", size, col)
    if key in _el_cache:
        return _el_cache[key]
    s = px(size)
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    cx = cy = s / 2
    pts = []
    for i in range(10):
        r = s * 0.48 if i % 2 == 0 else s * 0.2
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d = ImageDraw.Draw(img)
    d.polygon(pts, fill=col, outline=BLACK, width=max(2, s // 18))
    _el_cache[key] = img
    return img


def check_row(text, size):
    key = ("check", text, size)
    if key in _el_cache:
        return _el_cache[key]
    f = font(FONT_XBOLD, px(size))
    l, t, r, b = f.getbbox(text)
    box = px(size * 1.25)
    gap = px(0.022)
    pad = px(0.02)
    img = Image.new("RGBA", (box + gap + (r - l) + 2 * pad, max(box, b - t) + 2 * pad), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=px(0.02), fill=(255, 255, 255, 240))
    by = (img.height - box) // 2
    d.rounded_rectangle([pad, by, pad + box, by + box], radius=px(0.012), fill=GREEN)
    lw = max(3, box // 7)
    d.line([(pad + box * 0.22, by + box * 0.52), (pad + box * 0.42, by + box * 0.72), (pad + box * 0.8, by + box * 0.3)],
           fill=WHITE, width=lw, joint="curve")
    d.text((pad + box + gap - l, (img.height - (b - t)) // 2 - t), text, font=f, fill=NAVY)
    _el_cache[key] = img
    return img


def lower_third(name, sub):
    key = ("l3", name, sub)
    if key in _el_cache:
        return _el_cache[key]
    fn = font(FONT_BLACK, px(0.064))
    fs = font(FONT_BOLD, px(0.032))
    nl, nt, nr, nb = fn.getbbox(name)
    sl, st, sr, sb = fs.getbbox(sub)
    pad = px(0.03)
    bar = px(0.014)
    w = max(nr - nl, sr - sl) + 2 * pad + bar
    h = (nb - nt) + (sb - st) + pad * 2 + px(0.018)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.018), fill=(255, 255, 255, 245))
    d.rectangle([0, 0, bar, h], fill=CYAN)
    d.text((bar + pad - nl, pad - nt), name, font=fn, fill=NAVY)
    d.text((bar + pad - sl, pad + (nb - nt) + px(0.018) - st), sub, font=fs, fill=(70, 90, 110))
    _el_cache[key] = img
    return img


def badge(big, small, col):
    key = ("badge", big, small, col)
    if key in _el_cache:
        return _el_cache[key]
    s = px(0.25)
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([0, 0, s - 1, s - 1], fill=col, outline=WHITE, width=px(0.01))
    fb = font(FONT_BLACK, px(0.105))
    fsm = font(FONT_BLACK, px(0.036))
    l, t, r, b = fb.getbbox(big)
    d.text(((s - (r - l)) / 2 - l, s * 0.40 - (b - t) / 2 - t), big, font=fb, fill=NAVY)
    l, t, r, b = fsm.getbbox(small)
    d.text(((s - (r - l)) / 2 - l, s * 0.72 - (b - t) / 2 - t), small, font=fsm, fill=NAVY)
    _el_cache[key] = img
    return img


def place(frame, img, cx, cy, scale=1.0, alpha=1.0, anchor="center"):
    """Composite img onto frame. cx, cy in pixels."""
    if scale <= 0.01 or alpha <= 0.01:
        return
    if abs(scale - 1) > 1e-3:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.BILINEAR)
    if alpha < 0.999:
        img = img.copy()
        img.putalpha(img.getchannel("A").point(lambda v: int(v * alpha)))
    if anchor == "center":
        x, y = int(cx - img.width / 2), int(cy - img.height / 2)
    elif anchor == "left":
        x, y = int(cx), int(cy - img.height / 2)
    else:
        x, y = int(cx), int(cy)
    frame.alpha_composite(img, (max(x, 0), max(y, 0)), (max(-x, 0), max(-y, 0)))


def env(t, t_in, t_out, fade_in=0.18, fade_out=0.15):
    """0..1 in-progress and 0..1 alpha for an element visible on [t_in, t_out)."""
    if t < t_in or t >= t_out:
        return None
    pin = (t - t_in) / fade_in
    pout = (t_out - t) / fade_out
    return min(pin, 1.0), min(pout, 1.0)


# ---------------------------------------------------------------- video sources
class Reader:
    def __init__(self, path, start, nframes, vf=None):
        probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                "stream=width,height", "-of", "csv=p=0", path], capture_output=True, text=True).stdout
        self.w, self.h = map(int, probe.strip().split(","))
        self.n = nframes
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", path, "-t",
                                   f"{nframes / FPS + 0.5:.3f}", "-vf", f"fps={FPS}", "-f", "rawvideo",
                                   "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.last = None

    def next(self):
        buf = self.p.stdout.read(self.w * self.h * 3)
        if len(buf) == self.w * self.h * 3:
            self.last = Image.frombuffer("RGB", (self.w, self.h), buf, "raw", "RGB", 0, 1)
        return self.last

    def close(self):
        self.p.stdout.close()
        self.p.kill()


def framed(img, zoom, focus=FOCUS, shake=(0, 0)):
    iw, ih = img.size
    # cover-fit to 9:16
    tgt = W / H
    if iw / ih > tgt:
        cw, ch = ih * tgt, ih
    else:
        cw, ch = iw, iw / tgt
    cw, ch = cw / zoom, ch / zoom
    x0 = min(max(focus[0] * iw - cw / 2 + shake[0], 0), iw - cw)
    y0 = min(max(focus[1] * ih - ch / 2 + shake[1], 0), ih - ch)
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


# ---------------------------------------------------------------- main
def main(raw, build, out_path):
    tl = json.load(open(os.path.join(build, "timeline.json")))
    words = load_words(build)
    caps = chunk_captions(words)
    seg_by_id = {s["id"]: s for s in tl["segments"]}
    for c in caps:  # captions never bleed across the hook -> intro flash
        if c["s"] < seg_by_id["I1"]["out_start"]:
            c["e"] = min(c["e"], seg_by_id["I1"]["out_start"] - 0.02)
    A = lambda w, occ=1: find(words, w, occ)
    voice_end = tl["frames"] / FPS
    total_frames = tl["frames"] + int(END_CARD * FPS)
    T_END = total_frames / FPS

    h2 = seg_by_id["H2"]["out_start"]
    i1 = seg_by_id["I1"]["out_start"]
    end_card_t = seg_by_id["E1"]["out_end"] - 0.15

    # B-roll cutaways (output-time windows); clip, src start, zoom, focus
    BROLL = [
        {"clip": "VID-20261108-WA0001.mp4", "t0": A("cara")["s"] - 0.05, "t1": A("macam", 2)["s"] - 0.03, "src": 0.6, "zoom": 1.05, "focus": (0.45, 0.5), "tag": "BERSAMA AMIRUL"},
        {"clip": "VID-20261108-WA0000.mp4", "t0": A("macam", 2)["s"] - 0.03, "t1": seg_by_id["V3b"]["out_end"], "src": 1.0, "zoom": 1.08, "focus": (0.45, 0.5), "tag": "BERSAMA AMIRUL"},
        {"clip": "VID-20261108-WA0001.mp4", "t0": A("macam", 3)["s"] - 0.03, "t1": A("semua")["s"] - 0.03, "src": 6.5, "zoom": 1.7, "focus": (0.32, 0.72), "tag": None},
    ]

    # ---------------- SFX cue sheet: (time, name, gain)
    cues = [(0.0, "impact", 0.45), (A("teruk")["s"], "pop", 0.10),
            (h2 - 0.30, "whoosh", 0.16), (A("turun")["s"], "ding", 0.12),
            (i1 - 0.30, "whoosh", 0.18),
            (A("vijay")["s"] - 0.05, "swoosh", 0.12),
            (A("5")["s"], "pop", 0.18), (A("2")["s"], "pop", 0.18), (A("happy")["s"], "sparkle", 0.08),
            (A("amirul")["s"] - 0.05, "swoosh", 0.12)]
    for b in BROLL:
        cues.append((b["t0"] - 0.2, "swoosh", 0.10))
    tips_t = A("satu")["s"]
    tip_items = [("CARA REHAT", A("rehat")["s"]), ("CARA BUAT EXERCISE", A("buat", 3)["s"]),
                 ("SEMUA KENA IKUT", A("semua")["s"])]
    result_t = A("nampak")["s"]
    cues += [(tips_t, "pop", 0.14)] + [(t, "tick", 0.16) for _, t in tip_items] + [(result_t, "ding", 0.12)]
    stars_t = A("puas")["s"]
    cues += [(stars_t + i * 0.08, "tick", 0.10) for i in range(5)] + [(stars_t + 0.45, "sparkle", 0.09)]
    cues += [(end_card_t - 0.3, "whoosh", 0.18), (end_card_t + 0.35, "ding", 0.10)]

    # ---------------- audio mix
    import soundfile as sf
    voice, sr = sf.read(os.path.join(build, "voice.wav"), dtype="float32")
    voice = voice / (np.max(np.abs(voice)) + 1e-9) * 0.5
    mix = np.zeros(int(T_END * sr) + sr, np.float32)
    mix[:len(voice)] += voice
    bank = {}
    for t, name, g in cues:
        if name not in bank:
            bank[name] = SFX.BANK[name]()
        s = bank[name]
        i0 = max(0, int(t * sr))
        mix[i0:i0 + len(s)] += s[:len(mix) - i0] * g
    bed = MUSIC.generate(T_END, i1)
    bed = MUSIC.duck(bed, voice, floor_db=-14.0)
    mix[:len(bed)] += bed * 0.12
    mix = mix[:int(T_END * sr)]
    mix_path = os.path.join(build, "mix.wav")
    sf.write(mix_path, np.stack([mix, mix], 1), sr)
    json.dump([{"t": round(t, 2), "sfx": n, "gain": g} for t, n, g in sorted(cues)], open(os.path.join(build, "sfx_cues.json"), "w"), indent=0)

    # ---------------- video
    tmp_video = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "17" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-"] + enc + [tmp_video], stdin=subprocess.PIPE)

    lg = Image.open(LOGO).convert("RGB")
    global LOGO_BG
    LOGO_BG = lg.getpixel((40, 40))
    lg = lg.crop(LOGO_CROP)
    logo_img = lg.resize((px(0.74), int(px(0.74) * lg.height / lg.width)), Image.LANCZOS).convert("RGBA")
    rng = np.random.default_rng(3)
    last_aroll = None
    broll_readers = {}
    vign = None
    yy, xx = np.mgrid[0:H, 0:W]
    vign = np.clip(((xx / W - 0.5) ** 2 + (yy / H - 0.46) ** 2 * 0.6) * 3.2, 0, 1)[..., None].astype(np.float32)

    def broll_at(t):
        for k, b in enumerate(BROLL):
            if b["t0"] <= t < b["t1"]:
                if k not in broll_readers:
                    n = int((b["t1"] - b["t0"]) * FPS) + 2
                    broll_readers[k] = Reader(os.path.join(raw, b["clip"]), b["src"], n)
                return b, broll_readers[k].next()
        return None, None

    frame_no = 0
    seg_iter = iter(tl["segments"])
    seg = next(seg_iter)
    rd = Reader(os.path.join(raw, json.load(open(os.path.join(HERE, "edl.json")))["aroll"]), seg["src_in"], seg["frames"])
    seg_left = seg["frames"]
    while frame_no < total_frames:
        t = frame_no / FPS
        if frame_no < tl["frames"]:
            if seg_left == 0:
                rd.close()
                seg = next(seg_iter)
                rd = Reader(os.path.join(raw, json.load(open(os.path.join(HERE, "edl.json")))["aroll"]), seg["src_in"], seg["frames"])
                seg_left = seg["frames"]
            src = rd.next()
            seg_left -= 1
            prog = 1 - seg_left / seg["frames"]
            z0, z1 = ZOOM.get(seg["id"], (1, 1))
            zoom = z0 + (z1 - z0) * ease_out(prog)
            shake = (0, 0)
            if t < 0.22:  # impact shake on the very first beat
                amp = (1 - t / 0.22) * 14
                shake = (rng.uniform(-amp, amp), rng.uniform(-amp, amp))
            base = framed(src, zoom, shake=shake)
            last_aroll = base
            b, bf = broll_at(t)
            if bf is not None:
                bz = b["zoom"] * (1 + 0.04 * (t - b["t0"]) / max(b["t1"] - b["t0"], 0.1))  # slow push on b-roll
                base = framed(bf, bz, focus=b["focus"])
            # hook grade: "before" = desaturated + red vignette, "after" = clean & slightly warm
            if t < h2:
                a = np.asarray(base).astype(np.float32)
                g = a.mean(axis=2, keepdims=True)
                a = a * 0.45 + g * 0.55
                a = a * (1 - vign * 0.55) + np.array(RED, np.float32) * vign * 0.35
                base = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
            frame = base.convert("RGBA")
        else:
            frame = last_aroll.convert("RGBA")

        # ---------------- overlays
        # flash transition hook -> intro
        if i1 - 0.02 <= t < i1 + 0.2:
            a = 1 - (t - i1 + 0.02) / 0.22
            frame.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * a))))

        # HOOK title card
        e = env(t, 0.0, h2, 0.12, 0.08)
        if e:
            pin, al = e
            place(frame, pill("SEBELUM", FONT_BLACK, 0.04, WHITE, RED), W / 2, H * 0.12, ease_out_back(pin), al)
            place(frame, text_block("SAKIT TUMIT", FONT_BLACK, 0.105, WHITE, 0.012), W / 2, H * 0.19, ease_out_back(pin), al)
            place(frame, text_block("TERUK", FONT_BLACK, 0.105, RED, 0.012), W / 2, H * 0.255, ease_out_back((t - A("teruk")["s"]) / 0.18), al)
        e = env(t, h2, i1, 0.15, 0.06)
        if e:
            pin, al = e
            place(frame, pill("SEKARANG", FONT_BLACK, 0.04, NAVY, GREEN), W / 2, H * 0.12, ease_out_back(pin), al)
            tb = A("banyak")["s"]
            place(frame, text_block("BANYAK", FONT_BLACK, 0.105, WHITE, 0.012), W / 2, H * 0.19, ease_out_back((t - tb) / 0.18), al)
            place(frame, text_block("DAH TURUN", FONT_BLACK, 0.105, GREEN, 0.012), W / 2, H * 0.255, ease_out_back((t - A("turun")["s"] + 0.15) / 0.18), al)

        # name lower third
        e = env(t, A("vijay")["s"] - 0.05, seg_by_id["I3"]["out_end"] - 0.1, 0.3, 0.25)
        if e:
            pin, al = e
            img = lower_third("VIJAY", "Pesakit  ·  Sakit tumit (heel pain)")
            x = -img.width + (px(0.05) + img.width) * ease_out(pin)
            place(frame, img, x, H * 0.76, 1, al, anchor="left")

        # session badges
        t5, t2 = A("5")["s"], A("2")["s"]
        e = env(t, t5, seg_by_id["S2"]["out_end"], 0.22, 0.2)
        if e:
            pin, al = e
            place(frame, badge("5", "SESI", WHITE), W * 0.3 if t >= t2 else W * 0.5, H * 0.2, ease_out_back(pin), al)
            if t >= t2:
                place(frame, badge("+2", "EXTRA", YELLOW), W * 0.7, H * 0.2, ease_out_back((t - t2) / 0.22), al)

        # Amirul lower third
        ta = A("amirul")["s"]
        e = env(t, ta - 0.05, ta + 2.1, 0.3, 0.25)
        if e:
            pin, al = e
            img = lower_third("AMIRUL", "Sports Therapist")
            x = -img.width + (px(0.05) + img.width) * ease_out(pin)
            place(frame, img, x, H * 0.76, 1, al, anchor="left")

        # b-roll tag
        for b in BROLL:
            if b["tag"]:
                e = env(t, b["t0"], b["t1"], 0.2, 0.1)
                if e:
                    place(frame, pill(b["tag"], FONT_BLACK, 0.03, NAVY, CYAN), px(0.05), H * 0.08, ease_out_back(e[0]), e[1], anchor="topleft")

        # tips checklist
        e = env(t, tips_t, seg_by_id["T3"]["out_end"], 0.22, 0.2)
        if e:
            pin, al = e
            place(frame, pill("KUNCI DIA:", FONT_BLACK, 0.045, NAVY, YELLOW, radius=px(0.02)), px(0.06), H * 0.1, ease_out_back(pin), al, anchor="left")
            for k, (txt, ti) in enumerate(tip_items):
                if t >= ti:
                    pi = ease_out((t - ti) / 0.2)
                    img = check_row(txt, 0.042)
                    place(frame, img, px(0.06) - px(0.1) * (1 - pi), H * (0.165 + 0.06 * k), 1, al * pi, anchor="left")
            if t >= result_t:
                place(frame, pill("= NAMPAK PERUBAHAN", FONT_BLACK, 0.048, NAVY, GREEN, radius=px(0.02)),
                      px(0.06), H * 0.355, ease_out_back((t - result_t) / 0.22), al, anchor="left")

        # stars
        e = env(t, stars_t, end_card_t, 0.2, 0.15)
        if e:
            pin, al = e
            for k in range(5):
                tk = stars_t + k * 0.08
                if t >= tk:
                    place(frame, star_img(0.11, YELLOW), W / 2 + (k - 2) * px(0.13), H * 0.15, ease_out_back((t - tk) / 0.2), al)
            if t >= stars_t + 0.4:
                place(frame, text_block("PUAS HATI", FONT_BLACK, 0.075, WHITE, 0.01), W / 2, H * 0.225, ease_out_back((t - stars_t - 0.4) / 0.2), al)

        # captions (not on end card)
        if t < end_card_t:
            for ci, c in enumerate(caps):
                if c["s"] <= t < c["e"]:
                    act = max([k for k, w in enumerate(c["words"]) if w["s"] <= t] or [0])
                    sc = 0.8 + 0.2 * ease_out_back((t - c["s"]) / 0.14)
                    place(frame, caption_img(ci, c, act), W / 2, H * 0.635, sc)
                    break

        # end card (white, on-brand with the logo): circular reveal then logo / copy / WhatsApp CTA
        if t >= end_card_t:
            p = t - end_card_t
            rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
            if rad < math.hypot(W, H) * 0.55:
                m = Image.new("L", (W, H), 0)
                ImageDraw.Draw(m).ellipse([W / 2 - rad, H * 0.5 - rad, W / 2 + rad, H * 0.5 + rad], fill=255)
                frame.paste(Image.new("RGBA", (W, H), LOGO_BG + (255,)), (0, 0), m)
            else:
                frame = Image.new("RGBA", (W, H), LOGO_BG + (255,))
            place(frame, logo_img, W / 2, H * 0.31, 0.85 + 0.15 * ease_out_back((p - 0.15) / 0.4), ease_out((p - 0.15) / 0.25))
            place(frame, text_block("Sakit tumit?", FONT_BLACK, 0.085, NAVY), W / 2, H * 0.585 + px(0.03) * (1 - ease_out((p - 0.5) / 0.3)), 1, ease_out((p - 0.5) / 0.3))
            place(frame, text_block("Kami boleh bantu.", FONT_BOLD, 0.05, (60, 80, 100)), W / 2, H * 0.635 + px(0.03) * (1 - ease_out((p - 0.65) / 0.3)), 1, ease_out((p - 0.65) / 0.3))
            pulse = 1 + 0.035 * math.sin(max(p - 1.3, 0) * 5.5)
            place(frame, pill("WhatsApp  " + WHATSAPP, FONT_BLACK, 0.056, WHITE, WA_GREEN, pad=(0.05, 0.022)), W / 2, H * 0.735, ease_out_back((p - 0.9) / 0.35) * pulse)
            place(frame, text_block("Book sesi anda sekarang", FONT_BOLD, 0.036, (90, 105, 120)), W / 2, H * 0.80, 1, ease_out((p - 1.2) / 0.3))

        # progress bar + preview watermark
        d = ImageDraw.Draw(frame)
        d.rectangle([0, 0, int(W * t / T_END), max(3, px(0.008))], fill=CYAN + (255,))
        if not FINAL:
            wm = text_block("PREVIEW", FONT_BLACK, 0.035, (150, 150, 150, 150))
            place(frame, wm, W - px(0.04) - wm.width, px(0.03), anchor="topleft")

        ff.stdin.write(frame.convert("RGB").tobytes())
        frame_no += 1
    rd.close()
    for r in broll_readers.values():
        r.close()
    ff.stdin.close()
    ff.wait()

    # ---------------- mux + loudness
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp_video, "-i", mix_path, "-af",
                    "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:v", "copy", "-c:a", "aac", "-b:a",
                    "192k" if FINAL else "128k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    json.dump([{"s": round(c["s"], 2), "e": round(c["e"], 2), "text": " ".join(w["w"] for w in c["words"])} for c in caps],
              open(os.path.join(build, "captions.json"), "w"), ensure_ascii=False, indent=0)
    print("wrote", out_path, f"{T_END:.2f}s", f"{W}x{H}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3])

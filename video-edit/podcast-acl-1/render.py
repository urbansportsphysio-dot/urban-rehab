"""Podcast ACL #1: render (frames + captions + motion graphics + SFX + music).

usage: python render.py <raw_dir> <build_dir> <aligned.json> <faces.json> <out.mp4> [--final]
  default = PREVIEW 540x960 + watermark;  --final = 1080x1920

Captions come from forced-aligned SOURCE words mapped through edl.json, so text and timing
stay exact after any re-cut (re-run plan.py -> build_audio.py --no-transcribe -> render.py).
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
END_CARD = 4.2
WHATSAPP = "017-800 8083"
LOGO = os.path.join(HERE, "assets", "logo_src.jpg")
LOGO_CROP = (145, 155, 1070, 1030)

FONT_BLACK = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FONT_XBOLD = "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf"
FONT_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
CYAN, NAVY, YELLOW, RED, GREEN, WHITE, BLACK = (25, 195, 230), (10, 28, 54), (255, 210, 63), (240, 58, 58), (43, 213, 118), (255, 255, 255), (0, 0, 0)
BAND_BLUE, BAND_GREEN, BAND_BLACK = (40, 110, 230), (60, 190, 90), (35, 35, 40)
WA_GREEN = (37, 211, 102)

# ---- people / camera regions in the single handheld source shot
PEOPLE = {"P": ("PUGANESHESWARY", "Senior Physiotherapist"), "Y": ("YAMUNA", "Principal Physiotherapist")}
def region(t):  # P close-up -> two-shot (Yamuna left) -> Yamuna close-up
    return "P" if t < 17.2 else ("TWO" if t < 50.6 else "Y")
DEFAULT_FACE = {"P": (0.62, 0.36), "TWO": (0.32, 0.42), "Y": (0.31, 0.46)}
TIGHT = {"P": 1.25, "TWO": 1.22, "Y": 1.24}

# ---- caption text fixes keyed by (source word, approx source time)
CAP_FIX = [("acs", 0.92, "ACL"), ("booster", 62.85, "BOSU"), ("resisted", 49.15, "resistance"),
           ("resisted", 53.93, "resistance"), ("resist", 52.27, "resistance"), ("the", 52.55, None),
           ("you", 116.04, "YouTube"), ("a", 93.97, "A"), ("b", 86.45, "B"), ("b", 100.7, "B"), ("a", 68.31, None)]
KEY_COLOUR = {"ACL": RED, "SURGERY": RED, "MYSELF": YELLOW, "FIT": YELLOW, "REHAB": CYAN, "PHYSIO": CYAN,
              "MISCONCEPTION": RED, "NEW": GREEN, "CHALLENGING": GREEN, "GREEN": BAND_GREEN, "BLUE": (90, 160, 255),
              "BLACK": (170, 170, 180), "BOSU": YELLOW, "HOME": RED, "UPGRADE": GREEN, "UPGRADING": GREEN,
              "MODIFY": YELLOW, "MODIFYING": YELLOW, "SCOLIOSIS": YELLOW, "PROFESSIONAL": GREEN, "YOUTUBE": RED,
              "10": YELLOW, "EXERCISE": WHITE}
FILLERS = {"uh", "um"}


def ease_out_back(x, s=1.8):
    x = min(max(x, 0), 1) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def ease_out(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3


def px(v):
    return int(round(v * W))


_fc = {}
def font(p, s):
    if (p, s) not in _fc:
        _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]


# ---------------------------------------------------------------- element renderers (cached)
_cache = {}
def cached(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


def pill(text, size, fg, bg, fnt=FONT_BLACK, pad=(0.035, 0.016), radius=None):
    def mk():
        f = font(fnt, px(size)); l, t, r, b = f.getbbox(text)
        pw, ph = px(pad[0]), px(pad[1])
        img = Image.new("RGBA", (r - l + 2 * pw, b - t + 2 * ph), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=radius if radius is not None else img.height // 2, fill=bg)
        d.text((pw - l, ph - t), text, font=f, fill=fg)
        return img
    return cached(("pill", text, size, fg, bg, fnt, pad, radius), mk)


def text_block(text, size, fg, stroke=0.0, fnt=FONT_BLACK):
    def mk():
        f = font(fnt, px(size)); sw = px(stroke)
        l, t, r, b = f.getbbox(text, stroke_width=sw)
        img = Image.new("RGBA", (r - l + 4, b - t + 4), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((2 - l, 2 - t), text, font=f, fill=fg, stroke_width=sw, stroke_fill=BLACK)
        return img
    return cached(("txt", text, size, fg, stroke, fnt), mk)


def lower_third(name, sub):
    def mk():
        fn, fs = font(FONT_BLACK, px(0.058)), font(FONT_BOLD, px(0.032))
        nl, nt, nr, nb = fn.getbbox(name); sl, st, sr, sb = fs.getbbox(sub)
        pad, bar = px(0.028), px(0.014)
        w = max(nr - nl, sr - sl) + 2 * pad + bar
        h = (nb - nt) + (sb - st) + pad * 2 + px(0.016)
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.018), fill=(255, 255, 255, 245))
        d.rectangle([0, 0, bar, h], fill=CYAN)
        d.text((bar + pad - nl, pad - nt), name, font=fn, fill=NAVY)
        d.text((bar + pad - sl, pad + (nb - nt) + px(0.016) - st), sub, font=fs, fill=(70, 90, 110))
        return img
    return cached(("l3", name, sub), mk)


def card(title, body, accent):
    """Rounded white card with a coloured header strip."""
    def mk():
        ft, fb = font(FONT_BLACK, px(0.045)), font(FONT_XBOLD, px(0.036))
        tl, tt, tr, tb = ft.getbbox(title)
        lines = body.split("\n")
        bbs = [fb.getbbox(x) for x in lines]
        pad = px(0.026)
        w = max([tr - tl] + [b[2] - b[0] for b in bbs]) + 2 * pad
        hh = (tb - tt) + 2 * px(0.014)
        lh = px(0.048)
        h = hh + pad + lh * len(lines)
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.02), fill=(255, 255, 255, 245))
        d.rounded_rectangle([0, 0, w - 1, hh + px(0.02)], radius=px(0.02), fill=accent)
        d.rectangle([0, hh, w - 1, hh + px(0.02)], fill=(255, 255, 255, 245))
        d.text((pad - tl, px(0.014) - tt), title, font=ft, fill=WHITE if accent != YELLOW else NAVY)
        for k, (x, b) in enumerate(zip(lines, bbs)):
            d.text((pad - b[0], hh + pad * 0.6 + k * lh - b[1]), x, font=fb, fill=NAVY)
        return img
    return cached(("card", title, body, accent), mk)


def band_chip(label, col, txt_col=WHITE):
    def mk():
        f = font(FONT_BLACK, px(0.030)); l, t, r, b = f.getbbox(label)
        w, h = max(r - l + px(0.03), px(0.17)), px(0.1)
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.02), fill=col, outline=WHITE, width=max(2, px(0.005)))
        d.text(((w - (r - l)) / 2 - l, (h - (b - t)) / 2 - t), label, font=f, fill=txt_col)
        return img
    return cached(("band", label, col), mk)


def stamp_x(text):
    def mk():
        f = font(FONT_BLACK, px(0.06)); l, t, r, b = f.getbbox(text)
        pad = px(0.025); xs = px(0.06)
        w, h = r - l + 3 * pad + xs, b - t + 2 * pad
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.016), fill=RED + (240,), outline=WHITE, width=max(2, px(0.006)))
        cx0, cy0 = pad, (h - xs) / 2; lw = max(3, px(0.012))
        d.line([(cx0, cy0), (cx0 + xs, cy0 + xs)], fill=WHITE, width=lw)
        d.line([(cx0, cy0 + xs), (cx0 + xs, cy0)], fill=WHITE, width=lw)
        d.text((2 * pad + xs - l, pad - t), text, font=f, fill=WHITE)
        return img.rotate(-6, expand=True, resample=Image.BICUBIC)
    return cached(("stamp", text), mk)


def check_chip(text, col=GREEN):
    def mk():
        f = font(FONT_BLACK, px(0.045)); l, t, r, b = f.getbbox(text)
        pad = px(0.022); box = px(0.06)
        w, h = r - l + 3 * pad + box, max(b - t, box) + 2 * pad
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.02), fill=(255, 255, 255, 245))
        by = (h - box) / 2
        d.rounded_rectangle([pad, by, pad + box, by + box], radius=px(0.012), fill=col)
        d.line([(pad + box * .22, by + box * .52), (pad + box * .42, by + box * .72), (pad + box * .8, by + box * .3)], fill=WHITE, width=max(3, box // 7), joint="curve")
        d.text((2 * pad + box - l, (h - (b - t)) / 2 - t), text, font=f, fill=NAVY)
        return img
    return cached(("check", text, col), mk)


def place(frame, img, cx, cy, scale=1.0, alpha=1.0, anchor="center"):
    if scale <= 0.01 or alpha <= 0.01:
        return
    if abs(scale - 1) > 1e-3:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))), Image.BILINEAR)
    if alpha < 0.999:
        img = img.copy(); img.putalpha(img.getchannel("A").point(lambda v: int(v * alpha)))
    if anchor == "center":
        x, y = int(cx - img.width / 2), int(cy - img.height / 2)
    elif anchor == "left":
        x, y = int(cx), int(cy - img.height / 2)
    else:
        x, y = int(cx), int(cy)
    frame.alpha_composite(img, (max(x, 0), max(y, 0)), (max(-x, 0), max(-y, 0)))


def env(t, a, b, fi=0.18, fo=0.15):
    if t < a or t >= b:
        return None
    return min((t - a) / fi, 1.0), min((b - t) / fo, 1.0)


# ---------------------------------------------------------------- captions
def build_words(aligned, tl_segments):
    src = json.load(open(aligned))
    fixes = {}
    for w0, t0, rep in CAP_FIX:
        c = [i for i, w in enumerate(src) if w["s"] is not None and w["w"].lower().strip(".,") == w0 and abs(w["s"] - t0) < 0.3]
        if c:
            fixes[c[0]] = rep
    out = []
    for seg in tl_segments:
        for i, w in enumerate(src):
            if w["s"] is None or w["w"].lower().strip(".,") in FILLERS:
                continue
            if w["s"] >= seg["src_in"] - 0.02 and w["e"] <= seg["src_in"] + seg["frames"] / FPS + 0.04:
                txt = fixes.get(i, w["w"].strip())
                if txt is None:
                    continue
                os_ = seg["out_start"] + w["s"] - seg["src_in"]
                out.append({"w": txt, "s": round(os_, 3), "e": round(os_ + w["e"] - w["s"], 3), "src": w["s"], "seg": seg["id"]})
    out.sort(key=lambda x: x["s"])
    return out


def chunk_captions(words):
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        nxt = words[i + 1] if i + 1 < len(words) else None
        txt = " ".join(x["w"] for x in cur)
        new_phrase = nxt is not None and nxt["seg"].split(".")[0] != w["seg"].split(".")[0]
        if nxt is None or new_phrase or len(cur) >= 3 or len(txt) >= 15 or (nxt["s"] - w["e"] > 0.25):
            chunks.append(cur); cur = []
    res = []
    for i, c in enumerate(chunks):
        end = c[-1]["e"] + 0.25
        if i + 1 < len(chunks):
            end = min(end, chunks[i + 1][0]["s"])
        res.append({"words": c, "s": c[0]["s"], "e": max(end, c[-1]["e"])})
    return res


_capc = {}
def caption_img(ci, chunk, active):
    if (ci, active) in _capc:
        return _capc[(ci, active)]
    toks = [w["w"].upper().strip(",.?") for w in chunk["words"]]
    size = px(0.07)
    while True:
        f = font(FONT_BLACK, size); sw = max(2, px(0.009)); sp = f.getlength(" ")
        widths = [f.getlength(t) for t in toks]
        total = sum(widths) + sp * (len(toks) - 1) + 2 * sw
        if total <= W * 0.9 or size < px(0.045):
            break
        size -= 2
    asc, desc = f.getmetrics()
    img = Image.new("RGBA", (int(total) + 4, asc + desc + 2 * sw + 4), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    x = sw + 2
    for i, t in enumerate(toks):
        col = KEY_COLOUR.get(t, WHITE)
        if i == active and col == WHITE:
            col = YELLOW
        d.text((x, sw + 2), t, font=f, fill=col, stroke_width=sw, stroke_fill=BLACK)
        x += widths[i] + sp
    sh = img.getchannel("A").filter(ImageFilter.GaussianBlur(px(0.006)))
    shadow = Image.new("RGBA", img.size, (0, 0, 0, 0)); shadow.putalpha(sh.point(lambda v: v * 0.55))
    base = Image.new("RGBA", (img.width, img.height + px(0.006)), (0, 0, 0, 0))
    base.alpha_composite(shadow, (0, px(0.006))); base.alpha_composite(img, (0, 0))
    _capc[(ci, active)] = base
    return base


# ---------------------------------------------------------------- video io
class Reader:
    def __init__(self, path, start, n):
        self.w, self.h = 720, 1280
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


def framed(img, zoom, focus):
    iw, ih = img.size
    cw, ch = iw / zoom, ih / zoom
    x0 = min(max(focus[0] * iw - cw / 2, 0), iw - cw)
    y0 = min(max(focus[1] * ih - ch / 2, 0), ih - ch)
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def face_for(seg, faces):
    reg = region(seg["src_in"])
    good = [f for f in faces.get(seg["id"], []) if 0.25 < f[1] < 0.62 and f[2] > 0.14]
    if reg == "TWO":
        return None  # detector locks onto hands in the two-shot; use the measured fixed framing on Yamuna
    return (good[0][0], good[0][1]) if good else None


# ---------------------------------------------------------------- main
def main(raw, build, aligned, faces_path, out_path):
    edl = json.load(open(os.path.join(HERE, "edl.json")))
    tl = json.load(open(os.path.join(build, "timeline.json")))
    segs = tl["segments"]
    faces = json.load(open(faces_path))
    words = build_words(aligned, segs)
    caps = chunk_captions(words)
    sid = {s["id"]: s for s in segs}

    def A(src_t, txt=None):
        """output time of the source word nearest src_t (optionally matching txt)"""
        c = [w for w in words if txt is None or w["w"].lower().strip(".,?") == txt.lower()]
        w = min(c, key=lambda w: abs(w["src"] - src_t))
        assert abs(w["src"] - src_t) < 0.6, (src_t, txt, w)
        return w["s"]

    # per-segment framing: alternate wide/tight inside each camera region to hide jump cuts
    last_face = dict(DEFAULT_FACE)
    plan, flip = [], {}
    for s in segs:
        reg = region(s["src_in"])
        f = face_for(s, faces)
        if f:
            last_face[reg] = f
        k = flip.get(reg, 0); flip[reg] = k + 1
        z = TIGHT[reg] if k % 2 else 1.0
        if s["id"] == "B2b.1":
            z = 1.0  # wide two-shot while Yamuna's name tag is on screen
        if s["id"].startswith("H1"):
            z = (1.04, 1.2)
        elif s["id"].startswith("H2"):
            z = 1.3
        plan.append((s, z, last_face[reg]))
    # backfill faces for leading segments without detections
    first = {}
    for s, z, f in plan:
        first.setdefault(region(s["src_in"]), f)

    voice_end = tl["frames"] / FPS
    total_frames = tl["frames"] + int(END_CARD * FPS)
    T_END = total_frames / FPS
    body_t = sid["B1a.1"]["out_start"]
    end_card_t = voice_end - 0.1

    # ---------------- anchors (source-time based -> output time)
    t_fit = A(121.66, "fit")
    t_p_tag = A(4.76, "people"); t_y_tag = A(19.9, "because")
    t_q = A(10.3, "differentiate")
    t_ex10 = A(26.18, "10"); t_keep = A(28.3, "keep"); t_rehab = A(30.5, "rehab")
    t_new = A(39.77, "new"); t_chal = A(41.87, "challenging")
    t_noband = A(48.57, "without"); t_green = A(54.79, "green"); t_blue = A(59.39, "blue")
    t_black = A(61.13, "black"); t_bosu = A(62.85); t_home = A(64.59, "home")
    t_upg = A(68.45, "upgrading"); t_mod = A(74.65, "modifying")
    t_scol = A(85.21, "scoliosis"); t_bpat = A(86.65, "patient"); t_modA = A(92.92, "modify"); t_direct = A(102.8, "directly")
    t_pro = A(107.54, "professional"); t_yt = A(116.04)
    seg_end = lambda pre: max(s["out_end"] for s in segs if s["id"].split(".")[0] == pre)

    cues = [(0.0, "impact", 0.40), (A(0.92) , "pop", 0.10), (sid["H2a"]["out_start"] - 0.28, "whoosh", 0.16),
            (t_fit, "impact", 0.22), (body_t - 0.3, "whoosh", 0.18),
            (t_p_tag - 0.05, "swoosh", 0.12), (t_y_tag - 0.05, "swoosh", 0.12), (t_q, "pop", 0.14),
            (t_ex10, "pop", 0.14), (t_keep, "tick", 0.10), (t_rehab, "pop", 0.14), (t_new, "tick", 0.14), (t_chal, "tick", 0.14),
            (t_noband, "pop", 0.12), (t_green, "tick", 0.16), (t_blue, "tick", 0.16), (t_black, "tick", 0.16),
            (t_bosu, "ding", 0.12), (t_home, "impact", 0.16), (t_upg, "pop", 0.14), (t_mod, "pop", 0.14),
            (t_scol, "swoosh", 0.12), (t_bpat, "swoosh", 0.12), (t_pro, "ding", 0.12), (t_yt, "impact", 0.18),
            (end_card_t - 0.3, "whoosh", 0.18), (end_card_t + 0.35, "ding", 0.10)]

    # ---------------- audio
    import soundfile as sf
    voice, sr = sf.read(os.path.join(build, "voice.wav"), dtype="float32")
    voice = voice / (np.max(np.abs(voice)) + 1e-9) * 0.5
    mix = np.zeros(int(T_END * sr) + sr, np.float32); mix[:len(voice)] += voice
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * sr))
        mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    bed = MUSIC.generate(T_END, body_t)
    bed = MUSIC.duck(bed, voice, floor_db=-16.0)
    mix[:len(bed)] += bed * 0.11
    mix = mix[:int(T_END * sr)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), sr)

    # ---------------- video
    lg = Image.open(LOGO).convert("RGB"); logo_bg = lg.getpixel((40, 40)); lg = lg.crop(LOGO_CROP)
    logo_img = lg.resize((px(0.74), int(px(0.74) * lg.height / lg.width)), Image.LANCZOS).convert("RGBA")
    tmp_video = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "17" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp_video], stdin=subprocess.PIPE)
    rng = np.random.default_rng(3)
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
            zz = z[0] + (z[1] - z[0]) * ease_out(prog) if isinstance(z, tuple) else z * (1 + 0.025 * prog)
            sh = (0, 0)
            if t < 0.22:
                a = (1 - t / 0.22) * 0.012
                sh = (rng.uniform(-a, a), rng.uniform(-a, a))
            base = framed(src, zz, (foc[0] + sh[0], foc[1] + sh[1]))
            last = base
            frame = base.convert("RGBA")
        else:
            frame = last.convert("RGBA")

        # flash into body
        if body_t - 0.02 <= t < body_t + 0.2:
            frame.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - (t - body_t + 0.02) / 0.22)))))

        # ---- HOOK
        e = env(t, 0, sid["H2a"]["out_start"], 0.12, 0.08)
        if e:
            place(frame, pill("LEPAS ACL SURGERY", 0.042, WHITE, RED), W / 2, H * 0.085, ease_out_back(e[0]), e[1])
            place(frame, text_block("BOLEH REHAB", 0.09, WHITE, 0.011), W / 2, H * 0.145, ease_out_back((t - 0.1) / 0.2), e[1])
            place(frame, text_block("SENDIRI?", 0.09, YELLOW, 0.011), W / 2, H * 0.2, ease_out_back((t - 0.25) / 0.2), e[1])
        e = env(t, sid["H2a"]["out_start"], body_t, 0.12, 0.06)
        if e:
            place(frame, text_block("ARE YOU", 0.09, WHITE, 0.011), W / 2, H * 0.15, ease_out_back(e[0]), e[1])
            place(frame, text_block("FIT TO DO?", 0.115, YELLOW, 0.012), W / 2, H * 0.225, ease_out_back((t - t_fit + 0.1) / 0.2), e[1])

        # ---- persistent series tag
        if body_t <= t < end_card_t:
            place(frame, pill("PODCAST  ·  ACL #1", 0.026, NAVY, CYAN), px(0.04), px(0.035), 1, ease_out((t - body_t) / 0.3), anchor="topleft")

        # ---- lower thirds (each person alone or on the correct side of frame)
        for who, t0, dur in (("P", t_p_tag, 2.6), ("Y", t_y_tag, 2.6)):
            e = env(t, t0 - 0.05, t0 + dur, 0.3, 0.25)
            if e:
                img = lower_third(*PEOPLE[who])
                x = -img.width + (px(0.05) + img.width) * ease_out(e[0])
                place(frame, img, x, H * 0.78, 1, e[1], anchor="left")

        # ---- topic question
        e = env(t, t_q, seg_end("B1b"), 0.2, 0.15)
        if e:
            place(frame, pill("REHAB", 0.06, WHITE, CYAN, pad=(0.04, 0.018)), W * 0.27, H * 0.16, ease_out_back(e[0]), e[1])
            place(frame, text_block("vs", 0.06, WHITE, 0.008), W * 0.5, H * 0.16, ease_out_back((t - t_q - 0.1) / 0.2), e[1])
            place(frame, pill("EXERCISE", 0.06, NAVY, YELLOW, pad=(0.04, 0.018)), W * 0.73, H * 0.16, ease_out_back((t - t_q - 0.2) / 0.2), e[1])

        # ---- exercise vs rehab comparison
        e = env(t, t_ex10, seg_end("B4b"), 0.2, 0.2)
        if e:
            place(frame, card("EXERCISE", "10 latihan sama\nulang-ulang", (120, 130, 145)), W * 0.27, H * 0.19, ease_out_back(e[0]), e[1])
            if t >= t_rehab:
                body = "Latihan baru\nsetiap sesi" if t < t_chal else "Latihan baru\n+ lebih mencabar"
                place(frame, card("REHAB", body, CYAN), W * 0.73, H * 0.19, ease_out_back((t - t_rehab) / 0.2), e[1])

        # ---- band progression staircase
        e = env(t, t_noband, seg_end("B5e") + 0.6, 0.2, 0.2)
        if e:
            steps = [("NO BAND", (200, 205, 215), t_noband, NAVY), ("GREEN", BAND_GREEN, t_green, WHITE), ("BLUE", BAND_BLUE, t_blue, WHITE),
                     ("BLACK", BAND_BLACK, t_black, WHITE), ("BOSU BALL", YELLOW, t_bosu, NAVY)]
            place(frame, pill("PROGRESSION", 0.03, WHITE, NAVY), W / 2, H * 0.075, ease_out_back(e[0]), e[1])
            for k, (lab, col, tk, tc) in enumerate(steps):
                if t >= tk:
                    x = W * (0.12 + 0.19 * k); y = H * (0.27 - 0.03 * k)
                    place(frame, band_chip(lab, col, tc), x, y, ease_out_back((t - tk) / 0.22), e[1])
                    if k:
                        place(frame, text_block("›", 0.06, WHITE, 0.006), x - W * 0.095, y, 1, e[1] * ease_out((t - tk) / 0.2))
            if t >= t_home:
                place(frame, stamp_x("TAK BUAT KAT RUMAH"), W / 2, H * 0.37, 1.4 - 0.4 * ease_out((t - t_home) / 0.15), e[1] * ease_out((t - t_home) / 0.1))

        # ---- upgrade / modify
        e = env(t, t_upg, seg_end("B6c") + 0.4, 0.2, 0.2)
        if e:
            place(frame, check_chip("UPGRADE"), W / 2, H * 0.13, ease_out_back(e[0]), e[1])
            if t >= t_mod:
                place(frame, check_chip("MODIFY", YELLOW), W / 2, H * 0.215, ease_out_back((t - t_mod) / 0.2), e[1])

        # ---- patient A vs B
        e = env(t, t_scol, seg_end("B7e") + 0.4, 0.2, 0.2)
        if e:
            place(frame, card("PESAKIT A", "Scoliosis\n" + ("→ ubah suai" if t >= t_modA else ""), YELLOW), W * 0.27, H * 0.19, ease_out_back(e[0]), e[1])
            if t >= t_bpat:
                place(frame, card("PESAKIT B", "Normal\n" + ("→ terus ajar" if t >= t_direct else ""), GREEN), W * 0.73, H * 0.19, ease_out_back((t - t_bpat) / 0.2), e[1])

        # ---- closing: professional vs YouTube
        e = env(t, t_pro, end_card_t, 0.2, 0.15)
        if e:
            place(frame, check_chip("PROFESSIONAL REHAB PHYSIO"), W / 2, H * 0.13, ease_out_back(e[0]), e[1])
            if t >= t_yt:
                place(frame, stamp_x("YOUTUBE"), W / 2, H * 0.24, 1.4 - 0.4 * ease_out((t - t_yt) / 0.15), e[1] * ease_out((t - t_yt) / 0.1))

        # ---- captions
        if t < end_card_t:
            for ci, c in enumerate(caps):
                if c["s"] <= t < c["e"]:
                    act = max([k for k, w in enumerate(c["words"]) if w["s"] <= t] or [0])
                    place(frame, caption_img(ci, c, act), W / 2, H * 0.66, 0.8 + 0.2 * ease_out_back((t - c["s"]) / 0.14))
                    break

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
            place(frame, logo_img, W / 2, H * 0.31, 0.85 + 0.15 * ease_out_back((p - 0.15) / 0.4), ease_out((p - 0.15) / 0.25))
            place(frame, text_block("Lepas ACL surgery?", 0.07, NAVY), W / 2, H * 0.585, 1, ease_out((p - 0.5) / 0.3))
            place(frame, text_block("Rehab dengan physio yang betul.", 0.043, (60, 80, 100), fnt=FONT_BOLD), W / 2, H * 0.635, 1, ease_out((p - 0.65) / 0.3))
            pulse = 1 + 0.035 * math.sin(max(p - 1.3, 0) * 5.5)
            place(frame, pill("WhatsApp  " + WHATSAPP, 0.056, WHITE, WA_GREEN, pad=(0.05, 0.022)), W / 2, H * 0.735, ease_out_back((p - 0.9) / 0.35) * pulse)
            place(frame, text_block("Book sesi anda sekarang", 0.036, (90, 105, 120), fnt=FONT_BOLD), W / 2, H * 0.80, 1, ease_out((p - 1.2) / 0.3))

        d = ImageDraw.Draw(frame)
        d.rectangle([0, 0, int(W * t / T_END), max(3, px(0.008))], fill=CYAN + (255,))
        if not FINAL:
            wm = text_block("PREVIEW", 0.035, (150, 150, 150, 150))
            place(frame, wm, W - px(0.04) - wm.width, px(0.03), anchor="topleft")
        ff.stdin.write(frame.convert("RGB").tobytes())
    rd.close(); ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp_video, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", "48000", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest",
                    "-movflags", "+faststart", out_path], check=True)
    json.dump([{"s": c["s"], "e": c["e"], "text": " ".join(w["w"] for w in c["words"])} for c in caps],
              open(os.path.join(build, "captions.json"), "w"), indent=0)
    json.dump([{"t": round(t, 2), "sfx": n} for t, n, g in sorted(cues)], open(os.path.join(build, "sfx_cues.json"), "w"), indent=0)
    print("wrote", out_path, f"{T_END:.2f}s", f"{W}x{H}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:5])

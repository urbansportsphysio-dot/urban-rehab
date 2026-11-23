"""Reel "Strok: 6 bulan pertama (golden period)" in the style of the client's reference reel
(huzeifastudio "Before & After CapCut" EDITED side):
  * small white rounded caption pill, black bold lowercase text, 2-4 words, at chest height
  * jump-cut zooms: framing alternates wide / tight on every caption chunk
  * icon card above the head (black rounded square + emoji + label)
  * big title BEHIND the person (person segmented, background replaced) and white spotlight circle behind the person
  * full-screen green graphic inserts (FOLLOW / SHARE), blur transitions between takes, clinic B-roll
usage: python render_ref.py <raw_dir> <work_dir> <seg_model.tflite> <build_dir> <out.mp4> [--final]
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import W, H, FPS, FINAL, px, chip, plain, place, pop, Reader, framed, ease_out, ease_out_back, NAVY, YELLOW, RED, WHITE, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP  # noqa: E402
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

SR = 48000
PREFIX = "VID-20261123-"
EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FBOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INSERT_GREEN = (32, 150, 92)
END_CARD, PRE, POST = 3.6, 0.07, 0.14
# (group, clip, first word@t, last word@t, face (x, y))
PLAN = [
    ("G1", "WA0014", "kalau@2.685", "recovery.@7.594", (0.49, 0.453)),            # hook
    ("G2", "WA0015", "bila@1.022", "movement.@5.511", (0.461, 0.472)),
    ("G3", "WA0015", "lagi@6.373", "recovery.@8.237", (0.461, 0.472)),
    ("G4", "WA0017", "jangan@0.862", "dekalvi@6.835", (0.542, 0.425)),            # trailing "je lah" dropped
    ("G5", "WA0018", "yang@1.022", "ni,@1.803", (0.497, 0.429)),
    ("G5", "WA0018", "ada@2.564", "rehab,@5.248", (0.497, 0.429)),                # "ada yang" stutter dropped
    ("G5", "WA0018", "boleh@5.869", "juga@6.19", (0.497, 0.429)),                 # unclear "dekat kedepan tempat" dropped
    ("G5", "WA0018", "kita@7.211", "bahru.@8.653", (0.497, 0.429)),
    ("G6", "WA0019", "untuk@1.003", "ni.@6.079", (0.478, 0.456)),
]
FIX = {"pressure": "pesakit", "stroke": "strok", "rehat": "rehab", "puasa": "proses", "dekalvi": "recovery",
       "monastir,": "Mount Austin,", "monastir": "Mount Austin", "johor": "Johor", "bahru.": "Bahru."}


def norm(w):
    return w.lower().strip(".,?!")


def load_words(work, clip):
    out = []
    for w in json.load(open(os.path.join(work, f"{clip}_al.json"))):
        if w["s"] is None:
            continue
        t = w["w"].strip()
        if t.startswith("-") and out:
            out[-1]["w"] += t; out[-1]["e"] = w["e"]; continue
        out.append({"w": t, "s": w["s"], "e": w["e"]})
    return out


def idx(ws, ref):
    txt, t = ref.rsplit("@", 1); t = float(t)
    c = [i for i, w in enumerate(ws) if norm(w["w"]) == norm(txt) and abs(w["s"] - t) < 0.4]
    assert c, (ref, [w["w"] for w in ws])
    return c[0]


# ---------------------------------------------------------------- graphics
_cache = {}


def cache(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


def emoji(ch, size):
    def mk():
        f = ImageFont.truetype(EMOJI_FONT, 109)
        im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor="mm")
        im = im.crop(im.getbbox())
        return im.resize((size, int(size * im.height / im.width)), Image.LANCZOS)
    return cache(("emoji", ch, size), mk)


def caption_pill(text):
    def mk():
        f = K.font(FBOLD, px(0.044)); l, t, r, b = f.getbbox(text)
        padx, pady = px(0.028), px(0.016)
        im = Image.new("RGBA", (r - l + 2 * padx, b - t + 2 * pady), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=px(0.018), fill=(255, 255, 255, 250))
        d.text((padx - l, pady - t), text, font=f, fill=(15, 15, 15))
        return K.shadowed(im, 0.006, 0.35)
    return cache(("cap", text), mk)


def icon_card(ch, label):
    def mk():
        s = px(0.18)
        box = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(box)
        d.rounded_rectangle([0, 0, s - 1, s - 1], radius=px(0.022), fill=(12, 12, 14, 240))
        e = emoji(ch, int(s * 0.62)); box.alpha_composite(e, ((s - e.width) // 2, (s - e.height) // 2))
        f = K.font(FB, px(0.046)); sw = max(2, px(0.005))
        l, t, r, b = f.getbbox(label, stroke_width=sw)
        w = max(s, r - l + 8); im = Image.new("RGBA", (w, s + px(0.012) + (b - t) + 6), (0, 0, 0, 0))
        im.alpha_composite(box, ((w - s) // 2, 0))
        ImageDraw.Draw(im).text((w / 2, s + px(0.012) - t + 3), label, font=f, fill=WHITE, anchor="ma", stroke_width=sw, stroke_fill=(0, 0, 0))
        return K.shadowed(im, 0.006, 0.4)
    return cache(("icon", ch, label), mk)


def collage_word(text, size, cols):
    """'SAVE'-style ransom-note letters (alternating colours, slight rotation, white outline)"""
    def mk():
        f = K.font(FB, px(size)); letters = []
        for i, ch in enumerate(text):
            l, t, r, b = f.getbbox(ch, stroke_width=px(0.008))
            im = Image.new("RGBA", (r - l + 10, b - t + 10), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((5 - l, 5 - t), ch, font=f, fill=cols[i % len(cols)], stroke_width=px(0.008), stroke_fill=WHITE)
            letters.append(im.rotate((-7, 5, -3, 8, -5)[i % 5], expand=True, resample=Image.BICUBIC))
        w = sum(x.width for x in letters) - 6 * (len(letters) - 1); h = max(x.height for x in letters)
        out = Image.new("RGBA", (w, h), (0, 0, 0, 0)); x = 0
        for i, im in enumerate(letters):
            out.alpha_composite(im, (x, (h - im.height) // 2 + (6 if i % 2 else -6) + 6)); x += im.width - 6
        return K.shadowed(out, 0.008, 0.5)
    return cache(("collage", text, size), mk)


def emoji_chip(ch, text, bg, fg, size=0.05):
    def mk():
        f = K.font(FB, px(size)); l, t, r, b = f.getbbox(text); th = b - t
        e = emoji(ch, int(th * 1.5)); padx, pady, gap = px(0.03), px(0.018), px(0.016)
        w = padx + e.width + gap + (r - l) + padx; h = max(e.height, th) + 2 * pady
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=bg)
        im.alpha_composite(e, (padx, (h - e.height) // 2))
        d.text((padx + e.width + gap - l, (h - th) // 2 - t), text, font=f, fill=fg)
        return K.shadowed(im, 0.007, 0.45)
    return cache(("echip", ch, text, bg, fg, size), mk)


def location_card():
    def mk():
        f1, f2 = K.font(FB, px(0.06)), K.font(FBOLD, px(0.046))
        l1, t1, r1, b1 = f1.getbbox("Taman Mount Austin,"); l2, t2, r2, b2 = f2.getbbox("Johor Bahru")
        pin = emoji("\U0001F4CD", px(0.11)); pad, gap, bar = px(0.03), px(0.026), px(0.018)
        tw = max(r1 - l1, r2 - l2); th = (b1 - t1) + px(0.014) + (b2 - t2)
        w = bar + pad + pin.width + gap + tw + pad; h = max(pin.height, th) + 2 * pad
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.03), fill=(255, 255, 255, 250))
        d.rounded_rectangle([0, 0, bar * 2, h - 1], radius=px(0.03), fill=(226, 50, 50)); d.rectangle([bar, 0, bar * 2, h - 1], fill=(255, 255, 255, 250))
        x = bar + pad; im.alpha_composite(pin, (x, (h - pin.height) // 2)); x += pin.width + gap
        y = (h - th) // 2
        d.text((x - l1, y - t1), "Taman Mount Austin,", font=f1, fill=NAVY)
        d.text((x - l2, y + (b1 - t1) + px(0.014) - t2), "Johor Bahru", font=f2, fill=(90, 105, 120))
        return K.shadowed(im, 0.009, 0.5)
    return cache(("loc",), mk)


def grunge_bg():
    def mk():
        rng = np.random.default_rng(5)
        n = rng.normal(0, 1, (H // 6, W // 6)).astype(np.float32)
        n = np.asarray(Image.fromarray(((n - n.min()) / (n.max() - n.min()) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2)), np.float32) / 255
        yy, xx = np.mgrid[0:H, 0:W]
        vig = 1 - 0.55 * (((xx / W - 0.5) ** 2 + (yy / H - 0.45) ** 2) * 2.2)
        base = np.array([22, 30, 28], np.float32)[None, None] + n[..., None] * np.array([38, 46, 40], np.float32)[None, None]
        return Image.fromarray(np.clip(base * vig[..., None], 0, 255).astype(np.uint8))
    return cache(("grunge",), mk)


class Seg:
    def __init__(self, model):
        from ai_edge_litert.interpreter import Interpreter
        self.it = Interpreter(model_path=model); self.it.allocate_tensors()
        self.i, self.o = self.it.get_input_details()[0], self.it.get_output_details()[0]

    def person(self, img):
        x = np.asarray(img.convert("RGB").resize((256, 256), Image.BILINEAR), np.float32)[None] / 255.0
        self.it.set_tensor(self.i["index"], x); self.it.invoke()
        y = self.it.get_tensor(self.o["index"])[0]
        e = np.exp(y - y.max(-1, keepdims=True)); p = 1 - (e[..., 0] / e.sum(-1))  # 1 - P(background)
        m = Image.fromarray((np.clip(p, 0, 1) * 255).astype(np.uint8)).resize(img.size, Image.BILINEAR).filter(ImageFilter.GaussianBlur(px(0.002) + 1))
        return m


def main(raw, work, model, build, out_path):
    os.makedirs(build, exist_ok=True)
    import soundfile as sf
    # ---- segments
    segs, words, f = [], [], 0
    for gid, clip, a, b, face in PLAN:
        ws = load_words(work, clip); ia, ib = idx(ws, a), idx(ws, b)
        pe = ws[ia - 1]["e"] if ia > 0 else 0.0; ns = ws[ib + 1]["s"] if ib + 1 < len(ws) else ws[ib]["e"] + 1
        s_in = max(ws[ia]["s"] - PRE, (pe + ws[ia]["s"]) / 2, 0)
        s_out = min(ws[ib]["e"] + POST, max((ws[ib]["e"] + ns) / 2, ws[ib]["e"] + 0.1), ns - 0.03)
        n = round((s_out - s_in) * FPS)
        segs.append({"g": gid, "clip": clip, "in": s_in, "n": n, "o0": f / FPS, "o1": (f + n) / FPS, "face": face})
        for w in ws[ia:ib + 1]:
            t = w["w"]; k = norm(t)
            t = FIX.get(t.lower(), FIX.get(k, t))
            words.append({"w": t, "s": f / FPS + w["s"] - s_in, "e": f / FPS + w["e"] - s_in, "src": (clip, w["s"]), "g": gid})
        f += n
    body = f; total = body + round(END_CARD * FPS); T = total / FPS
    gstart = {}; gend = {}
    for s in segs:
        gstart.setdefault(s["g"], s["o0"]); gend[s["g"]] = s["o1"]

    def A(clip, txt, occ=1):
        c = [w for w in words if w["src"][0] == clip and norm(w["w"]) == txt]
        return c[occ - 1]["s"]

    # caption chunks (2-4 words, break on punctuation / pauses / group change)
    chunks, cur = [], []
    for i, w in enumerate(words):
        cur.append(w); nx = words[i + 1] if i + 1 < len(words) else None
        if nx is None or len(cur) >= 4 or len(" ".join(x["w"] for x in cur)) >= 20 or w["w"][-1] in ".,?" or nx["g"] != w["g"] or nx["s"] - w["e"] > 0.25:
            chunks.append(cur); cur = []
    caps = []
    for i, c in enumerate(chunks):
        e = c[-1]["e"] + 0.2
        if i + 1 < len(chunks):
            e = min(e, chunks[i + 1][0]["s"])
        caps.append((c[0]["s"], max(e, c[-1]["e"]), " ".join(x["w"].strip(".,") for x in c).lower(), i))
    for i in range(len(caps) - 1):  # caption stays until the next one starts (no flicker)
        caps[i] = (caps[i][0], max(caps[i][1], min(caps[i + 1][0], caps[i][1] + 0.35)), caps[i][2], caps[i][3])

    def zoom_at(t):
        k = max([c[3] for c in caps if c[0] <= t] or [0])
        return 1.04 if k % 2 == 0 else 1.2

    # ---- effects (output time)
    t_enam, t_penting = A("WA0014", "enam"), A("WA0014", "penting")
    t_otak, t_lebih, t_move = A("WA0015", "otak"), A("WA0015", "lebih"), A("WA0015", "movement")
    t_jangan, t_dapat, t_dan, t_kons, t_supaya = A("WA0017", "jangan"), A("WA0017", "dapatkan"), A("WA0017", "dan"), A("WA0017", "konsisten"), A("WA0017", "supaya")
    t_hantar, t_kita = A("WA0018", "hantar"), A("WA0018", "kita")
    t_follow, t_share = A("WA0019", "follow"), A("WA0019", "share")
    BEHIND = (t_enam - 0.05, t_penting + 0.45)                        # title behind the person
    CIRCLE = (gstart["G3"], gend["G3"])                               # spotlight circle
    ICONS = [("\U0001F9E0", "OTAK CEPAT ADAPT", t_otak, t_lebih),
             ("⏳", "JANGAN TUNGGU", t_jangan, t_dapat - 0.1),
             ("\U0001F501", "KONSISTEN", t_kons, t_supaya),
             ]
    LOC = (t_kita - 0.05, gend["G5"])
    t_rehab3, t_recov3 = A("WA0015", "rehab"), A("WA0015", "recovery")
    BROLL = [("WA0020", t_lebih - 0.05, gend["G2"], 1.0), ("WA0022", t_dapat - 0.05, t_dan, 0.5),
             ("WA0023", t_supaya - 0.05, gend["G4"], 0.5), ("WA0021", t_hantar - 0.05, A("WA0018", "boleh", 2) - 0.05, 0.2)]
    INSERTS = [("FOLLOW", "\U0001F514", t_follow - 0.05, t_follow + 1.15), ("SHARE", "\U0001F4E4", t_share - 0.05, t_share + 1.0)]
    BLURS = [s["o0"] for a, s in zip(segs, segs[1:]) if a["clip"] != s["clip"] or a["g"] != s["g"]]

    # ---- audio
    voice = np.zeros(int(T * SR) + SR, np.float32); fade = int(0.012 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
    cache_a = {}
    for s in segs:
        if s["clip"] not in cache_a:
            cache_a[s["clip"]] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(raw, f"{PREFIX}{s['clip']}.mp4"), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                                              capture_output=True, check=True).stdout, np.float32)
        a = cache_a[s["clip"]]; i0 = int(round(s["in"] * SR)); p = a[i0:i0 + int(round(s["n"] / FPS * SR))].copy()
        p *= 0.45 / (np.percentile(np.abs(p), 99.5) + 1e-9)
        p[:fade] *= ramp; p[-fade:] *= ramp[::-1]
        o = int(round(s["o0"] * SR)); voice[o:o + len(p)] += p
    mix = voice.copy()
    cues = [(0.0, "impact", 0.3), (BEHIND[0], "impact", 0.22), (CIRCLE[0] - 0.05, "sparkle", 0.12)]
    cues += [(t0, "pop", 0.16) for _, _, t0, _ in ICONS]
    cues += [(t_rehab3 - 0.1, "pop", 0.15), (t_recov3 - 0.15, "ding", 0.12), (t_rehab3 - 0.2, "riser", 0.08), (LOC[0], "swoosh", 0.12), (LOC[0] + 0.2, "pop", 0.15)]
    cues += [(b0 - 0.15, "swoosh", 0.1) for _, b0, _, _ in BROLL]
    cues += [(t0 - 0.2, "whoosh", 0.16) for t0 in BLURS]
    cues += [(t0, "ding", 0.13) for _, _, t0, _ in INSERTS]
    cues += [(body / FPS - 0.3, "whoosh", 0.18), (body / FPS + 0.35, "ding", 0.1)]
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * SR)); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    bed = MUSIC.duck(MUSIC.generate(T, 0.0), voice, floor_db=-11.0)
    mix[:len(bed)] += bed * 0.15
    mix = mix[:int(T * SR)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), SR)

    # ---- render
    seg_model = Seg(model)
    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    big_logo = ul.resize((px(0.56), int(px(0.56) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
    badge = Image.new("RGBA", (px(0.15), int(px(0.13) * ul.height / ul.width) + px(0.02)), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, badge.width - 1, badge.height - 1], radius=px(0.016), fill=(255, 255, 255, 235))
    badge.alpha_composite(ul.resize((px(0.13), int(px(0.13) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA"), (px(0.01), px(0.01)))
    t6 = K.title("6 BULAN", 0.2, YELLOW, 0.0); tp = K.title("PERTAMA", 0.13, WHITE, 0.0); tg = chip("GOLDEN PERIOD STROK", 0.05, RED, WHITE)

    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "16" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp], stdin=subprocess.PIPE)
    brd, last = {}, None
    for s in segs:
        rd = Reader(os.path.join(raw, f"{PREFIX}{s['clip']}.mp4"), s["in"], s["n"])
        for k in range(s["n"]):
            t = s["o0"] + k / FPS
            img = framed(rd.next(), zoom_at(t), s["face"])
            # spotlight / title-behind effects use the person mask
            if BEHIND[0] <= t < BEHIND[1] or CIRCLE[0] <= t < CIRCLE[1]:
                m = seg_model.person(img)
                if BEHIND[0] <= t < BEHIND[1]:
                    bg = grunge_bg().convert("RGBA"); p = t - BEHIND[0]
                    place(bg, t6, W * 0.5, H * 0.2, ease_out_back(p / 0.25))
                    place(bg, tp, W * 0.5, H * 0.32, ease_out_back((p - 0.12) / 0.25))
                    bg = bg.convert("RGB")
                else:
                    p = t - CIRCLE[0]
                    bg = Image.new("RGB", (W, H), (205, 208, 212)); d = ImageDraw.Draw(bg)
                    r = W * 0.42 * ease_out(p / 0.3)
                    d.ellipse([W / 2 - r, H * 0.42 - r, W / 2 + r, H * 0.42 + r], fill=(252, 252, 252))
                    # rising "recovery" chart drawn BEHIND the person: grid + growing green arrow
                    for gx in range(1, 6):
                        x = W * (0.08 + 0.168 * gx) - W * 0.084
                        d.line([(x, H * 0.24), (x, H * 0.6)], fill=(228, 232, 236), width=max(1, px(0.003)))
                    pts = [(0.06, 0.58), (0.28, 0.5), (0.42, 0.53), (0.62, 0.4), (0.78, 0.42), (0.94, 0.26)]
                    prog = ease_out((t - t_rehab3 + 0.3) / 1.6)
                    if prog > 0:
                        segs_ = []; total_len = 0
                        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                            L = math.hypot((bx - ax) * W, (by - ay) * H); segs_.append(((ax * W, ay * H), (bx * W, by * H), L)); total_len += L
                        left = prog * total_len; path = [segs_[0][0]]
                        for a_, b_, L in segs_:
                            if left >= L:
                                path.append(b_); left -= L
                            else:
                                f_ = left / L; path.append((a_[0] + (b_[0] - a_[0]) * f_, a_[1] + (b_[1] - a_[1]) * f_)); break
                        lw = px(0.022)
                        d.line(path, fill=(40, 185, 95), width=lw, joint="curve")
                        hx, hy = path[-1]; px_, py_ = path[-2]; ang = math.atan2(hy - py_, hx - px_); s_ = px(0.05)
                        d.polygon([(hx + s_ * math.cos(ang), hy + s_ * math.sin(ang)),
                                   (hx + s_ * math.cos(ang + 2.5), hy + s_ * math.sin(ang + 2.5)),
                                   (hx + s_ * math.cos(ang - 2.5), hy + s_ * math.sin(ang - 2.5))], fill=(40, 185, 95))
                img = Image.composite(img, bg, m)
            for j, (clip, b0, b1, si) in enumerate(BROLL):
                if b0 <= t < b1:
                    if j not in brd:
                        brd[j] = Reader(os.path.join(raw, f"{PREFIX}{clip}.mp4"), si, int((b1 - b0) * FPS) + 2)
                    img = framed(brd[j].next(), 1.05 + 0.05 * (t - b0) / max(b1 - b0, 0.1), (0.5, 0.5), 0.5)
                    break
            for t0 in BLURS:  # blur transition around each take change
                dt = abs(t - t0)
                if dt < 0.17:
                    img = img.filter(ImageFilter.GaussianBlur(px(0.03) * (1 - dt / 0.17)))
            last = img; frame = img.convert("RGBA")
            if BEHIND[0] <= t < BEHIND[1]:
                place(frame, tg, W / 2, H * 0.085, pop(t, BEHIND[0] + 0.2), 1 if t >= BEHIND[0] + 0.2 else 0)
            if CIRCLE[0] <= t < CIRCLE[1]:
                e1 = min(1, (CIRCLE[1] - t) / 0.12)
                if t >= t_rehab3 - 0.1:
                    place(frame, emoji_chip("\u26A1", "REHAB AWAL", NAVY, WHITE), W / 2, H * 0.1, pop(t, t_rehab3 - 0.1), e1)
                if t >= t_recov3 - 0.15:
                    place(frame, emoji_chip("\U0001F4C8", "RECOVERY LAGI CEPAT", (40, 170, 90), WHITE, 0.046), W / 2, H * 0.175, pop(t, t_recov3 - 0.15), e1)
            if LOC[0] <= t < LOC[1]:
                p = t - LOC[0]
                place(frame, location_card(), W / 2, H * 0.07 + H * 0.105 * ease_out_back(p / 0.35), 1, min(1, p / 0.12, (LOC[1] - t) / 0.12))
            for ch, label, t0, t1 in ICONS:
                if t0 <= t < t1:
                    place(frame, icon_card(ch, label), W / 2, H * 0.16, pop(t, t0, 0.2), min(1, (t1 - t) / 0.1))
            for name, ch, t0, t1 in INSERTS:  # full-screen green insert (voice continues)
                if t0 <= t < t1:
                    p = t - t0
                    g = Image.new("RGBA", (W, H), INSERT_GREEN + (255,))
                    e = emoji(ch, px(0.32)); place(g, e, W / 2, H * 0.4, ease_out_back(p / 0.25))
                    place(g, collage_word(name, 0.13, [(235, 60, 60), (250, 200, 50), (40, 40, 40)]), W / 2, H * 0.58, ease_out_back((p - 0.08) / 0.25))
                    frame = g
            if not any(t0 <= t < t1 for _, _, t0, t1 in INSERTS):
                for c0, c1, txt, _ in caps:
                    if c0 <= t < c1:
                        place(frame, caption_pill(txt), W / 2, H * 0.635, 0.92 + 0.08 * ease_out_back((t - c0) / 0.12))
                        break
            place(frame, badge, px(0.03), px(0.03), 1, 1, anchor="topleft")
            if not FINAL:
                wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB); place(frame, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
            ff.stdin.write(frame.convert("RGB").tobytes())
        rd.close()
    for r in brd.values():
        r.close()
    for k in range(total - body):
        p = k / FPS
        frame = last.convert("RGBA")
        rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
        if rad < math.hypot(W, H) * 0.55:
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([W / 2 - rad, H / 2 - rad, W / 2 + rad, H / 2 + rad], fill=255)
            frame.paste(Image.new("RGBA", (W, H), logo_bg + (255,)), (0, 0), m)
        else:
            frame = Image.new("RGBA", (W, H), logo_bg + (255,))
        place(frame, big_logo, W / 2, H * 0.28, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
        place(frame, plain("Keluarga kena strok?", 0.06, NAVY, K.FB), W / 2, H * 0.53, 1, ease_out((p - 0.5) / 0.3))
        place(frame, plain("Jangan tunggu. Mula rehab awal.", 0.042, (70, 90, 110)), W / 2, H * 0.58, 1, ease_out((p - 0.65) / 0.3))
        place(frame, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.67, pop(p, 0.9, 0.35) * (1 + 0.035 * math.sin(max(p - 1.3, 0) * 5.5)))
        place(frame, plain("Taman Mount Austin, Johor Bahru", 0.034, (90, 105, 120)), W / 2, H * 0.74, 1, ease_out((p - 1.2) / 0.3))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB); place(frame, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    json.dump({"segments": segs, "captions": caps}, open(os.path.join(build, "timeline.json"), "w"), indent=0, default=str)
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "| groups:", [(g, round(gstart[g], 2), round(gend[g], 2)) for g in gstart])


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:5])

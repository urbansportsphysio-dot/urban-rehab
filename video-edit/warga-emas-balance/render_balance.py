"""Reel "5 tanda awal warga emas berisiko jatuh" (Amirul), same visual language as the stroke reel
(white caption pills, jump-cut zoom, icon cards, title behind the person, green FOLLOW insert, blur transitions)
plus: 1-5 progress tracker, sway effect on "huyung-hayang" and "pening", B-roll hook, demo tails kept.
usage: python render_balance.py <raw_dir> <work_dir> <seg_model.tflite> <build_dir> <out.mp4> [--final]
  work_dir holds <clip>_al.json (forced-aligned words, align.py)
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import W, H, FPS, FINAL, px, chip, plain, place, pop, Reader, framed, ease_out, ease_out_back, NAVY, YELLOW, RED, WHITE, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP  # noqa: E402
from render_ref import emoji, caption_pill, icon_card, collage_word, emoji_chip, location_card, grunge_bg, Seg, INSERT_GREEN, norm  # noqa: E402
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

SR = 48000
PREFIX = "VID-20261126-"
END_CARD, PRE, POST = 3.6, 0.07, 0.14
# (group, clip, first word@t, last word@t, face (x, y) in the source frame, options)
#   zoom: fixed framing (demo shots, whole body), tail: seconds kept after the last word (demo)
PLAN = [
    ("G1", "WA0020", "anda@0.361", "masa.@7.231", (0.498, 0.40), {}),                     # hook
    ("G2", "WA0021", "so@1.005", "jatuh@3.918", (0.516, 0.27), {}),                       # 5 tanda (title behind)
    ("G3", "WA0023", "yang@0.922", "hayang@4.532", (0.522, 0.30), {}),                    # 1 (leading "ok" dropped)
    ("G4", "WA0025", "yang@0.442", "contohnya.@4.818", (0.42, 0.33), {"zoom": 1.0, "tail": 0.35}),   # 2 (better of 2 takes; WA0027 = same line, lower res)
    ("G5", "WA0029", "yang@0.581", "ni@3.685", (0.503, 0.30), {"zoom": 1.0, "tail": 2.75}),         # 3 + stand-up demo
    ("G6", "WA0028", "yang@0.32", "perlahan@3.884", (0.43, 0.34), {"zoom": 1.0}),          # 4 (walking demo)
    ("G7", "WA0030", "dan@0.201", "terjatuh.@3.649", (0.502, 0.33), {"zoom": 1.0}),        # 5 (dizzy demo)
    ("G8", "WA0031", "so@1.081", "selesaikan@8.785", (0.548, 0.28), {}),
    ("G8", "WA0031", "masalah@9.785", "kesimbangan@10.145", (0.548, 0.28), {}),           # 0.56 s pause cut
    ("G9", "WA0032", "so@0.501", "kami.@4.869", (0.529, 0.30), {}),
]
# caption text fixes (lower-case token -> text; None = word not shown in the caption, audio unchanged)
FIX = {"masa.": "muscle.", "berkursi": "dari kerusi", "huyuh": "huyung-hayang", "hayang": None, "sempat": "selalu",
       "apa": "bapa", "maslima": None, "kesimbangan": "keseimbangan", "fisioterapi": "fisioterapi"}
CAP_SKIP = {("WA0023", 4.131)}  # repeated "tu"
SIGNS = [("G3", "\U0001F6B6", "JALAN TAK STABIL"), ("G4", "\U0001F9F1", "BERPAUT PADA DINDING"),
         ("G5", "\U0001FA91", "SUSAH BANGUN DARI KERUSI"), ("G6", "\U0001F463", "LANGKAH PENDEK & PERLAHAN"),
         ("G7", "\U0001F635", "PENING & RASA NAK JATUH")]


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


def duration(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)


_cache = {}


def tracker(cur):
    """1-5 progress dots: done = white, current = yellow (bigger), next = outline"""
    def mk():
        r, gap = px(0.034), px(0.02); w = 5 * 2 * r + 4 * gap + 8; h = 2 * r + 8
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = K.font(K.FB, px(0.036))
        for i in range(5):
            cx, cy = 4 + r + i * (2 * r + gap), h / 2
            if i + 1 == cur:
                d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=YELLOW, outline=(0, 0, 0), width=max(2, px(0.004))); col = NAVY
            elif i + 1 < cur:
                d.ellipse([cx - r * 0.85, cy - r * 0.85, cx + r * 0.85, cy + r * 0.85], fill=(255, 255, 255, 235)); col = (60, 70, 80)
            else:
                d.ellipse([cx - r * 0.85, cy - r * 0.85, cx + r * 0.85, cy + r * 0.85], fill=(0, 0, 0, 110), outline=WHITE, width=max(2, px(0.004))); col = WHITE
            d.text((cx, cy), str(i + 1), font=f, fill=col, anchor="mm")
        return K.shadowed(im, 0.005, 0.45)
    if ("trk", cur) not in _cache:
        _cache[("trk", cur)] = mk()
    return _cache[("trk", cur)]


def sway(img, t, t0, amp):
    """side-to-side wobble (huyung-hayang / dizzy), slight zoom so no edges show"""
    a = amp * math.sin(2 * math.pi * 1.4 * (t - t0)) * min(1, (t - t0) / 0.15)
    z = 1 + abs(math.sin(math.radians(abs(amp)))) * 1.6
    big = img.resize((int(W * z), int(H * z)), Image.BICUBIC).rotate(a, resample=Image.BICUBIC, center=(W * z / 2, H * z * 0.6))
    ox, oy = (big.width - W) // 2, (big.height - H) // 2
    return big.crop((ox, oy, ox + W, oy + H))


def main(raw, work, model, build, out_path):
    os.makedirs(build, exist_ok=True)
    import soundfile as sf
    segs, words, f = [], [], 0
    for gid, clip, a, b, face, opt in PLAN:
        ws = load_words(work, clip); ia, ib = idx(ws, a), idx(ws, b)
        pe = ws[ia - 1]["e"] if ia > 0 else 0.0; ns = ws[ib + 1]["s"] if ib + 1 < len(ws) else ws[ib]["e"] + 1
        s_in = max(ws[ia]["s"] - PRE, (pe + ws[ia]["s"]) / 2, 0)
        if opt.get("tail"):
            s_out = min(ws[ib]["e"] + opt["tail"], duration(os.path.join(raw, f"{PREFIX}{clip}.mp4")) - 0.05)
        else:
            s_out = min(ws[ib]["e"] + POST, max((ws[ib]["e"] + ns) / 2, ws[ib]["e"] + 0.1), ns - 0.03)
        n = round((s_out - s_in) * FPS)
        segs.append({"g": gid, "clip": clip, "in": s_in, "n": n, "o0": f / FPS, "o1": (f + n) / FPS, "face": face, "zoom": opt.get("zoom")})
        for w in ws[ia:ib + 1]:
            t = w["w"]; k = norm(t)
            if (clip, round(w["s"], 3)) in CAP_SKIP:
                t = None
            elif t.lower() in FIX or k in FIX:
                t = FIX.get(t.lower(), FIX.get(k))
            words.append({"w": t, "s": f / FPS + w["s"] - s_in, "e": f / FPS + w["e"] - s_in, "src": (clip, w["s"]), "g": gid, "k": k})
        f += n
    body = f; total = body + round(END_CARD * FPS); T = total / FPS
    gstart, gend = {}, {}
    for s in segs:
        gstart.setdefault(s["g"], s["o0"]); gend[s["g"]] = s["o1"]

    def A(clip, txt, occ=1):
        c = [w for w in words if w["src"][0] == clip and w["k"] == txt]
        return c[occ - 1]["s"]

    shown = [w for w in words if w["w"]]
    chunks, cur = [], []
    for i, w in enumerate(shown):
        cur.append(w); nx = shown[i + 1] if i + 1 < len(shown) else None
        if nx is None or len(cur) >= 4 or len(" ".join(x["w"] for x in cur)) >= 20 or w["w"][-1] in ".,?" or nx["g"] != w["g"] or nx["s"] - w["e"] > 0.25:
            chunks.append(cur); cur = []
    caps = []
    for i, c in enumerate(chunks):
        e = c[-1]["e"] + 0.2
        if i + 1 < len(chunks):
            e = min(e, chunks[i + 1][0]["s"])
        caps.append((c[0]["s"], max(e, c[-1]["e"]), " ".join(x["w"].strip(".,") for x in c).lower(), i))
    for i in range(len(caps) - 1):
        caps[i] = (caps[i][0], max(caps[i][1], min(caps[i + 1][0], caps[i][1] + 0.35)), caps[i][2], caps[i][3])

    def zoom_at(t, s):
        if s["zoom"]:
            return s["zoom"]
        k = max([c[3] for c in caps if c[0] <= t] or [0])
        return 1.04 if k % 2 == 0 else 1.2

    # ---- effect timings (output seconds)
    t_tolong, t_normal, t_sebab = A("WA0020", "tolong"), A("WA0020", "normal"), A("WA0020", "sebab")
    t_kes, t_muscle = A("WA0020", "keseimbangan"), A("WA0020", "masa")
    HOOK = (0.0, t_tolong - 0.05)                                       # B-roll + hook title
    STAMP = (t_normal - 0.05, t_kes - 0.15)
    BEHIND = (gstart["G2"], gend["G2"])
    TRACK = (gstart["G3"], gend["G7"])
    CARDS = []
    for g, ch, label in SIGNS:
        t1 = min(gstart[g] + 2.7, gend[g] - 0.1)
        CARDS.append((g, ch, label, gstart[g] + 0.05, t1))
    SWAY = [(A("WA0023", "huyuh") - 0.1, gend["G3"], 3.2), (A("WA0030", "pening") - 0.1, gend["G7"], 2.4)]
    t_ni3 = [w for w in words if w["src"][0] == "WA0029"][-1]["e"]
    ADUH = (t_ni3 + 0.5, gend["G5"] - 0.1)
    PERLAHAN = (A("WA0028", "perlahan") - 0.05, gend["G6"])
    t_cepat, t_untuk8, t_jumpa = A("WA0031", "cepat-cepat"), A("WA0031", "untuk"), A("WA0031", "jumpa")
    BROLL = [("WA0034", HOOK[0], HOOK[1], 1.0), ("WA0037", t_cepat - 0.05, t_untuk8 - 0.05, 0.5), ("WA0038", t_untuk8 - 0.05, gend["G8"], 1.0)]
    FISIO = (t_jumpa - 0.05, gend["G8"])
    t_follow, t_tekan = A("WA0032", "follow"), A("WA0032", "tekan")
    LOC = (gstart["G9"] + 0.05, t_follow - 0.1)
    LINK = (t_tekan - 0.05, t_follow - 0.1)
    INSERTS = [("FOLLOW", "\U0001F514", t_follow - 0.05, t_follow + 1.15)]
    BLURS = [s["o0"] for a, s in zip(segs, segs[1:]) if a["clip"] != s["clip"]]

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
    cues = [(0.0, "impact", 0.3), (0.35, "pop", 0.15), (STAMP[0], "impact", 0.22), (t_kes - 0.1, "pop", 0.15), (t_muscle - 0.1, "pop", 0.15),
            (BEHIND[0], "impact", 0.24), (BEHIND[0] + 0.2, "riser", 0.07)]
    cues += [(c[3], "pop", 0.17) for c in CARDS] + [(c[3] + 0.05, "tick", 0.12) for c in CARDS]
    cues += [(t0, "whoosh", 0.09) for t0, _, _ in SWAY] + [(ADUH[0], "pop", 0.14), (PERLAHAN[0], "pop", 0.13), (FISIO[0], "ding", 0.12)]
    cues += [(LOC[0], "swoosh", 0.12), (LOC[0] + 0.2, "pop", 0.15), (LINK[0], "pop", 0.13)]
    cues += [(b0 - 0.15, "swoosh", 0.1) for _, b0, _, _ in BROLL[1:]]
    cues += [(t0 - 0.2, "whoosh", 0.16) for t0 in BLURS]
    cues += [(t0, "ding", 0.13) for _, _, t0, _ in INSERTS]
    cues += [(body / FPS - 0.3, "whoosh", 0.18), (body / FPS + 0.35, "ding", 0.1)]
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * SR)); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    bed = MUSIC.duck(MUSIC.generate(T, BEHIND[0]), voice, floor_db=-10.0)
    mix[:len(bed)] += bed * 0.2  # louder bed (client preference)
    mix = mix[:int(T * SR)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), SR)

    # ---- render
    seg_model = Seg(model)
    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    big_logo = ul.resize((px(0.56), int(px(0.56) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
    badge = Image.new("RGBA", (px(0.15), int(px(0.13) * ul.height / ul.width) + px(0.02)), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, badge.width - 1, badge.height - 1], radius=px(0.016), fill=(255, 255, 255, 235))
    badge.alpha_composite(ul.resize((px(0.13), int(px(0.13) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA"), (px(0.01), px(0.01)))
    h1 = K.title("MAK AYAH SELALU", 0.075, WHITE, 0.01); h2 = K.title("HILANG IMBANGAN?", 0.082, YELLOW, 0.011)
    t5 = K.title("5 TANDA", 0.2, YELLOW, 0.0)
    tg = emoji_chip("⚠", "WARGA EMAS BERISIKO JATUH", RED, WHITE, 0.045)

    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "16" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp], stdin=subprocess.PIPE)
    brd, last = {}, None
    for s in segs:
        rd = Reader(os.path.join(raw, f"{PREFIX}{s['clip']}.mp4"), s["in"], s["n"])
        for k in range(s["n"]):
            t = s["o0"] + k / FPS
            img = framed(rd.next(), zoom_at(t, s), s["face"])
            if BEHIND[0] <= t < BEHIND[1]:  # title behind the person
                m = seg_model.person(img)
                bg = grunge_bg().convert("RGBA"); p = t - BEHIND[0]
                place(bg, t5, W * 0.5, H * 0.2, ease_out_back(p / 0.25))
                img = Image.composite(img, bg.convert("RGB"), m)
            for j, (clip, b0, b1, si) in enumerate(BROLL):
                if b0 <= t < b1:
                    if j not in brd:
                        brd[j] = Reader(os.path.join(raw, f"{PREFIX}{clip}.mp4"), si, int((b1 - b0) * FPS) + 2)
                    img = framed(brd[j].next(), 1.05 + 0.06 * (t - b0) / max(b1 - b0, 0.1), (0.5, 0.5), 0.5)
                    break
            for t0, t1, amp in SWAY:
                if t0 <= t < t1:
                    img = sway(img, t, t0, amp)
            for t0 in BLURS:
                dt = abs(t - t0)
                if dt < 0.17:
                    img = img.filter(ImageFilter.GaussianBlur(px(0.03) * (1 - dt / 0.17)))
            last = img; frame = img.convert("RGBA")
            if HOOK[0] <= t < HOOK[1]:
                a_ = min(1, (HOOK[1] - t) / 0.12)
                place(frame, h1, W / 2, H * 0.16, pop(t, 0.15, 0.25), a_)
                place(frame, h2, W / 2, H * 0.225, pop(t, 0.35, 0.25), a_)
            if STAMP[0] <= t < STAMP[1]:
                place(frame, K.stamp("BUKAN NORMAL!"), W / 2, H * 0.17, 0.82 * pop(t, STAMP[0], 0.2), min(1, (STAMP[1] - t) / 0.1))
            if t_kes - 0.1 <= t < gend["G1"]:
                e1 = min(1, (gend["G1"] - t) / 0.12)
                place(frame, emoji_chip("⚖", "BAIKI KESEIMBANGAN", NAVY, WHITE, 0.046), W / 2, H * 0.12, pop(t, t_kes - 0.1), e1)
                if t >= t_muscle - 0.1:
                    place(frame, emoji_chip("\U0001F4AA", "KUATKAN OTOT", (40, 170, 90), WHITE, 0.046), W / 2, H * 0.19, pop(t, t_muscle - 0.1), e1)
            if BEHIND[0] <= t < BEHIND[1]:
                place(frame, tg, W * 0.58, H * 0.085, pop(t, BEHIND[0] + 0.25), min(1, (BEHIND[1] - t) / 0.1))
            if TRACK[0] <= t < TRACK[1]:
                n_ = sum(1 for g, *_ in SIGNS if gstart[g] <= t)
                place(frame, tracker(n_), W * 0.58, px(0.075), 1)
            for g, ch, label, t0, t1 in CARDS:
                if t0 <= t < t1:
                    place(frame, icon_card(ch, label), W / 2, H * 0.165, pop(t, t0, 0.2), min(1, (t1 - t) / 0.1))
            if ADUH[0] <= t < ADUH[1]:
                place(frame, emoji_chip("\U0001F623", "ADUH, SUSAH NAK BANGUN", RED, WHITE, 0.044), W / 2, H * 0.74, pop(t, ADUH[0]), min(1, (ADUH[1] - t) / 0.1))
            if PERLAHAN[0] <= t < PERLAHAN[1]:
                place(frame, emoji_chip("\U0001F422", "PERLAHAN", NAVY, WHITE, 0.05), W / 2, H * 0.74, pop(t, PERLAHAN[0]), min(1, (PERLAHAN[1] - t) / 0.1))
            if FISIO[0] <= t < FISIO[1]:
                place(frame, emoji_chip("✅", "JUMPA FISIOTERAPI", (40, 170, 90), WHITE, 0.05), W / 2, H * 0.13, pop(t, FISIO[0]), min(1, (FISIO[1] - t) / 0.1))
            if LOC[0] <= t < LOC[1]:
                p = t - LOC[0]
                place(frame, location_card(), W / 2, H * 0.07 + H * 0.105 * ease_out_back(p / 0.35), 1, min(1, p / 0.12, (LOC[1] - t) / 0.12))
            if LINK[0] <= t < LINK[1]:
                place(frame, emoji_chip("\U0001F517", "LINK DI BIO", WHITE, NAVY, 0.042), W / 2, H * 0.275, pop(t, LINK[0]), min(1, (LINK[1] - t) / 0.1))
            for name, ch, t0, t1 in INSERTS:
                if t0 <= t < t1:
                    p = t - t0
                    g_ = Image.new("RGBA", (W, H), INSERT_GREEN + (255,))
                    place(g_, emoji(ch, px(0.32)), W / 2, H * 0.4, ease_out_back(p / 0.25))
                    place(g_, collage_word(name, 0.13, [(235, 60, 60), (250, 200, 50), (40, 40, 40)]), W / 2, H * 0.58, ease_out_back((p - 0.08) / 0.25))
                    frame = g_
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
        place(frame, plain("Mak ayah selalu hilang imbangan?", 0.052, NAVY, K.FB), W / 2, H * 0.53, 1, ease_out((p - 0.5) / 0.3))
        place(frame, plain("Jumpa fisioterapi kami.", 0.042, (70, 90, 110)), W / 2, H * 0.58, 1, ease_out((p - 0.65) / 0.3))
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
    for c in caps:
        print(f"  {c[0]:6.2f} {c[2]}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:5])

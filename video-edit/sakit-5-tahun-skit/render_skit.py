"""Skit: "Sakit 5 tahun, nak sembuh sekali datang?" (sakit bahu), dialogue in Malay.

Two takes (VID-20261202-WA0003 / WA0004), therapist (black scrubs, left) treating a patient's shoulder on the bed.
Transcript: words.json (faster-whisper large-v3, word timestamps). Pauses > ~0.3 s and the dead air before/after
each line are cut; each line is one segment. Original dialogue audio is kept (cleaned), with a light music bed
ducked under speech and SFX on the beats.

usage: python render_skit.py <raw_dir> <build_dir> <out.mp4> [--final] [--music] [--seg=selfie_multiclass.tflite] [--audit]
"""
import json, math, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import (W, H, FPS, FINAL, px, chip, plain, place, pop, Reader, framed, ease_out, ease_out_back,  # noqa: E402
                 NAVY, WHITE, RED, YELLOW, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP)
import sfx as SFX  # noqa: E402
import skit_music as MUS  # noqa: E402

PREFIX = "VID-20261202-"
FBD = "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf"
SR = 48000
NO_MUSIC = "--music" not in sys.argv  # default: no background music (client, 2 Dis); --music adds the marimba bed
HOOK = [("SAKIT 5 TAHUN,", "w"), ("NAK SEMBUH", "y"), ("SEKALI DATANG?", "y")]
# caption text fixes (whisper -> what is said / readable)
DROP = {("WA0004", 2.96)}            # "Kau" (filler before the answer)
FIX = {"Ok,": "Okay,"}
FIX_AT = {("WA0004", 7.34): "boleh?"}  # "Kalau hari ni tak boleh?" is a question
# (clip, src_in, src_out, zoom, focus(x, y), extras)
SEGS = [
    ("WA0003", 1.55, 3.80, 1.00, (0.5, 0.5), {}),
    ("WA0003", 3.92, 5.82, 1.00, (0.5, 0.5), {}),
    ("WA0003", 5.82, 6.60, 1.18, (0.45, 0.55), {"big": "5 TAHUN?!"}),
    ("WA0003", 6.62, 8.08, 1.00, (0.5, 0.5), {}),
    ("WA0003", 8.30, 10.45, 1.00, (0.5, 0.5), {"chip": ("TAHAN SAKIT: 5 TAHUN", RED)}),
    # ("WA0003", 10.95, 12.45, 1.55, (0.24, 0.47), {"break": True}),  # "Okay jap. Stop jap." to camera: removed (client, 2 Dis)
    ("WA0004", 0.50, 2.60, 1.00, (0.5, 0.5), {}),
    ("WA0004", 2.90, 5.45, 1.00, (0.5, 0.5), {}),
    ("WA0004", 6.10, 7.75, 1.00, (0.5, 0.5), {"chip": ("SEMBUH DALAM 1 SESI?", NAVY)}),
    ("WA0004", 7.95, 11.10, 1.00, (0.5, 0.5), {"stamp": ("BARU SEKALI DATANG!", 1.8)}),
]
END_CARD = 3.2
# TikTok safe zone (client screenshot, 2 Dis): phones taller than 9:16 crop ~9% off each side; the status bar + tabs
# cover the top ~12%, the username / caption / location cover the bottom ~28%, the like/share column the right ~14%.
SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 0.10, 0.86, 0.12, 0.72
CX = (SAFE_X0 + SAFE_X1) / 2          # graphics centre (slightly left of the frame centre)
SAFE_W = SAFE_X1 - SAFE_X0
TOP_Y = 0.195     # hook, under the logo
# heads (MediaPipe, every shot): therapist x 0.00-0.35 / y 0.41-0.60, patient x 0.68-1.00 / y 0.59-0.76.
# Free space inside the safe zone: the band between the hook and the therapist's hair (y 0.33-0.40) and the
# curtain/bed area right of the therapist and above the patient (x 0.37-0.85, y 0.42-0.57).
CAP_CX, CAP_Y, CAP_W = 0.61, 0.495, 0.46   # captions in that right-middle area
BIG_Y = 0.365                              # chips / big word / stamp, between hook and heads


def lines_for(words, clip, a, b):
    out = []
    for w in words[f"{PREFIX}{clip}.wav"]:
        if a - 0.05 <= w["s"] < b and (clip, w["s"]) not in DROP:
            out.append(dict(w, w=FIX_AT.get((clip, w["s"]), FIX.get(w["w"], w["w"]))))
    return out


def caption_img(ws, t):
    """Kinetic caption: spoken words white, current word on a yellow box, upcoming words faint."""
    f = K.font(K.FB, px(0.052)); sw = max(2, px(0.005)); gap = f.getlength(" ")
    rows, cur, wsum = [], [], 0
    for w in ws:
        lw = f.getlength(w["w"])
        if cur and wsum + gap + lw > W * CAP_W:
            rows.append(cur); cur, wsum = [], 0
        cur.append((w, lw)); wsum += (gap if wsum else 0) + lw
    rows.append(cur)
    lh = int(px(0.052) * 1.35)
    img = Image.new("RGBA", (W, lh * len(rows) + 2 * sw + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for r, row in enumerate(rows):
        tot = sum(l for _, l in row) + gap * (len(row) - 1); x = W * CAP_CX - tot / 2; y = sw + 5 + r * lh + lh / 2
        for w, lw in row:
            if w["s"] <= t < w["e"]:
                d.rounded_rectangle([x - px(0.012), y - lh * 0.42, x + lw + px(0.012), y + lh * 0.42], radius=px(0.014), fill=YELLOW)
                d.text((x, y), w["w"], font=f, fill=NAVY, anchor="lm")
            else:
                a = 255 if t >= w["s"] else 110
                d.text((x, y), w["w"], font=f, fill=(255, 255, 255, a), anchor="lm", stroke_width=sw, stroke_fill=(0, 0, 0, a))
            x += lw + gap
    return img


def fit_font(texts, size, maxw):
    while size > 0.02 and max(K.font(K.FB, px(size)).getlength(t) for t in texts) > maxw:
        size -= 0.002
    return size


def hook_img():
    size = fit_font([t for t, _ in HOOK], 0.066, W * SAFE_W * 0.96); f = K.font(K.FB, px(size)); sw = max(3, px(0.007))
    lh = px(size) * 1.18
    img = Image.new("RGBA", (W, int(lh * len(HOOK) + px(0.02))), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for i, (t, c) in enumerate(HOOK):
        d.text((W * CX, lh * (i + 0.55)), t, font=f, fill=WHITE if c == "w" else YELLOW, anchor="mm", stroke_width=sw, stroke_fill=(0, 0, 0))
    return img


def big_word(text, col=RED):
    f = K.font(K.FB, px(fit_font([text], 0.10, W * SAFE_W * 0.9))); sw = max(4, px(0.01)); l, t, r, b = f.getbbox(text, stroke_width=sw)
    img = Image.new("RGBA", (r - l + 10, b - t + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.text((5 - l, 5 - t), text, font=f, fill=col, stroke_width=sw, stroke_fill=WHITE)
    return K.shadowed(img)


def stamp(text):
    f = K.font(K.FB, px(fit_font([text], 0.058, W * SAFE_W * 0.8))); l, t, r, b = f.getbbox(text); pw, ph = px(0.035), px(0.018); lw = max(3, px(0.008))
    w, h = r - l + 2 * pw, b - t + 2 * ph
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=px(0.02), fill=(232, 52, 52, 240), outline=WHITE, width=lw)
    d.text((pw - l, ph - t), text, font=f, fill=WHITE)
    return K.shadowed(img.rotate(-3, expand=True, resample=Image.BICUBIC))


def record_scratch():
    t = np.arange(int(0.42 * SR)) / SR
    f = 2600 * np.exp(-t / 0.09) + 180
    car = np.sin(2 * np.pi * np.cumsum(f) / SR)
    noise = np.random.default_rng(3).standard_normal(len(t))
    x = (0.6 * car + 0.5 * noise * (0.5 + 0.5 * car)) * np.exp(-t / 0.16) * np.minimum(t / 0.004, 1)
    return (x / np.max(np.abs(x)) * 0.85).astype(np.float64)


def seg_audio(path, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-i", path, "-t", f"{b - a:.3f}", "-vn", "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    n = int(0.012 * SR)
    if len(x) > 2 * n:
        x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n)
    return x


def main(raw, build, out_path, seg_model=None, audit=False):
    os.makedirs(build, exist_ok=True); os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    words = json.load(open(os.path.join(HERE, "words.json")))
    plan, f0 = [], 0
    for sg in SEGS:
        n = round((sg[2] - sg[1]) * FPS); plan.append(sg + (n, f0)); f0 += n
    body = f0; total = body + round(END_CARD * FPS); T = total / FPS
    hook = hook_img()

    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    big_logo = ul.resize((px(0.55), int(px(0.55) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
    badge = Image.new("RGBA", (px(0.12), int(px(0.10) * ul.height / ul.width) + px(0.02)), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, badge.width - 1, badge.height - 1], radius=px(0.018), fill=(255, 255, 255, 235))
    badge.alpha_composite(ul.resize((px(0.10), int(px(0.10) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA"), (px(0.01), px(0.01)))

    seg = None
    if seg_model:
        sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
        from render_short import HeadSeg  # noqa: E402
        seg = HeadSeg(seg_model)
    hits, events, speech = [], [], []
    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "16" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
                          + enc + [tmp], stdin=subprocess.PIPE)

    def wm(fr):
        if not FINAL:
            w_ = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
            place(fr, w_, W - px(0.04) - w_.width, H - px(0.06), anchor="topleft")

    def write(fr, clean, fi, fx_only=False):
        wm(fr)
        if seg is not None and audit and fi % 3 == 0 and not fx_only:  # grey-out on the break is an effect, not a graphic
            m = seg.head_mask(clean)
            diff = np.abs(np.asarray(fr.convert("RGB"), np.int16) - np.asarray(clean, np.int16)).sum(-1) > 24
            o = int((diff & m).sum())
            if o > 0.002 * max(1, int(m.sum())):
                hits.append((round(fi / FPS, 2), round(o / max(1, int(m.sum())), 3)))
                fr.convert("RGB").save(os.path.join(build, f"audit_{fi:04d}.png"))
        ff.stdin.write(fr.convert("RGB").tobytes())

    audio = []
    last = None
    for i, (clip, a, b, z, foc, ex, n, start) in enumerate(plan):
        ts = start / FPS
        ws = lines_for(words, clip, a, b)
        for w in ws:
            speech.append((ts + w["s"] - a, ts + w["e"] - a))
        audio.append(seg_audio(os.path.join(raw, f"{PREFIX}{clip}.mp4"), a, a + n / FPS))
        if "big" in ex:
            events += [(ts + 0.02, "impact", 0.35), (ts + 0.02, "pop", 0.4)]
        if "chip" in ex:
            events.append((ts + 0.25, "pop", 0.35))
        if "break" in ex:
            events.append((ts + 0.2, "scratch", 0.55))
        if "stamp" in ex:
            events += [(ts + ex["stamp"][1], "impact", 0.55)]
        rd = Reader(os.path.join(raw, f"{PREFIX}{clip}.mp4"), a, n)
        for k in range(n):
            t = k / FPS; src = rd.next()
            if "break" in ex:  # snap zoom onto the therapist as he turns to camera
                zz = 1 + (z - 1) * ease_out(max(0, t - 0.2) / 0.25)
                fx = 0.5 + (foc[0] - 0.5) * ease_out(max(0, t - 0.2) / 0.25); fy = 0.5 + (foc[1] - 0.5) * ease_out(max(0, t - 0.2) / 0.25)
                last = framed(src, zz, (fx, fy), face_y=0.5)
            elif z > 1.0:  # punch-in for the "5 tahun?!" reaction
                zz = 1 + (z - 1) * ease_out(t / 0.15)
                last = framed(src, zz, foc, face_y=0.55)
            else:
                last = framed(src, 1.0 + 0.012 * k / n, foc, face_y=0.5)
            fr = last.convert("RGBA")
            if "break" in ex and t > 0.2:  # desaturate: "breaking the fourth wall"
                g = last.convert("L").convert("RGB")
                fr = Image.blend(last, g, min(0.85, (t - 0.2) / 0.15)).convert("RGBA")
            fr.alpha_composite(hook, (0, int(H * TOP_Y)))
            ta = a + t
            cap = [w for w in ws]
            if cap:
                place(fr, caption_img(cap, ta), W / 2, H * CAP_Y, 1, 1)  # caption_img centres rows on CAP_CX
            if "big" in ex:
                place(fr, big_word(ex["big"]), W * CX, H * BIG_Y, 0.5 + 0.5 * ease_out_back(t / 0.22) + 0.03 * math.sin(t * 40) * max(0, 1 - t / 0.4), 1)
            if "chip" in ex:
                txt, col = ex["chip"]
                place(fr, chip(txt, 0.05, col, WHITE), W * CX, H * BIG_Y, pop(t, 0.25, 0.3), 1)
            if "stamp" in ex and t >= ex["stamp"][1]:
                tt = t - ex["stamp"][1]
                place(fr, stamp(ex["stamp"][0]), W * CX, H * BIG_Y, 1.6 - 0.6 * ease_out(tt / 0.16), ease_out(tt / 0.06))
            place(fr, badge, int(W * (SAFE_X0 + 0.01)), int(H * (SAFE_Y0 + 0.005)), 1, 1, anchor="topleft")
            write(fr, last, start + k, "break" in ex and t > 0.2)
        rd.close()
        if i:
            events.append((ts - 0.05, "swoosh", 0.18 if plan[i - 1][0] == clip else 0.4))

    e0 = body
    events += [(e0 / FPS + 0.02, "whoosh", 0.4), (e0 / FPS + 0.6, "ding", 0.35), (e0 / FPS + 1.2, "pop", 0.4)]
    for k in range(total - e0):
        p = k / FPS
        fr = last.convert("RGBA")
        rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
        if rad < math.hypot(W, H) * 0.55:
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([W / 2 - rad, H / 2 - rad, W / 2 + rad, H / 2 + rad], fill=255)
            fr.paste(Image.new("RGBA", (W, H), logo_bg + (255,)), (0, 0), m)
        else:
            fr = Image.new("RGBA", (W, H), logo_bg + (255,))
        place(fr, big_logo, W * CX, H * 0.3, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
        place(fr, plain("Sakit dah lama? Jangan tunggu lagi.", 0.043, NAVY, K.FB), W * CX, H * 0.52, 1, ease_out((p - 0.45) / 0.3))
        place(fr, plain("Lagi lama tunggu, lagi lama nak pulih.", 0.038, (70, 90, 110)), W * CX, H * 0.56, 1, ease_out((p - 0.65) / 0.3))
        place(fr, chip("WhatsApp  " + WHATSAPP, 0.05, WA_GREEN, WHITE), W * CX, H * 0.64, pop(p, 1.1, 0.35) * (1 + 0.035 * math.sin(max(p - 1.5, 0) * 5.5)))
        wm(fr)
        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()

    # ---- audio: cleaned dialogue + ducked music bed + SFX
    import soundfile as sf
    n_s = int(T * SR) + SR
    dia = np.zeros(n_s); pos = 0
    for x in audio:
        dia[pos:pos + len(x)] += x[:max(0, n_s - pos)]; pos += len(x)
    dwav, dclean = os.path.join(build, "dia.wav"), os.path.join(build, "dia_clean.wav")
    sf.write(dwav, dia[:int(T * SR)].astype(np.float32), SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", dwav, "-af", "highpass=f=90,afftdn=nf=-30,loudnorm=I=-16:TP=-2:LRA=9", "-ar", str(SR), dclean], check=True)
    dia = sf.read(dclean)[0].astype(np.float64)
    dia = np.pad(dia, (0, max(0, n_s - len(dia))))[:n_s]
    fx = np.zeros(n_s)
    bank = dict(SFX.BANK); bank["scratch"] = record_scratch
    for t0, name, g in events:
        x = bank[name](); s0 = int(max(t0, 0) * SR); fx[s0:s0 + len(x)] += g * x[:max(0, n_s - s0)]
    mix = dia + 0.5 * fx
    if not NO_MUSIC:
        mus = MUS.groove(n_s, 0.0, T, 0.0); mus = mus / (np.max(np.abs(mus)) + 1e-9)
        duck = np.full(n_s, 0.22)
        for s0, s1 in speech:
            duck[int(max(0, s0 - 0.1) * SR):int((s1 + 0.15) * SR)] = 0.09
        k = int(0.08 * SR); duck = np.convolve(duck, np.ones(k) / k, mode="same")
        for brk in [p for p in plan if "break" in p[5]]:  # music cuts on the fourth-wall break
            duck[int((brk[7] / FPS + 0.2) * SR):int((brk[7] + brk[6]) / FPS * SR)] = 0
        mix += duck * mus
    mix = mix[:int(T * SR)]
    fo = int(0.8 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
    wav = os.path.join(build, "mix.wav")
    sf.write(wav, np.stack([mix, mix], 1).astype(np.float32), SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", wav, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", out_path], check=True)
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "cuts at", [round(p[7] / FPS, 2) for p in plan] + [round(body / FPS, 2)])
    if seg is not None and audit:
        print("AUDIT", "0 frames with graphics on a head" if not hits else f"{len(hits)} frames: {hits}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    opt = {x.split("=")[0]: (x.split("=", 1)[1] if "=" in x else True) for x in sys.argv[1:] if x.startswith("--")}
    main(*a[:3], seg_model=opt.get("--seg"), audit=bool(opt.get("--audit")))

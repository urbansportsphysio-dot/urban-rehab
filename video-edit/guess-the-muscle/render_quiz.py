"""'Can they guess all the muscles?': Sports Therapist (left) vs Admin (right), in the client's reference format
(TikTok 'Can they guess all of the body parts? Physical therapist vs Personal trainer').

Layout (faces at ~0.40H/0.45H, heads start ~0.37H): title band at the top, name labels just above the heads,
the called muscle in big blue text between title and labels, check/cross + running score over the legs.
usage: python render_quiz.py <clip.mp4> <build_dir> <out.mp4> [--final]
"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import W, H, FPS, FINAL, px, chip, plain, place, pop, Reader, framed, ease_out, ease_out_back, NAVY, WHITE, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP  # noqa: E402
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

SR = 48000
BLUE, DARK = (64, 170, 245), (8, 24, 48)
GREEN, RED = (40, 200, 90), (232, 48, 48)
ST_X, AD_X = 0.245, 0.73          # face x of Sports Therapist / Admin
END_CARD = 3.8
# (src_in, src_out, call word start (src), mark time (src: both have pointed), term, therapist correct, admin correct)
ROUNDS = [
    (7.55, 11.30, 7.78, 10.20, "Biceps", True, True),
    (11.35, 16.60, 11.60, 14.80, "Abdominals", True, False),
    (16.65, 22.30, 16.93, 20.40, "Quadriceps", True, False),
    (22.40, 27.70, 22.65, 26.60, "Gastrocnemius", True, False),
    (29.55, 34.90, 29.79, 33.40, "Upper Trapezius", True, False),
    (35.25, 40.19, 36.17, 39.00, "Bilateral Neck", True, False),
]


def outlined(text, size, fill, stroke, sw, font=None):
    f = K.font(font or K.FB, px(size)); s = max(2, px(sw))
    l, t, r, b = f.getbbox(text, stroke_width=s)
    img = Image.new("RGBA", (r - l + 6, b - t + 6), (0, 0, 0, 0))
    ImageDraw.Draw(img).text((3 - l, 3 - t), text, font=f, fill=fill, stroke_width=s, stroke_fill=stroke)
    return img


def label(text):
    f = K.font(K.FBOLD, px(0.034)); l, t, r, b = f.getbbox(text); pad = px(0.014)
    img = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, img.width - 1, img.height - 1], radius=px(0.01), fill=(255, 255, 255, 235))
    d.text((pad - l, pad - t), text, font=f, fill=(20, 20, 20))
    return img


def mark(ok):
    s = px(0.2); img = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    lw = max(6, s // 7)
    pts = [(s * .14, s * .55), (s * .4, s * .8), (s * .88, s * .2)] if ok else None
    for width, col in ((lw + max(4, s // 22) * 2, WHITE), (lw, GREEN if ok else RED)):
        if ok:
            d.line(pts, fill=col, width=width, joint="curve")
            for p in (pts[0], pts[2]):
                d.ellipse([p[0] - width / 2, p[1] - width / 2, p[0] + width / 2, p[1] + width / 2], fill=col)
        else:
            for a, b in (((s * .18, s * .18), (s * .82, s * .82)), ((s * .18, s * .82), (s * .82, s * .18))):
                d.line([a, b], fill=col, width=width)
    return img


def buzzer():
    t = np.arange(int(0.42 * SR)) / SR
    x = sum(np.sign(np.sin(2 * np.pi * f * t)) for f in (146.8, 155.6)) * 0.5
    return (x * np.minimum(t / 0.01, 1) * np.minimum((0.42 - t) / 0.05, 1)).astype(np.float32) * 0.6


def main(src_path, build, out_path):
    os.makedirs(build, exist_ok=True)
    import soundfile as sf
    # ---- timeline
    tl, f = [], 0
    for i, (a, b, call, mk, term, st_ok, ad_ok) in enumerate(ROUNDS):
        n = round((b - a) * FPS)
        tl.append({"i": i, "in": a, "n": n, "o0": f / FPS, "call": f / FPS + call - a, "mark": f / FPS + mk - a,
                   "term": term, "st": st_ok, "ad": ad_ok}); f += n
    body = f; total = body + round(END_CARD * FPS); T = total / FPS
    st_score, ad_score = [], []
    s1 = s2 = 0
    for r in tl:
        s1 += r["st"]; s2 += r["ad"]; st_score.append(s1); ad_score.append(s2)

    # ---- audio: original audio (caller + reactions) + sfx + light music
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", src_path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    voice = np.zeros(int(T * SR) + SR, np.float32); fade = int(0.015 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
    for r in tl:
        i0 = int(round(r["in"] * SR)); p = a[i0:i0 + int(round(r["n"] / FPS * SR))].copy()
        p[:fade] *= ramp; p[-fade:] *= ramp[::-1]; o = int(round(r["o0"] * SR)); voice[o:o + len(p)] += p
    voice *= 0.5 / (np.percentile(np.abs(voice[voice != 0]), 99.9) + 1e-9)
    mix = voice.copy()
    cues = [(0.0, "impact", 0.3)]
    for r in tl:
        cues.append((r["call"] + 0.05, "pop", 0.16))
        cues.append((r["mark"], "ding", 0.14))
    cues += [(body / FPS - 0.3, "whoosh", 0.18), (body / FPS + 0.35, "ding", 0.1)]
    bank = {"buzz": buzzer()}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = int(t * SR); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    for r in tl:
        if not r["ad"]:
            i0 = int((r["mark"] + 0.35) * SR); s_ = bank["buzz"]; mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * 0.22
        else:
            i0 = int((r["mark"] + 0.35) * SR); s_ = SFX.BANK["ding"](); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * 0.14
    bed = MUSIC.duck(MUSIC.generate(T, 0.0), voice, floor_db=-14.0)
    mix[:len(bed)] += bed * 0.09
    mix = mix[:int(T * SR)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), SR)

    # ---- static graphics
    title1 = outlined("Can they guess", 0.07, WHITE, (0, 0, 0), 0.007)
    title2 = outlined("all the muscles?", 0.07, WHITE, (0, 0, 0), 0.007)
    lab_st, lab_ad, vs = label("Sports Therapist"), label("Admin"), outlined("Vs", 0.04, WHITE, (0, 0, 0), 0.004)
    terms = {r["term"]: outlined(r["term"], 0.085 if len(r["term"]) < 13 else 0.074, BLUE, DARK, 0.008) for r in tl}
    marks = {True: mark(True), False: mark(False)}
    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    big_logo = ul.resize((px(0.56), int(px(0.56) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
    badge = Image.new("RGBA", (px(0.15), int(px(0.13) * ul.height / ul.width) + px(0.02)), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, badge.width - 1, badge.height - 1], radius=px(0.016), fill=(255, 255, 255, 235))
    badge.alpha_composite(ul.resize((px(0.13), int(px(0.13) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA"), (px(0.01), px(0.01)))
    Y_TITLE1, Y_TITLE2, Y_TERM, Y_LAB, Y_MARK, Y_SCORE = H * 0.125, H * 0.168, H * 0.245, H * 0.322, H * 0.79, H * 0.87

    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "17" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp], stdin=subprocess.PIPE)
    last = None
    for r in tl:
        rd = Reader(src_path, r["in"], r["n"])
        for k in range(r["n"]):
            t = r["o0"] + k / FPS
            last = framed(rd.next(), 1.0 + 0.03 * (t / (body / FPS)), (0.5, 0.45), 0.45)
            fr = last.convert("RGBA")
            # title + labels (persistent, like the reference)
            place(fr, title1, W / 2, Y_TITLE1); place(fr, title2, W / 2, Y_TITLE2)
            place(fr, lab_st, W * ST_X, Y_LAB); place(fr, lab_ad, W * AD_X, Y_LAB); place(fr, vs, W * 0.49, Y_LAB)
            # called muscle
            if t >= r["call"]:
                place(fr, terms[r["term"]], W / 2, Y_TERM, pop(t, r["call"], 0.2))
            # marks + running scores
            if t >= r["mark"]:
                place(fr, marks[r["st"]], W * ST_X, Y_MARK, pop(t, r["mark"], 0.22))
                place(fr, outlined(str(st_score[r["i"]]), 0.07, WHITE, (0, 0, 0), 0.006), W * ST_X, Y_SCORE, pop(t, r["mark"] + 0.1, 0.2))
            if t >= r["mark"] + 0.35:
                place(fr, marks[r["ad"]], W * AD_X, Y_MARK, pop(t, r["mark"] + 0.35, 0.22))
                place(fr, outlined(str(ad_score[r["i"]]), 0.07, WHITE, (0, 0, 0), 0.006), W * AD_X, Y_SCORE, pop(t, r["mark"] + 0.45, 0.2))
            place(fr, badge, px(0.03), px(0.03), 1, 1, anchor="topleft")
            if not FINAL:
                wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
                place(fr, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
            ff.stdin.write(fr.convert("RGB").tobytes())
        rd.close()
    # ---- end card: final score then CTA
    for k in range(total - body):
        p = k / FPS
        fr = last.convert("RGBA")
        rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
        if rad < math.hypot(W, H) * 0.55:
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([W / 2 - rad, H / 2 - rad, W / 2 + rad, H / 2 + rad], fill=255)
            fr.paste(Image.new("RGBA", (W, H), logo_bg + (255,)), (0, 0), m)
        else:
            fr = Image.new("RGBA", (W, H), logo_bg + (255,))
        place(fr, big_logo, W / 2, H * 0.24, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
        place(fr, plain("FINAL SCORE", 0.04, (110, 125, 140), K.FB), W / 2, H * 0.43, 1, ease_out((p - 0.4) / 0.3))
        place(fr, plain(f"Sports Therapist  {st_score[-1]}/{len(tl)}", 0.056, (30, 140, 70), K.FB), W / 2, H * 0.48, 1, ease_out((p - 0.5) / 0.3))
        place(fr, plain(f"Admin  {ad_score[-1]}/{len(tl)}", 0.056, (200, 50, 50), K.FB), W / 2, H * 0.53, 1, ease_out((p - 0.6) / 0.3))
        place(fr, plain("Sakit otot? Tanya Sports Therapist kami.", 0.038, NAVY, K.FB), W / 2, H * 0.62, 1, ease_out((p - 0.8) / 0.3))
        place(fr, chip("WhatsApp  " + WHATSAPP, 0.05, WA_GREEN, WHITE), W / 2, H * 0.7, pop(p, 1.0, 0.35) * (1 + 0.035 * math.sin(max(p - 1.4, 0) * 5.5)))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
            place(fr, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
        ff.stdin.write(fr.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "rounds:", [(r["term"], round(r["o0"], 2), round(r["call"], 2), round(r["mark"], 2)) for r in tl])


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:3])

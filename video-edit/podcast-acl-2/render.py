"""The Healing Mic, ACL ep.2 ("recovery takes time / seek a professional"): episode renderer.

usage: python render.py <raw_dir> <build_dir> <aligned.json> <faces.json> <out.mp4> [--final]
B-roll clips are read from <raw_dir> as well. Uses kit.py for all drawing / captions / io.
Two-shot source: Yamuna LEFT (x~0.15), Puganesheswary RIGHT (x~0.85, the speaker).
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import (W, H, FPS, FINAL, px, chip, title, plain, name_tag, stamp, mic_badge, place, pop, env, blur_bg,  # noqa: E402
                 build_words, chunk_captions, layout_chunk, Reader, framed, ease_out, ease_out_back,
                 MIC_BLUE, MIC_GREEN, NAVY, YELLOW, RED, WHITE, GREY, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP)
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

END_CARD = 3.8
HOLD = 0.7  # freeze on the last shot so "SCAR TISSUE" reads before the end card
YEAR_HOLD = 0.6  # timeline beat lingers into the next line so "1 YEAR+" reads
K.CAP_FIX = []
K.EMPH = {"acl": (RED, WHITE), "month": (YELLOW, NAVY), "day": (YELLOW, NAVY), "year": (YELLOW, NAVY),
          "prolonged": (YELLOW, NAVY), "depends": (YELLOW, NAVY), "important": (MIC_GREEN, WHITE),
          "family": (MIC_GREEN, WHITE), "professional": (MIC_GREEN, WHITE), "recovery": (MIC_GREEN, WHITE),
          "complication": (RED, WHITE), "scar": (RED, WHITE), "tissue": (RED, WHITE)}
SPEAKER_TIGHT = 1.3
BROLL_TIMELINE, BROLL_PRO = "VID-20261109-WA0019.mp4", "VID-20261109-WA0021.mp4"


def faces_for(seg, faces):
    fs = [f for f in faces.get(seg["id"], []) if 0.25 < f[1] < 0.62 and f[2] > 0.14]
    right = [f for f in fs if f[0] > 0.5]
    return (right[0][0], right[0][1]) if right else None


def timeline_bar(t, t0, t1, t_year):
    """12-month bar that fills from t0 to t1 (returns RGBA image)"""
    bw, bh = int(W * 0.84), px(0.06)
    img = Image.new("RGBA", (bw, bh + px(0.07)), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=bh // 2, fill=(255, 255, 255, 60), outline=WHITE, width=max(2, px(0.004)))
    p = ease_out((t - t0) / max(t1 - t0, 0.1))
    if p > 0:
        d.rounded_rectangle([0, 0, max(bh, int(bw * p)) - 1, bh - 1], radius=bh // 2, fill=YELLOW if t < t_year else MIC_GREEN)
    f = K.font(K.FB, px(0.03))
    for m in range(1, 13):
        x = bw * m / 12
        d.line([(x, bh - px(0.012)), (x, bh)], fill=WHITE, width=2)
        if m in (1, 3, 6, 9, 12):
            lab = f"{m}M"; l, tt, r, b = f.getbbox(lab)
            d.text((x - (r - l) / 2 - l - (px(0.02) if m == 12 else 0), bh + px(0.012) - tt), lab, font=f, fill=WHITE)
    return img


def main(raw, build, aligned, faces_path, out_path):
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

    # framing: wide two-shot <-> tight on the speaker (Puganesheswary, right)
    face = (0.85, 0.41)
    ZPLAN = {"H1": (1.0, 1.06), "B1a": 1.0, "B1b": (1.0, 1.04), "B2a": 1.0, "B2b": SPEAKER_TIGHT, "B4": (1.0, 1.18)}  # name tags need the wide shot
    plan = []
    for s in segs:
        f = faces_for(s, faces)
        if f:
            face = f
        z = ZPLAN.get(s["id"].split(".")[0], 1.0)
        plan.append((s, z, (face[0], face[1]) if z != 1.0 else (0.5, 0.42)))

    voice_end = tl["frames"] / FPS
    total_frames = tl["frames"] + int((END_CARD + HOLD) * FPS); T_END = total_frames / FPS
    end_card_t = voice_end + HOLD - 0.1
    drop_t = gstart("H2a")

    t_month, t_day = A(7.32, "month"), A(8.06, "day")
    t_prol, t_year = A(10.30, "prolonged"), A(12.96, "year")
    t_dep, t_imp = A(13.92, "depends"), A(18.05, "important")
    t_fam, t_pro, t_rec = A(25.65, "family"), A(29.25, "professional"), A(31.65, "recovery")
    t_comp, t_scar = A(33.77, "complication"), A(36.23, "scar")

    MODES = [(gstart("H2a"), gend("H2b") + YEAR_HOLD, "blur_broll", BROLL_TIMELINE, 1.0),
             (gstart("B3"), gend("B3"), "vert", BROLL_PRO, 0.0)]

    cues = [(0.0, "impact", 0.40), (t_month, "pop", 0.16), (t_day, "pop", 0.16), (drop_t - 0.28, "whoosh", 0.18),
            (t_prol, "riser", 0.10), (t_year, "ding", 0.14), (gstart("B1a") - 0.25, "whoosh", 0.14),
            (gstart("B1a"), "swoosh", 0.10), (t_dep, "pop", 0.14), (t_imp, "tick", 0.16), (t_fam, "pop", 0.14),
            (gstart("B3") - 0.22, "swoosh", 0.12), (t_pro, "ding", 0.12), (t_rec, "tick", 0.16),
            (gend("B3") - 0.2, "swoosh", 0.10), (t_comp, "impact", 0.16), (t_scar, "impact", 0.12),
            (end_card_t - 0.3, "whoosh", 0.18), (end_card_t + 0.35, "ding", 0.10)]

    import soundfile as sf
    voice, sr = sf.read(os.path.join(build, "voice.wav"), dtype="float32")
    voice = voice / (np.max(np.abs(voice)) + 1e-9) * 0.5
    mix = np.zeros(int(T_END * sr) + sr, np.float32); mix[:len(voice)] += voice
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * sr))
        mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    bed = MUSIC.duck(MUSIC.generate(T_END, drop_t), voice, floor_db=-16.0)
    mix[:len(bed)] += bed * 0.11
    mix = mix[:int(T_END * sr)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), sr)

    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    urban_img = ul.resize((px(0.30), int(px(0.30) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")

    tmp_video = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "17" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp_video], stdin=subprocess.PIPE)
    rng = np.random.default_rng(3)
    readers = {}
    pi, left, rd, last = -1, 0, None, None
    TOP1, TOP2 = H * 0.125, H * 0.215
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
            fo = foc if zz > 1.001 else (0.5, 0.42)
            if t < 0.22:
                a = (1 - t / 0.22) * 0.012; fo = (fo[0] + rng.uniform(-a, a), fo[1] + rng.uniform(-a, a))
            base = framed(src, zz, fo)
            for k, (t0, t1, kind, clip, cs) in enumerate(MODES):
                if t0 <= t < t1:
                    if k not in readers:
                        readers[k] = Reader(os.path.join(raw, clip), cs, int((t1 - t0) * FPS) + 2)
                    bf = readers[k].next()
                    base = framed(bf, 1.0, (0.5, 0.5), 0.5) if kind == "vert" else blur_bg(framed(bf, 1.05, (0.5, 0.5), 0.5), 0.5)
                    break
            last = base; frame = base.convert("RGBA")
        else:
            z = 1 + 0.05 * ease_out((t - voice_end) / HOLD)  # slow punch-in on the freeze
            frame = last.resize((W, H), Image.BICUBIC, box=(W * (1 - 1 / z) / 2, H * (1 - 1 / z) / 2, W * (1 + 1 / z) / 2, H * (1 + 1 / z) / 2)).convert("RGBA")

        # ---- HOOK 1 (two-shot): ACL recovery isn't 1 month / 1 day
        e = env(t, 0, gstart("H2a"), 0.12, 0.08)
        if e:
            place(frame, chip("ACL RECOVERY", 0.062, MIC_BLUE, WHITE), W / 2, TOP1 - H * 0.01, pop(t, 0), e[1])
            if t >= t_month:
                place(frame, chip("1 MONTH", 0.058, RED, WHITE, icon="x"), W * 0.29, TOP2, pop(t, t_month), e[1])
            if t >= t_day:
                place(frame, chip("1 DAY", 0.058, RED, WHITE, icon="x"), W * 0.73, TOP2, pop(t, t_day), e[1])

        # ---- HOOK 2 beat: 12-month timeline
        e = env(t, gstart("H2a"), gend("H2b") + YEAR_HOLD, 0.18, 0.12)
        if e:
            place(frame, chip("RECOVERY TIMELINE", 0.056, YELLOW, NAVY), W / 2, H * 0.15, pop(t, gstart("H2a")), e[1])
            place(frame, timeline_bar(t, t_prol, t_year + 0.2, t_year), W / 2, H * 0.31, 1, e[1])
            if t >= t_year:
                place(frame, title("1 YEAR+", 0.17, YELLOW, 0.014), W / 2, H * 0.47, pop(t, t_year, 0.25), e[1])
            elif t >= t_prol:
                place(frame, title("MONTHS...", 0.11, WHITE, 0.012), W / 2, H * 0.47, pop(t, t_prol), e[1])

        # ---- name tags (both on screen in the wide two-shot)
        e = env(t, gstart("B1a") + YEAR_HOLD, gstart("B1a") + YEAR_HOLD + 2.6, 0.3, 0.25)
        if e:
            ty = name_tag("YAMUNA", "Principal Physiotherapist"); tp = name_tag("PUGANESHESWARY", "Senior Physiotherapist")
            sc = 0.82
            place(frame, ty, -ty.width + (px(0.03) + ty.width) * ease_out(e[0]), H * 0.565, sc, e[1], anchor="left")
            xr = W - px(0.03) - tp.width * sc
            place(frame, tp, W + (xr - W) * ease_out(e[0]), H * 0.565, sc, e[1], anchor="left")

        # ---- B1: it depends on your goal / very important
        e = env(t, t_dep, gend("B1b") + 0.1, 0.2, 0.15)
        if e:
            place(frame, chip("IT DEPENDS ON YOUR GOAL", 0.054, MIC_BLUE, WHITE), W / 2, TOP1 - H * 0.005, pop(t, t_dep), e[1])
            if t >= t_imp:
                place(frame, chip("VERY IMPORTANT", 0.058, YELLOW, NAVY, icon="check"), W / 2, TOP2 + H * 0.005, pop(t, t_imp), e[1])

        # ---- B2: you or your family
        e = env(t, t_fam, gend("B2b") + 0.05, 0.2, 0.12)
        if e:
            place(frame, chip("YOU OR YOUR FAMILY?", 0.062, MIC_GREEN, WHITE), W / 2, TOP1 + H * 0.03, pop(t, t_fam), e[1])

        # ---- B3: professional (b-roll)
        e = env(t, gstart("B3"), gend("B3"), 0.15, 0.12)
        if e and t >= t_pro:
            place(frame, chip("SEEK A PROFESSIONAL", 0.058, MIC_GREEN, WHITE, icon="check"), W / 2, H * 0.11, pop(t, t_pro), e[1])
        if e and t >= t_rec:
            place(frame, chip("BETTER RECOVERY", 0.058, WHITE, MIC_BLUE, icon="up"), W / 2, H * 0.19, pop(t, t_rec), e[1])

        # ---- B4: complications / scar tissue
        e = env(t, t_comp, end_card_t, 0.15, 0.1)
        if e:
            place(frame, stamp("COMPLICATIONS"), W / 2, TOP1 + H * 0.005, 1.35 - 0.35 * ease_out((t - t_comp) / 0.14), e[1] * ease_out((t - t_comp) / 0.08))
            if t >= t_scar:
                place(frame, chip("SCAR TISSUE", 0.066, RED, WHITE), W / 2, TOP2 + H * 0.015, pop(t, t_scar), e[1])

        # ---- kinetic captions
        if t < end_card_t:
            for c in caps:
                if c["s"] <= t < c["e"]:
                    imgs, pos = layout_chunk(c)
                    for k, w in enumerate(c["words"]):
                        if w["s"] <= t + 0.02:
                            place(frame, imgs[k], pos[k][0], pos[k][1], 0.6 + 0.4 * ease_out_back((t - w["s"]) / 0.12))
                    break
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
            place(frame, mic_badge(0.5), W / 2, H * 0.22, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
            place(frame, plain("by", 0.032, (110, 120, 135)), W / 2, H * 0.375, 1, ease_out((p - 0.4) / 0.3))
            place(frame, urban_img, W / 2, H * 0.45, 1, ease_out((p - 0.45) / 0.3))
            place(frame, plain("ACL injury? Recover the right way.", 0.045, NAVY, K.FB), W / 2, H * 0.56, 1, ease_out((p - 0.6) / 0.3))
            place(frame, plain("Full episode on YouTube", 0.036, (90, 105, 120)), W / 2, H * 0.605, 1, ease_out((p - 0.75) / 0.3))
            pulse = 1 + 0.035 * math.sin(max(p - 1.3, 0) * 5.5)
            place(frame, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.69, pop(t, end_card_t + 0.9, 0.35) * pulse)
            place(frame, plain("Book your session now", 0.036, (90, 105, 120)), W / 2, H * 0.76, 1, ease_out((p - 1.2) / 0.3))

        d = ImageDraw.Draw(frame)
        d.rectangle([0, 0, int(W * t / T_END), max(3, px(0.007))], fill=MIC_GREEN + (255,))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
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
    print("wrote", out_path, f"{T_END:.2f}s", f"{W}x{H}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:5])

"""Urban Sports & Rehab Centre reel: "Otot selalu tegang walaupun kerap massage?" (5 separate takes, BM).

usage: python render_reel.py <raw_dir> <work_dir> <build_dir> <out.mp4> [--final]
  work_dir holds <clip>_al.json (forced-aligned words per clip, align.py output)
Style = earlier reels: kinetic captions, big graphics only in the band above the head, SFX, music bed,
Urban logo badge, white end card with WhatsApp CTA.
"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import (W, H, FPS, FINAL, px, chip, title, plain, stamp, place, pop, env, chunk_captions, layout_chunk,  # noqa: E402
                 Reader, framed, ease_out, ease_out_back, NAVY, YELLOW, RED, WHITE, GREY, WA_GREEN, WHATSAPP, URBAN_LOGO, URBAN_CROP)
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

SR = 48000
URBAN_BLUE, URBAN_GREEN = (18, 150, 205), (46, 160, 90)
AMBER = (245, 150, 30)
END_CARD, PRE, POST = 3.8, 0.07, 0.12
# (clip, first word @ time, last word @ time, face (x, y) in source frame, zoom (start, end))
PLAN = [
    ("WA0004", "perasan@0.44", "massage.@3.585", (0.509, 0.438), (1.12, 1.3)),     # hook
    ("WA0012", "sebenarnya@0.84", "muscle@4.83", (0.551, 0.446), (1.32, 1.36)),
    ("WA0006", "kadang@0.74", "overuse@4.64", (0.53, 0.445), (1.1, 1.16)),
    ("WA0008", "tapi@0.54", "pergerakan,@5.65", (0.522, 0.482), (1.28, 1.34)),
    ("WA0010", "so,@9.55", "tightness.@14.1", (0.305, 0.456), (1.1, 1.2)),        # take 2 of the CTA
]
WORD_FIX = {("WA0004", "otak"): "otot", ("WA0006", "berjadi"): "terjadi", ("WA0012", "muscle@2.30"): "massage"}
K.EMPH = {"otot": (RED, WHITE), "tegang": (RED, WHITE), "massage": (YELLOW, NAVY), "semestinya": (YELLOW, NAVY),
          "kurang": (AMBER, WHITE), "bekerja": (AMBER, WHITE), "overuse": (RED, WHITE), "fisioterapi": (URBAN_GREEN, WHITE),
          "punca": (URBAN_GREEN, WHITE), "pergerakan": (URBAN_GREEN, WHITE), "komen": (YELLOW, NAVY), "bawah": (YELLOW, NAVY),
          "tightness": (RED, WHITE), "ketegangan": (RED, WHITE)}


def load_words(work, clip):
    ws = json.load(open(os.path.join(work, f"{clip}_al.json")))
    out = []
    for w in ws:
        if w["s"] is None:
            continue
        t = w["w"].strip()
        if t.startswith("-") and out:
            out[-1]["w"] += t; out[-1]["e"] = w["e"]; continue
        key = (clip, t.lower().strip(".,?"))
        key2 = (clip, f"{t.lower().strip('.,?')}@{round(w['s'], 1):.2f}")
        for k in (key, key2):
            if k in WORD_FIX:
                t = WORD_FIX[k] + ("." if t.endswith(".") else "")
        out.append({"w": t, "s": w["s"], "e": w["e"]})
    return out


def idx(words, spec):
    txt, t = spec.split("@"); t = float(t)
    c = [i for i, w in enumerate(words) if w["w"].lower() == txt.lower() and abs(w["s"] - t) < 0.4]
    if not c:  # spec may name the word before WORD_FIX
        c = [i for i, w in enumerate(words) if abs(w["s"] - t) < 0.05]
    assert c, (spec, [w["w"] for w in words])
    return c[0]


def main(raw, work, build, out_path):
    os.makedirs(build, exist_ok=True)
    import soundfile as sf
    segs, words_out, f = [], [], 0
    for clip, a, b, face, zoom in PLAN:
        ws = load_words(work, clip); ia, ib = idx(ws, a), idx(ws, b)
        prev_e = ws[ia - 1]["e"] if ia > 0 else 0.0
        nxt_s = ws[ib + 1]["s"] if ib + 1 < len(ws) else ws[ib]["e"] + 1
        s_in = max(ws[ia]["s"] - PRE, (prev_e + ws[ia]["s"]) / 2, 0)
        s_out = min(ws[ib]["e"] + POST, (ws[ib]["e"] + nxt_s) / 2)
        n = round((s_out - s_in) * FPS)
        segs.append({"clip": clip, "in": s_in, "n": n, "out_start": f / FPS, "out_end": (f + n) / FPS, "face": face, "zoom": zoom})
        for w in ws[ia:ib + 1]:
            words_out.append({"w": w["w"], "s": f / FPS + w["s"] - s_in, "e": f / FPS + w["e"] - s_in, "src": w["s"], "seg": clip})
        f += n
    voice_end = f / FPS; total = f + int(END_CARD * FPS); T = total / FPS
    caps = chunk_captions(words_out)
    S = {s["clip"]: s for s in segs}

    def A(clip, txt, occ=1):
        c = [w for w in words_out if w["seg"] == clip and w["w"].lower().strip(".,?") == txt]
        return c[occ - 1]["s"]

    t_tegang, t_massage = A("WA0004", "tegang"), A("WA0004", "massage")
    t_semest = A("WA0012", "semestinya")
    t_kurang, t_over = A("WA0006", "kurang"), A("WA0006", "overuse")
    t_fisio, t_punca, t_gerak = A("WA0008", "fisioterapi"), A("WA0008", "punca"), A("WA0008", "pergerakan")
    t_tegang2, t_komen = A("WA0010", "ketegangan"), A("WA0010", "komen")
    t_sebab = A("WA0006", "sebab")
    # clinic B-roll cutaways (output-time windows); voice keeps playing underneath
    BROLL = [("ball_activation.mp4", t_sebab - 0.05, t_over - 0.15, 4.0, "OTOT KURANG BEKERJA"),
             ("step_jump.mp4", t_over - 0.15, S["WA0006"]["out_end"], 1.0, "OTOT OVERUSE"),
             ("assessment.mp4", t_punca - 0.25, t_gerak - 0.35, 1.5, "CARI PUNCA MASALAH"),
             ("bridge.mp4", t_gerak - 0.35, S["WA0008"]["out_end"], 0.5, "TINGKATKAN PERGERAKAN")]
    broll_dir = os.path.join(os.path.dirname(raw.rstrip("/")), "broll")
    brd = {}
    end_card_t = voice_end - 0.05
    body_t = S["WA0012"]["out_start"]

    # ---- audio
    voice = np.zeros(int(T * SR) + SR, np.float32)
    fade = int(0.012 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
    for s in segs:
        a = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(raw, f"VID-20261111-{s['clip']}.mp4"), "-ac", "1", "-ar", str(SR),
                            "-f", "f32le", "-"], capture_output=True, check=True).stdout
        a = np.frombuffer(a, np.float32)
        i0 = int(round(s["in"] * SR)); piece = a[i0:i0 + int(round(s["n"] / FPS * SR))].copy()
        piece *= 0.5 / (np.percentile(np.abs(piece), 99.9) + 1e-9) * 0.9  # level-match takes recorded at different distances
        piece[:fade] *= ramp; piece[-fade:] *= ramp[::-1]
        o = int(round(s["out_start"] * SR)); voice[o:o + len(piece)] += piece
    mix = voice.copy()
    cues = [(0.0, "impact", 0.38), (t_tegang, "pop", 0.14), (t_massage, "pop", 0.14), (t_semest, "impact", 0.18),
            (t_kurang, "pop", 0.14), (t_over, "pop", 0.14), (t_fisio, "ding", 0.12), (t_punca, "tick", 0.16), (t_gerak, "tick", 0.16),
            (t_tegang2, "pop", 0.13), (t_komen, "sparkle", 0.12), (end_card_t - 0.3, "whoosh", 0.18), (end_card_t + 0.35, "ding", 0.10)]
    for s in segs[1:]:
        cues.append((s["out_start"] - 0.2, "swoosh", 0.12))
    t_sebab_ = [w for w in words_out if w["seg"] == "WA0006" and w["w"].lower() == "sebab"][0]["s"]
    t_punca_ = [w for w in words_out if w["seg"] == "WA0008" and w["w"].lower() == "punca"][0]["s"]
    cues += [(t_sebab_ - 0.25, "swoosh", 0.10), (t_punca_ - 0.45, "swoosh", 0.10)]
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * SR)); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    bed = MUSIC.duck(MUSIC.generate(T, body_t), voice, floor_db=-15.0)
    mix[:len(bed)] += bed * 0.11
    mix = mix[:int(T * SR)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), SR)

    # ---- assets
    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    def urban(width):
        im = ul.resize((width, int(width * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
        return im
    badge = Image.new("RGBA", (px(0.15) + px(0.02), int(px(0.15) * ul.height / ul.width) + px(0.02)), (0, 0, 0, 0))
    ImageDraw.Draw(badge).rounded_rectangle([0, 0, badge.width - 1, badge.height - 1], radius=px(0.018), fill=(255, 255, 255, 235))
    badge.alpha_composite(urban(px(0.15)), (px(0.01), px(0.01)))
    big_logo = urban(px(0.62))

    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "17" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp], stdin=subprocess.PIPE)
    rng = np.random.default_rng(3)
    si, left, rd, last = -1, 0, None, None
    R1, R2 = H * 0.165, H * 0.245  # below the logo badge, above the head (face sits at 0.40H)
    for fn in range(total):
        t = fn / FPS
        if fn < f:
            if left == 0:
                if rd:
                    rd.close()
                si += 1; s = segs[si]
                rd = Reader(os.path.join(raw, f"VID-20261111-{s['clip']}.mp4"), s["in"], s["n"]); left = s["n"]
            src = rd.next(); left -= 1
            p = 1 - left / s["n"]
            z = s["zoom"][0] + (s["zoom"][1] - s["zoom"][0]) * ease_out(p)
            z *= 1 + 0.08 * max(0, 1 - (t - s["out_start"]) / 0.2)  # quick punch at every cut
            fo = s["face"]
            if t < 0.22:
                a = (1 - t / 0.22) * 0.012; fo = (fo[0] + rng.uniform(-a, a), fo[1] + rng.uniform(-a, a))
            last = framed(src, z, fo)
            for k, (clip, b0, b1, cs, lab) in enumerate(BROLL):
                if b0 <= t < b1:
                    if k not in brd:
                        brd[k] = Reader(os.path.join(broll_dir, clip), cs, int((b1 - b0) * FPS) + 2)
                    bp = (t - b0) / max(b1 - b0, 0.1)
                    last = framed(brd[k].next(), 1.04 + 0.05 * bp, (0.5, 0.5), 0.5)  # slow push-in
                    break
            frame = last.convert("RGBA")
        else:
            frame = last.convert("RGBA")

        # ---- graphics (band above the head)
        e = env(t, 0, body_t, 0.12, 0.08)
        if e:
            place(frame, chip("OTOT SELALU TEGANG?", 0.056, RED, WHITE), W / 2, R1, pop(t, t_tegang - 0.15), e[1] if t >= t_tegang - 0.15 else 0)
            place(frame, chip("WALAUPUN KERAP MASSAGE?", 0.05, YELLOW, NAVY), W / 2, R2, pop(t, t_massage - 0.1), e[1] if t >= t_massage - 0.1 else 0)
        e = env(t, t_semest, S["WA0012"]["out_end"], 0.15, 0.1)
        if e:
            place(frame, chip("TAK SEMESTINYA", 0.06, RED, WHITE, icon="x").rotate(-4, expand=True), W / 2, R1, 1.3 - 0.3 * ease_out((t - t_semest) / 0.14), e[1] * ease_out((t - t_semest) / 0.08))
            place(frame, chip("MASSAGE = HILANG TEGANG?", 0.046, WHITE, NAVY), W / 2, R2, pop(t, t_semest + 0.4), e[1] if t >= t_semest + 0.4 else 0)
        e = env(t, t_kurang - 0.1, S["WA0006"]["out_end"], 0.15, 0.1)
        if e:
            place(frame, chip("OTOT KURANG BEKERJA", 0.052, AMBER, WHITE), W / 2, R1, pop(t, t_kurang - 0.1), e[1])
            if t >= t_over - 0.1:
                place(frame, chip("ATAU OVERUSE", 0.056, RED, WHITE), W / 2, R2, pop(t, t_over - 0.1), e[1])
        e = env(t, t_fisio - 0.1, S["WA0008"]["out_end"], 0.15, 0.1)
        if e:
            if t < t_punca:
                place(frame, chip("JUMPA FISIOTERAPI", 0.056, URBAN_GREEN, WHITE), W / 2, R1, pop(t, t_fisio - 0.1), e[1])
            else:
                place(frame, chip("CARI PUNCA MASALAH", 0.054, URBAN_GREEN, WHITE, icon="check"), W / 2, R1, pop(t, t_punca), e[1])
            if t >= t_gerak - 0.1:
                place(frame, chip("TINGKATKAN PERGERAKAN", 0.054, URBAN_GREEN, WHITE, icon="check"), W / 2, R2, pop(t, t_gerak - 0.1), e[1])
        e = env(t, t_tegang2 - 0.1, end_card_t, 0.15, 0.1)
        if e:
            place(frame, chip("OTOT TEGANG?", 0.056, RED, WHITE), W / 2, R1, pop(t, t_tegang2 - 0.1), e[1])
            if t >= t_komen - 0.1:
                place(frame, chip("KOMEN DI BAWAH ↓", 0.062, YELLOW, NAVY), W / 2, R2, pop(t, t_komen - 0.1) * (1 + 0.04 * math.sin(max(0, t - t_komen) * 7)), e[1])

        # ---- captions + badge
        if t < end_card_t:
            for c in caps:
                if c["s"] <= t < c["e"]:
                    imgs, pos = layout_chunk(c)
                    for k, w in enumerate(c["words"]):
                        if w["s"] <= t + 0.02:
                            place(frame, imgs[k], pos[k][0], pos[k][1], 0.6 + 0.4 * ease_out_back((t - w["s"]) / 0.12))
                    break
            place(frame, badge, px(0.035), px(0.035), 1, 1, anchor="topleft")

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
            place(frame, big_logo, W / 2, H * 0.3, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
            place(frame, plain("Otot selalu tegang?", 0.066, NAVY, K.FB), W / 2, H * 0.56, 1, ease_out((p - 0.5) / 0.3))
            place(frame, plain("Jumpa fisioterapi kami.", 0.044, (70, 90, 110)), W / 2, H * 0.61, 1, ease_out((p - 0.65) / 0.3))
            pulse = 1 + 0.035 * math.sin(max(p - 1.3, 0) * 5.5)
            place(frame, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.69, pop(t, end_card_t + 0.9, 0.35) * pulse)
            place(frame, plain("atau komen di bawah", 0.036, (90, 105, 120)), W / 2, H * 0.76, 1, ease_out((p - 1.2) / 0.3))

        d = ImageDraw.Draw(frame)
        d.rectangle([0, 0, int(W * t / T), max(3, px(0.007))], fill=URBAN_BLUE + (255,))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB)
            place(frame, wm, W - px(0.04) - wm.width, H - px(0.06), anchor="topleft")
        ff.stdin.write(frame.convert("RGB").tobytes())
    rd.close()
    for r in brd.values():
        r.close()
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    json.dump({"segments": segs, "cues": sorted([(round(t, 2), n) for t, n, g in cues])}, open(os.path.join(build, "timeline.json"), "w"), indent=0)
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "| segs:", [(s["clip"], round(s["out_start"], 2), round(s["out_end"], 2)) for s in segs])


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:4])

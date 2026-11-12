"""Urban Sports & Rehab Centre reel: "Kena buat MRI / X-ray dulu sebelum jumpa fisio?" (5 takes + 3 B-roll, BM).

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
    ("WA0013", "pernah@0.62", "dulu?@4.78", (0.515, 0.388), (1.12, 1.3)),        # hook
    ("WA0015", "jawapannya@1.10", "sahaja@7.35", (0.51, 0.487), (1.25, 1.3)),
    ("WA0014", "tapi@0.74", "x-ray@7.57", (0.505, 0.445), (1.1, 1.16)),
    ("WA0016", "jangan@3.35", "datang@7.78", (0.512, 0.457), (1.25, 1.3)),      # retake (false start at 0.8-2.6 s dropped)
    ("WA0017", "so@0.82", "sakit@4.76", (0.492, 0.429), (1.1, 1.2)),
]
CLIP_PREFIX = "VID-20261112-"
WORD_FIX = {("WA0015", "pakar"): "bahu", ("WA0014", "akses"): "assess", ("WA0016", "lama"): "lama."}
K.EMPH = {"mri": (RED, WHITE), "x-ray": (RED, WHITE), "fisio": (URBAN_GREEN, WHITE), "semestinya": (YELLOW, NAVY),
          "bahu": (AMBER, WHITE), "lutut": (AMBER, WHITE), "physical": (URBAN_GREEN, WHITE), "assessment": (URBAN_GREEN, WHITE),
          "assess": (URBAN_GREEN, WHITE), "refer": (YELLOW, NAVY), "lama": (RED, WHITE), "terus": (URBAN_GREEN, WHITE),
          "komen": (YELLOW, NAVY), "bawah": (YELLOW, NAVY), "rawat": (URBAN_GREEN, WHITE)}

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

    t_jumpa, t_mri = A("WA0013", "jumpa"), A("WA0013", "mri")
    t_semest, t_bahu, t_phys = A("WA0015", "semestinya"), A("WA0015", "bahu"), A("WA0015", "physical")
    t_assess, t_perlu, t_refer = A("WA0014", "assess"), A("WA0014", "perlukan"), A("WA0014", "refer")
    t_lama, t_jangan2, t_terus = A("WA0016", "lama"), A("WA0016", "jangan", 2), A("WA0016", "terus")
    t_ada, t_komen, t_kita = A("WA0017", "ada"), A("WA0017", "komen"), A("WA0017", "kita")
    # clinic B-roll (no audio; voice keeps playing underneath)
    BROLL = [("VID-20261112-WA0011.mp4", t_bahu - 0.12, S["WA0015"]["out_end"], 0.5, "assessment bahu"),
             ("VID-20261112-WA0010.mp4", t_assess - 0.12, t_perlu - 0.1, 1.0, "assessment leher"),
             ("VID-20261112-WA0007.mp4", t_kita - 0.12, S["WA0017"]["out_end"], 0.3, "rawatan")]
    broll_dir = raw
    brd = {}
    end_card_t = voice_end - 0.05
    body_t = S["WA0015"]["out_start"]

    # ---- audio
    voice = np.zeros(int(T * SR) + SR, np.float32)
    fade = int(0.012 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
    for s in segs:
        a = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(raw, f"{CLIP_PREFIX}{s['clip']}.mp4"), "-ac", "1", "-ar", str(SR),
                            "-f", "f32le", "-"], capture_output=True, check=True).stdout
        a = np.frombuffer(a, np.float32)
        i0 = int(round(s["in"] * SR)); piece = a[i0:i0 + int(round(s["n"] / FPS * SR))].copy()
        piece *= 0.5 / (np.percentile(np.abs(piece), 99.9) + 1e-9) * 0.9  # level-match takes recorded at different distances
        piece[:fade] *= ramp; piece[-fade:] *= ramp[::-1]
        o = int(round(s["out_start"] * SR)); voice[o:o + len(piece)] += piece
    mix = voice.copy()
    cues = [(0.0, "impact", 0.38), (t_jumpa, "pop", 0.13), (t_mri, "pop", 0.15), (t_semest, "impact", 0.18), (t_bahu, "pop", 0.13),
            (t_phys, "ding", 0.12), (t_assess, "pop", 0.13), (t_perlu, "tick", 0.14), (t_refer, "tick", 0.16), (t_lama, "impact", 0.15),
            (t_jangan2, "pop", 0.13), (t_terus, "ding", 0.12), (t_ada, "pop", 0.13), (t_komen, "sparkle", 0.12),
            (end_card_t - 0.3, "whoosh", 0.18), (end_card_t + 0.35, "ding", 0.10)]
    for sg in segs[1:]:
        cues.append((sg["out_start"] - 0.2, "swoosh", 0.12))
    cues += [(b0 - 0.2, "swoosh", 0.09) for _, b0, _, _, _ in BROLL]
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
                rd = Reader(os.path.join(raw, f"{CLIP_PREFIX}{s['clip']}.mp4"), s["in"], s["n"]); left = s["n"]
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

        # ---- graphics (band above the head; on B-roll they move to the very top)
        inb = any(b0 <= t < b1 for _, b0, b1, _, _ in BROLL)
        r1, r2 = (H * 0.165, H * 0.245) if not inb else (H * 0.128, H * 0.2)
        e = env(t, 0, body_t, 0.12, 0.08)
        if e:
            place(frame, chip("NAK JUMPA FISIO?", 0.056, URBAN_GREEN, WHITE), W / 2, r1, pop(t, t_jumpa - 0.1), e[1] if t >= t_jumpa - 0.1 else 0)
            place(frame, chip("KENA BUAT MRI / X-RAY DULU?", 0.05, YELLOW, NAVY), W / 2, r2, pop(t, t_mri - 0.1), e[1] if t >= t_mri - 0.1 else 0)
        e = env(t, t_semest, S["WA0015"]["out_end"], 0.15, 0.1)
        if e:
            place(frame, chip("TAK SEMESTINYA", 0.06, RED, WHITE, icon="x").rotate(-4, expand=True), W / 2, r1, 1.3 - 0.3 * ease_out((t - t_semest) / 0.14), e[1] * ease_out((t - t_semest) / 0.08))
            if t >= t_phys - 0.1:
                place(frame, chip("PHYSICAL ASSESSMENT", 0.054, URBAN_GREEN, WHITE, icon="check"), W / 2, r2, pop(t, t_phys - 0.1), e[1])
            elif t >= t_bahu - 0.1:
                place(frame, chip("SAKIT BAHU / LUTUT", 0.054, AMBER, WHITE), W / 2, r2, pop(t, t_bahu - 0.1), e[1])
        e = env(t, t_assess - 0.1, S["WA0014"]["out_end"], 0.15, 0.1)
        if e:
            place(frame, chip("LEPAS ASSESSMENT", 0.054, URBAN_BLUE, WHITE), W / 2, r1, pop(t, t_assess - 0.1), e[1])
            if t >= t_refer - 0.1:
                place(frame, chip("KAMI AKAN REFER MRI / X-RAY", 0.046, URBAN_GREEN, WHITE, icon="check"), W / 2, r2, pop(t, t_refer - 0.1), e[1])
            elif t >= t_perlu - 0.1:
                place(frame, chip("PERLU MRI / X-RAY?", 0.054, YELLOW, NAVY), W / 2, r2, pop(t, t_perlu - 0.1), e[1])
        e = env(t, t_lama - 0.15, S["WA0016"]["out_end"], 0.15, 0.1)
        if e:
            place(frame, chip("JANGAN TUNGGU LAMA", 0.056, RED, WHITE), W / 2, r1, pop(t, t_lama - 0.15), e[1])
            if t >= t_terus - 0.1:
                place(frame, chip("TERUS DATANG", 0.06, URBAN_GREEN, WHITE, icon="check"), W / 2, r2, pop(t, t_terus - 0.1), e[1])
            elif t >= t_jangan2 - 0.1:
                place(frame, chip("TAK PERLU TUNGGU MRI / X-RAY", 0.046, WHITE, NAVY), W / 2, r2, pop(t, t_jangan2 - 0.1), e[1])
        e = env(t, t_ada - 0.1, end_card_t, 0.15, 0.1)
        if e:
            place(frame, chip("ADA SEBARANG SAKIT?", 0.056, RED, WHITE), W / 2, r1, pop(t, t_ada - 0.1), e[1])
            if t >= t_komen - 0.1:
                place(frame, chip("KOMEN DI BAWAH ↓", 0.062, YELLOW, NAVY), W / 2, r2, pop(t, t_komen - 0.1) * (1 + 0.04 * math.sin(max(0, t - t_komen) * 7)), e[1])

        # ---- captions + badge
        if t < end_card_t:
            for c in caps:
                if c["s"] <= t < c["e"]:
                    imgs, pos = layout_chunk(c)
                    for k, w in enumerate(c["words"]):
                        if w["s"] <= t + 0.02:
                            dy = H * 0.17 if any(c_ == "VID-20261112-WA0010.mp4" and b0 <= t < b1 for c_, b0, b1, _, _ in BROLL) else 0
                            place(frame, imgs[k], pos[k][0], pos[k][1] + dy, 0.6 + 0.4 * ease_out_back((t - w["s"]) / 0.12))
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
            place(frame, plain("Sakit sendi atau otot?", 0.066, NAVY, K.FB), W / 2, H * 0.56, 1, ease_out((p - 0.5) / 0.3))
            place(frame, plain("Terus jumpa fisioterapi kami.", 0.044, (70, 90, 110)), W / 2, H * 0.61, 1, ease_out((p - 0.65) / 0.3))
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

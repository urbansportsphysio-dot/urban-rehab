"""The Healing Mic, ACL ep.3 ("Can I play sports again?"): episode renderer.

usage: python render.py <raw_dir> <build_dir> <aligned.json> <faces.json> <out.mp4> [--final]
B-roll clips are read from <raw_dir>. Uses kit.py for drawing / captions / io.
Source: two-shot until ~26.5s (Yamuna LEFT x~0.14, Puganesheswary RIGHT x~0.85 asks the question),
then Yamuna close-up (x~0.33, face high at y~0.36) answers.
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

END_CARD, HOLD = 3.8, 0.6
AMBER = (245, 150, 30)
K.CAP_FIX = [("easy", 35.62, "ACL"), ("i", 1.66, "I"), ("i", 12.34, "I"), ("i", 38.82, "I"), ("i", 17.9, "I"),
             ("i", 37.9, "I"), ("liverpool", 58.27, "Liverpool,"), ("arsenal", 58.83, "Arsenal"), ("acl", 2.32, "ACL")]
K.EMPH = {"sports": (MIC_GREEN, WHITE), "course": (MIC_GREEN, WHITE), "acl": (RED, WHITE), "scared": (AMBER, WHITE),
          "recovery": (MIC_GREEN, WHITE), "time": (YELLOW, NAVY), "definitely": (YELLOW, NAVY), "again": (RED, WHITE),
          "injured": (RED, WHITE), "aggressive": (AMBER, WHITE), "months": (YELLOW, NAVY), "right": (MIC_GREEN, WHITE),
          "back": (MIC_GREEN, WHITE), "conditions": (YELLOW, NAVY)}
BR_BRIDGE, BR_BOSU, BR_JUMP = "VID-20261109-WA0022.mp4", "VID-20261109-WA0023.mp4", "VID-20261109-WA0017.mp4"


def region(t):
    return "TWO" if t < 26.5 else "Y"


def face_for(seg, faces, reg):
    fs = [f for f in faces.get(seg["id"], []) if 0.25 < f[1] < 0.62 and f[2] > 0.14]
    if reg == "TWO":
        fs = [f for f in fs if f[0] > 0.5]  # Puganesheswary (right) is the speaker here
    return (fs[0][0], fs[0][1]) if fs else None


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

    # framing plan: TWO -> wide / tight on Puganesheswary ; Y -> wide / tight on Yamuna
    ZPLAN = {"H1": 1.3, "H2": 1.25, "B1": 1.0, "B2a": 1.0, "B2b": 1.3, "B3": 1.0, "B5": (1.0, 1.12), "B6a": 1.22,
             "B6b": 1.0, "B7c": 1.22, "B9": (1.0, 1.15)}
    face = {"TWO": (0.82, 0.40), "Y": (0.33, 0.37)}
    plan = []
    for s in segs:
        reg = region(s["src_in"]); f = face_for(s, faces, reg)
        if f:
            face[reg] = f
        plan.append((s, ZPLAN.get(s["id"].split(".")[0], 1.0), face[reg]))

    voice_end = tl["frames"] / FPS
    total_frames = tl["frames"] + int((END_CARD + HOLD) * FPS); T_END = total_frames / FPS
    end_card_t = voice_end + HOLD - 0.1
    body_t = gstart("B1")

    t_sports, t_course = A(18.78, "sports"), A(32.9, "course")
    t_howlong, t_scared, t_nosport = A(3.86, "how"), A(8.44, "scared"), A(13.14, "sports")
    t_cond, t_goback = A(36.42, "conditions"), A(37.94, "can")
    t_time, t_return = A(40.52, "time"), A(41.8, "return")
    t_again, t_recov = A(45.2, "again"), A(47.72, "recovery")
    t_right, t_back = A(51.35, "right"), A(53.83, "back")
    t_foot, t_inj, t_rest = A(56.78, "football"), A(66.17, "injured"), A(67.29, "rest")
    t_they_back, t_you = A(75.19, "back"), A(77.03, "guys")

    MODES = [(gstart("B4"), gend("B4"), "vert", BR_BRIDGE, 0.2),
             (gstart("B6b"), gend("B6b"), "vert", BR_BOSU, 0.5),
             (gstart("B7a"), gend("B8"), "blur_broll", BR_JUMP, 0.0)]

    cues = [(0.0, "impact", 0.40), (t_sports, "pop", 0.14), (gstart("H2") - 0.25, "whoosh", 0.16), (t_course, "ding", 0.14),
            (body_t - 0.3, "whoosh", 0.18), (body_t + 0.1, "swoosh", 0.10), (t_howlong, "pop", 0.14), (t_scared, "impact", 0.12),
            (t_nosport, "pop", 0.12), (t_cond, "pop", 0.13), (t_goback, "pop", 0.13), (t_time, "tick", 0.15),
            (t_return, "ding", 0.12), (t_again, "impact", 0.14), (t_recov, "tick", 0.15), (t_right, "tick", 0.15),
            (t_back, "ding", 0.12), (t_foot, "pop", 0.14), (t_inj, "impact", 0.14), (t_rest, "tick", 0.15),
            (t_they_back, "pop", 0.14), (t_you, "sparkle", 0.12), (end_card_t - 0.3, "whoosh", 0.18), (end_card_t + 0.35, "ding", 0.10)]
    for t0, t1, kind, clip, cs in MODES:
        cues.append((t0 - 0.22, "swoosh", 0.10))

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

    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    urban_img = ul.resize((px(0.30), int(px(0.30) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")

    tmp_video = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "17" if FINAL else "24", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp_video], stdin=subprocess.PIPE)
    rng = np.random.default_rng(3)
    readers = {}
    pi, left, rd, last = -1, 0, None, None
    R1, R2 = H * 0.11, H * 0.19  # top-band rows (Yamuna's face sits high in her close-up)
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
            z = 1 + 0.05 * ease_out((t - voice_end) / HOLD)
            frame = last.resize((W, H), Image.BICUBIC, box=(W * (1 - 1 / z) / 2, H * (1 - 1 / z) / 2, W * (1 + 1 / z) / 2, H * (1 + 1 / z) / 2)).convert("RGBA")

        if body_t - 0.02 <= t < body_t + 0.2:
            frame.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(220 * (1 - (t - body_t + 0.02) / 0.22)))))

        # ---- HOOK: question -> answer
        e = env(t, 0, gstart("H2"), 0.12, 0.08)
        if e:
            place(frame, chip("AFTER AN ACL INJURY", 0.05, RED, WHITE), W / 2, R1, pop(t, 0), e[1])
            place(frame, title("CAN I PLAY SPORTS AGAIN?", 0.062, YELLOW), W / 2, R2 + H * 0.01, pop(t, 0.2), e[1])
        e = env(t, gstart("H2"), body_t, 0.12, 0.06)
        if e:
            place(frame, chip("YES, OF COURSE YOU CAN!", 0.06, MIC_GREEN, WHITE, icon="check"), W / 2, R1 + H * 0.03, pop(t, t_course - 0.25), e[1])

        # ---- name tags (wide two-shot)
        e = env(t, body_t + 0.05, body_t + 2.9, 0.3, 0.25)
        if e:
            ty = name_tag("YAMUNA", "Principal Physiotherapist"); tp = name_tag("PUGANESHESWARY", "Senior Physiotherapist")
            sc = 0.82
            place(frame, ty, -ty.width + (px(0.03) + ty.width) * ease_out(e[0]), H * 0.565, sc, e[1], anchor="left")
            xr = W - px(0.03) - tp.width * sc
            place(frame, tp, W + (xr - W) * ease_out(e[0]), H * 0.565, sc, e[1], anchor="left")

        # ---- B1/B2: the patient's questions & fear
        e = env(t, t_howlong, gend("B2b") + 0.05, 0.2, 0.12)
        if e:
            place(frame, chip("HOW LONG TO RECOVER?", 0.056, MIC_BLUE, WHITE), W / 2, R1, pop(t, t_howlong), e[1])
            if t >= t_scared:
                txt, col = ("NO MORE SPORTS?", RED) if t >= t_nosport else ("FEAR OF RE-INJURY", AMBER)
                place(frame, chip(txt, 0.056, col, WHITE, icon="x" if t >= t_nosport else None), W / 2, R2 + H * 0.005,
                      pop(t, t_nosport if t >= t_nosport else t_scared), e[1])

        # ---- B3: not only ACL
        e = env(t, t_cond, gend("B3") + 0.05, 0.2, 0.12)
        if e:
            place(frame, chip("NOT ONLY ACL", 0.054, YELLOW, NAVY), W / 2, R1, pop(t, t_cond), e[1])
            if t >= t_goback:
                place(frame, chip("\"CAN I GO BACK?\"", 0.058, MIC_BLUE, WHITE), W / 2, R2, pop(t, t_goback), e[1])

        # ---- B4: bridge b-roll -> give yourself time
        e = env(t, gstart("B4"), gend("B4"), 0.18, 0.12)
        if e:
            if t >= t_time:
                place(frame, chip("GIVE YOURSELF TIME", 0.058, YELLOW, NAVY), W / 2, H * 0.1, pop(t, t_time), e[1])
            if t >= t_return:
                place(frame, chip("BACK TO SPORTS", 0.06, MIC_GREEN, WHITE, icon="check"), W / 2, H * 0.185, pop(t, t_return), e[1])

        # ---- B5: "it will happen again" -> that's why recovery
        e = env(t, t_again, gend("B5") + 0.05, 0.15, 0.12)
        if e:
            place(frame, stamp("RE-INJURY?"), W / 2, R1, 1.3 - 0.3 * ease_out((t - t_again) / 0.14), e[1] * ease_out((t - t_again) / 0.08))
            if t >= t_recov:
                place(frame, chip("THAT'S WHY: RECOVERY", 0.054, MIC_GREEN, WHITE, icon="check"), W / 2, R2 + H * 0.01, pop(t, t_recov), e[1])

        # ---- B6: do your recovery right (A-roll) -> BOSU b-roll back to sports
        e = env(t, t_right, gend("B6b"), 0.18, 0.12)
        if e:
            place(frame, chip("DO YOUR RECOVERY RIGHT", 0.052, MIC_BLUE, WHITE), W / 2, R1 if t < gstart("B6b") else H * 0.125, pop(t, t_right), e[1])
            if t >= t_back:
                place(frame, chip("BACK TO SPORTS", 0.054, MIC_GREEN, WHITE, icon="check"), W / 2, H * 0.2, pop(t, t_back), e[1])

        # ---- B7/B8 beat: pro footballers get injured too -> injured, rest, return
        e = env(t, gstart("B7a"), gend("B8"), 0.18, 0.12)
        if e:
            place(frame, chip("PRO FOOTBALLERS", 0.06, YELLOW, NAVY), W / 2, H * 0.14, pop(t, t_foot), e[1] if t >= t_foot else 0)
            if t >= gstart("B7c"):
                place(frame, title("GET INJURED TOO", 0.1, WHITE, 0.012), W / 2, H * 0.245, pop(t, gstart("B7c")), e[1])
            steps = [("INJURED", RED, WHITE, t_inj), ("REST & REHAB", YELLOW, NAVY, t_rest)]
            for k, (lab, bg, fg, tk) in enumerate(steps):
                if t >= tk:
                    place(frame, chip(lab, 0.06, bg, fg, width=0.62), W / 2, H * (0.37 + 0.085 * k), pop(t, tk), e[1])

        # ---- B9: they go back -> so can you
        e = env(t, t_they_back, end_card_t, 0.18, 0.1)
        if e:
            place(frame, chip("THEY GO BACK", 0.056, MIC_BLUE, WHITE, icon="up"), W / 2, R1, pop(t, t_they_back), e[1])
            if t >= t_you:
                place(frame, chip("SO CAN YOU!", 0.066, MIC_GREEN, WHITE, icon="check"), W / 2, R2 + H * 0.01, pop(t, t_you), e[1])

        # ---- kinetic captions + badge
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
            place(frame, plain("Back to sports, the right way.", 0.045, NAVY, K.FB), W / 2, H * 0.56, 1, ease_out((p - 0.6) / 0.3))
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

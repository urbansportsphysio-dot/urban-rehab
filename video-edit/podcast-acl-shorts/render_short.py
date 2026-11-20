"""The Healing Mic: short clips cut from the full ACL episode (same look as ACL ep.1-3 + the full episode's grade).

usage: python render_short.py <spec.json> <mezz1080.mp4> <a48.wav> <aligned.json> <broll_dir> <build_dir> <out.mp4> [--final]

spec.json (all word refs are "word@source_time" into the full-episode aligned transcript):
  groups:  [[id, first_word, last_word, [skip words...]], ...]   played in this order (hook first)
  chips:   [{at, until(word | "+sec" | "end:<group>"), text, color, row 1|2, icon?, size?}, ...]
  names:   [[at_word, "both"|"Y"|"P"], ...]
  broll:   [[file, from_word, to_word, src_in], ...]
  fix:     {lowercase word: replacement}, emph: {lowercase word: color}, end: [line1, line2]
"""
import json, math, os, re, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import (W, H, FPS, FINAL, px, chip, plain, name_tag, mic_badge, place, pop, env, chunk_captions, layout_chunk,  # noqa: E402
                 Reader, framed, ease_out, ease_out_back, MIC_BLUE, MIC_GREEN, NAVY, YELLOW, RED, WHITE, WA_GREEN, WHATSAPP,
                 URBAN_LOGO, URBAN_CROP)
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

SR = 48000
END_CARD = 3.8
FILLERS = {"uh", "um", "umm", "uhm", "er", "erm", "ah", "hmm", "mm"}
MAXGAP, PRE, POST = 0.30, 0.07, 0.18
COLORS = {"red": RED, "yellow": YELLOW, "green": MIC_GREEN, "blue": MIC_BLUE, "white": WHITE, "amber": (245, 150, 30), "navy": NAVY}
FG = {"yellow": NAVY, "white": NAVY}
PEOPLE = {"P": ("PUGANESHESWARY", "Senior Physiotherapist"), "Y": ("YAMUNA", "Principal Physiotherapist")}
ROWS = {1: 0.135, 2: 0.208}

# same contrast grade as the full episode
_x = np.arange(256) / 255.0
_sig = lambda v: 1 / (1 + np.exp(-v))
_c = (_sig(6 * (_x - 0.5)) - _sig(-3)) / (_sig(3) - _sig(-3))
LUT = np.clip(255 * (0.25 * _x + 0.75 * _c), 0, 255).astype(np.uint8)


def grade(img):
    a = cv2.LUT(np.asarray(img), LUT)
    g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)[..., None].astype(np.float32)
    return Image.fromarray(np.clip(g + (a.astype(np.float32) - g) * 1.1, 0, 255).astype(np.uint8))


def norm(w):
    return w.lower().strip(".,?!\"'")


def main(spec_path, mezz, audio, aligned, broll_dir, build, out_path):
    os.makedirs(build, exist_ok=True)
    spec = json.load(open(spec_path))
    # optional high-res source windows cut from the 4K original: HQ_WINDOWS='[[start, end, path], ...]' (source seconds)
    hq = json.loads(os.environ.get("HQ_WINDOWS", "[]"))
    Wd = [w for w in json.load(open(aligned)) if w["s"] is not None]

    def idx(ref):
        txt, t = ref.rsplit("@", 1); t = float(t)
        c = [i for i, w in enumerate(Wd) if norm(w["w"]) == txt.lower() and abs(w["s"] - t) < 0.6]
        assert c, f"word not found: {ref}"
        return min(c, key=lambda i: abs(Wd[i]["s"] - t))

    # ---- segments (word ranges -> contiguous pieces, fillers / skips / long pauses removed)
    segs, f = [], 0
    for gid, a, b, *rest in spec["groups"]:
        skip = {idx(r) for r in (rest[0] if rest else [])}
        keep = [i for i in range(idx(a), idx(b) + 1) if norm(Wd[i]["w"]) not in FILLERS and i not in skip]
        pieces, cur = [], [keep[0]]
        for i in keep[1:]:
            if i != cur[-1] + 1 or Wd[i]["s"] - Wd[cur[-1]]["e"] > MAXGAP:
                pieces.append(cur); cur = [i]
            else:
                cur.append(i)
        pieces.append(cur)
        for p in pieces:
            pe = Wd[p[0] - 1]["e"] if p[0] > 0 else 0
            ns = Wd[p[-1] + 1]["s"] if p[-1] + 1 < len(Wd) else Wd[p[-1]]["e"] + 1
            s_in = max(Wd[p[0]]["s"] - PRE, (pe + Wd[p[0]]["s"]) / 2)
            s_out = min(Wd[p[-1]]["e"] + POST, max((Wd[p[-1]]["e"] + ns) / 2, Wd[p[-1]]["e"] + 0.12), ns - 0.03)  # aligned ends run early; never into the next word
            n = max(1, round((s_out - s_in) * FPS))
            segs.append({"g": gid, "in": s_in, "n": n, "o0": f / FPS, "o1": (f + n) / FPS, "w": p}); f += n
    body = f; total = body + round(END_CARD * FPS); T = total / FPS

    # ---- output-time lookup for any word
    out_t = {}
    for s in segs:
        for i in s["w"]:
            out_t[i] = s["o0"] + Wd[i]["s"] - s["in"]
    gend = {s["g"]: s["o1"] for s in segs}

    def T_(ref):
        if ref.startswith("+"):
            return None
        if ref.startswith("end:"):
            return gend[ref[4:]]
        i = idx(ref); assert i in out_t, f"word {ref} is not in the cut"
        return out_t[i]

    # ---- captions
    fix = spec.get("fix", {})
    words = []
    for s in segs:
        for i in s["w"]:
            txt = Wd[i]["w"].strip()
            if txt.startswith("-") and words:
                words[-1]["w"] += txt; words[-1]["e"] = s["o0"] + Wd[i]["e"] - s["in"]; continue
            k = norm(txt)
            if k in fix:
                txt = fix[k] + ("," if txt.endswith(",") else "")
            elif txt.lower() == "i":
                txt = "I"
            words.append({"w": txt, "s": out_t[i], "e": s["o0"] + Wd[i]["e"] - s["in"], "seg": s["g"]})
    K.EMPH = {k: (COLORS[v], FG.get(v, WHITE)) for k, v in spec.get("emph", {}).items()}
    caps = chunk_captions(words)

    # ---- framing: detect faces at each segment's middle frame
    cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    flip, last_focus = 0, (0.5, 0.42)
    for s in segs:
        mid = s["in"] + s["n"] / FPS / 2
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{mid:.2f}", "-i", mezz, "-frames:v", "1", "-vf", "scale=540:960",
                              "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
        fr = np.frombuffer(raw, np.uint8).reshape(960, 540)
        d = [(x / 540 + w / 1080, y / 960 + h / 1920, w / 540) for x, y, w, h in cas.detectMultiScale(fr, 1.1, 6, minSize=(40, 40))]
        d = [x for x in d if 0.15 < x[1] < 0.65]
        if len(d) == 1 and d[0][2] > 0.2:      # close-up
            last_focus = (d[0][0], d[0][1]); flip += 1
            s["zoom"], s["focus"], s["fy"] = (1.12 if flip % 2 else 1.2), last_focus, 0.47  # face lower: keeps hair clear of the chip rows
        else:                                  # two-shot / unknown: stay wide
            s["zoom"], s["focus"] = 1.0, (0.5, 0.42)
        s["faces"] = d

    # ---- audio
    import soundfile as sf
    info = sf.info(audio)
    voice = np.zeros(int(T * SR) + SR, np.float32); fade = int(0.012 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
    for s in segs:
        p, _ = sf.read(audio, start=int(round(s["in"] * SR)), frames=int(round(s["n"] / FPS * SR)), dtype="float32")
        p = p.mean(1) if p.ndim > 1 else p
        if len(p) > 2 * fade:
            p[:fade] *= ramp; p[-fade:] *= ramp[::-1]
        o = int(round(s["o0"] * SR)); voice[o:o + len(p)] += p
    voice *= 0.5 / (np.percentile(np.abs(voice[voice != 0]), 99.9) + 1e-9)
    mix = voice.copy()
    chips = []
    for c in spec["chips"]:
        t0 = T_(c["at"]) - 0.08
        t1 = t0 + float(c["until"][1:]) if c["until"].startswith("+") else T_(c["until"])
        chips.append(dict(c, t0=t0, t1=t1))
    hook_end = gend[spec["groups"][spec.get("hook_groups", 1) - 1][0]]
    cues = [(0.0, "impact", 0.36), (hook_end - 0.25, "whoosh", 0.16)]
    cues += [(c["t0"], "pop" if c.get("icon") != "x" else "impact", 0.13 if c.get("icon") != "x" else 0.12) for c in chips]
    for a, b in zip(segs, segs[1:]):
        if a["g"] != b["g"] and abs(b["in"] - (a["in"] + a["n"] / FPS)) > 2:
            cues.append((b["o0"] - 0.2, "swoosh", 0.10))
    brolls = [(fn, T_(a), T_(b), float(si)) for fn, a, b, si in spec.get("broll", [])]
    cues += [(b0 - 0.2, "swoosh", 0.09) for _, b0, _, _ in brolls]
    cues += [(body / FPS - 0.3, "whoosh", 0.18), (body / FPS + 0.35, "ding", 0.10)]
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * SR)); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    bed = MUSIC.duck(MUSIC.generate(T, hook_end), voice, floor_db=-14.0)
    mix[:len(bed)] += bed * 0.13
    mix = mix[:int(T * SR)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), SR)

    # ---- assets
    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    urban_img = ul.resize((px(0.30), int(px(0.30) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
    names = [(T_(a), who) for a, who in spec.get("names", [])]

    tmp = os.path.join(build, "video_only.mp4")
    enc = ["-c:v", "libx264", "-preset", "slow" if FINAL else "veryfast", "-crf", "16" if FINAL else "24", "-pix_fmt", "yuv420p"]
    if FINAL:  # mild sharpening + high-quality tuning for the delivery file
        enc = ["-vf", "unsharp=5:5:0.55:5:5:0.0", "-tune", "film", "-profile:v", "high"] + enc
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + enc + [tmp], stdin=subprocess.PIPE)
    brd, last = {}, None
    for s in segs:
        win = next((w for w in hq if w[0] <= s["in"] and s["in"] + s["n"] / FPS <= w[1]), None)
        rd = Reader(win[2], s["in"] - win[0], s["n"]) if win else Reader(mezz, s["in"], s["n"])
        for k in range(s["n"]):
            t = s["o0"] + k / FPS
            z = s["zoom"] * (1 + 0.02 * k / s["n"]) * (1 + 0.06 * max(0, 1 - k / 6))  # small punch at every cut
            img = framed(rd.next(), z, s["focus"], s.get("fy", 0.40))
            for j, (fn, b0, b1, si) in enumerate(brolls):
                if b0 <= t < b1:
                    if j not in brd:
                        brd[j] = Reader(os.path.join(broll_dir, fn), si, int((b1 - b0) * FPS) + 2)
                    img = framed(brd[j].next(), 1.04 + 0.05 * (t - b0) / max(b1 - b0, 0.1), (0.5, 0.5), 0.5)
                    break
            last = grade(img); frame = last.convert("RGBA")
            for c in chips:
                if c["t0"] <= t < c["t1"]:
                    e = env(t, c["t0"], c["t1"], 0.15, 0.12)
                    col = c.get("color", "white")
                    im = chip(c["text"], c.get("size", 0.054), COLORS[col], FG.get(col, WHITE), icon=c.get("icon"))
                    place(frame, im, W / 2, H * ROWS[c.get("row", 1)], pop(t, c["t0"]), e[1])
            for t0, who in names:
                e = env(t, t0, t0 + 2.6, 0.3, 0.25)
                if e:
                    sc = 0.82
                    if who in ("both", "Y"):
                        ty = name_tag(*PEOPLE["Y"])
                        place(frame, ty, -ty.width + (px(0.03) + ty.width) * ease_out(e[0]), H * 0.565, sc, e[1], anchor="left")
                    if who in ("both", "P"):
                        tp = name_tag(*PEOPLE["P"]); xr = W - px(0.03) - tp.width * sc
                        place(frame, tp, W + (xr - W) * ease_out(e[0]), H * (0.565 if who == "both" else 0.565), sc, e[1], anchor="left")
            for c in caps:
                if c["s"] <= t < c["e"]:
                    imgs, pos = layout_chunk(c)
                    for kk, w in enumerate(c["words"]):
                        if w["s"] <= t + 0.02:
                            place(frame, imgs[kk], pos[kk][0], pos[kk][1], 0.6 + 0.4 * ease_out_back((t - w["s"]) / 0.12))
                    break
            place(frame, mic_badge(0.15), px(0.035), px(0.035), 1, 1, anchor="topleft")
            d = ImageDraw.Draw(frame); d.rectangle([0, 0, int(W * t / T), max(3, px(0.007))], fill=MIC_GREEN + (255,))
            if not FINAL:
                wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB); place(frame, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
            ff.stdin.write(frame.convert("RGB").tobytes())
        rd.close()
    for r in brd.values():
        r.close()
    end1, end2 = spec.get("end", ["ACL injury?", "Recover the right way."])
    for k in range(total - body):
        p = k / FPS; t = body / FPS + p
        frame = last.convert("RGBA")
        rad = math.hypot(W, H) * 0.55 * ease_out(p / 0.4)
        if rad < math.hypot(W, H) * 0.55:
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse([W / 2 - rad, H / 2 - rad, W / 2 + rad, H / 2 + rad], fill=255)
            frame.paste(Image.new("RGBA", (W, H), logo_bg + (255,)), (0, 0), m)
        else:
            frame = Image.new("RGBA", (W, H), logo_bg + (255,))
        place(frame, mic_badge(0.5), W / 2, H * 0.22, 0.85 + 0.15 * ease_out_back((p - 0.12) / 0.4), ease_out((p - 0.12) / 0.25))
        place(frame, plain("by", 0.032, (110, 120, 135)), W / 2, H * 0.375, 1, ease_out((p - 0.4) / 0.3))
        place(frame, urban_img, W / 2, H * 0.45, 1, ease_out((p - 0.45) / 0.3))
        place(frame, plain(end1, 0.05, NAVY, K.FB), W / 2, H * 0.56, 1, ease_out((p - 0.6) / 0.3))
        place(frame, plain(end2, 0.036, (90, 105, 120)), W / 2, H * 0.605, 1, ease_out((p - 0.75) / 0.3))
        place(frame, chip("WhatsApp  " + WHATSAPP, 0.052, WA_GREEN, WHITE), W / 2, H * 0.69, pop(p, 0.9, 0.35) * (1 + 0.035 * math.sin(max(p - 1.3, 0) * 5.5)))
        place(frame, plain("Book your session now", 0.036, (90, 105, 120)), W / 2, H * 0.76, 1, ease_out((p - 1.2) / 0.3))
        d = ImageDraw.Draw(frame); d.rectangle([0, 0, int(W * t / T), max(3, px(0.007))], fill=MIC_GREEN + (255,))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB); place(frame, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    json.dump({"segments": [{k: v for k, v in s.items() if k != "w"} for s in segs], "captions": [" ".join(w["w"] for w in c["words"]) for c in caps]},
              open(os.path.join(build, "timeline.json"), "w"), indent=0, default=float)
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "| groups:", [(g, round(t, 2)) for g, t in gend.items()])


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:7])

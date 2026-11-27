"""The Healing Mic: short clips cut from the full ACL episode with Yamuna & Amirul (same look as the earlier ACL shorts).

usage: python render_short.py <spec.json> <mezz1080.mp4> <a48.wav> <aligned.json> <broll_dir> <build_dir> <out.mp4> [--final]

spec.json (all word refs are "word@source_time" into the full-episode aligned transcript):
  groups:  [[id, first_word, last_word, [skip words...]], ...]   played in this order (hook first)
  chips:   [{at, until(word | "+sec" | "end:<group>"), text, color, row 1|2, icon?, size?}, ...]
  names:   [[at_word, "both"|"Y"|"A"], ...]   (two-shot: Yamuna left, Amirul right)
  broll:   [[file, from_word, to_word, src_in], ...]
  cards:   [{type: "list"|"bars", from, until, title, ...}, ...]  full-frame beat over a blurred shot (see draw_card)
  fix:     {lowercase word: replacement}, emph: {lowercase word: color}, end: [line1, line2, book line]
"""
import json, math, os, re, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import kit as K  # noqa: E402
from kit import (W, H, FPS, FINAL, px, chip, plain, title, name_tag, mic_badge, place, pop, env, chunk_captions, layout_chunk,  # noqa: E402
                 Reader, framed, blur_bg, ease_out, ease_out_back, MIC_BLUE, MIC_GREEN, NAVY, YELLOW, RED, WHITE, WA_GREEN, WHATSAPP,
                 URBAN_LOGO, URBAN_CROP)
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

SR = 48000
END_CARD = 3.8
FILLERS = {"uh", "um", "umm", "uhm", "er", "erm", "ah", "hmm", "mm"}
MAXGAP, PRE, POST = 0.30, 0.07, 0.18
COLORS = {"red": RED, "yellow": YELLOW, "green": MIC_GREEN, "blue": MIC_BLUE, "white": WHITE, "amber": (245, 150, 30), "navy": NAVY}
FG = {"yellow": NAVY, "white": NAVY}
PEOPLE = {"A": ("AMIRUL", "Senior Sports Therapist"), "Y": ("YAMUNA", "Principal Physiotherapist")}
MUSIC_GAIN, MUSIC_FLOOR_DB = 0.18, -12.0  # client wants the music bed louder than the earlier shorts (0.13 / -14)
SPEAKER_DEFAULT = {"A": (0.69, 0.31), "Y": (0.26, 0.40)}  # speakers who get a tight crop (Amirul right, Yamuna left)
SPEAKER_ZOOM = {"A": 1.75, "Y": 1.75}  # Yamuna's face is smaller in the two-shot

# same contrast grade as the full episode
_x = np.arange(256) / 255.0
_sig = lambda v: 1 / (1 + np.exp(-v))
_c = (_sig(6 * (_x - 0.5)) - _sig(-3)) / (_sig(3) - _sig(-3))
LUT = np.clip(255 * (0.25 * _x + 0.75 * _c), 0, 255).astype(np.uint8)


def grade(img):
    a = cv2.LUT(np.asarray(img), LUT)
    g = cv2.cvtColor(a, cv2.COLOR_RGB2GRAY)[..., None].astype(np.float32)
    return Image.fromarray(np.clip(g + (a.astype(np.float32) - g) * 1.1, 0, 255).astype(np.uint8))


def draw_card(c, t, shot):
    """Beat card over a blurred copy of the shot (fades in/out over 0.2 s).
    list: title + rows of chips that pop in at their words (items: [text, at_word, color, icon]).
    bars: title + a state label + horizontal bars that animate to each state's values
          (bars: [label, ...], states: [[at_word, label, [v, ...], color], ...], values in %)."""
    e = env(t, c["t0"], c["t1"], 0.2, 0.2); a = min(e)
    frame = Image.blend(shot, blur_bg(shot, 0.6), a).convert("RGBA")
    place(frame, title(c["title"], c.get("title_size", 0.062), YELLOW), W / 2, H * 0.17, pop(t, c["t0"], 0.3), a)
    if c.get("note"):
        place(frame, plain(c["note"], 0.03, (215, 225, 236)), W / 2, H * 0.225, 1, a * ease_out((t - c["t0"] - 0.3) / 0.3))
    if c.get("type", "list") == "list":
        n = len(c["items"]); step = min(0.08, 0.34 / max(n, 1)); y0 = H * (0.29 + step / 2)  # last row stays above the captions
        for k, it in enumerate(c["items"]):
            if t >= it["t"] - 0.05:
                col = it["color"]
                im = chip(it["text"], c.get("size", 0.046), COLORS[col], FG.get(col, WHITE), icon=it["icon"], width=0.84)
                place(frame, im, W / 2, y0 + k * step * H, pop(t, it["t"] - 0.05, 0.25), a)
    else:
        st = [s for s in c["states"] if t >= s["t"] - 0.05]
        cur = st[-1] if st else None; prev = st[-2] if len(st) > 1 else None
        if cur:
            col = cur["color"]
            place(frame, chip(cur["label"], 0.05, COLORS[col], FG.get(col, WHITE)), W / 2, H * 0.31, pop(t, cur["t"] - 0.05, 0.25), a)
        k = ease_out((t - cur["t"]) / 0.6) if cur else 0
        d = ImageDraw.Draw(frame); bw, bh, x0 = W * 0.62, px(0.06), W * 0.27
        for j, lab in enumerate(c["bars"]):
            y = H * (0.42 + 0.1 * j)
            v0 = prev["vals"][j] if prev else 0; v1 = cur["vals"][j] if cur else 0; v = v0 + (v1 - v0) * k
            place(frame, plain(lab, 0.04, WHITE, K.FB), W * 0.05, y, 1, a, anchor="left")
            d.rounded_rectangle([x0, y - bh / 2, x0 + bw, y + bh / 2], radius=bh // 2, fill=(255, 255, 255, int(60 * a)))
            if v > 1:
                hot = MIC_GREEN if j == 0 else (RED if v >= 60 else (245, 150, 30))  # bar 0 = muscle (good), others = load
                d.rounded_rectangle([x0, y - bh / 2, x0 + bw * v / 100, y + bh / 2], radius=bh // 2, fill=hot + (int(255 * a),))
    return frame


class HeadSeg:
    """MediaPipe selfie_multiclass (LiteRT). Heads = face-skin blobs grown by a hair margin (0.75h above, 0.3w each side),
    so long hair resting on the shoulders does not count as 'face'. Used to keep chips off heads and by --audit."""
    def __init__(self, model):
        from ai_edge_litert.interpreter import Interpreter
        self.it = Interpreter(model_path=model); self.it.allocate_tensors()
        self.i, self.o = self.it.get_input_details()[0], self.it.get_output_details()[0]

    def probs(self, img):
        x = np.asarray(img.convert("RGB").resize((256, 256), Image.BILINEAR), np.float32)[None] / 255.0
        self.it.set_tensor(self.i["index"], x); self.it.invoke()
        y = self.it.get_tensor(self.o["index"])[0]
        e = np.exp(y - y.max(-1, keepdims=True)); return e / e.sum(-1, keepdims=True)  # 0 bg 1 hair 2 body 3 face 4 clothes 5 other

    def boxes(self, img, p=None):
        p = self.probs(img) if p is None else p
        n, lab, st, _ = cv2.connectedComponentsWithStats((p[..., 3] > 0.5).astype(np.uint8))
        big = max([st[k][4] for k in range(1, n)], default=0)
        out = []
        for k in range(1, n):
            x, y, w, h, a = st[k]
            if a >= max(80, 0.25 * big):  # real faces only: skips the small photos of people on the banners behind them
                out.append(((x - 0.3 * w) / 256, (y - 0.75 * h) / 256, (x + 1.3 * w) / 256, (y + 1.2 * h + 3) / 256))
        return out

    def head_mask(self, img):
        p = self.probs(img); m = np.zeros((256, 256), bool); fh = (p[..., 1] + p[..., 3]) > 0.5
        for x0, y0, x1, y1 in self.boxes(img, p):
            ys, xs = slice(max(0, int(y0 * 256)), int(y1 * 256) + 1), slice(max(0, int(x0 * 256)), int(x1 * 256) + 1)
            m[ys, xs] |= fh[ys, xs]
        return np.asarray(Image.fromarray(m.astype(np.uint8) * 255).resize(img.size, Image.NEAREST)) > 0


def _cost(m, y0, y1, x0, x1):
    h, w = m.shape
    r = m[max(0, int(y0 * h)):max(1, int(y1 * h)), int(x0 * w):int(x1 * w)]
    return float(r.mean()) if r.size else 0.0


def chip_rows(m):
    """m: union of head masks (hair + face) over the shot. Returns ({row: y}, caption_y).
    Two chip rows (row2 = row1 + 0.072H) stay at 0.135H when that band is clear of heads; otherwise the highest clear band
    above the captions (row1 <= 0.555H). Camera close-ups (face fills the middle): chips go on the chest (row1 0.56-0.68H)
    and the captions drop to 0.845H. If nothing is clear at all, the least covered option."""
    opts = [(0.135, 0.70)] + [(round(0.15 + 0.01 * i, 3), 0.70) for i in range(41)] + [(round(0.56 + 0.01 * i, 3), 0.845) for i in range(13)]
    cost = {o: _cost(m, o[0] - 0.034, o[0] + 0.072 + 0.034, 0.08, 0.92) + _cost(m, o[1] - 0.06, o[1] + 0.06, 0.07, 0.93) for o in opts}
    clear = [o for o in opts if cost[o] < 0.002]
    r1, cap = clear[0] if clear else min(opts, key=lambda o: cost[o])
    return {1: r1, 2: r1 + 0.072}, cap


def tag_y(m):
    """Name tags (Yamuna left, Amirul right): 0.565H unless a head is there, then the next clear height up to 0.62H."""
    cands = [round(0.565 + 0.005 * i, 3) for i in range(16)]  # up to 0.64H
    cost = {y: _cost(m, y - 0.035, y + 0.035, 0.03, 0.46) + _cost(m, y - 0.035, y + 0.035, 0.54, 0.97) for y in cands}
    clear = [y for y in cands if cost[y] < 0.002]
    return clear[0] if clear else min(cands, key=lambda y: cost[y])


def badge_clear(m):
    return _cost(m, 0.015, 0.115, 0.03, 0.19) < 0.002  # Healing Mic badge area (top-left)


class FaceAudit:
    """--audit: on every 3rd shot frame flag any overlay pixel (captions, chips, tags, badge, bar, watermark) on a head."""
    def __init__(self, seg, build):
        self.seg, self.hits, self.checked = seg, [], 0
        self.dir = os.path.join(build, "audit"); os.makedirs(self.dir, exist_ok=True)
        for f in os.listdir(self.dir):
            os.remove(os.path.join(self.dir, f))

    def check(self, t, clean, frame):
        self.checked += 1
        hm = self.seg.head_mask(clean)
        ov = np.abs(np.asarray(frame.convert("RGB"), np.int16) - np.asarray(clean, np.int16)).max(-1) > 40
        inter = hm & ov; n = int(inter.sum())
        if n > 0.0002 * W * H:  # ~100 px at 540x960
            ys, xs = np.nonzero(inter)
            self.hits.append((t, n, int(n * 100 / max(hm.sum(), 1)), round(ys.min() / H, 3), round(ys.max() / H, 3)))
            vis = np.asarray(frame.convert("RGB")).copy(); vis[hm] = (vis[hm] * 0.6 + np.array([0, 90, 255]) * 0.4).astype(np.uint8)
            vis[inter] = (255, 0, 0)
            Image.fromarray(vis).save(os.path.join(self.dir, f"t{t:06.2f}.png"))

    def report(self):
        runs = []
        for h in self.hits:  # merge consecutive sampled frames into ranges
            if runs and h[0] - runs[-1][1] < 0.15:
                runs[-1][1] = h[0]; runs[-1][2] = max(runs[-1][2], h[2]); runs[-1][3] = min(runs[-1][3], h[3]); runs[-1][4] = max(runs[-1][4], h[4])
            else:
                runs.append([h[0], h[0], h[2], h[3], h[4]])
        print(f"AUDIT {self.checked} frames checked, {len(self.hits)} with overlay on a head")
        for a, b, pct, y0, y1 in runs:
            print(f"  {a:6.2f}-{b:6.2f}s  up to {pct}% of head covered, rows y={y0:.2f}H..{y1:.2f}H")


def broll_frame(img, q):
    """q = 0..1 through the b-roll span: slow push-in. Landscape clips are shown whole over a blurred cover background."""
    if img.width > img.height:
        return K.landscape_framed(img, 0.04 * q)
    return framed(img, 1.04 + 0.05 * q, (0.5, 0.5), 0.5)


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
    gopt = {}
    for gid, a, b, *rest in spec["groups"]:
        gopt[gid] = next((r for r in rest if isinstance(r, dict)), {})
        skip = {idx(r) for r in next((r for r in rest if isinstance(r, list)), [])}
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
    for i, w in enumerate(words):  # a new group or a new sentence starts with a capital (cuts often drop a leading "so")
        if i == 0 or words[i - 1]["seg"] != w["seg"] or words[i - 1]["w"].endswith((".", "?", "!")):
            w["w"] = w["w"][:1].upper() + w["w"][1:]
    K.EMPH = {k: (COLORS[v], FG.get(v, WHITE)) for k, v in spec.get("emph", {}).items()}
    caps = chunk_captions(words)

    # ---- framing: detect faces at each segment's middle frame.
    # Camera close-up (one big face) -> gentle zoom on it. Otherwise the group's "who" decides:
    # "A"/"Y" -> tight crop on that speaker (Amirul right, Yamuna left in the two-shot), "both"/none -> wide two-shot.
    cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    prof = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_profileface.xml")
    for s in segs:
        mid = s["in"] + s["n"] / FPS / 2
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{mid:.2f}", "-i", mezz, "-frames:v", "1", "-vf", "scale=540:960",
                              "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
        fr = np.frombuffer(raw, np.uint8).reshape(960, 540)
        d = [(x / 540 + w / 1080, y / 960 + h / 1920, w / 540) for x, y, w, h in cas.detectMultiScale(fr, 1.08, 5, minSize=(30, 30))]
        if not any(0.15 < x[1] < 0.65 for x in d):  # people facing each other: try profile faces (both directions)
            d += [(x / 540 + w / 1080, y / 960 + h / 1920, w / 540) for x, y, w, h in prof.detectMultiScale(fr, 1.08, 5, minSize=(30, 30))]
            d += [(1 - x / 540 - w / 1080, y / 960 + h / 1920, w / 540) for x, y, w, h in prof.detectMultiScale(fr[:, ::-1].copy(), 1.08, 5, minSize=(30, 30))]
        s["faces"] = [x for x in d if 0.15 < x[1] < 0.65]
    flip = 0
    for gid in dict.fromkeys(s["g"] for s in segs):
        ss = [s for s in segs if s["g"] == gid]; who = gopt[gid].get("who", "both")
        picks = []
        for s in ss:
            d = sorted(s["faces"])
            if len(d) >= 1 and who in SPEAKER_DEFAULT and not (len(d) == 1 and d[0][2] > 0.2):
                f = d[-1] if who == "A" else d[0]
                if (f[0] > 0.5) == (who == "A"):
                    picks.append(f[:2])
        gf = tuple(np.median(picks, axis=0)) if picks else None  # speaker not found (off-frame / camera zoomed) -> wide
        for s in ss:
            d = s["faces"]; flip += 1
            if len(d) == 1 and d[0][2] > 0.2:  # camera already zoomed in on one person
                s["zoom"], s["focus"], s["fy"] = (1.12 if flip % 2 else 1.2), (d[0][0], d[0][1]), 0.47  # face lower: hair clear of chip rows
            elif who in SPEAKER_DEFAULT and gf:
                s["zoom"], s["focus"], s["fy"] = gopt[gid].get("zoom", SPEAKER_ZOOM[who]) * (1.0 if flip % 2 else 1.07), gf, 0.43
            else:
                s["zoom"], s["focus"], s["fy"] = gopt[gid].get("zoom", 1.08), (0.5, 0.40), 0.40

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
    cards = []
    for c in spec.get("cards", []):
        c = dict(c, t0=T_(c["from"]) - 0.1, t1=T_(c["until"]))
        c["items"] = [dict(text=it[0], t=T_(it[1]), color=it[2] if len(it) > 2 else "white", icon=it[3] if len(it) > 3 else None)
                      for it in c.get("items", [])]
        c["states"] = [dict(t=T_(st[0]), label=st[1], vals=st[2], color=st[3]) for st in c.get("states", [])]
        cards.append(c)
        cues.append((c["t0"] - 0.05, "swoosh", 0.12))
        cues += [(it["t"], "tick" if it["icon"] != "x" else "pop", 0.14) for it in c["items"]]
        cues += [(st["t"], "pop", 0.13) for st in c["states"]]
    cues += [(body / FPS - 0.3, "whoosh", 0.18), (body / FPS + 0.35, "ding", 0.10)]
    if "--check" in sys.argv:  # validate the spec and print the cut, without rendering
        for gid in dict.fromkeys(x["g"] for x in segs):
            ws = [w["w"] for w in words if w["seg"] == gid]
            print(f"  {gid:4s} {gend[gid]:6.2f}s  {gopt[gid].get('who', 'both'):4s} " + " ".join(ws))
        print(f"  total {T:.1f}s (body {body / FPS:.1f}s + end card) | {len(caps)} caption chunks | {len(chips)} chips | {len(cards)} cards")
        return
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * SR)); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    bed = MUSIC.duck(MUSIC.generate(T, hook_end), voice, floor_db=MUSIC_FLOOR_DB)
    mix[:len(bed)] += bed * MUSIC_GAIN
    mix = mix[:int(T * SR)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), SR)

    # ---- assets
    ul = Image.open(URBAN_LOGO).convert("RGB"); logo_bg = ul.getpixel((40, 40)); ul = ul.crop(URBAN_CROP)
    urban_img = ul.resize((px(0.30), int(px(0.30) * ul.height / ul.width)), Image.LANCZOS).convert("RGBA")
    names = [(T_(a), who) for a, who in spec.get("names", [])]

    seg_model = next((x.split("=", 1)[1] for x in sys.argv if x.startswith("--seg=")), None)
    assert seg_model, "--seg=<selfie_multiclass.tflite> is required (keeps chips off faces)"
    hs = HeadSeg(seg_model)
    audit = FaceAudit(hs, build) if "--audit" in sys.argv else None

    def grab(path, t0):
        r = Reader(path, max(t0, 0), 1); im = r.next(); r.close(); return im

    # head positions per shot (3 sampled frames, framed exactly like the render) -> chip rows per shot
    for s in segs:
        win = next((w for w in hq if w[0] <= s["in"] and s["in"] + s["n"] / FPS <= w[1]), None)
        m = None
        for k in sorted({0, s["n"] // 2, max(s["n"] - 2, 0)}):
            src = grab(win[2], s["in"] - win[0] + k / FPS) if win else grab(mezz, s["in"] + k / FPS)
            z = s["zoom"] * (1 + 0.02 * k / s["n"]) * (1 + 0.06 * max(0, 1 - k / 6))
            hm = hs.head_mask(framed(src, z, s["focus"], s.get("fy", 0.40)))[::4, ::4]
            m = hm if m is None else (m | hm)
        (s["rows"], s["cap_y"]), s["badge"], s["tag_y"] = chip_rows(m), badge_clear(m), tag_y(m)
    broll_rows = {}
    for j, (fn, b0, b1, si) in enumerate(brolls):
        m = None
        for q in (0.0, 0.5, 0.97):
            src = grab(os.path.join(broll_dir, fn), si + q * (b1 - b0))
            hm = hs.head_mask(broll_frame(src, q))[::4, ::4]
            m = hm if m is None else (m | hm)
        broll_rows[j] = (*chip_rows(m), badge_clear(m))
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
            img = framed(rd.next(), z, s["focus"], s.get("fy", 0.40)); rows, cap_y, badge = s["rows"], s["cap_y"], s["badge"]
            for j, (fn, b0, b1, si) in enumerate(brolls):
                if b0 <= t < b1:
                    if j not in brd:
                        brd[j] = Reader(os.path.join(broll_dir, fn), si, int((b1 - b0) * FPS) + 2)
                    img = broll_frame(brd[j].next(), (t - b0) / max(b1 - b0, 0.1)); rows, cap_y, badge = broll_rows[j]
                    break
            last = grade(img); frame = last.convert("RGBA")
            card = next((c for c in cards if c["t0"] <= t < c["t1"]), None)
            if card:
                frame = draw_card(card, t, last)
            for c in ([] if card else chips):
                if c["t0"] <= t < c["t1"]:
                    e = env(t, c["t0"], c["t1"], 0.15, 0.12)
                    col = c.get("color", "white")
                    im = chip(c["text"], c.get("size", 0.054), COLORS[col], FG.get(col, WHITE), icon=c.get("icon"))
                    place(frame, im, W / 2, H * rows[c.get("row", 1)], pop(t, c["t0"]), e[1])
            for t0, who in ([] if card else names):
                e = env(t, t0, t0 + 2.6, 0.3, 0.25)
                if e:
                    sc = 0.82
                    if who in ("both", "Y"):
                        ty = name_tag(*PEOPLE["Y"])
                        place(frame, ty, -ty.width + (px(0.03) + ty.width) * ease_out(e[0]), H * s["tag_y"], sc, e[1], anchor="left")
                    if who in ("both", "A"):
                        tp = name_tag(*PEOPLE["A"]); xr = W - px(0.03) - tp.width * sc
                        place(frame, tp, W + (xr - W) * ease_out(e[0]), H * s["tag_y"], sc, e[1], anchor="left")
            if not card and any(env(t, t0, t0 + 2.6) for t0, _ in names):  # name tags up: captions sit below them
                cap_y = max(cap_y, s["tag_y"] + 0.115)
            for c in caps:
                if c["s"] <= t < c["e"]:
                    imgs, pos = layout_chunk(c)
                    for kk, w in enumerate(c["words"]):
                        if w["s"] <= t + 0.02:
                            place(frame, imgs[kk], pos[kk][0], pos[kk][1] + (cap_y - 0.70) * H, 0.6 + 0.4 * ease_out_back((t - w["s"]) / 0.12))
                    break
            if badge or card:
                place(frame, mic_badge(0.15), px(0.035), px(0.035), 1, 1, anchor="topleft")
            d = ImageDraw.Draw(frame); d.rectangle([0, 0, int(W * t / T), max(3, px(0.007))], fill=MIC_GREEN + (255,))
            if not FINAL:
                wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB); place(frame, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
            if audit and not card and k % 3 == 0:
                audit.check(t, last, frame)
            ff.stdin.write(frame.convert("RGB").tobytes())
        rd.close()
    for r in brd.values():
        r.close()
    end1, end2, book = (spec.get("end", ["ACL injury?", "Recover the right way."]) + ["Book your session now"])[:3]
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
        place(frame, plain(book, 0.036, (90, 105, 120)), W / 2, H * 0.76, 1, ease_out((p - 1.2) / 0.3))
        d = ImageDraw.Draw(frame); d.rectangle([0, 0, int(W * t / T), max(3, px(0.007))], fill=MIC_GREEN + (255,))
        if not FINAL:
            wm = plain("PREVIEW", 0.03, (160, 160, 160, 170), K.FB); place(frame, wm, W - px(0.04) - wm.width, H - px(0.05), anchor="topleft")
        ff.stdin.write(frame.convert("RGB").tobytes())
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    json.dump({"segments": [{k: v for k, v in s.items() if k != "w"} for s in segs], "captions": [" ".join(w["w"] for w in c["words"]) for c in caps]},
              open(os.path.join(build, "timeline.json"), "w"), indent=0, default=float)
    if audit:
        audit.report()
    print("wrote", out_path, f"{T:.2f}s", f"{W}x{H}", "| groups:", [(g, round(t, 2)) for g, t in gend.items()])


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:7])

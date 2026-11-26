"""The Healing Mic, ACL episode with Yamuna & Amirul (BM/English): podcast-style render (subtitles + logos only, no motion graphics).

usage: python render_full.py <mezz.mp4> <audio48k.wav> <aligned.json> <edl.json> <build_dir> <out.mp4> [--final]
  mezz.mp4 = 1080x1920 30fps mezzanine made from the 4K original (see EDIT_NOTES.md)
  default = PREVIEW 540x960 (watermark), --final = 1080x1920

Timeline: cold open (teaser) -> title card -> cleaned conversation -> end card.
Python assembles frames (cuts + subtle punch-in on jump cuts + static logos); ffmpeg burns ASS subtitles.
"""
import json, math, os, re, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sfx as SFX  # noqa: E402
import music as MUSIC  # noqa: E402

FINAL = "--final" in sys.argv
W, H = (1080, 1920) if FINAL else (540, 960)
FPS, SR = 30, 48000
TITLE, END = 3.4, 5.0
JUMP_GAP, PUNCH = 0.45, 1.08  # source gap that counts as a visible jump cut, punch-in factor
WHATSAPP = "017-800 8083"
EPISODE = ["ACL Injury:", "Why Recovery", "Takes 1 Year"]
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FBOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
NAVY, MIC_BLUE, MIC_GREEN, WA_GREEN = (10, 28, 54), (16, 78, 140), (58, 164, 54), (37, 211, 102)
WORD_FIX = {"i": "I", "i'm": "I'm", "i've": "I've", "i'll": "I'll", "i'd": "I'd", "acl": "ACL", "acs": "ACL",
            "mcl": "MCL", "bosu": "BOSU", "youtube": "YouTube", "ok": "okay"}
FILLERS = {"uh", "um", "umm", "uhm", "er", "erm", "ah", "hmm", "mm"}
# word-sequence fixes for Whisper mishearings, applied to the word list BEFORE it is split into subtitle lines
PHRASE_FIX = [("puganish warrior", "Puganesheswary"), ("anti-crucial ligament", "anterior cruciate ligament"),
              ("minus you know sprain", "minor sprain"), ("complete tap", "complete tear"), ("the tap", "the tear"),
              ("beat or without", "with or without"), ("resistor bend", "resistance band"), ("resistor band", "resistance band"),
              ("booster board", "BOSU ball"), ("booster ball", "BOSU ball"), ("curiosis", "scoliosis"), ("cordyceps", "quadriceps"),
              ("miss yamuna", "Miss Yamuna"), ("missyamura", "Miss Yamuna"), ("miss yamna", "Miss Yamuna"), ("samona", "Miss Yamuna"),
              ("yamuna", "Yamuna"), ("bennington's", "badminton"), ("partial pain", "partial tear"),
              ("pendant partial day", "tendon partial tear"), ("spots", "sports"), ("for the gains", "for the games"),
              ("whole injury", "old injury"), ("mr and", "MRI and"), ("force the scar tissue", "form scar tissue"),
              ("mu liverpool", "Liverpool,"), ("pahang clubs", "Pahang club"), ("ashley", "actually"),
              ("from ac itself", "from ACL itself"), ("for easy", "for ACL"), ("sports or nothing", "sports or not"),
              ("pay or gain", "play again"), ("go for the job", "go for a jog"), ("chat gpt", "ChatGPT"), ("google's", "Google"),
              ("my ship", "my patients"), ("give yourself a video", "give yourself time"), ("21 things take", "so"),
              ("urban sports and rehab center", "Urban Sports and Rehab Centre"), ("urban sports", "Urban Sports"),
              ("mecca", "Mecca"), ("umrah", "Umrah"), ("arsenal", "Arsenal"), ("liverpool", "Liverpool")]
# (legacy) line-level regex fixes for Whisper mishearings (applied to each subtitle line, case-insensitive)
SUB_FIX = [(r"\bpuganish warrior\b", "Puganesheswary"), (r"\banti-crucial ligament\b", "anterior cruciate ligament"),
           (r"\bminus you know sprain\b", "minor sprain"), (r"\bcomplete tap\b", "complete tear"), (r"\bthe tap\b", "the tear"),
           (r"\bbeat or without\b", "with or without"), (r"\bresistor (bend|band)\b", "resistance band"),
           (r"\bbooster (board|ball)\b", "BOSU ball"), (r"\bcuriosis\b", "scoliosis"), (r"\bcordyceps\b", "quadriceps"),
           (r"\bmiss ?yam\w*\b", "Miss Yamuna"), (r"\byamuna\b", "Yamuna"), (r"\bpuganesh\w*\b", "Puganesheswary"), (r"\bsamona\b", "Miss Yamuna"), (r"\bbennington'?s\b", "badminton"),
           (r"\bpartial pain\b", "partial tear"), (r"\bpendant partial day\b", "tendon partial tear"),
           (r"\bspots\b", "sports"), (r"\bfor the gains\b", "for the games"), (r"\bwhole injury\b", "old injury"),
           (r"\bmr and\b", "MRI and"), (r"\bforce the scar tissue\b", "form scar tissue"), (r"\bmu liverpool\b", "Liverpool,"),
           (r"\bpahang clubs\b", "Pahang club"), (r"\bashley\b", "actually"), (r"\bfrom ac itself\b", "from ACL itself"),
           (r"\bfor easy\b", "for ACL"), (r"\bsports or nothing\b", "sports or not"), (r"\bpay or gain\b", "play again"),
           (r"\bgo for the job\b", "go for a jog"), (r"\burban sports and rehab center\b", "Urban Sports and Rehab Centre"),
           (r"\burban sports\b", "Urban Sports"), (r"\bchat gpt\b", "ChatGPT"), (r"\bgoogle'?s\b", "Google"),
           (r"\bmecca\b", "Mecca"), (r"\bumrah\b", "Umrah"), (r"\barsenal\b", "Arsenal"), (r"\bmri\b", "MRI"),
           (r"\bpcl\b", "PCL"), (r"\bmcl\b", "MCL"), (r"\bacl\b", "ACL"), (r"\bmy ship\b", "my patients"),
           (r"\bgive yourself a video\b", "give yourself time"), (r"\bsome some\b", "some")]


def px(v):
    return int(round(v * W))


def F(p, s):
    return ImageFont.truetype(p, s)


# ---------------------------------------------------------------- static assets
def rgba(path, width):
    im = Image.open(os.path.join(HERE, "assets", path)).convert("RGBA")
    return im.resize((width, int(width * im.height / im.width)), Image.LANCZOS)


def overlay_layer():
    """Persistent top bar: Healing Mic badge (left), Urban badge (right), centre name (middle)."""
    lay = Image.new("RGBA", (W, int(H * 0.13)), (0, 0, 0, 0))
    mic = rgba("badge_mic.png", px(0.17)); urb = rgba("badge_urban.png", px(0.2))
    lay.alpha_composite(mic, (px(0.025), px(0.02)))
    lay.alpha_composite(urb, (W - urb.width - px(0.03), px(0.03)))
    d = ImageDraw.Draw(lay)
    cx = W / 2 + px(0.01)
    d.text((cx, px(0.075)), "THE HEALING MIC", font=F(FB, px(0.042)), fill="white", anchor="mm", stroke_width=max(2, px(0.005)), stroke_fill=(0, 0, 0, 160))
    d.text((cx, px(0.125)), "Urban Sports & Rehab Centre", font=F(FBOLD, px(0.031)), fill="white", anchor="mm", stroke_width=max(2, px(0.004)), stroke_fill=(0, 0, 0, 160))
    a = np.asarray(lay).astype(np.float32)
    return a[..., :3], a[..., 3:] / 255.0


def card(kind):
    bg = Image.open(os.path.join(HERE, "assets", "logo_src.jpg")).convert("RGB").getpixel((40, 40))
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    mic = rgba("badge_mic.png", px(0.62 if kind == "title" else 0.5))
    im.paste(mic, ((W - mic.width) // 2, int(H * (0.07 if kind == "title" else 0.1))), mic)
    if kind == "title":
        d.text((W / 2, H * 0.43), "EPISODE", font=F(FBOLD, px(0.035)), fill=(110, 125, 140), anchor="mm")
        for k, line in enumerate(EPISODE):
            d.text((W / 2, H * (0.48 + 0.045 * k)), line, font=F(FB, px(0.07)), fill=NAVY if k else MIC_BLUE, anchor="mm")
        d.text((W / 2, H * 0.64), "with Yamuna & Amirul", font=F(FBOLD, px(0.036)), fill=(70, 90, 110), anchor="mm")
        d.text((W / 2, H * 0.715), "presented by", font=F(FBOLD, px(0.03)), fill=(120, 130, 145), anchor="mm")
        urb = rgba("badge_urban.png", px(0.34)); im.paste(urb, ((W - urb.width) // 2, int(H * 0.735)), urb)
    else:
        d.text((W / 2, H * 0.42), "Thank you for listening", font=F(FB, px(0.06)), fill=NAVY, anchor="mm")
        urb = rgba("badge_urban.png", px(0.34)); im.paste(urb, ((W - urb.width) // 2, int(H * 0.46)), urb)
        d.text((W / 2, H * 0.635), "Urban Sports & Rehab Centre", font=F(FB, px(0.05)), fill=MIC_BLUE, anchor="mm")
        pw, ph = px(0.66), px(0.1)
        d.rounded_rectangle([(W - pw) / 2, H * 0.69, (W + pw) / 2, H * 0.69 + ph], radius=ph // 2, fill=WA_GREEN)
        d.text((W / 2, H * 0.69 + ph / 2), "WhatsApp  " + WHATSAPP, font=F(FB, px(0.05)), fill="white", anchor="mm")
        d.text((W / 2, H * 0.78), "Book your session now", font=F(FBOLD, px(0.036)), fill=(90, 105, 120), anchor="mm")
    return np.asarray(im)


# ---------------------------------------------------------------- video io
class SeqReader:
    """Decodes the mezzanine sequentially from a start frame; frame(i) skips forward as needed."""
    def __init__(self, path, start_frame=0):
        self.i = start_frame - 1
        self.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{start_frame / FPS:.3f}", "-i", path, "-vf", f"scale={W}:{H}",
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=W * H * 3 * 4)
        self.cur = None

    def frame(self, idx):
        while self.i < idx:
            buf = self.p.stdout.read(W * H * 3)
            if len(buf) < W * H * 3:
                break
            self.cur = np.frombuffer(buf, np.uint8).reshape(H, W, 3); self.i += 1
        return self.cur

    def close(self):
        self.p.stdout.close(); self.p.kill()


# ---- colour grade (camera footage only): S-curve contrast + mild saturation
GRADE_STRENGTH, GRADE_SAT = 0.75, 1.10
_x = np.arange(256) / 255.0
_sig = lambda v: 1 / (1 + np.exp(-v))
_a = 6.0
_curve = (_sig(_a * (_x - 0.5)) - _sig(-_a / 2)) / (_sig(_a / 2) - _sig(-_a / 2))
LUT = np.clip(255 * ((1 - GRADE_STRENGTH) * _x + GRADE_STRENGTH * _curve), 0, 255).astype(np.uint8)


def grade(fr):
    g = cv2.LUT(fr, LUT)
    if GRADE_SAT != 1.0:
        gray = cv2.cvtColor(g, cv2.COLOR_RGB2GRAY)[..., None].astype(np.float32)
        g = np.clip(gray + (g.astype(np.float32) - gray) * GRADE_SAT, 0, 255).astype(np.uint8)
    return g


def punch(fr, z):
    if z <= 1.001:
        return fr
    cw, ch = int(W / z), int(H / z)
    x0, y0 = (W - cw) // 2, int(H * 0.42 - ch * 0.42)
    return cv2.resize(fr[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LINEAR)


# ---------------------------------------------------------------- subtitles
def ass_time(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


def build_subs(words, timeline, path):
    ow = []  # words on the output timeline
    for seg in timeline:
        if seg.get("src_in") is None:
            continue
        for w in words[seg["w0"]:seg["w1"] + 1]:
            if w["w"].lower().strip(".,?!") in FILLERS:
                continue
            t = seg["out_start"] + w["s"] - seg["src_in"]
            if t < seg["out_start"] - 0.05 or t > seg["out_end"]:
                continue
            txt = w["w"].strip(); key = txt.lower().strip(".,?!")
            if key in WORD_FIX:
                txt = txt.lower().replace(key, WORD_FIX[key])
            ow.append({"w": txt, "s": t, "e": seg["out_start"] + w["e"] - seg["src_in"], "kind": seg["kind"], "src": w["s"]})
    # merge split hyphenated tokens ("x" "-ray") and apply word-sequence fixes
    merged = []
    for w in ow:
        if merged and w["w"].startswith("-"):
            merged[-1]["w"] += w["w"]; merged[-1]["e"] = w["e"]
        else:
            merged.append(dict(w))
    ow = merged
    nz = lambda x: x.lower().strip(".,?!")
    i = 0
    while i < len(ow):
        for frm, to in PHRASE_FIX:
            f = frm.split()
            if [nz(x["w"]) for x in ow[i:i + len(f)]] == f:
                ow[i]["w"] = to; ow[i]["e"] = ow[i + len(f) - 1]["e"]
                del ow[i + 1:i + len(f)]
                break
        i += 1
    # keep TRANSCRIPT order (aligned times can overlap by a few ms); make times monotonic for display
    for k in range(1, len(ow)):
        ow[k]["s"] = max(ow[k]["s"], ow[k - 1]["s"] + 0.01)
        ow[k]["e"] = max(ow[k]["e"], ow[k]["s"])
    events, cur = [], []
    for i, w in enumerate(ow):
        if cur and (w["s"] - cur[-1]["e"] > 0.6 or w["kind"] != cur[-1]["kind"] or abs(w["src"] - cur[-1]["src"]) > 3.0 or len(" ".join(x["w"] for x in cur + [w])) > 52
                    or len(cur) >= 10):
            events.append(cur); cur = []
        cur.append(w)
        if w["w"].endswith((".", "?", "!")) and len(" ".join(x["w"] for x in cur)) > 18:
            events.append(cur); cur = []
    if cur:
        events.append(cur)
    lines = []
    for k, ev in enumerate(events):
        txt = " ".join(x["w"] for x in ev).replace(" -", "-")  # re-join split hyphenated words ("x -ray")
        for pat, rep in SUB_FIX:
            txt = re.sub(pat, rep, txt, flags=re.I)
        new_thought = k == 0 or ev[0]["kind"] != events[k - 1][-1]["kind"] or ev[0]["s"] - events[k - 1][-1]["e"] > 0.5
        if new_thought:  # capitalise only where a new utterance starts, not mid-sentence continuations
            txt = txt[0].upper() + txt[1:]
        if len(txt) > 28:  # balance into two lines
            words_ = txt.split(); best = min(range(1, len(words_)), key=lambda j: abs(len(" ".join(words_[:j])) - len(" ".join(words_[j:]))))
            txt = " ".join(words_[:best]) + r"\N" + " ".join(words_[best:])
        end = ev[-1]["e"] + 0.35
        if k + 1 < len(events):
            end = min(end, events[k + 1][0]["s"] - 0.02)
        lines.append(f"Dialogue: 0,{ass_time(ev[0]['s'])},{ass_time(max(end, ev[-1]['e']))},Sub,,0,0,0,,{txt}")
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter,66,&H00FFFFFF,&H000000FF,&H00000000,&H78000000,-1,0,0,0,100,100,0,0,1,5,2,2,80,80,420,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    open(path, "w").write(head + "\n".join(lines) + "\n")
    return len(lines)


# ---------------------------------------------------------------- main
def main(mezz, audio, aligned, edl_path, build, out_path):
    os.makedirs(build, exist_ok=True)
    words = [w for w in json.load(open(aligned)) if w["s"] is not None]  # same indexing as auto_plan.py
    segs = json.load(open(edl_path))["segments"]
    cold = [s for s in segs if s["kind"] == "cold"]; mainl = [s for s in segs if s["kind"] == "main"]

    # ---- output timeline
    timeline, f = [], 0
    def add(seg, kind):
        nonlocal f
        n = max(1, round((seg["out"] - seg["in"]) * FPS))
        timeline.append({"kind": kind, "src_in": seg["in"], "f0": round(seg["in"] * FPS), "n": n, "w0": seg["w0"], "w1": seg["w1"],
                         "out_start": f / FPS, "out_end": (f + n) / FPS, "start_frame": f}); f += n
    for s in cold:
        add(s, "cold")
    title_f0 = f; f += int(TITLE * FPS)
    timeline.append({"kind": "title", "src_in": None, "start_frame": title_f0, "n": int(TITLE * FPS), "out_start": title_f0 / FPS})
    main_f0 = f
    for s in mainl:
        add(s, "main")
    end_f0 = f; total = f + int(END * FPS); T = total / FPS
    json.dump(timeline, open(os.path.join(build, "timeline.json"), "w"), indent=0)
    nsubs = build_subs(words, timeline, os.path.join(build, "subs.ass"))

    # ---- audio: voice with de-click fades, sparse SFX, music only around intro/outro
    import soundfile as sf
    src, sr = sf.read(audio, dtype="float32")
    if src.ndim > 1:
        src = src.mean(1)
    assert sr == SR
    mix = np.zeros(int(T * SR) + SR, np.float32); voice = np.zeros_like(mix)
    fade = int(0.012 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
    for seg in timeline:
        if seg.get("src_in") is None:
            continue
        a0 = int(round(seg["src_in"] * SR)); n = int(round(seg["n"] / FPS * SR))
        piece = src[a0:a0 + n].copy()
        if len(piece) > 2 * fade:
            piece[:fade] *= ramp; piece[-fade:] *= ramp[::-1]
        o = int(round(seg["out_start"] * SR)); voice[o:o + len(piece)] += piece
    peak = np.percentile(np.abs(voice[voice != 0]), 99.9) if np.any(voice) else 1
    voice *= 0.5 / (peak + 1e-9); mix += voice
    title_t, main_t, end_t = title_f0 / FPS, main_f0 / FPS, end_f0 / FPS
    cues = [(title_t - 0.9, "riser", 0.16), (title_t, "impact", 0.30), (main_t - 0.25, "whoosh", 0.16), (end_t - 0.25, "whoosh", 0.16),
            (end_t + 0.4, "ding", 0.10)]
    for k in range(1, len(cold)):
        if abs(cold[k]["in"] - cold[k - 1]["out"]) > 1.0:
            cues.append((timeline[k]["out_start"] - 0.18, "swoosh", 0.10))
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, SFX.BANK[name]()); i0 = max(0, int(t * SR)); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    # music only where it is heard: intro (cold open + title + 3 s) and outro (end card)
    for t0, t1, drop, pts in [(0.0, main_t + 3.0, title_t, [(0, 0.05), (title_t - 0.6, 0.05), (title_t, 0.17), (main_t - 0.3, 0.15), (main_t + 2.5, 0.0), (main_t + 3.0, 0.0)]),
                              (end_t - 1.0, T, end_t - 1.0, [(end_t - 1.0, 0.0), (end_t + 0.6, 0.15), (T, 0.15)])]:
        bed = MUSIC.generate(t1 - t0, drop - t0)
        i0 = int(t0 * SR); bed = bed[:len(mix) - i0]
        tt = t0 + np.arange(len(bed)) / SR
        env = np.interp(tt, [p[0] for p in pts], [p[1] for p in pts]).astype(np.float32)
        bed = MUSIC.duck(bed, voice[i0:i0 + len(bed)], floor_db=-12.0) * env
        mix[i0:i0 + len(bed)] += bed
    mix = mix[:int(T * SR)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), SR)

    # ---- video
    ov_rgb, ov_a = overlay_layer(); oh = ov_rgb.shape[0]
    title_img, end_img = card("title"), card("end")
    tmp = os.path.join(build, "video_only.mp4")
    vf = f"ass={os.path.join(build, 'subs.ass')}"
    enc = ["-c:v", "libx264", "-preset", "medium" if FINAL else "veryfast", "-crf", "19" if FINAL else "26", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-vf", vf] + enc + [tmp], stdin=subprocess.PIPE)
    seq = None; zoom = 1.0; prev_out = None
    wm = None
    if not FINAL:
        wmi = Image.new("RGBA", (px(0.3), px(0.06)), (0, 0, 0, 0))
        ImageDraw.Draw(wmi).text((0, 0), "PREVIEW", font=F(FB, px(0.035)), fill=(200, 200, 200, 150))
        wa = np.asarray(wmi).astype(np.float32); wm = (wa[..., :3], wa[..., 3:] / 255.0)
    last = None
    for seg in timeline:
        if seg["kind"] == "title":
            for i in range(seg["n"]):
                a = min(1.0, i / 8, (seg["n"] - i) / 8)
                fr = (title_img.astype(np.float32) * a + (last.astype(np.float32) if last is not None else 0) * (1 - a)).astype(np.uint8)
                ff.stdin.write(fr.tobytes())
            continue
        if seg["kind"] == "cold":
            r = SeqReader(mezz, seg["f0"]); frames = (r.frame(seg["f0"] + i) for i in range(seg["n"]))
        else:
            if seq is None or seg["f0"] < seq.i:
                if seq:
                    seq.close()
                seq = SeqReader(mezz, seg["f0"])
            if prev_out is not None and seg["src_in"] - prev_out > JUMP_GAP:
                zoom = PUNCH if zoom == 1.0 else 1.0
            frames = (seq.frame(seg["f0"] + i) for i in range(seg["n"]))
        z = zoom if seg["kind"] == "main" else (1.0 + 0.04 * (len([x for x in timeline if x["kind"] == "cold" and x["start_frame"] < seg["start_frame"]]) % 2))
        for fr in frames:
            fr = np.array(grade(punch(fr, z)))  # uint8, writable; only the overlay bands go through float
            fr[:oh] = (fr[:oh].astype(np.float32) * (1 - ov_a) + ov_rgb * ov_a).astype(np.uint8)
            if wm is not None:
                hh, ww = wm[0].shape[:2]; y0, x0 = H - px(0.07), W - ww - px(0.03)
                reg = fr[y0:y0 + hh, x0:x0 + ww].astype(np.float32)
                fr[y0:y0 + hh, x0:x0 + ww] = (reg * (1 - wm[1]) + wm[0] * wm[1]).astype(np.uint8)
            last = fr; ff.stdin.write(fr.tobytes())
        if seg["kind"] == "cold":
            r.close()
        else:
            prev_out = seg["src_in"] + seg["n"] / FPS
    for i in range(total - end_f0):
        a = min(1.0, i / 10)
        ff.stdin.write((end_img.astype(np.float32) * a + last.astype(np.float32) * (1 - a)).astype(np.uint8).tobytes())
    if seq:
        seq.close()
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    print(f"wrote {out_path} {T:.1f}s ({T / 60:.1f} min) {W}x{H}; cold open {title_t:.1f}s, main {end_t - main_t:.1f}s, {nsubs} subtitle events")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:6])

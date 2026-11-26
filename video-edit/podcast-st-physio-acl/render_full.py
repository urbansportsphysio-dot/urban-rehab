"""The Healing Mic, ACL episode with Yamuna & Amirul (BM/English): podcast-style render (subtitles + logos only, no motion graphics).

usage: python render_full.py <mezz.mp4> <audio48k.wav> <aligned.json> <edl.json> <build_dir> <out.mp4> [--final] [--subs-only]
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
# --enhance-until=N: sharpen + lift contrast on mezzanine frames < N (a softer source clip, e.g. the first camera file)
ENH_UNTIL = next((int(a.split("=", 1)[1]) for a in sys.argv if a.startswith("--enhance-until=")), 0)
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
# word-sequence fixes for Whisper mishearings (this episode: BM/English, Yamuna & Amirul), applied to the word list
# BEFORE it is split into subtitle lines. Keys are lower-case words without .,?! (the last word's punctuation is kept).
PHRASE_FIX = [
    # (rules are tried in order at each word, so longer phrases that overlap shorter ones come first)
    ("ni semua dua masa yang paling", "Ni semua dua muscle yang paling penting."), ("blues memang zuzili", "Glutes memang usually,"),
    ("untuk mahasiskan", "untuk main~"),
    # names, titles, terms
    ("it's rampalgi", "good morning"), ("sports terapis", "sports therapist"), ("sport terapis", "sports therapist"),
    ("sport terapi", "sports therapist"), ("spots therapist", "sports therapist"), ("physio ss dulu", "physio assess dulu"),
    ("sel", "ACL"), ("scl", "ACL"), ("full-track", "full tear"), ("full test", "full tear"), ("miniskel", "meniscus"),
    ("kerja miniskel", "kena meniscus"), ("pemerintahan", "kecederaan"), ("passion", "patient"), ("regali", "recovery"),
    ("entry deroworkan sekarang", "anterior drawer test,"), ("mak rai", "MRI"), ("haimak rai", "MRI"), ("segeri", "surgery"),
    ("dia can lose lah kongkar", "dia loose lah, longgar"), ("conservation", "consultation"), ("ligament care", "ligament tear"),
    ("vestus", "vastus"), ("glues", "glutes"), ("blues", "glutes"), ("glutes medius", "gluteus medius"),
    ("glutes maximus", "gluteus maximus"), ("fast twist", "fast-twitch"), ("fast-witch", "fast-twitch"),
    ("slow twist", "slow-twitch"), ("faster muscle fiber", "fast-twitch muscle fiber"), ("mussel", "muscle"),
    ("cuff muscle", "calf muscle"), ("cordyceps", "quadriceps"), ("koncentrate", "concentrate"), ("konsentrate", "concentrate"),
    ("staff dengan lulus", "calf dengan glutes"), ("tidak ada dengan hamstring", "quads dengan hamstring"),
    ("sport of rehab", "sports rehab"), ("poster", "posture"), ("badminton hutch", "badan hunch"),
    ("pinggir tuan", "pinggang"), ("pinggan", "pinggang"), ("pinggak", "pinggang"), ("linemen", "line"),
    ("bagian", "bahagian"), ("kumpensasi", "compensate"), ("kompensi", "compensate"), ("dikompensi", "dia compensate"),
    ("injil", "injured"), ("tongkar", "tongkat"), ("kejur tak", "terkejut tak"), ("handle physicians", "handle patient macam tu"),
    ("paling busuk", "paling buruk"), ("mahasiskan", "main sukan"), ("menisukan", "main sukan"), ("main sungang", "main sukan"),
    ("buah sepak", "bola sepak"), ("bilah air", "bilik air"), ("bila air", "bilik air"), ("chain direction", "change direction"),
    ("after sendiri", "after surgery"), ("at face card", "upgrade"), ("bengkuk", "bengkok"), ("bengkau", "bengkok"),
    ("bengkul", "bengkok"), ("jogi", "jogging"), ("berat 15 tahun", "budak 15 tahun"), ("dia berumur cepat", "dia recover cepat"),
    ("tak kursi", "tak konsisten"), ("datang keluarga", "datang"), ("orang yang takut", "orang yang"),
    ("lari-raju", "lari laju"), ("space", "pace"), ("squad", "squat"), ("teradang", "kadang-kadang"), ("abang lagi", "lagi-lagi"),
    ("seorang systemic patient", "seorang patient"), ("tak corporate", "tak cooperate"), ("tak kopek", "tak cooperate"),
    ("boleh access", "boleh assess"), ("dia access bila", "dia exercise bila"), ("dia malang tak dapat", "dia malas nak buat"),
    ("kursi", "kerusi"), ("doda", "roda,"), ("terbading", "terbaring"), ("lututut", "lutut"), ("berada agiliti", "ada agility"),
    ("lagi dua masa", "lagi dua muscle"), ("dua masa yang", "dua muscle yang"), ("punya masa", "punya muscle"),
    ("masa-masa yang lain", "muscle-muscle yang lain"), ("tapi masa tak kuat", "tapi muscle tak kuat"),
    ("masa lain bekerja", "muscle lain bekerja"),
    ("kisah penat", "kisah pun"),
    ("hamstring cord", "hamstring, quads"), ("lima ni loose", "lima ni dulu"), ("unto", "untuk"), ("speed punya acl", "speed punya exercise"),
    ("do beg with him", "do exercise with him"), ("boleh full back", "boleh full bend"), ("ucap full band", "full bend"),
    ("strengthenkan masa", "strengthenkan muscle"), ("turun tangan tetangga", "turun tangga,"), ("menggigit", "menggigil"),
    ("bingkul", "bengkok"), ("masa ketua", "masa tua"), ("jangan tolong nasihat", "tolong nasihat"),
    ("sports doctors who don't advise people", "sports doctors don't advise."),
    ("legs must to recover", "legs need to recover"), ("so those are viewers so", "so for our viewers,"), ("sebagian", "bahagian"),
    ("seberikan", "berikan"), ("ke 3 lebih tahun", "ke 30 lebih tahun"), ("overstresh", "overstress"), ("dekat sila", "dekat sini"),
    ("pasional", "patient"), ("kepada balik ribes", "So,"),
    # Whisper heard "exercise" as SSI / SI / ASI / ACL in the exercise-prescription talk
    ("ssi", "exercise"), ("si", "exercise"), ("asi", "exercise"), ("follow acl tu", "follow exercise tu"),
    ("ambil acl tu", "ambil exercise tu"), ("buat acl tu", "buat exercise tu"), ("prescribe acl tu", "prescribe exercise tu"),
    ("tahu acl apa", "tahu exercise apa"), ("ada acl pun", "ada exercise pun"), ("cakap acl lebih", "cakap exercise lebih"),
    ("saya buat acl sini", "saya buat exercise sini"), ("adjust balik acl tu", "adjust balik exercise tu"),
    ("untuk buat acl", "untuk buat exercise"),
    ("urban sports and rehab center", "Urban Sports and Rehab Centre"), ("urban sports and rehab centre", "Urban Sports and Rehab Centre"),
    ("rehab", "rehab"), ("recovery", "recovery"), ("youtube", "YouTube"), ("tiktok", "TikTok"),
]
# line-level regex fixes (applied to each subtitle line, case-insensitive)
SUB_FIX = [(r"\bmri\b", "MRI"), (r"\bpcl\b", "PCL"), (r"\bmcl\b", "MCL"), (r"\blcl\b", "LCL"), (r"\bacl\b", "ACL"),
           (r"\bprp\b", "PRP"), (r"\bvmo\b", "VMO"), (r"\bmssd\b", "MSSD"), (r"\byamuna\b", "Yamuna"), (r"\bamirul\b", "Amirul"),
           (r"\bencik amirul\b", "Encik Amirul"), (r"\bsome some\b", "some")]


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


def _usm(im, sigma, amt):
    return cv2.addWeighted(im, 1 + amt, cv2.GaussianBlur(im, (0, 0), sigma), -amt, 0)


_ENH_LUT = np.clip((np.arange(256) - 8) * 255.0 / 237, 0, 255).astype(np.uint8)


def enhance(fr):
    """Light edge-preserving denoise, two-radius unsharp mask (detail + local contrast), black/white point stretch."""
    x = cv2.bilateralFilter(fr, 5, 18, 3)
    return cv2.LUT(_usm(_usm(x, 1.1, 1.0), 3.0, 0.35), _ENH_LUT)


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
                tail = re.search(r"[.,?!]+$", ow[i + len(f) - 1]["w"])
                if to.endswith("~"):  # "~" = drop the matched words' punctuation (sentence continues)
                    ow[i]["w"] = to[:-1]
                else:
                    ow[i]["w"] = to + (tail.group(0) if tail and not to.endswith((".", ",", "?", "!")) else "")
                ow[i]["e"] = ow[i + len(f) - 1]["e"]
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
    if "--subs-only" in sys.argv:  # quick check of the subtitle text before a full render
        print(f"{nsubs} subtitle events -> {os.path.join(build, 'subs.ass')}")
        return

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
            r = SeqReader(mezz, seg["f0"]); frames = ((seg["f0"] + i, r.frame(seg["f0"] + i)) for i in range(seg["n"]))
        else:
            if seq is None or seg["f0"] < seq.i:
                if seq:
                    seq.close()
                seq = SeqReader(mezz, seg["f0"])
            if prev_out is not None and seg["src_in"] - prev_out > JUMP_GAP:
                zoom = PUNCH if zoom == 1.0 else 1.0
            frames = ((seg["f0"] + i, seq.frame(seg["f0"] + i)) for i in range(seg["n"]))
        z = zoom if seg["kind"] == "main" else (1.0 + 0.04 * (len([x for x in timeline if x["kind"] == "cold" and x["start_frame"] < seg["start_frame"]]) % 2))
        for fi, fr in frames:
            if fi < ENH_UNTIL:
                fr = enhance(fr)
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

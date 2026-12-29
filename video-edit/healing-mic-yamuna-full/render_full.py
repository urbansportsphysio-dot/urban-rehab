"""The Healing Mic, full episode with Ms Yamuna (founder of Urban Sports & Rehab Centre): podcast-style render.
Same format as the Amirul full episode (healing-mic-amirul-full): subtitles + logos only, no motion graphics.

usage: python render_full.py <mezz_all.mp4> <voice48k.wav> <words.json> <edl.json> <heads.json> <assets_dir> <build_dir> <out.mp4>
                             [--final] [--clean]
  default = PREVIEW 540x960 (watermark), --final = 1080x1920
  --clean = same video without the logo badges, subtitles and watermark (for the face audit)
  assets_dir = HyperFrames assets of the short (sfx/*.wav, music/Lasting_Hope.mp3)

Timeline: cold open (teaser) -> title card -> cleaned conversation -> end card.
Layout (1080x1920 coords, safe zone x 108-929, y 230-1382, centre x 518):
- Healing Mic badge top-left at (119, 240), Urban badge under it; the badges fade out (6 frames) while any head comes
  within 60 px of their corner in the next/previous 0.7 s (per-head boxes from the head map, after the punch-in), so a
  close-up whose hair rises into that corner never has a logo on it
- subtitles: 2 lines max, centred on x 518, top at y 1190 (ending ~1340); when a head reaches lower than that in the
  event's shots (head map + punch-in), the subtitle moves down to sit 30 px under the head
- title and end cards: centred on x 518, all content above y 1382
"""
import json, os, re, subprocess, sys
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FINAL, CLEAN = "--final" in sys.argv, "--clean" in sys.argv
W, H = (1080, 1920) if FINAL else (540, 960)
FPS, SR = 30, 48000
TITLE, END = 4.0, 5.0
JUMP_GAP, PUNCH = 0.45, 1.08  # source gap that counts as a visible jump cut, punch-in factor
CLIP_STARTS = []              # start of every take on the joined timeline (offsets.json next to the mezzanine, read in main)
CX = 518                      # centre line (1080 coords)
SUB_TOP, SUB_MAX_TOP, LINE_H = 1190, 1440, 72
WHATSAPP = "017-800 8083"
EPISODE = ["DI SEBALIK SEORANG", "SPORTS THERAPIST"]  # client's title (19 Dec)
EPISODE_SUB = "Minat, Cabaran & Impian"
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FBOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
NAVY, MIC_BLUE, MIC_GREEN, WA_GREEN = (10, 28, 54), (16, 78, 140), (46, 139, 44), (37, 211, 102)
FILLERS = {"uh", "um", "umm", "uhm", "er", "erm", "ah", "eh", "hmm", "mm", "emm"}
WORD_FIX = {"i": "I", "i'm": "I'm", "acl": "ACL", "uitm": "UiTM", "tiktok": "TikTok", "youtube": "YouTube", "ok": "okay",
            "okey": "okay", "instagram": "Instagram", "tens": "TENS", "spot": "sport", "pasien": "pesakit", "pokas": "podcast",
            "commonweal": "Komanwel", "fizioterapist": "fisioterapis", "fisioterapist": "fisioterapis", "medialist": "medialis",
            "intermediate": "intermedius", "lateralist": "lateralis", "re-sports": "sports", "strok": "stroke", "sel": "ACL",
            "ismail": "Isnin"}
# word-sequence fixes for Whisper mishearings (lower-case, punctuation stripped), applied before line splitting
PHRASE_FIX = [("day acl", "ACL"), ("dia acl", "dia ACL"), ("jadi penyusup", "jadi pemain bola sepak"), ("kadang-kadang yang kelimpahan", "kadang-kadang"),
              ("joint morph", "joint mob"), ("manufacture release", "myofascial release"), ("small size", "sport massage"),
              ("sport size", "sport massage"), ("dalam musim", "dalam diam"), ("virus atau malaysia itu", "viral satu Malaysia"),
              ("dia yang agak berat", "dia angkat berat"), ("raffi fire", "rapid fire"), ("ori canai", "roti canai"),
              ("woke up morning", "Workout morning"), ("has a physiotherapist", "as a physiotherapist"), ("kota tinggi", "Kota Tinggi"),
              ("johor baru", "Johor Bahru"), ("untuk pekerja", "untuk bekerja"), ("punya masa", "punya muscle"), ("form file", "form five"),
              ("kita patience", "kita patient"), ("boleh rate", "boleh relate"), ("access patient", "assess patient"),
              ("cik amirul", "Encik Amirul"), ("treatment kebersemangat", "treatment"), ("sebab punya injury-injury", "sports punya injury-injury"),
              ("urban sport", "Urban Sports"), ("amirul rahmal", "Amirul Akmal"), ("so maksudnya", "So, maksudnya"), ("punya asi tu", "punya activity tu")]
# line-level regex fixes (case-insensitive)
SUB_FIX = [(r"\b(support|sports?) (therapist|terapis|therapy|terapi|terapin)\b", r"sports therapist"),
           (r"\bsports therapists\b", "sports therapist"), (r"\bUrban Sports Sports\b", "Urban Sports"),
           (r"\bsupport science\b", "sports science"), (r"\burban sports? (and|&) rehab cent(er|re)\b", "Urban Sports & Rehab Centre")]


def px(v):
    return int(round(v * W))


def S(v):  # 1080-based coordinate -> output pixels
    return int(round(v * W / 1080))


def F(p, s):
    return ImageFont.truetype(p, s)


def rgba(path, width):
    im = Image.open(os.path.join(HERE, "assets", path)).convert("RGBA")
    return im.resize((width, int(width * im.height / im.width)), Image.LANCZOS)


# ---------------------------------------------------------------- static layers
def overlay_layer():
    """Healing Mic badge (top-left, inside the safe zone) with the Urban badge under it. Returns (y0, rgb, alpha)."""
    y0, y1 = S(232), S(480)
    lay = Image.new("RGBA", (W, y1 - y0), (0, 0, 0, 0))
    mic = rgba("badge_mic.png", S(112)); urb = rgba("badge_urban.png", S(104))
    lay.alpha_composite(mic, (S(119), S(240) - y0))
    lay.alpha_composite(urb, (S(123), S(362) - y0))
    a = np.asarray(lay).astype(np.float32)
    return y0, a[..., :3], a[..., 3:] / 255.0


def card(kind):
    bg = Image.open(os.path.join(HERE, "assets", "logo_src.jpg")).convert("RGB").getpixel((40, 40))
    im = Image.new("RGB", (W, H), bg); d = ImageDraw.Draw(im)
    cx = S(CX)
    if kind == "title":
        mic = rgba("badge_mic.png", S(420)); im.paste(mic, (cx - mic.width // 2, S(240)), mic)
        d.text((cx, S(700)), "EPISOD", font=F(FBOLD, S(36)), fill=(110, 125, 140), anchor="mm")
        size = 76  # one size for both title lines, shrunk until the longer one fits the safe width (788 px)
        while max(F(FB, S(size)).getlength(x) for x in EPISODE) > S(788):
            size -= 2
        for k, line in enumerate(EPISODE):
            d.text((cx, S(772 + int(size * 1.08) * k)), line, font=F(FB, S(size)), fill=MIC_BLUE if k == 0 else NAVY, anchor="mm")
        d.text((cx, S(772 + int(size * 1.08) + 82)), EPISODE_SUB, font=F(FB, S(52)), fill=MIC_GREEN, anchor="mm")
        d.text((cx, S(1010)), "bersama Amirul (Sports Therapist)", font=F(FBOLD, S(36)), fill=(70, 90, 110), anchor="mm")
        d.text((cx, S(1054)), "& Puga (Fisioterapis)", font=F(FBOLD, S(36)), fill=(70, 90, 110), anchor="mm")
        d.text((cx, S(1112)), "dipersembahkan oleh", font=F(FBOLD, S(28)), fill=(120, 130, 145), anchor="mm")
        urb = rgba("badge_urban.png", S(170)); im.paste(urb, (cx - urb.width // 2, S(1134)), urb)
    else:
        mic = rgba("badge_mic.png", S(330)); im.paste(mic, (cx - mic.width // 2, S(250)), mic)
        d.text((cx, S(660)), "Terima kasih kerana menonton!", font=F(FB, S(56)), fill=NAVY, anchor="mm")
        urb = rgba("badge_urban.png", S(220)); im.paste(urb, (cx - urb.width // 2, S(712)), urb)
        d.text((cx, S(1000)), "Urban Sports & Rehab Centre", font=F(FB, S(50)), fill=MIC_BLUE, anchor="mm")
        pw, ph = S(640), S(100); y = S(1060)
        d.rounded_rectangle([cx - pw // 2, y, cx + pw // 2, y + ph], radius=ph // 2, fill=WA_GREEN)
        d.text((cx, y + ph // 2), "WhatsApp  " + WHATSAPP, font=F(FB, S(50)), fill="white", anchor="mm")
        d.text((cx, S(1225)), "Taman Mount Austin, Johor Bahru", font=F(FBOLD, S(36)), fill=(90, 105, 120), anchor="mm")
        d.text((cx, S(1280)), "Tempah sesi anda sekarang", font=F(FBOLD, S(36)), fill=(90, 105, 120), anchor="mm")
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


PY = 0.42  # punch-in anchor (fraction of height): heads move up, away from the subtitles


def punch(fr, z):
    if z <= 1.001:
        return fr
    cw, ch = int(W / z), int(H / z)
    x0, y0 = (W - cw) // 2, int(H * PY - ch * PY)
    return cv2.resize(fr[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LINEAR)


def punch_y(y, z):  # 1080x1920 y after the punch-in
    return 1920 * PY + (y - 1920 * PY) * z


# ---------------------------------------------------------------- subtitles
def ass_time(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


BADGE_ZONE = (119 - 60, 240 - 60, 231 + 60, 466 + 60)  # badges' box + 60 px (1080x1920)


def badge_clear(heads, t, z):
    """True when no head-mask cell (20 px grid, after the punch-in) touches the badge zone in source time t-0.7 .. t+0.7."""
    ts = heads["t"]; i0, i1 = np.searchsorted(ts, t - 0.7), np.searchsorted(ts, t + 0.7)
    bx0, by0, bx1, by1 = BADGE_ZONE
    for i in range(i0, min(i1 + 1, len(ts))):
        ys, xs = heads["cells"][i]
        if len(ys) == 0:
            continue
        X0, X1 = 540 + (xs * 20 - 540) * z, 540 + (xs * 20 + 20 - 540) * z
        Y0, Y1 = punch_y(ys * 20, z), punch_y(ys * 20 + 20, z)
        if np.any((X0 < bx1) & (X1 > bx0) & (Y0 < by1) & (Y1 > by0)):
            return False
    return True


def cells(hexm):
    if not hexm:
        return np.array([], int), np.array([], int)
    m = np.unpackbits(np.frombuffer(bytes.fromhex(hexm), np.uint8))[:96 * 54].reshape(96, 54).astype(bool)
    return np.nonzero(m)


def head_bottom(heads, t0, t1, z):
    """Lowest head pixel (1080x1920, after punch-in) in source time t0..t1 (head map has 3 samples/s)."""
    ts = heads["t"]; i0, i1 = np.searchsorted(ts, t0 - 0.2), np.searchsorted(ts, t1 + 0.2)
    ys = [heads["y1"][i] for i in range(i0, i1) if heads["y1"][i] > 0]
    return punch_y(max(ys), z) if ys else 0


def build_subs(words, timeline, heads, path):
    ow = []  # words on the output timeline
    for seg in timeline:
        if seg.get("src_in") is None:
            continue
        for w in words[seg["w0"]:seg["w1"] + 1]:
            if w["w"].lower().strip(".,?!") in FILLERS:
                continue
            t = min(max(seg["out_start"] + w["s"] - seg["src_in"], seg["out_start"]), seg["out_end"] - 0.05)
            txt = w["w"].strip(); key = txt.lower().strip(".,?!")
            if key in WORD_FIX:
                txt = txt.lower().replace(key, WORD_FIX[key])
            ow.append({"w": txt, "s": t, "e": min(seg["out_start"] + w["e"] - seg["src_in"], seg["out_end"]), "kind": seg["kind"], "src": w["s"],
                       "ss": w.get("ss", 0),
                       "z": seg["z"]})
    nz = lambda x: x.lower().strip(".,?!")
    i = 0
    while i < len(ow):
        for frm, to in PHRASE_FIX:
            f = frm.split()
            if [nz(x["w"]) for x in ow[i:i + len(f)]] == f:
                ow[i]["w"] = to + (ow[i + len(f) - 1]["w"][len(nz(ow[i + len(f) - 1]["w"])):] if nz(ow[i + len(f) - 1]["w"]) else "")
                ow[i]["e"] = ow[i + len(f) - 1]["e"]
                del ow[i + 1:i + len(f)]
                break
        i += 1
    for k in range(1, len(ow)):
        ow[k]["s"] = max(ow[k]["s"], ow[k - 1]["s"] + 0.01)
        ow[k]["e"] = max(ow[k]["e"], ow[k]["s"])
    events, cur = [], []
    for w in ow:
        if cur and (w["s"] - cur[-1]["e"] > 0.6 or (w["ss"] and len(" ".join(x["w"] for x in cur)) > 8) or w["kind"] != cur[-1]["kind"] or abs(w["src"] - cur[-1]["src"]) > 3.0
                    or len(" ".join(x["w"] for x in cur + [w])) > 42 or len(cur) >= 9):
            events.append(cur); cur = []
        cur.append(w)
        if w["w"].endswith((".", "?", "!")) and len(" ".join(x["w"] for x in cur)) > 14:
            events.append(cur); cur = []
    if cur:
        events.append(cur)
    lines, moved = [], 0
    for k, ev in enumerate(events):
        txt = " ".join(x["w"] for x in ev)
        for pat, rep in SUB_FIX:
            txt = re.sub(pat, rep, txt, flags=re.I)
        new_thought = (k == 0 or ev[0]["kind"] != events[k - 1][-1]["kind"] or ev[0]["s"] - events[k - 1][-1]["e"] > 0.5
                       or abs(ev[0]["src"] - events[k - 1][-1]["src"]) > 3.0)
        if new_thought:
            txt = txt[0].upper() + txt[1:]
        nl = 1
        if len(txt) > 22:  # balance into two lines
            ws = txt.split(); best = min(range(1, len(ws)), key=lambda j: abs(len(" ".join(ws[:j])) - len(" ".join(ws[j:]))))
            txt = " ".join(ws[:best]) + r"\N" + " ".join(ws[best:]); nl = 2
        end = ev[-1]["e"] + 0.35
        if k + 1 < len(events):
            end = min(end, events[k + 1][0]["s"] - 0.02)
        # placement: under the lowest head seen while this subtitle is on screen
        hb = max(head_bottom(heads, x["src"] - 0.1, x["src"] + 0.4, x["z"]) for x in ev)
        top = max(SUB_TOP, int(hb + 30))
        if top > SUB_TOP:
            moved += 1
        top = min(top, SUB_MAX_TOP)
        lines.append(f"Dialogue: 0,{ass_time(ev[0]['s'])},{ass_time(max(end, ev[-1]['e']))},Sub,,0,0,0,,{{\\pos({CX},{top})}}{txt}")
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
ScaledBorderAndShadow: yes
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Inter Display,60,&H00FFFFFF,&H000000FF,&H00000000,&H78000000,-1,0,0,0,100,100,0,0,1,6,2,8,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    open(path, "w").write(head + "\n".join(lines) + "\n")
    return len(lines), moved


# ---------------------------------------------------------------- audio helpers
def load_sfx(assets, name):
    import soundfile as sf
    x, sr = sf.read(os.path.join(assets, "sfx", name + ".wav"), dtype="float32")
    x = x.mean(1) if x.ndim > 1 else x
    if sr != SR:
        x = np.interp(np.arange(int(len(x) * SR / sr)) * sr / SR, np.arange(len(x)), x).astype(np.float32)
    return x / (np.abs(x).max() + 1e-9)


def load_music(assets):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(assets, "music", "Lasting_Hope.mp3"), "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    return x / (np.percentile(np.abs(x), 99.9) + 1e-9)


def duck(music, voice, floor_db=-12.0, attack=0.03, release=0.35):
    hop = int(0.01 * SR)
    v = np.zeros(len(music)); v[:len(voice)] = np.abs(voice[:len(music)])
    fr = v[: len(v) // hop * hop].reshape(-1, hop).max(axis=1)
    active = (fr > 0.05 * (np.max(fr) + 1e-9)).astype(float)
    env = np.zeros_like(active); a, r = np.exp(-0.01 / attack), np.exp(-0.01 / release); g = 0.0
    for i, x in enumerate(active):
        g = a * g + (1 - a) * x if x > g else r * g + (1 - r) * x
        env[i] = g
    gain = np.repeat(10 ** (floor_db * env / 20), hop)
    gain = np.pad(gain, (0, len(music) - len(gain)), constant_values=gain[-1] if len(gain) else 1)
    return music * gain


# ---------------------------------------------------------------- main
def main(mezz, audio, words_path, edl_path, heads_path, assets, build, out_path):
    import soundfile as sf
    os.makedirs(build, exist_ok=True)
    offp = os.path.join(os.path.dirname(os.path.abspath(mezz)), "offsets.json")
    CLIP_STARTS[:] = [v for v in json.load(open(offp)).values() if v > 0] if os.path.exists(offp) else []
    words = [w for w in json.load(open(words_path)) if w["s"] is not None]
    segs = json.load(open(edl_path))["segments"]
    hm = json.load(open(heads_path))
    heads = {"t": np.array([r[0] for r in hm]), "y1": [r[4] if len(r) > 1 else 0 for r in hm],
             "cells": [cells(r[6] if len(r) > 6 else "") for r in hm]}
    cold = [s for s in segs if s["kind"] == "cold"]; mainl = [s for s in segs if s["kind"] == "main"]

    # ---- output timeline (zoom decided here so subtitles can follow the punch-ins)
    timeline, f = [], 0
    zoom, prev_out = 1.0, None

    def add(seg, kind, z):
        nonlocal f
        n = max(1, round((seg["out"] - seg["in"]) * FPS))
        timeline.append({"kind": kind, "src_in": seg["in"], "f0": round(seg["in"] * FPS), "n": n, "w0": seg["w0"], "w1": seg["w1"],
                         "out_start": f / FPS, "out_end": (f + n) / FPS, "start_frame": f, "z": z}); f += n
    for k, s in enumerate(cold):
        add(s, "cold", 1.0 + 0.04 * (k % 2))
    title_f0 = f; f += int(TITLE * FPS)
    timeline.append({"kind": "title", "src_in": None, "start_frame": title_f0, "n": int(TITLE * FPS), "out_start": title_f0 / FPS})
    main_f0 = f; clip_change_ts = []
    for s in mainl:
        if prev_out is not None and s["in"] - prev_out > JUMP_GAP:
            zoom = PUNCH if zoom == 1.0 else 1.0
        if prev_out is not None and any(prev_out <= c < s["in"] + 0.01 for c in CLIP_STARTS):
            clip_change_ts.append(f / FPS)
        add(s, "main", zoom); prev_out = s["out"]
    end_f0 = f; total = f + int(END * FPS); T = total / FPS
    json.dump(timeline, open(os.path.join(build, "timeline.json"), "w"), indent=0)
    nsubs, moved = build_subs(words, timeline, heads, os.path.join(build, "subs.ass"))

    # ---- audio: voice with de-click fades, a few SFX on the structure, music only on intro/outro
    src, sr = sf.read(audio, dtype="float32")
    src = src.mean(1) if src.ndim > 1 else src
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
    cues = [(title_t - 0.55, "whoosh_a", 0.10), (title_t + 0.15, "ping", 0.05), (main_t - 0.2, "swipe", 0.06),
            (end_t - 0.45, "whoosh_a", 0.10), (end_t + 0.5, "ping", 0.05)]
    for t in clip_change_ts:
        cues.append((t - 0.15, "swipe", 0.05))
    for k in range(1, len(cold)):
        if abs(cold[k]["in"] - cold[k - 1]["out"]) > 1.0:
            cues.append((timeline[k]["out_start"] - 0.15, "swipe", 0.06))
    bank = {}
    for t, name, g in cues:
        s_ = bank.setdefault(name, load_sfx(assets, name)); i0 = max(0, int(t * SR)); mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g
    mus = load_music(assets)
    for t0, t1, pts, m0 in [(0.0, main_t + 3.0, [(0, 0.07), (title_t - 0.5, 0.07), (title_t, 0.20), (main_t - 0.3, 0.16), (main_t + 2.5, 0.0),
                                                 (main_t + 3.0, 0.0)], 0.0),
                            (end_t - 1.0, T, [(end_t - 1.0, 0.0), (end_t + 0.6, 0.20), (T - 0.8, 0.20), (T, 0.0)], len(mus) / SR - (T - end_t + 1.0) - 2.0)]:
        i0 = int(t0 * SR); nn = min(int((t1 - t0) * SR), len(mix) - i0)
        bed = mus[int(m0 * SR):int(m0 * SR) + nn]
        bed = np.pad(bed, (0, nn - len(bed)))
        tt = t0 + np.arange(nn) / SR
        env = np.interp(tt, [p[0] for p in pts], [p[1] for p in pts]).astype(np.float32)
        mix[i0:i0 + nn] += duck(bed, voice[i0:i0 + nn]) * env
    mix = mix[:int(T * SR)]
    mix_path = os.path.join(build, "mix.wav"); sf.write(mix_path, np.stack([mix, mix], 1), SR)

    # ---- video
    oy, ov_rgb, ov_a = overlay_layer(); oh = ov_rgb.shape[0]
    title_img, end_img = card("title"), card("end")
    tmp = os.path.join(build, "video_only.mp4")
    vf = "null" if CLEAN else f"ass={os.path.join(build, 'subs.ass')}"
    enc = ["-c:v", "libx264", "-preset", "medium" if FINAL else "veryfast", "-crf", "17" if FINAL else "26", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-vf", vf] + enc + [tmp], stdin=subprocess.PIPE)
    wm = None
    if not FINAL and not CLEAN:
        wmi = Image.new("RGBA", (S(300), S(60)), (0, 0, 0, 0))
        ImageDraw.Draw(wmi).text((0, 0), "PREVIEW", font=F(FB, S(38)), fill=(200, 200, 200, 150))
        wa = np.asarray(wmi).astype(np.float32); wm = (wa[..., :3], wa[..., 3:] / 255.0)
    seq, last = None, None
    # badge opacity per output frame: head check per frame, blocked stretches widened by 7 frames in OUTPUT time (so the
    # fade is finished before a cut to a shot where a head is in the corner), then eased 1/6 per frame
    clear = np.zeros(total, bool)
    for seg in timeline:
        if seg["kind"] in ("cold", "main"):
            for i in range(seg["n"]):
                clear[seg["start_frame"] + i] = badge_clear(heads, seg["src_in"] + i / FPS, seg["z"])
    blocked = ~clear
    for k in range(1, 8):
        blocked[:-k] |= ~clear[k:]; blocked[k:] |= ~clear[:-k]
    balpha, ba = np.zeros(total, np.float32), 0.0
    for f in range(total):
        ba = min(1.0, max(0.0, ba + max(-1 / 6, min(1 / 6, (0.0 if blocked[f] else 1.0) - ba)))); balpha[f] = ba
    np.save(os.path.join(build, "badge_alpha.npy"), balpha)
    for seg in timeline:
        if seg["kind"] == "title":
            for i in range(seg["n"]):
                a = min(1.0, i / 8, (seg["n"] - i) / 8)
                fr = (title_img.astype(np.float32) * a + (last.astype(np.float32) if last is not None else 0) * (1 - a)).astype(np.uint8)
                ff.stdin.write(fr.tobytes())
            continue
        if seq is None or seg["f0"] < seq.i or seg["f0"] - seq.i > 300:
            if seq:
                seq.close()
            seq = SeqReader(mezz, seg["f0"])
        for i in range(seg["n"]):
            fr = np.array(punch(seq.frame(seg["f0"] + i), seg["z"]))
            ba = balpha[seg["start_frame"] + i]
            if not CLEAN and ba > 0:
                aa = ov_a * ba
                fr[oy:oy + oh] = (fr[oy:oy + oh].astype(np.float32) * (1 - aa) + ov_rgb * aa).astype(np.uint8)
            if wm is not None:
                hh, ww = wm[0].shape[:2]; y0, x0 = S(1400), S(CX) - ww // 2 + S(40)
                reg = fr[y0:y0 + hh, x0:x0 + ww].astype(np.float32)
                fr[y0:y0 + hh, x0:x0 + ww] = (reg * (1 - wm[1]) + wm[0] * wm[1]).astype(np.uint8)
            last = fr; ff.stdin.write(fr.tobytes())
    for i in range(total - end_f0):
        a = min(1.0, i / 10)
        ff.stdin.write((end_img.astype(np.float32) * a + last.astype(np.float32) * (1 - a)).astype(np.uint8).tobytes())
    if seq:
        seq.close()
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", mix_path, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k" if FINAL else "128k", "-shortest", "-movflags", "+faststart", out_path], check=True)
    print(f"wrote {out_path} {T:.1f}s ({T / 60:.1f} min) {W}x{H}; cold open {title_t:.1f}s, main {end_t - main_t:.1f}s, "
          f"{nsubs} subtitle events ({moved} moved down under a head)")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    main(*a[:8])

"""Healing Mic shorts engine: TikTok / IG shorts from the full episode "Founder of Urban Sports & Rehab Centre" (Puan Yamuna
with Puganesheswary). Adapted from video-edit/healing-mic-amirul-shorts (format 1), with the layout turned upside down:
in this episode both heads sit low (head tops y 790-940), so the topic plate, chips and cards stack from the top of the
safe zone (y 338) and the captions sit just above the heads (bottom at y 770, or 30 px above the highest head).

Specs (pieces, hook, graphics beats, key words, music) live in specs.py. Pipeline per short:
  plan   cut the spec's pieces against the full episode's EDL (fillers, stutters and pauses over 0.4 s stay out), build
         the film timeline (hook first, jump cuts with alternating 1.00/1.08 punch-ins, zoom-blur flash on story cuts),
         word-by-word captions with the episode's transcript fixes, and place every graphic under the heads
  build  write a HyperFrames project with ONLY the graphics (transparent): Healing Mic badge (fades while a head is near
         it), progress bar, hook plate and chips, name tags, cards, stat / bar / vs cards, kinetic captions, end card.
         Render it with `hyperframes render --format png-sequence` (graphics only renders ~10x faster than with video)
  comp   composite footage (mezzanine of the full episode) + graphics PNGs + audio (voice, music bed, SFX) with Python;
         preview = 540x960 with a PREVIEW watermark, --final = 1080x1920 CRF 16. --audit runs the exact face audit:
         graphics alpha vs the MediaPipe head mask (hair + face) of the clean frame, every 3rd frame

Layout (1080x1920; TikTok safe zone x 108-929, y 230-1382, centre x 518): graphics band from y 870 or 36 px under the
lowest head while the graphic is on screen; captions from y 1176 or under the head / the graphic; all of it above y 1362
(progress bar at 1372). Badge top-left at (119, 240).

usage:
  python shorts.py plan  <id|all>
  python shorts.py build <id> <hf_project_dir>
  python shorts.py comp  <id> <hf_project_dir> <png_dir> <out.mp4> [--final] [--audit]
"""
import json, os, re, shutil, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "healing-mic-yamuna-full"))
import render_full as RF          # transcript fixes, head-mask cells, SFX loader, ducking  # noqa: E402
from specs import SHORTS          # noqa: E402

S = os.environ.get("S", "/tmp/claude-0/s/957686053644/scratchpad")
WORK = os.path.join(S, "full17")            # mezz_all.mp4, voice48k_v2.wav, words_fixed.json, edl.json, heads.json
VOICE = "voice48k_v2.wav"                   # the dereverbed voice of the final episode
SFXDIR = os.path.join(S, "hf", "acl-rawatan", "assets")    # premium SFX bank: sfx/<name>.wav
ASSETS = os.path.join(S, "hf", "v13", "assets")
MUSIC = os.path.join(S, "yshorts", "music")
FPS, SR, W, H = 30, 48000, 1080, 1920
CX, LX, RX = 518, 124, 912
CW = RX - LX
PLATE_TOP, GY0, CAP_BOT, CAP_MIN_TOP, PBAR_Y = 338, 338, 770, 420, 230
HEAD_GAP, CAP_GAP = 36, 30                  # graphics stay 36 px above the highest head, captions 30 px
PY = 0.42                                   # punch-in anchor (fraction of height), same as the full episode
JUMP_GAP, PUNCH = 0.45, 1.08
END = 3.8
NAVY, BLUE, GREEN, YEL, RED, WH = "#0A1C36", "#104E8C", "#2E8B2C", "#FFD23F", "#D93030", "#FFFFFF"
COL = {"red": RED, "grn": GREEN, "yel": YEL, "blu": BLUE, "nav": "rgba(10,28,54,0.92)"}
FG = {"yel": NAVY}
# "simple & elegant" style (31 Dec): white cards, navy text, one accent per graphic as a thin side stripe, gold for keywords
INK, PAPER, MUTE, GOLD = "#0B1F3A", "rgba(252,250,246,0.97)", "#5B6B7C", "#FFD25E"
ACC = {"red": "#D64545", "grn": "#2E8B2C", "yel": "#D9A520", "blu": "#1F5FA8", "nav": "#0B1F3A"}
BADGE = (119, 246, 78)                      # x, y, size
EXTRA_FIX = {"Kerjaya": "kerjaya"}
EXTRA_PHRASE = [("i should grab it grab it", "I should grab it. Grab it"), ("in this the sports therapist", "in sports therapist")]
# single words fixed by their source start time; None drops the word (none needed yet)
SRC_FIX = {909.43: None, 1065.42: None, 1778.317: "ha,", 1779.177: "ha,", 1788.237: "Ha,"}   # Whisper heard the "ha" as "air"
# piece edges set by hand where Whisper's word times are off: spec time -> source time
A_FIX = {}
B_FIX = {}
# the hook ends on a full sentence, cut on the real breath after it (source time; Whisper's word ends run ~0.2-0.3 s early
# on this voice, which clipped the last word), then holds the last frame HOLD frames before the whoosh into the story
HOOK_END = {"01_singapura": 236.93, "02_housecall": 332.60, "03_nama": 533.12, "04_atoz": 618.58, "05_suami": 698.69,
            "06_why": 909.70, "07_juggle": 1065.52, "08_sesi": 1292.83, "09_google": 1353.66, "10_student": 1681.82,
            "11_gerak": 1905.50, "12_complain": 2138.48, "13_amirul": 2383.12, "14_feeldown": 3068.90, "15_tidur": 2651.78}
HOLD = 12
COVER_F = 9                                 # thumbnail frames at the very start of the final (0.3 s)
# EDL main segments patched for the shorts: in -> (new in, new out)
SEG_FIX = {}


def r3(x):
    return round(float(x), 3)


# ====================================================================================================== data
def load():
    words = [w for w in json.load(open(os.path.join(WORK, "words_fixed.json"))) if w["s"] is not None]
    segs = [s for s in json.load(open(os.path.join(WORK, "edl.json")))["segments"] if s["kind"] == "main"]
    for s in segs:
        if s["in"] in SEG_FIX:
            s["in"], s["out"] = SEG_FIX[s["in"]]
    hm = [r for r in json.load(open(os.path.join(WORK, "heads.json")))]
    y1 = np.array([r[4] if len(r) > 4 and r[4] else 0 for r in hm], float)
    nb = np.maximum(np.r_[y1[:1], y1[:-1]], np.r_[y1[1:], y1[-1:]])
    y1 = np.where(y1 > nb + 150, nb, y1)   # drop 1-sample jumps of 150+ px (a hand read as skin), keep real head-down moments
    y0 = np.array([r[2] if len(r) > 4 and r[2] else 9999 for r in hm], float)
    heads = {"t": np.array([r[0] for r in hm]), "y1": y1, "y0": y0,
             "cells": [RF.cells(r[6] if len(r) > 6 else "") for r in hm]}
    return words, segs, heads


_ENV = None


def env_db():
    """Voice level in dBFS on a 10 ms grid (joined timeline), used to put cut edges on real silence."""
    global _ENV
    if _ENV is None:
        import soundfile as sf
        x, sr = sf.read(os.path.join(WORK, VOICE), dtype="float32")
        x = x.mean(1) if x.ndim > 1 else x
        h = sr // 100; n = len(x) // h
        _ENV = 10 * np.log10((x[:n * h].reshape(n, h) ** 2).mean(1) + 1e-12)
    return _ENV


QUIET = -42.0                       # dBFS: silence
DIP = -35.0                         # dBFS: a gap between two words


def edge_end(t):
    """Put a piece end on silence: keep it if already quiet, else the first silence in the next 0.15 s,
    else the deepest gap within -0.12/+0.15 s."""
    E = env_db(); i = int(round(t * 100))
    if E[i - 1:i + 2].max() < QUIET:
        return t
    for j in range(i, i + 15):
        if E[j:j + 3].max() < QUIET:
            return j / 100 + 0.02
    j = i - 12 + int(np.argmin(E[i - 12:i + 15]))
    return j / 100 + 0.01 if E[j] < DIP else t


def edge_start(t):
    """Put a piece start on silence: keep it if already quiet, else the last silence in the 0.15 s before,
    else the deepest gap within -0.15/+0.12 s."""
    E = env_db(); i = int(round(t * 100))
    if E[i - 1:i + 2].max() < QUIET:
        return t
    for j in range(i, i - 15, -1):
        if E[j - 3:j].max() < QUIET:
            return j / 100 - 0.02
    j = i - 15 + int(np.argmin(E[i - 15:i + 12]))
    return j / 100 if E[j] < DIP else t


def word_at(words, t):
    i = min(range(len(words)), key=lambda k: abs(words[k]["s"] - t))
    assert abs(words[i]["s"] - t) < 0.03, (t, words[i])
    return i


# ====================================================================================================== plan
def plan(spec, words, segs, heads):
    groups = [("hook", r) for r in spec["hook"]] + [("story", r) for r in spec["story"]]
    pieces, f, zoom, prev = [], 0, 1.0, None
    gid = -1
    for kind, (a, b, *flag) in groups:
        if not (flag and flag[0] == "join"):
            gid += 1
        gi = gid
        ia, ib = word_at(words, a), word_at(words, b)
        A = words[ia]["s"] - 0.05
        if ia > 0 and words[ia - 1]["e"] < words[ia]["s"]:
            A = max(A, words[ia - 1]["e"] + 0.01)
        B = words[ib]["e"] + 0.10
        if ib + 1 < len(words):
            B = max(min(B, words[ib + 1]["s"] - 0.02), words[ib]["e"] - 0.02)
        A, B = A_FIX.get(a, A), B_FIX.get(b, B)
        subs = [(max(A, s["in"]), min(B, s["out"])) for s in segs if min(B, s["out"]) - max(A, s["in"]) >= 0.12]
        assert subs, (spec["id"], a, b)
        # Whisper's word edges are often 0.1-0.2 s early or late: move every edge onto the real silence next to it
        ref = []
        for k, (x0, x1) in enumerate(subs):
            if not (k == 0 and a in A_FIX):
                x0 = edge_start(x0)
            if not (k == len(subs) - 1 and b in B_FIX):
                x1 = edge_end(x1)
            if ref and x0 < ref[-1][1]:
                x0 = ref[-1][1]
            for q in pieces:                        # never play the same source twice (edges of two groups that touch)
                qs, qe = q["src"], q["src"] + q["n"] / FPS
                if qs <= x0 < qe:
                    x0 = qe
                if x0 < qs < x1:
                    x1 = qs
            if x1 - x0 >= 0.1:
                ref.append((x0, x1))
        subs = ref
        last_hook = kind == "hook" and (a, b) == tuple(spec["hook"][-1][:2]) and spec["id"] in HOOK_END
        if last_hook:
            subs[-1] = (subs[-1][0], HOOK_END[spec["id"]])
        for k, (x0, x1) in enumerate(subs):
            cut = "start" if prev is None else ("hook2story" if kind == "story" and pieces[-1]["kind"] == "hook" and k == 0
                                                else "story" if k == 0 and pieces[-1]["group"] != gi
                                                else "jump" if x0 - prev > JUMP_GAP else "cont")
            if cut == "hook2story":                 # freeze the last hook frame: the sentence lands before the cut
                hp = pieces[-1]; hp["hold"] = HOLD; f += HOLD; hp["t1"] = r3(f / FPS)
            if cut in ("jump", "story", "hook2story"):
                zoom = PUNCH if zoom == 1.0 else 1.0
            n = max(1, round((x1 - x0) * FPS))
            pieces.append(dict(kind=kind, group=gi, src=r3(x0), n=n, f0=f, t0=r3(f / FPS), t1=r3((f + n) / FPS), z=zoom, cut=cut,
                               flash=cut in ("story", "hook2story")))
            f += n; prev = x1
    body = f / FPS
    total = r3(body + END)

    def film(src):
        for p in pieces:
            if p["src"] - 0.08 <= src < p["src"] + p["n"] / FPS + 0.02:
                return r3(p["t0"] + max(0.0, src - p["src"]))
        k = min(range(len(pieces)), key=lambda k: min(abs(src - pieces[k]["src"]), abs(src - pieces[k]["src"] - pieces[k]["n"] / FPS)))
        p = pieces[k]; e = p["src"] + p["n"] / FPS
        if p["src"] - 0.3 <= src <= e + 0.3:        # just outside a piece after the edges moved onto silence
            return r3(p["t0"] if src < p["src"] else p["t1"] - 0.02)
        raise ValueError(f"{spec['id']}: source time {src} is not in the cut")

    # ---- caption words (film times), with the full episode's transcript fixes
    ow = []
    span = [(p["src"], p["src"] + p["n"] / FPS) for p in pieces]
    ovl = lambda w, k: max(0.0, min(w["e"], span[k][1]) - max(w["s"], span[k][0]))
    lo, hi = min(a for a, _ in span) - 1, max(b for _, b in span) + 1
    near = []
    for w in words:
        if lo < w["s"] < hi:
            fx = next((v for k, v in SRC_FIX.items() if abs(k - w["s"]) < 0.01), w["w"])
            if fx is None:
                continue
            w = dict(w, src0=w["s"])
            if isinstance(fx, tuple):
                fx, w["s"], w["e"] = fx
            near.append(dict(w, w=fx) if fx != w["w"] else w)
    for pi, p in enumerate(pieces):
        x0, x1 = span[pi]
        for w in near:
            ov = ovl(w, pi)
            if ov <= 0:
                continue
            mine = [k for k in range(len(pieces)) if pieces[k]["group"] == p["group"]]
            best = max(mine, key=lambda k: ovl(w, k))
            tot = sum(ovl(w, k) for k in mine)       # a word the EDL split over two pieces counts as a whole
            if best == pi and tot > 0.06 and tot >= 0.5 * min(w["e"] - w["s"], 0.5) and \
                    w["w"].lower().strip(".,?!") not in RF.FILLERS and not any(o["src"] == w["src0"] for o in ow):
                txt = w["w"].strip(); key = txt.lower().strip(".,?!")
                if key in RF.WORD_FIX and w["w"] == next(x["w"] for x in words if x["s"] == w["src0"]):
                    txt = txt.lower().replace(key, RF.WORD_FIX[key])
                txt = re.sub(r"\.{2,}", ".", EXTRA_FIX.get(txt, txt))     # Whisper's "..." trails read as a typo on screen
                ow.append(dict(w=txt, s=r3(p["t0"] + max(0.0, w["s"] - x0)), e=r3(p["t0"] + min(x1, w["e"]) - x0), g=p["group"],
                               src=w["src0"], ss=w.get("ss", 0)))
    nz = lambda x: x.lower().strip(".,?!")
    for table in (RF.PHRASE_FIX, EXTRA_PHRASE):
        i = 0
        while i < len(ow):
            for frm, to in table:
                fw = frm.split()
                if [nz(x["w"]) for x in ow[i:i + len(fw)]] == fw and len({x["g"] for x in ow[i:i + len(fw)]}) == 1:
                    tail = ow[i + len(fw) - 1]["w"]; punct = tail[len(nz(tail)):] if tail.lower().startswith(nz(tail)) else ""
                    ow[i]["w"] = re.sub(r"\.{2,}", ".", to + punct); ow[i]["e"] = ow[i + len(fw) - 1]["e"]
                    del ow[i + 1:i + len(fw)]
                    break
            i += 1
    PROPER = {"Amirul", "Akmal", "Puga", "Encik", "Yamuna", "Puan", "Ms", "Puganesheswary", "Singapore", "Facebook", "Google",
              "ChatGPT", "SPM", "STPM", "KL", "JB", "God", "CEOs", "CEO", "Arif", "Afifah", "Roshini", "Sports", "Rehab", "Centre", "UiTM", "Perlis", "TikTok", "Instagram", "YouTube", "Urban", "Malaysia", "Johor",
              "Bahru", "Kota", "Tinggi", "Isnin", "Jumaat", "Komanwel", "I", "I'm", "Okay", "Okay,", "Alright", "Amir"}
    for k, w in enumerate(ow):          # Whisper capitalises its segment starts mid-sentence: lower-case them, comma before
        if k and w["g"] == ow[k - 1]["g"] and w["w"][:1].isupper() and not ow[k - 1]["w"].endswith((".", "?", "!")):
            core = w["w"].rstrip(".,?!")
            if core not in PROPER and core.rstrip("s") not in PROPER and not core.isupper():
                w["w"] = w["w"][0].lower() + w["w"][1:]
                if not ow[k - 1]["w"].endswith((",", ":")) and w["s"] - ow[k - 1]["e"] > 0.3:
                    ow[k - 1]["w"] += ","
    for k, w in enumerate(ow):          # capitals: start of each group and after a sentence end
        if k == 0 or w["g"] != ow[k - 1]["g"] or ow[k - 1]["w"].endswith((".", "?", "!")):
            w["w"] = w["w"][0].upper() + w["w"][1:]
        if k + 1 < len(ow) and ow[k + 1]["g"] != w["g"] and not w["w"].endswith((".", "?", "!")):
            w["w"] = w["w"].rstrip(",") + "."
    if ow and not ow[-1]["w"].endswith((".", "?", "!")):
        ow[-1]["w"] = ow[-1]["w"].rstrip(",") + "."

    # ---- caption chunks
    chunks, cur = [], []
    for w in ow:
        if cur and (w["g"] != cur[-1]["g"] or w["s"] - cur[-1]["e"] > 0.5 or len(" ".join(x["w"] for x in cur + [w])) > 24
                    or len(cur) >= 5):
            chunks.append(cur); cur = []
        cur.append(w)
        if w["w"].endswith((".", "?", "!")) or (w["w"].endswith(",") and len(" ".join(x["w"] for x in cur)) > 12):
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
    k = 0
    while k < len(chunks):              # no lonely single short words: join to the previous chunk of the same group
        c = chunks[k]
        if len(c) == 1 and len(c[0]["w"]) < 7 and k > 0 and chunks[k - 1][-1]["g"] == c[0]["g"] and \
                len(" ".join(x["w"] for x in chunks[k - 1] + c)) <= 34 and not chunks[k - 1][-1]["w"].endswith((".", "?", "!")):
            chunks[k - 1] += c; del chunks[k]; continue
        k += 1

    # ---- head bottom (1080x1920, after the punch-in) over a film interval
    def hb(t0, t1):
        y = 0
        for p in pieces:
            a, b = max(t0, p["t0"]), min(t1, p["t1"])
            if b <= a:
                continue
            s0, s1 = p["src"] + a - p["t0"], p["src"] + b - p["t0"]
            i0, i1 = np.searchsorted(heads["t"], s0 - 0.25), np.searchsorted(heads["t"], s1 + 0.25)
            ys = heads["y1"][i0:i1]
            if len(ys) and ys.max() > 0:
                z = p["z"] + 0.02
                if p["flash"] and a < p["t0"] + 8 / FPS:      # the zoom-blur flash starts 12% further in
                    z = max(z, p["z"] * 1.12)
                y = max(y, 1920 * PY + (ys.max() - 1920 * PY) * z)
        return y

    # ---- head top (1080x1920, after the punch-in and the flash zoom) over a film interval: the highest head
    def ht(t0, t1):
        y = 9999.0
        for p in pieces:
            a, b = max(t0, p["t0"]), min(t1, p["t1"])
            if b <= a:
                continue
            s0, s1 = p["src"] + a - p["t0"], p["src"] + b - p["t0"]
            i0, i1 = np.searchsorted(heads["t"], s0 - 0.35), np.searchsorted(heads["t"], s1 + 0.35)
            ys = heads["y0"][i0:i1]
            if len(ys) and ys.min() < 9999:
                zs = [p["z"], p["z"] + 0.02] + ([p["z"] * 1.12] if p["flash"] and a < p["t0"] + 8 / FPS else [])
                y = min(y, min(1920 * PY + (ys.min() - 1920 * PY) * z for z in zs))
        return y

    # ---- beats: film times, band order, ends
    beats = []
    for b in spec["beats"]:
        b = dict(b); b["t"] = film(b["at"])
        if "until" in b:
            b["t_end"] = film(b["until"])
        if b["type"] == "card":
            b["rows"] = [dict(icon=i, color=c, text=t, t=film(a)) for i, c, t, a in b["rows"]]
        if b["type"] == "vs":
            b["t2"] = film(b["at2"]) if "at2" in b else b["t"]
            if "win" in b:
                b["tw"] = film(b["win"][1])
        beats.append(b)
    hook_end = pieces[[p["kind"] for p in pieces].index("story")]["t0"] if spec["hook"] else 0.0
    plate_end = body if spec.get("plate_persist") else (hook_end if spec["hook"] else 2.6)
    band = sorted([b for b in beats if b.get("band") not in ("hook", "hook2")], key=lambda b: b["t"])
    if spec["hook"]:
        for b in band:                  # the hook plate and chips fade out on the cut: let them clear first
            if b["t"] < hook_end + 0.32:
                b["t"] = r3(hook_end + 0.32)
    for k, b in enumerate(band):
        nxt = band[k + 1]["t"] - 0.08 if k + 1 < len(band) else body - 0.05
        dflt = min(b["t"] + 2.6, nxt) if b["type"] == "name" else nxt
        b["t_end"] = min(b.get("t_end", dflt), nxt)
        b["t0"] = b["t"] - 0.12 if b["type"] != "card" else b["t"] - 0.1
        if b["type"] == "vs":
            b["t0"] = b["t"] - 0.12
    for b in beats:
        if b.get("band") in ("hook", "hook2"):
            b["t0"], b["t_end"] = b["t"] - 0.08, hook_end - 0.1
    est = {"chip": 72, "name": 112, "stat": 196, "bar": 176, "vs": 132}

    def height(b):
        if b["type"] == "card":
            return 84 + 52 * (len(b["rows"]) if len(b["rows"]) < 4 else (len(b["rows"]) + 1) // 2)
        return est[b["type"]]

    plate_h = 56
    plate_top = PLATE_TOP
    hook_top = PLATE_TOP if spec["hook"] else None
    warn = []
    for b in beats:
        if b.get("band") == "hook":
            b["top"] = PLATE_TOP + plate_h + 14
        elif b.get("band") == "hook2":
            b["top"] = PLATE_TOP + plate_h + 14 + 72 + 12
        else:
            b["top"] = GY0
        b["h"] = height(b)
        lim = ht(b["t0"], b["t_end"] + 0.22) - HEAD_GAP
        if b["top"] + b["h"] > lim:
            warn.append(f"beat {b['type']} {b.get('text', b.get('label', ''))!r} at {b['t']:.1f}s bottom {b['top'] + b['h']} > head limit {int(lim)}")

    # ---- caption placement: bottom-anchored just above the heads, under any visible graphic; shrinks (52 -> 42 px) to fit
    from PIL import ImageFont
    fonts = {fs: ImageFont.truetype(os.path.join(ASSETS, "fonts", "InterDisplay-Black.otf"), fs) for fs in (52, 48, 44, 42)}
    caps = []
    for j, c in enumerate(chunks):
        a = c[0]["s"]; nxt = chunks[j + 1][0]["s"] if j + 1 < len(chunks) else body
        e = min(nxt, max(a + 0.45 + 0.2 * len(c), c[-1]["e"] + 0.6))
        if j + 1 < len(chunks) and nxt - e < 0.25:
            e = nxt
        floor = CAP_MIN_TOP
        if a < plate_end + 0.25:
            floor = max(floor, PLATE_TOP + plate_h + 16)
        for b in beats:
            if b["t0"] < e and b["t_end"] + 0.24 > a:
                floor = max(floor, b["top"] + b["h"] + 16)
        bot = min(CAP_BOT, ht(a - 0.05, e + 0.05) - CAP_GAP)
        for fs in (52, 48, 44, 42):
            font = fonts[fs]; pad = int(28 * fs / 52)
            wsum = sum(font.getlength(x["w"]) + (pad if spec["emph"].get(nz(x["w"]) + x["w"][len(nz(x["w"])):], None) or
                                                 spec["emph"].get(x["w"].lower()) else 0) for x in c) + font.getlength(" ") * (len(c) - 1)
            lines = 1 if wsum <= CW - 10 else 2
            lh = int(round(66 * fs / 52))
            top = bot - lines * lh
            if top >= floor:
                break
        caps.append(dict(words=[dict(w=x["w"], s=x["s"]) for x in c], a=r3(a), e=r3(e), top=int(top), lines=lines, fs=fs, lh=lh))
        if top < floor:
            warn.append(f"caption {' '.join(x['w'] for x in c)!r} at {a:.1f}s top {int(top)} < floor {floor} (bottom {int(bot)})")

    # ---- badge opacity: hidden while a head-mask cell (after the punch-in) is within 50 px of it
    nf = int(round(total * FPS)); clear = np.ones(nf, bool)
    bx, by, bs = BADGE; zone = (bx - 50, by - 50, bx + bs + 50, by + bs + 50)
    for p in pieces:
        for i in range(p["n"]):
            t = p["src"] + i / FPS; z = p["z"] + 0.02 * i / p["n"]
            k0, k1 = np.searchsorted(heads["t"], t - 0.4), np.searchsorted(heads["t"], t + 0.4)
            for k in range(k0, min(k1 + 1, len(heads["t"]))):
                ys, xs = heads["cells"][k]
                if len(ys) == 0:
                    continue
                X0, X1 = 540 + (xs * 20 - 540) * z, 540 + (xs * 20 + 20 - 540) * z
                Y0, Y1 = 1920 * PY + (ys * 20 - 1920 * PY) * z, 1920 * PY + (ys * 20 + 20 - 1920 * PY) * z
                if np.any((X0 < zone[2]) & (X1 > zone[0]) & (Y0 < zone[3]) & (Y1 > zone[1])):
                    clear[p["f0"] + i] = False; break
    clear[int(body * FPS):] = False
    blocked = ~clear
    for k in range(1, 8):
        blocked[:-k] |= ~clear[k:]; blocked[k:] |= ~clear[:-k]
    badge = []                          # (t, target opacity) change points
    state = None
    for i in range(nf):
        v = 0 if blocked[i] else 1
        if v != state:
            badge.append((r3(i / FPS), v)); state = v

    return dict(id=spec["id"], spec=spec, pieces=pieces, body=r3(body), total=total, caps=caps, beats=beats,
                hook_end=r3(hook_end), plate_top=int(plate_top), plate_end=r3(plate_end), badge=badge, warn=warn,
                badge_visible=float(clear[:int(body * FPS)].mean()))


# ====================================================================================================== HTML
ICONS = {
    "tick": '<path d="M8 32 L24 48 L52 12" fill="none" stroke="{c}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>',
    "cross": '<path d="M14 14 L46 46 M46 14 L14 46" fill="none" stroke="{c}" stroke-width="11" stroke-linecap="round"/>',
    "heart": '<path d="M30 54s-22-13.7-22-29.8C8 15 14.4 9 21.8 9c3.9 0 6.8 2 8.2 4.6C31.4 11 34.3 9 38.2 9 45.6 9 52 15 52 24.2 52 40.3 30 54 30 54z" fill="{c}"/>',
    "arrow": '<path d="M6 30 H46 M32 14 L50 30 L32 46" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
    "down": '<path d="M30 6 V46 M14 32 L30 50 L46 32" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>',
    "up": '<path d="M6 48 L22 30 L32 38 L52 14 M38 14 H52 V28" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
    "q": '<path d="M20 20 C20 8 40 8 40 20 C40 30 30 30 30 40" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round"/><circle cx="30" cy="52" r="5" fill="{c}"/>',
    "warn": '<path d="M30 6 L56 52 H4 Z" fill="none" stroke="{c}" stroke-width="7" stroke-linejoin="round"/><path d="M30 22 V36" stroke="{c}" stroke-width="7" stroke-linecap="round"/><circle cx="30" cy="45" r="4" fill="{c}"/>',
    "bolt": '<path d="M34 4 L12 34 H28 L24 56 L48 24 H32 Z" fill="{c}"/>',
    "clock": '<circle cx="30" cy="30" r="22" fill="none" stroke="{c}" stroke-width="7"/><path d="M30 17 V31 L40 37" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>',
    "ball": '<circle cx="30" cy="30" r="23" fill="none" stroke="{c}" stroke-width="6"/><path d="M30 19 L40 26 L36 38 H24 L20 26 Z" fill="{c}"/><path d="M30 19 V8 M40 26 L51 22 M36 38 L42 48 M24 38 L18 48 M20 26 L9 22" stroke="{c}" stroke-width="4"/>',
    "run": '<circle cx="36" cy="9" r="6" fill="{c}"/><path d="M33 18 L24 34 L36 40 L32 56 M24 34 L14 52 M30 22 L44 30 L52 26 M30 22 L18 24 L12 32" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
    "grad": '<path d="M4 22 L30 10 L56 22 L30 34 Z" fill="{c}"/><path d="M14 28 V40 C14 46 46 46 46 40 V28" fill="none" stroke="{c}" stroke-width="6"/><path d="M52 24 V40" stroke="{c}" stroke-width="4" stroke-linecap="round"/>',
    "hand": '<path d="M18 30 V14 a4 4 0 0 1 8 0 V28 V10 a4 4 0 0 1 8 0 V28 V13 a4 4 0 0 1 8 0 V32 V22 a4 4 0 0 1 8 0 V38 C50 50 42 56 32 56 C24 56 18 52 14 44 L8 34 a4 4 0 0 1 7-4 Z" fill="{c}"/>',
    "stop": '<path d="M20 4 H40 L56 20 V40 L40 56 H20 L4 40 V20 Z" fill="{c}"/><path d="M20 30 H40" stroke="#D93030" stroke-width="7" stroke-linecap="round"/>',
    "shield": '<path d="M30 4 L52 12 V30 C52 44 42 52 30 56 C18 52 8 44 8 30 V12 Z" fill="{c}"/><path d="M20 30 L27 37 L41 22" fill="none" stroke="#2E8B2C" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>',
    "star": '<path d="M30 4 L37 22 L56 22 L41 34 L47 53 L30 42 L13 53 L19 34 L4 22 L23 22 Z" fill="{c}"/>',
    "whistle": '<circle cx="24" cy="36" r="16" fill="none" stroke="{c}" stroke-width="7"/><path d="M30 22 H54 V32 H38" fill="none" stroke="{c}" stroke-width="7" stroke-linejoin="round"/><circle cx="24" cy="36" r="5" fill="{c}"/>',
    "shuttle": '<path d="M20 44 L8 10 M30 42 V6 M40 44 L52 10 M14 26 H46" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/><path d="M16 42 H44 L40 52 C36 58 24 58 20 52 Z" fill="{c}"/>',
    "cane": '<circle cx="24" cy="8" r="5.5" fill="{c}"/><path d="M24 17 L22 34 L16 54 M22 34 L28 54 M24 21 L36 30" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><path d="M36 30 L42 56 M36 30 C36 24 44 24 44 30" fill="none" stroke="{c}" stroke-width="4.5" stroke-linecap="round"/>',
    "knee": '<path d="M22 4 V24 C22 30 26 32 30 32 C34 32 38 34 38 40 V56" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/><circle cx="31" cy="31" r="6" fill="#FFD23F"/>',
    "mic": '<rect x="21" y="5" width="18" height="30" rx="9" fill="{c}"/><path d="M13 28 A17 17 0 0 0 47 28 M30 45 V55 M20 55 H40" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round"/>',
    "fire": '<path d="M30 4 C34 16 46 22 46 38 C46 49 39 56 30 56 C21 56 14 49 14 38 C14 30 18 25 22 21 C22 28 25 31 28 31 C26 22 26 12 30 4 Z" fill="{c}"/>',
}


def ic(name, s, c):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 60 60">{ICONS[name].format(c=c)}</svg>' if name else ""


FONT_FACE = " ".join(
    f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{f}') format('opentype'); font-weight: {w}; font-display: block; }}"
    for fam, f, w in (("IDB", "InterDisplay-Black.otf", 900), ("IDX", "InterDisplay-ExtraBold.otf", 800), ("IB", "Inter-Bold.otf", 700)))
BASE_CSS = f"""
    .bk {{ font-family: 'IDB', sans-serif; font-weight: 900; }}
    .xb {{ font-family: 'IDX', sans-serif; font-weight: 800; }}
    .bd7 {{ font-family: 'IB', sans-serif; font-weight: 700; }}
    .cd {{ position: absolute; left: {LX}px; width: {CW}px; border-radius: 22px; background: {PAPER}; color: {INK}; opacity: 0;
          box-shadow: 0 16px 38px rgba(0,0,0,0.30); padding: 18px 26px 20px; border-left: 10px solid {GREEN}; }}
    .lab {{ display: inline-block; font-family: 'IDB', sans-serif; font-weight: 900; font-size: 27px; line-height: 1;
           letter-spacing: 0.14em; color: {GREEN}; }}
    .band {{ position: absolute; left: {LX}px; width: {CW}px; text-align: center; }}
    .chip {{ display: inline-flex; align-items: center; gap: 14px; padding: 15px 26px 13px 22px; border-radius: 16px; font-family: 'IDX', sans-serif;
            font-weight: 800; font-size: 42px; line-height: 1; color: {INK}; background: {PAPER}; border-left: 10px solid {GREEN};
            box-shadow: 0 12px 28px rgba(0,0,0,0.30); opacity: 0; white-space: nowrap; letter-spacing: 0.01em; }}
    .red {{ border-left-color: {ACC['red']}; }} .grn {{ border-left-color: {ACC['grn']}; }} .blu {{ border-left-color: {ACC['blu']}; }}
    .yel {{ border-left-color: {ACC['yel']}; }} .nav {{ border-left-color: {ACC['nav']}; }}
"""


def scene(cid, dur, css, body, js):
    return f"""<template>
  <style>
    {FONT_FACE}
    #root {{ position: absolute; inset: 0; color: {WH}; }}
{BASE_CSS}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-duration="{dur}">
{body}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""


def at(x):
    return r3(max(0.02, x))


def slam(sel, t, s0=1.6):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.out" }}, {at(t)});'


def pop_in(sel, t, s0=0.5):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: {s0} }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2.6)" }}, {at(t)});'


def card_in(sel, t):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, y: 40, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(1.6)" }}, {at(t)});'


def slide(sel, t, dx=-40):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, x: {dx} }}, {{ opacity: 1, x: 0, duration: 0.26, ease: "power3.out" }}, {at(t)});'


def fade_out(sel, t, d=0.12):
    """Gone by t, so the next graphic in the same band never crosses it."""
    return f'    tl.fromTo("{sel}", {{ opacity: 1 }}, {{ opacity: 0, duration: {d}, ease: "power2.in", immediateRender: false }}, {r3(max(0.02, t - d))});'


def chip_html(id_, b, size=42):
    return f'<span class="chip {b["color"]}" id="{id_}" style="font-size:{size}px">{ic(b.get("icon"), int(size * 0.95), ACC[b["color"]])}{b["text"]}</span>'


def chip_size(text, icon=True):
    from PIL import ImageFont
    f = ImageFont.truetype(os.path.join(ASSETS, "fonts", "InterDisplay-ExtraBold.otf"), 42)
    w = f.getlength(text) + (54 if icon else 0) + 62
    return 42 if w <= CW else int(42 * CW / w)


def build(P, proj):
    spec = P["spec"]
    if os.path.isdir(proj):
        shutil.rmtree(proj)
    os.makedirs(os.path.join(proj, "compositions")); os.makedirs(os.path.join(proj, "assets"))
    shutil.copytree(os.path.join(ASSETS, "fonts"), os.path.join(proj, "assets", "fonts"))
    for f in ("healing_mic.png", "logo_urban.png"):
        shutil.copy(os.path.join(ASSETS, f), os.path.join(proj, "assets", f))
    SC = []

    def add(name, a, b, css, body, js, z=7):
        SC.append((name, r3(a), r3(b - a), z))
        open(os.path.join(proj, "compositions", f"{name}.html"), "w").write(scene(name, r3(b - a), css, body, js))

    body_t, total = P["body"], P["total"]
    # ---- hook plate (+ hook chips)
    pk, ptxt = spec["plate"]
    F = 0.0
    hook_chips = [b for b in P["beats"] if b.get("band") in ("hook", "hook2")]
    pe = P["plate_end"]
    hb_html, hb_js = [], []
    for k, b in enumerate(hook_chips):
        sz = chip_size(b["text"])
        hb_html.append(f'<div class="band" style="top:{b["top"]}px">{chip_html(f"hc{k}", b, sz)}</div>')
        hb_js.append(slam(f"#hc{k}", b["t"] - 0.06 - F))
    add("plate", 0, pe + 0.25, f"""
    #pl {{ position: absolute; left: {LX}px; width: {CW}px; top: {P['plate_top']}px; text-align: center; opacity: 0; }}
    #pl span {{ display: inline-flex; align-items: center; gap: 12px; padding: 13px 24px 11px; border-radius: 30px; background: rgba(11,31,58,0.88);
               font-size: 28px; line-height: 1; letter-spacing: 0.12em; box-shadow: 0 10px 24px rgba(0,0,0,0.28); white-space: nowrap; }}
""", f"""
    <div id="pl"><span class="bk">{ic(pk, 30, GOLD)}{ptxt}</span></div>
    {chr(10).join(hb_html)}
""", f"""
{pop_in("#pl", 0.06, 0.6)}
{chr(10).join(hb_js)}
{fade_out("#pl" + "".join(f", #hc{k}" for k in range(len(hook_chips))), pe - 0.2)}
""")

    # ---- band beats
    for k, b in enumerate([b for b in P["beats"] if b.get("band") not in ("hook", "hook2")]):
        F, E = b["t0"] - 0.05, b["t_end"] + 0.22
        nm = f"b{k:02d}_{b['type']}"
        top = b["top"]
        if b["type"] == "chip":
            sz = chip_size(b["text"])
            add(nm, F, E, "", f'    <div class="band" style="top:{top}px">{chip_html("c", b, sz)}</div>',
                slam("#c", b["t"] - 0.06 - F) + "\n" + fade_out("#c", b["t_end"] - F))
        elif b["type"] == "name":
            n, s = ("PUAN YAMUNA", "Pengasas, Urban Sports &amp; Rehab Centre") if b["who"] == "yamuna" else ("PUGANESHESWARY", "Fisioterapis")
            add(nm, F, E, f"""
    #nt {{ position: absolute; left: {LX}px; top: {top}px; display: flex; align-items: stretch; border-radius: 18px; overflow: hidden; background: {PAPER};
          box-shadow: 0 14px 32px rgba(0,0,0,0.30); opacity: 0; }}
    #nt .bar {{ width: 10px; background: {GREEN if b['who'] == 'yamuna' else ACC['blu']}; }}
    #nt .tx {{ padding: 17px 28px 17px 22px; }}
    #nt .n {{ font-size: 50px; line-height: 1; color: {INK}; letter-spacing: 0.02em; }}
    #nt .s {{ margin-top: 11px; font-size: 29px; line-height: 1; color: {MUTE}; }}
""", f'    <div id="nt"><div class="bar"></div><div class="tx"><div class="n bk">{n}</div><div class="s bd7">{s}</div></div></div>',
                slide("#nt", b["t"] - F, -60) + "\n" + fade_out("#nt", b["t_end"] - F))
        elif b["type"] == "card":
            rows = "\n".join(
                f'      <div class="rw xb" id="r{i}"><span class="ib" style="background:{ACC[r["color"]]}">{ic(r["icon"], 28, WH)}</span><span>{r["text"]}</span></div>'
                for i, r in enumerate(b["rows"]))
            add(nm, F, E, f"""
    #cd {{ top: {top}px; padding: 16px 22px 18px; }}
    #cd .rw {{ display: flex; align-items: center; gap: 14px; margin-top: 10px; height: 42px; font-size: 36px; line-height: 1.1; opacity: 0; }}
    #cd > .rw {{ height: 0; margin-top: 0; overflow: hidden; }}
    #cd .rw b {{ font-family: 'IDB', sans-serif; font-weight: 900; color: {GREEN}; }}
    #cd .ib {{ flex: none; width: 42px; height: 42px; border-radius: 50%; display: flex; align-items: center; justify-content: center; }}
    #cd .gr {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 14px; }}
    #cd .gr .rw {{ font-size: 32px; gap: 10px; }}
""", f"""    <div class="cd" id="cd" style="border-left-color:{ACC[b.get('label_color', 'grn')]}"><span class="lab" style="color:{ACC[b.get('label_color', 'grn')]}">{b['label']}</span>
{('<div class="gr">' + rows + '</div>') if len(b['rows']) >= 4 else rows}
    </div>""", card_in("#cd", b["t"] - F) + "\n" + "\n".join((slide(f"#r{i}", r["t"] - F - 0.08) if len(b["rows"]) >= 4 else
                            f'    tl.fromTo("#r{i}", {{ opacity: 0, height: 0, marginTop: 0, x: -30 }}, {{ opacity: 1, height: 42, marginTop: 10, x: 0, duration: 0.26, ease: "power3.out" }}, {at(r["t"] - F - 0.1)});')
                           for i, r in enumerate(b["rows"]))
                + "\n" + fade_out("#cd", b["t_end"] - F))
        elif b["type"] == "stat":
            add(nm, F, E, f"""
    #st {{ top: {top}px; text-align: center; padding: 18px 24px 22px; }}
    #st .big {{ margin-top: 12px; font-size: 92px; line-height: 1; color: {INK}; opacity: 0; }}
    #st .sm {{ margin-top: 8px; font-size: 32px; line-height: 1; letter-spacing: 0.12em; color: {MUTE}; opacity: 0; }}
""", f"""    <div class="cd" id="st"><span class="lab">{b['label']}</span><div class="big bk" id="sb">{b['big']}</div><div class="sm bk" id="ss">{b['small']}</div></div>""",
                card_in("#st", b["t"] - F - 0.25) + "\n" + slam("#sb", b["t"] - F - 0.05, 1.8) + "\n" +
                f'    tl.fromTo("#ss", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.24, ease: "power3.out" }}, {at(b["t"] - F + 0.25)});' + "\n" +
                fade_out("#st", b["t_end"] - F))
        elif b["type"] == "bar":
            add(nm, F, E, f"""
    #br {{ top: {top}px; padding: 18px 24px 24px; }}
    #br .hd {{ display: flex; justify-content: space-between; align-items: center; }}
    #br .pc {{ font-size: 72px; line-height: 1; color: {INK}; }}
    #br .tr {{ margin-top: 16px; height: 30px; border-radius: 15px; background: #E3E8EE; overflow: hidden; }}
    #br .fl {{ width: 0%; height: 100%; border-radius: 17px; background: linear-gradient(90deg, {GREEN}, #5DD35A); }}
""", f"""    <div class="cd" id="br"><div class="hd"><span class="lab">{b['label']}</span><span class="pc bk" id="pc">{b['pct']}%</span></div>
      <div class="tr"><div class="fl" id="fl"></div></div></div>""",
                card_in("#br", b["t"] - F - 0.3) + "\n" +
                f'    tl.fromTo("#fl", {{ width: "0%" }}, {{ width: "{b["pct"]}%", duration: 0.8, ease: "power2.out" }}, {at(b["t"] - F - 0.15)});' + "\n" +
                slam("#pc", b["t"] - F - 0.05, 1.5) + "\n" + fade_out("#br", b["t_end"] - F))
        elif b["type"] == "vs":
            (lk, lv, lc, li), (rk, rv, rc, ri) = b["left"], b["right"]
            mid = ic("arrow", 40, WH) if lk else '<span class="bk" style="font-size:30px;color:#fff;letter-spacing:0.1em;text-shadow:0 2px 8px rgba(0,0,0,0.6)">VS</span>'

            def box(id_, k_, v_, c_, i_):
                kk = f'<div class="k bk">{k_}</div>' if k_ else ""
                return f'<div class="bx" id="{id_}" style="border-top-color:{ACC[c_]}">{kk}<div class="v bk">{ic(i_, 32, ACC[c_])}<span>{v_}</span></div></div>'
            js = [f'    tl.fromTo("#vs", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01 }}, {at(b["t"] - F - 0.1)});',
                  slam("#L", b["t"] - F - 0.06, 1.4), slam("#R", (b["t2"] if lk else b["t"] + 0.35) - F - 0.06, 1.4),
                  f'    tl.fromTo("#M", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {at(b["t"] - F + 0.15)});']
            if "win" in b:
                win, lose = ("#L", "#R") if b["win"][0] == "L" else ("#R", "#L")
                js += [f'    tl.to("{win}", {{ backgroundColor: "#EAF6E9", scale: 1.06, duration: 0.18, ease: "back.out(3)" }}, {at(b["tw"] - F - 0.05)});',
                       f'    tl.to("{lose}", {{ opacity: 0.35, scale: 0.94, duration: 0.18 }}, {at(b["tw"] - F - 0.05)});',
                       f'    tl.fromTo("{win} .tk", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2.6)" }}, {at(b["tw"] - F)});']
            js.append(fade_out("#vs", b["t_end"] - F))
            add(nm, F, E, f"""
    #vs {{ position: absolute; left: {LX}px; width: {CW}px; top: {top}px; display: flex; align-items: center; justify-content: space-between; gap: 12px; opacity: 0; }}
    #vs .bx {{ position: relative; flex: 1; border-radius: 18px; padding: 16px 12px 18px; text-align: center; opacity: 0; box-shadow: 0 12px 28px rgba(0,0,0,0.30);
              background: {PAPER}; color: {INK}; border-top: 8px solid {GREEN};
              min-height: 112px; display: flex; flex-direction: column; justify-content: center; }}
    #vs .k {{ font-size: 24px; line-height: 1; letter-spacing: 0.12em; color: {MUTE}; margin-bottom: 10px; }}
    #vs .v {{ display: flex; align-items: center; justify-content: center; gap: 10px; font-size: 36px; line-height: 1.1; }}
    #vs .tk {{ position: absolute; right: -10px; top: -14px; width: 46px; height: 46px; border-radius: 50%; background: #fff; display: flex;
              align-items: center; justify-content: center; opacity: 0; box-shadow: 0 6px 14px rgba(0,0,0,0.35); }}
    #vs #M {{ flex: none; opacity: 0; }}
""", f"""    <div id="vs">{box("L", lk, lv, lc, li).replace('</div></div>', '</div><span class="tk">' + ic("tick", 30, GREEN) + '</span></div>', 1) if "win" in b else box("L", lk, lv, lc, li)}<span id="M">{mid}</span>{box("R", rk, rv, rc, ri).replace('</div></div>', '</div><span class="tk">' + ic("tick", 30, GREEN) + '</span></div>', 1) if "win" in b else box("R", rk, rv, rc, ri)}</div>""",
                "\n".join(js))

    # ---- captions
    emph = spec["emph"]
    body, js = [], []
    nz = lambda x: re.sub(r"[^a-z0-9%-]", "", x.lower())
    for j, c in enumerate(P["caps"]):
        spans = []
        for i, w in enumerate(c["words"]):
            key = emph.get(w["w"].lower()) or emph.get(nz(w["w"]))
            spans.append(f'<span class="w{" em" if key else ""}" id="w{j}_{i}">{w["w"]}</span>')
        body.append(f'    <div class="cp xb" id="cp{j}" style="top:{c["top"]}px;font-size:{c["fs"] - 4}px;line-height:{c["lh"]}px"><span class="bx">{" ".join(spans)}</span></div>')
        js.append(f'    tl.fromTo("#cp{j}", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.12, ease: "power2.out" }}, {r3(max(0.0, c["a"] - 0.06))});')
        for i, w in enumerate(c["words"]):
            js.append(f'    tl.fromTo("#w{j}_{i}", {{ opacity: 0.62 }}, {{ opacity: 1, duration: 0.10, ease: "none" }}, {r3(max(c["a"], w["s"] - 0.03))});')
        js.append(f'    tl.set("#cp{j}", {{ opacity: 0 }}, {r3(c["e"])});')
    add("captions", 0, body_t, f"""
    .cp {{ position: absolute; left: {LX}px; width: {CW}px; text-align: center; opacity: 0; font-size: 48px; line-height: 66px; }}
    .cp .bx {{ background: rgba(8,18,34,0.74); padding: 5px 18px 7px; border-radius: 14px; -webkit-box-decoration-break: clone;
              box-decoration-break: clone; }}
    .cp .w {{ color: #fff; opacity: 0.62; }}
    .cp .em {{ color: {GOLD}; }}
""", "\n".join(body), "\n".join(js), z=8)

    # ---- end card
    add("endcard", body_t, total, f"""
    #bg {{ position: absolute; inset: 0; background: radial-gradient(circle at 50% 32%, #16457A 0%, {NAVY} 62%, #050E1C 100%); }}
    .ec {{ position: absolute; left: {CX - 380}px; width: 760px; text-align: center; }}
    #e0 {{ top: 250px; opacity: 0; }}
    #e0 img {{ width: 290px; height: 290px; border-radius: 50%; box-shadow: 0 18px 44px rgba(0,0,0,0.5); }}
    #e1 {{ top: 580px; font-size: 40px; line-height: 1.15; color: {WH}; opacity: 0; }}
    #e1 b {{ color: #7CD67A; }}
    #e3 {{ top: 700px; opacity: 0; }}
    #e3 span {{ display: inline-block; padding: 18px 34px 14px; border-radius: 18px; background: {GREEN}; color: #fff; font-size: 46px; line-height: 1; white-space: nowrap; }}
    #e4 {{ top: 806px; font-size: 32px; line-height: 1.4; color: #C9D4E0; opacity: 0; }}
    #e5 {{ top: 920px; opacity: 0; }}
    #e5 span {{ display: inline-flex; align-items: center; gap: 12px; padding: 14px 26px 12px; border-radius: 14px; background: {RED}; color: #fff; font-size: 34px; line-height: 1; }}
""", f"""
    <div id="bg"></div>
    <div class="ec" id="e0"><img src="assets/healing_mic.png" alt="The Healing Mic"></div>
    <div class="ec xb" id="e1">Podcast oleh <b>Urban Sports &amp; Rehab Centre</b></div>
    <div class="ec bk" id="e3"><span>WhatsApp 017-800 8083</span></div>
    <div class="ec bd7" id="e4">Taman Mount Austin, Johor Bahru</div>
    <div class="ec bk" id="e5"><span>{ic("mic", 34, WH)}Full episod: link di bio</span></div>
""", f"""
    tl.fromTo("#bg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0.0);
{pop_in("#e0", 0.15)}
    tl.fromTo("#e1", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, 0.4);
{pop_in("#e3", 0.6, 0.6)}
    tl.fromTo("#e4", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0.75);
{pop_in("#e5", 0.95, 0.6)}
""", z=9)

    # ---- index: badge (with head fade), progress bar, sub-compositions
    js = [f'tl.fromTo("#pfill", {{ width: 0 }}, {{ width: {CW}, duration: {body_t}, ease: "none" }}, 0);',
          'tl.set("#mic", { opacity: 0 }, 0);']
    for t, v in P["badge"]:
        js.append(f'tl.to("#mic", {{ opacity: {v}, duration: 0.2, ease: "none" }}, {t});')
    hosts = [f'      <div id="{n}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{s}" data-duration="{d}" '
             f'data-track-index="{4 + k}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index: {z};"></div>'
             for k, (n, s, d, z) in enumerate(SC)]
    bx, by, bs = BADGE
    index = f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      {FONT_FACE}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: transparent; }}
      #root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: transparent; }}
      #mic {{ position: absolute; left: {bx}px; top: {by}px; width: {bs}px; height: {bs}px; z-index: 7; border-radius: 50%; box-shadow: 0 6px 16px rgba(0,0,0,0.4); opacity: 0; }}
      #scrim {{ position: absolute; left: 0; top: 0; width: {W}px; height: 780px; z-index: 1; background: linear-gradient(180deg,
                rgba(6,16,32,0.50) 0%, rgba(6,16,32,0.42) 40%, rgba(6,16,32,0.22) 75%, rgba(6,16,32,0) 100%); }}
      #pbar {{ position: absolute; left: {LX}px; top: {PBAR_Y}px; width: {CW}px; height: 8px; border-radius: 4px; background: rgba(255,255,255,0.25); z-index: 7; overflow: hidden; }}
      #pfill {{ position: absolute; left: 0; top: 0; height: 8px; width: 0; border-radius: 4px; background: #FFFFFF; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
      <img id="mic" class="clip" src="assets/healing_mic.png" alt="The Healing Mic" data-start="0" data-duration="{body_t}" data-track-index="3">
      <div id="pbar" class="clip" data-start="0" data-duration="{body_t}" data-track-index="2"><i id="pfill"></i></div>
{chr(10).join(hosts)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join('      ' + j for j in js)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
    open(os.path.join(proj, "index.html"), "w").write(index)
    json.dump({k: v for k, v in P.items() if k != "spec"}, open(os.path.join(proj, "plan.json"), "w"), indent=0, default=float)
    return len(SC)


# ====================================================================================================== audio
def sfx_cues(P):
    """Premium bank (same as format 2 of the Amirul shorts): click / impact / gwhoosh / whoosh_c / swish / tick / scan /
    shimmer / twinkle, at mix level."""
    cues = [(0.04, "click", 0.12)]
    hook = sorted([b for b in P["beats"] if b.get("band") in ("hook", "hook2")], key=lambda b: b["t"])
    for k, b in enumerate(hook):
        cues.append((b["t"] - 0.08, "impact" if k == 0 else "click_b", 0.18 if k == 0 else 0.13))
    for p in P["pieces"]:
        if p["cut"] == "hook2story":
            cues.append((p["t0"] - 0.16, "gwhoosh", 0.18))
        elif p["cut"] == "story":
            cues.append((p["t0"] - 0.10, "whoosh_c", 0.12))
    for b in P["beats"]:
        if b.get("band") in ("hook", "hook2"):
            continue
        t = b["t"]
        if b["type"] == "chip":
            cues.append((t - 0.06, "click", 0.12))
        elif b["type"] == "name":
            cues.append((t - 0.02, "swish", 0.10))
        elif b["type"] == "card":
            cues.append((t - 0.1, "whoosh_c", 0.08))
            cues += [(r["t"] - 0.08, "tick", 0.11) for r in b["rows"]]
        elif b["type"] == "stat":
            cues.append((t - 0.05, "impact", 0.14))
        elif b["type"] == "bar":
            cues.append((t - 0.15, "scan", 0.11))
        elif b["type"] == "vs":
            cues.append((t - 0.06, "click_b", 0.12))
            if "win" in b:
                cues.append((b["tw"] - 0.05, "tick", 0.15))
    cues += [(P["body"] - 0.22, "gwhoosh", 0.15), (P["body"] + 0.3, "shimmer", 0.11), (P["body"] + 1.05, "twinkle", 0.08)]
    return cues


def lufs(x):
    import tempfile, soundfile as sf
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        sf.write(t.name, x, SR)
        out = subprocess.run(["ffmpeg", "-hide_banner", "-i", t.name, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float([l for l in out.splitlines() if l.strip().startswith("I:")][-1].split()[1])


def mix_audio(P, out_wav):
    import soundfile as sf
    src, sr = sf.read(os.path.join(WORK, VOICE), dtype="float32")
    src = src.mean(1) if src.ndim > 1 else src
    T = P["total"]; n_all = int(T * SR) + SR
    voice = np.zeros(n_all, np.float32)
    fade = int(0.012 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32)
    for p in P["pieces"]:
        a0 = int(round(p["src"] * SR)); n = int(round(p["n"] / FPS * SR))
        x = src[a0:a0 + n].copy()
        x[:fade] *= ramp; x[-fade:] *= ramp[::-1]
        if p.get("hold"):
            lf = int(0.04 * SR); x[-lf:] *= np.linspace(1, 0, lf, dtype=np.float32)
        o = int(round(p["t0"] * SR)); voice[o:o + len(x)] += x
    voice *= 10 ** ((-16 - lufs(voice[:int(P["body"] * SR)])) / 20)      # voice at -16 LUFS before the final loudnorm
    mix = voice.copy()
    bank = {}
    for t, name, g in sfx_cues(P):
        s_ = bank.setdefault(name, RF.load_sfx(SFXDIR, name)[:int(1.6 * SR)]); i0 = max(0, int(t * SR))
        s_[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR), dtype=np.float32)
        mix[i0:i0 + len(s_)] += s_[:len(mix) - i0] * g * 2.0
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(MUSIC, P["spec"]["music"] + ".mp3"), "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    mus = np.frombuffer(raw, np.float32).copy()
    need = n_all
    if len(mus) < need:
        mus = np.tile(mus, need // len(mus) + 1)
    mus = mus[:need]
    mus *= 10 ** ((-16 - 13 - lufs(mus[:int(min(len(mus), 60 * SR))])) / 20)    # bed ~13 LU under the voice ("fairly loud")
    body = P["body"]
    tt = np.arange(need) / SR
    env = np.interp(tt, [0, 0.4, body - 0.2, body + 0.5, T - 1.2, T], [0, 1, 1, 2.4, 2.4, 0]).astype(np.float32)
    mix += RF.duck(mus, voice, floor_db=-6.0) * env
    mix = mix[:int(T * SR)]
    sf.write(out_wav, np.stack([mix, mix], 1), SR)


# ====================================================================================================== compositor
def punch(fr, z):
    import cv2
    if z <= 1.001:
        return fr
    cw, ch = int(W / z), int(H / z)
    x0, y0 = (W - cw) // 2, int(H * PY - ch * PY)
    return cv2.resize(fr[y0:y0 + ch, x0:x0 + cw], (W, H), interpolation=cv2.INTER_LINEAR)


def comp(P, png_dir, out, final=False, audit=False, cover=None):
    import cv2
    from PIL import Image, ImageDraw, ImageFont
    build = os.path.join(os.path.dirname(os.path.abspath(out)), "build_" + P["id"])
    os.makedirs(build, exist_ok=True)
    mix_audio(P, os.path.join(build, "mix.wav"))
    pngs = sorted(f for f in os.listdir(png_dir) if f.endswith(".png"))
    nf = int(round(P["total"] * FPS))
    assert len(pngs) >= nf - 2, (len(pngs), nf)
    OW, OH = (1080, 1920) if final else (540, 960)
    tmp = os.path.join(build, "video.mp4")
    enc = ["-c:v", "libx264", "-preset", "medium" if final else "veryfast", "-crf", "16" if final else "23", "-pix_fmt", "yuv420p"]
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-vf", f"scale={OW}:{OH}:flags=lanczos" if not final else "null"] + enc + [tmp], stdin=subprocess.PIPE)
    wm = None
    if not final:
        wmi = Image.new("RGBA", (330, 70), (0, 0, 0, 0))
        ImageDraw.Draw(wmi).text((0, 0), "PREVIEW", font=ImageFont.truetype(os.path.join(ASSETS, "fonts", "InterDisplay-Black.otf"), 52),
                                 fill=(255, 255, 255, 140))
        wa = np.asarray(wmi).astype(np.float32); wm = (wa[..., :3], wa[..., 3:] / 255.0)
    seg = None
    if audit:
        import mediapipe as mp
        from mediapipe.tasks.python import vision, BaseOptions
        seg = vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
            base_options=BaseOptions(model_asset_path=os.path.join(S, "models", "selfie_multiclass.tflite")), output_category_mask=True))
    checked, hits, worst = 0, [], 0
    last = np.zeros((H, W, 3), np.uint8)
    f = 0
    if cover:       # the TikTok / IG thumbnail as the first COVER_F frames, so it can be picked as the cover frame
        cv_img = np.asarray(Image.open(cover).convert("RGB").resize((W, H), Image.LANCZOS))
        for _ in range(COVER_F):
            ff.stdin.write(cv_img.tobytes())
    for p in P["pieces"]:
        rd = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{p['src']:.3f}", "-i", os.path.join(WORK, "mezz_all.mp4"), "-frames:v", str(p["n"]),
                               "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        for i in range(p["n"]):
            buf = rd.stdout.read(W * H * 3)
            fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3) if len(buf) == W * H * 3 else last
            z = p["z"] + 0.02 * i / p["n"]
            img = punch(fr, z)
            if p["flash"] and i < 8:
                e = 1 - (1 - i / 8) ** 3
                img = punch(img, 1.12 - 0.12 * e)
                sig = 10 * (1 - e)
                if sig > 0.3:
                    img = cv2.GaussianBlur(img, (0, 0), sig)
                img = np.clip(img.astype(np.float32) * (1.25 - 0.25 * e), 0, 255).astype(np.uint8)
            if f >= int(P["body"] * FPS) - 9:            # fade to black into the end card
                k = (int(P["body"] * FPS) - f) / 9
                img = (img.astype(np.float32) * max(0.0, k)).astype(np.uint8)
            last = fr
            f = write(ff, img, png_dir, pngs, f, wm, seg, audit, hits, final)
            if audit and (f - 1) % 3 == 0:
                checked += 1
        for i in range(p.get("hold", 0)):                 # freeze-frame hold after the hook, with a slow push-in
            img = punch(last, p["z"] + 0.02 + 0.015 * (i + 1) / p["hold"])
            f = write(ff, img, png_dir, pngs, f, wm, seg, audit, hits, final)
            if audit and (f - 1) % 3 == 0:
                checked += 1
        rd.stdout.close(); rd.wait()
    while f < nf:
        f = write(ff, np.zeros((H, W, 3), np.uint8), png_dir, pngs, f, wm, None, False, hits, final)
    ff.stdin.close(); ff.wait()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", os.path.join(build, "mix.wav"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11" + (f",adelay={int(COVER_F / FPS * 1000)}:all=1" if cover else ""),
                    "-ar", "48000", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    if audit:
        nh = sum(1 for h in hits if h[1] >= 0)
        bad = [h for h in hits if h[1] > 0]
        print(f"AUDIT {P['id']}: {nh} frames with a head checked, {len(bad)} with graphics on a head"
              + (f" (max {max(h[1] for h in bad)} px at {[round(h[0] / FPS, 2) for h in bad[:8]]})" if bad else " (max 0 px)"))
    print(f"wrote {out} {P['total']:.1f}s {OW}x{OH}")


def write(ff, img, png_dir, pngs, f, wm, seg, audit, hits, final):
    from PIL import Image
    import cv2
    ov = np.asarray(Image.open(os.path.join(png_dir, pngs[min(f, len(pngs) - 1)])).convert("RGBA"))
    a = ov[..., 3:4].astype(np.float32) / 255.0
    if audit and seg is not None and f % 3 == 0:
        import mediapipe as mp
        small = cv2.resize(img, (540, 960), interpolation=cv2.INTER_AREA)
        m = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(small))).category_mask.numpy_view().squeeze()
        head = np.isin(m, [1, 3])
        if head.any():
            ga = cv2.resize(ov[..., 3], (540, 960), interpolation=cv2.INTER_AREA) > 40
            hits.append((f, int((ga & head).sum())))
        else:
            hits.append((f, -1))
    out = (img.astype(np.float32) * (1 - a) + ov[..., :3].astype(np.float32) * a)
    if wm is not None:
        hh, ww = wm[0].shape[:2]; y0, x0 = 1430, CX - ww // 2
        reg = out[y0:y0 + hh, x0:x0 + ww]
        out[y0:y0 + hh, x0:x0 + ww] = reg * (1 - wm[1]) + wm[0] * wm[1]
    ff.stdin.write(out.astype(np.uint8).tobytes())
    return f + 1


# ====================================================================================================== CLI
def show(P):
    print(f"== {P['id']}: {P['total']:.1f}s (body {P['body']:.1f}s), {len(P['pieces'])} pieces, {len(P['caps'])} captions, "
          f"badge visible {P['badge_visible']:.0%}, plate top {P['plate_top']}")
    for b in P["beats"]:
        print(f"   {b['type']:5s} {b['t']:6.2f}-{b['t_end']:6.2f} top {b['top']:4d} h {b['h']:3d}  {b.get('text', b.get('label', b.get('who', '')))}")
    for c in P["caps"]:
        print(f"   {c['a']:6.2f} {c['top']:4d} {c['lines']} | {' '.join(w['w'] for w in c['words'])}")
    for w in P["warn"]:
        print("   WARN", w)


if __name__ == "__main__":
    cmd, sid = sys.argv[1], sys.argv[2]
    words, segs, heads = load()
    ids = sorted(SHORTS) if sid == "all" else [sid]
    for i in ids:
        P = plan(SHORTS[i], words, segs, heads)
        if cmd == "plan":
            show(P)
        elif cmd == "build":
            n = build(P, sys.argv[3]); print(f"built {i}: {n} compositions, {P['total']}s, warnings {len(P['warn'])}")
            for w in P["warn"]:
                print("   WARN", w)
        elif cmd == "comp":
            saved = json.load(open(os.path.join(sys.argv[3], "plan.json")))
            now = json.loads(json.dumps({k: P[k] for k in ("pieces", "caps", "beats")}, default=float))
            if any(saved[k] != now[k] for k in now):     # the PNG overlay was rendered from this plan.json
                sys.exit(f"{i}: the plan changed since the graphics were built; run build and render again")
            cv = sys.argv[sys.argv.index("--cover") + 1] if "--cover" in sys.argv else None
            comp(P, sys.argv[4], sys.argv[5], final="--final" in sys.argv, audit="--audit" in sys.argv, cover=cv)

"""Build edl.json for the full Healing Mic episode (Puga & Yamuna) from the joined word list (prep.py).
Same as healing-mic-amirul-full/auto_plan.py plus:
  "retext": [{"near", "from", "to", "text"}] replaces a misheard / Whisper-translated word range with the spoken words
  (times spread evenly over the range); the corrected list is written as words_fixed.json next to edl.json and is
  what render_full.py must be given (edl word indices refer to it).
  A pause with a whole word inside it (a quiet word under the -30 dB threshold) is not cut.

Automatic clean-up: fillers (uh/um/...), immediate stutters ("most of most of" -> "most of"),
pauses > MAXGAP (compressed). Manual edits live in cuts.json, addressed by PHRASE near an approximate source time:
  {"drop":      [{"near": 615, "from": "just out of this topic", "to": "extra cautious on what", "why": "..."}],
   "cold_open": [{"near": 460, "from": "you don't have", "to": "what's going on", "why": "..."}]}
  "from" matches the first words of the range, "to" the last words (inclusive).
Pauses: Whisper word times run over most pauses, so the pauses are taken from the audio instead (sil.txt = ffmpeg
silencedetect "end duration" lines, -36 dB, >= 0.4 s). Inside the conversation each one is shortened to SIL_KEEP.
usage: python auto_plan.py words.json cuts.json edl.json [sil.txt]
"""
import json, sys

FILLERS = {"uh", "um", "umm", "uhm", "er", "erm", "ah", "eh", "hmm", "mm", "emm"}
MAXGAP, PRE, POST, SENT_POST = 0.35, 0.06, 0.09, 0.22
FPS = 30
SIL_KEEP = 0.24  # seconds of each detected pause that stay (half on each side)


def norm(w):
    return w.lower().strip(".,?!\"'")


def split_pauses(segs, W, sil):
    """Cut each main segment at the detected pauses inside it; words go to the piece their start time falls in."""
    out = []
    for g in segs:
        pieces, a = [], g["in"]
        for end, dur in sil:
            s0, s1 = end - dur, end
            if s0 - a > 0.25 and s1 < g["out"] - 0.15:
                pieces.append((a, round(round((s0 + SIL_KEEP / 2) * FPS) / FPS, 3)))
                a = round(round((s1 - SIL_KEEP / 2) * FPS) / FPS, 3)
        pieces.append((a, g["out"]))
        idx = list(range(g["w0"], g["w1"] + 1))
        for k, (pi, po) in enumerate(pieces):
            nxt = pieces[k + 1][0] if k + 1 < len(pieces) else 1e9
            ws = [i for i in idx if (k == 0 or W[i]["s"] >= pi) and W[i]["s"] < nxt]
            if not ws:  # no word starts here: fold the audio into the previous piece's words (keeps the sound, no subtitle)
                ws = [out[-1]["w1"]] if out else [g["w0"]]
            out.append({"kind": "main", "in": pi, "out": po, "w0": ws[0], "w1": ws[-1], "text": " ".join(W[i]["w"] for i in ws)})
    return out


def main(aligned, cuts_path, out_path, sil_path=None):
    W = [w for w in json.load(open(aligned)) if w["s"] is not None]  # keep transcript order (aligned times can overlap)
    cuts = json.load(open(cuts_path))
    for c in cuts.get("retext", []):
        n = len(W)
        def find0(phrase, near, start=0, win=40):
            p = [norm(x) for x in phrase.split()]
            best = None
            for i in range(start, n - len(p) + 1):
                if abs(W[i]["s"] - near) <= win and [norm(W[i + k]["w"]) for k in range(len(p))] == p:
                    if best is None or abs(W[i]["s"] - near) < abs(W[best]["s"] - near):
                        best = i
            assert best is not None, f"retext phrase not found near {near}s: {phrase!r}"
            return best
        a = find0(c["from"], c["near"]); b = find0(c["to"], c["near"], start=a) + len(c["to"].split()) - 1
        t0, t1, new = W[a]["s"], W[b]["e"], c["text"].split()
        d = (t1 - t0) / len(new)
        W[a:b + 1] = [dict(w=x, s=round(t0 + k * d, 3), e=round(t0 + (k + 1) * d - 0.02, 3), p=1.0, ss=int(k == 0 and W[a].get("ss", 0)))
                      for k, x in enumerate(new)]
        print(f"retext {t0:.1f}-{t1:.1f}s: {c['text'][:70]}")
    import os
    json.dump(W, open(os.path.join(os.path.dirname(os.path.abspath(out_path)), "words_fixed.json"), "w"), ensure_ascii=False)
    n = len(W); drop = [False] * n; why = [""] * n
    for i, w in enumerate(W):
        if norm(w["w"]) in FILLERS:
            drop[i], why[i] = True, "filler"
    # stutters: drop the first copy of an immediately repeated 1-4 word sequence (fillers in between ignored)
    idx = [i for i in range(n) if not drop[i]]  # non-filler word indices
    for L in (4, 3, 2, 1):
        for j in range(len(idx) - 2 * L + 1):
            A, B = idx[j:j + L], idx[j + L:j + 2 * L]
            a = [norm(W[i]["w"]) for i in A]; b = [norm(W[i]["w"]) for i in B]
            if a == b and all(a) and not any(drop[i] for i in A + B) and W[B[0]]["s"] - W[A[-1]]["e"] < 1.2:
                if W[A[-1]]["w"].endswith((".", "?", "!")):
                    continue  # the first copy ends a sentence: a new sentence (or an answer) repeats it on purpose
                if L >= 3 and W[B[0]]["w"][:1].isupper():
                    continue  # "macam sebelum ni. Macam sebelum ni pun ada..." : rhetorical restart, keep both
                if L == 1 and a[0] in {"very", "no", "yes", "correct", "okay", "betul", "ya", "sangat", "jalan"}:
                    continue  # intentional emphasis / back-channel ("very very", "new new", "correct correct")
                for i in A:
                    drop[i], why[i] = True, "stutter"
    def find(phrase, near, start=0, win=40):
        p = [norm(x) for x in phrase.split()]
        best = None
        for i in range(start, n - len(p) + 1):
            if abs(W[i]["s"] - near) > win:
                continue
            if [norm(W[i + k]["w"]) for k in range(len(p))] == p:
                if best is None or abs(W[i]["s"] - near) < abs(W[best]["s"] - near):
                    best = i
        assert best is not None, f"phrase not found near {near}s: {phrase!r}"
        return best

    def span(c):
        a = find(c["from"], c["near"])
        b = find(c["to"], c["near"], start=a, win=c.get("win", 90)) + len(c["to"].split()) - 1
        return a, b

    for c in cuts.get("drop", []):
        a, b = span(c)
        for i in range(a, b + 1):
            drop[i], why[i] = True, c.get("why", "manual")
        print(f"drop {W[a]['s']:.1f}-{W[b]['e']:.1f}s: {c.get('why', '')}")

    def segments(idx_list, kind):
        segs, cur = [], []
        for i in idx_list:
            if cur and (i != cur[-1] + 1 or W[i]["s"] - W[cur[-1]]["e"] > MAXGAP):
                segs.append(cur); cur = []
            cur.append(i)
        if cur:
            segs.append(cur)
        out = []
        for g in segs:
            a, b = g[0], g[-1]
            prev_e = W[a - 1]["e"] if a > 0 else 0
            nxt_s = W[b + 1]["s"] if b + 1 < n else W[b]["e"] + 1
            post = SENT_POST if W[b]["w"].endswith((".", "?", "!")) else POST
            s_in = max(W[a]["s"] - PRE, (prev_e + W[a]["s"]) / 2)
            s_out = min(W[b]["e"] + post, (W[b]["e"] + nxt_s) / 2)
            s_in = round(s_in * FPS) / FPS; s_out = max(s_in + 1 / FPS, round(s_out * FPS) / FPS)
            out.append({"kind": kind, "in": round(s_in, 3), "out": round(s_out, 3), "w0": a, "w1": b,
                        "text": " ".join(W[i]["w"] for i in g)})
        return out

    def idx_near(t):
        return min(range(n), key=lambda i: abs(W[i]["s"] - t))

    cold = []
    for c in cuts.get("cold_open", []):
        a, b = span(c)
        print(f"cold {W[a]['s']:.1f}-{W[b]['e']:.1f}s: " + " ".join(W[i]["w"] for i in range(a, b + 1)))
        cold += segments([i for i in range(a, b + 1) if norm(W[i]["w"]) not in FILLERS and why[i] != "stutter"], "cold")
    main_segs = segments([i for i in range(n) if not drop[i]], "main")
    if sil_path:
        import numpy as np
        sil = [tuple(r) for r in np.loadtxt(sil_path, ndmin=2) if r[1] >= 0.4]
        ws_ = np.array([(w["s"], w["e"]) for w in W])
        sil = [(e, d) for e, d in sil if not np.any((ws_[:, 0] >= e - d) & (ws_[:, 1] <= e))]  # a whole word inside: quiet word, keep
        before = sum(s["out"] - s["in"] for s in main_segs)
        main_segs = split_pauses(main_segs, W, sil)
        print(f"pauses: {before - sum(s['out'] - s['in'] for s in main_segs):.1f}s removed")
    edl = {"fps": FPS, "segments": cold + main_segs}
    json.dump(edl, open(out_path, "w"), indent=0)
    tot = lambda k: sum(s["out"] - s["in"] for s in edl["segments"] if s["kind"] == k)
    stats = {}
    for i in range(n):
        if drop[i]:
            stats[why[i]] = stats.get(why[i], 0) + 1
    print(f"cold open {tot('cold'):.1f}s ({len(cold)} segs) | main {tot('main'):.1f}s ({len(main_segs)} segs) | dropped words: {stats}")


if __name__ == "__main__":
    main(*sys.argv[1:5])

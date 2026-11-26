"""Merge two code-switched transcripts of the same audio: A = short-segment first pass (language=ms),
B = language-ID'd runs (mixed.json). Per B segment, take the version with more English words (forcing ms
translates English into Malay but never invents English); B's en runs are kept unless A has more English.
usage: merge_cs.py A.json B.json out.json"""
import json, re, sys
from wordfreq import zipf_frequency as z
def load(p):
    d = json.load(open(p)); return d[list(d)[0]]["segs"]
A, B = load(sys.argv[1]), load(sys.argv[2])
Aw = [w for s in A for w in s["words"]]
def is_en(w):
    w = re.sub(r"[^a-z']", "", w.lower())
    return len(w) > 1 and z(w, "en") > 3.0 and z(w, "en") - z(w, "ms") > 0.5
out, log = [], []
for k, s in enumerate(B):
    lo = s["start"] if k == 0 else (B[k - 1]["end"] + s["start"]) / 2
    hi = s["end"] if k + 1 == len(B) else (s["end"] + B[k + 1]["start"]) / 2
    if k == 0: lo = 0
    if k + 1 == len(B): hi = 1e9
    aw = [w for w in Aw if lo <= (w["s"] + w["e"]) / 2 < hi]
    ea, eb = sum(is_en(w["w"]) for w in aw), sum(is_en(w["w"]) for w in s["words"])
    na, nb = len(aw), len(s["words"])
    useA = bool(aw) and ea > eb + max(1, 0.1 * nb) and na >= 0.6 * nb
    words = aw if useA else s["words"]
    out.append({"start": words[0]["s"], "end": words[-1]["e"], "text": "".join(w["w"] for w in words), "src": "A" if useA else "B",
                "lang": s["lang"], "words": words})
    log.append(f"{s['start']:7.1f} {'A' if useA else 'B'} en {ea}/{na} vs {eb}/{nb}")
json.dump({"a.wav": {"lang": "mixed", "segs": out}}, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)
print("\n".join(log)); print(sum(o["src"] == "A" for o in out), "of", len(out), "segments from A")

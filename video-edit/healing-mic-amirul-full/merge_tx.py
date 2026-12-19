"""IMG_9814: replace Puga's English/code-switched questions (which the long run translated into formal BM) with short
re-transcribed windows (tx_ml.py <start> <end>). Words of the first pass inside each range are dropped, the window's
words inside the range are added.
usage: python merge_tx.py <work_dir>   -> tx_IMG_9814_m.json
"""
import json, os, sys

# (window file, keep window words with start in [a, b))
FIXES = [("fix_346.json", 348.2, 388.2),   # starts after Puga's echo "Kena injury." (347.84-348.2), which is dropped
         ("test.json", 534.0, 579.8),
         ("fix_642.json", 646.0, 664.6),
         ("fix_715.json", 718.0, 751.1),
         ("fix_924.json", 928.0, 943.5),
         ("chk_IMG_9814_994.json", 995.8, 1027.3)]  # sport massage part: "tak 100%", "muscle knot tu deep", "quads", "massage gun"
ECHO = (347.8, 348.2)


def words(path):
    """All words; the first word of each Whisper segment gets ss=1 (used to start a new subtitle there)."""
    out = []
    for s in json.load(open(path)):
        for k, w in enumerate(s["words"]):
            out.append(dict(w, ss=int(k == 0)))
    return out


def main(work):
    base = words(os.path.join(work, "tx_IMG_9814.json"))
    out = [w for w in base if not any(a <= w["s"] < b for _, a, b in FIXES) and not ECHO[0] <= w["s"] < ECHO[1]]
    for f, a, b in FIXES:
        add = [w for w in words(os.path.join(work, f)) if a <= w["s"] < b]
        out += add
        print(f, len(add), "words:", " ".join(w["w"] for w in add)[:120])
    out.sort(key=lambda w: w["s"])
    json.dump([{"s": out[0]["s"], "e": out[-1]["e"], "t": "", "words": out}], open(os.path.join(work, "tx_IMG_9814_m.json"), "w"), ensure_ascii=False)


if __name__ == "__main__":
    main(sys.argv[1])

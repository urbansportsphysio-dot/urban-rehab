"""Apply the full episode's subtitle fixes (WORD_FIX, PHRASE_FIX, SUB_FIX from podcast-st-physio-acl/render_full.py)
to the forced-aligned word list, so shorts can reference corrected words ("glutes@...", "bilik@...").
A phrase replacement becomes several words whose times are spread over the matched span by character length.

usage: python fix_transcript.py aligned.json aligned_fixed.json [transcript.txt]
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-st-physio-acl"))
from render_full import WORD_FIX, PHRASE_FIX, SUB_FIX  # noqa: E402

nz = lambda x: x.lower().strip(".,?!")


def main(src, dst, txt_out=None):
    words = [dict(w) for w in json.load(open(src)) if w.get("s") is not None]
    ow = []
    for w in words:
        t = w["w"].strip()
        if ow and t.startswith("-"):
            ow[-1]["w"] += t; ow[-1]["e"] = w["e"]; continue
        k = nz(t)
        if k in WORD_FIX:
            t = t.lower().replace(k, WORD_FIX[k])
        ow.append({"w": t, "s": w["s"], "e": w["e"]})
    out, i = [], 0
    while i < len(ow):
        for frm, to in PHRASE_FIX:
            f = frm.split()
            if [nz(x["w"]) for x in ow[i:i + len(f)]] == f:
                last = ow[i + len(f) - 1]["w"]; tail = re.search(r"[.,?!]+$", last)
                if to.endswith("~"):
                    to = to[:-1]
                elif tail and not to.endswith((".", ",", "?", "!")):
                    to = to + tail.group(0)
                s, e = ow[i]["s"], ow[i + len(f) - 1]["e"]; toks = to.split()
                tot = sum(len(x) + 1 for x in toks); acc = 0
                for x in toks:
                    a = s + (e - s) * acc / tot; acc += len(x) + 1
                    out.append({"w": x, "s": round(a, 3), "e": round(s + (e - s) * acc / tot, 3)})
                i += len(f)
                break
        else:
            out.append(ow[i]); i += 1
    for w in out:
        for pat, rep in SUB_FIX:
            if " " not in pat.replace(r"\b", ""):
                w["w"] = re.sub(pat, rep, w["w"], flags=re.I)
    json.dump(out, open(dst, "w"), ensure_ascii=False)
    if txt_out:  # readable transcript with source times, one line per ~12 s
        lines, cur, t0 = [], [], None
        for w in out:
            if t0 is None or w["s"] - t0 > 12:
                if cur:
                    lines.append(f"[{t0:7.2f}] " + " ".join(cur))
                cur, t0 = [], w["s"]
            cur.append(f"{w['w']}@{w['s']:.1f}")
        lines.append(f"[{t0:7.2f}] " + " ".join(cur))
        open(txt_out, "w").write("\n".join(lines) + "\n")
    print("wrote", dst, len(out), "words")


if __name__ == "__main__":
    main(*sys.argv[1:4])

"""Build edl.json from a WORD-RANGE plan using forced-aligned word times (align.py output).
Fillers are dropped and internal pauses > MAXGAP are split out automatically.
usage: python plan.py aligned.json"""
import json, sys
W = json.load(open(sys.argv[1]))
FILLERS = {"uh", "um"}
MAXGAP, PRE, POST = 0.30, 0.07, 0.10

# (id, speaker, first word@time, last word@time, skip words@time...)
PLAN = [  # Healing Mic ACL ep.3 "Can I play sports again?": Puganesheswary asks (P), Yamuna answers (Y)
    ("H1", "P", "am@17.76", "not@19.56"),
    ("H2", "Y", "yeah@32.34", "can@33.44"),
    ("B1", "P", "i@1.66", "recovery@5.24"),
    ("B2a", "P", "the@7.0", "scared@8.44"),
    ("B2b", "P", "i@12.34", "again@13.52"),
    ("B3", "Y", "not@34.86", "back@38.36"),
    ("B4", "Y", "i@38.82", "sports@42.44"),
    ("B5", "Y", "then@43.18", "recovery@47.72"),
    ("B6a", "Y", "do@50.1", "right@51.35"),
    ("B6b", "Y", "you@52.62", "sports@54.2"),
    ("B7a", "Y", "because@54.68", "like@57.68"),
    ("B7b", "Y", "liverpool@58.26", "arsenal@58.82"),
    ("B7c", "Y", "don't@61.33", "injured@62.35"),
    ("B8", "Y", "they@63.55", "months@68.0"),
    ("B9", "Y", "when@73.89", "well@78.0"),
]
END_OVERRIDE = {"B9": 78.75}  # stop before Yamuna's trailing "correct"


def idx(spec):
    txt, t = spec.split("@"); t = float(t)
    c = [i for i, w in enumerate(W) if w["s"] is not None and w["w"].lower().strip(".,?!") == txt and abs(w["s"] - t) < 0.4]
    assert c, spec
    return min(c, key=lambda i: abs(W[i]["s"] - t))


def bound_in(i):
    p = next((W[j]["e"] for j in range(i - 1, -1, -1) if W[j]["e"] is not None), 0)
    return round(max(W[i]["s"] - PRE, (p + W[i]["s"]) / 2), 3)


def bound_out(i):
    n = next((W[j]["s"] for j in range(i + 1, len(W)) if W[j]["s"] is not None), W[i]["e"] + 1)
    return round(min(W[i]["e"] + POST, (W[i]["e"] + n) / 2), 3)


segs = []
for sid, spk, a, b in PLAN:
    ia, ib = idx(a), idx(b)
    keep = [i for i in range(ia, ib + 1) if W[i]["s"] is not None and W[i]["w"].lower().strip(".,") not in FILLERS]
    groups, cur = [], [keep[0]]
    for i in keep[1:]:
        prev = cur[-1]
        if i != prev + 1 or W[i]["s"] - W[prev]["e"] > MAXGAP:
            groups.append(cur); cur = [i]
        else:
            cur.append(i)
    groups.append(cur)
    for k, g in enumerate(groups):
        out = bound_out(g[-1])
        if k == len(groups) - 1 and sid in END_OVERRIDE:
            out = END_OVERRIDE[sid]
        segs.append({"id": sid if len(groups) == 1 else f"{sid}.{k + 1}", "group": sid, "spk": spk,
                     "in": bound_in(g[0]), "out": out, "note": " ".join(W[i]["w"] for i in g)})
edl = {"fps": 30, "lang": "en", "aroll": "VID-20261109-WA0015.mp4", "segments": segs}
json.dump(edl, open("edl.json", "w"), indent=1)
for s in segs:
    print(f"{s['id']:6s} {s['in']:7.2f}-{s['out']:7.2f}  {s['note']}")
print("segments", len(segs), "speech", round(sum(s["out"] - s["in"] for s in segs), 2), "s")

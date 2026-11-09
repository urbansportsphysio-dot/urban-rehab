"""Build edl.json from a WORD-RANGE plan using forced-aligned word times (align.py output).
Fillers are dropped and internal pauses > MAXGAP are split out automatically.
usage: python plan.py aligned.json"""
import json, sys
W = json.load(open(sys.argv[1]))
FILLERS = {"uh", "um"}
MAXGAP, PRE, POST = 0.30, 0.07, 0.10

# (id, speaker, first word@time, last word@time, skip words@time...)
PLAN = [  # Healing Mic ACL ep.2: Puganesheswary speaks; Yamuna's "yes"/"correct" interjections dropped
    ("H1", "P", "acl@5.8", "day@8.06"),
    ("H2a", "P", "it@8.34", "take@8.82"),
    ("H2b", "P", "a@10.28", "year@12.96"),
    ("B1a", "P", "it@13.58", "depends@13.92"),
    ("B1b", "P", "what@16.06", "important@18.05"),
    ("B2a", "P", "whenever@21.53", "you@22.07"),
    ("B2b", "P", "have@24.37", "acl@26.71"),
    ("B3", "P", "please@27.09", "recovery@31.65"),
    ("B4", "P", "otherwise@32.63", "tissue@36.51"),
]
END_OVERRIDE = {}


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
edl = {"fps": 30, "lang": "en", "aroll": "VID-20261109-WA0013.mp4", "segments": segs}
json.dump(edl, open("edl.json", "w"), indent=1)
for s in segs:
    print(f"{s['id']:6s} {s['in']:7.2f}-{s['out']:7.2f}  {s['note']}")
print("segments", len(segs), "speech", round(sum(s["out"] - s["in"] for s in segs), 2), "s")

"""Build edl.json from a WORD-RANGE plan using forced-aligned word times (align.py output).
Fillers are dropped and internal pauses > MAXGAP are split out automatically.
usage: python plan.py aligned.json"""
import json, sys
W = json.load(open(sys.argv[1]))
FILLERS = {"uh", "um"}
MAXGAP, PRE, POST = 0.30, 0.07, 0.10

# (id, speaker, first word@time, last word@time, skip words@time...)
PLAN = [
    ("H1", "P", "i@0.28", "myself@3.9"),
    ("H2a", "Y", "i@116.44", "do@117.68"),
    ("H2b", "Y", "ask@120.32", "do@122.08"),
    ("B1a", "P", "people@4.76", "strengthen@7.76"),
    ("B1b", "P", "how@9.5", "exercise@13.52"),
    ("B2a", "P", "usually@15.02", "misconception@16.7"),
    ("B2b", "Y", "because@19.9", "exercise@22.98"),
    ("B3", "Y", "they'll@25.52", "it@28.8"),
    ("B4a", "Y", "but@29.4", "physio@32.28"),
    ("B4b", "Y", "each@35.24", "exercises@42.56"),
    ("B5a", "Y", "let's@43.37", "band@49.65"),
    ("B5b", "Y", "then@50.37", "band@52.71"),
    ("B5c", "Y", "probably@53.13", "color@55.07"),
    ("B5d", "Y", "they@57.11", "bit@58.03"),
    ("B5e", "Y", "then@58.53", "home@64.59"),
    ("B6a", "Y", "there@67.49", "exercises@69.59"),
    ("B6b", "Y", "there's@70.65", "always@70.93"),
    ("B6c", "Y", "modifying@74.65", "exercises@75.45"),
    ("B7a", "Y", "let's@76.71", "spine@83.11"),
    ("B7b", "Y", "maybe@83.65", "maybe@83.65"),
    ("B7c", "Y", "scoliosis@85.21", "nothing@87.47"),
    ("B7d", "Y", "when@90.49", "somewhere@97.25"),
    ("B7e", "Y", "but@100.25", "directly@102.79"),
    ("B8a", "Y", "so@103.21", "physio@109.94"),
    ("B8b", "Y", "to@110.9", "get@111.06"),
    ("B8c", "Y", "this@111.97", "you@116.04"),
]
END_OVERRIDE = {"B8c": 116.36}  # "you" = first half of "YouTube"; tail runs to the next word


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
edl = {"fps": 30, "lang": "en", "aroll": "VID-20261108-WA0012.mp4", "segments": segs}
json.dump(edl, open("edl.json", "w"), indent=1)
for s in segs:
    print(f"{s['id']:6s} {s['in']:7.2f}-{s['out']:7.2f}  {s['note']}")
print("segments", len(segs), "speech", round(sum(s["out"] - s["in"] for s in segs), 2), "s")

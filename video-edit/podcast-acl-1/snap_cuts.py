"""Snap every EDL in/out to the nearest real pause (low-energy run) in the source audio.
usage: python snap_cuts.py edl.json source.wav  -> rewrites edl.json, prints moves/flags"""
import json, sys, numpy as np, soundfile as sf
edl = json.load(open(sys.argv[1])); a, sr = sf.read(sys.argv[2])
h = int(sr * 0.01); n = len(a) // h
db = 20 * np.log10(np.sqrt((a[: n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
thr = np.percentile(db, 30)  # room tone level
quiet = db < thr + 4
runs, i = [], 0
while i < n:
    if quiet[i]:
        j = i
        while j < n and quiet[j]: j += 1
        if j - i >= 8: runs.append((i * 0.01, j * 0.01))
        i = j
    else: i += 1
def snap(t, kind, win=0.45):
    best = None
    for s, e in runs:
        d = 0 if s <= t <= e else min(abs(t - s), abs(t - e))
        if d <= win and (best is None or d < best[0]): best = (d, s, e)
    if best is None: return t, False
    _, s, e = best
    return (round(max(s, e - 0.06), 2) if kind == "in" else round(min(e, s + 0.08), 2)), True
for seg in edl["segments"]:
    for k in ("in", "out"):
        if seg.get("lock_" + k): continue
        t, ok = snap(seg[k], k)
        flag = "" if ok else "  !! no pause nearby"
        if abs(t - seg[k]) > 0.005 or flag: print(f"{seg['id']:4s} {k:3s} {seg[k]:7.2f} -> {t:7.2f}{flag}")
        seg[k] = t
json.dump(edl, open(sys.argv[1], "w"), indent=1)
print("thr", round(thr, 1), "runs", len(runs), "total", round(sum(s["out"] - s["in"] for s in edl["segments"]), 2))

"""Split each EDL segment at internal pauses longer than MAXP s (keeps PAD s of air each side), so slow speech gets tighter.
usage: python split_pauses.py <wav_dir> edl.json out.json [maxp]"""
import json, sys
import numpy as np, soundfile as sf
wd, src, dst = sys.argv[1:4]; MAXP = float(sys.argv[4]) if len(sys.argv) > 4 else 0.34
PAD, H, MINP = 0.09, 0.02, 0.35
out = []
for s in json.load(open(src)):
    if s.get("nosplit"):
        out.append(s); continue
    x, sr = sf.read(f"{wd}/{s['clip']}.wav"); h = int(H * sr)
    a, b = int(s["in"] * sr), int(s["out"] * sr)
    env = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(a, b - h, h)])
    thr = max(0.006, np.percentile(env, 90) * 0.06)
    quiet = env < thr
    cuts, k = [], 0
    while k < len(quiet):
        if quiet[k]:
            j = k
            while j < len(quiet) and quiet[j]:
                j += 1
            if (j - k) * H > MAXP and k > 0 and j < len(quiet):
                cuts.append((s["in"] + k * H + PAD, s["in"] + j * H - PAD))
            k = j
        else:
            k += 1
    keep, prev = [], s["in"]          # never leave a piece shorter than MINP (a lone short word): keep that pause instead
    for c0, c1 in cuts:
        if c0 - prev >= MINP:
            keep.append((c0, c1)); prev = c1
    if keep and s["out"] - keep[-1][1] < MINP:
        keep.pop()
    cuts = keep
    t0 = s["in"]
    for c0, c1 in cuts:
        out.append(dict(s, **{"in": round(t0, 2), "out": round(c0, 2)})); t0 = c1
    out.append(dict(s, **{"in": round(t0, 2)}))
    if cuts:
        print("split", s["note"][:40], [(round(c0, 2), round(c1, 2)) for c0, c1 in cuts])
json.dump(out, open(dst, "w"), indent=1)
print("segments", len(out), "total", round(sum(e["out"] - e["in"] for e in out), 2))

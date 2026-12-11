"""Snap each cut in edl.json to the quietest 20 ms within +-win s (keeps words whole), write edl_snapped.json.
usage: python snap_edl.py <footage_dir> edl.json edl_snapped.json [win]"""
import json, subprocess, sys
import numpy as np
foot, src, dst = sys.argv[1:4]; win = float(sys.argv[4]) if len(sys.argv) > 4 else 0.15
e = json.load(open(src)); cache = {}
def env(c):
    if c not in cache:
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"{foot}/{c}.mp4", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                         capture_output=True).stdout, np.float32)
        h = 320; cache[c] = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)])
    return cache[c]
for s in e:
    v = env(s["clip"])
    for k, sign in (("in", -1), ("out", 1)):
        i = int(round(s[k] / 0.02)); lo, hi = max(0, i - int(win / 0.02)), min(len(v), i + int(win / 0.02) + 1)
        j = lo + int(np.argmin(v[lo:hi])); s[k] = round(j * 0.02 + (0.01 if sign > 0 else 0), 2)
    db = lambda t: 20 * np.log10(v[min(len(v) - 1, int(t / 0.02))] + 1e-9)
    print(f'{s["clip"]} {s["in"]}-{s["out"]}  edge {db(s["in"]):.0f}/{db(s["out"] - 0.01):.0f} dB  {s["note"][:40]}')
json.dump(e, open(dst, "w"), indent=1, ensure_ascii=False)
print("total", round(sum(s["out"] - s["in"] for s in e), 2))

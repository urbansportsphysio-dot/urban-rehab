"""Head track for a skit clip: every step s, MediaPipe face blobs (HeadSeg.boxes) on overlapping 540 px tiles covering the whole
1080x1920 proxy; boxes merged; each head tagged physio (blue scrubs) or patient (maroon top) by the colour of the chest below it.
usage: python track.py clip.mp4 selfie_multiclass.tflite out.json [step]"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402

src, model, out = sys.argv[1:4]
step = float(sys.argv[4]) if len(sys.argv) > 4 else 0.1
W, H = 1080, 1920
seg = HeadSeg(model)
fps = 1 / step
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"fps={fps}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
TILES = [(x, y) for y in (0, 260, 520, 780, 1040, 1380) for x in (0, 270, 540)]
res, k = [], 0
while True:
    buf = p.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3); im = Image.fromarray(fr)
    cand = []
    for x0, y0 in TILES:
        for bx0, by0, bx1, by1 in seg.boxes(im.crop((x0, y0, x0 + 540, y0 + 540))):
            cand.append([x0 + bx0 * 540, y0 + by0 * 540, x0 + bx1 * 540, y0 + by1 * 540])
    heads = []
    for c in sorted(cand, key=lambda b: -(b[2] - b[0]) * (b[3] - b[1])):
        for h in heads:
            ix = min(h[2], c[2]) - max(h[0], c[0]); iy = min(h[3], c[3]) - max(h[1], c[1])
            if ix > 0 and iy > 0:
                h[:] = [min(h[0], c[0]), min(h[1], c[1]), max(h[2], c[2]), max(h[3], c[3])]; break
        else:
            heads.append(list(c))
    tagged = []
    for h in heads:
        w = h[2] - h[0]; cx = (h[0] + h[2]) / 2
        y0 = int(min(H - 2, h[3] + 0.3 * w)); y1 = int(min(H - 1, h[3] + 1.2 * w))
        ch = fr[y0:y1, int(max(0, cx - 0.3 * w)):int(min(W, cx + 0.3 * w))].reshape(-1, 3).astype(float)
        r, g, b = ch.mean(0) if len(ch) else (0, 0, 0)
        who = "physio" if b > r + 15 else "patient" if r > b + 8 else "?"
        tagged.append({"who": who, "box": [int(v) for v in h], "rgb": [int(r), int(g), int(b)]})
    res.append({"t": round(k * step, 2), "heads": tagged}); k += 1
json.dump(res, open(out, "w"))
for e in res[::5]:
    print(e["t"], [(h["who"], h["box"]) for h in e["heads"]])

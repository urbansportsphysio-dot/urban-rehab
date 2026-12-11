"""Head box (hair+face, MediaPipe selfie_multiclass via HeadSeg) every STEP s for whole clips, in 1080x1920 proxy pixels.
usage: python head_track.py <footage_dir> selfie_multiclass.tflite out.json CLIP [CLIP...]"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402
foot, model, out = sys.argv[1:4]; STEP = 0.25
seg = HeadSeg(model); res = {}
for c in sys.argv[4:]:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{foot}/{c}.mp4", "-vf", f"fps={1 / STEP}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True).stdout
    n = len(raw) // (1080 * 1920 * 3); fr = np.frombuffer(raw, np.uint8)[: n * 1080 * 1920 * 3].reshape(n, 1920, 1080, 3)
    res[c] = []
    for i in range(n):
        m = seg.head_mask(Image.fromarray(fr[i])); ys, xs = np.where(m)
        res[c].append(dict(t=round(i * STEP, 2), box=[int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(ys) > 800 else None))
    bx = [r["box"] for r in res[c] if r["box"]]
    print(c, n, "union", [min(b[0] for b in bx), min(b[1] for b in bx), max(b[2] for b in bx), max(b[3] for b in bx)], flush=True)
json.dump(res, open(out, "w"))

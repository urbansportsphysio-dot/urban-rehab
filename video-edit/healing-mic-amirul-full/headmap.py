"""Head boxes over the whole joined mezzanine, every 10th frame (3 per second), for caption placement.
Writes [[t, x0, y0, x1, y1] or [t]] in 1080x1920 coordinates (union of all heads: hair + face, HeadSeg rules).
usage: python headmap.py mezz_all.mp4 selfie_multiclass.tflite out.json
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402

STEP, w, h = 10, 270, 480


def main(mezz, model, out):
    seg = HeadSeg(model)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mezz, "-vf", f"select='not(mod(n\\,{STEP}))',scale={w}:{h}", "-vsync", "0",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    res, k = [], 0
    while True:
        buf = p.stdout.read(w * h * 3)
        if len(buf) < w * h * 3:
            break
        m = seg.head_mask(Image.fromarray(np.frombuffer(buf, np.uint8).reshape(h, w, 3)))
        t = round(k * STEP / 30, 3); k += 1
        ys, xs = np.nonzero(m)
        res.append([t] if len(ys) == 0 else [t, int(xs.min() * 4), int(ys.min() * 4), int(xs.max() * 4 + 4), int(ys.max() * 4 + 4)])
        if k % 600 == 0:
            print(f"{t:.0f}s", flush=True)
    json.dump(res, open(out, "w"))
    print(len(res), "samples")


if __name__ == "__main__":
    main(*sys.argv[1:4])

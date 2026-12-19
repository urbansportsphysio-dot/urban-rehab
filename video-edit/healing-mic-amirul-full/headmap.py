"""Head boxes over the whole joined mezzanine, every 10th frame (3 per second), for caption placement.
Writes [[t, x0, y0, x1, y1, [[bx0, by0, bx1, by1], ...]] or [t]] in 1080x1920 coordinates: the union box of the head
mask (hair + face, HeadSeg rules), then one box per head (the face blob grown for hair, as HeadSeg.boxes), then the
head mask itself on a 54x96 grid of 20 px cells (hex string, row-major; a cell is set when any head pixel is in it).
usage: python headmap.py mezz_all.mp4 selfie_multiclass.tflite out.json
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402

STEP, w, h = 10, 270, 480  # 270/54 = 5 px, 480/96 = 5 px -> 20 px cells at 1080x1920


def main(mezz, model, out):
    seg = HeadSeg(model)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", mezz, "-vf", f"select='not(mod(n\\,{STEP}))',scale={w}:{h}", "-vsync", "0",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    res, k = [], 0
    while True:
        buf = p.stdout.read(w * h * 3)
        if len(buf) < w * h * 3:
            break
        im = Image.fromarray(np.frombuffer(buf, np.uint8).reshape(h, w, 3))
        p_ = seg.probs(im); m = seg.head_mask(im)
        bx = [[int(max(0, a) * 1080), int(max(0, b) * 1920), int(min(1, c) * 1080), int(min(1, d) * 1920)] for a, b, c, d in seg.boxes(im, p_)]
        t = round(k * STEP / 30, 3); k += 1
        ys, xs = np.nonzero(m)
        cells = m.reshape(96, h // 96, 54, w // 54).any(axis=(1, 3)) if h % 96 == 0 and w % 54 == 0 else None
        hexm = np.packbits(cells.ravel()).tobytes().hex()
        res.append([t] if len(ys) == 0 else [t, int(xs.min() * 4), int(ys.min() * 4), int(xs.max() * 4 + 4), int(ys.max() * 4 + 4), bx, hexm])
        if k % 600 == 0:
            print(f"{t:.0f}s", flush=True)
    json.dump(res, open(out, "w"))
    print(len(res), "samples")


if __name__ == "__main__":
    main(*sys.argv[1:4])

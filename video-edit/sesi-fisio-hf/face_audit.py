"""Face audit for a HyperFrames render: compares the full render with a clean render (footage + punch-ins only)
every 3rd frame and reports graphics pixels on a head (MediaPipe selfie_multiclass head mask from the clean frame).

usage: python face_audit.py full.mp4 clean.mp4 selfie_multiclass.tflite out_dir [--skip a-b,...] [--crop x0,y0,x1,y1]
  --crop: run the head model on this box (1080x1920 coords) for small faces in a wide shot.
  --skip: time ranges (s) to ignore, e.g. the end card where no face is shown.
"""
import os, subprocess, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402


def frames(path, w=540, h=960, step=3):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         stdout=subprocess.PIPE)
    i = 0
    while True:
        buf = p.stdout.read(w * h * 3)
        if len(buf) < w * h * 3:
            break
        if i % step == 0:
            yield i, np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        i += 1


def main(full, clean, model, out, *opts):
    os.makedirs(out, exist_ok=True)
    skip, crop = [], None
    for o in opts:
        if o.startswith("--skip="):
            skip = [tuple(map(float, r.split("-"))) for r in o.split("=", 1)[1].split(",")]
        if o.startswith("--crop="):
            crop = [int(int(v) / 2) for v in o.split("=", 1)[1].split(",")]  # frames are read at 540x960
    seg = HeadSeg(model)
    hits, n = [], 0
    for (i, a), (_, b) in zip(frames(full), frames(clean)):
        t = i / 30
        if any(s0 <= t <= s1 for s0, s1 in skip):
            continue
        n += 1
        if crop:
            x0, y0, x1, y1 = crop
            m = np.zeros(b.shape[:2], bool)
            m[y0:y1, x0:x1] = seg.head_mask(Image.fromarray(b[y0:y1, x0:x1]))
        else:
            m = seg.head_mask(Image.fromarray(b))
        area = int(m.sum())
        if area == 0:
            continue
        diff = np.abs(a.astype(np.int16) - b.astype(np.int16)).sum(-1) > 60
        o = int((diff & m).sum())
        if o > 0.01 * area:
            hits.append((round(t, 2), round(o / area, 3)))
            Image.fromarray(np.where(m[..., None], (a * 0.6 + np.array([255, 0, 0]) * 0.4).astype(np.uint8), a)).save(
                os.path.join(out, f"hit_{t:06.2f}.png"))
    print(f"AUDIT {n} frames checked, {len(hits)} with graphics on a head (>1% of head pixels)")
    for h in hits:
        print("  ", h)


if __name__ == "__main__":
    main(*sys.argv[1:])

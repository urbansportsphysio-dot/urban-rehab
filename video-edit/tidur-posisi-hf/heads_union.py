"""Union head mask box (hair+face, MediaPipe selfie_multiclass via HeadSeg) per EDL segment, sampled every 0.25 s, in
1080x1920 proxy pixels. Segments whose head is too small for the full-frame model (patient lying far away) fall back to the
tiled tracker boxes in track_<clip>.json.
usage: python heads_union.py <footage_dir> edl_snapped.json selfie_multiclass.tflite heads.json"""
import io, json, os, subprocess, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402
foot, edl, model, out = sys.argv[1:5]
seg = HeadSeg(model); res = []
for s in json.load(open(edl)):
    box, n = None, 0
    for t in np.arange(s["in"], s["out"], 0.25):
        png = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", f"{foot}/{s['clip']}.mp4", "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                             capture_output=True).stdout
        m = seg.head_mask(Image.open(io.BytesIO(png)).convert("RGB")); ys, xs = np.where(m)
        if len(ys) > 2000:
            n += 1; b = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
            box = b if box is None else [min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3])]
    if n < 3:   # fall back to the tiled tracker
        tr = json.load(open(os.path.join(os.path.dirname(os.path.abspath(edl)), f"track_{s['clip']}.json")))
        for fr in tr:
            if s["in"] - 0.01 <= fr["t"] <= s["out"] + 0.01:
                for h in fr["heads"]:
                    b = h["box"]
                    if b[2] - b[0] >= 70:
                        box = b if box is None else [min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3])]
    print(s["clip"], s["in"], s["out"], "mask frames", n, box, flush=True)
    res.append(box)
json.dump(res, open(out, "w"))

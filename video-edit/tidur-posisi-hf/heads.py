"""Union head box (hair+face, MediaPipe selfie_multiclass via HeadSeg) per EDL segment, in 1080x1920 proxy pixels.
usage: python heads.py <footage_dir> edl_snapped.json selfie_multiclass.tflite heads.json"""
import io, json, os, subprocess, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "podcast-amirul-shorts"))
from render_short import HeadSeg  # noqa: E402
foot, edl, model, out = sys.argv[1:5]
seg = HeadSeg(model); res = []
for s in json.load(open(edl)):
    box = None
    for f in (0.1, 0.5, 0.9):
        t = s["in"] + f * (s["out"] - s["in"])
        png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", f"{foot}/{s['clip']}.mp4", "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                             capture_output=True).stdout
        im = Image.open(io.BytesIO(png)).convert("RGB"); W, H = im.size
        m = seg.head_mask(im); ys, xs = np.where(m)
        if len(ys):
            b = [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())]
            box = b if box is None else [min(box[0], b[0]), min(box[1], b[1]), max(box[2], b[2]), max(box[3], b[3])]
    res.append(box); print(s["clip"], s["in"], box)
json.dump(res, open(out, "w"))

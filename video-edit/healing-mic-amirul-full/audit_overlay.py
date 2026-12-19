"""Exact face audit for render_full.py output. The full and clean renders are separate CRF encodes, so a pixel diff
between them flags compression noise in hair and skin. Here the graphics mask is drawn directly instead:
subtitles = the same subs.ass burned on black (any lit pixel, outline included), badges = the overlay layer's alpha
times that frame's badge opacity (badge_alpha.npy, written by render_full.py next to subs.ass).
Each 3rd frame of the clean render gets a MediaPipe head mask (HeadSeg); a hit is any graphics pixel on a head.

usage: python audit_overlay.py clean.mp4 subs.ass selfie_multiclass.tflite out_dir   (preview size 540x960)
"""
import os, subprocess, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "podcast-amirul-shorts"))
sys.path.insert(0, HERE)
from render_short import HeadSeg  # noqa: E402
import render_full as RF  # noqa: E402  (540x960 unless --final is passed)

W, H, STEP = RF.W, RF.H, 3


def frames(cmd):
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    i = 0
    while True:
        buf = p.stdout.read(W * H * 3)
        if len(buf) < W * H * 3:
            break
        if i % STEP == 0:
            yield i, np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        i += 1


def main(clean, ass, model, out):
    os.makedirs(out, exist_ok=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", clean],
                               capture_output=True, text=True).stdout)
    balpha = np.load(os.path.join(os.path.dirname(ass), "badge_alpha.npy"))
    oy, _, a = RF.overlay_layer()
    badge = np.zeros((H, W), bool); badge[oy:oy + a.shape[0]] = a[..., 0] > 0.15
    seg = HeadSeg(model)
    raw = ["ffmpeg", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    subs = frames(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", f"color=black:s={W}x{H}:r=30:d={dur:.3f}", "-vf", f"ass={ass}"] + raw[3:])
    vid = frames(["ffmpeg", "-v", "error", "-i", clean] + raw[3:])
    n, hits, worst = 0, [], 0
    for (i, s), (_, v) in zip(subs, vid):
        m = seg.head_mask(Image.fromarray(v))
        if not m.any():
            continue
        n += 1
        g = (badge if i < len(balpha) and balpha[i] > 0.02 else np.zeros_like(badge)) | (s.max(-1) > 24)
        o = int((g & m).sum()); worst = max(worst, o)
        if o > 0:
            t = i / 30; hits.append((round(t, 2), o))
            Image.fromarray(np.where((g & m)[..., None], np.array([255, 0, 0], np.uint8), np.where(g[..., None], 255, v))).save(
                os.path.join(out, f"hit_{t:07.2f}.png"))
    print(f"AUDIT {n} frames with a head checked, {len(hits)} with graphics on a head (max {worst} px)")
    for h in hits[:40]:
        print("  ", h)


if __name__ == "__main__":
    main(*sys.argv[1:5])

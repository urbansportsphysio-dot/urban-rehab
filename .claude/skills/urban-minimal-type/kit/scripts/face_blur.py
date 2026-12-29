"""Blur one person's face in every frame of a talk video (patient privacy).

    python3 face_blur.py <yunet.onnx> <in.mp4> <out.mp4> [cut1,cut2,...]

yunet.onnx: https://huggingface.co/opencv/face_detection_yunet/resolve/main/face_detection_yunet_2023mar.onnx
Needs opencv-python-headless==4.10.0.84. Cut times (s) keep the smoothing from crossing a jump cut.
Detects the largest face per frame (holds the last box on a miss), smooths it with a 7-frame median inside each cut,
pads it to cover hair and chin, then pixelates + gaussian-blurs it under a feathered oval. Audio is copied untouched.
Verify afterwards: re-run detection on the output and look at full-size crops at several times.
"""
import cv2, numpy as np, subprocess, sys
M, V, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
cuts = [0.0] + ([float(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else []) + [1e9]
cap = cv2.VideoCapture(V); W, H = int(cap.get(3)), int(cap.get(4)); fps = cap.get(5) or 30
det = cv2.FaceDetectorYN.create(M, "", (W // 2, H // 2), 0.6, 0.3, 50)
boxes, last = [], None
while True:
    ok, fr = cap.read()
    if not ok: break
    _, f = det.detect(cv2.resize(fr, (W // 2, H // 2)))
    if f is not None and len(f): last = [float(v) * 2 for v in max(f, key=lambda r: r[2] * r[3])[:4]]
    boxes.append(last)
first = next(b for b in boxes if b is not None); boxes = [b or first for b in boxes]
print('frames', len(boxes))
A = np.array(boxes); n = len(A); Sm = A.copy()
seg = lambda i: max(k for k, c in enumerate(cuts) if i / fps >= c - 1e-6)
for i in range(n):
    js = [j for j in range(max(0, i - 3), min(n, i + 4)) if seg(j) == seg(i)]
    Sm[i] = np.median(A[js], 0)
cap = cv2.VideoCapture(V)
p = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-', '-i', V,
    '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-g', '30', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
for i in range(n):
    ok, fr = cap.read()
    if not ok: break
    x1 = min(A[i][0], Sm[i][0]); y1 = min(A[i][1], Sm[i][1]); x2 = max(A[i][0] + A[i][2], Sm[i][0] + Sm[i][2]); y2 = max(A[i][1] + A[i][3], Sm[i][1] + Sm[i][3])
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2; w, h = (x2 - x1) * 1.75, (y2 - y1) * 1.95; cy -= 0.06 * h
    X1, Y1, X2, Y2 = [int(v) for v in (max(0, cx - w / 2), max(0, cy - h / 2), min(W, cx + w / 2), min(H, cy + h / 2))]
    roi = fr[Y1:Y2, X1:X2]; rh, rw = roi.shape[:2]
    px = cv2.resize(cv2.resize(roi, (max(1, rw // 16), max(1, rh // 16)), interpolation=cv2.INTER_AREA), (rw, rh), interpolation=cv2.INTER_LINEAR)
    k = int(max(rw, rh) * 0.24) | 1; bl = cv2.GaussianBlur(px, (k, k), 0)
    m = np.zeros((rh, rw), np.float32); cv2.ellipse(m, (rw // 2, rh // 2), (int(rw * 0.44), int(rh * 0.44)), 0, 0, 360, 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), max(rw, rh) * 0.05)[..., None]
    fr[Y1:Y2, X1:X2] = (bl * m + roi * (1 - m)).astype(np.uint8)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('wrote', OUT)

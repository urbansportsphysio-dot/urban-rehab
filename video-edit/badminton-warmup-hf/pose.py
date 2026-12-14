"""Wrist / shoulder / nose tracks for the exercise clips (MediaPipe pose landmarker), used to time the rep counter.
usage: python pose.py pose_landmarker_full.task out.json clip1.mp4 [clip2.mp4 ...]
Output per clip: list of [t, nose_y, l_wrist_x, l_wrist_y, r_wrist_x, r_wrist_y, l_sh_y, r_sh_y] in frame fractions."""
import json, sys, cv2, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
model, out, clips = sys.argv[1], sys.argv[2], sys.argv[3:]
res = {}
for c in clips:
    lm = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(
        base_options=BaseOptions(model_asset_path=model), running_mode=vision.RunningMode.VIDEO))
    cap = cv2.VideoCapture(c); fps = cap.get(cv2.CAP_PROP_FPS); i = 0; rows = []
    while True:
        ok, f = cap.read()
        if not ok: break
        r = lm.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)), int(i * 1000 / fps))
        if r.pose_landmarks:
            p = r.pose_landmarks[0]
            rows.append([round(i / fps, 3), p[0].y, p[15].x, p[15].y, p[16].x, p[16].y, p[11].y, p[12].y])
        i += 1
    key = c.split("/")[-1].split("-")[-1].split(".")[0]
    res[key] = [[round(v, 4) for v in r] for r in rows]
    print(key, len(rows), "frames", f"{fps:.1f} fps", flush=True)
json.dump(res, open(out, "w"))

"""Detect face centres (x, y as fraction of frame) at the middle of every EDL segment -> faces.json"""
import cv2, json, sys, subprocess, numpy as np
cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
edl = json.load(open("edl.json")); out = {}
for s in edl["segments"]:
    t = (s["in"] + s["out"]) / 2
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", sys.argv[1], "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(1280, 720, 3)
    det = cas.detectMultiScale(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), 1.1, 6, minSize=(70, 70))
    det = sorted([((x + w / 2) / 720, (y + h / 2) / 1280, w / 720) for x, y, w, h in det], key=lambda d: -d[2])[:2]
    out[s["id"]] = sorted([[round(a, 3), round(b, 3), round(c, 3)] for a, b, c in det])
    print(s["id"], round(t, 1), out[s["id"]])
json.dump(out, open(sys.argv[2], "w"), indent=0)

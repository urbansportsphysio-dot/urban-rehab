# graphics-on-knee-model audit: model mask from the clean render (yellow model + its white base), graphics = |full - clean|
import subprocess, numpy as np, sys
sys.path.insert(0, sys.argv[3]); from model3lib import mmask
W, H = 1080, 1920
def frames(src, fps, t1):
    p = subprocess.Popen(["ffmpeg","-v","error","-t",str(t1),"-i",src,"-vf",f"fps={fps},format=rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE)
    while True:
        buf = p.stdout.read(W*H*3)
        if len(buf) < W*H*3: return
        yield np.frombuffer(buf,np.uint8).reshape(H,W,3)
n = bad = 0; worst = (0, 0)
for i, (a, b) in enumerate(zip(frames(sys.argv[1], 10, 36.6), frames(sys.argv[2], 10, 36.6))):
    m, bb = mmask(b)
    if bb is None or m.sum() < 3000: continue
    n += 1
    g = np.abs(a.astype(int) - b.astype(int)).sum(-1) > 60
    ov = (g & m).sum() / m.sum()
    if ov > 0.01: bad += 1
    if ov > worst[0]: worst = (ov, i / 10)
print(f"MODEL AUDIT {n} frames with the knee model, {bad} with graphics on it (>1% of model pixels); worst {worst[0]*100:.2f}% at {worst[1]:.1f}s")

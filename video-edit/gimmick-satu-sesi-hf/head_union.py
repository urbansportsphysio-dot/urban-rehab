"""Union of the MediaPipe head mask (hair + face, HeadSeg.head_mask) over a clip at 4 fps: bbox and row extents.
usage: python head_union.py clip.mp4 selfie_multiclass.tflite out.png"""
import sys, os, subprocess, numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "podcast-amirul-shorts"))
from render_short import HeadSeg
src, model, out = sys.argv[1:4]
seg = HeadSeg(model); W, H = 1080, 1920
p = subprocess.Popen(["ffmpeg","-v","error","-i",src,"-vf","fps=4","-f","rawvideo","-pix_fmt","rgb24","-"], stdout=subprocess.PIPE)
U = np.zeros((H, W), bool); k=0
while True:
    b = p.stdout.read(W*H*3)
    if len(b) < W*H*3: break
    m = seg.head_mask(Image.fromarray(np.frombuffer(b, np.uint8).reshape(H, W, 3)))
    U |= m; k+=1
ys, xs = np.where(U)
print(src.split('/')[-1], k, "frames bbox", xs.min(), ys.min(), xs.max(), ys.max())
for y in range(240, 1300, 60):
    row = np.where(U[y])[0]
    print(y, (row.min(), row.max()) if len(row) else "-")
Image.fromarray((U*255).astype(np.uint8)).resize((270,480)).save(out)

"""Overlay the TikTok UI zones on frames (QA): usage tiktok_safe.py video.mp4 out.png t1 t2 ..."""
import subprocess, sys, io
from PIL import Image, ImageDraw
v, out, ts = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]
tiles = []
for t in ts:
    png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", v, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True).stdout
    im = Image.open(io.BytesIO(png)).convert("RGBA"); W, H = im.size
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    red = (255, 0, 0, 90)
    d.rectangle([0, 0, W * 0.09, H], fill=red); d.rectangle([W * 0.91, 0, W, H], fill=red)       # phone crop
    d.rectangle([0, 0, W, H * 0.115], fill=red)                                                  # status bar + tabs
    d.rectangle([0, H * 0.73, W, H], fill=red)                                                   # name / caption / location
    d.rectangle([W * 0.86, H * 0.44, W, H * 0.86], fill=red)                                     # like / comment / share
    im.alpha_composite(ov); d2 = ImageDraw.Draw(im); d2.text((6, 6), f"{t}", fill=(255, 255, 0))
    tiles.append(im.resize((W * 480 // H, 480)))
sheet = Image.new("RGB", (sum(t.width for t in tiles), 480)); x = 0
for t in tiles:
    sheet.paste(t, (x, 0)); x += t.width
sheet.save(out)

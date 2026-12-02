"""TikTok safe zone: the house layout for every Urban Sports & Rehab vertical video (1080x1920).

Measured from the client's TikTok screenshot (2 Dec 2026, 'Sakit 5 tahun' post):
  * phones are taller than 9:16, so TikTok fills the height and crops ~9% off the left AND right;
  * the status bar + LIVE / Following / For You tabs cover the top ~12%;
  * the avatar, username, caption, "Say something" and location bar cover the bottom ~28%;
  * the profile / like / comment / save / share column covers the right ~14% between ~44% and ~86% height.
All text, chips, logos and captions must sit inside SAFE (fractions of W/H). Faces still must not be covered
(MediaPipe head-mask audit), so pick free space inside SAFE per shot: measure the heads first (see EDIT notes).

Use in a renderer:
    sys.path.insert(0, os.path.join(HERE, ".."))
    from tiktok_safe import SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1, CX, SAFE_W

QA (draws the covered zones in red on frames; everything readable must be outside the red):
    python tiktok_safe.py video.mp4 out.png 1.0 4.5 9.0 ...
"""
import io, subprocess, sys

SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 0.10, 0.86, 0.12, 0.72
CX = (SAFE_X0 + SAFE_X1) / 2      # 0.48: centre graphics here, not at 0.5 (the right column is wider than the left crop)
SAFE_W = SAFE_X1 - SAFE_X0        # 0.76: max width of any text block (fit fonts to ~0.73)
# The covered zones as drawn by the QA tool (slightly tighter than SAFE so a near miss still shows).
ZONES = [(0, 0, 0.09, 1), (0.91, 0, 1, 1), (0, 0, 1, 0.115), (0, 0.73, 1, 1), (0.86, 0.44, 1, 0.86)]


def overlay(img):
    from PIL import Image, ImageDraw
    im = img.convert("RGBA"); W, H = im.size
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x0, y0, x1, y1 in ZONES:
        d.rectangle([W * x0, H * y0, W * x1, H * y1], fill=(255, 0, 0, 90))
    im.alpha_composite(ov)
    return im


def main(video, out, *times):
    from PIL import Image, ImageDraw
    tiles = []
    for t in map(float, times):
        png = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", video, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                             capture_output=True, check=True).stdout
        im = overlay(Image.open(io.BytesIO(png)))
        ImageDraw.Draw(im).text((6, 6), f"{t:g}s", fill=(255, 255, 0))
        tiles.append(im.resize((im.width * 480 // im.height, 480)))
    sheet = Image.new("RGB", (sum(t.width for t in tiles), 480)); x = 0
    for t in tiles:
        sheet.paste(t, (x, 0)); x += t.width
    sheet.save(out)
    print("wrote", out)


if __name__ == "__main__":
    main(*sys.argv[1:])

"""Paper-collage plates. All output is 1080x1920 and deterministic (seeded).

  python3 plates.py paper   OUT.jpg [seed]                 crumpled cream paper ground
  python3 plates.py collage OUT.jpg frame1.png frame2.png ... torn B&W halftone collage from real frames
                                                            (use clinic/gym/b-roll frames, crop out people)
  python3 plates.py sheet   OUT.png                         torn top sheet (alpha) for typed lines
  python3 plates.py rip     LEFT.png RIGHT.png              two halves of a page for the rip transition
"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps, ImageEnhance
W, H = 1080, 1920
def noise(w, h, scale, seed):
    r = np.random.default_rng(seed); s = r.random((h // scale + 2, w // scale + 2))
    return np.asarray(Image.fromarray((s * 255).astype("uint8")).resize((w, h), Image.BICUBIC)).astype(float) / 255
def paper(w, h, seed, base=(238, 231, 216)):
    n = 0.5 * noise(w, h, 140, seed) + 0.3 * noise(w, h, 30, seed + 1) + 0.2 * noise(w, h, 3, seed + 2)
    img = np.array(base, float)[None, None, :] * (0.94 + 0.1 * n[..., None])
    im = Image.fromarray(np.clip(img, 0, 255).astype("uint8"))
    d = Image.new("L", (w, h), 128); dd = ImageDraw.Draw(d); r = np.random.default_rng(seed + 9)
    for _ in range(10):
        x0, y0 = r.integers(-200, w + 200), r.integers(-200, h + 200); a = r.uniform(0, np.pi); L = r.integers(300, 1400)
        dd.line([(x0, y0), (x0 + L * np.cos(a), y0 + L * np.sin(a))], fill=int(r.choice([100, 160])), width=int(r.integers(2, 5)))
    d = d.filter(ImageFilter.GaussianBlur(3))
    ar = np.asarray(im).astype(float) * (np.asarray(d).astype(float)[..., None] / 128) ** 0.35
    return Image.fromarray(np.clip(ar, 0, 255).astype("uint8"))
def halftone(im, cell=9):
    g = ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(1.5)
    w, h = g.size; sm = np.asarray(g.resize((w // cell, h // cell), Image.BILINEAR)).astype(float) / 255
    out = Image.new("L", (w, h), 236); d = ImageDraw.Draw(out)
    for j in range(sm.shape[0]):
        for i in range(sm.shape[1]):
            rr = (1 - sm[j, i]) ** 0.9 * cell * 0.72
            if rr > 0.6:
                cx = i * cell + cell / 2 + (cell / 2 if j % 2 else 0); cy = j * cell + cell / 2
                d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=22)
    return out.convert("RGB")
def torn_mask(w, h, seed, jag=14):
    r = np.random.default_rng(seed); pts = []
    for x in np.arange(0, w, 9): pts.append((x, jag + jag * 0.3 * np.sin(x / 23.0 + seed) + r.normal(0, jag * 0.18)))
    for y in np.arange(0, h, 9): pts.append((w - jag - jag * 0.3 * np.sin(y / 19.0 + seed) - r.normal(0, jag * 0.18), y))
    for x in np.arange(w, 0, -9): pts.append((x, h - jag - jag * 0.3 * np.sin(x / 21.0) - r.normal(0, jag * 0.18)))
    for y in np.arange(h, 0, -9): pts.append((jag + jag * 0.3 * np.sin(y / 17.0) + r.normal(0, jag * 0.18), y))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).polygon(pts, fill=255); return m
def piece(im, size, seed):
    ht = halftone(im.resize(size, Image.LANCZOS)); w, h = size
    card = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0))
    card = Image.composite(Image.new("RGBA", card.size, (244, 240, 232, 255)), card, torn_mask(w + 30, h + 30, seed, 18))
    card.paste(ht, (15, 15), torn_mask(w, h, seed + 3, 10)); return card
cmd = sys.argv[1]
if cmd == "paper":
    paper(W, H, int(sys.argv[3]) if len(sys.argv) > 3 else 3).save(sys.argv[2], quality=92)
elif cmd == "collage":
    frames = [Image.open(f).convert("RGB") for f in sys.argv[3:]]
    bg = paper(W, H, 7, (226, 222, 214)).convert("RGBA")
    slots = [((1180, 620), (-50, 40), -3), ((560, 950), (-40, 560), 4), ((560, 1050), (560, 520), -5),
             ((540, 1320), (-30, 1180), 3), ((620, 1040), (520, 1240), -4), ((600, 700), (300, 300), 2)]
    for k, (size, pos, rot) in enumerate(slots[: max(5, len(frames))]):
        p = piece(frames[k % len(frames)], size, 11 + k).rotate(rot, resample=Image.BICUBIC, expand=True)
        sh = Image.new("RGBA", p.size, (0, 0, 0, 0)); sh.putalpha(p.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.45)))
        bg.alpha_composite(sh, (pos[0] + 8, pos[1] + 14)); bg.alpha_composite(p, pos)
    bg.convert("RGB").save(sys.argv[2], quality=90)
elif cmd == "sheet":
    r = np.random.default_rng(31); sh = paper(W, 720, 21).convert("RGBA"); m = Image.new("L", (W, 720), 0)
    pts = [(0, 0), (W, 0)] + [(x, 640 + r.normal(0, 10) + 18 * np.sin(x / 70)) for x in np.arange(W, -10, -12)]
    ImageDraw.Draw(m).polygon(pts, fill=255); sh.putalpha(m)
    edge = Image.new("RGBA", (W, 720), (0, 0, 0, 0)); em = Image.new("L", (W, 720), 0)
    ImageDraw.Draw(em).line(pts[2:], fill=255, width=7); edge.paste((250, 248, 244, 255), (0, 0), em)
    Image.alpha_composite(sh, edge).save(sys.argv[2])
elif cmd == "rip":
    full = paper(W, H, 41).convert("RGBA"); r = np.random.default_rng(44)
    tear = [(540 + r.normal(0, 5) + 40 * np.sin(y / 160) + 9 * np.sin(y / 23), y) for y in np.arange(0, H + 12, 12)]
    L = Image.new("L", (W, H), 0); ImageDraw.Draw(L).polygon([(0, 0)] + tear + [(0, H)], fill=255)
    left = full.copy(); left.putalpha(L); right = full.copy(); right.putalpha(ImageOps.invert(L))
    left.save(sys.argv[2]); right.save(sys.argv[3])
print("ok", cmd)

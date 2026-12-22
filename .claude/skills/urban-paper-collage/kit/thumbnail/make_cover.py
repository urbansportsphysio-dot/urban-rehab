"""House thumbnail (owner's reference, 2026-12-22): face on top, dark fade at the bottom,
orange episode tag + series name, big condensed two-line headline (white, then orange), short rule.

usage: python3 make_cover.py OUT_DIR FRAME.jpg FACE_X FACE_Y EP "SERIES" "LINE 1" "LINE 2"   (EP = "" for no number) [ZOOM, default 1.15]
  FACE_X/FACE_Y: face centre in the 1080x1920 frame. Writes OUT_DIR/thumb.html; shoot with shoot.js
  to get cover_916.jpg (1080x1920) and cover_34.jpg (1080x1440).
"""
import sys, shutil, os, html
out, frame, fx, fy, ep, series, l1, l2 = sys.argv[1:9]
ZOOM = float(sys.argv[9]) if len(sys.argv) > 9 else 1.15   # optional: zoom more on wide shots
fx, fy = float(fx), float(fy)
S = ZOOM                       # zoom on the frame
W = 1080 * S
def pos(tx, ty):               # put the face centre at (tx, ty), never leaving a gap at the edges
    x = min(0, max(1080 - W, tx - fx * S))
    y = min(0, ty - fy * S)
    return f"{x:.0f}px {y:.0f}px"
os.makedirs(out, exist_ok=True)
if os.path.abspath(frame) != os.path.abspath(os.path.join(out, 'frame.jpg')):
    shutil.copy(frame, os.path.join(out, 'frame.jpg'))
e = html.escape
badge = f'<b>{html.escape(ep)}</b>' if ep.strip() else ''   # owner asked for no episode number (2026-12-22): pass ""
page = f'''<!doctype html>
<html lang="ms"><head><meta charset="UTF-8" />
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@600;700&family=Montserrat:wght@700;800&display=block" rel="stylesheet" />
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  :root {{ --h: 1920px; --orange: #f39a3c; }}
  body.r34 {{ --h: 1440px; }}
  html, body {{ width: 1080px; height: var(--h); overflow: hidden; background: #080a10; }}
  #c {{ position: relative; width: 1080px; height: var(--h); overflow: hidden; }}
  #bg {{ position: absolute; inset: 0; background: url(frame.jpg) no-repeat; background-size: {W:.0f}px auto; }}
  body.r916 #bg {{ background-position: {pos(540, 640)}; }}
  body.r34 #bg {{ background-position: {pos(540, 440)}; }}
  #fade {{ position: absolute; inset: 0; }}
  body.r916 #fade {{ background: linear-gradient(180deg, rgba(8,10,16,0) 0%, rgba(8,10,16,0) 48%, rgba(8,10,16,0.82) 62%, #080a10 72%); }}
  body.r34 #fade {{ background: linear-gradient(180deg, rgba(8,10,16,0) 0%, rgba(8,10,16,0) 44%, rgba(8,10,16,0.85) 60%, #080a10 70%); }}
  #tag {{ position: absolute; left: 0; right: 0; display: flex; justify-content: center; align-items: center; gap: 22px; }}
  #tag b {{ background: var(--orange); color: #fff; font-family: "Montserrat", sans-serif; font-weight: 800; font-size: 34px;
           padding: 6px 18px; border-radius: 8px; letter-spacing: 0.02em; }}
  #tag span {{ color: #fff; font-family: "Montserrat", sans-serif; font-weight: 700; font-size: 34px; letter-spacing: 0.08em; }}
  .hl {{ position: absolute; left: 0; right: 0; text-align: center; font-family: "Oswald", sans-serif; font-weight: 700;
        text-transform: uppercase; line-height: 1; letter-spacing: 0.005em; white-space: nowrap; }}
  #l1 {{ color: #ffffff; }}
  #l2 {{ color: var(--orange); }}
  #rule {{ position: absolute; left: 490px; width: 100px; height: 6px; border-radius: 3px; background: #ffffff; }}
  body.r916 #tag {{ top: 1218px; }} body.r916 .hl {{ font-size: 150px; }}
  body.r916 #l1 {{ top: 1300px; }} body.r916 #l2 {{ top: 1456px; }} body.r916 #rule {{ top: 1632px; }}
  body.r34 #tag {{ top: 848px; }} body.r34 .hl {{ font-size: 140px; }}
  body.r34 #l1 {{ top: 924px; }} body.r34 #l2 {{ top: 1070px; }} body.r34 #rule {{ top: 1236px; }}
</style></head>
<body>
<div id="c">
  <div id="bg"></div><div id="fade"></div>
  <div id="tag">{badge}<span>{e(series)}</span></div>
  <div id="l1" class="hl">{e(l1)}</div>
  <div id="l2" class="hl">{e(l2)}</div>
  <div id="rule"></div>
</div>
%%FIT%%
</body></html>
'''
FIT = r'''<script>
  // shrink each headline line until it fits 960 px (shoot.js calls this after choosing the size)
  window.fitText = () => document.querySelectorAll('.hl').forEach((el) => {
    el.style.fontSize = '';
    let f = parseFloat(getComputedStyle(el).fontSize);
    const w = () => { const r = document.createRange(); r.selectNodeContents(el); return r.getBoundingClientRect().width; };
    while (w() > 960 && f > 60) { f -= 2; el.style.fontSize = f + 'px'; }
  });
</script>'''
page = page.replace('%%FIT%%', FIT)
open(os.path.join(out, 'thumb.html'), 'w').write(page)
print('wrote', os.path.join(out, 'thumb.html'))

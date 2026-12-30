"""Urban Rehab minimal kinetic-type kit.

Writes the sub-compositions and index.html for the house tips format. Import it from a per-video
build script (see ../../example/build_scenes.py for a finished one):

    import sys; sys.path.insert(0, "/home/user/urban-rehab/.claude/skills/urban-minimal-type/kit/scripts")
    from minimal import scene, captions, make_index

All text lives at x 120..900 and y 290..~600 (above the head); captions sit at y 1085..1215 on the chest.
"""
import json, html as H

HEAD = '''<template>
  <style>
    @font-face { font-family: "Manrope"; font-weight: 800; src: url("assets/fonts/manrope-800.woff2") format("woff2"); }
    @font-face { font-family: "Manrope"; font-weight: 600; src: url("assets/fonts/manrope-600.woff2") format("woff2"); }
    #root { position: absolute; inset: 0; pointer-events: none; font-family: "Manrope", sans-serif; color: #ffffff; }
    .t { position: absolute; left: 120px; white-space: nowrap; line-height: 1.04; letter-spacing: -0.02em; font-weight: 800;
      text-shadow: 0 4px 18px rgba(0, 0, 0, 0.45); }
    .k { position: absolute; left: 120px; white-space: nowrap; font-weight: 600; font-size: 34px; letter-spacing: 0.14em; text-transform: uppercase;
      color: rgba(255, 255, 255, 0.82); text-shadow: 0 3px 12px rgba(0, 0, 0, 0.5); }
    .y { color: %ACCENT%; }
    .bar { position: absolute; left: 120px; height: 8px; border-radius: 4px; background: %ACCENT%; transform-origin: 0 50%; }
    .ic { position: absolute; left: 120px; overflow: visible; }
    .ic path, .ic rect, .ic circle, .ic line { fill: none; stroke: #ffffff; stroke-width: 7; stroke-linecap: round; stroke-linejoin: round; }
    .dot { display: inline-block; width: 16px; height: 16px; border-radius: 50%; background: %ACCENT%; margin-right: 22px; vertical-align: 10px; }
%CSS%
  </style>
  <div id="root" data-composition-id="%ID%" data-width="1080" data-height="1920">
%HTML%
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    const up = (sel, t) => tl.fromTo(sel, { opacity: 0, y: 34 }, { opacity: 1, y: 0, duration: 0.42, ease: "expo.out" }, t);
    const out = (sels, t) => tl.to(sels, { opacity: 0, y: -24, duration: 0.24, ease: "power2.in" }, t);
    const line = (sel, t) => tl.fromTo(sel, { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: "expo.out" }, t);
    const draw = (sel, t, d) => tl.fromTo(sel, { strokeDasharray: 1, strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: d || 0.45, ease: "power2.out" }, t);
%JS%
    window.__timelines["%ID%"] = tl;
  </script>
</template>
'''

def scene(out_dir, id, css, body, js, accent="#ffc83d"):
    """One beat. Times in js are local to the beat. Use up/out/line/draw helpers; icon paths need pathLength="1"."""
    s = HEAD.replace('%ACCENT%', accent).replace('%ID%', id).replace('%CSS%', css).replace('%HTML%', body).replace('%JS%', js)
    open(f'{out_dir}/{id}.html', 'w').write(s)

def captions(out_dir, words, end, emph=(), accent="#ffc83d", max_words=3, max_chars=18):
    """words: [{'text','start','end'}] on the talk timeline (fix spelling first). Plain white words, key words in accent."""
    em = {e.strip('.,?!').lower() for e in emph}
    groups, cur = [], []
    for w in words:
        if cur:
            txt = ' '.join(x['text'] for x in cur + [w]); gap = w['start'] - cur[-1]['end']
            if len(cur) >= max_words or len(txt) > max_chars or gap >= 0.25 or cur[-1]['text'][-1:] in '.?!,':
                groups.append(cur); cur = []
        cur.append(w)
    if cur: groups.append(cur)
    mk, data, wid = [], [], 0
    for gi, g in enumerate(groups):
        nxt = groups[gi + 1][0]['start'] if gi + 1 < len(groups) else end - 0.01
        gs = g[0]['start']; ge = min(g[-1]['end'] + 0.12, nxt - 0.02)
        sp, ws = [], []
        for w in g:
            x = w['text'].strip('.,?!').lower() in em
            sp.append(f'<span id="cw{wid}" class="w{" x" if x else ""}">{H.escape(w["text"])}</span>'); ws.append({'id': f'cw{wid}', 's': w['start']}); wid += 1
        mk.append(f'      <div id="cg{gi}" class="cg">{" ".join(sp)}</div>')
        data.append({'id': f'cg{gi}', 's': round(gs, 2), 'e': round(ge, 2), 'w': ws})
    open(f'{out_dir}/captions.html', 'w').write(f'''<template>
  <style>
    @font-face {{ font-family: "Manrope"; font-weight: 800; src: url("assets/fonts/manrope-800.woff2") format("woff2"); }}
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    #cap-box {{ position: absolute; left: 120px; width: 660px; top: 1085px; height: 130px; }}
    .cg {{ position: absolute; left: 0; bottom: 0; width: 100%; text-align: center; opacity: 0;
      font-family: "Manrope", sans-serif; font-weight: 800; font-size: 54px; line-height: 1.1; letter-spacing: -0.01em; color: #ffffff;
      text-shadow: 0 3px 0 rgba(0, 0, 0, 0.35), 0 6px 22px rgba(0, 0, 0, 0.55); }}
    .w {{ display: inline-block; }}
    .x {{ color: {accent}; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
    <div id="cap-box">
{chr(10).join(mk)}
    </div>
  </div>
  <script>
    const groups = {json.dumps(data)};
    const tl = gsap.timeline({{ paused: true }});
    groups.forEach((g) => {{
      const el = "#" + g.id;
      tl.fromTo(el, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.05, ease: "none" }}, g.s);
      g.w.forEach((w) => tl.fromTo("#" + w.id, {{ opacity: 0.45, y: 6 }}, {{ opacity: 1, y: 0, duration: 0.12, ease: "power2.out" }}, w.s));
      tl.to(el, {{ opacity: 0, duration: 0.05, ease: "none" }}, g.e - 0.05);
      tl.set(el, {{ opacity: 0, visibility: "hidden" }}, g.e);
    }});
    window.__timelines["captions"] = tl;
  </script>
</template>
''')
    return len(groups)

def make_index(project_dir, E, beats, takes, sfx, push=0.035, close=1.09, bed=0.16, bed_end=0.38, endcard=3.9, wide=1.0, origin=None):
    """E = talk length. beats = [(id, start)] in order (each lasts to the next, last to E).
    takes = [(cut_time, face_x, face_y)]: every take alternates `wide` / `close` and drifts in by `push`, origin on the face.
    origin=(x, y) instead scales every take about one fixed point - e.g. (0, 0) for a wide shot where the face sits high and
    right: the zoom pushes the face down/right and opens a text column on the left (warm-up).
    sfx = [(id, file_stem, start, dur, vol)]; lanes are assigned so nothing overlaps on a lane."""
    END = round(E + endcard, 2)
    cam = []
    for i, (c, fx, fy) in enumerate(takes):
        nxt = takes[i + 1][0] if i + 1 < len(takes) else E
        s0 = wide if i % 2 == 0 else close
        if origin: fx, fy = origin
        cam.append(f'      tl.set("#cam", {{ transformOrigin: "{fx}px {fy}px", scale: {s0} }}, {c}).to("#cam", {{ scale: {s0 + push:.3f}, duration: {int((nxt - c) * 100 - 1) / 100:.2f}, ease: "none" }}, {c});')
    hosts = []
    for i, (bid, st) in enumerate(beats):
        en = beats[i + 1][1] if i + 1 < len(beats) else E
        hosts.append(f'      <div id="{bid}" data-composition-id="{bid}" data-composition-src="compositions/{bid}.html" data-start="{st}" data-duration="{en - st:.2f}" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920"></div>')
    lanes, rows = {}, []
    for sid, f, st, du, vo in sfx:
        for ln in range(7, 16):
            if all(st >= e + 0.01 or st + du <= s for s, e in lanes.get(ln, [])):
                lanes.setdefault(ln, []).append((st, st + du)); break
        rows.append(f'      <audio id="sfx-{sid}" src="assets/sfx/{f}.mp3" data-start="{st:.2f}" data-duration="{du}" data-track-index="{ln}" data-volume="{vo}"></audio>')
    ids = ', '.join('#' + b for b, _ in beats)
    q = '&quot;'
    auto = f'{{{q}version{q}:1,{q}lanes{q}:[{{{q}target{q}:{q}volume{q},{q}points{q}:[{{{q}t{q}:0,{q}v{q}:{bed}}},{{{q}t{q}:{E},{q}v{q}:{bed}}},{{{q}t{q}:{E + 0.4:.2f},{q}v{q}:{bed_end}}}]}}]}}'
    open(f'{project_dir}/index.html', 'w').write(f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0b0d12; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
      /* the camera: a slow push on every take; only this wrapper moves, never the media */
      #cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 1; }}
      #cam video, #cam img {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #scrim {{ z-index: 2; }}
      {ids} {{ z-index: 4; }}
      #captions {{ z-index: 5; }}
      #endcard {{ z-index: 8; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920">
      <div id="cam">
        <video id="talk" class="clip" src="assets/talk.mp4" data-start="0" data-duration="{E}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video>
        <img id="still" class="clip" src="assets/end-still.jpg" data-start="{E}" data-duration="0.7" data-track-index="0" alt="" />
      </div>

      <div id="scrim" data-composition-id="scrim" data-composition-src="compositions/scrim.html" data-start="0" data-duration="{E}" data-track-index="2" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
{chr(10).join(hosts)}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{E}" data-track-index="4" data-track-kind="captions" data-width="1080" data-height="1920"></div>
      <div id="endcard" data-composition-id="endcard" data-composition-src="compositions/endcard.html" data-start="{E}" data-duration="{endcard}" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920"></div>

      <audio id="bgm" src="assets/bgm.mp3" data-start="0" data-duration="{END}" data-track-index="6" data-volume="1" data-fade-out="1.5"
        data-automation="{auto}"></audio>

{chr(10).join(rows)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      // each take alternates wide / close and drifts in slowly, centred on the measured face
{chr(10).join(cam)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
''')
    return END

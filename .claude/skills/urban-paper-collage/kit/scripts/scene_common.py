import os
OUT='<project>/compositions/'   # set per video
HEAD='''<template>
  <style>
    @font-face { font-family: "Special Elite"; src: url("assets/fonts/specialelite.woff2") format("woff2"); }
    @font-face { font-family: "Permanent Marker"; src: url("assets/fonts/permanentmarker.woff2") format("woff2"); }
    #root { position: absolute; inset: 0; pointer-events: none; }
    .tw { position: absolute; left: 120px; font-family: "Montserrat", sans-serif; font-weight: 800; letter-spacing: -0.01em; color: #17140f; white-space: nowrap; line-height: 1.15; }
    .tw .t { position: relative; display: inline-block; }
    .hl { position: relative; display: inline-block; z-index: 0; isolation: isolate; }
    .hl::before { content: ""; position: absolute; left: -8px; right: -8px; top: 12%; bottom: 4%; background: var(--hlw, #f7d417); z-index: -1;
      transform-origin: 0% 50%; transform: scaleX(var(--hx, 1)); }
    .slip { position: absolute; padding: 12px 24px 10px; background: #f3ebd8; box-shadow: 0 8px 18px rgba(0,0,0,0.32);
      font-family: "Montserrat", sans-serif; font-weight: 800; letter-spacing: -0.01em; color: #17140f; white-space: nowrap; line-height: 1.1; }
    .slip::after { content: ""; position: absolute; left: 50%; top: -16px; width: 96px; height: 30px; margin-left: -48px;
      background: rgba(236, 226, 190, 0.78); transform: rotate(-4deg); box-shadow: 0 1px 2px rgba(0,0,0,0.15); }
    .brush { position: absolute; font-family: "Oswald", sans-serif; font-weight: 700; letter-spacing: 0.01em; text-transform: uppercase; white-space: nowrap; line-height: 0.95;
      -webkit-text-stroke: 9px #17140f; paint-order: stroke fill; text-shadow: 0 8px 18px rgba(0,0,0,0.45); }
    .mk path { fill: none; stroke-linecap: round; stroke-linejoin: round; }
%CSS%
  </style>
  <div id="root" data-composition-id="%ID%" data-width="1080" data-height="1920">
%HTML%
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    const type = (sel, t, n, d) => tl.fromTo(sel, { clipPath: "inset(-20px 100% -20px -20px)" }, { clipPath: "inset(-20px -20px -20px -20px)", duration: d, ease: "steps(" + n + ")" }, t);
    const slap = (sel, t, rot) => tl.fromTo(sel, { opacity: 0, scale: 1.3, rotation: rot * 3 }, { opacity: 1, scale: 1, rotation: rot, duration: 0.2, ease: "expo.out" }, t);
    const mark = (sel, t, rot) => tl.fromTo(sel, { opacity: 0, scale: 1.25, rotation: rot - 5 }, { opacity: 1, scale: 1, rotation: rot, duration: 0.22, ease: "expo.out" }, t);
    const hl = (sel, t) => tl.fromTo(sel, { "--hx": 0 }, { "--hx": 1, duration: 0.26, ease: "power2.out" }, t);
    const draw = (sel, t, d) => tl.fromTo(sel, { strokeDasharray: 1, strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: d || 0.32, ease: "power2.out" }, t);
    const out = (sels, t) => tl.to(sels, { opacity: 0, duration: 0.12, ease: "power2.in" }, t);
%JS%
    window.__timelines["%ID%"] = tl;
  </script>
</template>
'''
def scene(id, css, html, js):
    s=HEAD.replace('%ID%',id).replace('%CSS%',css).replace('%HTML%',html).replace('%JS%',js)
    open(OUT+id+'.html','w').write(s)


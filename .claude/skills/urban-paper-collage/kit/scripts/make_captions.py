"""Build compositions/captions.html from words.json and the paper-strip caption template.

usage: python3 make_captions.py words.json ../compositions/captions.tpl.html <project>/compositions/captions.html [end_s]
Groups: 2-4 words, at most 20 characters, broken at sentence ends and pauses >= 0.15 s.
"""
import json, html, sys
W = json.load(open(sys.argv[1]))
tpl = open(sys.argv[2]).read()
end_cap = float(sys.argv[4]) if len(sys.argv) > 4 else W[-1]["end"] + 0.1
groups, cur = [], []
for i, w in enumerate(W):
    if cur:
        text = " ".join(x["text"] for x in cur + [w])
        gap = w["start"] - cur[-1]["end"]
        if len(cur) >= 4 or len(text) > 20 or gap >= 0.15 or cur[-1]["text"][-1:] in ".?!,":
            groups.append(cur); cur = []
    cur.append(w)
if cur: groups.append(cur)
markup, data, wid = [], [], 0
for gi, g in enumerate(groups):
    nxt = groups[gi + 1][0]["start"] if gi + 1 < len(groups) else end_cap
    gs, ge = g[0]["start"], min(g[-1]["end"] + 0.08, nxt - 0.02)
    spans, ws = [], []
    for w in g:
        cls = "w emph" if w.get("emph") else "w"
        spans.append(f'<span id="cw{wid}" class="{cls}">{html.escape(w["text"])}</span>')
        ws.append({"id": f"cw{wid}", "s": w["start"], "e": w["end"], "x": bool(w.get("emph"))}); wid += 1
    markup.append(f'      <div id="cg{gi}" class="cg"><span class="cg-pill">{" ".join(spans)}</span></div>')
    data.append({"id": f"cg{gi}", "s": round(gs, 2), "e": round(ge, 2), "w": ws})
open(sys.argv[3], "w").write(tpl.replace("%%MARKUP%%", "\n".join(markup)).replace("%%DATA%%", json.dumps(data)))

print(len(groups), "caption groups ->", sys.argv[3])

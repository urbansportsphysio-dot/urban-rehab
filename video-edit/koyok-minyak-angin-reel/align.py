"""Forced-align a Whisper transcript to the audio with torchaudio MMS_FA (CTC, ~20 ms accuracy).
usage: python align.py whisper.json audio16k.wav out_words.json"""
import json, re, sys
import numpy as np, soundfile as sf, torch, torchaudio

NUM = {"10": "ten", "2": "two", "5": "five", "1": "one", "3": "three", "4": "four"}
segs = json.load(open(sys.argv[1]))
segs = segs[next(iter(segs))]["segs"] if "segs" not in segs else segs["segs"]
words = [w["w"].strip() for s in segs for w in s["words"]]
wav, sr = sf.read(sys.argv[2], dtype="float32")
assert sr == 16000
bundle = torchaudio.pipelines.MMS_FA
model, dic = bundle.get_model(with_star=False), bundle.get_dict(star=None)
with torch.inference_mode():
    em, _ = model(torch.from_numpy(wav)[None])
em = torch.log_softmax(em, -1)[0]
toks, owners = [], []
clean = []
for i, w in enumerate(words):
    c = re.sub(r"[^a-z']", "", NUM.get(w.lower().strip(".,?!"), w.lower()))
    clean.append(c)
    for ch in c:
        if ch in dic:
            toks.append(dic[ch]); owners.append(i)
ali, scores = torchaudio.functional.forced_align(em[None], torch.tensor([toks], dtype=torch.int32), blank=0)
ali, scores = ali[0].numpy(), scores[0].exp().numpy()
fr = wav.shape[0] / em.shape[0] / sr  # seconds per emission frame
spans = {}
t = 0; prev = 0
for f, tok in enumerate(ali):
    if tok != 0 and (f == 0 or tok != ali[f - 1] or prev == 0):
        pass
    prev = tok
# token-to-frame: walk alignment, assign frames of each emitted token in order
k = -1; last = 0
for f, tok in enumerate(ali):
    if tok != 0 and (tok != last):
        k += 1
    if tok != 0:
        o = owners[min(k, len(owners) - 1)]
        s, e = spans.get(o, (f, f))
        spans[o] = (min(s, f), max(e, f))
    last = tok
out = []
for i, w in enumerate(words):
    if i in spans:
        s, e = spans[i]
        out.append({"w": w, "s": round(s * fr, 3), "e": round((e + 1) * fr, 3)})
    else:
        out.append({"w": w, "s": None, "e": None})
json.dump(out, open(sys.argv[3], "w"), indent=0)
print(" ".join(f"{o['w']}[{o['s']}-{o['e']}]" for o in out))

"""Forced-align a long Whisper transcript with torchaudio MMS_FA, one Whisper segment at a time.
usage: python align_chunked.py whisper.json audio16k.wav out_words.json
Each output word: {"w", "s", "e", "seg"}; s/e = None when a word could not be aligned (kept for text).
"""
import json, os, re, sys
import numpy as np, soundfile as sf, torch, torchaudio

NUM = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven",
       "8": "eight", "9": "nine", "10": "ten", "12": "twelve", "20": "twenty", "100": "hundred"}
d = json.load(open(sys.argv[1])); segs = d[next(iter(d))]["segs"] if "segs" not in d else d["segs"]
wav, sr = sf.read(sys.argv[2], dtype="float32"); assert sr == 16000
bundle = torchaudio.pipelines.MMS_FA
model, dic = bundle.get_model(with_star=False), bundle.get_dict(star=None)
model.eval()
torch.set_num_threads(int(os.environ.get("ALIGN_THREADS", "4")))
ckpt = sys.argv[3] + ".partial"
out, done = [], -1
if os.path.exists(ckpt):  # resume
    st = json.load(open(ckpt)); out, done = st["out"], st["done"]
    print("resuming after seg", done, flush=True)
PAD = 0.4
for si, sg in enumerate(segs):
    if si <= done:
        continue
    words = [w["w"].strip() for w in sg["words"]]
    a0 = max(0.0, sg["start"] - PAD); a1 = min(len(wav) / sr, sg["end"] + PAD)
    chunk = wav[int(a0 * sr):int(a1 * sr)]
    toks, owners = [], []
    for i, w in enumerate(words):
        c = re.sub(r"[^a-z']", "", NUM.get(w.lower().strip(".,?!"), w.lower()))
        for ch in c:
            if ch in dic:
                toks.append(dic[ch]); owners.append(i)
    spans = {}
    if toks and len(chunk) > sr * 0.2:
        with torch.inference_mode():
            em, _ = model(torch.from_numpy(chunk)[None])
        em = torch.log_softmax(em, -1)[0]
        if em.shape[0] >= len(toks):
            try:
                ali, _ = torchaudio.functional.forced_align(em[None], torch.tensor([toks], dtype=torch.int32), blank=0)
                ali = ali[0].numpy(); fr = len(chunk) / em.shape[0] / sr
                k, last = -1, 0
                for f, tok in enumerate(ali):
                    if tok != 0 and tok != last:
                        k += 1
                    if tok != 0:
                        o = owners[min(k, len(owners) - 1)]
                        s, e = spans.get(o, (f, f)); spans[o] = (min(s, f), max(e, f))
                    last = tok
                spans = {o: (a0 + s * fr, a0 + (e + 1) * fr) for o, (s, e) in spans.items()}
            except Exception as ex:  # fall back to Whisper timings for this segment
                print("align fail seg", si, ex, file=sys.stderr)
    for i, w in enumerate(sg["words"]):
        if i in spans:
            s, e = spans[i]
        else:
            s, e = w["s"], w["e"]  # Whisper fallback
        out.append({"w": w["w"].strip(), "s": round(s, 3), "e": round(e, 3), "seg": si})
    if si % 20 == 0:
        json.dump({"out": out, "done": si}, open(ckpt, "w"))
        print(f"seg {si}/{len(segs)} t={sg['start']:.0f}s", flush=True)
json.dump(out, open(sys.argv[3], "w"), indent=0)
if os.path.exists(ckpt):
    os.remove(ckpt)
print("words", len(out))

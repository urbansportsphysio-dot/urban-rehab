"""Code-switched (BM/English) transcription, resumable.
1) group first-pass segments into chunks (<= 9 s, split at gaps > 0.8 s), language-ID each chunk (en vs ms+id)
2) merge same-language neighbours into runs (<= 28 s) and re-transcribe each run in its own language (no translation)
Checkpoints: <out>.lid.json, <out>.runs.jsonl. Output = transcribe.py format.
usage: mixed_lang2.py <a.wav 16k> <first_pass.json> <out.json> [model]"""
import sys, os, json, time, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
wav, first_p, out_p = sys.argv[1:4]
a, sr = sf.read(wav, dtype="float32")
first = json.load(open(first_p)); first = first[list(first)[0]]["segs"]
m = WhisperModel(sys.argv[4] if len(sys.argv) > 4 else "large-v3-turbo", device="cpu", compute_type="int8", cpu_threads=4)
PROMPT = {"en": "Podcast at Urban Sports and Rehab Centre. Yamuna, principal physio, and Amirul, senior sports therapist, talk about ACL recovery, MCL, PCL, LCL, meniscus.",
          "ms": "Podcast Urban Sports and Rehab Centre. Yamuna dan Amirul, sports therapist, cakap pasal ACL recovery, ligamen lutut, meniscus, fisioterapi, bersukan."}
chunks = []
for s in first:
    if chunks and s["end"] - chunks[-1]["start"] <= 9 and s["start"] - chunks[-1]["end"] < 0.8:
        chunks[-1]["end"] = s["end"]
    else:
        chunks.append({"start": s["start"], "end": s["end"]})
lid_p = out_p + ".lid.json"
lid = json.load(open(lid_p)) if os.path.exists(lid_p) else {}
t0_ = time.time()
for k, c in enumerate(chunks):
    if str(k) in lid:
        continue
    x = a[int(c["start"] * sr):int(c["end"] * sr)]
    if len(x) < int(0.5 * sr):
        lid[str(k)] = None
    else:
        _, _, allp = m.detect_language(x)
        d = dict(allp); lid[str(k)] = ["en" if d.get("en", 0) > d.get("ms", 0) + d.get("id", 0) else "ms", round(d.get("en", 0), 3)]
    if k % 20 == 0:
        json.dump(lid, open(lid_p, "w")); print(f"lid {k}/{len(chunks)} {time.time() - t0_:.0f}s", flush=True)
json.dump(lid, open(lid_p, "w"))
labs = [lid[str(k)][0] if lid[str(k)] else None for k in range(len(chunks))]
for i, l in enumerate(labs):
    if l is None:
        labs[i] = labs[i - 1] if i and labs[i - 1] else next((x for x in labs[i:] if x), "ms")
runs = []
for c, l in zip(chunks, labs):
    if runs and runs[-1]["lang"] == l and c["end"] - runs[-1]["start"] <= 28 and c["start"] - runs[-1]["end"] < 2.0:
        runs[-1]["end"] = c["end"]
    else:
        runs.append({"start": c["start"], "end": c["end"], "lang": l})
print(len(chunks), "chunks ->", len(runs), "runs;", sum(r["lang"] == "en" for r in runs), "en runs", flush=True)
rp = out_p + ".runs.jsonl"
done = {json.loads(l)["run"]: json.loads(l) for l in open(rp)} if os.path.exists(rp) else {}
with open(rp, "a") as fo:
    for ri, r in enumerate(runs):
        if ri in done:
            continue
        t0 = max(0, r["start"] - 0.25); t1 = min(len(a) / sr, r["end"] + 0.25)
        segs, _ = m.transcribe(a[int(t0 * sr):int(t1 * sr)], language=r["lang"], word_timestamps=True, beam_size=5,
                               initial_prompt=PROMPT[r["lang"]], condition_on_previous_text=False, vad_filter=False)
        res = []
        for s in segs:
            ws = [{"w": w.word, "s": round(t0 + w.start, 3), "e": round(t0 + w.end, 3), "p": round(w.probability, 3)} for w in s.words]
            ws = [w for w in ws if w["s"] < r["end"] + 0.2 and w["e"] > r["start"] - 0.2]
            if ws:
                res.append({"start": ws[0]["s"], "end": ws[-1]["e"], "text": "".join(w["w"] for w in ws), "lang": r["lang"], "words": ws})
        done[ri] = {"run": ri, "segs": res}; fo.write(json.dumps(done[ri], ensure_ascii=False) + "\n"); fo.flush()
        print(f"run {ri}/{len(runs)} [{r['start']:7.1f}] {r['lang']} " + " ".join(s["text"] for s in res)[:150], flush=True)
out = [s for ri in range(len(runs)) for s in done[ri]["segs"]]
json.dump({"a.wav": {"lang": "mixed", "segs": out}}, open(out_p, "w"), ensure_ascii=False, indent=1)
print("DONE", len(out), "segs", flush=True)

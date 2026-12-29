# Yamuna episode transcript (host: BM with English; guest: Malaysian English with some BM).
# A long multilingual run translates the guest's English into formal BM, and forcing one language per chunk translates
# the host's code-switched lines. So: VAD utterance chunks (split at pauses >= 0.45 s, <= 15 s), each decoded twice
# (language en and ms, no prompt) and the decode with the higher mean avg_logprob is kept (tested on 6 windows: it picks
# the verbatim version every time). usage: python tx17d.py out.json in16k.wav
import sys, json, time, soundfile as sf, numpy as np
from faster_whisper import WhisperModel
from faster_whisper.vad import get_speech_timestamps, VadOptions
out, p = sys.argv[1:3]
x, sr = sf.read(p, dtype="float32"); assert sr == 16000
ts = get_speech_timestamps(x, VadOptions(min_silence_duration_ms=450, speech_pad_ms=150))
chunks = []
for t in ts:
    a, b = t["start"] / sr, t["end"] / sr
    if chunks and a - chunks[-1][1] < 0.6 and b - chunks[-1][0] <= 15:
        chunks[-1][1] = b
    else:
        while b - a > 15:
            chunks.append([a, a + 15]); a += 15
        chunks.append([a, b])
m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
res, t0 = [], time.time()
for k, (a, b) in enumerate(chunks):
    c = x[int(a * sr):int(b * sr)]
    best = None
    for L in ("ms", "en"):
        segs = list(m.transcribe(c, language=L, word_timestamps=True, beam_size=5, condition_on_previous_text=False, vad_filter=False)[0])
        segs = [s for s in segs if s.words]
        if not segs:
            continue
        lp = float(np.average([s.avg_logprob for s in segs], weights=[max(0.1, s.end - s.start) for s in segs]))
        if best is None or lp > best[0]:
            best = (lp, L, segs)
    if best is None:
        continue
    lp, L, segs = best
    for s in segs:
        ws = [dict(w=w.word.strip(), s=round(w.start + a, 2), e=round(w.end + a, 2), p=round(w.probability, 2)) for w in s.words]
        res.append(dict(s=round(s.start + a, 2), e=round(s.end + a, 2), t=s.text.strip(), lang=L, lp=round(lp, 3), nsp=round(s.no_speech_prob, 2), words=ws))
        print(f"[{s.start + a:7.2f}-{s.end + a:7.2f}] {L} {s.text.strip()}", flush=True)
    if k % 20 == 0:
        print(f"# chunk {k}/{len(chunks)} at {b:.0f}s, {time.time() - t0:.0f}s elapsed", flush=True)
json.dump(res, open(out, "w"), indent=1, ensure_ascii=False)
print("DONE", out)

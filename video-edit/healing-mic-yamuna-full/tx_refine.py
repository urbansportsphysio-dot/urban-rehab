"""Second pass for chunks choose_tx.suspicious() flags (a chunk that mixes the host's BM and the guest's English, where
both 18 s decodes translate part of it): the chunk is split again at short pauses (>= 0.2 s, pieces <= 7 s) and each
piece is decoded in ms and en, so choose_tx can pick per piece. Writes the same txe format.
usage: python tx_refine.py txe_X.json X16k.wav out.json
"""
import json, os, sys, hashlib, soundfile as sf, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from choose_tx import suspicious
from faster_whisper import WhisperModel
from faster_whisper.vad import get_speech_timestamps, VadOptions

inp, wav, out = sys.argv[1:4]
D = json.load(open(inp)); x, sr = sf.read(wav, dtype="float32")
flag = [k for k, ch in enumerate(D) if suspicious(ch)]
print(f"{len(flag)}/{len(D)} chunks to refine", flush=True)
m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
_enc, cache = m.encode, {}
def enc(f):
    k = hashlib.md5(np.ascontiguousarray(f).tobytes()).hexdigest()
    if k not in cache:
        cache.clear(); cache[k] = _enc(f)
    return cache[k]
m.encode = enc
res = []
for k, ch in enumerate(D):
    if k not in flag:
        res.append(ch); continue
    a0, b0 = ch["a"], ch["b"]; c = x[int(a0 * sr):int(b0 * sr)]
    ts = get_speech_timestamps(c, VadOptions(min_silence_duration_ms=200, speech_pad_ms=80))
    pieces = []
    for t in ts:
        a, b = a0 + t["start"] / sr, a0 + t["end"] / sr
        if pieces and b - pieces[-1][0] <= 7:
            pieces[-1][1] = b
        else:
            pieces.append([a, b])
    for a, b in pieces:
        cc = x[int(a * sr):int(b * sr)]
        if len(cc) < 0.3 * sr:
            continue
        alts = {}
        for L in ("ms", "en"):
            segs = [s for s in m.transcribe(cc, language=L, word_timestamps=True, beam_size=5, condition_on_previous_text=False, vad_filter=False)[0] if s.words]
            alts[L] = [dict(s=round(s.start + a, 2), e=round(s.end + a, 2), t=s.text.strip(), lp=round(s.avg_logprob, 3), nsp=round(s.no_speech_prob, 2),
                            words=[dict(w=w.word.strip(), s=round(w.start + a, 2), e=round(w.end + a, 2), p=round(w.probability, 2)) for w in s.words])
                       for s in segs]
        res.append(dict(a=round(a, 2), b=round(b, 2), pen=ch["pen"], pms=ch["pms"], alts=alts, refined=1))
    print(f"refined [{a0:.1f}-{b0:.1f}] into {len(pieces)} pieces", flush=True)
json.dump(res, open(out, "w"), ensure_ascii=False)
print("DONE", out)

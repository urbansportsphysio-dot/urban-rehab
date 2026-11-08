"""Re-transcribe each EDL segment (separated by 1s silence) to confirm first/last words of every cut."""
import sys, json, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
edl = json.load(open(sys.argv[1])); wav, sr = sf.read(sys.argv[2], dtype='float32')
gap = np.zeros(sr); parts = []; starts = []; t = 0.0
for s in edl['segments']:
    seg = wav[int(s['in']*sr):int(s['out']*sr)]
    starts.append((t, t+len(seg)/sr, s['id'])); parts += [seg, gap]; t += len(seg)/sr + 1.0
audio = np.concatenate(parts)
segs, _ = WhisperModel(sys.argv[3] if len(sys.argv) > 3 else 'large-v3', device='cpu', compute_type='int8').transcribe(
    audio, language=edl.get('lang', 'ms'), word_timestamps=True, beam_size=5)
words = [w for s in segs for w in s.words]
for a, b, sid in starts:
    print(f"{sid:4s} | " + ''.join(w.word for w in words if a - 0.2 <= (w.start + w.end) / 2 <= b + 0.2))

import json, sys, glob, os
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
m = WhisperModel("large-v3", device="cpu", compute_type="int8")
out = {}
for f in sorted(glob.glob(sys.argv[1] + "/*.wav")):
    k = os.path.basename(f)[:-4].split("-")[-1]
    a, _sr = sf.read(f, dtype="float32")
    segs, _ = m.transcribe(a, language="ms", word_timestamps=True, vad_filter=False, beam_size=5,
        initial_prompt="Rawatan fisioterapi untuk kecederaan ACL lutut: ultrasound therapy, electrical stimulation atau TENS, manual therapy, strengthening exercise. Pulihkan pesakit ACL. Link dekat bio untuk buat appointment.")
    ws = []
    for s in segs:
        for w in s.words: ws.append([round(w.start,2), round(w.end,2), w.word.strip(), round(w.probability,2)])
    out[k] = ws
    print(k, " ".join(w[2] for w in ws), flush=True)
json.dump(out, open(sys.argv[2], "w"), ensure_ascii=False, indent=0)

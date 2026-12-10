"""Cut the EDL audio into one film-time track and transcribe it (faster-whisper large-v3, word timestamps), so captions are
timed on the edited audio itself. usage: python film_tx.py <wav16k_dir> edl_snapped.json film_words.json"""
import json, sys
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
wd, edl, out = sys.argv[1:4]
parts = []
for s in json.load(open(edl)):
    x, sr = sf.read(f"{wd}/{s['clip']}.wav", dtype="float32")
    parts.append(x[int(round(s["in"] * sr)):int(round(s["out"] * sr))])
a = np.concatenate(parts)
m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
P = "Rawatan fisioterapi untuk kecederaan ACL lutut: ultrasound therapy, electrical stimulation atau TENS, manual therapy, strengthening exercise. Pulihkan pesakit ACL. Link dekat bio untuk buat appointment."
segs, _ = m.transcribe(a, language="ms", word_timestamps=True, vad_filter=False, beam_size=5, initial_prompt=P)
ws = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)} for sg in segs for w in sg.words]
json.dump(ws, open(out, "w"), indent=0, ensure_ascii=False)
print(" ".join(f"{w['w']}@{w['s']}{'?' if w['p'] < 0.6 else ''}" for w in ws))

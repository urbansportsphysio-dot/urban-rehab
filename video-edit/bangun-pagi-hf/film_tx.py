"""Cut the EDL audio into one film-time track and transcribe it (faster-whisper large-v3, word timestamps), so captions are
timed on the edited audio itself. usage: python film_tx.py <wav16k_dir> edl_snapped.json film_words.json"""
import json, sys
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
wd, edl, out = sys.argv[1:4]
parts = []
for s in json.load(open(edl)):
    c, a = s.get("aclip", s["clip"]), s.get("ain", s["in"])      # a segment may take its audio from another clip
    x, sr = sf.read(f"{wd}/{c}.wav", dtype="float32")
    parts.append(x[int(round(a * sr)):int(round((a + s["out"] - s["in"]) * sr))])
a = np.concatenate(parts)
m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
P = "Bangun pagi, sakit belakang, rasa tertangkap. Joint stiffness, muscle tightness, inflammation. Jangan salahkan tilam. Urban Sports and Rehab Centre."
segs, _ = m.transcribe(a, language="ms", word_timestamps=True, vad_filter=False, beam_size=5, initial_prompt=P)
ws = [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2), "p": round(w.probability, 2)} for sg in segs for w in sg.words]
json.dump(ws, open(out, "w"), indent=0, ensure_ascii=False)
print(" ".join(f"{w['w']}@{w['s']}{'?' if w['p'] < 0.6 else ''}" for w in ws))

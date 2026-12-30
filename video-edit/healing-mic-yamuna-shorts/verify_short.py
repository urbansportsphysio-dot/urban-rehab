# Re-transcribe a rendered short and show the words around every cut, so a clipped word or a repeat is easy to spot.
# usage: python verify_short.py plan.json preview.mp4 out.txt [en|ms]
import sys, json, subprocess, tempfile, os
import soundfile as sf
from faster_whisper import WhisperModel

plan, mp4, out = sys.argv[1:4]
LANG = sys.argv[4] if len(sys.argv) > 4 else "en"   # this episode is mostly English: "ms" would translate it
P = json.load(open(plan))
tmp = os.path.join(tempfile.mkdtemp(), "a.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-ac", "1", "-ar", "16000", tmp], check=True)
x, sr = sf.read(tmp, dtype="float32")
m = WhisperModel("large-v3", device="cpu", compute_type="int8", cpu_threads=4)
segs, _ = m.transcribe(x, language=LANG, word_timestamps=True, beam_size=5, vad_filter=False, condition_on_previous_text=False)
W = [(w.start, w.end, w.word.strip(), w.probability) for s in segs for w in s.words]
lines = [f"== {P['id']}  total {P['total']}s", " ".join(w[2] for w in W), ""]
for p in P["pieces"][1:]:
    t = p["t0"]
    near = [f"{w[2]}{'*' if w[3] < 0.5 else ''}" for w in W if t - 2.0 < w[0] < t + 1.6]
    lines.append(f"cut {t:6.2f} {p['cut']:9s} | " + " ".join(near))
open(out, "w").write("\n".join(lines) + "\n")
print("\n".join(lines))

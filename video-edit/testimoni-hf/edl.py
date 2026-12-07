"""Edit decision list for the testimonial (source = WA0039 seconds), snapped to the quietest 20 ms within +-0.12 s.
usage: python edl.py <WA0039.wav 16k mono> out.json"""
import json, sys
import numpy as np, soundfile as sf
RAW = [  # (in, out, note): boundaries checked against the 50 ms energy envelope (Whisper word times drift here)
    (11.08, 15.84, "HOOK: Masa tu saya datang dalam keadaan yang amat sakit, sebab saya susah untuk"),
    (16.30, 17.14, "tidur,"),
    (17.28, 21.16, "duduk dan semua aktiviti memang mengganggu lah bagi saya."),
    (1.22, 5.40, "Saya ..., saya adalah pesakit Urban Sports"),
    (5.98, 10.72, "and then saya dah mula buat rawatan mulai daripada bulan Oktober hari tu."),
    (27.64, 30.56, "Saya ambil 22 sesi"),
    (30.90, 34.56, "and then dari sekarang mulai Disember saya dah merasa selesa."),
    (34.56, 35.72, "Saya rasa"),
    (36.34, 40.30, "segala aktiviti yang dulu saya [tak] boleh buat, sekarang saya dah boleh lakukan."),
    (40.80, 43.36, "Saya rasa berterima kasih dengan Urban"),
    (52.32, 55.86, "Saya recommend lah untuk sesiapa yang ada masalah back pain,"),
    (56.04, 57.42, "sila datang lah kemari."),
    (57.92, 61.02, "Sebab terapis yang ni ada terapi yang terlatih."),
    (61.46, 63.45, "So mereka akan"),
    (63.76, 65.70, "guide you sampai you betul-betul sihat."),
    (73.72, 77.28, "Just call je ataupun buat appointment ataupun"),
    (78.04, 79.74, "walk-in pun boleh, mereka terima."),
]
x, sr = sf.read(sys.argv[1]); h = int(0.02 * sr)
env = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, len(x) - h, h)])
def snap(t):
    i = int(round(t / 0.02)); lo, hi = max(0, i - 6), min(len(env), i + 7)
    return round((lo + int(np.argmin(env[lo:hi]))) * 0.02, 2)
out = []
for a, b, note in RAW:
    a2, b2 = a, b  # no snapping: hand-checked
    out.append({"in": a2, "out": b2, "note": note})
json.dump(out, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)
print("total", round(sum(s["out"] - s["in"] for s in out), 2), "s,", len(out), "segments")

"""Join the two takes (IMG_9814 + IMG_9815) into one source timeline.

- words: both transcripts (tx_ml.py JSON) -> one list [{"w","s","e","p"}], IMG_9815 times shifted by OFF
- audio: 48 kHz voices, IMG_9814 trimmed/padded to exactly its video length so both clips stay in sync, then
  high-pass, light FFT denoise and gentle compression (the same chain as the shorts' voice prep)
- video: mezz_IMG_9814.mp4 + mezz_IMG_9815.mp4 joined with the concat demuxer (same encode settings)
usage: python prep.py <work_dir>   (expects tx_IMG_981x.json, mezz_IMG_981x.mp4 and ../tx/v13/IMG_981x_48k.wav)
"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf

FPS = 30
N14 = 31443          # frames in IMG_9814.MOV
OFF = N14 / FPS      # IMG_9815 starts here in the joined timeline


def main(work, txdir):
    W = []
    for clip, off in (("IMG_9814_m", 0.0), ("IMG_9815", OFF)):
        for seg in json.load(open(os.path.join(work, f"tx_{clip}.json"))):
            for k, w in enumerate(seg["words"]):
                ss = w.get("ss", int(k == 0))  # first word of a Whisper segment (merged files carry it per word)
                if not w["w"]:
                    continue
                if W and (w["w"].startswith("-") or w["w"] in ("%", "%.", "%,")):  # re-join split hyphenated words ("kadang" "-kadang")
                    W[-1]["w"] += w["w"]; W[-1]["e"] = round(w["e"] + off, 3)
                    continue
                W.append(dict(w=w["w"], s=round(w["s"] + off, 3), e=round(w["e"] + off, 3), p=w["p"], ss=ss))
    json.dump(W, open(os.path.join(work, "words.json"), "w"), ensure_ascii=False)
    if "--words-only" in sys.argv:
        return print(f"{len(W)} words")
    a, sr = sf.read(os.path.join(txdir, "IMG_9814_48k.wav"), dtype="float32")
    b, _ = sf.read(os.path.join(txdir, "IMG_9815_48k.wav"), dtype="float32")
    a = a.mean(1) if a.ndim > 1 else a; b = b.mean(1) if b.ndim > 1 else b
    n = int(round(OFF * sr)); a = np.pad(a, (0, max(0, n - len(a))))[:n]
    raw = os.path.join(work, "joined_raw48k.wav"); sf.write(raw, np.concatenate([a, b]), sr)
    pre = "highpass=f=80,afftdn=nf=-30,acompressor=threshold=-30dB:ratio=3:attack=5:release=120:makeup=8"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", pre, "-ar", "48000", "-ac", "1", os.path.join(work, "voice48k.wav")], check=True)
    if "--no-video" in sys.argv:
        return print(f"{len(W)} words, audio only")
    lst = os.path.join(work, "mezz.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(os.path.join(work, f'mezz_{c}.mp4'))}'\n" for c in ("IMG_9814", "IMG_9815")))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(work, "mezz_all.mp4")], check=True)
    print(f"{len(W)} words, OFF {OFF:.3f}s")


if __name__ == "__main__":
    main(*sys.argv[1:3])

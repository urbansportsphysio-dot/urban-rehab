"""Join the six takes (IMG_0126, 0127, 0128, 0129, 0130, 0132) into one source timeline.

- words: the per-clip transcripts (tx17d.py JSON) -> one list [{"w","s","e","p","ss"}], each clip shifted by its offset
- audio: 48 kHz voice of every clip, trimmed/padded to exactly its mezzanine length so all clips stay in sync, then
  high-pass, light FFT denoise and gentle compression (same chain as the Amirul full episode)
- video: the mezzanines joined with the concat demuxer (same encode settings)
- offsets.json: clip -> start time on the joined timeline
usage: python prep.py <work_dir> <originals_dir> [--words-only] [--no-video]
"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf

FPS = 30
CLIPS = ["IMG_0126", "IMG_0127", "IMG_0128", "IMG_0129", "IMG_0130", "IMG_0132"]


def nframes(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets",
                          "-of", "csv=p=0", path], capture_output=True, text=True, check=True).stdout
    return int(out.strip())


def main(work, orig):
    op = os.path.join(work, "offsets.json")
    if os.path.exists(op):  # written once while the per-clip mezzanines existed (they are deleted after joining)
        offs = json.load(open(op)); t = nframes(os.path.join(work, "mezz_all.mp4")) / FPS
    else:
        offs, t = {}, 0.0
        for c in CLIPS:
            offs[c] = round(t, 4); t += nframes(os.path.join(work, f"mezz_{c}.mp4")) / FPS
        json.dump(offs, open(op, "w"), indent=1)
    W = []
    for c in CLIPS:
        off = offs[c]
        for seg in json.load(open(os.path.join(work, f"tx_{c}.json"))):
            for k, w in enumerate(seg["words"]):
                if not w["w"]:
                    continue
                if W and (w["w"].startswith("-") or w["w"] in ("%", "%.", "%,")):
                    W[-1]["w"] += w["w"]; W[-1]["e"] = round(w["e"] + off, 3)
                    continue
                W.append(dict(w=w["w"], s=round(w["s"] + off, 3), e=round(w["e"] + off, 3), p=w["p"], ss=int(k == 0), lang=seg.get("lang", "")))
    json.dump(W, open(os.path.join(work, "words.json"), "w"), ensure_ascii=False)
    if "--words-only" in sys.argv:
        return print(f"{len(W)} words", offs)
    parts = []
    for i, c in enumerate(CLIPS):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(orig, f"{c}.MOV"), "-vn", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        a = np.frombuffer(raw, np.float32)
        n = int(round(((offs[CLIPS[i + 1]] if i + 1 < len(CLIPS) else t) - offs[c]) * 48000))
        parts.append(np.pad(a, (0, max(0, n - len(a))))[:n])
    rawp = os.path.join(work, "joined_raw48k.wav"); sf.write(rawp, np.concatenate(parts), 48000)
    pre = "highpass=f=80,afftdn=nf=-30,acompressor=threshold=-30dB:ratio=3:attack=5:release=120:makeup=8"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", rawp, "-af", pre, "-ar", "48000", "-ac", "1", os.path.join(work, "voice48k.wav")], check=True)
    os.remove(rawp)
    if "--no-video" in sys.argv:
        return print(f"{len(W)} words, audio only", offs)
    if os.path.exists(os.path.join(work, "mezz_all.mp4")):
        return print(f"{len(W)} words (mezz_all.mp4 already joined)", offs)
    lst = os.path.join(work, "mezz.txt")
    open(lst, "w").write("".join(f"file '{os.path.abspath(os.path.join(work, f'mezz_{c}.mp4'))}'\n" for c in CLIPS))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(work, "mezz_all.mp4")], check=True)
    print(f"{len(W)} words", offs)


if __name__ == "__main__":
    main(*sys.argv[1:3])

"""Voice track for the Yamuna episode with less room echo (client, 29 Dec: "kurangkan bunyi bergema, suara lebih jelas").

Per take: 48 kHz mono from the original .MOV -> WPE dereverberation (nara_wpe, single channel, STFT 1024/256, taps 12,
delay 3, 3 iterations; 40 s blocks with 2 s crossfades) -> late-reverb spectral suppression (late_reverb.py; RT60 0.8 s,
floor -12 dB for the iPhone-mic takes 0126-0130, RT60 0.4 s / floor -6 dB for the drier 0132) -> level matched to the raw
take -> joined, trimmed/padded to each take's video length (offsets.json) -> ffmpeg chain: high-pass 90 Hz, light FFT
denoise, EQ (-3 dB at 300 Hz mud, +3 dB presence at 3.2 kHz, +1.5 dB air shelf at 8 kHz), the same gentle compression
as before. Tail-drop proxy on 40 s excerpts (level 60-200 ms after a word ends): 7.0 -> 8.9 dB (0126), 7.5 -> 9.4 dB (0128).
usage: python clean_voice.py <work_dir> <originals_dir> <out.wav> [--test START DUR]
"""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from nara_wpe.wpe import wpe
from nara_wpe.utils import stft, istft
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from late_reverb import suppress

SR, BLOCK, XF = 48000, 40.0, 2.0
CLIPS = ["IMG_0126", "IMG_0127", "IMG_0128", "IMG_0129", "IMG_0130", "IMG_0132"]
CHAIN = ("highpass=f=90,afftdn=nf=-30,"
         "equalizer=f=300:t=q:w=1.0:g=-3,equalizer=f=3200:t=q:w=1.2:g=3,highshelf=f=8000:g=1.5,"
         "acompressor=threshold=-30dB:ratio=3:attack=5:release=120:makeup=8")
LATE = {"IMG_0132": dict(rt60=0.4, floor_db=-6.0)}
LATE_DEFAULT = dict(rt60=0.8, floor_db=-12.0)


def dereverb(x):
    S = stft(x, size=1024, shift=256)                  # (frames, bins)
    Y = S.T[:, None, :]                                # (bins, channels=1, frames)
    Z = wpe(Y, taps=12, delay=3, iterations=3, statistics_mode="full")
    return istft(Z[:, 0, :].T, size=1024, shift=256)[:len(x)]


def blockwise(x):
    n, b, f = len(x), int(BLOCK * SR), int(XF * SR)
    if n <= b:
        return dereverb(x).astype(np.float32)
    out, w = np.zeros(n, np.float64), np.zeros(n, np.float64)
    ramp = np.linspace(0, 1, f)
    s = 0
    while s < n:
        e = min(n, s + b)
        y = dereverb(x[s:e]); win = np.ones(e - s)
        if s > 0:
            win[:f] = ramp
        if e < n:
            win[-f:] = ramp[::-1]
        out[s:e] += y * win; w[s:e] += win
        if e == n:
            break
        s = e - f
    return (out / np.maximum(w, 1e-6)).astype(np.float32)


def process(x, clip):
    y = suppress(blockwise(x), SR, **LATE.get(clip, LATE_DEFAULT))
    lv = lambda v: np.sqrt(np.mean(np.sort(v[: len(v) // 960 * 960].reshape(-1, 960) ** 2, axis=None)[-len(v) // 3:]) + 1e-12)
    return (y * lv(x) / lv(y)).astype(np.float32)   # same speech level as the raw take


def load(orig, clip, ss=None, dur=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss), "-t", str(dur)] if ss is not None else []) + \
          ["-i", os.path.join(orig, f"{clip}.MOV"), "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def main(work, orig, out):
    raw = out.replace(".wav", "_wpe_raw.wav")
    if "--test" in sys.argv:
        k = sys.argv.index("--test"); t0, d = float(sys.argv[k + 1]), float(sys.argv[k + 2])
        offs = json.load(open(os.path.join(work, "offsets.json")))
        clip = max((c for c in CLIPS if offs[c] <= t0), key=lambda c: offs[c])
        x = load(orig, clip, t0 - offs[clip], d)
        sf.write(out.replace(".wav", "_before.wav"), x, SR)
        y = process(x, clip)
    else:
        offs = json.load(open(os.path.join(work, "offsets.json")))
        total = sf.info(os.path.join(work, "voice48k.wav")).frames / SR
        parts = []
        for i, c in enumerate(CLIPS):
            x = load(orig, c)
            n = int(round(((offs[CLIPS[i + 1]] if i + 1 < len(CLIPS) else total) - offs[c]) * SR))
            x = np.pad(x, (0, max(0, n - len(x))))[:n]
            parts.append(process(x, c)); print("dereverb", c, flush=True)
        y = np.concatenate(parts)
    y = np.clip(y, -1, 1)
    sf.write(raw, y, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", CHAIN, "-ar", str(SR), "-ac", "1", out], check=True)
    print("wrote", out)


if __name__ == "__main__":
    main(*sys.argv[1:4])

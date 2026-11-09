"""Stage 1+2: build the edited voice track from edl.json, then transcribe it.

usage: python build_audio.py <raw_dir> <build_dir> [--no-transcribe]
writes  build/timeline.json  (output-frame ranges of every A-roll segment)
        build/voice.wav      (48 kHz mono, frame-quantised so A/V stay in sync)
        build/words.json     (word timestamps on the OUTPUT timeline, large-v3)
"""
import json, os, subprocess, sys
import numpy as np

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
FADE = int(0.012 * SR)  # 12 ms de-click fade at every cut


def load_audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def main(raw_dir, build_dir, transcribe=True):
    os.makedirs(build_dir, exist_ok=True)
    edl = json.load(open(os.path.join(HERE, "edl.json")))
    fps = edl["fps"]
    src = load_audio(os.path.join(raw_dir, edl["aroll"]))
    pieces, timeline, frame = [], [], 0
    ramp = np.linspace(0, 1, FADE, dtype=np.float32)
    for s in edl["segments"]:
        n = round((s["out"] - s["in"]) * fps)
        a0 = int(round(s["in"] * SR))
        seg = src[a0:a0 + int(round(n / fps * SR))].copy()
        seg[:FADE] *= ramp
        seg[-FADE:] *= ramp[::-1]
        pieces.append(seg)
        timeline.append({"id": s["id"], "src_in": s["in"], "frames": n, "out_start": frame / fps,
                         "out_end": (frame + n) / fps, "start_frame": frame})
        frame += n
    voice = np.concatenate(pieces)
    import soundfile as sf
    sf.write(os.path.join(build_dir, "voice.wav"), voice, SR)
    json.dump({"fps": fps, "frames": frame, "segments": timeline}, open(os.path.join(build_dir, "timeline.json"), "w"), indent=1)
    print(f"voice: {frame / fps:.2f}s, {len(timeline)} segments")
    if not transcribe:
        return
    from faster_whisper import WhisperModel
    m = WhisperModel("large-v3", device="cpu", compute_type="int8")
    from scipy.signal import resample_poly
    v16 = resample_poly(voice, 16000, SR).astype(np.float32)
    segs, _ = m.transcribe(v16, language=edl.get("lang", "ms"), word_timestamps=True, beam_size=5)
    words = [{"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)} for sg in segs for w in sg.words]
    json.dump(words, open(os.path.join(build_dir, "words.json"), "w"), ensure_ascii=False, indent=0)
    for i, w in enumerate(words):
        print(f"{i:3d} {w['s']:6.2f}-{w['e']:6.2f} {w['w']}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], "--no-transcribe" not in sys.argv)

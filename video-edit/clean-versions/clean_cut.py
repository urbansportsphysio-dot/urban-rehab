"""Clean ("raw") version of a finished edit: same cut as the final, but only the camera footage and the voice.
No graphics, captions, logo, B-roll, zoom, colour grade, music, SFX or end card.

usage: python clean_cut.py <spec.json> <out.mp4>
spec.json: {"video": path, "v_off": s, "audio": path (default = video), "a_off": s,
            "segments": [{"in": source seconds, "n": frames @30fps}, ...]}
  the video file is read at (in - v_off), the audio file at (in - a_off).
Output: 1080x1920 30 fps H.264 CRF 16, AAC 192k, loudness -14 LUFS.
"""
import json, os, subprocess, sys, tempfile
import numpy as np
import soundfile as sf

FPS, SR, W, H = 30, 48000, 1080, 1920


def main(spec_path, out):
    spec = json.load(open(spec_path))
    vid, voff = spec["video"], spec.get("v_off", 0.0)
    aud, aoff = spec.get("audio", vid), spec.get("a_off", 0.0)
    segs = spec["segments"]
    tmp = tempfile.mkdtemp(prefix="clean_", dir=os.path.dirname(os.path.abspath(out)))
    # ---- video: each segment encoded with identical settings, then stream-copied together
    parts = []
    for k, s in enumerate(segs):
        p = os.path.join(tmp, f"v{k:03d}.mp4"); parts.append(p)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(s['in'] - voff - 1.0, 0):.3f}", "-i", vid,
                        "-ss", f"{min(1.0, s['in'] - voff):.3f}", "-an",
                        "-vf", f"fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1", "-frames:v", str(s["n"]),
                        "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), p], check=True)
    lst = os.path.join(tmp, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    vcat = os.path.join(tmp, "video.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vcat], check=True)
    # ---- audio: same segments, 10 ms fades at every cut
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", aud, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    total = sum(s["n"] for s in segs)
    mix = np.zeros(int(round(total / FPS * SR)) + SR, np.float32)
    fade = int(0.01 * SR); ramp = np.linspace(0, 1, fade, dtype=np.float32); f = 0
    for s in segs:
        i0 = int(round((s["in"] - aoff) * SR)); n = int(round(s["n"] / FPS * SR))
        p = a[i0:i0 + n].copy()
        p[:fade] *= ramp; p[-fade:] *= ramp[::-1]
        o = int(round(f / FPS * SR)); mix[o:o + len(p)] += p; f += s["n"]
    mix = mix[:int(round(total / FPS * SR))]
    wav = os.path.join(tmp, "voice.wav"); sf.write(wav, np.stack([mix, mix], 1), SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vcat, "-i", wav, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", str(SR),
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    for p in parts + [lst, vcat, wav]:
        os.remove(p)
    os.rmdir(tmp)
    print("wrote", out, f"{total / FPS:.2f}s", len(segs), "segments")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

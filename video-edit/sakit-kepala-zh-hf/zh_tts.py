"""Mandarin TTS: misaki[zh] G2P (jieba + pypinyin, proper tones) -> Kokoro-82M onnx.
usage: zh_tts.py <voice> <speed> <out.wav> <text>"""
import sys, soundfile as sf
from kokoro_onnx import Kokoro
from misaki import zh
voice, speed, out, text = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4]
g2p = zh.ZHG2P()
r = g2p(text); ph = r[0] if isinstance(r, tuple) else r
k = Kokoro("/root/.cache/hyperframes/tts/models/kokoro-v1.0.onnx", "/root/.cache/hyperframes/tts/voices/voices-v1.0.bin")
audio, sr = k.create(ph, voice=voice, speed=speed, is_phonemes=True)
sf.write(out, audio, sr)
print(out, round(len(audio) / sr, 2), "s |", ph)

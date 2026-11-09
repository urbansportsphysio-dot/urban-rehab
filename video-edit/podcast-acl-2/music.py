"""Procedural background music: warm, uplifting pop bed (96 BPM, C major), no licence needed.

Arrangement is driven by the edit:
  0 .. drop_t      "before" section: dark filtered pad on Am -> F only (tension)
  drop_t .. end    full groove: C - G - Am - F loop (pad, pluck arp, bass, drums)
  last 1.6 s       fade out
The beat grid is anchored so a downbeat lands exactly on drop_t (hook -> story flash).
"""
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
BPM = 96
BEAT = 60 / BPM
BAR = 4 * BEAT
rng = np.random.default_rng(11)

NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12)


# chord = (root, [chord tones as (note, octave)])
CHORDS = {
    "C": ("C", [("C", 3), ("G", 3), ("E", 4), ("B", 4)]),
    "G": ("G", [("G", 2), ("D", 3), ("B", 3), ("D", 4)]),
    "Am": ("A", [("A", 2), ("E", 3), ("C", 4), ("G", 4)]),
    "F": ("F", [("F", 2), ("C", 3), ("A", 3), ("E", 4)]),
}
ARP = {  # pluck pattern per chord (octave 4/5)
    "C": [("C", 5), ("E", 5), ("G", 5), ("E", 5)],
    "G": [("B", 4), ("D", 5), ("G", 5), ("D", 5)],
    "Am": [("A", 4), ("C", 5), ("E", 5), ("C", 5)],
    "F": [("A", 4), ("C", 5), ("F", 5), ("C", 5)],
}


def add(buf, sig, t0):
    i = int(t0 * SR)
    if i >= len(buf) or i + len(sig) <= 0:
        return
    if i < 0:
        sig, i = sig[-i:], 0
    n = min(len(sig), len(buf) - i)
    buf[i:i + n] += sig[:n]


def saw(f, dur, detune_cents=(-7, 0, 7)):
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros_like(t)
    for c in detune_cents:
        ff = f * 2 ** (c / 1200)
        for k in range(1, int(min(24, 7000 / ff)) + 1):
            out += np.sin(2 * np.pi * k * ff * t + rng.uniform(0, 6.28)) / k
    return out / len(detune_cents)


def adsr(n, a, r):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na)
    e[-nr:] *= np.linspace(1, 0, nr)
    return e


def pad_chord(chord, dur):
    _, tones = CHORDS[chord]
    sig = sum(saw(hz(n, o), dur + 0.6) for n, o in tones)
    return sig * adsr(len(sig), 0.35, 0.7)


def pluck(f, dur=0.5):
    t = np.arange(int(dur * SR)) / SR
    x = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) + 0.12 * np.sin(6 * np.pi * f * t))
    return x * np.exp(-t / 0.16) * np.minimum(t / 0.003, 1)


def bass(f, dur):
    t = np.arange(int(dur * SR)) / SR
    x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    return x * adsr(len(t), 0.01, 0.08) * np.exp(-t / 1.2)


def kick():
    t = np.arange(int(0.35 * SR)) / SR
    f = 48 + 90 * np.exp(-t / 0.035)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.13)


def snare():
    t = np.arange(int(0.25 * SR)) / SR
    n = sosfilt(butter(2, [1200, 6000], btype="band", fs=SR, output="sos"), rng.standard_normal(len(t)))
    return (n * np.exp(-t / 0.07) + 0.4 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.05))


def hat():
    t = np.arange(int(0.06 * SR)) / SR
    n = sosfilt(butter(2, 7000, btype="high", fs=SR, output="sos"), rng.standard_normal(len(t)))
    return n * np.exp(-t / 0.018)


def lowpass(x, fc):
    return sosfilt(butter(2, fc, btype="low", fs=SR, output="sos"), x)


def generate(total, drop_t):
    n = int(total * SR) + SR
    pad_dark, pad, arp, bs, drums = (np.zeros(n) for _ in range(5))
    K, S, Hh = kick(), snare(), hat()

    # "before" section: 2 bars ending exactly at drop_t
    t = drop_t - 2 * BAR
    for ch in ["Am", "F"]:
        add(pad_dark, pad_chord(ch, BAR), max(t, 0) if t < 0 else t)
        t += BAR
    # main loop
    prog = ["C", "G", "Am", "F"]
    t, i = drop_t, 0
    while t < total:
        ch = prog[i % 4]
        add(pad, pad_chord(ch, BAR), t)
        root = CHORDS[ch][0]
        add(bs, bass(hz(root, 2), BEAT * 1.5), t)
        add(bs, bass(hz(root, 2), BEAT * 0.5), t + BEAT * 1.5)
        add(bs, bass(hz(root, 2), BEAT * 1.5), t + BEAT * 2)
        for s in range(8):  # 8th-note arp
            nn, oo = ARP[ch][s % 4]
            add(arp, pluck(hz(nn, oo)) * (1.0 if s % 2 == 0 else 0.7), t + s * BEAT / 2)
        for b in range(4):
            if b in (0, 2):
                add(drums, K * 0.9, t + b * BEAT)
            if b in (1, 3):
                add(drums, S * 0.35, t + b * BEAT)
            add(drums, Hh * 0.12, t + b * BEAT)
            add(drums, Hh * 0.22, t + b * BEAT + BEAT / 2)
        add(drums, K * 0.5, t + 2.5 * BEAT)
        t += BAR
        i += 1

    # simple 3/8-beat echo on the arp
    d = int(0.375 * BEAT * 2 * SR)
    echo = np.zeros(n)
    echo[d:] += arp[:-d] * 0.32
    echo[2 * d:] += arp[:-2 * d] * 0.12
    arp = lowpass(arp + echo, 5000)

    mix = (lowpass(pad_dark, 650) * 0.30 + lowpass(pad, 1700) * 0.22 + arp * 0.16
           + lowpass(bs, 400) * 0.40 + drums * 0.45)
    # gentle side-chain pump from the kick grid
    mix = np.tanh(mix * 1.2)
    mix = mix[:int(total * SR)]
    fo = int(1.6 * SR)
    mix[-fo:] *= np.linspace(1, 0, fo) ** 1.5
    fi = int(0.4 * SR)
    mix[:fi] *= np.linspace(0, 1, fi)
    return (mix / (np.max(np.abs(mix)) + 1e-9)).astype(np.float32)


def duck(music, voice, floor_db=-9.0, attack=0.03, release=0.35):
    """Lower the music while the voice is talking (envelope follower side-chain)."""
    hop = int(0.01 * SR)
    v = np.zeros(len(music))
    v[:len(voice)] = np.abs(voice[:len(music)])
    frames = v[: len(v) // hop * hop].reshape(-1, hop).max(axis=1)
    thr = 0.05 * (np.max(frames) + 1e-9)
    active = (frames > thr).astype(float)
    env = np.zeros_like(active)
    a, r = np.exp(-0.01 / attack), np.exp(-0.01 / release)
    g = 0.0
    for i, x in enumerate(active):
        g = a * g + (1 - a) * x if x > g else r * g + (1 - r) * x
        env[i] = g
    gain = 10 ** (floor_db * env / 20)
    gain = np.repeat(gain, hop)
    gain = np.pad(gain, (0, len(music) - len(gain)), constant_values=gain[-1] if len(gain) else 1)
    return music * gain

"""Procedural comedy-skit bed (no licence needed): bouncy, playful, swung 8ths at 118 BPM in F major.
Marimba motif + pizzicato bass + finger snaps + shaker over I-vi-ii-V (F Dm Gm C7).
Arrangement follows the edit:
  0 .. break_t        groove
  break_t .. punch_t  stop (suspense before the punchline), only a soft tick on the beats
  punch_t             "ta-da" brass stab + cymbal
  punch_t+0.5 .. end  groove back for the outro / end card, 1.6 s fade
"""
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
BPM = 118
BEAT = 60 / BPM
BAR = 4 * BEAT
SWING = 0.62  # off-beat 8th lands at 62 % of the beat
rng = np.random.default_rng(7)
NOTE = {"C": 0, "Db": 1, "D": 2, "Eb": 3, "E": 4, "F": 5, "G": 7, "A": 9, "Bb": 10, "B": 11}


def hz(n, o):
    return 440.0 * 2 ** ((NOTE[n] + 12 * (o + 1) - 69) / 12)


PROG = [("F", [("F", 4), ("A", 4), ("C", 5), ("F", 5)]), ("D", [("D", 4), ("F", 4), ("A", 4), ("D", 5)]),
        ("G", [("G", 4), ("Bb", 4), ("D", 5), ("G", 5)]), ("C", [("C", 4), ("E", 4), ("G", 4), ("Bb", 4)])]
# motif per bar: (8th-step 0..7, chord-tone index, velocity); rests make it bouncy
MOTIF = [[(0, 0, 1.0), (1, 2, 0.6), (2, 1, 0.8), (4, 3, 0.9), (5, 2, 0.6), (7, 1, 0.7)],
         [(0, 3, 1.0), (2, 2, 0.8), (3, 1, 0.6), (4, 0, 0.9), (6, 1, 0.8)]]


def add(buf, sig, t0):
    i = int(round(t0 * SR))
    if i < 0:
        sig, i = sig[-i:], 0
    n = min(len(sig), len(buf) - i)
    if n > 0:
        buf[i:i + n] += sig[:n]


def filt(x, fc, kind="low"):
    return sosfilt(butter(2, fc, btype=kind, fs=SR, output="sos"), x)


def marimba(f, dur=0.45):
    t = np.arange(int(dur * SR)) / SR
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + 0.35 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30)
    s += 0.08 * np.sin(2 * np.pi * 10 * f * t) * np.exp(-t * 60)
    s[:48] *= np.linspace(0, 1, 48)
    return s


def pizz(f, dur=0.32):
    t = np.arange(int(dur * SR)) / SR
    s = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * 2 * f * t) + 0.15 * np.sin(2 * np.pi * 3 * f * t)) * np.exp(-t * 11)
    s[:96] *= np.linspace(0, 1, 96)
    return s


def snap():
    n = int(0.06 * SR); t = np.arange(n) / SR
    return filt(rng.standard_normal(n), 2500, "high") * np.exp(-t * 90)


def shaker():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return filt(rng.standard_normal(n), 6000, "high") * np.exp(-t * 70) * np.minimum(1, t * 400)


def kick():
    n = int(0.25 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (45 + 70 * np.exp(-t * 35)) * t) * np.exp(-t * 14)


def tick():
    n = int(0.03 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 200)


def stab(dur=0.9):
    t = np.arange(int(dur * SR)) / SR; s = np.zeros_like(t)
    for n, o in (("F", 3), ("C", 4), ("F", 4), ("A", 4), ("C", 5)):
        f = hz(n, o)
        for c in (-8, 0, 8):
            ff = f * 2 ** (c / 1200)
            for k in range(1, int(min(16, 6000 / ff)) + 1):
                s += np.sin(2 * np.pi * k * ff * t + rng.uniform(0, 6.28)) / k
    env = np.minimum(1, t / 0.012) * np.exp(-t * 2.6)
    s = filt(s * env, 3200)
    n = len(t); cym = filt(rng.standard_normal(n), 5000, "high") * np.exp(-t * 4) * 0.5
    return s / np.max(np.abs(s)) + cym


def groove(n, t_from, t_to, anchor):
    """groove between t_from and t_to; bar grid anchored on `anchor`"""
    mar, bas, perc = np.zeros(n), np.zeros(n), np.zeros(n)
    K, Sn, Sh = kick(), snap(), shaker()
    b0 = anchor - BAR * np.ceil((anchor - t_from) / BAR)
    t, i = b0, int(round((b0 - anchor) / BAR)) % 4
    def step(k):  # swung 8th position inside a bar
        return (k // 2) * BEAT + (SWING * BEAT if k % 2 else 0)
    while t < t_to:
        root, tones = PROG[i % 4]
        for k, ti, v in MOTIF[i % 2]:
            tt = t + step(k)
            if t_from <= tt < t_to:
                n_, o_ = tones[ti]; add(mar, marimba(hz(n_, o_ + 1)) * v, tt)
        for k, oct_ in ((0, 2), (3, 2), (4, 2), (6, 3)):  # bouncy bass: root, pickup, root, octave
            tt = t + step(k)
            if t_from <= tt < t_to:
                add(bas, pizz(hz(root, oct_)) * (0.8 if k in (3, 6) else 1.0), tt)
        for b in range(4):
            tt = t + b * BEAT
            if t_from <= tt < t_to:
                if b in (0, 2):
                    add(perc, K * 0.7, tt)
                if b in (1, 3):
                    add(perc, Sn * 0.55, tt)
                add(perc, Sh * 0.18, tt); add(perc, Sh * 0.28, tt + SWING * BEAT)
        t += BAR; i += 1
    return filt(mar, 6000) * 0.30 + filt(bas, 900) * 0.45 + perc * 0.5


def generate(total, break_t, punch_t):
    """music bed without the stab (the renderer adds stab() un-ducked at punch_t)"""
    n = int(total * SR) + SR
    resume = punch_t + 0.5
    g1 = groove(n, 0.0, break_t, break_t); g2 = groove(n, resume, total, resume)
    i0, i1 = int((break_t - 0.08) * SR), int(break_t * SR)
    g1[i0:i1] *= np.linspace(1, 0, i1 - i0); g1[i1:] = 0
    j0, j1 = int(resume * SR), int((resume + 0.15) * SR)
    g2[j0:j1] *= np.linspace(0, 1, j1 - j0)
    mix = g1 + g2
    t = break_t + BEAT * 0.5
    while t < punch_t - 0.15:  # suspense: clock ticks only
        add(mix, tick() * 0.25, t); t += BEAT
    mix = np.tanh(mix * 1.1)[:int(total * SR)]
    fo = int(1.6 * SR); mix[-fo:] *= np.linspace(1, 0, fo) ** 1.5
    return (mix / (np.max(np.abs(mix)) + 1e-9)).astype(np.float32)

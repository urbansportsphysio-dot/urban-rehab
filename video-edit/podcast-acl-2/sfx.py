"""Synthesised sound effects (no external SFX library needed).

Every function returns a mono float32 numpy array at SR. Levels are peak ~0.9;
the mixer in pipeline.py sets the final gain per cue.
"""
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
_rng = np.random.default_rng(7)


def _t(dur):
    return np.arange(int(dur * SR)) / SR


def _norm(x, peak=0.9):
    m = np.max(np.abs(x)) or 1.0
    return (x / m * peak).astype(np.float32)


def _sweep_bandpass(noise, f_start, f_end, q=1.2, block=512):
    """Band-pass noise with a centre frequency that glides f_start -> f_end."""
    out = np.zeros_like(noise)
    n = len(noise)
    for i in range(0, n, block):
        frac = i / max(n - 1, 1)
        fc = f_start * (f_end / f_start) ** frac
        lo, hi = fc / (1 + 1 / q), min(fc * (1 + 1 / q), SR / 2 - 100)
        sos = butter(2, [lo, hi], btype="band", fs=SR, output="sos")
        seg = noise[max(0, i - block):i + block]
        y = sosfilt(sos, seg)
        out[i:i + block] = y[-len(noise[i:i + block]):]
    return out


def whoosh(dur=0.45, f0=350, f1=3200, peak_at=0.65):
    t = _t(dur)
    x = _sweep_bandpass(_rng.standard_normal(len(t)), f0, f1)
    env = np.where(t < dur * peak_at, (t / (dur * peak_at)) ** 2,
                   np.exp(-(t - dur * peak_at) / (dur * 0.12)))
    return _norm(x * env)


def swoosh_short():
    return whoosh(0.28, 600, 4000, 0.55)


def pop(f0=420, f1=1150):
    t = _t(0.12)
    f = f0 + (f1 - f0) * np.minimum(t / 0.035, 1)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t / 0.035)
    click = _rng.standard_normal(len(t)) * np.exp(-t / 0.003) * 0.3
    return _norm(x + click)


def tick():
    t = _t(0.06)
    x = np.sin(2 * np.pi * 2200 * t) * np.exp(-t / 0.012) + np.sin(2 * np.pi * 3300 * t) * np.exp(-t / 0.008) * 0.5
    return _norm(x, 0.8)


def ding(base=1318.5):
    t = _t(1.4)
    partials = [(1, 1.0, 0.9), (2.0, 0.35, 0.5), (2.76, 0.25, 0.35), (1.5, 0.3, 0.6), (4.07, 0.1, 0.2)]
    x = sum(a * np.sin(2 * np.pi * base * r * t) * np.exp(-t / d) for r, a, d in partials)
    x *= np.minimum(t / 0.004, 1)
    return _norm(x, 0.8)


def impact():
    t = _t(0.9)
    f = 38 + 70 * np.exp(-t / 0.08)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.28)
    sos = butter(2, 2500, btype="low", fs=SR, output="sos")
    crack = sosfilt(sos, _rng.standard_normal(len(t))) * np.exp(-t / 0.025) * 0.8
    return _norm(np.tanh(1.6 * (body + crack)))


def riser(dur=0.9):
    t = _t(dur)
    x = _sweep_bandpass(_rng.standard_normal(len(t)), 300, 6000, q=2.0)
    tone = np.sin(2 * np.pi * np.cumsum(220 + 660 * (t / dur) ** 2) / SR) * 0.25
    env = (t / dur) ** 2.2
    return _norm((x + tone) * env)


def sparkle():
    t = _t(0.7)
    x = np.zeros_like(t)
    for i, f in enumerate([2093, 2637, 3136, 4186]):
        st = int(i * 0.06 * SR)
        tt = t[: len(t) - st]
        x[st:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.18) * (0.9 - i * 0.12)
    return _norm(x, 0.7)


BANK = {
    "whoosh": whoosh,
    "swoosh": swoosh_short,
    "pop": pop,
    "tick": tick,
    "ding": ding,
    "impact": impact,
    "riser": riser,
    "sparkle": sparkle,
}

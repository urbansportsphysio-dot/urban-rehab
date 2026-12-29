"""Late-reverberation suppression (Lebart et al. 2001 / Habets): the late reverb power spectrum is predicted as the
power spectrum T_d earlier, decayed by the room's exponential decay exp(-2*delta*T_d), delta = 3 ln10 / RT60, and
removed with a smoothed spectral gain that never goes below FLOOR (no 'underwater' artefacts on the voice).
"""
import numpy as np
from scipy.signal import stft, istft


def suppress(x, sr, rt60=0.5, td=0.06, floor_db=-10.0, alpha=1.0, nper=1024, hop=256):
    f, t, Z = stft(x, sr, nperseg=nper, noverlap=nper - hop)
    P = np.abs(Z) ** 2
    # recursive smoothing of the power spectrum (about 20 ms)
    Ps = P.copy()
    for k in range(1, P.shape[1]):
        Ps[:, k] = 0.6 * Ps[:, k - 1] + 0.4 * P[:, k]
    d = max(1, int(round(td * sr / hop)))
    delta = 3 * np.log(10) / rt60
    late = np.zeros_like(Ps); late[:, d:] = np.exp(-2 * delta * td) * Ps[:, :-d]
    g = np.maximum(10 ** (floor_db / 20), 1 - alpha * late / np.maximum(Ps, 1e-12))
    g = np.sqrt(np.clip(g, 0, 1)) if False else g
    # smooth the gain a little over time and frequency (less musical noise)
    from scipy.ndimage import uniform_filter
    g = uniform_filter(g, size=(3, 3))
    _, y = istft(Z * g, sr, nperseg=nper, noverlap=nper - hop)
    return y[:len(x)].astype(np.float32)

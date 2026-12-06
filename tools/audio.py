"""音效與背景音樂合成（全部原創）。Scratch 用 WAV：單聲道 22050Hz。"""
import numpy as np
from scipy.io import wavfile

SR = 22050


def save_wav(path, sig):
    sig = np.asarray(sig, dtype=float)
    sig = sig / (np.max(np.abs(sig)) or 1) * 0.85
    wavfile.write(path, SR, (sig * 32767).astype(np.int16))
    return path


def _sweep(f0, f1, dur, square=False):
    t = np.arange(int(dur * SR)) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    w = np.sign(np.sin(ph)) * 0.5 if square else np.sin(ph)
    return w * np.exp(-t * 6 / dur)


def sfx(kind):
    """常用音效：pew 咻（射擊）、pop 啵（打中）、hurt 咚（受傷）、ding 叮（加分）、sad 失敗。"""
    rng = np.random.default_rng(1)
    if kind == "pew":
        return _sweep(1500, 500, 0.14) + 0.3 * _sweep(3000, 1000, 0.14)
    if kind == "pop":
        t = np.arange(int(0.18 * SR)) / SR
        return _sweep(900, 200, 0.18) + 0.5 * rng.standard_normal(len(t)) * np.exp(-t * 40)
    if kind == "hurt":
        return _sweep(260, 70, 0.3, True) + 0.6 * _sweep(180, 60, 0.3)
    if kind == "ding":
        t = np.arange(int(0.5 * SR)) / SR
        return (np.sin(2 * np.pi * 1318 * t) * np.exp(-t * 7) * (t < 0.12)
                + np.sin(2 * np.pi * 1760 * t) * np.exp(-np.maximum(t - 0.1, 0) * 6) * (t >= 0.1))
    if kind == "sad":
        s = np.concatenate([_sweep(392, 370, 0.3, True), _sweep(370, 349, 0.3, True), _sweep(349, 262, 0.6, True)])
        return s * np.exp(-np.linspace(0, 1.5, len(s)))
    raise ValueError(kind)


def _note(m):
    return 440 * 2 ** ((m - 69) / 12)


def _env(n, a=0.01, d=0.3, s=0.0):
    t = np.arange(n) / SR
    e = np.where(t < a, t / a, s + (1 - s) * np.exp(-(t - a) / d))
    r = min(n, int(0.03 * SR))
    e[-r:] *= np.linspace(1, 0, r)
    return e


def loop_song(bpm, chords, style="marimba"):
    """可無縫循環的背景音樂。
    chords: [(根音半音 0=C…11=B, "m" 或 "")]，一個和弦一小節，建議 16 小節。
    style: "synth" 太空電子、"marimba" 木琴、"bell" 鐘琴（聖誕感）。"""
    beat = 60 / bpm
    total = len(chords) * 4 * beat
    n = int(total * SR) + 2 * SR
    mix = np.zeros(n)
    rng = np.random.default_rng(5)

    def put(sig, t, vol):
        i = int(t * SR)
        j = min(n, i + len(sig))
        mix[i:j] += vol * sig[:j - i]

    for bi, (root, q) in enumerate(chords):
        tones = [root, root + (3 if q == "m" else 4), root + 7, root + 12]
        bs = bi * 4 * beat
        for k in (0, 2):
            nn = int(beat * 1.9 * SR); t = np.arange(nn) / SR
            put(np.sin(2 * np.pi * _note(48 + root % 12) * t) * _env(nn, 0.01, 0.6, 0.3), bs + k * beat, 0.5)
        for k, pi in enumerate([0, 1, 2, 3, 2, 1, 2, 3]):
            nn = int(beat * 0.6 * SR); t = np.arange(nn) / SR; f = _note(60 + tones[pi] % 12 + (12 if pi == 3 else 0))
            if style == "synth":
                w, e = np.sign(np.sin(2 * np.pi * f * t)) * 0.35 + np.sin(2 * np.pi * f * t) * 0.6, _env(nn, 0.005, 0.12, 0.1)
            elif style == "bell":
                w, e = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 8), _env(nn, 0.003, 0.3)
            else:
                w, e = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30), _env(nn, 0.003, 0.18)
            put(w * e, bs + k * beat / 2, 0.22)
        for k, pi in enumerate([2, 1] if bi % 2 == 0 else [3, 2]):
            nn = int(beat * 1.9 * SR); t = np.arange(nn) / SR; f = _note(72 + tones[pi] % 12 + (12 if pi == 3 else 0))
            put((np.sin(2 * np.pi * f * t) + 0.2 * np.sin(4 * np.pi * f * t)) * _env(nn, 0.06, 0.7, 0.45), bs + k * 2 * beat, 0.3)
        for k in range(8):
            nn = int(0.08 * SR)
            hat = np.diff(rng.standard_normal(nn) * np.exp(-np.arange(nn) / SR * 60), prepend=0)
            put(hat, bs + k * beat / 2, 0.04)
    nt = int(total * SR)
    out = mix[:nt].copy()
    out[:n - nt] += mix[nt:]          # 尾音接回開頭 → 無縫循環
    return np.tanh(out / np.max(np.abs(out)) * 1.2)

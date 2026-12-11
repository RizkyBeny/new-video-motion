"""Procedural score + SFX bed and final VO mix for the Quran-by-Numbers style.

Everything is synthesised with numpy so the 40 s bed stays reproducible and the
repo carries no sample licensing. Output: bgm.wav (48 kHz stereo) and mix.wav
(VO + bed, loudness-normalised to -14 LUFS / -1.5 dBTP).
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, lfilter, resample_poly

SR = 48000
RNG = np.random.default_rng(7)


# ---------------------------------------------------------------------------
# primitives
# ---------------------------------------------------------------------------


def _t(dur: float) -> np.ndarray:
    return np.arange(int(dur * SR)) / SR


def _adsr(n: int, attack: float, release: float) -> np.ndarray:
    a = max(1, int(attack * SR))
    r = max(1, int(release * SR))
    env = np.ones(n)
    a = min(a, n)
    r = min(r, n)
    env[:a] = np.linspace(0, 1, a) ** 1.6
    env[-r:] *= np.linspace(1, 0, r) ** 1.4
    return env


def _add(buf: np.ndarray, start: float, sig: np.ndarray, gain: float = 1.0, pan: float = 0.0) -> None:
    i = int(start * SR)
    if i >= buf.shape[1]:
        return
    j = min(buf.shape[1], i + len(sig))
    seg = sig[: j - i] * gain
    l = (1 - max(0.0, pan)) * 0.5 + 0.5
    r = (1 + min(0.0, pan)) * 0.5 + 0.5
    buf[0, i:j] += seg * (0.5 + 0.5 * (1 - abs(pan)))
    buf[1, i:j] += seg * (0.5 + 0.5 * (1 - abs(pan)))
    # gentle side width
    buf[0, i:j] += seg * 0.06 * (1 - pan)
    buf[1, i:j] += seg * 0.06 * (1 + pan)


def _pad_note(freq: float, dur: float) -> np.ndarray:
    t = _t(dur)
    vib = 1 + 0.0025 * np.sin(2 * np.pi * 0.17 * t + freq)
    sig = (
        np.sin(2 * np.pi * freq * t * vib)
        + 0.34 * np.sin(2 * np.pi * freq * 2 * t)
        + 0.12 * np.sin(2 * np.pi * freq * 3 * t)
        + 0.05 * np.sin(2 * np.pi * freq * 4 * t)
    )
    slow = 0.82 + 0.18 * np.sin(2 * np.pi * 0.08 * t + freq * 0.01)
    return sig * slow * _adsr(len(t), min(1.4, dur * 0.3), min(1.8, dur * 0.35))


def _felt(freq: float, dur: float = 2.4, bright: float = 0.35) -> np.ndarray:
    t = _t(dur)
    env = np.exp(-t * 2.1) * (1 - np.exp(-t * 220))
    sig = (
        np.sin(2 * np.pi * freq * t)
        + 0.42 * bright * np.sin(2 * np.pi * freq * 2.001 * t)
        + 0.18 * bright * np.sin(2 * np.pi * freq * 3.004 * t)
        + 0.08 * bright * np.sin(2 * np.pi * freq * 4.01 * t)
    )
    return sig * env


def _bell(freq: float, dur: float = 2.2, gain: float = 1.0) -> np.ndarray:
    t = _t(dur)
    sig = np.zeros_like(t)
    for mult, amp, dec in ((1, 1.0, 2.2), (2.01, 0.5, 3.0), (2.76, 0.34, 4.2), (5.4, 0.16, 6.0), (8.9, 0.07, 8.0)):
        sig += amp * np.sin(2 * np.pi * freq * mult * t) * np.exp(-t * dec)
    return sig * (1 - np.exp(-t * 600)) * gain


def _noise(dur: float) -> np.ndarray:
    return RNG.normal(0, 1, int(dur * SR))


def _bandpass(x: np.ndarray, lo: float, hi: float, order: int = 2) -> np.ndarray:
    b, a = butter(order, [lo / (SR / 2), hi / (SR / 2)], btype="band")
    return lfilter(b, a, x)


def _reverb(x: np.ndarray, dur: float = 1.5, mix: float = 0.16) -> np.ndarray:
    n = int(dur * SR)
    ir = RNG.normal(0, 1, n) * np.exp(-np.arange(n) / (n * 0.28))
    ir = _bandpass(ir, 220, 7000)
    ir[: int(0.012 * SR)] *= np.linspace(0, 1, int(0.012 * SR))
    ir /= np.sqrt(np.sum(ir**2)) + 1e-9
    if x.ndim == 1:
        wet = fftconvolve(x, ir)[: len(x)]
        return (1 - mix) * x + mix * wet
    out = np.empty_like(x)
    for ch in range(x.shape[0]):
        wet = fftconvolve(x[ch], ir)[: x.shape[1]]
        out[ch] = (1 - mix) * x[ch] + mix * wet
    return out


# ---------------------------------------------------------------------------
# score
# ---------------------------------------------------------------------------

# (start, end, [midi-ish freqs], gain)
CHORDS = [
    (0.0, 7.1, [73.42, 110.00, 174.61, 329.63], 1.00),   # Dm add9
    (7.1, 11.05, [116.54, 174.61, 293.66, 440.00], 0.95),  # Bb
    (11.05, 15.4, [98.00, 146.83, 233.08, 349.23], 0.95),  # Gm
    (15.4, 20.55, [87.31, 130.81, 220.00, 329.63], 1.00),  # F
    (20.55, 24.45, [87.31, 130.81, 261.63, 392.00], 1.05),  # F add
    (24.45, 28.55, [130.81, 196.00, 329.63, 523.25], 1.00),  # C
    (28.55, 31.4, [146.83, 220.00, 349.23, 523.25], 1.10),  # Dm
    (31.4, 35.3, [116.54, 174.61, 293.66, 466.16], 1.15),  # Bb
    (35.3, 39.8, [146.83, 220.00, 369.99, 587.33], 1.05),  # D resolve
]

MELODY = [
    (0.55, 587.33, 0.30), (1.6, 440.00, 0.20), (2.7, 587.33, 0.22),
    (4.4, 698.46, 0.26), (5.5, 880.00, 0.18), (6.35, 783.99, 0.20),
    (7.5, 523.25, 0.22), (8.8, 587.33, 0.20), (9.9, 698.46, 0.20),
    (11.3, 440.00, 0.16), (13.0, 523.25, 0.14),
    (14.0, 587.33, 0.20), (16.1, 659.25, 0.20), (18.3, 783.99, 0.22),
    (19.6, 880.00, 0.20), (20.8, 698.46, 0.26), (22.1, 783.99, 0.24),
    (23.4, 1046.50, 0.20), (24.6, 659.25, 0.18), (26.2, 587.33, 0.18),
    (27.4, 783.99, 0.22), (28.7, 880.00, 0.26), (30.2, 1046.50, 0.22),
    (31.8, 1174.66, 0.20), (33.4, 1396.91, 0.16), (35.5, 1174.66, 0.18),
    (37.2, 880.00, 0.14),
]


def render_bed(duration: float, cues: list[dict]) -> np.ndarray:
    n = int(duration * SR) + SR
    music = np.zeros((2, n))

    # pads
    for start, end, freqs, gain in CHORDS:
        dur = min(end - start + 1.2, duration - start + 1.2)
        for i, f in enumerate(freqs):
            note = _pad_note(f, dur) * (1.0 / (1 + i * 0.35))
            _add(music, start, note, 0.055 * gain, pan=(-0.32 + i * 0.21))

    # sub root
    for start, end, freqs, gain in CHORDS:
        dur = min(end - start + 0.6, duration - start)
        t = _t(dur)
        sub = np.sin(2 * np.pi * freqs[0] * 0.5 * t) * _adsr(len(t), 0.8, 0.7)
        _add(music, start, sub, 0.05 * gain)

    # felt-piano melody
    for at, freq, amp in MELODY:
        if at >= duration:
            continue
        _add(music, at, _felt(freq, 2.6, 0.4), amp * 0.42, pan=0.05)

    # airy shimmer layer across the whole bed
    t = _t(duration)
    shimmer = np.sin(2 * np.pi * 2093.0 * t + 2.4 * np.sin(2 * np.pi * 0.11 * t))
    shimmer *= 0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t + 1.1)
    shimmer *= np.clip(np.minimum(t / 6, (duration - t) / 6), 0, 1)
    _add(music, 0, shimmer, 0.012, pan=-0.15)

    # SFX from cues
    kind_gain = {"chime": 0.34, "bell": 0.46, "bloom": 0.3, "sparkle": 0.16, "rise": 0.2,
                 "tick1": 0.22, "tick2": 0.24, "tick3": 0.26, "rain": 0.2, "shimmer": 0.16,
                 "whoosh": 0.12}
    for i, cue in enumerate(cues):
        at = float(cue["time_sec"])
        kind = str(cue["kind"])
        g = float(cue.get("gain", 1.0)) * kind_gain.get(kind, 0.15)
        if at >= duration:
            continue
        if kind == "whoosh":
            d = 0.55
            x = _noise(d)
            x = _bandpass(x, 320, 2600)
            env = np.sin(np.linspace(0, np.pi, len(x))) ** 2
            _add(music, at, x * env, g, pan=0.1)
        elif kind == "chime":
            _add(music, at, _bell(1567.98, 1.8), g, pan=0.18)
            _add(music, at + 0.05, _bell(2093.0, 1.4), g * 0.5, pan=-0.1)
        elif kind == "bell":
            _add(music, at, _bell(293.66, 5.0), g, pan=0.0)
            _add(music, at, _bell(587.33, 4.0), g * 0.4, pan=0.0)
        elif kind == "bloom":
            for k, f in enumerate((523.25, 659.25, 783.99, 1046.5, 1318.5)):
                _add(music, at + k * 0.075, _bell(f, 2.2), g * (0.5 - k * 0.04), pan=(-0.2 + k * 0.1))
        elif kind == "sparkle":
            for k in range(7):
                f = 1568 * (1.0 + 0.5 * ((k * 37) % 11) / 11)
                _add(music, at + k * 0.055, _bell(f, 1.2), g * 0.5, pan=(-0.4 + 0.12 * k))
        elif kind == "rise":
            d = 1.5
            x = np.sin(2 * np.pi * (220 + 180 * _t(d)) * _t(d))
            _add(music, at, x * _adsr(len(x), 0.2, 0.8), g, pan=-0.1)
        elif kind.startswith("tick"):
            _add(music, at, _bell(1174.66, 0.5), g * 0.6, pan=-0.25)
            x = _noise(0.03) * np.exp(-np.arange(int(0.03 * SR)) / (0.01 * SR))
            _add(music, at, x, g * 0.35, pan=-0.25)
        elif kind == "rain":
            d = 2.9
            x = _bandpass(_noise(d), 2200, 7200)
            env = np.clip(np.minimum(_t(d) / 0.5, (d - _t(d)) / 0.9), 0, 1)
            flutter = 0.75 + 0.25 * np.sin(2 * np.pi * 3.1 * _t(d))
            _add(music, at, x * env * flutter, g * 0.7, pan=0.0)
            for k in range(9):
                _add(music, at + 0.25 + k * 0.28, _bell(2400 + (k % 4) * 300, 0.35), g * 0.12, pan=(0.4 - k * 0.1))
        elif kind == "shimmer":
            x = _noise(0.7)
            x = _bandpass(x, 3000, 9000)
            _add(music, at, x * np.sin(np.linspace(0, np.pi, len(x))), g * 0.5, pan=0.3)

    # reverb + trim
    music = _reverb(music, 1.6, 0.2)[:, : int(duration * SR)]

    # normalise to a quiet bed (VO carries the loudness)
    rms = float(np.sqrt(np.mean(music**2))) + 1e-9
    music *= 0.056 / rms
    peak = float(np.max(np.abs(music))) + 1e-9
    if peak > 0.40:
        music *= 0.40 / peak
    return music


# ---------------------------------------------------------------------------
# mix
# ---------------------------------------------------------------------------


def load_vo(path: Path) -> np.ndarray:
    sr, data = wavfile.read(path)
    data = data.astype(np.float64)
    if data.ndim > 1:
        data = data.mean(axis=1)
    data /= max(1.0, np.max(np.abs(data)))
    if sr != SR:
        data = resample_poly(data, SR, sr)
    return data


def build_mix(vo_path: Path, bed: np.ndarray, out_wav: Path, raw_wav: Path) -> dict:
    vo = load_vo(vo_path)
    n = max(bed.shape[1], len(vo))
    mix = np.zeros((2, n))
    mix[:, : bed.shape[1]] += bed
    peak = float(np.max(np.abs(vo))) + 1e-9
    vo = vo * (0.94 / peak)
    mix[0, : len(vo)] += vo
    mix[1, : len(vo)] += vo

    # soft limiter
    mix = np.tanh(mix * 1.02) * 0.985
    wavfile.write(raw_wav, SR, (mix.T * 32767).astype(np.int16))

    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", str(raw_wav),
            "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
            "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", str(out_wav),
        ],
        check=True,
    )
    return {"vo_sec": round(len(vo) / SR, 2), "mix_sec": round(n / SR, 2)}


def build_project_audio(project_dir: Path, cues_path: Path, duration: float) -> dict:
    cues = json.loads(cues_path.read_text(encoding="utf-8"))
    bed = render_bed(duration, cues)
    wavfile.write(project_dir / "bgm.wav", SR, (bed.T * 32767).astype(np.int16))
    return build_mix(project_dir / "vo.wav", bed, project_dir / "mix.wav", project_dir / "mix_raw.wav")

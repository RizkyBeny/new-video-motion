"""Procedural vinyl-crackle + event-synced motion SFX synthesizer for golden-orb-minimalist-v1."""

from __future__ import annotations

import math
import random
import struct
import subprocess
import wave
from pathlib import Path
from typing import Literal, Optional

from pydantic import BaseModel

SfxKind = Literal[
    "whoosh",
    "bloom_chime",
    "deflect_ping",
    "step_tick_1",
    "step_tick_2",
    "step_tick_3",
    "step_tick_4",
    "aura_shimmer",
]


class SfxCue(BaseModel):
    time_sec: float
    kind: SfxKind
    gain: float = 1.0


def _add_sine_burst(
    buf: list[float],
    sr: int,
    t0: float,
    dur: float,
    f0: float,
    f1: float,
    amp: float,
    decay: float = 6.0,
) -> None:
    start = max(0, int(t0 * sr))
    count = int(dur * sr)
    phase = 0.0
    for i in range(count):
        idx = start + i
        if idx >= len(buf):
            break
        u = i / max(1, count)
        freq = f0 + (f1 - f0) * u
        phase += 2.0 * math.pi * freq / sr
        env = math.sin(min(1.0, u * 18.0) * math.pi * 0.5) * math.exp(-decay * u)
        buf[idx] += amp * env * math.sin(phase)


def _add_whoosh(buf: list[float], sr: int, t0: float, dur: float, amp: float, rng: random.Random) -> None:
    start = max(0, int(t0 * sr))
    count = int(dur * sr)
    lp = 0.0
    for i in range(count):
        idx = start + i
        if idx >= len(buf):
            break
        u = i / max(1, count)
        env = math.sin(u * math.pi) ** 1.6
        alpha = 0.06 + 0.18 * math.sin(u * math.pi)
        lp = lp + alpha * (rng.uniform(-1.0, 1.0) - lp)
        buf[idx] += amp * env * lp


def render_sfx_track(
    duration_sec: float,
    cues: list[SfxCue],
    out_wav: Path,
    sample_rate: int = 24000,
    crackle_gain: float = 0.045,
    vo_wav: Optional[Path] = None,
    ffmpeg_bin: str = "ffmpeg",
) -> Path:
    """Synthesize continuous warm vinyl crackle + timestamp-locked SFX into a 16-bit mono WAV."""
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    n_samples = max(1, int(duration_sec * sample_rate))
    buf = [0.0] * n_samples
    rng = random.Random(42)

    # 1. Warm vinyl / tape crackle bed
    lp = 0.0
    for i in range(n_samples):
        lp = 0.92 * lp + 0.08 * rng.uniform(-1.0, 1.0)
        pop = rng.uniform(0.35, 0.9) * rng.choice([-1.0, 1.0]) if rng.random() < 0.0018 else 0.0
        buf[i] += crackle_gain * (0.45 * lp + pop)

    # 2. Event-locked SFX cues
    step_freqs = {"step_tick_1": 523.25, "step_tick_2": 587.33, "step_tick_3": 659.25, "step_tick_4": 783.99}
    for cue in cues:
        g = cue.gain
        if cue.kind == "whoosh":
            _add_whoosh(buf, sample_rate, cue.time_sec, 0.38, 0.24 * g, rng)
        elif cue.kind == "bloom_chime":
            _add_sine_burst(buf, sample_rate, cue.time_sec, 0.55, 659.25, 659.25, 0.22 * g, decay=5.0)
            _add_sine_burst(buf, sample_rate, cue.time_sec + 0.08, 0.65, 987.77, 987.77, 0.16 * g, decay=4.5)
        elif cue.kind == "deflect_ping":
            _add_sine_burst(buf, sample_rate, cue.time_sec, 0.22, 420.0, 190.0, 0.28 * g, decay=9.0)
            _add_sine_burst(buf, sample_rate, cue.time_sec, 0.18, 1180.0, 880.0, 0.14 * g, decay=11.0)
        elif cue.kind in step_freqs:
            f = step_freqs[cue.kind]
            _add_sine_burst(buf, sample_rate, cue.time_sec, 0.26, f, f * 1.01, 0.24 * g, decay=8.5)
        elif cue.kind == "aura_shimmer":
            for offset, freq in ((0.0, 392.0), (0.06, 493.88), (0.12, 587.33), (0.18, 783.99)):
                _add_sine_burst(buf, sample_rate, cue.time_sec + offset, 1.35, freq, freq, 0.14 * g, decay=2.8)

    raw_sfx = out_wav.with_suffix(".sfx_only.wav") if vo_wav else out_wav
    with wave.open(str(raw_sfx), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        frames = bytearray()
        for s in buf:
            clamped = max(-0.95, min(0.95, s))
            frames.extend(struct.pack("<h", int(clamped * 32767)))
        wf.writeframes(bytes(frames))

    if vo_wav and vo_wav.exists():
        subprocess.run(
            [
                ffmpeg_bin, "-y", "-i", str(vo_wav), "-i", str(raw_sfx),
                "-filter_complex", "[1:a]volume=0.85[s];[0:a][s]amix=inputs=2:duration=first:dropout_transition=2[a]",
                "-map", "[a]", "-ar", str(sample_rate), "-ac", "1", str(out_wav),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
    return out_wav

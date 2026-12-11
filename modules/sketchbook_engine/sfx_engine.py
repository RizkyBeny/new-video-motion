"""Procedural SFX synthesizer & VO mixer for sketchbook-doodle-v1."""

from __future__ import annotations

import math
import random
import wave
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

SketchSfxKind = Literal[
    "page_whoosh",
    "pen_sketch",
    "marker_highlight",
    "card_chime",
]


class SketchSfxCue(BaseModel):
    time_sec: float = Field(..., ge=0.0)
    kind: SketchSfxKind
    gain: float = Field(0.8, ge=0.0, le=2.0)


def _synth_sfx(kind: SketchSfxKind, sr: int = 24000) -> list[float]:
    rng = random.Random(42)
    if kind == "page_whoosh":
        dur = 0.28
        n = int(sr * dur)
        out = []
        for i in range(n):
            t = i / sr
            env = math.sin(math.pi * (t / dur)) ** 1.4
            noise = rng.uniform(-1.0, 1.0) * 0.25
            tone = math.sin(2 * math.pi * (220 + 480 * (t / dur)) * t) * 0.12
            out.append((noise + tone) * env * 0.55)
        return out

    if kind == "pen_sketch":
        dur = 0.18
        n = int(sr * dur)
        out = []
        for i in range(n):
            t = i / sr
            env = math.sin(math.pi * (t / dur)) ** 2.0
            scratch = rng.uniform(-1.0, 1.0) * 0.18
            tick = math.sin(2 * math.pi * 1100 * t) * 0.06
            out.append((scratch + tick) * env * 0.45)
        return out

    if kind == "marker_highlight":
        dur = 0.16
        n = int(sr * dur)
        out = []
        for i in range(n):
            t = i / sr
            env = math.exp(-t * 14.0)
            freq = 640 + 260 * (t / dur)
            out.append(math.sin(2 * math.pi * freq * t) * env * 0.28)
        return out

    # card_chime
    dur = 0.55
    n = int(sr * dur)
    out = []
    for i in range(n):
        t = i / sr
        env = math.exp(-t * 6.5)
        s = (
            math.sin(2 * math.pi * 880 * t) * 0.5
            + math.sin(2 * math.pi * 1320 * t) * 0.35
        )
        out.append(s * env * 0.3)
    return out


def mix_sketchbook_audio(
    vo_wav: Path,
    cues: list[SketchSfxCue],
    out_wav: Path,
    sfx_gain: float = 0.45,
) -> Path:
    """Mix VO WAV with procedural sketchbook SFX cues."""
    with wave.open(str(vo_wav), "rb") as wf:
        sr = wf.getframerate()
        n_frames = wf.getnframes()
        raw = wf.readframes(n_frames)
        import struct

        samples = list(struct.unpack(f"<{n_frames}h", raw))

    buf = [s / 32768.0 for s in samples]
    for cue in cues:
        start_idx = int(cue.time_sec * sr)
        sfx = _synth_sfx(cue.kind, sr=sr)
        for j, val in enumerate(sfx):
            idx = start_idx + j
            if 0 <= idx < len(buf):
                buf[idx] += val * cue.gain * sfx_gain

    out_wav.parent.mkdir(parents=True, exist_ok=True)
    clamped = [max(-32767, min(32767, int(v * 32767))) for v in buf]
    import struct

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(struct.pack(f"<{len(clamped)}h", *clamped))
    return out_wav

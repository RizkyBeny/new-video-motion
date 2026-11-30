"""Word-level timestamp extraction using local faster-whisper."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
import numpy as np


def _decode_audio_16k(audio_path: Path) -> np.ndarray:
    """Decode any audio file to 16kHz mono float32 numpy array via ffmpeg."""
    res = subprocess.run(
        ["ffmpeg", "-y", "-i", str(audio_path), "-f", "f32le", "-acodec", "pcm_f32le", "-ar", "16000", "-ac", "1", "-"],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    return np.frombuffer(res.stdout, dtype=np.float32)


def extract_word_timestamps(
    audio_path: Path,
    output_json: Path,
    model_size: str = "base",
    language: str | None = None,
) -> list[dict]:
    """Transcribe local audio and emit word-level timestamps for GSAP beat sync."""
    from faster_whisper import WhisperModel

    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    audio_np = _decode_audio_16k(audio_path)
    segments, _ = model.transcribe(audio_np, word_timestamps=True, language=language)

    words: list[dict] = []
    for seg in segments:
        for w in seg.words or []:
            words.append({
                "word": w.word.strip(),
                "start": round(float(w.start), 3),
                "end": round(float(w.end), 3),
            })

    output_json.parent.mkdir(parents=True, exist_ok=True)
    output_json.write_text(json.dumps({"words": words}, indent=2), encoding="utf-8")
    return words

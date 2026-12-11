"""Generate the voiceover and word timestamps for a Quran-by-Numbers episode.

Reads ``assets/projects/<slug>/vo.txt``, writes ``vo.wav`` + ``timestamps.json``
next to it, and prints the narration length so you can set beat times.

Usage:
    python scripts/quran_voiceover.py --project janji_di_balik_ujian
"""

from __future__ import annotations

import argparse
import json
import wave
from pathlib import Path

from modules.quran_by_numbers_engine.episodes import load_episode
from modules.voiceover.align_whisper import extract_word_timestamps
from modules.voiceover.tts_client import generate_voiceover

ROOT = Path(__file__).resolve().parents[1]


def wav_duration(path: Path) -> float:
    with wave.open(str(path), "rb") as fh:
        return round(fh.getnframes() / max(1, fh.getframerate()), 2)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render VO + word timestamps for an episode.")
    parser.add_argument("--project", required=True, help="episode module name")
    args = parser.parse_args()

    episode = load_episode(args.project)
    project_dir = ROOT / "assets" / "projects" / episode.slug
    script_path = project_dir / "vo.txt"
    if not script_path.exists():
        raise SystemExit(f"missing narration: {script_path}")

    lines = [ln.strip() for ln in script_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if not lines:
        raise SystemExit(f"{script_path} is empty")

    narration = " ".join(lines)
    vo_wav = project_dir / "vo.wav"
    ts_json = project_dir / "timestamps.json"

    meta = generate_voiceover(narration, vo_wav, alert_fn=print)
    words = extract_word_timestamps(vo_wav, ts_json)

    print(json.dumps(meta, indent=2))
    print(f"vo: {vo_wav} ({wav_duration(vo_wav)}s)")
    print(f"timestamps: {ts_json} ({len(words)} words)")
    print(f"last word ends at {words[-1]['end']:.2f}s — set duration_sec above that")


if __name__ == "__main__":
    main()

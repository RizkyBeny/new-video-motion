"""Build the procedural score/SFX bed and the final VO mix for an episode.

Usage:
    python scripts/build_quran_audio.py                        # reference episode
    python scripts/build_quran_audio.py --project my-episode   # any episode
    python scripts/build_quran_audio.py --project my-episode --duration 42.0
"""

from __future__ import annotations

import argparse
from pathlib import Path

from modules.quran_by_numbers_engine.audio_engine import build_project_audio
from modules.quran_by_numbers_engine.episodes import load_episode

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description="Render the score/SFX bed and mix the VO.")
    parser.add_argument("--project", default="quran_dalam_angka", help="episode module name")
    parser.add_argument("--duration", type=float, default=None, help="override runtime seconds")
    args = parser.parse_args()

    episode = load_episode(args.project)
    project_dir = ROOT / "assets" / "projects" / episode.slug
    duration = args.duration or episode.project.duration_sec

    if not (project_dir / "vo.wav").exists():
        raise SystemExit(f"missing voiceover: {project_dir / 'vo.wav'}")
    if not (project_dir / "cues.json").exists():
        raise SystemExit(f"missing cues: {project_dir / 'cues.json'} — run build_quran_video.py first")

    info = build_project_audio(project_dir, project_dir / "cues.json", duration)
    print(info)


if __name__ == "__main__":
    main()

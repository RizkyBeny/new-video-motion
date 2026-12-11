"""Compile the reference episode (`quran_dalam_angka`).

Kept as a shortcut; `scripts/build_quran_video.py --project <name>` does the same
for any episode.
"""

from __future__ import annotations

from pathlib import Path

from modules.quran_by_numbers_engine.episodes import build_episode, load_episode

ROOT = Path(__file__).resolve().parents[1]
EPISODE = "quran_dalam_angka"


def main() -> None:
    episode = load_episode(EPISODE)
    html_path, assets_dir, cues = build_episode(episode, ROOT)
    print(f"compiled: {html_path}")
    print(f"beats: {len(episode.project.beats)} | cues: {len(cues)}")
    print(f"assets: {assets_dir}")


if __name__ == "__main__":
    main()

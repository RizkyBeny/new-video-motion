"""Compile any `quran-by-numbers-v1` episode into a 1080x1920 scene.

Usage:
    python scripts/build_quran_video.py --project quran_dalam_angka
    python scripts/build_quran_video.py --project quran_dalam_angka --out-dir scenes/quran-dalam-angka
"""

from __future__ import annotations

import argparse
from pathlib import Path

from modules.quran_by_numbers_engine.episodes import build_episode, load_episode

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description="Compile a Quran-by-Numbers episode scene.")
    parser.add_argument("--project", required=True, help="episode module name, e.g. quran_dalam_angka")
    args = parser.parse_args()

    episode = load_episode(args.project)
    html_path, assets_dir, cues = build_episode(episode, ROOT)

    print(f"compiled: {html_path}")
    print(f"beats: {len(episode.project.beats)} | cues: {len(cues)}")
    print(f"assets: {assets_dir}")


if __name__ == "__main__":
    main()

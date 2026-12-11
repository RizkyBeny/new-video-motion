"""Scaffold a new `quran-by-numbers-v1` episode.

Usage:
    python scripts/new_quran_video.py --slug janji-di-balik-ujian --title "Janji di Balik Ujian"

Writes ``modules/quran_by_numbers_engine/projects/<slug>.py`` from the template
skeleton plus ``assets/projects/<slug>/vo.txt`` for the narration, then prints
the exact commands for the rest of the pipeline.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates" / "quran-by-numbers-v1"
SKELETON = TEMPLATE / "skeleton" / "project.example.py"
PROJECTS = ROOT / "modules" / "quran_by_numbers_engine" / "projects"


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a quran-by-numbers-v1 episode.")
    parser.add_argument("--slug", required=True, help="kebab-case slug, e.g. janji-di-balik-ujian")
    parser.add_argument("--title", required=True, help="human title used in script.md")
    parser.add_argument("--force", action="store_true", help="overwrite an existing project module")
    args = parser.parse_args()

    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.slug):
        raise SystemExit("slug must be kebab-case: lowercase letters, digits and dashes")

    module_name = args.slug.replace("-", "_")
    module_path = PROJECTS / f"{module_name}.py"
    if module_path.exists() and not args.force:
        raise SystemExit(f"{module_path} already exists (use --force to overwrite)")

    source = SKELETON.read_text(encoding="utf-8")
    source = source.replace("__SLUG__", args.slug).replace("__TITLE__", args.title)
    PROJECTS.mkdir(parents=True, exist_ok=True)
    module_path.write_text(source, encoding="utf-8")

    assets = ROOT / "assets" / "projects" / args.slug
    assets.mkdir(parents=True, exist_ok=True)
    (assets / "vo.txt").write_text(
        "Tulis naskah narasi di sini, satu kalimat per baris.\n"
        "Kalimat pertama adalah hook, kalimat terakhir adalah CTA.\n",
        encoding="utf-8",
    )

    print(f"created: {module_path}")
    print(f"created: {assets / 'vo.txt'}")
    print()
    print("next:")
    print(f"  1. fill in Arabic + Indonesian copy in {module_path.relative_to(ROOT)}")
    print(f"  2. write narration in {assets.relative_to(ROOT) / 'vo.txt'}")
    print(f"  3. python scripts/quran_voiceover.py --project {module_name}")
    print(f"  4. python scripts/build_quran_video.py --project {module_name}")
    print(f"  5. node scripts/qa_quran_scene.mjs scenes/{args.slug}/index.html /tmp/qa-{args.slug}")
    print(f"  6. python scripts/build_quran_audio.py --project {module_name}")
    print(
        "  7. node modules/renderer/render_final.mjs "
        f"scenes/{args.slug}/index.html assets/projects/{args.slug}/mix.wav "
        f"renders/{args.slug}.mp4 30 <duration>"
    )


if __name__ == "__main__":
    main()

"""Episode loading and artifact writing for the Quran-by-Numbers template.

An *episode* is a module under ``modules.quran_by_numbers_engine.projects`` that
exports ``PROJECT`` (``QuranNumbersProject``) and ``SCRIPT_LINES``
(``(in_sec, out_sec, line)`` tuples).
"""

from __future__ import annotations

import importlib
import json
from dataclasses import dataclass
from pathlib import Path

from modules.quran_by_numbers_engine.scene_builder import (
    QuranNumbersProject,
    compile_quran_numbers_scene,
)

TEMPLATE_ID = "quran-by-numbers-v1"
PROJECTS_PACKAGE = "modules.quran_by_numbers_engine.projects"


@dataclass(frozen=True)
class Episode:
    name: str
    project: QuranNumbersProject
    script_lines: list[tuple[float, float, str]]

    @property
    def slug(self) -> str:
        return self.project.slug


def load_episode(name: str) -> Episode:
    """Import ``projects.<name>`` and return its project plus narration script.

    ``name`` may be a bare module name (``quran_dalam_angka``) or a fully
    qualified module path (``modules.quran_by_numbers_engine.projects.x``).
    """
    module_name = name if "." in name else f"{PROJECTS_PACKAGE}.{name}"
    module = importlib.import_module(module_name)
    project = getattr(module, "PROJECT")
    script_lines = list(getattr(module, "SCRIPT_LINES", []))
    if not isinstance(project, QuranNumbersProject):
        raise TypeError(f"{module_name}.PROJECT must be a QuranNumbersProject")
    return Episode(name=module_name.rsplit(".", 1)[-1], project=project, script_lines=script_lines)


def script_markdown(episode: Episode) -> str:
    project = episode.project
    lines = [
        f"# {project.title}",
        "",
        f"- slug: `{project.slug}`",
        f"- template: `{TEMPLATE_ID}`",
        f"- duration: {project.duration_sec}s @ {project.fps}fps",
        "- canvas: 1080x1920 (9:16)",
        "",
        "| in | out | line |",
        "|---|---|---|",
    ]
    lines += [f"| {a:.2f} | {b:.2f} | {t} |" for a, b, t in episode.script_lines]
    return "\n".join(lines) + "\n"


def build_episode(episode: Episode, root: Path) -> tuple[Path, Path, list[dict]]:
    """Compile the scene and write cues/script/manifest into ``assets/projects/<slug>``."""
    scene_dir = root / "scenes" / episode.slug
    assets_dir = root / "assets" / "projects" / episode.slug
    assets_dir.mkdir(parents=True, exist_ok=True)

    html_path, cues = compile_quran_numbers_scene(episode.project, scene_dir)
    cues = sorted(cues, key=lambda c: c["time_sec"])

    (assets_dir / "cues.json").write_text(json.dumps(cues, indent=2), encoding="utf-8")
    (assets_dir / "script.md").write_text(script_markdown(episode), encoding="utf-8")
    (assets_dir / "template.json").write_text(
        json.dumps(
            {
                "template": TEMPLATE_ID,
                "episode": episode.name,
                "slug": episode.slug,
                "title": episode.project.title,
                "duration_sec": episode.project.duration_sec,
                "fps": episode.project.fps,
                "beats": [
                    {"beat": b.beat_num, "scene": b.scene, "start": b.start_sec, "end": b.end_sec}
                    for b in episode.project.beats
                ],
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    return html_path, assets_dir, cues

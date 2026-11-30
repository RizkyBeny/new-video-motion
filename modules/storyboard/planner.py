"""Storyboard planner with mandatory Hook Gate enforcement."""

from __future__ import annotations

import json
from pathlib import Path
from pydantic import BaseModel


class HookGateError(RuntimeError):
    """Raised when attempting to create a storyboard without an approved hook."""


class StoryboardScene(BaseModel):
    scene_id: str
    narration: str
    visual_cue: str
    camera_move: str = "subtle push-in"
    sfx_cue: str | None = None
    est_duration_sec: float = 4.0


class Storyboard(BaseModel):
    project_slug: str
    hook_id: str
    style_code_name: str | None = None
    approved: bool = False
    scenes: list[StoryboardScene]


def assert_hook_gate_passed(project_dir: Path) -> dict:
    """Block storyboard creation unless hook_selection.json exists and is approved."""
    hook_file = project_dir / "hook_selection.json"
    if not hook_file.exists():
        raise HookGateError(
            f"HOOK GATE BLOCKED: '{hook_file}' not found. Run Hook Engine and select a hook first."
        )
    data = json.loads(hook_file.read_text(encoding="utf-8"))
    if not data.get("approved"):
        raise HookGateError("HOOK GATE BLOCKED: Hook selection is not approved.")
    return data


def save_storyboard(project_dir: Path, storyboard: Storyboard) -> Path:
    """Validate Hook Gate and persist storyboard.json."""
    assert_hook_gate_passed(project_dir)
    out = project_dir / "storyboard.json"
    out.write_text(storyboard.model_dump_json(indent=2), encoding="utf-8")
    return out

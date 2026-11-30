"""Tests verifying Storyboard enforces the mandatory Hook Gate."""

from pathlib import Path
import pytest

from modules.hook_engine.generator import save_hook_selection
from modules.hook_engine.rubric import score_hook
from modules.storyboard.planner import HookGateError, Storyboard, StoryboardScene, save_storyboard


def test_storyboard_blocked_without_approved_hook(tmp_path: Path):
    sb = Storyboard(
        project_slug="demo",
        hook_id="hook-1",
        scenes=[StoryboardScene(scene_id="s1", narration="Test", visual_cue="Map")],
    )
    with pytest.raises(HookGateError):
        save_storyboard(tmp_path, sb)


def test_storyboard_succeeds_after_hook_approval(tmp_path: Path):
    hook = score_hook("Atlantis wasn't destroyed by water—it was erased from 3,000 years of maps.")
    save_hook_selection(tmp_path, "demo", hook)

    sb = Storyboard(
        project_slug="demo",
        hook_id=hook.hook_id,
        scenes=[StoryboardScene(scene_id="s1", narration=hook.text, visual_cue="Old map")],
    )
    out = save_storyboard(tmp_path, sb)
    assert out.exists()

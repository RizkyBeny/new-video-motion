"""Tests for modules.reverse_style.prompt_engine."""

from pathlib import Path
from modules.reverse_style.prompt_engine import (
    BASE_ARCHIVAL_BG_PROMPT,
    SceneInput,
    compile_vox_scrapbook_prompts,
    export_prompt_pack,
)


def test_compile_prompts_unique_per_keyword(tmp_path: Path):
    scenes = [
        SceneInput(act_index=1, title="Hook", keywords=["sunken temple", "raging waves"], torn_label="WHAT IF?"),
        SceneInput(act_index=2, title="Origin", keywords=["ancient philosopher", "gold chest", "sunken temple"]),
    ]
    out = compile_vox_scrapbook_prompts("test-topic", "Test Topic", scenes)

    assert out.zero_grain is True
    assert "#DFD2B8" in BASE_ARCHIVAL_BG_PROMPT
    assert "ZERO noisy digital grain" in out.background_prompt
    assert out.acts[0].archetype == "taped_plate"
    assert out.acts[1].archetype == "quadrant_grid"

    all_keywords = [a.keyword for act in out.acts for a in act.assets]
    assert len(all_keywords) == 5
    # Repeated keyword gets disambiguated so no two acts reuse the exact same prompt
    assert len(set(all_keywords)) == 5

    json_path, md_path = export_prompt_pack(out, tmp_path)
    assert json_path.exists()
    assert md_path.exists()
    assert "ZERO noisy digital grain" in md_path.read_text(encoding="utf-8")

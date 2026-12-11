"""Tests for the quran-by-numbers-v1 template and its episode loader."""

from pathlib import Path

import pytest

from modules.quran_by_numbers_engine.episodes import (
    build_episode,
    load_episode,
    script_markdown,
)


def test_reference_episode_loads() -> None:
    episode = load_episode("quran_dalam_angka")

    assert episode.slug == "quran-dalam-angka"
    assert episode.project.brand == "QURAN DALAM ANGKA"
    assert len(episode.project.beats) == 6
    assert [b.scene for b in episode.project.beats] == [
        "vessel",
        "bars",
        "witnesses",
        "tree",
        "cloud",
        "orbs",
    ]
    assert episode.script_lines, "reference episode must keep its narration script"


def test_beats_tile_the_timeline() -> None:
    project = load_episode("quran_dalam_angka").project

    for prev, nxt in zip(project.beats, project.beats[1:]):
        assert nxt.start_sec == pytest.approx(prev.end_sec)
    assert project.beats[-1].end_sec <= project.duration_sec


def test_witness_beat_has_three_mapped_rows() -> None:
    project = load_episode("quran_dalam_angka").project
    witnesses = next(b for b in project.beats if b.scene == "witnesses")

    assert len(witnesses.rows) == 3
    assert [r.badge for r in witnesses.rows] == [1, 2, 3]
    for row in witnesses.rows:
        assert row.problem and row.solution
        assert row.problem_at < row.solution_at


def test_build_episode_writes_scene_and_artifacts(tmp_path: Path) -> None:
    episode = load_episode("quran_dalam_angka")
    html_path, assets_dir, cues = build_episode(episode, tmp_path)

    assert html_path.exists()
    html = html_path.read_text(encoding="utf-8")
    assert "QURAN DALAM ANGKA" in html
    assert 'id="stage"' in html
    assert (html_path.parent / "timeline.js").exists()
    assert (html_path.parent / "styles.css").exists()

    assert (assets_dir / "cues.json").exists()
    assert (assets_dir / "script.md").exists()
    assert (assets_dir / "template.json").exists()
    assert cues, "compiler must emit SFX cues"


def test_cues_stay_inside_the_runtime() -> None:
    episode = load_episode("quran_dalam_angka")
    *_, cues = build_episode(episode, Path("/tmp/qbn-test-runtime"))

    assert cues == sorted(cues, key=lambda c: c["time_sec"])
    for cue in cues:
        assert 0.0 <= cue["time_sec"] <= episode.project.duration_sec


def test_script_markdown_lists_every_line() -> None:
    episode = load_episode("quran_dalam_angka")
    md = script_markdown(episode)

    assert f"# {episode.project.title}" in md
    for _, _, line in episode.script_lines:
        assert line in md


def test_unknown_episode_raises() -> None:
    with pytest.raises(ModuleNotFoundError):
        load_episode("does_not_exist")

"""Unit tests for modules.golden_orb_engine."""

import wave
from pathlib import Path

from modules.golden_orb_engine import (
    GoldenOrbBeat,
    GoldenOrbProject,
    compile_golden_orb_scene,
    render_sfx_track,
)


def test_compile_golden_orb_scene_and_sfx(tmp_path: Path) -> None:
    proj = GoldenOrbProject(
        slug="istighfar-test",
        title="الاستغفار",
        subtitle="Istighfar · seeking forgiveness",
        watermark="re.mind.ai",
        duration_sec=13.0,
        beats=[
            GoldenOrbBeat(beat_num=1, start_sec=0.0, end_sec=3.5, metaphor="bloom_flower", hero_line="الاستغفار ينفع...", sub_line="Istighfar benefits you...", highlight_word="benefits"),
            GoldenOrbBeat(beat_num=2, start_sec=3.5, end_sec=6.8, metaphor="shield_deflect", hero_line="ويدفع...", sub_line="it shields you from harm...", highlight_word="shields"),
            GoldenOrbBeat(beat_num=3, start_sec=6.8, end_sec=9.8, metaphor="stair_climb", hero_line="ويرفع...", sub_line="it raises you higher...", highlight_word="raises"),
            GoldenOrbBeat(beat_num=4, start_sec=9.8, end_sec=13.0, metaphor="orbit_summary", hero_line="أستغفر الله العظيم وأتوب إليه", sub_line="I seek forgiveness from Allah", highlight_word="Allah"),
        ],
    )
    scene_dir = tmp_path / "scene"
    html_path, cues = compile_golden_orb_scene(proj, scene_dir)
    assert html_path.exists()
    assert "#07101E" in (scene_dir / "styles.css").read_text(encoding="utf-8")
    assert len(cues) >= 8

    wav_out = tmp_path / "sfx.wav"
    render_sfx_track(13.0, cues, wav_out)
    assert wav_out.exists()
    with wave.open(str(wav_out), "rb") as wf:
        assert abs((wf.getnframes() / wf.getframerate()) - 13.0) < 0.1

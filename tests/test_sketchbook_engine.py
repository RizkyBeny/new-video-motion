"""Unit tests for modules/sketchbook_engine."""

from pathlib import Path

from modules.sketchbook_engine import (
    SketchbookProject,
    SketchbookSlide,
    compile_sketchbook_scene,
)


def test_compile_sketchbook_scene(tmp_path: Path) -> None:
    proj = SketchbookProject(
        slug="test-doa-anak",
        duration_sec=12.0,
        slides=[
            SketchbookSlide(
                slide_num=1,
                start_sec=0.0,
                end_sec=6.0,
                doodle="intro_anak_pahala",
                accent="blue",
                title="4 doa untuk anak",
                caption_text="Ajarkan 4 doa ini pada anak kita agar pahalanya mengalir.",
                caption_highlight="4 doa",
            ),
            SketchbookSlide(
                slide_num=2,
                start_sec=6.0,
                end_sec=12.0,
                doodle="doa_orang_tua",
                accent="amber",
                badge_num="1",
                title="Doa untuk orang tua",
                source_ref="QS. Nuh: 28 & Al-Isra': 24",
                arabic_text="رَبِّ اغْفِرْ لِي وَلِوَالِدَيَّ وَارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا",
                arabic_highlight="وَلِوَالِدَيَّ",
                translation_text="Ya Rabbku, ampunilah aku dan kedua orang tuaku.",
                caption_text="Pertama: Doa untuk kedua orang tua.",
                caption_highlight="orang tua",
            ),
        ],
    )
    html_path, cues = compile_sketchbook_scene(proj, tmp_path / "scene")
    assert html_path.exists()
    assert (tmp_path / "scene" / "styles.css").exists()
    assert (tmp_path / "scene" / "timeline.js").exists()
    assert len(cues) >= 6

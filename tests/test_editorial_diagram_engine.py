from pathlib import Path

from modules.editorial_diagram_engine import (
    BeatElement,
    DiagramBeatSpec,
    EditorialDiagramProject,
    WordCue,
    compile_editorial_diagram_scene,
)


def test_compile_editorial_diagram_scene(tmp_path: Path):
    proj = EditorialDiagramProject(
        slug="test-diagram",
        title="Test Editorial Diagram",
        duration_sec=8.0,
        beats=[
            DiagramBeatSpec(
                beat_num=1,
                start_sec=0.0,
                end_sec=4.0,
                elements=[
                    BeatElement(kind="tape_banner", text="KENAPA GELISAH?", color="amber"),
                    BeatElement(kind="arrow_tag", text="TERTULIS DI AL-QUR'AN ->", enter_delay=0.3),
                ],
            ),
            DiagramBeatSpec(
                beat_num=2,
                start_sec=4.0,
                end_sec=8.0,
                elements=[
                    BeatElement(kind="arabic_card", label="QS. AR-RA'D • 28", text="أَلَا بِذِكْرِ اللَّهِ تَطْمَئِنُّ الْقُلُوبُ"),
                    BeatElement(kind="compare_row", text="KARENA JANJI ALLAH", checked=True, enter_delay=0.4),
                ],
            ),
        ],
        word_cues=[WordCue(t=0.0, words=["Kenapa", "makin", "gelisah?"], active=0)],
    )
    html_p, css_p, js_p = compile_editorial_diagram_scene(proj, tmp_path / "scene")
    assert html_p.exists()
    assert css_p.exists()
    assert js_p.exists()
    html = html_p.read_text(encoding="utf-8")
    css = css_p.read_text(encoding="utf-8")
    js = js_p.read_text(encoding="utf-8")
    assert "KENAPA GELISAH?" in html
    assert "#EAE5D4" in css
    assert "#EBB523" in css
    assert "Amiri" in css
    assert "window.__seek" in js

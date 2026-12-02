from pathlib import Path
from modules.side_scroll_journey_engine import (
    SideScrollJourneyProject,
    compile_side_scroll_journey_scene,
)


def test_compile_side_scroll_journey_scene(tmp_path: Path):
    proj = SideScrollJourneyProject(
        slug="test-hifz",
        title="Test Hifz Side Scroll",
    )
    html_p, css_p, js_p = compile_side_scroll_journey_scene(proj, tmp_path / "ss")
    assert html_p.exists() and css_p.exists() and js_p.exists()
    html = html_p.read_text(encoding="utf-8")
    css = css_p.read_text(encoding="utf-8")
    js = js_p.read_text(encoding="utf-8")
    assert "REVISION" in html
    assert "HAFIZ!" in html
    assert "#061411" in css
    assert "window.__seek" in js

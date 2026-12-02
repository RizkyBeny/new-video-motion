from pathlib import Path

from modules.nocturnal_storybook_engine import (
    NocturnalStorybookProject,
    StorybookBeatSpec,
    compile_nocturnal_storybook_scene,
)


def test_compile_nocturnal_storybook_scene(tmp_path: Path):
    proj = NocturnalStorybookProject(
        slug="test-storybook",
        title="Test Nocturnal Storybook",
        duration_sec=10.0,
        beats=[
            StorybookBeatSpec(
                beat_num=1,
                start_sec=0.0,
                end_sec=5.0,
                vignette="window_rug",
                glow="navy",
                title="6 doa yang tidak",
                title_accent="pernah ditolak Allah",
                sub_hook="nomor 6 paling sering terlewat",
            ),
            StorybookBeatSpec(
                beat_num=2,
                start_sec=5.0,
                end_sec=10.0,
                vignette="whale_ocean",
                glow="navy",
                counter_label="1 OF 6",
                title="doa Nabi Yunus",
                arabic="لَا إِلَٰهَ إِلَّا أَنْتَ",
                translit="la ilaha illa anta",
                quote="Allah pasti mengabulkannya.",
                citation="HR. Tirmidzi 3505 · Sahih",
            ),
        ],
    )
    html_p, css_p, js_p = compile_nocturnal_storybook_scene(proj, tmp_path / "sb")
    assert html_p.exists() and css_p.exists() and js_p.exists()
    html = html_p.read_text(encoding="utf-8")
    css = css_p.read_text(encoding="utf-8")
    js = js_p.read_text(encoding="utf-8")
    assert "golden-orb" in html
    assert "divine-beam" in html
    assert "light-ray" in html
    assert "mask-image" in css
    assert "#000000" in css
    assert "#D96B52" in css
    assert "Patrick Hand" in css
    assert "window.__seek" in js

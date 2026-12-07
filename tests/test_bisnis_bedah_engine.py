"""Unit tests for modules.bisnis_bedah_engine."""

from pathlib import Path

from modules.bisnis_bedah_engine import (
    BisnisBeatSpec,
    BisnisBedahProject,
    compile_bisnis_bedah_scene,
)


def test_compile_bisnis_bedah_both_aspects(tmp_path: Path) -> None:
    for aspect, expected_dim in (("9:16", "width: 1080px;"), ("16:9", "width: 1920px;")):
        proj = BisnisBedahProject(
            slug=f"bisnis-{aspect}",
            title="POV: Lo Punya Kontrakan",
            duration_sec=12.0,
            aspect_ratio=aspect,
            layout_mode="editorial_card",
            watermark="@konglo.id",
            beats=[
                BisnisBeatSpec(
                    beat_num=1,
                    start_sec=0.0,
                    end_sec=6.0,
                    pill_tag="POV KONTRAKAN",
                    headline="Balik modalnya 21 tahun?",
                    highlight_word="21 tahun?",
                    highlight_tone="red",
                    metric_label="MODAL AWAL",
                    metric_value="Rp1,8 M",
                    sub_text="Rumah petak 10 pintu di pinggiran Bekasi.",
                    image_path="../../templates/bisnis-bedah-v1/character_ref.png",
                ),
                BisnisBeatSpec(
                    beat_num=2,
                    start_sec=6.0,
                    end_sec=12.0,
                    pill_tag="KENAPA TETAP DIBANGUN",
                    headline="Tanah adalah tabungan.",
                    highlight_word="tabungan.",
                    highlight_tone="green",
                    image_path="../../templates/bisnis-bedah-v1/character_ref.png",
                ),
            ],
        )
        out_dir = tmp_path / aspect.replace(":", "x")
        html_path = compile_bisnis_bedah_scene(proj, out_dir)
        assert html_path.exists()
        css_txt = (out_dir / "styles.css").read_text(encoding="utf-8")
        html_txt = html_path.read_text(encoding="utf-8")
        js_txt = (out_dir / "timeline.js").read_text(encoding="utf-8")
        assert expected_dim in css_txt
        assert "Rp1,8 M" in html_txt
        assert "brush-path" in html_txt
        assert "window.__seek" in js_txt


def test_compile_bisnis_bedah_full_storytelling(tmp_path: Path) -> None:
    proj = BisnisBedahProject(
        slug="bisnis-full",
        title="Full Storytelling",
        duration_sec=10.0,
        aspect_ratio="9:16",
        layout_mode="full_storytelling",
        beats=[
            BisnisBeatSpec(
                beat_num=1,
                start_sec=0.0,
                end_sec=10.0,
                headline="Ignored in full mode",
                image_path="../../templates/bisnis-bedah-v1/character_ref.png",
            )
        ],
    )
    out_dir = tmp_path / "full"
    html_path = compile_bisnis_bedah_scene(proj, out_dir)
    html_txt = html_path.read_text(encoding="utf-8")
    assert "full-frame" in html_txt
    assert "pill-tag" not in html_txt
    assert "progress-track" not in html_txt
    assert "@konglo.id" not in html_txt

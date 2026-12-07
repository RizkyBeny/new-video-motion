"""Unit tests for modules.flow_video_engine."""

from pathlib import Path

from modules.flow_video_engine.scene_builder import (
    FlowVideoBeatSpec,
    FlowVideoProject,
    compile_flow_video_scene,
)


def test_compile_flow_video_scene_light_and_dark(tmp_path: Path) -> None:
    for theme in ("light", "dark"):
        proj = FlowVideoProject(
            slug=f"test-{theme}",
            title=f"Test {theme}",
            duration_sec=12.0,
            theme=theme,
            watermark="@sisitenang",
            beats=[
                FlowVideoBeatSpec(
                    beat_num=1,
                    start_sec=0.0,
                    end_sec=6.0,
                    clip_path="../../assets/projects/demo/clips/clip_01.mp4",
                    pill_tag="1 MENIT TENANG",
                    headline="Tenangkan hati pagi ini",
                    highlight_word="hati",
                    sub_text="Tarik nafas sebentar sebelum mulai.",
                ),
                FlowVideoBeatSpec(
                    beat_num=2,
                    start_sec=6.0,
                    end_sec=12.0,
                    clip_path="../../assets/projects/demo/clips/clip_02.mp4",
                    pill_tag="DOA",
                    headline="Allah Maha Penyayang",
                    highlight_word="Penyayang",
                    arabic="رَبِّ ارْحَمْهُمَا",
                    citation="QS. AL-ISRA: 24",
                ),
            ],
        )
        out_dir = tmp_path / theme
        html_path = compile_flow_video_scene(proj, out_dir)
        assert html_path.exists()
        html_txt = html_path.read_text(encoding="utf-8")
        js_txt = (out_dir / "timeline.js").read_text(encoding="utf-8")
        css_txt = (out_dir / "styles.css").read_text(encoding="utf-8")
        assert "video.bg-video" in js_txt
        assert "window.__seek = async" in js_txt
        assert '<span class="accent-em">hati' in html_txt
        assert "@sisitenang" in html_txt
        assert ("#F4F0E6" in css_txt) if theme == "light" else ("#070C15" in css_txt)

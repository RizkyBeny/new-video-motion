"""Unit tests for modules.zelva_cartoon_engine."""

from pathlib import Path

from modules.zelva_cartoon_engine import (
    VoAudioChunk,
    ZelvaCartoonProject,
    ZelvaShotSpec,
    build_caption_chunks,
    build_zelva_motion_prompt,
    compile_zelva_cartoon_scene,
    validate_vo_sync,
    validate_zelva_pacing,
)


def test_build_caption_chunks_groups_2_to_3_words() -> None:
    words = [
        {"word": "November", "start": 0.0, "end": 0.5},
        {"word": "1916,", "start": 0.5, "end": 1.0},
        {"word": "a", "start": 1.0, "end": 1.2},
        {"word": "hospital", "start": 1.2, "end": 1.8},
        {"word": "ship", "start": 1.8, "end": 2.2},
        {"word": "sinks.", "start": 2.2, "end": 2.8},
    ]
    chunks = build_caption_chunks(words, chunk_size=3)
    assert len(chunks) == 2
    assert chunks[0].text == "November 1916, a"
    assert chunks[1].text == "hospital ship sinks."


def test_validate_zelva_pacing_fast_5s_and_long_end() -> None:
    fast_shots = [
        ZelvaShotSpec(shot_num=1, start_sec=0.0, end_sec=0.9, asset_path="s1.png"),
        ZelvaShotSpec(shot_num=2, start_sec=0.9, end_sec=1.8, asset_path="s2.png"),
        ZelvaShotSpec(shot_num=3, start_sec=1.8, end_sec=2.7, asset_path="s3.png"),
        ZelvaShotSpec(shot_num=4, start_sec=2.7, end_sec=3.6, asset_path="s4.png"),
        ZelvaShotSpec(shot_num=5, start_sec=3.6, end_sec=4.6, asset_path="s5.png"),
        ZelvaShotSpec(shot_num=6, start_sec=4.6, end_sec=9.5, asset_path="s6.png"),
    ]
    assert validate_zelva_pacing(fast_shots) == []


def test_compile_zelva_cartoon_scene_hybrid_assets(tmp_path: Path) -> None:
    captions = build_caption_chunks(
        [
            {"word": "Look", "start": 1.0, "end": 1.4},
            {"word": "after", "start": 1.4, "end": 1.8},
            {"word": "this.", "start": 1.8, "end": 2.2},
        ]
    )
    proj = ZelvaCartoonProject(
        slug="zelva-test",
        title="Zelva Hybrid Test",
        duration_sec=6.0,
        shots=[
            ZelvaShotSpec(
                shot_num=1,
                start_sec=0.0,
                end_sec=2.0,
                asset_kind="image",
                asset_path="shot_01.png",
                camera_motion="push_in",
                date_card="APRIL 1912",
            ),
            ZelvaShotSpec(
                shot_num=2,
                start_sec=2.0,
                end_sec=4.0,
                asset_kind="video_silent",
                asset_path="clip_02.mp4",
                is_clip=True,
            ),
            ZelvaShotSpec(
                shot_num=3,
                start_sec=4.0,
                end_sec=6.0,
                asset_kind="video_talk",
                asset_path="clip_03_talk.mp4",
                is_clip=True,
                talk_line="Look after this, will you?",
            ),
        ],
        captions=captions,
    )
    out_dir = tmp_path / "zelva"
    html_path = compile_zelva_cartoon_scene(proj, out_dir)
    html_txt = html_path.read_text(encoding="utf-8")
    css_txt = (out_dir / "styles.css").read_text(encoding="utf-8")
    js_txt = (out_dir / "timeline.js").read_text(encoding="utf-8")

    assert "APRIL 1912" in html_txt
    assert 'data-talk="true"' in html_txt
    assert "Look after this." in html_txt
    assert "#FACC15" in css_txt
    assert "top: 74%;" in css_txt
    assert "window.__seek = async" in js_txt


def test_build_zelva_motion_prompt_and_subclip_slicing(tmp_path: Path) -> None:
    prompt = build_zelva_motion_prompt("slow push-in", "character blinks slowly as rain falls")
    assert "slow push-in" in prompt
    assert "no spinning" in prompt
    assert "no morphing faces" in prompt

    proj = ZelvaCartoonProject(
        slug="zelva-slice-test",
        title="Slice Test",
        duration_sec=5.0,
        shots=[
            ZelvaShotSpec(shot_num=1, start_sec=0.0, end_sec=2.0, asset_kind="video_silent", asset_path="c.mp4", clip_start_sec=0.0, clip_end_sec=2.0, is_clip=True),
            ZelvaShotSpec(shot_num=2, start_sec=2.0, end_sec=5.0, asset_kind="video_silent", asset_path="c.mp4", clip_start_sec=2.5, clip_end_sec=5.5, is_clip=True),
        ],
    )
    out = compile_zelva_cartoon_scene(proj, tmp_path / "slice")
    js_txt = (out.parent / "timeline.js").read_text(encoding="utf-8")
    assert '"clipStart": 2.5' in js_txt
    assert '"clipEnd": 5.5' in js_txt

    long_mid = [
        ZelvaShotSpec(shot_num=1, start_sec=0.0, end_sec=4.0, asset_path="a.png"),
        ZelvaShotSpec(shot_num=2, start_sec=4.0, end_sec=9.0, asset_path="b.png"),
    ]
    warns = validate_zelva_pacing(long_mid)
    assert any("exceeds 3.2s" in w for w in warns)


def test_validate_vo_sync_passes_exact_and_catches_drift() -> None:
    chunks = [
        VoAudioChunk(chunk_id=1, start_sec=0.0, end_sec=1.8, narration_text="Desember 1971,"),
        VoAudioChunk(chunk_id=2, start_sec=1.8, end_sec=3.9, narration_text="pesawatnya hancur."),
    ]
    aligned = [
        ZelvaShotSpec(shot_num=1, start_sec=0.0, end_sec=1.8, asset_path="a.png", narration_text="Desember 1971,"),
        ZelvaShotSpec(shot_num=2, start_sec=1.8, end_sec=3.9, asset_path="b.png", narration_text="pesawatnya hancur.", transition="crossfade"),
    ]
    assert validate_vo_sync(aligned, chunks) == []

    drifted = [
        ZelvaShotSpec(shot_num=1, start_sec=0.0, end_sec=1.2, asset_path="a.png", narration_text="Desember 1971,"),
        ZelvaShotSpec(shot_num=2, start_sec=1.2, end_sec=3.9, asset_path="b.png", narration_text=""),
    ]
    errs = validate_vo_sync(drifted, chunks)
    assert len(errs) >= 2

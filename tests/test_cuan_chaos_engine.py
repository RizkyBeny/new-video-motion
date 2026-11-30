"""Unit tests for modules.cuan_chaos_engine."""

from pathlib import Path
from PIL import Image, ImageDraw

from modules.cuan_chaos_engine.scene_builder import (
    ActSpec,
    ArrowSpec,
    ClippingSpec,
    ContinuousWorldProject,
    CuanChaosProject,
    RansomTileSpec,
    WordCue,
    WorldActSpec,
    build_clipping_prompt,
    compile_continuous_world_scene,
    compile_cuan_chaos_scene,
)
from modules.cuan_chaos_engine.sticker_processor import make_die_cut_sticker


def test_die_cut_sticker_adds_cream_border(tmp_path: Path):
    raw = tmp_path / "raw_subject.png"
    im = Image.new("RGB", (200, 200), (255, 255, 255))
    draw = ImageDraw.Draw(im)
    draw.rectangle([60, 60, 140, 140], fill=(26, 26, 26))
    im.save(raw)

    out = make_die_cut_sticker(raw, tmp_path / "sticker.png", border_px=12)
    assert out.exists()
    res = Image.open(out).convert("RGBA")
    assert res.size[0] > 200 and res.size[1] > 200
    assert res.getpixel((2, 2))[3] == 0
    assert res.getpixel((72, 100))[3] == 255


def test_compile_cuan_chaos_scene(tmp_path: Path):
    prompt = build_clipping_prompt("vintage noodle bowl")
    assert "#1A1A1A" in prompt and "#C85A28" in prompt

    proj = CuanChaosProject(
        slug="demo-cuan",
        title="Demo Cuan Chaos",
        duration_sec=6.0,
        acts=[
            ActSpec(
                fig_num="01",
                title="Fakta Sejarah",
                start_sec=0.0,
                end_sec=6.0,
                clippings=[ClippingSpec(img_src="sticker.png", x=100, y=420, width=480)],
                ransom_tiles=[RansomTileSpec(text="1972", x=620, y=500, variant="terracotta")],
                arrows=[ArrowSpec(path_d="M 350 700 Q 520 650 610 560")],
            )
        ],
        word_cues=[WordCue(t=0.0, words=["Gimana", "sejarah", "Indomie?"], active=1)],
    )
    html_p, css_p, js_p = compile_cuan_chaos_scene(proj, tmp_path / "scene")
    assert html_p.exists() and css_p.exists() and js_p.exists()
    assert "FIG. 01" in html_p.read_text(encoding="utf-8")
    assert "#e6b83a" in css_p.read_text(encoding="utf-8")


def test_compile_continuous_world_scene(tmp_path: Path):
    proj = ContinuousWorldProject(
        slug="world-demo",
        title="World Demo",
        duration_sec=10.0,
        acts=[
            WorldActSpec(
                fig_num="01",
                narration_card="Berawal di Tanjung Perak 1927.",
                start_sec=0.0,
                end_sec=5.0,
                cam_x=540,
                cam_y=960,
                cam_zoom=1.05,
                clippings=[ClippingSpec(img_src="ship.png", x=200, y=600, width=500)],
                ransom_tiles=[RansomTileSpec(text="1927", x=300, y=1200)],
                cross_marks=[(450, 800, 90)],
            ),
            WorldActSpec(
                fig_num="02",
                narration_card="Ekspansi global 1985.",
                start_sec=5.0,
                end_sec=10.0,
                cam_x=1620,
                cam_y=960,
                cam_zoom=1.0,
            ),
        ],
    )
    html_p, css_p, js_p = compile_continuous_world_scene(proj, tmp_path / "world")
    assert html_p.exists() and css_p.exists() and js_p.exists()
    html_txt = html_p.read_text(encoding="utf-8")
    assert "world-canvas" in html_txt
    assert "hud-typewriter" in html_txt
    assert "power2.inOut" in js_p.read_text(encoding="utf-8")

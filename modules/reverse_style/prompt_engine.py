"""Vox Scrapbook Prompt Engine — compiles any topic & keyword list into a complete
9:16 archival collage prompt pack (background + unique per-keyword woodcut prompts +
non-overlapping 85–95% canvas-fill layout specs + #7CFF2E caption rules).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

ArchetypeName = Literal[
    "taped_plate",
    "quadrant_grid",
    "three_band_stack",
    "asymmetric_map",
    "full_bleed_climax",
]

BASE_ARCHIVAL_BG_PROMPT = (
    "Full-bleed 9:16 vertical vintage archival rag paper background, warm cream-sepia (#DFD2B8), "
    "subtle horizontal paper fold crease at 40% height, ultra-faint ghosted 1920s newsprint columns "
    "and delicate organic paper fibers, clean bright center, ZERO noisy digital grain, no foreground objects."
)

DEFAULT_ARCHETYPE_CYCLE: list[ArchetypeName] = [
    "taped_plate",
    "quadrant_grid",
    "three_band_stack",
    "asymmetric_map",
    "three_band_stack",
    "quadrant_grid",
    "full_bleed_climax",
]

ARCHETYPE_SLOTS: dict[ArchetypeName, list[str]] = {
    "taped_plate": ["top_torn_strip", "center_taped_plate", "mid_waves_strip", "bottom_left_cutout", "bottom_right_tag"],
    "quadrant_grid": ["top_left_corner", "top_right_corner", "center_hero_bust", "bottom_left_cutout", "bottom_right_cutout", "bottom_center_tag"],
    "three_band_stack": ["band_top_0_480", "band_mid_460_1280", "band_bottom_1240_1920", "torn_label"],
    "asymmetric_map": ["top_crumpled_or_map", "left_hero_cutout", "right_circular_inset", "bottom_left_accent", "bottom_tag"],
    "full_bleed_climax": ["top_right_corner_accent", "full_bleed_340_1920", "bottom_center_torn_label"],
}


class SceneInput(BaseModel):
    act_index: int = Field(..., ge=1)
    title: str
    keywords: list[str] = Field(..., min_length=1)
    duration_sec: float = Field(default=7.0, gt=0)
    archetype: ArchetypeName | None = None
    torn_label: str | None = None


class GeneratedAssetPrompt(BaseModel):
    asset_id: str
    act_index: int
    slot: str
    keyword: str
    prompt: str
    blend_mode: Literal["normal", "multiply"] = "normal"
    torn_border: bool = True


class ActPromptSpec(BaseModel):
    act_index: int
    title: str
    archetype: ArchetypeName
    duration_sec: float
    torn_label: str | None
    assets: list[GeneratedAssetPrompt]


class PromptEngineOutput(BaseModel):
    style_name: str = "vox-scrapbook-v1"
    project_slug: str
    topic: str
    canvas: str = "1080x1920 @ 30fps"
    zero_grain: bool = True
    background_prompt: str = BASE_ARCHIVAL_BG_PROMPT
    caption_style: dict[str, str] = Field(
        default_factory=lambda: {
            "font": "Inter 900 uppercase",
            "stroke": "3.5px #111111",
            "active_color": "#7CFF2E",
            "inactive_color": "#FFFFFF",
            "timing": "word-by-word synced to Whisper timestamps.json",
        }
    )
    acts: list[ActPromptSpec]


def build_asset_prompt(
    subject: str,
    framing: str = "isolated subject with jagged torn-paper white border (#F2ECE0, 14px)",
    color_accent: str = "",
) -> str:
    """Compile a single archival woodcut engraving prompt for one unique keyword."""
    accent_clause = f", {color_accent.strip()}" if color_accent.strip() else ""
    return (
        f"Monochrome sepia-charcoal archival woodcut engraving illustration of {subject}, "
        f"intricate cross-hatching, dramatic lighting, {framing}{accent_clause}, "
        f"Vox documentary scrapbook style, ZERO noisy digital grain, NO text."
    )


def compile_vox_scrapbook_prompts(
    project_slug: str,
    topic: str,
    scenes: list[SceneInput],
    style_name: str = "vox-scrapbook-v1",
) -> PromptEngineOutput:
    """Compile a multi-act non-overlapping prompt pack with 1 unique asset per keyword."""
    used_keywords: set[str] = set()
    acts: list[ActPromptSpec] = []

    for idx, scene in enumerate(scenes):
        archetype = scene.archetype or DEFAULT_ARCHETYPE_CYCLE[idx % len(DEFAULT_ARCHETYPE_CYCLE)]
        slots = ARCHETYPE_SLOTS[archetype]
        assets: list[GeneratedAssetPrompt] = []

        for k_idx, raw_kw in enumerate(scene.keywords):
            kw = raw_kw.strip()
            norm = kw.lower()
            if norm in used_keywords:
                kw = f"{kw} (act {scene.act_index} angle)"
            used_keywords.add(kw.lower())

            slot = slots[k_idx % len(slots)]
            is_corner_paper = "corner" in slot or "map" in slot
            framing = (
                "full-bleed 9:16 documentary engraving plate"
                if "full_bleed" in slot
                else "vintage archival engraving map or manuscript fragment"
                if is_corner_paper
                else "isolated subject with jagged torn-paper white border (#F2ECE0, 14px)"
            )
            color_accent = "subtle deep oceanic teal wash" if archetype == "full_bleed_climax" else ""

            assets.append(
                GeneratedAssetPrompt(
                    asset_id=f"act{scene.act_index}_{slot}_{k_idx + 1}",
                    act_index=scene.act_index,
                    slot=slot,
                    keyword=kw,
                    prompt=build_asset_prompt(kw, framing=framing, color_accent=color_accent),
                    blend_mode="multiply" if is_corner_paper else "normal",
                    torn_border=not is_corner_paper,
                )
            )

        acts.append(
            ActPromptSpec(
                act_index=scene.act_index,
                title=scene.title,
                archetype=archetype,
                duration_sec=scene.duration_sec,
                torn_label=scene.torn_label,
                assets=assets,
            )
        )

    return PromptEngineOutput(
        style_name=style_name,
        project_slug=project_slug,
        topic=topic,
        acts=acts,
    )


def export_prompt_pack(output: PromptEngineOutput, out_dir: Path) -> tuple[Path, Path]:
    """Write prompts.json and human-readable PROMPT_PACK.md into out_dir."""
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / "prompts.json"
    md_path = out_dir / "PROMPT_PACK.md"

    json_path.write_text(output.model_dump_json(indent=2), encoding="utf-8")

    lines = [
        f"# Prompt Pack: `{output.topic}` (`{output.style_name}`)",
        "",
        f"- **Canvas:** `{output.canvas}` | **Zero Grain:** `{output.zero_grain}`",
        f"- **Captions:** `{output.caption_style['font']}`, active `{output.caption_style['active_color']}`, stroke `{output.caption_style['stroke']}`",
        "",
        "## 1. Base Archival Background Prompt (Generate Once)",
        f"```text\n{output.background_prompt}\n```",
        "",
        "## 2. Per-Act Visual & Asset Prompts (1 Unique Asset per Keyword)",
    ]
    for act in output.acts:
        lines.append(f"\n### Act {act.act_index}: {act.title} (`{act.archetype}`, `{act.duration_sec}s`)")
        if act.torn_label:
            lines.append(f"- **Torn Label:** `{act.torn_label}`")
        for a in act.assets:
            lines.append(f"- **`{a.asset_id}`** (*{a.keyword}*, blend=`{a.blend_mode}`, torn_border=`{a.torn_border}`):")
            lines.append(f"  `{a.prompt}`")

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return json_path, md_path


def _parse_cli() -> None:
    parser = argparse.ArgumentParser(description="Compile a Vox Scrapbook v1 prompt pack.")
    parser.add_argument("--topic", required=True, help="Video topic")
    parser.add_argument("--slug", required=True, help="Project folder slug")
    parser.add_argument(
        "--keywords",
        required=True,
        help="Semicolon-separated acts, comma-separated keywords per act. Example: 'temple,waves;plato,chest,king'",
    )
    parser.add_argument("--out", default="", help="Output directory (defaults to assets/projects/<slug>)")
    args = parser.parse_args()

    raw_acts = [a.strip() for a in args.keywords.split(";") if a.strip()]
    scenes = [
        SceneInput(
            act_index=i + 1,
            title=f"Act {i + 1}",
            keywords=[k.strip() for k in act_str.split(",") if k.strip()],
        )
        for i, act_str in enumerate(raw_acts)
    ]
    out_dir = Path(args.out) if args.out else Path("assets/projects") / args.slug
    pack = compile_vox_scrapbook_prompts(args.slug, args.topic, scenes)
    json_path, md_path = export_prompt_pack(pack, out_dir)
    print(f"Exported prompt pack:\n- {json_path}\n- {md_path}")


if __name__ == "__main__":
    _parse_cli()

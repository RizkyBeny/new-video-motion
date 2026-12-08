"""CLI scaffold to start a new Zelva-Style Cartoon Short project (`zelva-cartoon-v1`)."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path

from modules.zelva_cartoon_engine import (
    ZelvaCaptionChunk,
    ZelvaCartoonProject,
    ZelvaShotSpec,
    build_caption_chunks,
    compile_zelva_cartoon_scene,
)

TEMPLATE_DIR = Path("templates/zelva-cartoon-v1")


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a new zelva-cartoon-v1 story project.")
    parser.add_argument("--slug", required=True, help="Story slug, e.g. violet-britannic-1916")
    parser.add_argument("--title", required=True, help="Short title")
    parser.add_argument("--audio", default="", help="Optional path to narration.mp3 or vo.wav")
    args = parser.parse_args()

    proj_dir = Path("assets/projects") / args.slug
    (proj_dir / "characters").mkdir(parents=True, exist_ok=True)
    (proj_dir / "batches").mkdir(parents=True, exist_ok=True)
    (proj_dir / "clips").mkdir(parents=True, exist_ok=True)

    # Copy style_block.txt into project folder (Step 3)
    shutil.copy2(TEMPLATE_DIR / "style_block.txt", proj_dir / "style_block.txt")
    if args.audio and Path(args.audio).exists():
        ext = Path(args.audio).suffix or ".mp3"
        shutil.copy2(args.audio, proj_dir / f"narration{ext}")

    # Create starter narration_timed.txt & shotlist.md (Step 2 & Step 4)
    (proj_dir / "narration_timed.txt").write_text(
        "00.00-05.00. [Replace with exact opening action sentence from your voiceover.]\n",
        encoding="utf-8",
    )
    (proj_dir / "shotlist.md").write_text(
        "| shot | in-out seconds | narration words | IMAGE PROMPT | MOTION PROMPT |\n"
        "| :--- | :--- | :--- | :--- | :--- |\n"
        "| 1 [CLIP] | 0.00-0.90 | Opening action | [style_block] Wide establishing... | slow push-in, ... keep the drawn 2D cel style exactly, no 3D, no realism, no morphing faces, no text, no music, no talking |\n",
        encoding="utf-8",
    )

    # Starter batch manifest (batches of 8 for Google Flow)
    (proj_dir / "batch_prompts.json").write_text(
        json.dumps({"batch_size": 8, "batches": []}, indent=2),
        encoding="utf-8",
    )

    # Compile starter scene to scenes/<slug>/
    starter_words = [
        {"word": "Opening", "start": 0.0, "end": 0.6},
        {"word": "action", "start": 0.6, "end": 1.2},
        {"word": "starts", "start": 1.2, "end": 1.8},
        {"word": "right", "start": 2.0, "end": 2.5},
        {"word": "now.", "start": 2.5, "end": 3.2},
    ]
    captions: list[ZelvaCaptionChunk] = build_caption_chunks(starter_words, chunk_size=3)
    proj = ZelvaCartoonProject(
        slug=args.slug,
        title=args.title,
        duration_sec=5.0,
        shots=[
            ZelvaShotSpec(
                shot_num=1,
                start_sec=0.0,
                end_sec=5.0,
                asset_kind="image",
                asset_path="../../templates/bisnis-bedah-v1/character_ref.png",
                camera_motion="push_in",
                date_card="NOVEMBER 1916",
            )
        ],
        captions=captions,
    )
    out_html = compile_zelva_cartoon_scene(proj, Path("scenes") / args.slug)
    print(f"Initialized zelva-cartoon-v1 project at {proj_dir} and scene at {out_html}")


if __name__ == "__main__":
    main()

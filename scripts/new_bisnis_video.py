"""Reusable CLI scaffold to invoke the isolated `bisnis-bedah-v1` template for any new topic."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from modules.bisnis_bedah_engine import BisnisBeatSpec, BisnisBedahProject, compile_bisnis_bedah_scene

TEMPLATE_DIR = Path("templates/bisnis-bedah-v1")


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold or compile a bisnis-bedah-v1 video project.")
    parser.add_argument("--slug", required=True, help="Project slug, e.g. bedah-franchise-teh")
    parser.add_argument("--title", required=True, help="Video title")
    parser.add_argument("--aspect", choices=["9:16", "16:9"], default="9:16")
    parser.add_argument("--watermark", default="@konglo.id")
    args = parser.parse_args()

    char_cfg = json.loads((TEMPLATE_DIR / "character.json").read_text(encoding="utf-8"))
    proj_assets = Path("assets/projects") / args.slug / "scenes"
    proj_assets.mkdir(parents=True, exist_ok=True)
    scene_dir = Path("scenes") / args.slug

    # Emit starter manifest referencing Mas Raka
    manifest = {
        "template": "bisnis-bedah-v1",
        "slug": args.slug,
        "title": args.title,
        "aspect_ratio": args.aspect,
        "character_ref": char_cfg["master_ref_path"],
        "flow_prompt_prefix": char_cfg["flow_prompt_prefix"],
        "poses": char_cfg["poses"],
    }
    (proj_assets.parent / "project_manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    sample = BisnisBedahProject(
        slug=args.slug,
        title=args.title,
        duration_sec=12.0,
        aspect_ratio=args.aspect,
        watermark=args.watermark,
        beats=[
            BisnisBeatSpec(
                beat_num=1,
                start_sec=0.0,
                end_sec=6.0,
                pill_tag="BEDAH BISNIS",
                headline=args.title,
                highlight_word=args.title.split()[-1],
                metric_label="MODAL AWAL",
                metric_value="Rp ...",
                sub_text="Hitung pelan-pelan angkanya sebelum terjun.",
                image_path="../../templates/bisnis-bedah-v1/character_ref.png",
            ),
            BisnisBeatSpec(
                beat_num=2,
                start_sec=6.0,
                end_sec=12.0,
                pill_tag="REALITA",
                headline="Berapa balik modalnya?",
                highlight_word="balik modalnya?",
                highlight_tone="gold",
                sub_text="Cek biaya tersembunyi dan alternatif investasinya.",
                image_path="../../templates/bisnis-bedah-v1/character_ref.png",
            ),
        ],
    )
    out_html = compile_bisnis_bedah_scene(sample, scene_dir)
    print(f"Initialized {args.slug} ({args.aspect}) -> {out_html}")


if __name__ == "__main__":
    main()

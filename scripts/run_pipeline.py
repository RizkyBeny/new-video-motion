"""Parallel production runner: executes Track A (Strict VO + Whisper) and Track B (Assets) concurrently."""

from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from modules.assets.cutout import make_paper_cutout
from modules.storyboard.planner import assert_hook_gate_passed
from modules.voiceover.align_whisper import extract_word_timestamps
from modules.voiceover.tts_client import generate_voiceover


def run_parallel_production(project_slug: str, raw_images: list[Path] | None = None) -> dict:
    """Run Voiceover+Alignment and Asset Cutouts in parallel after Hook & Storyboard approval."""
    project_dir = Path("assets/projects") / project_slug
    assert_hook_gate_passed(project_dir)

    sb_file = project_dir / "storyboard.json"
    if not sb_file.exists():
        raise FileNotFoundError(f"Missing storyboard.json in {project_dir}")

    storyboard = json.loads(sb_file.read_text(encoding="utf-8"))
    if not storyboard.get("approved"):
        raise RuntimeError("Storyboard must be approved before parallel production.")

    full_narration = " ".join(s["narration"] for s in storyboard["scenes"])
    vo_wav = project_dir / "vo.wav"
    ts_json = project_dir / "timestamps.json"

    def track_a_voice() -> dict:
        vo_meta = generate_voiceover(full_narration, vo_wav, alert_fn=print)
        words = extract_word_timestamps(vo_wav, ts_json)
        return {"voice": vo_meta, "word_count": len(words)}

    def track_b_assets() -> list[str]:
        cutouts: list[str] = []
        for img in raw_images or []:
            out = project_dir / "cutouts" / f"{img.stem}_cutout.png"
            make_paper_cutout(img, out)
            cutouts.append(str(out))
        return cutouts

    with ThreadPoolExecutor(max_workers=2) as pool:
        fut_a = pool.submit(track_a_voice)
        fut_b = pool.submit(track_b_assets)
        return {"track_a": fut_a.result(), "track_b": fut_b.result()}

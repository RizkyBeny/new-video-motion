"""Compile and build base video for a VO-synced `zelva-cartoon-v1` project."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from modules.zelva_cartoon_engine import (
    VoAudioChunk,
    ZelvaCartoonProject,
    ZelvaShotSpec,
    build_base_video,
    build_caption_chunks,
    compile_zelva_cartoon_scene,
    validate_vo_sync,
    validate_zelva_pacing,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate VO-sync, compile HTML scene, and build hybrid base video.")
    parser.add_argument("--slug", required=True, help="Project slug under assets/projects/<slug>")
    parser.add_argument("--title", default="", help="Optional video title")
    parser.add_argument("--shots", default="v4_shots.json", help="Shots JSON filename inside project dir")
    parser.add_argument("--chunks", default="audio_chunks.json", help="VO chunks JSON filename inside project dir")
    parser.add_argument("--ffmpeg", default="ffmpeg", help="Path to arm64 ffmpeg binary")
    parser.add_argument("--skip-base", action="store_true", help="Compile HTML scene only without FFmpeg base video")
    args = parser.parse_args()

    proj_dir = Path("assets/projects") / args.slug
    chunks = [VoAudioChunk(**d) for d in json.loads((proj_dir / args.chunks).read_text(encoding="utf-8"))]
    shots = [ZelvaShotSpec(**d) for d in json.loads((proj_dir / args.shots).read_text(encoding="utf-8"))]

    sync_errs = validate_vo_sync(shots, chunks)
    if sync_errs:
        raise SystemExit("VO-Sync failed:\n- " + "\n- ".join(sync_errs))

    pace_warns = validate_zelva_pacing(shots)
    for w in pace_warns:
        print("Pacing warning:", w)

    words = []
    for c in chunks:
        toks = [t for t in c.narration_text.split() if t.strip()]
        total_chars = sum(len(t) for t in toks) or 1
        cur = c.start_sec
        dur = c.end_sec - c.start_sec
        for t in toks:
            wd = dur * (len(t) / total_chars)
            words.append({"word": t, "start": round(cur, 2), "end": round(cur + wd, 2)})
            cur += wd

    project = ZelvaCartoonProject(
        slug=args.slug,
        title=args.title or args.slug,
        duration_sec=chunks[-1].end_sec,
        fps=30,
        shots=shots,
        captions=build_caption_chunks(words, chunk_size=3),
    )
    scene_dir = Path("scenes") / args.slug
    out_html = compile_zelva_cartoon_scene(project, scene_dir)
    print(f"Compiled scene: {out_html} ({len(shots)} shots, {len(project.captions)} captions)")

    if not args.skip_base:
        base_mp4 = proj_dir / f"{args.slug}_base.mp4"
        build_base_video(shots, scene_dir, base_mp4, args.ffmpeg)
        print(f"Built base video: {base_mp4}")


if __name__ == "__main__":
    main()

"""VO-First Chunking contract & validator locking every visual shot 1:1 to audio_chunks.json."""

from __future__ import annotations

from pydantic import BaseModel

from modules.zelva_cartoon_engine.scene_builder import ZelvaShotSpec


class VoAudioChunk(BaseModel):
    chunk_id: int
    start_sec: float
    end_sec: float
    narration_text: str
    scene_group: str = ""


def validate_vo_sync(
    shots: list[ZelvaShotSpec],
    chunks: list[VoAudioChunk],
    tolerance_sec: float = 0.05,
) -> list[str]:
    """Validate 1:1 chronological lock between shots and VO audio chunks."""
    errors: list[str] = []
    if len(shots) != len(chunks):
        errors.append(f"Shot count ({len(shots)}) != VO chunk count ({len(chunks)}).")
        return errors

    prev_end = 0.0
    for i, (shot, chunk) in enumerate(zip(shots, chunks)):
        if abs(shot.start_sec - chunk.start_sec) > tolerance_sec:
            errors.append(
                f"Shot {shot.shot_num} start ({shot.start_sec:.2f}s) != chunk {chunk.chunk_id} start ({chunk.start_sec:.2f}s)."
            )
        if abs(shot.end_sec - chunk.end_sec) > tolerance_sec:
            errors.append(
                f"Shot {shot.shot_num} end ({shot.end_sec:.2f}s) != chunk {chunk.chunk_id} end ({chunk.end_sec:.2f}s)."
            )
        if shot.end_sec <= shot.start_sec:
            errors.append(f"Shot {shot.shot_num} has non-positive duration.")
        if i > 0 and abs(shot.start_sec - prev_end) > tolerance_sec:
            errors.append(f"Timeline gap/overlap before shot {shot.shot_num}: {prev_end:.2f}s -> {shot.start_sec:.2f}s.")
        if not shot.narration_text.strip():
            errors.append(f"Shot {shot.shot_num} is missing narration_text for chunk {chunk.chunk_id}.")
        prev_end = shot.end_sec

    return errors

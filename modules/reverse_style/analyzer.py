"""Reference video frame extraction and style analysis."""

from __future__ import annotations

import subprocess
from pathlib import Path
from pydantic import BaseModel, Field


class StyleSpec(BaseModel):
    code_name: str = Field(pattern=r"^[a-z0-9][a-z0-9_-]{1,39}$")
    description: str
    palette: dict[str, str] = Field(
        default_factory=lambda: {
            "background": "#F4EFE6",
            "ink": "#18181B",
            "accent": "#E63946",
            "highlight": "#FDE047",
        }
    )
    typography: dict[str, str] = Field(
        default_factory=lambda: {
            "display": "Playfair Display",
            "body": "Inter",
            "mono": "JetBrains Mono",
        }
    )
    motion: dict[str, str] = Field(
        default_factory=lambda: {
            "primary_ease": "power3.out",
            "camera_drift": "continuous subtle 1.02x scale + 4px pan",
            "cutout_border": "4px solid #FFFFFF",
        }
    )
    pacing_wpm: int = 165
    visual_rules: list[str] = Field(default_factory=list)


def extract_reference_frames(video_path: Path, out_dir: Path, fps: float = 1.0) -> list[Path]:
    """Extract evenly spaced keyframes from a local reference video using ffmpeg."""
    if not video_path.exists():
        raise FileNotFoundError(f"Reference video not found: {video_path}")
    out_dir.mkdir(parents=True, exist_ok=True)
    pattern = out_dir / "ref_%04d.png"
    cmd = [
        "ffmpeg",
        "-y",
        "-i",
        str(video_path),
        "-vf",
        f"fps={fps}",
        str(pattern),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return sorted(out_dir.glob("ref_*.png"))

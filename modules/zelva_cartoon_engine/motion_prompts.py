"""Motion prompt helper enforcing the 6pdga1eoy3w Zelva Animation Commandments."""

from __future__ import annotations

from typing import Literal

CameraMove = Literal[
    "slow push-in",
    "gentle pull-back",
    "subtle pan left",
    "subtle pan right",
    "locked tripod",
]

ZELVA_MOTION_CONSTRAINTS = (
    "gentle subtle movement only, preserve exact 2D hand-drawn cel art style, "
    "no 3D, no morphing faces, no spinning, no flying objects, "
    "no text, no subtitles, no music, no talking"
)


def build_zelva_motion_prompt(camera_move: CameraMove, gentle_action: str) -> str:
    """Format a Flow video motion prompt with 1 slow camera move, 1 gentle action, and strict negative rules."""
    action = gentle_action.strip().rstrip(".")
    return f"{camera_move}, {action}, {ZELVA_MOTION_CONSTRAINTS}."

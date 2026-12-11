"""Minimalist Midnight-Navy Golden Orb Vector Motion + Procedural SFX Engine."""

from modules.golden_orb_engine.scene_builder import (
    GoldenOrbBeat,
    GoldenOrbProject,
    compile_golden_orb_scene,
)
from modules.golden_orb_engine.sfx_engine import SfxCue, render_sfx_track

__all__ = [
    "GoldenOrbBeat",
    "GoldenOrbProject",
    "SfxCue",
    "compile_golden_orb_scene",
    "render_sfx_track",
]

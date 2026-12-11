"""Reference episode, kept at the legacy import path.

The concrete data now lives in ``modules.quran_by_numbers_engine.projects``.
This module only re-exports the reference episode so old imports keep working.
"""

from __future__ import annotations

from modules.quran_by_numbers_engine.projects.quran_dalam_angka import PROJECT, SCRIPT_LINES

__all__ = ["PROJECT", "SCRIPT_LINES"]

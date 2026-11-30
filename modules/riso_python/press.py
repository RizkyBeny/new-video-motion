"""4-Plate Risograph Press in pure Python (Pillow + NumPy).
Supports knockout(), solid & halftone-screen ink plates (blue, navy, yellow, pink),
and subtle per-drawing registration jitter (drawings on twos).
"""

from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw

INK_RGB: dict[str, tuple[int, int, int]] = {
    "blue": (24, 62, 138),
    "navy": (10, 24, 58),
    "yellow": (245, 196, 48),
    "pink": (236, 78, 128),
    "paper": (244, 238, 224),
}


class RisoPress:
    """Multi-plate risograph compositor with knockout and halftone screen."""

    def __init__(self, width: int = 1600, height: int = 900) -> None:
        self.w = width
        self.h = height
        self._drawing_idx = 0
        self._plates: dict[str, Image.Image] = {}
        self._draws: dict[str, ImageDraw.ImageDraw] = {}
        # Precompute 45-degree halftone screen mask in [0, 1]
        yy, xx = np.mgrid[0:height, 0:width]
        u = (xx + yy) * (np.pi / 7.0)
        v = (xx - yy) * (np.pi / 7.0)
        self._halftone = 0.5 + 0.5 * np.sin(u) * np.sin(v)

    def begin(self, drawing_idx: int) -> None:
        """Start a new drawing (resets all ink plates)."""
        self._drawing_idx = drawing_idx
        self._plates = {
            name: Image.new("L", (self.w, self.h), 0)
            for name in INK_RGB
            if name != "paper"
        }
        self._draws = {k: ImageDraw.Draw(im) for k, im in self._plates.items()}

    def plate(self, name: str) -> ImageDraw.ImageDraw:
        return self._draws[name]

    def knockout_polygon(self, pts: list[tuple[float, float]]) -> None:
        """Knock out a polygon from all existing ink plates."""
        if len(pts) < 3:
            return
        for d in self._draws.values():
            d.polygon(pts, fill=0)

    def fill_polygon(self, pts: list[tuple[float, float]], spec: dict[str, float], knockout: bool = True) -> None:
        """Optionally knock out, then ink polygon across plates (key: 'ink' or 'ink.s')."""
        if len(pts) < 3:
            return
        if knockout:
            self.knockout_polygon(pts)
        for key, tone in spec.items():
            if not tone or tone <= 0:
                continue
            parts = key.split(".")
            name = parts[0]
            is_screen = len(parts) > 1 and parts[1] == "s"
            val = int(max(0, min(255, round(tone * (185 if is_screen else 255)))))
            self._draws[name].polygon(pts, fill=val)

    def stroke_polyline(
        self,
        pts: list[tuple[float, float]],
        width: float,
        spec: dict[str, float],
        knockout: bool = False,
    ) -> None:
        """Draw a smooth polyline across plates."""
        if len(pts) < 2:
            return
        w_int = max(1, int(round(width)))
        if knockout:
            for d in self._draws.values():
                d.line(pts, fill=0, width=w_int + 2, joint="curve")
        for key, tone in spec.items():
            if not tone or tone <= 0:
                continue
            parts = key.split(".")
            name = parts[0]
            is_screen = len(parts) > 1 and parts[1] == "s"
            val = int(max(0, min(255, round(tone * (205 if is_screen else 255)))))
            self._draws[name].line(pts, fill=val, width=w_int, joint="curve")

    def composite(self) -> Image.Image:
        """Composite all ink plates over night-blue risograph paper with subtle registration jitter."""
        canvas = np.full((self.h, self.w, 3), INK_RGB["paper"], dtype=np.float32)
        rng = np.random.default_rng(self._drawing_idx + 101)

        for name in ("blue", "navy", "yellow", "pink"):
            arr = np.asarray(self._plates[name], dtype=np.float32) / 255.0
            # Subtle per-plate riso registration shift (-1..1 px)
            dx = int(rng.integers(-1, 2))
            dy = int(rng.integers(-1, 2))
            if dx or dy:
                arr = np.roll(arr, shift=(dy, dx), axis=(0, 1))
            # Apply halftone modulation on mid-tones
            screen_mod = np.where((arr > 0.05) & (arr < 0.85), arr * (0.72 + 0.28 * self._halftone), arr)
            ink = np.array(INK_RGB[name], dtype=np.float32)
            # Risograph overprint blend (lerp toward ink color, darkened slightly on overlap)
            alpha = np.clip(screen_mod[..., None], 0.0, 1.0)
            canvas = canvas * (1.0 - alpha) + ink * alpha

        return Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8), mode="RGB")

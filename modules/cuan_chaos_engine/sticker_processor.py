"""Convert AI-generated white-background pen-and-ink illustrations into die-cut
white-bordered sticker PNGs (#F8F4EB, 12px contour) ready for GSAP motion.
"""

from __future__ import annotations

from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter


def _edge_connected_bg_mask(r: np.ndarray, g: np.ndarray, b: np.ndarray, threshold: int) -> np.ndarray:
    """Flood-fill from image borders so interior white highlights (faces, shirts) stay intact."""
    h, w = r.shape
    is_light = (r >= threshold) & (g >= threshold) & (b >= threshold)
    bg = np.zeros((h, w), dtype=bool)
    q: deque[tuple[int, int]] = deque()
    for x in range(w):
        if is_light[0, x]:
            bg[0, x] = True
            q.append((0, x))
        if is_light[h - 1, x] and not bg[h - 1, x]:
            bg[h - 1, x] = True
            q.append((h - 1, x))
    for y in range(h):
        if is_light[y, 0] and not bg[y, 0]:
            bg[y, 0] = True
            q.append((y, 0))
        if is_light[y, w - 1] and not bg[y, w - 1]:
            bg[y, w - 1] = True
            q.append((y, w - 1))
    while q:
        cy, cx = q.popleft()
        for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
            if 0 <= ny < h and 0 <= nx < w and not bg[ny, nx] and is_light[ny, nx]:
                bg[ny, nx] = True
                q.append((ny, nx))
    return bg


def make_die_cut_sticker(
    input_path: Path,
    output_path: Path,
    border_px: int = 12,
    border_rgb: tuple[int, int, int] = (248, 244, 235),
    white_threshold: int = 238,
) -> Path:
    """Strip edge-connected light/white background and wrap silhouette in a crisp die-cut sticker border."""
    im = Image.open(input_path).convert("RGBA")
    arr = np.array(im)
    r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]

    # If image is opaque (e.g. JPG/PNG on white), flood-fill key out outer white background
    if np.all(a > 245):
        is_bg = _edge_connected_bg_mask(r, g, b, white_threshold)
        alpha = np.where(is_bg, 0, 255).astype(np.uint8)
    else:
        alpha = a

    pad = border_px + 6
    w, h = im.size
    cw, ch = w + pad * 2, h + pad * 2

    fg = Image.fromarray(np.dstack([r, g, b, alpha]), mode="RGBA")
    fg_padded = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    fg_padded.paste(fg, (pad, pad))

    # Dilate alpha mask to form die-cut sticker contour
    mask = fg_padded.split()[3]
    k_size = border_px * 2 + 1
    dilated = mask.filter(ImageFilter.MaxFilter(k_size))
    # Slight smooth to remove pixel stair-stepping on contour
    dilated = dilated.filter(ImageFilter.GaussianBlur(radius=1.0))
    dilated = dilated.point(lambda p: 255 if p > 110 else 0)

    sticker = Image.new("RGBA", (cw, ch), (*border_rgb, 255))
    out = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    out.paste(sticker, (0, 0), dilated)
    out.alpha_composite(fg_padded)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    out.save(output_path, format="PNG")
    return output_path

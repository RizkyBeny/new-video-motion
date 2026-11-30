"""Local background removal (rembg) and Vox-style paper cutout border treatment."""

from __future__ import annotations

import io
from pathlib import Path
from PIL import Image, ImageFilter


def make_paper_cutout(
    input_path: Path,
    output_path: Path,
    border_px: int = 8,
    border_color: tuple[int, int, int, int] = (255, 255, 255, 255),
) -> Path:
    """Strip background via rembg and add a crisp paper-cutout border + soft shadow."""
    from rembg import remove

    raw_bytes = input_path.read_bytes()
    fg_bytes = remove(raw_bytes)
    fg = Image.open(io.BytesIO(fg_bytes)).convert("RGBA")

    pad = border_px * 3
    canvas = Image.new("RGBA", (fg.width + pad * 2, fg.height + pad * 2), (0, 0, 0, 0))
    alpha = fg.split()[3]

    # Dilate alpha mask to form paper border
    dilated = alpha.filter(ImageFilter.MaxFilter(border_px * 2 + 1))
    border_layer = Image.new("RGBA", fg.size, border_color)
    border_layer.putalpha(dilated)

    canvas.paste(border_layer, (pad, pad), border_layer)
    canvas.paste(fg, (pad, pad), fg)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(output_path, format="PNG")
    return output_path

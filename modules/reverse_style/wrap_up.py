"""Freeze a reverse-engineered video style into a reusable Structured Style Pack."""

from __future__ import annotations

from pathlib import Path
from modules.reverse_style.analyzer import StyleSpec


def wrap_up_template(spec: StyleSpec, templates_root: Path = Path("templates")) -> Path:
    """Package a finalized StyleSpec into templates/<code_name>/."""
    pack_dir = templates_root / spec.code_name
    skeleton_dir = pack_dir / "skeleton"
    skeleton_dir.mkdir(parents=True, exist_ok=True)

    # 1. style.json
    (pack_dir / "style.json").write_text(spec.model_dump_json(indent=2), encoding="utf-8")

    # 2. prompt.md
    rules_md = "\n".join(f"- {r}" for r in spec.visual_rules) or "- Paper-cutout collage with tactile micro-SFX"
    prompt_md = (
        f"# Style Template: `{spec.code_name}`\n\n"
        f"{spec.description}\n\n"
        f"## Pacing & Motion\n"
        f"- Target narration speed: ~{spec.pacing_wpm} WPM\n"
        f"- Primary GSAP Easing: `{spec.motion.get('primary_ease', 'power3.out')}`\n"
        f"- Camera Drift: {spec.motion.get('camera_drift', 'subtle continuous drift')}\n"
        f"- Cutout Treatment: {spec.motion.get('cutout_border', '4px solid #FFFFFF')}\n\n"
        f"## Visual Rules\n{rules_md}\n"
    )
    (pack_dir / "prompt.md").write_text(prompt_md, encoding="utf-8")

    # 3. skeleton/styles.css
    bg = spec.palette.get("background", "#F4EFE6")
    ink = spec.palette.get("ink", "#18181B")
    accent = spec.palette.get("accent", "#E63946")
    highlight = spec.palette.get("highlight", "#FDE047")
    display_font = spec.typography.get("display", "Playfair Display")
    body_font = spec.typography.get("body", "Inter")

    css = (
        f":root {{\n"
        f"  --bg: {bg};\n"
        f"  --ink: {ink};\n"
        f"  --accent: {accent};\n"
        f"  --highlight: {highlight};\n"
        f"  --font-display: '{display_font}', serif;\n"
        f"  --font-body: '{body_font}', sans-serif;\n"
        f"}}\n\n"
        f"html, body {{\n"
        f"  margin: 0; padding: 0; width: 1080px; height: 1920px;\n"
        f"  overflow: hidden; background: var(--bg); color: var(--ink);\n"
        f"  font-family: var(--font-body);\n"
        f"}}\n"
    )
    (skeleton_dir / "styles.css").write_text(css, encoding="utf-8")

    # 4. skeleton/index.html
    html = (
        "<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
        "  <meta charset=\"UTF-8\" />\n"
        f"  <title>{spec.code_name}</title>\n"
        "  <link rel=\"stylesheet\" href=\"styles.css\" />\n"
        "</head>\n<body>\n"
        "  <main id=\"stage\" data-template=\"" + spec.code_name + "\"></main>\n"
        "</body>\n</html>\n"
    )
    (skeleton_dir / "index.html").write_text(html, encoding="utf-8")

    return pack_dir

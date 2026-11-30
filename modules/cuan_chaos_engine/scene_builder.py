"""Compile CuanChaosProject & ContinuousWorldProject specs into HTML/CSS/SVG/GSAP
scenes modeled 1:1 on sejarah_indomie_cuan_chaos_9x16.mp4 & the Visual Director Brief.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field


class ClippingSpec(BaseModel):
    img_src: str
    x: int
    y: int
    width: int
    rotate_deg: float = 0.0
    enter_delay: float = 0.25
    from_x: int = -80
    from_y: int = 40


class RansomTileSpec(BaseModel):
    text: str
    x: int
    y: int
    variant: Literal["charcoal", "terracotta"] = "charcoal"
    rotate_deg: float = -2.0
    enter_delay: float = 0.45


class ArrowSpec(BaseModel):
    path_d: str
    color: Literal["ink", "terracotta"] = "ink"
    enter_delay: float = 0.6


class MarginNoteSpec(BaseModel):
    text: str
    x: int
    y: int
    rotate_deg: float = -4.0


class ActSpec(BaseModel):
    fig_num: str = Field(..., description="e.g. '01', '02'")
    kicker: str = Field(default="FAKTA SEJARAH")
    title: str
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    pan_x: int = 0
    pan_y: int = 0
    zoom_to: float = 1.04
    clippings: list[ClippingSpec] = Field(default_factory=list)
    ransom_tiles: list[RansomTileSpec] = Field(default_factory=list)
    arrows: list[ArrowSpec] = Field(default_factory=list)
    margin_notes: list[MarginNoteSpec] = Field(default_factory=list)


class WordCue(BaseModel):
    t: float
    words: list[str]
    active: int


class CuanChaosProject(BaseModel):
    slug: str
    title: str
    duration_sec: float = Field(..., gt=0.0)
    fps: int = 30
    acts: list[ActSpec]
    word_cues: list[WordCue] = Field(default_factory=list)


class WorldActSpec(BaseModel):
    fig_num: str
    kicker: str = "FAKTA SEJARAH"
    narration_card: str
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    cam_x: int = Field(..., description="World X coordinate at end of act")
    cam_y: int = Field(..., description="World Y coordinate at end of act")
    cam_zoom: float = Field(default=1.0, gt=0.2)
    cam_start_x: int | None = None
    cam_start_y: int | None = None
    cam_start_zoom: float | None = None
    clippings: list[ClippingSpec] = Field(default_factory=list)
    ransom_tiles: list[RansomTileSpec] = Field(default_factory=list)
    arrows: list[ArrowSpec] = Field(default_factory=list)
    margin_notes: list[MarginNoteSpec] = Field(default_factory=list)
    cross_marks: list[tuple[int, int, int]] = Field(
        default_factory=list, description="List of (cx, cy, size) progressive X marks"
    )
    pill_labels: list[tuple[str, int, int, float]] = Field(
        default_factory=list, description="List of (text, x, y, enter_delay) terracotta pill labels"
    )


class ContinuousWorldProject(BaseModel):
    slug: str
    title: str
    duration_sec: float = Field(..., gt=0.0)
    fps: int = 30
    world_width: int = 4320
    world_height: int = 2200
    acts: list[WorldActSpec]
    word_cues: list[WordCue] = Field(default_factory=list)


def build_clipping_prompt(subject: str) -> str:
    """Generate the canonical AI prompt for a pen-and-ink clipping asset."""
    return (
        f"Archival pen-and-ink stipple and cross-hatching editorial illustration of {subject}, "
        f"bold black ink linework (#1A1A1A) with selective burnt terracotta orange accent (#C85A28), "
        f"isolated centered subject on a solid pure white background, flat editorial print lighting, "
        f"ZERO noisy digital grain, NO text, NO border, NO frame."
    )


_CSS_TEMPLATE = """@import url('https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@700&family=Inter:wght@600;800&family=Playfair+Display:wght@700;800&display=swap');

* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; width: 1080px; height: 1920px;
  overflow: hidden; background: #f4ece0; font-family: 'Inter', sans-serif;
}
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background-color: #f4ece0;
  background-image: radial-gradient(rgba(26, 26, 26, 0.06) 1.2px, transparent 1.2px);
  background-size: 22px 22px;
}
.scene { position: absolute; inset: 0; opacity: 0; visibility: hidden; }
.camera-rig { position: absolute; inset: 0; transform-origin: 50% 45%; }

.fig-badge {
  position: absolute; top: 44px; left: 44px; width: 132px; height: 146px;
  background: #c85a28; color: #f8f4eb; z-index: 25;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  box-shadow: 8px 10px 18px rgba(26, 26, 26, 0.22);
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 26px), calc(100% - 26px) 100%, 0 100%);
}
.fig-badge::after {
  content: ''; position: absolute; right: 0; bottom: 0; width: 26px; height: 26px;
  background: #963f18;
}
.fig-label { font-family: 'Playfair Display', serif; font-size: 26px; font-weight: 700; letter-spacing: 1px; }
.fig-num { font-family: 'Playfair Display', serif; font-size: 54px; font-weight: 800; line-height: 1; }

.index-pill {
  position: absolute; top: 52px; left: 204px; right: 44px;
  background: #f8f4eb; border: 2px solid #c85a28; border-radius: 10px;
  padding: 16px 26px; z-index: 25;
  box-shadow: 6px 8px 14px rgba(26, 26, 26, 0.14);
}
.index-kicker { font-size: 22px; font-weight: 800; color: #c85a28; letter-spacing: 1.5px; text-transform: uppercase; }
.index-title { font-family: 'Inter', sans-serif; font-size: 30px; font-weight: 800; color: #1a1a1a; margin-top: 4px; }

.clipping {
  position: absolute; z-index: 12;
  filter: drop-shadow(10px 14px 12px rgba(26, 26, 26, 0.28));
}
.clipping img { width: 100%; display: block; }

.ransom-tile {
  position: absolute; padding: 10px 22px; z-index: 18;
  font-family: 'Anton', sans-serif; font-size: 72px; letter-spacing: 4px;
  box-shadow: 8px 10px 0px rgba(26, 26, 26, 0.24);
  clip-path: polygon(2% 3%, 98% 0%, 100% 96%, 91% 100%, 3% 98%);
}
.tile-charcoal { background: #1a1a1a; color: #f8f4eb; }
.tile-terracotta { background: #c85a28; color: #f8f4eb; }

.margin-note {
  position: absolute; font-family: 'Caveat', cursive; font-size: 34px;
  color: #5c5346; z-index: 14; pointer-events: none;
}

svg.arrow-layer { position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 16; pointer-events: none; }

#subtitle-pill {
  position: absolute; bottom: 130px; left: 54px; right: 54px;
  background: #1e1e1e; border-radius: 18px; padding: 24px 32px;
  text-align: center; z-index: 35;
  box-shadow: 0 14px 28px rgba(0, 0, 0, 0.28);
  font-family: 'Inter', sans-serif; font-weight: 800; font-size: 40px; line-height: 1.3;
}
.w-inactive { color: #ffffff; margin: 0 6px; }
.w-active { color: #e6b83a; margin: 0 6px; }
"""


def compile_cuan_chaos_scene(project: CuanChaosProject, out_dir: Path) -> tuple[Path, Path, Path]:
    """Generate index.html, styles.css, and timeline.js for a CuanChaosProject."""
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / "index.html"
    css_path = out_dir / "styles.css"
    js_path = out_dir / "timeline.js"

    sections_html: list[str] = []
    acts_js_meta: list[dict] = []

    for idx, act in enumerate(project.acts):
        sec_id = f"act_{idx + 1}"
        clips_html = "\n".join(
            f'        <div class="clipping" data-delay="{c.enter_delay}" data-fx="{c.from_x}" data-fy="{c.from_y}" '
            f'style="left:{c.x}px; top:{c.y}px; width:{c.width}px; transform:rotate({c.rotate_deg}deg);">'
            f'<img src="{c.img_src}" alt="clipping" /></div>'
            for c in act.clippings
        )
        tiles_html = "\n".join(
            f'        <div class="ransom-tile tile-{t.variant}" data-delay="{t.enter_delay}" '
            f'style="left:{t.x}px; top:{t.y}px; transform:rotate({t.rotate_deg}deg);">{t.text}</div>'
            for t in act.ransom_tiles
        )
        notes_html = "\n".join(
            f'        <div class="margin-note" style="left:{n.x}px; top:{n.y}px; transform:rotate({n.rotate_deg}deg);">{n.text}</div>'
            for n in act.margin_notes
        )
        arrows_html = "\n".join(
            f'          <path class="dashed-arrow" data-delay="{a.enter_delay}" d="{a.path_d}" fill="none" '
            f'stroke="{"#1a1a1a" if a.color == "ink" else "#c85a28"}" stroke-width="5" '
            f'stroke-dasharray="14 10" stroke-linecap="round" '
            f'marker-end="url(#head-{a.color}-{sec_id})" />'
            for a in act.arrows
        )

        sections_html.append(
            f'    <section class="scene" id="{sec_id}">\n'
            f'      <div class="fig-badge"><span class="fig-label">FIG.</span><span class="fig-num">{act.fig_num}</span></div>\n'
            f'      <div class="index-pill"><div class="index-kicker">FIG. {act.fig_num} • {act.kicker}</div>'
            f'<div class="index-title">{act.title}</div></div>\n'
            f'      <div class="camera-rig" data-panx="{act.pan_x}" data-pany="{act.pan_y}" data-zoom="{act.zoom_to}">\n'
            f'{clips_html}\n'
            f'{tiles_html}\n'
            f'{notes_html}\n'
            f'        <svg class="arrow-layer" viewBox="0 0 1080 1920">\n'
            f'          <defs>\n'
            f'            <marker id="head-ink-{sec_id}" markerWidth="12" markerHeight="12" refX="9" refY="6" orient="auto"><path d="M1,1 L10,6 L1,11 Z" fill="#1a1a1a" /></marker>\n'
            f'            <marker id="head-terracotta-{sec_id}" markerWidth="12" markerHeight="12" refX="9" refY="6" orient="auto"><path d="M1,1 L10,6 L1,11 Z" fill="#c85a28" /></marker>\n'
            f'          </defs>\n'
            f'{arrows_html}\n'
            f'        </svg>\n'
            f'      </div>\n'
            f'    </section>'
        )
        acts_js_meta.append({"id": f"#{sec_id}", "start": act.start_sec, "end": act.end_sec})

    html = (
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n'
        '  <meta charset="UTF-8" />\n'
        f'  <title>{project.title}</title>\n'
        '  <link rel="stylesheet" href="styles.css" />\n'
        '  <script src="../../node_modules/gsap/dist/gsap.min.js"></script>\n'
        '</head>\n<body>\n'
        f'  <main id="stage" data-fps="{project.fps}" data-duration="{project.duration_sec}">\n'
        + "\n".join(sections_html)
        + '\n    <div id="subtitle-pill"></div>\n'
        '  </main>\n'
        '  <script src="timeline.js"></script>\n'
        '</body>\n</html>\n'
    )

    cues_json = json.dumps([c.model_dump() for c in project.word_cues], ensure_ascii=False)
    acts_json = json.dumps(acts_js_meta)

    js = f"""const WORD_CUES = {cues_json};
const ACTS = {acts_json};
const subEl = document.getElementById("subtitle-pill");

function renderSubtitleAt(t) {{
  if (!WORD_CUES.length) {{ subEl.style.display = "none"; return; }}
  let current = WORD_CUES[0];
  for (let i = 0; i < WORD_CUES.length; i++) {{
    if (WORD_CUES[i].t <= t) current = WORD_CUES[i];
    else break;
  }}
  subEl.innerHTML = current.words
    .map((w, i) => `<span class="${{i === current.active ? 'w-active' : 'w-inactive'}}">${{w}}</span>`)
    .join("");
}}

const tl = gsap.timeline({{ paused: true, defaults: {{ ease: "power3.out" }} }});

ACTS.forEach((act, idx) => {{
  const el = document.querySelector(act.id);
  const rig = el.querySelector(".camera-rig");
  const badge = el.querySelector(".fig-badge");
  const pill = el.querySelector(".index-pill");
  const dur = Math.max(0.5, act.end - act.start);

  tl.set(el, {{ autoAlpha: 1 }}, act.start);
  if (badge) tl.from(badge, {{ y: -40, opacity: 0, duration: 0.35 }}, act.start);
  if (pill) tl.from(pill, {{ x: 40, opacity: 0, duration: 0.35 }}, act.start + 0.05);

  if (rig) {{
    const px = Number(rig.dataset.panx || 0);
    const py = Number(rig.dataset.pany || 0);
    const z = Number(rig.dataset.zoom || 1.04);
    tl.to(rig, {{ x: px, y: py, scale: z, duration: dur, ease: "none" }}, act.start);
  }}

  el.querySelectorAll(".clipping").forEach((c) => {{
    const delay = Number(c.dataset.delay || 0.2);
    const fx = Number(c.dataset.fx || -60);
    const fy = Number(c.dataset.fy || 30);
    tl.from(c, {{ x: fx, y: fy, scale: 0.88, opacity: 0, duration: 0.45, ease: "back.out(1.4)" }}, act.start + delay);
  }});

  el.querySelectorAll(".ransom-tile").forEach((tile) => {{
    const delay = Number(tile.dataset.delay || 0.45);
    tl.from(tile, {{ scale: 0.65, opacity: 0, duration: 0.3, ease: "back.out(1.8)" }}, act.start + delay);
  }});

  el.querySelectorAll(".dashed-arrow").forEach((p) => {{
    const len = typeof p.getTotalLength === "function" ? p.getTotalLength() : 300;
    const delay = Number(p.dataset.delay || 0.6);
    tl.set(p, {{ strokeDasharray: "14 10", strokeDashoffset: len, opacity: 0.95 }}, act.start);
    tl.to(p, {{ strokeDashoffset: 0, duration: 0.65, ease: "power2.out" }}, act.start + delay);
  }});

  if (idx < ACTS.length - 1) {{
    tl.set(el, {{ autoAlpha: 0 }}, act.end);
  }}
}});

window.__seek = (sec) => {{
  tl.seek(sec, false);
  renderSubtitleAt(sec);
}};
window.__seek(0);
"""

    html_path.write_text(html, encoding="utf-8")
    css_path.write_text(_CSS_TEMPLATE, encoding="utf-8")
    js_path.write_text(js, encoding="utf-8")
    return html_path, css_path, js_path


_WORLD_CSS = """@import url('https://fonts.googleapis.com/css2?family=Anton&family=Caveat:wght@700&family=Inter:wght@600;800&family=Playfair+Display:wght@700;800&display=swap');

* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; width: 1080px; height: 1920px;
  overflow: hidden; background: #f4ece0; font-family: 'Inter', sans-serif;
}
#viewport {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background: #f4ece0;
}
/* Subtle corner vignette for analog paper depth */
#viewport::after {
  content: ''; position: absolute; inset: 0; pointer-events: none; z-index: 40;
  background: radial-gradient(circle at 50% 50%, transparent 62%, rgba(42, 32, 20, 0.22) 100%);
}
/* Continuous World Canvas (3x-4x viewport width) */
#world-canvas {
  position: absolute; top: 0; left: 0; transform-origin: 0 0;
  background-color: #f4ece0;
  background-image:
    radial-gradient(rgba(26, 26, 26, 0.055) 1.2px, transparent 1.2px),
    linear-gradient(to right, rgba(26, 26, 26, 0.045) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(26, 26, 26, 0.045) 1px, transparent 1px);
  background-size: 22px 22px, 540px 540px, 540px 540px;
}

/* Folded Note Card Anchor (Top-Left HUD — DgLZ6l_zXPm Serif Editorial Style) */
#hud-card {
  position: absolute; top: 44px; left: 44px; width: 560px;
  background: #f3ece0; border: 1.5px solid rgba(26, 26, 26, 0.16);
  padding: 46px 28px 26px 28px; z-index: 30;
  box-shadow: 10px 14px 22px rgba(26, 26, 26, 0.22);
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - 26px), calc(100% - 26px) 100%, 0 100%);
}
#hud-card::before {
  content: ''; position: absolute; left: 0; right: 0; top: 52%; height: 1.5px;
  background: rgba(26, 26, 26, 0.08); pointer-events: none;
}
#hud-card::after {
  content: ''; position: absolute; right: 0; bottom: 0; width: 26px; height: 26px;
  background: #dfd3bd; border-top: 1px solid rgba(26,26,26,0.18); border-left: 1px solid rgba(26,26,26,0.18);
}
#fig-badge {
  position: absolute; top: 14px; left: 18px;
  background: #c85a28; color: #f8f4eb; padding: 4px 12px; border-radius: 3px;
  display: inline-flex; gap: 6px; align-items: baseline;
}
#fig-label { font-family: 'Playfair Display', serif; font-size: 18px; font-weight: 700; letter-spacing: 1px; }
#fig-num { font-family: 'Playfair Display', serif; font-size: 20px; font-weight: 800; line-height: 1; }
#hud-kicker { display: none; }
#hud-typewriter {
  font-family: 'Playfair Display', serif; font-size: 35px; font-weight: 700; color: #1a1a1a;
  margin-top: 4px; min-height: 92px; line-height: 1.24;
}

/* Terracotta Editorial Pill Labels (e.g. TANJUNG PERAK, ARAB SAUDI) */
.terra-pill {
  position: absolute; background: #c85a28; color: #f8f4eb;
  font-family: 'Inter', sans-serif; font-size: 26px; font-weight: 800; letter-spacing: 1.5px;
  text-transform: uppercase; padding: 9px 20px; border-radius: 5px; z-index: 19;
  box-shadow: 6px 8px 0px rgba(26, 26, 26, 0.24); white-space: nowrap;
}

/* World Elements */
.clipping {
  position: absolute; z-index: 12;
  filter: drop-shadow(12px 16px 14px rgba(26, 26, 26, 0.30));
}
.clipping img { width: 100%; display: block; }

/* Letter-by-letter Ransom-Note Collage Tiles */
.ransom-group {
  position: absolute; display: flex; gap: 11px; z-index: 18;
}
.ransom-char {
  display: inline-block; padding: 10px 20px;
  font-family: 'Anton', sans-serif; font-size: 76px; line-height: 1;
  box-shadow: 8px 10px 0px rgba(26, 26, 26, 0.25);
}
.rc-charcoal { background: #1a1a1a; color: #f8f4eb; }
.rc-terracotta { background: #c85a28; color: #f8f4eb; }
.rc-cream { background: #f8f4eb; color: #1a1a1a; border: 2px solid #1a1a1a; }

.margin-note {
  position: absolute; font-family: 'Caveat', cursive; font-size: 46px;
  color: #4a4238; z-index: 14; pointer-events: none;
}

.compass-rose {
  position: absolute; width: 190px; height: 190px; opacity: 0.45; z-index: 8; pointer-events: none;
}

svg.world-vectors { position: absolute; inset: 0; z-index: 22; pointer-events: none; }

/* Minimalist #1E1E1E Bottom Subtitle Pill with #E6B83A Active Word */
#subtitle-pill {
  position: absolute; bottom: 88px; left: 50%; transform: translateX(-50%);
  max-width: 920px; width: fit-content;
  background: rgba(30, 30, 30, 0.94); border-radius: 14px; padding: 14px 26px;
  text-align: center; z-index: 35; white-space: nowrap;
  box-shadow: 0 10px 24px rgba(0, 0, 0, 0.25);
  font-family: 'Inter', sans-serif; font-weight: 800; font-size: 34px; line-height: 1.25;
}
.w-inactive { color: #ffffff; margin: 0 5px; }
.w-active { color: #e6b83a; margin: 0 5px; }
"""


def compile_continuous_world_scene(project: ContinuousWorldProject, out_dir: Path) -> tuple[Path, Path, Path]:
    """Compile a Continuous World Canvas (no hard cuts) with virtual 2D camera pan/zoom."""
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / "index.html"
    css_path = out_dir / "styles.css"
    js_path = out_dir / "timeline.js"

    clips_html: list[str] = []
    tiles_html: list[str] = []
    pills_html: list[str] = []
    notes_html: list[str] = []
    arrows_html: list[str] = []
    compass_html: list[str] = []
    acts_meta: list[dict] = []

    # Cartographic vertical dashed meridian lines across the continuous world
    for mx in range(360, project.world_width, 540):
        arrows_html.append(
            f'        <line x1="{mx}" y1="0" x2="{mx}" y2="{project.world_height}" '
            f'stroke="rgba(26,26,26,0.22)" stroke-width="2.5" stroke-dasharray="12 10" />'
        )

    for idx, act in enumerate(project.acts):
        for c in act.clippings:
            clips_html.append(
                f'      <div class="clipping world-el" data-t="{act.start_sec + c.enter_delay:.2f}" '
                f'data-fx="{c.from_x}" data-fy="{c.from_y}" '
                f'style="left:{c.x}px; top:{c.y}px; width:{c.width}px; transform:rotate({c.rotate_deg}deg);">'
                f'<img src="{c.img_src}" alt="clipping" /></div>'
            )

        for p_text, px, py, p_delay in act.pill_labels:
            pills_html.append(
                f'      <div class="terra-pill world-pop" data-t="{act.start_sec + p_delay:.2f}" '
                f'style="left:{px}px; top:{py}px;">{p_text}</div>'
            )

        for t_item in act.ransom_tiles:
            chars_spans = []
            for ch_idx, ch in enumerate(t_item.text):
                if ch == " ":
                    chars_spans.append('<span style="width:18px;"></span>')
                    continue
                cls = ["rc-charcoal", "rc-terracotta", "rc-cream"][(ch_idx + (1 if t_item.variant == "terracotta" else 0)) % 3]
                rot = ((ch_idx % 3) - 1) * 3.0 + t_item.rotate_deg
                chars_spans.append(
                    f'<span class="ransom-char {cls}" data-t="{act.start_sec + t_item.enter_delay + ch_idx * 0.08:.2f}" '
                    f'style="transform:rotate({rot}deg);">{ch}</span>'
                )
            tiles_html.append(
                f'      <div class="ransom-group" style="left:{t_item.x}px; top:{t_item.y}px;">{"".join(chars_spans)}</div>'
            )

        for n in act.margin_notes:
            notes_html.append(
                f'      <div class="margin-note" style="left:{n.x}px; top:{n.y}px; transform:rotate({n.rotate_deg}deg);">{n.text}</div>'
            )

        for a_idx, a in enumerate(act.arrows):
            col = "#1a1a1a" if a.color == "ink" else "#c85a28"
            head = "head-ink" if a.color == "ink" else "head-terracotta"
            mid = f"trim-{idx}-{a_idx}"
            t_start = act.start_sec + a.enter_delay
            arrows_html.append(
                f'        <mask id="{mid}" maskUnits="userSpaceOnUse" x="0" y="0" width="{project.world_width}" height="{project.world_height}">'
                f'<path class="trim-mask" data-t="{t_start:.2f}" d="{a.path_d}" '
                f'fill="none" stroke="#ffffff" stroke-width="28" stroke-linecap="round" /></mask>\n'
                f'        <path class="dashed-visible" data-t="{t_start:.2f}" d="{a.path_d}" mask="url(#{mid})" '
                f'fill="none" stroke="{col}" stroke-width="6" stroke-dasharray="14 10" stroke-linecap="round" '
                f'marker-end="url(#{head})" />'
            )

        for cx, cy, sz in act.cross_marks:
            h = sz // 2
            arrows_html.append(
                f'        <path class="prog-stroke" data-t="{act.start_sec + 0.55:.2f}" '
                f'd="M {cx-h} {cy-h} L {cx+h} {cy+h} M {cx+h} {cy-h} L {cx-h} {cy+h}" '
                f'fill="none" stroke="#c85a28" stroke-width="10" stroke-linecap="round" />'
            )

        # Compass rose in bottom-right corner of each camera zone
        compass_x = act.cam_x + 330
        compass_y = act.cam_y + 520
        compass_html.append(
            f'      <svg class="compass-rose" style="left:{compass_x}px; top:{compass_y}px;" viewBox="0 0 100 100">'
            f'<circle cx="50" cy="50" r="42" fill="none" stroke="#1a1a1a" stroke-width="1.5" stroke-dasharray="4 4"/>'
            f'<polygon points="50,6 57,43 94,50 57,57 50,94 43,57 6,50 43,43" fill="none" stroke="#1a1a1a" stroke-width="2"/>'
            f'<polygon points="50,6 54,46 50,50" fill="#c85a28"/></svg>'
        )

        acts_meta.append({
            "fig": act.fig_num,
            "kicker": act.kicker,
            "text": act.narration_card,
            "start": act.start_sec,
            "end": act.end_sec,
            "sx": act.cam_start_x if act.cam_start_x is not None else act.cam_x - 35,
            "sy": act.cam_start_y if act.cam_start_y is not None else act.cam_y,
            "sz": act.cam_start_zoom if act.cam_start_zoom is not None else round(act.cam_zoom + 0.08, 3),
            "cx": act.cam_x,
            "cy": act.cam_y,
            "zoom": act.cam_zoom,
        })

    html = (
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n'
        '  <meta charset="UTF-8" />\n'
        f'  <title>{project.title}</title>\n'
        '  <link rel="stylesheet" href="styles.css" />\n'
        '  <script src="../../node_modules/gsap/dist/gsap.min.js"></script>\n'
        '</head>\n<body>\n'
        f'  <main id="viewport" data-fps="{project.fps}" data-duration="{project.duration_sec}">\n'
        f'    <div id="world-canvas" style="width:{project.world_width}px; height:{project.world_height}px;">\n'
        + "\n".join(compass_html + notes_html + clips_html + pills_html + tiles_html)
        + f'\n      <svg class="world-vectors" width="{project.world_width}" height="{project.world_height}" '
          f'viewBox="0 0 {project.world_width} {project.world_height}">\n'
          '        <defs>\n'
          '          <marker id="head-ink" markerWidth="12" markerHeight="12" refX="9" refY="6" orient="auto"><path d="M1,1 L10,6 L1,11 Z" fill="#1a1a1a" /></marker>\n'
          '          <marker id="head-terracotta" markerWidth="12" markerHeight="12" refX="9" refY="6" orient="auto"><path d="M1,1 L10,6 L1,11 Z" fill="#c85a28" /></marker>\n'
          '        </defs>\n'
        + "\n".join(arrows_html)
        + '\n      </svg>\n'
        '    </div>\n'
        '    <div id="hud-card">\n'
        '      <div id="fig-badge"><span id="fig-label">FIG.</span><span id="fig-num">01</span></div>\n'
        '      <div id="hud-kicker">FAKTA SEJARAH</div>\n'
        '      <div id="hud-typewriter"></div>\n'
        '    </div>\n'
        '    <div id="subtitle-pill"></div>\n'
        '  </main>\n'
        '  <script src="timeline.js"></script>\n'
        '</body>\n</html>\n'
    )

    cues_json = json.dumps([c.model_dump() for c in project.word_cues], ensure_ascii=False)
    acts_json = json.dumps(acts_meta, ensure_ascii=False)

    js = f"""const WORD_CUES = {cues_json};
const ACTS = {acts_json};
const subEl = document.getElementById("subtitle-pill");
const figNumEl = document.getElementById("fig-num");
const kickerEl = document.getElementById("hud-kicker");
const typeEl = document.getElementById("hud-typewriter");

function renderHUDAt(t) {{
  let act = ACTS[0];
  for (let i = 0; i < ACTS.length; i++) {{
    if (t >= ACTS[i].start) act = ACTS[i];
    else break;
  }}
  figNumEl.textContent = act.fig;
  kickerEl.textContent = `FIG. ${{act.fig}} • ${{act.kicker}}`;
  const elapsed = Math.max(0, t - act.start);
  const typeDur = Math.min(2.2, Math.max(1.0, (act.end - act.start) * 0.45));
  const frac = Math.min(1, elapsed / typeDur);
  const count = Math.max(1, Math.floor(act.text.length * frac));
  typeEl.textContent = act.text.slice(0, count);
}}

function renderSubtitleAt(t) {{
  if (!WORD_CUES.length) {{ subEl.style.display = "none"; return; }}
  let current = WORD_CUES[0];
  for (let i = 0; i < WORD_CUES.length; i++) {{
    if (WORD_CUES[i].t <= t) current = WORD_CUES[i];
    else break;
  }}
  subEl.innerHTML = current.words
    .map((w, i) => `<span class="${{i === current.active ? 'w-active' : 'w-inactive'}}">${{w}}</span>`)
    .join("");
}}

const tl = gsap.timeline({{ paused: true }});
const world = document.getElementById("world-canvas");

// Initial camera placement at FIG. 01
const a0 = ACTS[0];
gsap.set(world, {{
  x: 540 - a0.sx * a0.sz,
  y: 960 - a0.sy * a0.sz,
  scale: a0.sz,
}});

// Continuous camera choreography: pan + zoom across EVERY single Act (zero static dead air!)
ACTS.forEach((act, idx) => {{
  const dur = Math.max(0.8, act.end - act.start);
  const endX = 540 - act.cx * act.zoom;
  const endY = 960 - act.cy * act.zoom;
  if (idx > 0) {{
    const startX = 540 - act.sx * act.sz;
    const startY = 960 - act.sy * act.sz;
    tl.to(world, {{ x: startX, y: startY, scale: act.sz, duration: 1.15, ease: "power2.inOut" }}, Math.max(0, act.start - 0.55));
    tl.to(world, {{ x: endX, y: endY, scale: act.zoom, duration: Math.max(0.6, dur - 0.6), ease: "sine.inOut" }}, act.start + 0.6);
  }} else {{
    tl.to(world, {{ x: endX, y: endY, scale: act.zoom, duration: dur, ease: "sine.inOut" }}, 0);
  }}
}});

// Pop-in clippings with snappy overshoot + subtle organic paper float
document.querySelectorAll(".world-el").forEach((el, idx) => {{
  const t = Number(el.dataset.t || 0);
  const fx = Number(el.dataset.fx || -70);
  const fy = Number(el.dataset.fy || 35);
  tl.from(el, {{ x: fx, y: fy, scale: 0.82, opacity: 0, duration: 0.48, ease: "back.out(1.6)" }}, t);
  tl.to(el, {{ y: "+=7", rotation: idx % 2 === 0 ? "+=1.2" : "-=1.2", duration: 2.4, yoyo: true, repeat: -1, ease: "sine.inOut" }}, t + 0.5);
}});

document.querySelectorAll(".world-pop").forEach((el) => {{
  const t = Number(el.dataset.t || 0);
  tl.from(el, {{ scale: 0.55, y: 18, opacity: 0, duration: 0.32, ease: "back.out(1.9)" }}, t);
}});

document.querySelectorAll(".ransom-char").forEach((ch) => {{
  const t = Number(ch.dataset.t || 0);
  tl.from(ch, {{ scale: 0.4, y: 20, opacity: 0, duration: 0.25, ease: "back.out(1.8)" }}, t);
}});

document.querySelectorAll(".trim-mask").forEach((m) => {{
  const len = typeof m.getTotalLength === "function" ? m.getTotalLength() + 30 : 320;
  const t = Number(m.dataset.t || 0);
  tl.set(m, {{ strokeDasharray: len, strokeDashoffset: len }}, 0);
  tl.to(m, {{ strokeDashoffset: 0, duration: 0.72, ease: "power2.out" }}, t);
}});

document.querySelectorAll(".dashed-visible").forEach((p) => {{
  const t = Number(p.dataset.t || 0);
  tl.set(p, {{ opacity: 0 }}, 0);
  tl.set(p, {{ opacity: 0.95 }}, t);
}});

document.querySelectorAll(".prog-stroke").forEach((p) => {{
  const len = typeof p.getTotalLength === "function" ? p.getTotalLength() + 20 : 280;
  const t = Number(p.dataset.t || 0);
  tl.set(p, {{ strokeDasharray: len, strokeDashoffset: len, opacity: 0 }}, 0);
  tl.to(p, {{ strokeDashoffset: 0, opacity: 0.95, duration: 0.65, ease: "power2.out" }}, t);
}});

window.__seek = (sec) => {{
  tl.seek(sec, false);
  renderHUDAt(sec);
  renderSubtitleAt(sec);
}};
window.__seek(0);
"""

    html_path.write_text(html, encoding="utf-8")
    css_path.write_text(_WORLD_CSS, encoding="utf-8")
    js_path.write_text(js, encoding="utf-8")
    return html_path, css_path, js_path

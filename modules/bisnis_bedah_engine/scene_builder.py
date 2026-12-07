"""Compile 2D Indonesian Editorial Comic Business Explainer scenes (9:16 & 16:9)."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field


class BisnisBeatSpec(BaseModel):
    beat_num: int
    start_sec: float
    end_sec: float
    pill_tag: str = "BEDAH BISNIS"
    headline: str
    highlight_word: str = ""
    highlight_tone: Literal["red", "green", "gold"] = "red"
    metric_label: str = ""
    metric_value: str = ""
    sub_text: str = ""
    image_path: str = Field(..., description="Path to scene illustration PNG/JPG")
    cam_zoom: float = 1.06


class BisnisBedahProject(BaseModel):
    slug: str
    title: str
    duration_sec: float
    fps: int = 30
    aspect_ratio: Literal["9:16", "16:9"] = "9:16"
    layout_mode: Literal["full_storytelling", "editorial_card"] = "full_storytelling"
    watermark: str = "@konglo.id"
    beats: list[BisnisBeatSpec]


def _format_headline(headline: str, highlight_word: str, tone: str) -> str:
    esc = html.escape(headline)
    if highlight_word and highlight_word in headline:
        hw = html.escape(highlight_word)
        return esc.replace(
            hw,
            f'<span class="hl hl-{tone}">{hw}'
            f'<svg class="brush-svg" viewBox="0 0 240 18" preserveAspectRatio="none">'
            f'<path class="brush-path" d="M 4,11 Q 120,3 236,10" fill="none" stroke="currentColor" stroke-width="6" stroke-linecap="round" />'
            f"</svg></span>",
            1,
        )
    return esc


def _wrap_words(text: str, start_t: float, end_t: float) -> str:
    tokens = text.split()
    if not tokens:
        return ""
    n = len(tokens)
    span_dur = max(0.4, end_t - start_t)
    parts = []
    for i, tok in enumerate(tokens):
        t = start_t + (i / n) * span_dur
        parts.append(f'<span class="kw" data-t="{t:.2f}">{html.escape(tok)}</span>')
    return " ".join(parts)


def compile_bisnis_bedah_scene(project: BisnisBedahProject, out_dir: Path) -> Path:
    """Write index.html, styles.css, and timeline.js for 9:16 or 16:9 bisnis-bedah-v1."""
    out_dir.mkdir(parents=True, exist_ok=True)
    is_wide = project.aspect_ratio == "16:9"
    is_full = project.layout_mode == "full_storytelling"
    w, h = (1920, 1080) if is_wide else (1080, 1920)

    layout_css = (
        """
.beat-grid {
  position: absolute;
  inset: 72px 84px 92px 84px;
  display: grid;
  grid-template-columns: 1.02fr 1.18fr;
  gap: 54px;
  align-items: center;
}
.copy-col {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  text-align: left;
}
.headline { font-size: 64px; }
.art-frame { height: 780px; }
.metric-card { align-self: flex-start; }
"""
        if is_wide
        else """
.beat-grid {
  position: absolute;
  inset: 145px 68px 160px 68px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 28px;
}
.copy-col {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
}
.headline { font-size: 62px; }
.art-frame { height: 820px; width: 100%; }
.metric-card { align-self: center; }
"""
    )

    css = f"""@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Space+Grotesk:wght@700&display=swap');

:root {{
  --bg-cream: #F6F3EC;
  --ink: #161A22;
  --ink-muted: #4B5563;
  --red: #D92D20;
  --green: #15803D;
  --gold: #C59B38;
}}

* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: {w}px;
  height: {h}px;
  overflow: hidden;
  background: var(--bg-cream);
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  color: var(--ink);
  -webkit-font-smoothing: antialiased;
}}

#stage {{
  position: relative;
  width: {w}px;
  height: {h}px;
  overflow: hidden;
  background: radial-gradient(circle at 50% 42%, #FFFFFF 0%, #F6F3EC 60%, #EAE4D7 100%);
}}

#grid-bg {{
  position: absolute;
  inset: 0;
  opacity: 0.35;
  background-image:
    linear-gradient(to right, rgba(22,26,34,0.05) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(22,26,34,0.05) 1px, transparent 1px);
  background-size: 48px 48px;
  pointer-events: none;
  z-index: 1;
}}

.beat {{
  position: absolute;
  inset: 0;
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
  z-index: 5;
}}

{layout_css}

.pill-tag {{
  display: inline-block;
  padding: 9px 22px;
  border-radius: 999px;
  border: 2px solid var(--ink);
  background: #FFFFFF;
  box-shadow: 3px 3px 0 var(--ink);
  font-size: 19px;
  font-weight: 800;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  margin-bottom: 22px;
}}

.headline {{
  font-weight: 800;
  line-height: 1.12;
  letter-spacing: -0.025em;
  color: var(--ink);
  margin-bottom: 22px;
}}

.hl {{
  position: relative;
  display: inline-block;
  padding: 0 4px;
}}
.hl-red {{ color: var(--red); }}
.hl-green {{ color: var(--green); }}
.hl-gold {{ color: var(--gold); }}

.brush-svg {{
  position: absolute;
  left: -4px;
  right: -4px;
  bottom: -6px;
  width: calc(100% + 8px);
  height: 16px;
  overflow: visible;
}}

.metric-card {{
  display: inline-flex;
  align-items: center;
  gap: 18px;
  padding: 14px 26px;
  border-radius: 16px;
  border: 2.5px solid var(--ink);
  background: #FFFFFF;
  box-shadow: 5px 5px 0 var(--ink);
  margin-bottom: 20px;
}}

.metric-label {{
  font-size: 18px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--ink-muted);
}}

.metric-value {{
  font-family: 'Space Grotesk', sans-serif;
  font-size: 36px;
  font-weight: 700;
  color: var(--red);
}}
.metric-value.green {{ color: var(--green); }}
.metric-value.gold {{ color: var(--gold); }}

.kinetic-sub {{
  font-size: 29px;
  font-weight: 600;
  line-height: 1.44;
  color: var(--ink-muted);
  max-width: 860px;
}}

.kw {{
  display: inline-block;
  opacity: 0;
  transform: translateY(8px);
}}

.art-frame {{
  position: relative;
  border-radius: 26px;
  border: 3px solid var(--ink);
  background: #FFFFFF;
  box-shadow: 10px 10px 0 var(--ink);
  overflow: hidden;
}}

.art-img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  transform-origin: 50% 45%;
}}

.full-frame {{
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  overflow: hidden;
}}

#progress-track {{
  position: absolute;
  left: 68px;
  right: 68px;
  bottom: 72px;
  height: 7px;
  border-radius: 999px;
  background: rgba(22,26,34,0.12);
  overflow: hidden;
  z-index: 20;
}}

#progress-fill {{
  width: 0%;
  height: 100%;
  background: var(--red);
}}

#watermark {{
  position: absolute;
  bottom: 94px;
  left: 50%;
  transform: translateX(-50%);
  font-size: 21px;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: rgba(22,26,34,0.48);
  z-index: 20;
}}
"""

    beats_html = []
    beats_meta = []
    for idx, b in enumerate(project.beats):
        bid = f"bb_beat_{b.beat_num}"
        beats_meta.append(
            {
                "id": bid,
                "start": b.start_sec,
                "end": b.end_sec,
                "zoom": b.cam_zoom,
            }
        )
        if is_full:
            beats_html.append(
                f"""
      <section id="{bid}" class="beat">
        <div class="full-frame">
          <img class="art-img" src="{html.escape(b.image_path)}" alt="Scene {b.beat_num}" />
        </div>
      </section>"""
            )
            continue

        head_html = _format_headline(b.headline, b.highlight_word, b.highlight_tone)
        sub_html = _wrap_words(b.sub_text, b.start_sec + 0.45, max(b.start_sec + 1.0, b.end_sec - 0.5))
        metric_html = (
            f'<div class="metric-card">'
            f'<span class="metric-label">{html.escape(b.metric_label)}</span>'
            f'<span class="metric-value {b.highlight_tone}">{html.escape(b.metric_value)}</span>'
            f"</div>"
            if b.metric_label and b.metric_value
            else ""
        )
        beats_html.append(
            f"""
      <section id="{bid}" class="beat">
        <div class="beat-grid">
          <div class="copy-col">
            <div class="pill-tag">{html.escape(b.pill_tag)}</div>
            <h1 class="headline">{head_html}</h1>
            {metric_html}
            {f'<p class="kinetic-sub">{sub_html}</p>' if sub_html else ''}
          </div>
          <div class="art-frame">
            <img class="art-img" src="{html.escape(b.image_path)}" alt="Scene {b.beat_num}" />
          </div>
        </div>
      </section>"""
        )

    chrome_html = (
        ""
        if is_full
        else f'<div id="watermark">{html.escape(project.watermark)}</div><div id="progress-track"><div id="progress-fill"></div></div>'
    )
    index_html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width={w}, initial-scale=1.0" />
  <title>{html.escape(project.title)}</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <div id="stage">
    <div id="grid-bg"></div>
    {''.join(beats_html)}
    {chrome_html}
  </div>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script src="timeline.js"></script>
</body>
</html>
"""

    timeline_js = f"""const BEATS = {json.dumps(beats_meta)};
const TOTAL_DUR = {project.duration_sec};
const tl = gsap.timeline({{ paused: true }});

const progressFill = document.getElementById("progress-fill");
if (progressFill) tl.to(progressFill, {{ width: "100%", duration: TOTAL_DUR, ease: "none" }}, 0);

BEATS.forEach((b, idx) => {{
  const el = document.getElementById(b.id);
  const dur = Math.max(0.8, b.end - b.start);

  if (idx === 0) {{
    tl.set(el, {{ autoAlpha: 1 }}, 0);
  }} else {{
    const prev = document.getElementById(BEATS[idx - 1].id);
    tl.to(prev, {{ autoAlpha: 0, y: -18, duration: 0.3, ease: "power2.in" }}, b.start - 0.32);
    tl.fromTo(el, {{ autoAlpha: 0, y: 18 }}, {{ autoAlpha: 1, y: 0, duration: 0.38, ease: "power3.out" }}, b.start);
  }}

  const art = el.querySelector(".art-img");
  if (art) {{
    const panX = (idx % 2 === 0 ? 1 : -1) * 14;
    tl.fromTo(art, {{ scale: 1.08, y: 20, x: -panX }}, {{ scale: 1.01, y: 0, x: 0, duration: 0.7, ease: "power3.out" }}, b.start);
    tl.to(art, {{ scale: b.zoom + 0.03, y: -14, x: panX, duration: Math.max(0.5, dur - 0.7), ease: "sine.inOut" }}, b.start + 0.7);
  }}

  const card = el.querySelector(".metric-card");
  if (card) {{
    tl.fromTo(card, {{ scale: 0.88, opacity: 0 }}, {{ scale: 1.0, opacity: 1, duration: 0.45, ease: "back.out(1.6)" }}, b.start + 0.25);
  }}

  const brush = el.querySelector(".brush-path");
  if (brush) {{
    const len = typeof brush.getTotalLength === "function" ? brush.getTotalLength() + 10 : 260;
    tl.set(brush, {{ strokeDasharray: len, strokeDashoffset: len }}, b.start);
    tl.to(brush, {{ strokeDashoffset: 0, duration: 0.55, ease: "power3.out" }}, b.start + 0.3);
  }}

  el.querySelectorAll(".kw").forEach((kw) => {{
    const wt = Math.max(b.start + 0.1, Number(kw.dataset.t || b.start));
    tl.to(kw, {{ opacity: 1, y: 0, duration: 0.22, ease: "power2.out" }}, wt);
  }});
}});

window.tl = tl;
window.__seek = (sec) => {{
  tl.seek(sec, false);
}};
"""

    (out_dir / "styles.css").write_text(css, encoding="utf-8")
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")
    (out_dir / "timeline.js").write_text(timeline_js, encoding="utf-8")
    return out_dir / "index.html"

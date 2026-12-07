"""Compile Google Flow AI video clips + @sisitenang Light/Dark typography into 9:16 HTML/GSAP scenes."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field


class FlowVideoBeatSpec(BaseModel):
    beat_num: int
    start_sec: float
    end_sec: float
    clip_path: str = Field(..., description="Relative or file:// path to local Flow .mp4 clip")
    pill_tag: str = "1 MENIT TENANG"
    headline: str
    highlight_word: str = ""
    sub_text: str = ""
    arabic: str = ""
    citation: str = ""


class FlowVideoProject(BaseModel):
    slug: str
    title: str
    duration_sec: float
    fps: int = 30
    theme: Literal["light", "dark"] = "light"
    watermark: str = "@sisitenang"
    beats: list[FlowVideoBeatSpec]


def _format_headline(headline: str, highlight_word: str) -> str:
    esc = html.escape(headline)
    if highlight_word and highlight_word in headline:
        hw = html.escape(highlight_word)
        return esc.replace(
            hw,
            f'<span class="accent-em">{hw}<span class="accent-underline"></span></span>',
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


def compile_flow_video_scene(project: FlowVideoProject, out_dir: Path) -> Path:
    """Write index.html, styles.css, and timeline.js for a Flow AI video-backed scene."""
    out_dir.mkdir(parents=True, exist_ok=True)
    is_dark = project.theme == "dark"

    bg_hex = "#070C15" if is_dark else "#F4F0E6"
    ink_hex = "#F4EFE6" if is_dark else "#1A2438"
    sub_hex = "#D5DCE8" if is_dark else "#2C3A52"
    accent_hex = "#D4AE52" if is_dark else "#9E813E"
    scrim_top = (
        "linear-gradient(180deg, rgba(7,12,21,0.88) 0%, rgba(7,12,21,0.52) 45%, rgba(7,12,21,0) 100%)"
        if is_dark
        else "linear-gradient(180deg, rgba(244,240,230,0.92) 0%, rgba(244,240,230,0.58) 45%, rgba(244,240,230,0) 100%)"
    )
    scrim_bot = (
        "linear-gradient(0deg, rgba(7,12,21,0.88) 0%, rgba(7,12,21,0.45) 55%, rgba(7,12,21,0) 100%)"
        if is_dark
        else "linear-gradient(0deg, rgba(244,240,230,0.92) 0%, rgba(244,240,230,0.48) 55%, rgba(244,240,230,0) 100%)"
    )
    pill_bg = "rgba(212,174,82,0.12)" if is_dark else "rgba(255,252,245,0.86)"
    wm_color = "rgba(244,239,230,0.55)" if is_dark else "rgba(26,36,56,0.55)"

    css = f"""@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Cormorant+Garamond:ital,wght@0,600;1,600;1,700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background: {bg_hex};
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  color: {ink_hex};
  -webkit-font-smoothing: antialiased;
}}

#stage {{
  position: relative;
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background: {bg_hex};
}}

.beat {{
  position: absolute;
  inset: 0;
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
}}

.bg-video {{
  position: absolute;
  inset: 0;
  width: 1080px;
  height: 1920px;
  object-fit: cover;
  z-index: 1;
}}

.scrim-top {{
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 780px;
  background: {scrim_top};
  z-index: 2;
}}

.scrim-bot {{
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 480px;
  background: {scrim_bot};
  z-index: 2;
}}

.top-zone {{
  position: absolute;
  top: 185px;
  left: 80px;
  right: 80px;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  z-index: 10;
}}

.pill-tag {{
  display: inline-block;
  padding: 10px 26px;
  border-radius: 999px;
  border: 1.5px solid {accent_hex};
  background: {pill_bg};
  font-size: 20px;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: {accent_hex};
  text-transform: uppercase;
  margin-bottom: 24px;
}}

.headline {{
  font-size: 60px;
  font-weight: 800;
  line-height: 1.18;
  letter-spacing: -0.02em;
  color: {ink_hex};
  margin-bottom: 20px;
}}

.accent-em {{
  position: relative;
  display: inline-block;
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-weight: 700;
  font-size: 70px;
  color: {accent_hex};
  padding: 0 6px;
}}

.accent-underline {{
  position: absolute;
  left: 4px;
  right: 4px;
  bottom: 4px;
  height: 3px;
  background: {accent_hex};
  border-radius: 2px;
  transform-origin: left center;
}}

.kinetic-sub {{
  font-size: 32px;
  font-weight: 500;
  line-height: 1.48;
  color: {sub_hex};
  max-width: 840px;
}}

.kw {{
  display: inline-block;
  opacity: 0;
  transform: translateY(8px);
}}

.arabic-verse {{
  margin-top: 20px;
  font-family: 'Amiri', serif;
  font-size: 52px;
  font-weight: 700;
  color: {accent_hex};
  direction: rtl;
  line-height: 1.45;
  opacity: 0;
}}

.citation-text {{
  margin-top: 14px;
  font-size: 20px;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: {accent_hex};
  text-transform: uppercase;
  opacity: 0;
}}

#watermark {{
  position: absolute;
  bottom: 132px;
  left: 50%;
  transform: translateX(-50%);
  font-size: 23px;
  font-weight: 600;
  letter-spacing: 0.12em;
  color: {wm_color};
  z-index: 20;
}}
"""

    beats_html = []
    beats_meta = []
    for idx, b in enumerate(project.beats):
        bid = f"fv_beat_{b.beat_num}"
        beats_meta.append(
            {
                "id": bid,
                "start": b.start_sec,
                "end": b.end_sec,
                "isFirst": idx == 0,
            }
        )
        head_html = _format_headline(b.headline, b.highlight_word)
        sub_html = _wrap_words(b.sub_text, b.start_sec + 0.45, max(b.start_sec + 1.0, b.end_sec - 0.5))
        arabic_html = f'<div class="arabic-verse">{html.escape(b.arabic)}</div>' if b.arabic else ""
        cite_html = f'<div class="citation-text">{html.escape(b.citation)}</div>' if b.citation else ""

        beats_html.append(
            f"""
      <section id="{bid}" class="beat">
        <video class="bg-video" src="{html.escape(b.clip_path)}" muted playsinline preload="auto"></video>
        <div class="scrim-top"></div>
        <div class="scrim-bot"></div>
        <div class="top-zone">
          <div class="pill-tag">{html.escape(b.pill_tag)}</div>
          <h1 class="headline">{head_html}</h1>
          {f'<p class="kinetic-sub">{sub_html}</p>' if sub_html else ''}
          {arabic_html}
          {cite_html}
        </div>
      </section>"""
        )

    index_html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=1080, initial-scale=1.0" />
  <title>{html.escape(project.title)}</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <div id="stage">
    {''.join(beats_html)}
    <div id="watermark">{html.escape(project.watermark)}</div>
  </div>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script src="timeline.js"></script>
</body>
</html>
"""

    timeline_js = f"""const BEATS = {json.dumps(beats_meta)};
const tl = gsap.timeline({{ paused: true }});

BEATS.forEach((b, idx) => {{
  const el = document.getElementById(b.id);
  if (idx === 0) {{
    tl.set(el, {{ autoAlpha: 1 }}, 0);
  }} else {{
    const prev = document.getElementById(BEATS[idx - 1].id);
    tl.to(prev, {{ autoAlpha: 0, duration: 0.35, ease: "power2.in" }}, b.start - 0.35);
    tl.fromTo(el, {{ autoAlpha: 0 }}, {{ autoAlpha: 1, duration: 0.4, ease: "power2.out" }}, b.start);
  }}

  const head = el.querySelector(".headline");
  if (head) tl.fromTo(head, {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.48, ease: "power3.out" }}, b.start + 0.1);

  const uline = el.querySelector(".accent-underline");
  if (uline) tl.fromTo(uline, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.45, ease: "power3.out" }}, b.start + 0.32);

  el.querySelectorAll(".kw").forEach((kw) => {{
    const wt = Math.max(b.start + 0.1, Number(kw.dataset.t || b.start));
    tl.to(kw, {{ opacity: 1, y: 0, duration: 0.24, ease: "power2.out" }}, wt);
  }});

  const arabic = el.querySelector(".arabic-verse");
  if (arabic) tl.to(arabic, {{ opacity: 1, duration: 0.55 }}, b.start + 0.45);

  const cite = el.querySelector(".citation-text");
  if (cite) tl.to(cite, {{ opacity: 1, duration: 0.45 }}, b.start + 0.75);
}});

window.tl = tl;
window.__seek = async (sec) => {{
  tl.seek(sec, false);
  for (const b of BEATS) {{
    if (sec >= b.start - 0.35 && sec <= b.end + 0.1) {{
      const el = document.getElementById(b.id);
      const vid = el && el.querySelector("video.bg-video");
      if (vid && Number.isFinite(vid.duration) && vid.duration > 0) {{
        const localTime = Math.max(0, (sec - b.start) % vid.duration);
        if (Math.abs(vid.currentTime - localTime) > 0.015) {{
          vid.currentTime = localTime;
          await new Promise((res) => {{
            const onSeeked = () => {{ vid.removeEventListener("seeked", onSeeked); res(); }};
            vid.addEventListener("seeked", onSeeked, {{ once: true }});
            setTimeout(res, 120);
          }});
        }}
      }}
    }}
  }}
}};
"""

    (out_dir / "styles.css").write_text(css, encoding="utf-8")
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")
    (out_dir / "timeline.js").write_text(timeline_js, encoding="utf-8")
    return out_dir / "index.html"

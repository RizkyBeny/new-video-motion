"""Compile EditorialDiagramProject into a 1080x1920 2D Editorial Paper Diagram HTML/CSS/SVG/GSAP scene."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

SemanticColor = Literal["amber", "emerald", "coral", "blue", "paper", "ink"]


class BeatElement(BaseModel):
    kind: Literal[
        "tape_banner",
        "arrow_tag",
        "quote_card",
        "arabic_card",
        "compare_row",
        "circle_icon",
        "stat_counter",
        "stack_row",
        "serif_statement",
        "feedback_loops",
    ]
    text: str = ""
    subtext: str = ""
    label: str = ""
    color: SemanticColor = "amber"
    icon: str = "lantern"
    rotate_deg: float = -2.0
    crossed_out: bool = False
    checked: bool = False
    enter_delay: float = 0.0
    # Optional custom positioning / sizing
    y_offset: int = 0


class DiagramBeatSpec(BaseModel):
    beat_num: int = Field(..., ge=1)
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    elements: list[BeatElement] = Field(default_factory=list)


class WordCue(BaseModel):
    t: float
    words: list[str]
    active: int
    accent: Literal["default", "emerald", "coral"] = "default"


class EditorialDiagramProject(BaseModel):
    slug: str
    title: str
    duration_sec: float = Field(..., gt=0.0)
    fps: int = 30
    beats: list[DiagramBeatSpec]
    word_cues: list[WordCue] = Field(default_factory=list)


_ICONS_SVG: dict[str, str] = {
    "hourglass": '<path d="M28 20h44M28 80h44M34 20c0 18 16 24 16 30s-16 12-16 30M66 20c0 18-16 24-16 30s16 12 16 30" fill="none" stroke="#1E1E1E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M40 74h20l-10-12z" fill="#1E1E1E"/>',
    "scale": '<path d="M50 22v56M32 78h36M26 36h48M26 36l-8 22h16zM74 36l-8 22h16z" fill="none" stroke="#1E1E1E" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',
    "waves": '<path d="M20 34h60l-8 44H28z" fill="none" stroke="#1E1E1E" stroke-width="4" stroke-linejoin="round"/><path d="M24 54c8-6 16 6 26 0s18 6 26 0M26 66c8-5 16 5 24 0s16 5 24 0" fill="none" stroke="#1E1E1E" stroke-width="3.5" stroke-linecap="round"/>',
    "quran": '<path d="M22 30c12-4 22 0 28 6 6-6 16-10 28-6v40c-12-4-22 0-28 6-6-6-16-10-28-6zM50 36v40" fill="#F5F2EA" stroke="#1E1E1E" stroke-width="3.8" stroke-linejoin="round"/><path d="M30 44h12M30 53h12M58 44h12M58 53h12" stroke="#1E1E1E" stroke-width="3" stroke-linecap="round"/>',
    "lantern": '<path d="M50 18v8M38 26h24l4 12H34zM34 38h32v28H34zM38 66h24l-4 12H42z" fill="none" stroke="#1E1E1E" stroke-width="3.8" stroke-linejoin="round"/><circle cx="50" cy="52" r="7" fill="#EBB523" stroke="#1E1E1E" stroke-width="2.5"/>',
    "flower": '<path d="M50 78V48" stroke="#1E1E1E" stroke-width="4" stroke-linecap="round"/><circle cx="50" cy="36" r="9" fill="#F5F2EA" stroke="#1E1E1E" stroke-width="3.5"/><circle cx="38" cy="42" r="8" fill="#F5F2EA" stroke="#1E1E1E" stroke-width="3.5"/><circle cx="62" cy="42" r="8" fill="#F5F2EA" stroke="#1E1E1E" stroke-width="3.5"/><circle cx="50" cy="42" r="5" fill="#1E1E1E"/>',
    "seed": '<path d="M50 74V46M50 56c-12-2-16-12-12-18 8 0 14 6 12 18zM50 50c12-2 16-12 12-18-8 0-14 6-12 18z" fill="#F5F2EA" stroke="#1E1E1E" stroke-width="3.8" stroke-linejoin="round"/>',
    "coins": '<ellipse cx="44" cy="64" rx="18" ry="7" fill="#F5F2EA" stroke="#1E1E1E" stroke-width="3.5"/><ellipse cx="44" cy="54" rx="18" ry="7" fill="#F5F2EA" stroke="#1E1E1E" stroke-width="3.5"/><ellipse cx="56" cy="42" rx="18" ry="7" fill="#F5F2EA" stroke="#1E1E1E" stroke-width="3.5"/>',
    "heart": '<path d="M50 74S24 56 24 38c0-9 7-15 15-15 5 0 9 3 11 7 2-4 6-7 11-7 8 0 15 6 15 15 0 18-26 36-26 36z" fill="#F5F2EA" stroke="#1E1E1E" stroke-width="3.8" stroke-linejoin="round"/>',
    "calendar": '<rect x="26" y="28" width="48" height="46" rx="6" fill="#F5F2EA" stroke="#1E1E1E" stroke-width="3.8"/><path d="M26 42h48M38 22v10M62 22v10" stroke="#1E1E1E" stroke-width="3.8" stroke-linecap="round"/><circle cx="50" cy="58" r="7" fill="#1E1E1E"/>',
}

_CSS_TEMPLATE = """@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Inter:wght@600;700;800&family=Oswald:wght@700&family=Playfair+Display:ital,wght@0,600;0,700;1,600;1,700&display=swap');

* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; width: 1080px; height: 1920px;
  overflow: hidden; background: #ECE8DA; font-family: 'Inter', sans-serif;
}
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background-color: #ECE8DA;
  background-image:
    linear-gradient(to right, rgba(30, 30, 30, 0.045) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(30, 30, 30, 0.045) 1px, transparent 1px);
  background-size: 90px 90px;
}
/* Faint central drafting circle */
#stage::before {
  content: ''; position: absolute; left: 50%; top: 47%; transform: translate(-50%, -50%);
  width: 760px; height: 760px; border-radius: 50%;
  border: 2px solid rgba(30, 30, 30, 0.07); pointer-events: none; z-index: 2;
}
/* Soft top/bottom vignette */
#stage::after {
  content: ''; position: absolute; inset: 0; pointer-events: none; z-index: 40;
  background: radial-gradient(circle at 50% 48%, transparent 58%, rgba(30, 28, 22, 0.14) 100%);
}
/* L-shaped corner crop-marks */
.crop-mark {
  position: absolute; width: 32px; height: 32px; z-index: 5; pointer-events: none;
  border-color: rgba(30, 30, 30, 0.25); border-style: solid; border-width: 0;
}
.cm-tl { top: 48px; left: 48px; border-top-width: 2.5px; border-left-width: 2.5px; }
.cm-tr { top: 48px; right: 48px; border-top-width: 2.5px; border-right-width: 2.5px; }
.cm-bl { bottom: 48px; left: 48px; border-bottom-width: 2.5px; border-left-width: 2.5px; }
.cm-br { bottom: 48px; right: 48px; border-bottom-width: 2.5px; border-right-width: 2.5px; }

.beat {
  position: absolute; inset: 0; z-index: 15;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  padding: 120px 84px 310px 84px; gap: 28px;
  opacity: 0; visibility: hidden;
}

/* Tilted Tape Banners */
.tape-banner {
  padding: 18px 44px; font-family: 'Oswald', sans-serif;
  font-size: 76px; font-weight: 700; letter-spacing: 2px; line-height: 1.05;
  text-transform: uppercase; color: #1E1E1E;
  box-shadow: 0 14px 28px rgba(30, 30, 30, 0.14);
}
.bg-amber { background: #EBB523; color: #1E1E1E; }
.bg-coral { background: #D9462F; color: #F5F2EA; }
.bg-emerald { background: #1E945A; color: #F5F2EA; }
.bg-blue { background: #1D6EC7; color: #F5F2EA; }
.bg-paper { background: #F5F2EA; color: #1E1E1E; }
.bg-ink { background: #1E1E1E; color: #F5F2EA; }

.arrow-tag {
  background: #F5F2EA; color: #1E1E1E; padding: 12px 26px; border-radius: 6px;
  font-family: 'Inter', sans-serif; font-size: 26px; font-weight: 800; letter-spacing: 1.6px;
  text-transform: uppercase; box-shadow: 0 8px 18px rgba(30, 30, 30, 0.10);
  border: 1.5px solid rgba(30, 30, 30, 0.14);
}

.quote-card, .arabic-card {
  width: 100%; max-width: 860px; background: #F5F2EA; border-radius: 14px;
  padding: 38px 44px; text-align: center;
  border: 1.5px solid rgba(30, 30, 30, 0.12);
  box-shadow: 0 18px 36px rgba(30, 30, 30, 0.10);
}
.card-kicker {
  font-family: 'Inter', sans-serif; font-size: 22px; font-weight: 800;
  letter-spacing: 2px; text-transform: uppercase; color: #9A968A; margin-bottom: 16px;
}
.quote-text {
  font-family: 'Playfair Display', serif; font-size: 46px; font-weight: 700;
  line-height: 1.32; color: #1E1E1E;
}
.arabic-text {
  font-family: 'Amiri', serif; font-size: 62px; font-weight: 700;
  line-height: 1.55; color: #1E1E1E; direction: rtl;
}

.compare-row {
  position: relative; width: 100%; max-width: 840px; background: #F5F2EA;
  border-radius: 12px; padding: 26px 34px;
  display: flex; align-items: center; gap: 22px;
  border: 1.5px solid rgba(30, 30, 30, 0.14);
  box-shadow: 0 12px 24px rgba(30, 30, 30, 0.08);
}
.compare-row.is-checked { border-color: #1E945A; border-width: 2.5px; }
.compare-badge {
  width: 48px; height: 48px; border-radius: 8px; flex-shrink: 0;
  display: flex; align-items: center; justify-content: center;
  font-size: 28px; font-weight: 800;
}
.cb-cross { background: rgba(217, 70, 47, 0.14); color: #D9462F; }
.cb-check { background: #1E945A; color: #F5F2EA; }
.compare-label {
  font-family: 'Oswald', sans-serif; font-size: 42px; font-weight: 700;
  letter-spacing: 1px; text-transform: uppercase; color: #1E1E1E;
}
.compare-row.is-crossed .compare-label { color: #9A968A; }
.strike-line {
  position: absolute; left: 24px; right: 24px; top: 50%; height: 6px;
  background: #D9462F; border-radius: 3px; transform-origin: left center;
}

.circle-badge {
  width: 230px; height: 230px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  border: 4px solid #1E1E1E;
  box-shadow: 0 18px 34px rgba(30, 30, 30, 0.16);
}
.circle-badge svg { width: 150px; height: 150px; }

.stack-row {
  width: 100%; max-width: 820px; background: #F5F2EA; border-radius: 14px;
  padding: 20px 28px; display: flex; align-items: center; gap: 24px;
  border: 1.5px solid rgba(30, 30, 30, 0.12);
  box-shadow: 0 12px 24px rgba(30, 30, 30, 0.08);
}
.stack-circle {
  width: 92px; height: 92px; border-radius: 50%; flex-shrink: 0;
  display: flex; align-items: center; justify-content: center;
  border: 3px solid #1E1E1E;
}
.stack-circle svg { width: 58px; height: 58px; }
.stack-kicker {
  font-size: 20px; font-weight: 800; letter-spacing: 1.4px;
  text-transform: uppercase; color: #9A968A;
}
.stack-title {
  font-family: 'Oswald', sans-serif; font-size: 40px; font-weight: 700;
  text-transform: uppercase; color: #1E1E1E; margin-top: 2px;
}

.stat-card {
  width: 100%; max-width: 780px; background: #F5F2EA; border-radius: 16px;
  padding: 34px 40px; text-align: center;
  border: 2px solid #1E945A;
  box-shadow: 0 18px 34px rgba(30, 30, 30, 0.10);
}
.stat-num {
  font-family: 'Oswald', sans-serif; font-size: 120px; font-weight: 700;
  line-height: 1; color: #1E945A;
}
.stat-label {
  font-family: 'Playfair Display', serif; font-size: 36px; font-weight: 700;
  color: #1E1E1E; margin-top: 10px;
}

.serif-stmt {
  font-family: 'Playfair Display', serif; font-style: italic;
  font-size: 54px; font-weight: 700; text-align: center;
  line-height: 1.28; color: #1E1E1E; max-width: 840px;
}

.loops-wrap {
  display: flex; gap: 28px; width: 100%; max-width: 860px; justify-content: center;
}
.loop-box {
  flex: 1; background: #F5F2EA; border-radius: 14px; padding: 24px 20px;
  text-align: center; border: 2.5px solid #1E1E1E;
  box-shadow: 0 12px 24px rgba(30, 30, 30, 0.08);
}
.loop-box.is-emerald { border-color: #1E945A; }
.loop-box.is-coral { border-color: #D9462F; }
.loop-pill {
  display: inline-block; padding: 6px 16px; border-radius: 6px;
  font-family: 'Oswald', sans-serif; font-size: 28px; font-weight: 700;
  text-transform: uppercase; letter-spacing: 1px; margin-bottom: 10px;
}
.loop-sub {
  font-family: 'Inter', sans-serif; font-size: 24px; font-weight: 700; color: #1E1E1E;
}

/* Lower-Third Floating Off-White Paper Subtitle Pill */
#subtitle-pill {
  position: absolute; bottom: 110px; left: 50%; transform: translateX(-50%);
  max-width: 920px; width: fit-content;
  background: #F5F2EA; border-radius: 16px; padding: 18px 34px;
  text-align: center; z-index: 35; white-space: nowrap;
  border: 1.5px solid rgba(30, 30, 30, 0.10);
  box-shadow: 0 14px 30px rgba(30, 30, 30, 0.14);
  font-family: 'Inter', sans-serif; font-weight: 700; font-size: 36px; line-height: 1.3;
}
.w-spoken { color: #1E1E1E; margin: 0 5px; }
.w-spoken.acc-emerald { color: #1E945A; }
.w-spoken.acc-coral { color: #D9462F; }
.w-upcoming { color: #9A968A; margin: 0 5px; }
"""


def _render_element(el: BeatElement) -> str:
    cls_bg = f"bg-{el.color}"
    d = f'data-delay="{el.enter_delay}"'
    if el.kind == "tape_banner":
        return f'      <div class="beat-el tape-banner {cls_bg}" {d} style="transform:rotate({el.rotate_deg}deg);">{el.text}</div>'
    if el.kind == "arrow_tag":
        return f'      <div class="beat-el arrow-tag" {d}>{el.text}</div>'
    if el.kind == "quote_card":
        kicker = f'<div class="card-kicker">{el.label}</div>' if el.label else ""
        return f'      <div class="beat-el quote-card" {d}>{kicker}<div class="quote-text">{el.text}</div></div>'
    if el.kind == "arabic_card":
        kicker = f'<div class="card-kicker">{el.label}</div>' if el.label else ""
        return f'      <div class="beat-el arabic-card" {d}>{kicker}<div class="arabic-text">{el.text}</div></div>'
    if el.kind == "compare_row":
        state_cls = "is-crossed" if el.crossed_out else ("is-checked" if el.checked else "")
        badge = '<div class="compare-badge cb-cross">✕</div>' if el.crossed_out else ('<div class="compare-badge cb-check">✓</div>' if el.checked else '<div class="compare-badge">•</div>')
        strike = '<div class="strike-line"></div>' if el.crossed_out else ""
        return f'      <div class="beat-el compare-row {state_cls}" {d}>{badge}<div class="compare-label">{el.text}</div>{strike}</div>'
    if el.kind == "circle_icon":
        svg_inner = _ICONS_SVG.get(el.icon, _ICONS_SVG["lantern"])
        return f'      <div class="beat-el circle-badge {cls_bg}" {d}><svg viewBox="0 0 100 100">{svg_inner}</svg></div>'
    if el.kind == "stack_row":
        svg_inner = _ICONS_SVG.get(el.icon, _ICONS_SVG["lantern"])
        return (
            f'      <div class="beat-el stack-row" {d}>'
            f'<div class="stack-circle {cls_bg}"><svg viewBox="0 0 100 100">{svg_inner}</svg></div>'
            f'<div><div class="stack-kicker">{el.label}</div><div class="stack-title">{el.text}</div></div></div>'
        )
    if el.kind == "stat_counter":
        kicker = f'<div class="card-kicker">{el.label}</div>' if el.label else ""
        return f'      <div class="beat-el stat-card" {d}>{kicker}<div class="stat-num">{el.text}</div><div class="stat-label">{el.subtext}</div></div>'
    if el.kind == "serif_statement":
        return f'      <div class="beat-el serif-stmt" {d}>{el.text}</div>'
    if el.kind == "feedback_loops":
        return (
            f'      <div class="beat-el loops-wrap" {d}>'
            f'<div class="loop-box is-emerald"><div class="loop-pill bg-emerald">{el.text}</div><div class="loop-sub">{el.subtext}</div></div>'
            f'<div class="loop-box is-coral"><div class="loop-pill bg-coral">{el.label}</div><div class="loop-sub">↻ Kembali ke diri</div></div>'
            f'</div>'
        )
    return ""


def compile_editorial_diagram_scene(project: EditorialDiagramProject, out_dir: Path) -> tuple[Path, Path, Path]:
    """Generate index.html, styles.css, and timeline.js for an EditorialDiagramProject."""
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / "index.html"
    css_path = out_dir / "styles.css"
    js_path = out_dir / "timeline.js"

    beats_html: list[str] = []
    beats_meta: list[dict] = []
    for idx, beat in enumerate(project.beats):
        bid = f"beat_{beat.beat_num}"
        inner = "\n".join(_render_element(el) for el in beat.elements)
        beats_html.append(f'    <section class="beat" id="{bid}">\n{inner}\n    </section>')
        beats_meta.append({"id": f"#{bid}", "start": beat.start_sec, "end": beat.end_sec, "isFirst": idx == 0})

    html = (
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n'
        '  <meta charset="UTF-8" />\n'
        f'  <title>{project.title}</title>\n'
        '  <link rel="stylesheet" href="styles.css" />\n'
        '  <script src="../../node_modules/gsap/dist/gsap.min.js"></script>\n'
        '</head>\n<body>\n'
        f'  <main id="stage" data-fps="{project.fps}" data-duration="{project.duration_sec}">\n'
        '    <div class="crop-mark cm-tl"></div><div class="crop-mark cm-tr"></div>\n'
        '    <div class="crop-mark cm-bl"></div><div class="crop-mark cm-br"></div>\n'
        + "\n".join(beats_html)
        + '\n    <div id="subtitle-pill"></div>\n'
        '  </main>\n'
        '  <script src="timeline.js"></script>\n'
        '</body>\n</html>\n'
    )

    cues_json = json.dumps([c.model_dump() for c in project.word_cues], ensure_ascii=False)
    beats_json = json.dumps(beats_meta)

    js = f"""const WORD_CUES = {cues_json};
const BEATS = {beats_json};
const subEl = document.getElementById("subtitle-pill");

function renderSubtitleAt(t) {{
  if (!WORD_CUES.length) {{ subEl.style.display = "none"; return; }}
  let current = WORD_CUES[0];
  for (let i = 0; i < WORD_CUES.length; i++) {{
    if (WORD_CUES[i].t <= t) current = WORD_CUES[i];
    else break;
  }}
  const accCls = current.accent === "emerald" ? "acc-emerald" : (current.accent === "coral" ? "acc-coral" : "");
  subEl.innerHTML = current.words
    .map((w, i) => i <= current.active
      ? `<span class="w-spoken ${{i === current.active ? accCls : ''}}">${{w}}</span>`
      : `<span class="w-upcoming">${{w}}</span>`)
    .join("");
}}

const tl = gsap.timeline({{ paused: true }});

BEATS.forEach((b, idx) => {{
  const el = document.querySelector(b.id);
  tl.set(el, {{ autoAlpha: 1 }}, b.start);

  el.querySelectorAll(".beat-el").forEach((item) => {{
    const delay = Number(item.dataset.delay || 0);
    // Keep Beat 1 hero elements instantly visible at t=0.0s for Instagram sound-off Cover
    if (!(b.isFirst && delay === 0)) {{
      tl.from(item, {{ y: 26, scale: 0.88, opacity: 0, duration: 0.36, ease: "back.out(1.6)" }}, b.start + delay);
    }}
    const strike = item.querySelector(".strike-line");
    if (strike) {{
      tl.from(strike, {{ scaleX: 0, duration: 0.35, ease: "power2.out" }}, b.start + delay + 0.35);
    }}
  }});

  if (idx < BEATS.length - 1) {{
    tl.set(el, {{ autoAlpha: 0 }}, b.end);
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

"""Paper-white hand-drawn doodle & calligraphy explainer scene builder (1080x1920)."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from modules.sketchbook_engine.sfx_engine import SketchSfxCue

DoodleKind = Literal[
    "intro_anak_pahala",
    "doa_orang_tua",
    "doa_istiqomah",
    "doa_ilmu_rezeki",
    "doa_syukur",
    "closing_cta",
]

AccentName = Literal["blue", "amber", "lavender", "mint"]

ACCENT_HEX: dict[AccentName, tuple[str, str]] = {
    "blue": ("#93C5FD", "#DBEAFE"),
    "amber": ("#FCD34D", "#FEF3C7"),
    "lavender": ("#C4B5FD", "#EDE9FE"),
    "mint": ("#A7F3D0", "#D1FAE5"),
}


class SketchbookSlide(BaseModel):
    slide_num: int = Field(..., ge=1)
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    doodle: DoodleKind
    accent: AccentName = "blue"
    badge_num: str = ""
    title: str
    source_ref: str = ""
    arabic_text: str = ""
    arabic_highlight: str = ""
    translation_text: str = ""
    caption_text: str
    caption_highlight: str = ""


class SketchbookProject(BaseModel):
    slug: str
    watermark: str = "@sisitenang"
    duration_sec: float = Field(..., gt=0.0)
    fps: int = 30
    slides: list[SketchbookSlide]


def _highlight_text(text: str, word: str, cls: str = "hl") -> str:
    esc = html.escape(text)
    if not word:
        return esc
    w_esc = html.escape(word)
    if w_esc in esc:
        return esc.replace(w_esc, f'<span class="{cls}">{w_esc}</span>', 1)
    return esc


def _doodle_svg(kind: DoodleKind, accent_main: str, accent_soft: str, badge_num: str) -> str:
    badge = (
        f"""<g class="badge-group" transform="translate(95, 70) rotate(-6)">
          <rect x="-32" y="-32" width="64" height="64" rx="14" fill="{accent_soft}" stroke="#1E293B" stroke-width="3.2"/>
          <text x="0" y="12" text-anchor="middle" font-size="34" font-weight="700" fill="#1E293B">{html.escape(badge_num)}</text>
        </g>"""
        if badge_num
        else ""
    )
    sparkles = f"""<g class="sparkles" fill="{accent_main}" stroke="#1E293B" stroke-width="1.5">
      <path d="M180,95 L184,105 L194,109 L184,113 L180,123 L176,113 L166,109 L176,105 Z"/>
      <path d="M735,88 L738,96 L746,99 L738,102 L735,110 L732,102 L724,99 L732,96 Z"/>
      <circle cx="240" cy="235" r="4" fill="{accent_main}" stroke="none"/>
      <circle cx="670" cy="245" r="4" fill="{accent_main}" stroke="none"/>
    </g>"""

    if kind == "intro_anak_pahala":
        return f"""<svg viewBox="0 0 900 480" class="doodle-svg">
          <g class="num-circles">
            <g class="nc nc-1" transform="translate(210, 65)">
              <circle cx="0" cy="0" r="34" fill="{accent_soft}" stroke="#1E293B" stroke-width="3"/>
              <circle cx="0" cy="0" r="28" fill="none" stroke="#1E293B" stroke-width="1.2" stroke-dasharray="4 4"/>
              <text x="0" y="11" text-anchor="middle" font-size="32" font-weight="700" fill="#1E293B">1</text>
            </g>
            <g class="nc nc-2" transform="translate(370, 65)">
              <circle cx="0" cy="0" r="34" fill="#FFFFFF" stroke="#1E293B" stroke-width="3"/>
              <text x="0" y="11" text-anchor="middle" font-size="32" font-weight="700" fill="#1E293B">2</text>
            </g>
            <g class="nc nc-3" transform="translate(530, 65)">
              <circle cx="0" cy="0" r="34" fill="#FFFFFF" stroke="#1E293B" stroke-width="3"/>
              <text x="0" y="11" text-anchor="middle" font-size="32" font-weight="700" fill="#1E293B">3</text>
            </g>
            <g class="nc nc-4" transform="translate(690, 65)">
              <circle cx="0" cy="0" r="34" fill="#FFFFFF" stroke="#1E293B" stroke-width="3"/>
              <text x="0" y="11" text-anchor="middle" font-size="32" font-weight="700" fill="#1E293B">4</text>
            </g>
            <text x="450" y="132" text-anchor="middle" font-size="22" fill="#64748B">doa pendek</text>
          </g>
          <g class="anak-fig" transform="translate(155, 290)">
            <circle cx="0" cy="-50" r="24" fill="#FFFFFF" stroke="#1E293B" stroke-width="3.2"/>
            <path d="M-16,-64 Q0,-78 16,-64" fill="none" stroke="#1E293B" stroke-width="2.6" stroke-linecap="round"/>
            <circle cx="-7" cy="-52" r="2.2" fill="#1E293B"/><circle cx="7" cy="-52" r="2.2" fill="#1E293B"/>
            <path d="M-6,-43 Q0,-38 6,-43" fill="none" stroke="#1E293B" stroke-width="2" stroke-linecap="round"/>
            <path class="draw-line" d="M-24,-10 C-26,-40 26,-40 24,-10 L20,58 M-20,58 L-24,-10 M-18,18 L-36,-28 M18,18 L36,-28" fill="none" stroke="#1E293B" stroke-width="3.2" stroke-linecap="round"/>
            <text x="0" y="92" text-anchor="middle" font-size="24" font-weight="600" fill="#1E293B">anak</text>
          </g>
          <g class="pahala-flow">
            <text x="450" y="228" text-anchor="middle" font-size="24" fill="#64748B">pahala</text>
            <path class="draw-line flow-wave" d="M235,305 C320,245 390,345 480,295 C565,248 635,315 695,285" fill="none" stroke="{accent_main}" stroke-width="5.5" stroke-linecap="round"/>
            <path d="M245,320 C330,260 400,360 490,310 C575,263 645,330 695,300" fill="none" stroke="#94A3B8" stroke-width="1.8" stroke-dasharray="6 8" stroke-linecap="round"/>
            <circle class="flow-dot fd-1" cx="310" cy="278" r="7" fill="{accent_main}" stroke="#1E293B" stroke-width="2"/>
            <circle class="flow-dot fd-2" cx="450" cy="306" r="8" fill="{accent_main}" stroke="#1E293B" stroke-width="2"/>
            <circle class="flow-dot fd-3" cx="595" cy="275" r="7" fill="{accent_main}" stroke="#1E293B" stroke-width="2"/>
          </g>
          <g class="kita-heart" transform="translate(745, 300)">
            <path d="M0,26 C-34,-2 -34,-34 -14,-34 C-4,-34 0,-22 0,-22 C0,-22 4,-34 14,-34 C34,-34 34,-2 0,26 Z" fill="{accent_main}" stroke="#1E293B" stroke-width="3.2"/>
            <path d="M-16,-18 C-16,-24 -10,-26 -7,-23" fill="none" stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round"/>
            <text x="0" y="64" text-anchor="middle" font-size="24" font-weight="600" fill="#1E293B">kita</text>
            <text class="inf-mark" x="0" y="-56" text-anchor="middle" font-size="40" font-weight="700" fill="#475569">∞</text>
          </g>
        </svg>"""

    if kind == "doa_orang_tua":
        return f"""<svg viewBox="0 0 900 320" class="doodle-svg">
          {badge}
          {sparkles}
          <g class="hearts-pair" transform="translate(450, 145)">
            <g class="h-left" transform="translate(-110, 0)">
              <path d="M0,38 C-48,-4 -48,-46 -20,-46 C-6,-46 0,-30 0,-30 C0,-30 6,-46 20,-46 C48,-46 48,-4 0,38 Z" fill="{accent_soft}" stroke="#1E293B" stroke-width="3.5"/>
              <path d="M-24,-24 C-24,-32 -15,-35 -11,-30" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
              <text x="0" y="78" text-anchor="middle" font-size="25" font-weight="600" fill="#475569">ayah</text>
            </g>
            <path class="plus-spark" d="M-16,0 H16 M0,-16 V16" stroke="{accent_main}" stroke-width="5.5" stroke-linecap="round"/>
            <g class="h-right" transform="translate(110, 0)">
              <path d="M0,38 C-48,-4 -48,-46 -20,-46 C-6,-46 0,-30 0,-30 C0,-30 6,-46 20,-46 C48,-46 48,-4 0,38 Z" fill="{accent_main}" stroke="#1E293B" stroke-width="3.5"/>
              <path d="M-24,-24 C-24,-32 -15,-35 -11,-30" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
              <text x="0" y="78" text-anchor="middle" font-size="25" font-weight="600" fill="#475569">ibu</text>
            </g>
          </g>
        </svg>"""

    if kind == "doa_istiqomah":
        return f"""<svg viewBox="0 0 900 320" class="doodle-svg">
          {badge}
          {sparkles}
          <g transform="translate(265, 145)">
            <path class="h-pulse" d="M0,36 C-46,-4 -46,-44 -18,-44 C-5,-44 0,-28 0,-28 C0,-28 5,-44 18,-44 C46,-44 46,-4 0,36 Z" fill="{accent_main}" stroke="#1E293B" stroke-width="3.5"/>
            <path d="M-22,-22 C-22,-30 -14,-33 -10,-28" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
            <text x="0" y="76" text-anchor="middle" font-size="25" font-weight="600" fill="#475569">hati</text>
          </g>
          <g class="arrow-group">
            <text x="460" y="120" text-anchor="middle" font-size="24" fill="#64748B">tetap lurus</text>
            <path class="draw-line" d="M345,145 H575 M555,128 L578,145 L555,162" fill="none" stroke="#1E293B" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
            <line x1="355" y1="158" x2="545" y2="158" stroke="{accent_main}" stroke-width="2.5" stroke-dasharray="6 8" stroke-linecap="round"/>
          </g>
          <g class="crescent-group" transform="translate(660, 145)">
            <path d="M12,-42 A42,42 0 1,0 12,42 A32,32 0 1,1 12,-42 Z" fill="{accent_main}" stroke="#1E293B" stroke-width="3.2"/>
            <path d="M24,-22 L27,-14 L35,-11 L27,-8 L24,0 L21,-8 L13,-11 L21,-14 Z" fill="{accent_soft}" stroke="#1E293B" stroke-width="1.5"/>
            <text x="0" y="76" text-anchor="middle" font-size="25" font-weight="600" fill="#475569">jalan Allah</text>
          </g>
        </svg>"""

    if kind == "doa_ilmu_rezeki":
        return f"""<svg viewBox="0 0 900 320" class="doodle-svg">
          {badge}
          {sparkles}
          <g class="book-group" transform="translate(330, 145)">
            <path d="M-70,-30 Q-35,-40 0,-26 Q35,-40 70,-30 V38 Q35,28 0,42 Q-35,28 -70,38 Z" fill="#FFFFFF" stroke="#1E293B" stroke-width="3"/>
            <path d="M-64,-36 Q-32,-46 0,-32 Q32,-46 64,-36 V32 Q32,22 0,36 Q-32,22 -64,32 Z" fill="{accent_soft}" stroke="#1E293B" stroke-width="3.4" stroke-linejoin="round"/>
            <line x1="0" y1="-32" x2="0" y2="36" stroke="#1E293B" stroke-width="3"/>
            <line x1="-46" y1="-14" x2="-14" y2="-18" stroke="#1E293B" stroke-width="2.4" stroke-linecap="round"/>
            <line x1="-46" y1="4" x2="-14" y2="0" stroke="#1E293B" stroke-width="2.4" stroke-linecap="round"/>
            <line x1="14" y1="-18" x2="46" y2="-14" stroke="#1E293B" stroke-width="2.4" stroke-linecap="round"/>
            <line x1="14" y1="0" x2="46" y2="4" stroke="#1E293B" stroke-width="2.4" stroke-linecap="round"/>
            <text x="0" y="80" text-anchor="middle" font-size="25" font-weight="600" fill="#475569">ilmu</text>
          </g>
          <g class="coin-group" transform="translate(570, 145)">
            <circle cx="0" cy="0" r="42" fill="{accent_soft}" stroke="#1E293B" stroke-width="3.4"/>
            <circle cx="0" cy="0" r="33" fill="none" stroke="#1E293B" stroke-width="1.6" stroke-dasharray="5 5"/>
            <text x="0" y="13" text-anchor="middle" font-size="38" font-weight="700" fill="#1E293B">$</text>
            <text x="0" y="80" text-anchor="middle" font-size="25" font-weight="600" fill="#475569">rezeki</text>
          </g>
        </svg>"""

    if kind == "doa_syukur":
        return f"""<svg viewBox="0 0 900 320" class="doodle-svg">
          {badge}
          {sparkles}
          <g class="sun-group" transform="translate(450, 140)">
            <circle cx="0" cy="0" r="46" fill="{accent_soft}" stroke="none"/>
            <circle cx="0" cy="0" r="34" fill="{accent_main}" stroke="#1E293B" stroke-width="3.4"/>
            <g class="sun-rays" stroke="#1E293B" stroke-width="3" stroke-linecap="round">
              <line x1="0" y1="-50" x2="0" y2="-68"/><line x1="0" y1="50" x2="0" y2="68"/>
              <line x1="-50" y1="0" x2="-68" y2="0"/><line x1="50" y1="0" x2="68" y2="0"/>
              <line x1="-36" y1="-36" x2="-49" y2="-49"/><line x1="36" y1="-36" x2="49" y2="-49"/>
              <line x1="-36" y1="36" x2="-49" y2="49"/><line x1="36" y1="36" x2="49" y2="49"/>
            </g>
            <text x="0" y="102" text-anchor="middle" font-size="25" font-weight="600" fill="#475569">syukur</text>
          </g>
        </svg>"""

    # closing_cta
    return f"""<svg viewBox="0 0 900 360" class="doodle-svg">
      {sparkles}
      <g transform="translate(450, 165)">
        <circle cx="0" cy="0" r="94" fill="{accent_soft}" stroke="#1E293B" stroke-width="3.4"/>
        <circle cx="0" cy="0" r="80" fill="none" stroke="#1E293B" stroke-width="1.6" stroke-dasharray="6 6"/>
        <path d="M0,34 C-44,-4 -44,-42 -18,-42 C-5,-42 0,-26 0,-26 C0,-26 5,-42 18,-42 C44,-42 44,-4 0,34 Z" fill="{accent_main}" stroke="#1E293B" stroke-width="3.2"/>
        <path d="M-20,-20 C-20,-27 -13,-30 -9,-25" fill="none" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round"/>
        <text x="0" y="132" text-anchor="middle" font-size="28" font-weight="700" fill="#1E293B">Save &amp; Amalkan</text>
      </g>
    </svg>"""


def compile_sketchbook_scene(project: SketchbookProject, out_dir: Path) -> tuple[Path, list[SketchSfxCue]]:
    """Compile SketchbookProject into 1080x1920 HTML/CSS/GSAP and return synced SFX cues."""
    out_dir.mkdir(parents=True, exist_ok=True)
    cues: list[SketchSfxCue] = []
    total_slides = len(project.slides)

    css = """@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px; height: 1920px; overflow: hidden;
  background: #F8FAFC; color: #1E293B;
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  -webkit-font-smoothing: antialiased;
}
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background-color: #F8FAFC;
  background-image: radial-gradient(#CBD5E1 1.5px, transparent 1.5px);
  background-size: 36px 36px;
}
.slide {
  position: absolute; inset: 0; opacity: 0; visibility: hidden;
  display: flex; flex-direction: column; align-items: center;
}
.top-bar {
  position: absolute; top: 105px; left: 72px; right: 72px;
  display: flex; justify-content: space-between; align-items: center;
}
.watermark { font-size: 26px; font-weight: 600; color: #64748B; }
.counter { font-size: 26px; font-weight: 700; color: #94A3B8; letter-spacing: 0.06em; }
.slide-title {
  position: absolute; top: 185px; left: 72px; right: 72px;
  text-align: center; font-size: 56px; font-weight: 800; color: #1E293B; line-height: 1.2;
}
.title-underline {
  display: inline-block; position: relative; padding-bottom: 8px;
  border-bottom: 6px solid var(--accent-main);
}
.doodle-wrap {
  position: absolute; top: 310px; left: 90px; width: 900px; height: 420px;
  display: flex; align-items: center; justify-content: center;
}
.doodle-svg { width: 100%; height: 100%; overflow: visible; }
.arabic-card {
  position: absolute; top: 755px; left: 72px; width: 936px;
  background: #FFFFFF; border: 3.5px solid #1E293B; border-radius: 34px;
  padding: 54px 48px 46px; text-align: center;
  box-shadow: 0 18px 40px rgba(30, 41, 59, 0.08);
}
.card-ornament {
  position: absolute; font-size: 26px; color: #94A3B8; line-height: 1;
}
.co-tl { top: 18px; left: 24px; }
.co-tr { top: 18px; right: 24px; }
.co-bl { bottom: 18px; left: 24px; }
.co-br { bottom: 18px; right: 24px; }
.source-pill {
  position: absolute; top: -24px; left: 50%; transform: translateX(-50%);
  background: #FFFFFF; border: 2.5px solid #1E293B; border-radius: 999px;
  padding: 8px 26px; font-size: 23px; font-weight: 700; color: #475569; white-space: nowrap;
}
.arabic-text {
  font-family: 'Amiri', serif; font-size: 62px; font-weight: 700;
  color: #1E293B; line-height: 1.75; direction: rtl;
}
.arabic-text .hl {
  background: var(--accent-soft); padding: 2px 14px; border-radius: 14px;
  border-bottom: 4px solid var(--accent-main);
}
.translation-text {
  margin-top: 26px; font-size: 28px; color: #64748B; line-height: 1.45;
}
.caption-zone {
  position: absolute; bottom: 230px; left: 72px; width: 936px; text-align: center;
}
.caption-text {
  font-size: 46px; font-weight: 700; color: #334155; line-height: 1.42;
}
.caption-text .hl {
  background: var(--accent-soft); color: #0F172A;
  padding: 4px 14px; border-radius: 12px; display: inline-block;
}
.dots-bar {
  position: absolute; bottom: 135px; left: 0; width: 100%;
  display: flex; justify-content: center; gap: 16px;
}
.dot {
  width: 14px; height: 14px; border-radius: 999px; background: #CBD5E1;
}
.dot.active { width: 42px; background: #1E293B; }
"""

    slides_html = []
    slides_meta = []
    for s in project.slides:
        sid = f"sb_slide_{s.slide_num}"
        accent_main, accent_soft = ACCENT_HEX[s.accent]
        slides_meta.append({"id": sid, "start": s.start_sec, "end": s.end_sec, "doodle": s.doodle})

        dots_html = "".join(
            f'<div class="dot{" active" if (d + 1) == s.slide_num else ""}"></div>'
            for d in range(total_slides)
        )

        card_html = ""
        if s.arabic_text:
            card_html = f"""
      <div class="arabic-card">
        <span class="card-ornament co-tl">۞</span>
        <span class="card-ornament co-tr">۞</span>
        <span class="card-ornament co-bl">۞</span>
        <span class="card-ornament co-br">۞</span>
        <div class="source-pill">{html.escape(s.source_ref)}</div>
        <div class="arabic-text">{_highlight_text(s.arabic_text, s.arabic_highlight)}</div>
        <div class="translation-text">{html.escape(s.translation_text)}</div>
      </div>"""

        slides_html.append(
            f"""
    <section id="{sid}" class="slide" style="--accent-main:{accent_main};--accent-soft:{accent_soft};">
      <div class="top-bar">
        <div class="watermark">{html.escape(project.watermark)}</div>
        <div class="counter">{s.slide_num:02d}/{total_slides:02d}</div>
      </div>
      <div class="slide-title"><span class="title-underline">{html.escape(s.title)}</span></div>
      <div class="doodle-wrap">{_doodle_svg(s.doodle, accent_main, accent_soft, s.badge_num)}</div>
      {card_html}
      <div class="caption-zone">
        <div class="caption-text">{_highlight_text(s.caption_text, s.caption_highlight)}</div>
      </div>
      <div class="dots-bar">{dots_html}</div>
    </section>"""
        )

        cues.append(SketchSfxCue(time_sec=round(s.start_sec, 2), kind="page_whoosh", gain=0.85))
        cues.append(SketchSfxCue(time_sec=round(s.start_sec + 0.35, 2), kind="pen_sketch", gain=0.9))
        if s.arabic_text:
            cues.append(SketchSfxCue(time_sec=round(s.start_sec + 0.85, 2), kind="card_chime", gain=0.85))
        if s.caption_highlight:
            cues.append(SketchSfxCue(time_sec=round(s.start_sec + 1.45, 2), kind="marker_highlight", gain=0.85))

    index_html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=1080, initial-scale=1.0" />
  <title>{html.escape(project.slug)}</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <div id="stage">
    {''.join(slides_html)}
  </div>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script src="timeline.js"></script>
</body>
</html>
"""

    timeline_js = f"""const SLIDES = {json.dumps(slides_meta)};
const tl = gsap.timeline({{ paused: true }});

SLIDES.forEach((s, idx) => {{
  const el = document.getElementById(s.id);
  const t0 = s.start;
  const dur = Math.max(2.0, s.end - t0);
  tl.set(el, {{ autoAlpha: 1 }}, t0);
  if (idx > 0) {{
    tl.to(document.getElementById(SLIDES[idx - 1].id), {{ autoAlpha: 0, duration: 0.24 }}, t0);
  }}

  tl.fromTo(el.querySelector(".slide-title"), {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, t0 + 0.08);
  tl.fromTo(el.querySelector(".doodle-wrap"), {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.55, ease: "back.out(1.4)" }}, t0 + 0.15);

  // Hand-drawn stroke reveal
  el.querySelectorAll(".draw-line").forEach((ln) => {{
    const len = typeof ln.getTotalLength === "function" ? ln.getTotalLength() : 420;
    tl.fromTo(ln, {{ strokeDasharray: len, strokeDashoffset: len }}, {{ strokeDashoffset: 0, duration: 0.85, ease: "power2.out" }}, t0 + 0.25);
  }});

  // Continuous gentle doodle float
  const cycles = Math.max(2, Math.round(dur / 1.6));
  tl.to(el.querySelector(".doodle-wrap"), {{ y: -8, duration: (dur - 0.6) / cycles, repeat: cycles - 1, yoyo: true, ease: "sine.inOut" }}, t0 + 0.6);

  const card = el.querySelector(".arabic-card");
  if (card) {{
    tl.fromTo(card, {{ opacity: 0, y: 28, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.3)" }}, t0 + 0.45);
  }}

  tl.fromTo(el.querySelector(".caption-zone"), {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.42, ease: "power3.out" }}, t0 + 0.25);
  el.querySelectorAll(".hl").forEach((hl) => {{
    tl.fromTo(hl, {{ scale: 0.92 }}, {{ scale: 1.06, duration: 0.38, yoyo: true, repeat: 1, ease: "sine.inOut" }}, t0 + 1.15);
  }});

  if (s.doodle === "intro_anak_pahala") {{
    el.querySelectorAll(".flow-dot").forEach((fd, k) => {{
      tl.to(fd, {{ y: -10, duration: 0.7, repeat: Math.max(2, Math.floor(dur / 0.8)), yoyo: true, ease: "sine.inOut" }}, t0 + 0.4 + k * 0.22);
    }});
  }}
}});

window.__seek = (sec) => {{ tl.seek(sec, false); }};
window.__seek(0);
"""

    (out_dir / "styles.css").write_text(css, encoding="utf-8")
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")
    (out_dir / "timeline.js").write_text(timeline_js, encoding="utf-8")
    return out_dir / "index.html", cues

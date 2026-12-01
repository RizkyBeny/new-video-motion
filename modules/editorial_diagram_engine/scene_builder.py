"""Compile EditorialDiagramProject into a 1080x1920 2D Editorial Paper Diagram (DeeHng_NupD 1:1 parity)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

SemanticColor = Literal["amber", "emerald", "coral", "blue", "paper", "ink"]


class BeatElement(BaseModel):
    kind: Literal[
        "cover_hero",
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
    img_src: str = ""
    rotate_deg: float = -2.0
    crossed_out: bool = False
    checked: bool = False
    enter_delay: float = 0.0
    y_offset: int = 0


class DiagramBeatSpec(BaseModel):
    beat_num: int = Field(..., ge=1)
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    cam_zoom: float = 1.02
    cam_y: int = 0
    elements: list[BeatElement] = Field(default_factory=list)


class WordCue(BaseModel):
    t: float
    words: list[str]
    active: int
    accent: Literal["default", "emerald", "coral", "blue"] = "default"


class EditorialDiagramProject(BaseModel):
    slug: str
    title: str
    duration_sec: float = Field(..., gt=0.0)
    fps: int = 30
    beats: list[DiagramBeatSpec]
    word_cues: list[WordCue] = Field(default_factory=list)


# Solid halftone-ready silhouettes with crisp white (#F6F3EA) outer stroke
_ICONS_SVG: dict[str, str] = {
    "person": (
        '<circle cx="50" cy="34" r="14" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3.5"/>'
        '<path d="M24 80c0-15 11-25 26-25s26 10 26 25z" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3.5" stroke-linejoin="round"/>'
    ),
    "hourglass": (
        '<path d="M26 18h48v8H26zM26 74h48v8H26z" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3"/>'
        '<path d="M32 26h36c0 16-14 20-14 24s14 8 14 24H32c0-16 14-20 14-24s-14-8-14-24z" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3.2" stroke-linejoin="round"/>'
    ),
    "scale": (
        '<rect x="46" y="20" width="8" height="54" rx="2" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="2.5"/>'
        '<rect x="28" y="72" width="44" height="9" rx="2" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="2.5"/>'
        '<path d="M22 33h56l-10 24H14l10-24M76 33l10 24H66l10-24" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="2.8" stroke-linejoin="round"/>'
    ),
    "waves": (
        '<path d="M22 30h56l-8 48H30z" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3.2" stroke-linejoin="round"/>'
        '<path d="M27 50c7-5 15 5 23 0s16 5 23 0M29 63c7-5 14 5 21 0s14 5 21 0" fill="none" stroke="#F6F3EA" stroke-width="3.5" stroke-linecap="round"/>'
    ),
    "quran": (
        '<path d="M18 28c14-5 24-1 32 6 8-7 18-11 32-6v44c-14-5-24-1-32 6-8-7-18-11-32-6z" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3.5" stroke-linejoin="round"/>'
        '<path d="M50 34v44M27 42h15M27 52h15M58 42h15M58 52h15" stroke="#F6F3EA" stroke-width="3" stroke-linecap="round"/>'
    ),
    "lantern": (
        '<path d="M46 15h8v8h-8zM34 23h32l5 12H29zM31 35h38v30H31zM36 65h28l-5 14H41z" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3" stroke-linejoin="round"/>'
        '<circle cx="50" cy="50" r="8" fill="#EBB523" stroke="#F6F3EA" stroke-width="2.5"/>'
    ),
    "flower": (
        '<path d="M47 48h6v32h-6z" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="2.2"/>'
        '<circle cx="50" cy="30" r="11" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3"/>'
        '<circle cx="34" cy="40" r="10" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3"/>'
        '<circle cx="66" cy="40" r="10" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3"/>'
        '<circle cx="50" cy="44" r="7" fill="#EBB523" stroke="#F6F3EA" stroke-width="2.5"/>'
    ),
    "seed": (
        '<path d="M47 42h6v36h-6z" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="2.2"/>'
        '<path d="M48 52c-16-2-22-14-16-22 10 0 18 8 16 22zM52 46c16-2 22-14 16-22-10 0-18 8-16 22z" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3" stroke-linejoin="round"/>'
    ),
    "coins": (
        '<ellipse cx="42" cy="66" rx="22" ry="9" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3"/>'
        '<ellipse cx="42" cy="54" rx="22" ry="9" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3"/>'
        '<ellipse cx="56" cy="40" rx="22" ry="9" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3"/>'
    ),
    "heart": (
        '<path d="M50 78S20 58 20 37c0-11 8-18 18-18 6 0 10 3 12 8 2-5 6-8 12-8 10 0 18 7 18 18 0 21-30 41-30 41z" fill="url(#ht-fill)" stroke="#F6F3EA" stroke-width="3.5" stroke-linejoin="round"/>'
    ),
    "calendar": (
        '<rect x="22" y="24" width="56" height="54" rx="5" fill="#F6F3EA" stroke="#1E1E1E" stroke-width="3.5"/>'
        '<path d="M22 39h56v-10a5 5 0 0 0-5-5H27a5 5 0 0 0-5 5z" fill="#1E1E1E"/>'
        '<text x="50" y="67" text-anchor="middle" font-family="Oswald, sans-serif" font-size="24" font-weight="700" fill="#1E1E1E">?</text>'
    ),
}

_SVG_DEFS = """<svg width="0" height="0" style="position:absolute;">
  <defs>
    <pattern id="ht-fill" width="6" height="6" patternUnits="userSpaceOnUse">
      <rect width="6" height="6" fill="#1E1E1E"/>
      <circle cx="2" cy="2" r="1.15" fill="rgba(246,243,234,0.38)"/>
      <circle cx="5" cy="5" r="0.9" fill="rgba(246,243,234,0.28)"/>
    </pattern>
    <filter id="paper-grain">
      <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" stitchTiles="stitch"/>
      <feColorMatrix type="saturate" values="0"/>
    </filter>
  </defs>
</svg>"""

_CSS_TEMPLATE = """@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Inter:wght@500;600;700;800&family=Oswald:wght@700&family=Playfair+Display:ital,wght@0,600;0,700;1,600;1,700&display=swap');

* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; width: 1080px; height: 1920px;
  overflow: hidden; background: #EAE5D4; font-family: 'Inter', sans-serif;
}
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background-color: #EAE5D4;
  background-image:
    linear-gradient(to right, rgba(30, 30, 30, 0.04) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(30, 30, 30, 0.04) 1px, transparent 1px);
  background-size: 180px 180px;
}
/* Central drafting circle */
#stage::before {
  content: ''; position: absolute; left: 50%; top: 47%; transform: translate(-50%, -50%);
  width: 740px; height: 740px; border-radius: 50%;
  border: 2px solid rgba(30, 30, 30, 0.065); pointer-events: none; z-index: 2;
}
/* Rich top & bottom analog parchment vignette */
#stage::after {
  content: ''; position: absolute; inset: 0; pointer-events: none; z-index: 40;
  background:
    linear-gradient(to bottom, rgba(160, 152, 128, 0.28) 0%, transparent 18%, transparent 82%, rgba(160, 152, 128, 0.30) 100%),
    radial-gradient(circle at 50% 48%, transparent 56%, rgba(130, 122, 100, 0.18) 100%);
}
.grain-overlay {
  position: absolute; inset: 0; z-index: 3; pointer-events: none; opacity: 0.045;
  background-image: radial-gradient(#1E1E1E 0.8px, transparent 0.8px);
  background-size: 8px 8px;
}
/* Inner stage crop marks framing the active editorial zone */
.crop-mark {
  position: absolute; width: 28px; height: 28px; z-index: 5; pointer-events: none;
  border-color: rgba(30, 30, 30, 0.24); border-style: solid; border-width: 0;
}
.cm-tl { top: 240px; left: 86px; border-top-width: 2px; border-left-width: 2px; }
.cm-tr { top: 240px; right: 86px; border-top-width: 2px; border-right-width: 2px; }
.cm-bl { bottom: 320px; left: 86px; border-bottom-width: 2px; border-left-width: 2px; }
.cm-br { bottom: 320px; right: 86px; border-bottom-width: 2px; border-right-width: 2px; }

.beat {
  position: absolute; inset: 0; z-index: 15;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  padding: 150px 88px 300px 88px; gap: 30px;
  opacity: 0; visibility: hidden;
}
#camera-rig {
  position: absolute; inset: 0; z-index: 14; transform-origin: 50% 46%;
}

/* Tilted Editorial Tape Banners (sharp masking-tape silhouette) */
.tape-banner {
  padding: 16px 46px; font-family: 'Oswald', sans-serif;
  font-size: 92px; font-weight: 700; letter-spacing: 1.5px; line-height: 1.02;
  text-transform: uppercase; color: #1E1E1E; border-radius: 2px;
  box-shadow: 0 14px 28px rgba(30, 30, 30, 0.14);
}
.bg-amber { background: #EBB523; color: #1E1E1E; }
.bg-coral { background: #D9462F; color: #F6F3EA; }
.bg-emerald { background: #1E945A; color: #F6F3EA; }
.bg-blue { background: #1D6EC7; color: #F6F3EA; }
.bg-paper { background: #F6F3EA; color: #1E1E1E; }
.bg-ink { background: #1E1E1E; color: #F6F3EA; }

.arrow-tag {
  background: #F6F3EA; color: #1E1E1E; padding: 10px 24px; border-radius: 3px;
  font-family: 'Inter', sans-serif; font-size: 24px; font-weight: 800; letter-spacing: 1.8px;
  text-transform: uppercase; box-shadow: 0 8px 18px rgba(30, 30, 30, 0.10);
  border: 1px solid rgba(30, 30, 30, 0.18);
}

/* Sharp Editorial Paper Cards with bottom micro-tag */
.quote-card, .arabic-card {
  width: 100%; max-width: 880px; background: #F6F3EA; border-radius: 3px;
  padding: 36px 46px 28px 46px; text-align: left;
  border: 1px solid rgba(30, 30, 30, 0.15);
  box-shadow: 0 18px 36px rgba(30, 30, 30, 0.11);
}
.arabic-card { text-align: center; padding: 32px 42px 24px 42px; }
.card-kicker {
  font-family: 'Inter', sans-serif; font-size: 21px; font-weight: 700;
  letter-spacing: 2px; text-transform: uppercase; color: #9A968A; margin-bottom: 14px;
}
.quote-text {
  font-family: 'Playfair Display', serif; font-style: italic; font-size: 46px; font-weight: 700;
  line-height: 1.32; color: #1E1E1E;
}
.arabic-text {
  font-family: 'Amiri', serif; font-size: 64px; font-weight: 700;
  line-height: 1.52; color: #1E1E1E; direction: rtl;
}
.card-footer {
  margin-top: 22px; padding-top: 14px; border-top: 1px solid rgba(30, 30, 30, 0.10);
  display: flex; justify-content: flex-start;
}
.source-chip {
  font-size: 17px; font-weight: 700; letter-spacing: 1.5px; text-transform: uppercase;
  color: #6B675D; padding: 4px 10px; border: 1px solid rgba(30, 30, 30, 0.20); border-radius: 2px;
}

.compare-row {
  position: relative; width: 100%; max-width: 860px; background: #F6F3EA;
  border-radius: 3px; padding: 26px 34px;
  display: flex; align-items: center; gap: 22px;
  border: 1px solid rgba(30, 30, 30, 0.15);
  box-shadow: 0 12px 24px rgba(30, 30, 30, 0.09);
}
.compare-row.is-checked { border-color: #1E945A; border-width: 2px; }
.compare-badge {
  width: 44px; height: 44px; border-radius: 3px; flex-shrink: 0;
  display: flex; align-items: center; justify-content: center;
  font-size: 26px; font-weight: 800;
}
.cb-cross { background: rgba(217, 70, 47, 0.14); color: #D9462F; border: 1px solid rgba(217, 70, 47, 0.35); }
.cb-check { background: #1E945A; color: #F6F3EA; }
.compare-label {
  font-family: 'Oswald', sans-serif; font-size: 46px; font-weight: 700;
  letter-spacing: 1px; text-transform: uppercase; color: #1E1E1E;
}
.compare-row.is-crossed .compare-label { color: #9A968A; }
.strike-line {
  position: absolute; left: 22px; right: 22px; top: 50%; height: 6px;
  background: #D9462F; border-radius: 2px; transform-origin: left center;
}

/* Halftone Semantic Circle Badge */
.circle-badge {
  width: 240px; height: 240px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  border: 5px solid #F6F3EA;
  box-shadow: 0 18px 34px rgba(30, 30, 30, 0.18), inset 0 0 0 2px rgba(30,30,30,0.12);
}
.circle-badge svg { width: 158px; height: 158px; }
.circle-badge img { width: 184px; height: 184px; object-fit: contain; filter: drop-shadow(0 6px 10px rgba(30,30,30,0.20)); }

/* Left-Text / Right-Circle Stacked Possibility Strip */
.stack-row {
  width: 100%; max-width: 880px; background: #F6F3EA; border-radius: 3px;
  padding: 20px 30px; display: flex; align-items: center; justify-content: space-between; gap: 24px;
  border: 1px solid rgba(30, 30, 30, 0.15);
  box-shadow: 0 14px 28px rgba(30, 30, 30, 0.10);
}
.stack-kicker {
  font-size: 20px; font-weight: 700; letter-spacing: 1.6px;
  text-transform: uppercase; color: #8A867A;
}
.stack-title {
  font-family: 'Oswald', sans-serif; font-size: 52px; font-weight: 700; line-height: 1.08;
  text-transform: uppercase; color: #1E1E1E; margin-top: 4px;
}
.stack-circle {
  width: 128px; height: 128px; border-radius: 50%; flex-shrink: 0;
  display: flex; align-items: center; justify-content: center;
  border: 4px solid #F6F3EA;
  box-shadow: 0 10px 20px rgba(30, 30, 30, 0.16);
}
.stack-circle svg { width: 84px; height: 84px; }
.stack-circle img { width: 102px; height: 102px; object-fit: contain; filter: drop-shadow(0 4px 6px rgba(30,30,30,0.18)); }

/* Stat Counter Card (DeeHng_NupD Frame 12 style) */
.stat-card {
  width: 100%; max-width: 820px; background: #F6F3EA; border-radius: 3px;
  padding: 32px 40px; text-align: left;
  border: 1px solid rgba(30, 30, 30, 0.15);
  box-shadow: 0 18px 34px rgba(30, 30, 30, 0.11);
}
.stat-box {
  display: inline-flex; align-items: center; justify-content: center;
  min-width: 104px; height: 104px; padding: 0 22px;
  border: 2px solid #1E945A; border-radius: 4px; background: rgba(30, 148, 90, 0.08);
  font-family: 'Oswald', sans-serif; font-size: 68px; font-weight: 700; color: #1E945A;
}
.stat-label {
  font-family: 'Playfair Display', serif; font-size: 40px; font-weight: 700;
  color: #1E1E1E; margin-top: 18px;
}

.serif-stmt {
  font-family: 'Playfair Display', serif; font-style: italic;
  font-size: 58px; font-weight: 700; text-align: center;
  line-height: 1.25; color: #1E1E1E; max-width: 860px;
}

/* True SVG Curved Feedback Loops around Central Circle */
.loops-stage {
  position: relative; width: 880px; height: 470px;
  display: flex; align-items: center; justify-content: center;
}
.loops-svg {
  position: absolute; inset: 0; width: 880px; height: 470px; pointer-events: none; z-index: 2;
}
.loop-center { position: relative; z-index: 4; }
.loop-tag {
  position: absolute; z-index: 6; padding: 6px 16px; border-radius: 3px;
  font-family: 'Oswald', sans-serif; font-size: 26px; font-weight: 700;
  letter-spacing: 1px; text-transform: uppercase;
  box-shadow: 0 6px 14px rgba(30, 30, 30, 0.12);
}
.lt-top-right { top: 4px; right: 44px; background: #1E945A; color: #F6F3EA; }
.lt-bot-right { bottom: 6px; right: 34px; background: #F6F3EA; color: #1E945A; border: 1.5px solid #1E945A; }
.lt-top-left { top: 4px; left: 44px; background: #D9462F; color: #F6F3EA; }
.lt-bot-left { bottom: 6px; left: 34px; background: #F6F3EA; color: #D9462F; border: 1.5px solid #D9462F; }

/* Viral 1M-View Cover Hero (Equation + Dual Contrast Circles) */
.cover-wrap {
  width: 100%; max-width: 900px; display: flex; flex-direction: column;
  align-items: center; text-align: center; gap: 22px;
}
.cover-eyebrow {
  font-family: 'Oswald', sans-serif; font-size: 56px; font-weight: 700;
  letter-spacing: 2px; text-transform: uppercase; color: #1E1E1E; line-height: 1.05;
}
.cover-headline {
  background: #EBB523; color: #1E1E1E; padding: 14px 48px; border-radius: 3px;
  font-family: 'Oswald', sans-serif; font-size: 102px; font-weight: 700;
  letter-spacing: 1.5px; line-height: 1.0; text-transform: uppercase;
  transform: rotate(-1.5deg); box-shadow: 0 16px 32px rgba(30, 30, 30, 0.16);
}
.cover-sub {
  font-family: 'Playfair Display', serif; font-style: italic; font-size: 38px;
  font-weight: 700; color: #3D3A32; margin-top: 4px;
}
.cover-dash {
  width: 96px; height: 5px; background: #EBB523; border-radius: 3px; margin: 2px auto 10px auto;
}
.cover-eq {
  display: flex; align-items: center; justify-content: center; gap: 28px;
  width: 100%; margin-top: 8px;
}
.eq-col {
  display: flex; flex-direction: column; align-items: center; gap: 16px; width: 290px;
}
.eq-circle {
  width: 245px; height: 245px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  border: 5px solid #F6F3EA;
  box-shadow: 0 18px 34px rgba(30, 30, 30, 0.18);
}
.eq-circle img { width: 186px; height: 186px; object-fit: contain; filter: drop-shadow(0 6px 10px rgba(30,30,30,0.22)); }
.eq-label {
  padding: 8px 20px; border-radius: 3px; font-family: 'Oswald', sans-serif;
  font-size: 32px; font-weight: 700; letter-spacing: 1.2px; text-transform: uppercase;
  box-shadow: 0 8px 16px rgba(30, 30, 30, 0.12);
}
.eq-op {
  font-family: 'Oswald', sans-serif; font-size: 96px; font-weight: 700;
  color: #1E1E1E; margin-bottom: 44px;
}

/* Crisp Off-White Paper Subtitle Bar */
#subtitle-pill {
  position: absolute; bottom: 118px; left: 50%; transform: translateX(-50%);
  max-width: 920px; width: fit-content;
  background: rgba(246, 243, 234, 0.94); border-radius: 4px; padding: 16px 32px;
  text-align: center; z-index: 35; white-space: nowrap;
  border: 1px solid rgba(30, 30, 30, 0.12);
  box-shadow: 0 12px 26px rgba(30, 30, 30, 0.11);
  font-family: 'Inter', sans-serif; font-weight: 600; font-size: 36px; line-height: 1.3;
}
.w-spoken { color: #1E1E1E; margin: 0 5px; }
.w-spoken.acc-emerald { color: #1E945A; font-weight: 700; }
.w-spoken.acc-coral { color: #D9462F; font-weight: 700; }
.w-spoken.acc-blue { color: #1D6EC7; font-weight: 700; }
.w-upcoming { color: #9A968A; margin: 0 5px; }
"""


def _render_element(el: BeatElement) -> str:
    cls_bg = f"bg-{el.color}"
    d = f'data-delay="{el.enter_delay}"'
    if el.kind == "cover_hero":
        left_img, right_img = el.img_src.split("|") if "|" in el.img_src else (el.img_src, el.img_src)
        left_lbl, right_lbl = el.label.split("|") if "|" in el.label else ("DUNIA", "DZIKIR")
        return (
            f'      <div class="beat-el cover-wrap" {d}>'
            f'        <div class="cover-eyebrow">{el.label and ""}{el.text.split("|")[0]}</div>'
            f'        <div class="cover-headline">{el.text.split("|")[1] if "|" in el.text else el.text}</div>'
            f'        <div class="cover-sub">{el.subtext}</div>'
            f'        <div class="cover-dash"></div>'
            f'        <div class="cover-eq">'
            f'          <div class="eq-col"><div class="eq-circle bg-coral"><img src="{left_img}" alt="left" /></div><div class="eq-label bg-coral">{left_lbl}</div></div>'
            f'          <div class="eq-op">≠</div>'
            f'          <div class="eq-col"><div class="eq-circle bg-emerald"><img src="{right_img}" alt="right" /></div><div class="eq-label bg-emerald">{right_lbl}</div></div>'
            f'        </div>'
            f'      </div>'
        )
    if el.kind == "tape_banner":
        return f'      <div class="beat-el tape-banner {cls_bg}" {d} style="transform:rotate({el.rotate_deg}deg);">{el.text}</div>'
    if el.kind == "arrow_tag":
        return f'      <div class="beat-el arrow-tag" {d}>{el.text}</div>'
    if el.kind == "quote_card":
        kicker = f'<div class="card-kicker">{el.label}</div>' if el.label else ""
        footer = f'<div class="card-footer"><span class="source-chip">{el.subtext}</span></div>' if el.subtext else ""
        return f'      <div class="beat-el quote-card" {d}>{kicker}<div class="quote-text">{el.text}</div>{footer}</div>'
    if el.kind == "arabic_card":
        kicker = f'<div class="card-kicker">{el.label}</div>' if el.label else ""
        footer = f'<div class="card-footer"><span class="source-chip">{el.subtext}</span></div>' if el.subtext else ""
        return f'      <div class="beat-el arabic-card" {d}>{kicker}<div class="arabic-text">{el.text}</div>{footer}</div>'
    if el.kind == "compare_row":
        state_cls = "is-crossed" if el.crossed_out else ("is-checked" if el.checked else "")
        badge = '<div class="compare-badge cb-cross">✕</div>' if el.crossed_out else ('<div class="compare-badge cb-check">✓</div>' if el.checked else '<div class="compare-badge">•</div>')
        strike = '<div class="strike-line"></div>' if el.crossed_out else ""
        return f'      <div class="beat-el compare-row {state_cls}" {d}>{badge}<div class="compare-label">{el.text}</div>{strike}</div>'
    if el.kind == "circle_icon":
        inner = f'<img src="{el.img_src}" alt="icon" />' if el.img_src else f'<svg viewBox="0 0 100 100">{_ICONS_SVG.get(el.icon, _ICONS_SVG["lantern"])}</svg>'
        return f'      <div class="beat-el circle-badge {cls_bg}" {d}>{inner}</div>'
    if el.kind == "stack_row":
        inner = f'<img src="{el.img_src}" alt="icon" />' if el.img_src else f'<svg viewBox="0 0 100 100">{_ICONS_SVG.get(el.icon, _ICONS_SVG["lantern"])}</svg>'
        return (
            f'      <div class="beat-el stack-row" {d}>'
            f'<div><div class="stack-kicker">{el.label}</div><div class="stack-title">{el.text}</div></div>'
            f'<div class="stack-circle {cls_bg}">{inner}</div></div>'
        )
    if el.kind == "stat_counter":
        kicker = f'<div class="card-kicker">{el.label}</div>' if el.label else ""
        return f'      <div class="beat-el stat-card" {d}>{kicker}<div class="stat-box">{el.text}</div><div class="stat-label">{el.subtext}</div></div>'
    if el.kind == "serif_statement":
        return f'      <div class="beat-el serif-stmt" {d}>{el.text}</div>'
    if el.kind == "feedback_loops":
        inner = f'<img src="{el.img_src}" alt="icon" />' if el.img_src else f'<svg viewBox="0 0 100 100">{_ICONS_SVG.get(el.icon, _ICONS_SVG["person"])}</svg>'
        return (
            f'      <div class="beat-el loops-stage" {d}>'
            f'        <svg class="loops-svg" viewBox="0 0 880 470">'
            f'          <defs>'
            f'            <marker id="arr-em" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M1,1 L9,5 L1,9 Z" fill="#1E945A"/></marker>'
            f'            <marker id="arr-co" markerWidth="10" markerHeight="10" refX="7" refY="5" orient="auto"><path d="M1,1 L9,5 L1,9 Z" fill="#D9462F"/></marker>'
            f'          </defs>'
            f'          <path class="loop-arc" d="M 555 190 C 660 60, 810 110, 810 235 C 810 360, 660 410, 560 285" fill="none" stroke="#1E945A" stroke-width="6" stroke-linecap="round" marker-end="url(#arr-em)"/>'
            f'          <path class="loop-arc" d="M 325 190 C 220 60, 70 110, 70 235 C 70 360, 220 410, 320 285" fill="none" stroke="#D9462F" stroke-width="6" stroke-linecap="round" marker-end="url(#arr-co)"/>'
            f'        </svg>'
            f'        <div class="loop-tag lt-top-right">{el.text}</div>'
            f'        <div class="loop-tag lt-bot-right">{el.subtext}</div>'
            f'        <div class="loop-tag lt-top-left">{el.label}</div>'
            f'        <div class="loop-tag lt-bot-left">→ KEMBALI KE DIRI</div>'
            f'        <div class="circle-badge {cls_bg} loop-center">{inner}</div>'
            f'      </div>'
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
        beats_html.append(f'      <section class="beat" id="{bid}">\n{inner}\n      </section>')
        beats_meta.append({
            "id": f"#{bid}",
            "start": beat.start_sec,
            "end": beat.end_sec,
            "zoom": beat.cam_zoom,
            "camY": beat.cam_y,
            "isFirst": idx == 0,
        })

    html = (
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n'
        '  <meta charset="UTF-8" />\n'
        f'  <title>{project.title}</title>\n'
        '  <link rel="stylesheet" href="styles.css" />\n'
        '  <script src="../../node_modules/gsap/dist/gsap.min.js"></script>\n'
        '</head>\n<body>\n'
        f'{_SVG_DEFS}\n'
        f'  <main id="stage" data-fps="{project.fps}" data-duration="{project.duration_sec}">\n'
        '    <div class="grain-overlay"></div>\n'
        '    <div class="crop-mark cm-tl"></div><div class="crop-mark cm-tr"></div>\n'
        '    <div class="crop-mark cm-bl"></div><div class="crop-mark cm-br"></div>\n'
        '    <div id="camera-rig">\n'
        + "\n".join(beats_html)
        + '\n    </div>\n'
        + '    <div id="subtitle-pill"></div>\n'
        '  </main>\n'
        '  <script src="timeline.js"></script>\n'
        '</body>\n</html>\n'
    )

    cues_json = json.dumps([c.model_dump() for c in project.word_cues], ensure_ascii=False)
    beats_json = json.dumps(beats_meta)

    js = f"""const WORD_CUES = {cues_json};
const BEATS = {beats_json};
const subEl = document.getElementById("subtitle-pill");
const rigEl = document.getElementById("camera-rig");

function renderSubtitleAt(t) {{
  if (!WORD_CUES.length) {{ subEl.style.display = "none"; return; }}
  let current = WORD_CUES[0];
  for (let i = 0; i < WORD_CUES.length; i++) {{
    if (WORD_CUES[i].t <= t) current = WORD_CUES[i];
    else break;
  }}
  const accCls = current.accent === "emerald" ? "acc-emerald" : (current.accent === "coral" ? "acc-coral" : (current.accent === "blue" ? "acc-blue" : ""));
  subEl.innerHTML = current.words
    .map((w, i) => i <= current.active
      ? `<span class="w-spoken ${{i === current.active ? accCls : ''}}">${{w}}</span>`
      : `<span class="w-upcoming">${{w}}</span>`)
    .join("");
}}

const tl = gsap.timeline({{ paused: true }});

BEATS.forEach((b, idx) => {{
  const el = document.querySelector(b.id);
  const dur = Math.max(0.6, b.end - b.start);

  // Continuous camera breath & shot-size choreography (anti-PPT)
  if (idx === 0) {{
    gsap.set(rigEl, {{ scale: 1.0, y: 0 }});
    tl.to(rigEl, {{ scale: b.zoom, y: b.camY, duration: dur, ease: "sine.inOut" }}, 0);
  }} else {{
    tl.to(rigEl, {{ scale: b.zoom, y: b.camY, duration: Math.min(1.1, dur * 0.45), ease: "power3.out" }}, b.start);
    tl.to(rigEl, {{ scale: b.zoom + 0.035, y: b.camY - 10, duration: Math.max(0.4, dur - 1.1), ease: "sine.inOut" }}, b.start + Math.min(1.1, dur * 0.45));
  }}

  tl.set(el, {{ autoAlpha: 1 }}, b.start);

  el.querySelectorAll(".beat-el").forEach((item) => {{
    const delay = Number(item.dataset.delay || 0);
    const at = b.start + delay;

    if (item.classList.contains("cover-wrap")) {{
      // Beat 1 Cover: thumbnail-ready at t=0.0s, with kinetic VO-synced choreography across 0.0-4.4s!
      const headline = item.querySelector(".cover-headline");
      const dash = item.querySelector(".cover-dash");
      const cols = item.querySelectorAll(".eq-col");
      const op = item.querySelector(".eq-op");
      if (headline) tl.fromTo(headline, {{ scale: 1.10, rotation: -3.5 }}, {{ scale: 1.0, rotation: -1.5, duration: 0.42, ease: "back.out(2.0)" }}, 0.04);
      if (dash) tl.fromTo(dash, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.45, ease: "power3.out" }}, 0.20);
      if (cols[0]) {{
        tl.to(cols[0], {{ y: -12, scale: 1.14, duration: 0.50, ease: "back.out(1.7)" }}, 0.95);
        tl.to(cols[0], {{ y: 4, scale: 0.93, opacity: 0.60, duration: 0.45, ease: "power2.inOut" }}, 2.35);
      }}
      if (op) {{
        tl.fromTo(op, {{ scale: 0.55, rotation: -18 }}, {{ scale: 1.24, rotation: 0, duration: 0.35, ease: "back.out(2.2)" }}, 2.05);
        tl.to(op, {{ scale: 1.0, duration: 0.25, ease: "power2.out" }}, 2.40);
      }}
      if (cols[1]) {{
        tl.to(cols[1], {{ y: -12, scale: 1.15, duration: 0.55, ease: "back.out(1.8)" }}, 2.55);
      }}
    }} else if (!(b.isFirst && delay === 0)) {{
      if (item.classList.contains("tape-banner")) {{
        tl.from(item, {{ scale: 1.26, y: 20, opacity: 0, duration: 0.42, ease: "back.out(1.9)" }}, at);
      }} else if (item.classList.contains("compare-row")) {{
        tl.from(item, {{ x: -56, opacity: 0, duration: 0.44, ease: "power4.out" }}, at);
      }} else if (item.classList.contains("stack-row")) {{
        tl.from(item, {{ x: 64, opacity: 0, duration: 0.45, ease: "power4.out" }}, at);
      }} else if (item.classList.contains("circle-badge")) {{
        tl.from(item, {{ scale: 0.55, y: 24, opacity: 0, duration: 0.45, ease: "back.out(1.8)" }}, at);
        tl.to(item, {{ y: "+=7", duration: 2.1, yoyo: true, repeat: -1, ease: "sine.inOut" }}, at + 0.5);
      }} else {{
        tl.from(item, {{ y: 30, scale: 0.94, opacity: 0, duration: 0.46, ease: "power4.out" }}, at);
      }}
    }}

    const strike = item.querySelector(".strike-line");
    if (strike) {{
      tl.from(strike, {{ scaleX: 0, duration: 0.34, ease: "power3.out" }}, at + 0.38);
    }}

    const arcs = item.querySelectorAll(".loop-arc");
    const tagsRight = item.querySelectorAll(".lt-top-right, .lt-bot-right");
    const tagsLeft = item.querySelectorAll(".lt-top-left, .lt-bot-left");
    arcs.forEach((arc, aIdx) => {{
      const len = typeof arc.getTotalLength === "function" ? arc.getTotalLength() + 20 : 480;
      const arcAt = aIdx === 0 ? at + 0.15 : at + 1.45;
      tl.set(arc, {{ strokeDasharray: len, strokeDashoffset: len }}, 0);
      tl.to(arc, {{ strokeDashoffset: 0, duration: 0.65, ease: "power2.out" }}, arcAt);
    }});
    if (tagsRight.length) tl.from(tagsRight, {{ scale: 0.7, opacity: 0, duration: 0.32, stagger: 0.25, ease: "back.out(1.7)" }}, at + 0.2);
    if (tagsLeft.length) tl.from(tagsLeft, {{ scale: 0.7, opacity: 0, duration: 0.32, stagger: 0.25, ease: "back.out(1.7)" }}, at + 1.5);
  }});

  // Asymmetric fast exit (power2.in) before next beat
  if (idx < BEATS.length - 1) {{
    tl.to(el, {{ y: -38, scale: 0.95, autoAlpha: 0, duration: 0.28, ease: "power2.in" }}, Math.max(b.start + 0.3, b.end - 0.18));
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

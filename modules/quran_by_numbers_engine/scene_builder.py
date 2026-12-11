"""Deterministic 1080x1920 Quran-by-Numbers style scene compiler.

The style: a nocturnal navy starfield with a gold crescent, an Arabic verse
revealed word by word above a centred Indonesian translation, one symbolic
vector object per beat (vessel / bars / witness rows / tree / cloud / orbs),
then a sunrise-to-gold arc and an octagonal brand outro.
"""

from __future__ import annotations

import html
import json
import math
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

SceneKind = Literal["vessel", "bars", "witnesses", "tree", "cloud", "orbs"]
BoxColor = Literal["gold", "blue"]


class WitnessRow(BaseModel):
    badge: int
    ar_before: str
    problem: str
    solution: str
    mapping_id: str
    mapping_ar: str = ""
    mapping_target: str = ""
    problem_at: float
    solution_at: float
    mapping_at: float


class QuranNumbersBeat(BaseModel):
    beat_num: int = Field(..., ge=1)
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    scene: SceneKind
    section_id: str
    section_ar: str = ""
    verse_ar: str = ""
    verse_size: int = 66
    translation: str = ""
    source: str = ""
    note: str = ""
    highlight: str = ""
    highlight_at: float = 0.0
    rows: list[WitnessRow] = Field(default_factory=list)
    conclusion_ar: str = ""
    conclusion_id: str = ""
    conclusion_at: float = 0.0
    cta_ar: str = ""
    cta_id: str = ""
    cta_at: float = 0.0


class QuranNumbersProject(BaseModel):
    slug: str
    title: str
    brand: str = "QURAN DALAM ANGKA"
    brand_ar: str = "القرآن بالأرقام"
    duration_sec: float = 39.8
    fps: int = 30
    beats: list[QuranNumbersBeat]


# ---------------------------------------------------------------------------
# small html helpers
# ---------------------------------------------------------------------------


def _box_svg(color: BoxColor, elem_id: str = "") -> str:
    cls = "box-rect blue" if color == "blue" else "box-rect"
    ident = f' id="{elem_id}"' if elem_id else ""
    return (
        '<svg class="box-svg" viewBox="0 0 200 110" preserveAspectRatio="none">'
        f'<rect class="{cls}"{ident} x="3" y="3" width="194" height="104" rx="14" ry="14" '
        'pathLength="100" vector-effect="non-scaling-stroke" stroke-linejoin="round"/>'
        "</svg>"
    )


def _verse_with_box(verse: str, highlight: str, box_id: str) -> str:
    """Tokenise an Arabic verse and wrap one word/phrase in a gold box."""
    tokens = verse.split()
    if not highlight:
        return " ".join(f'<span class="ar-word">{html.escape(t)}</span>' for t in tokens)
    hl = highlight.split()
    start = -1
    for i in range(len(tokens) - len(hl) + 1):
        if tokens[i : i + len(hl)] == hl:
            start = i
            break
    if start < 0:
        return " ".join(f'<span class="ar-word">{html.escape(t)}</span>' for t in tokens)
    out: list[str] = []
    for i, t in enumerate(tokens):
        if i == start:
            inner = " ".join(html.escape(x) for x in tokens[start : start + len(hl)])
            out.append(
                f'<span class="ar-box" id="{box_id}">'
                f'<span class="ar-word-text">{inner}</span>{_box_svg("gold")}</span>'
            )
        elif start < i < start + len(hl):
            continue
        else:
            out.append(f'<span class="ar-word">{html.escape(t)}</span>')
    return " ".join(out)


def _witness_row_html(row: WitnessRow) -> str:
    return f"""
      <div class="wit-row" id="wit-{row.badge}">
        <div class="wit-badge">{row.badge}</div>
        <div class="wit-ar" dir="rtl" lang="ar">
          <span class="ar-word">{html.escape(row.ar_before)}</span>
          <span class="ar-box" id="box-w{row.badge}a"><span class="ar-word-text">{html.escape(row.problem)}</span>{_box_svg("gold")}</span>
          <span class="ar-box"><span class="ar-word-text">{html.escape(row.solution)}</span>{_box_svg("blue")}</span>
        </div>
      </div>"""


def _witness_icons_html() -> str:
    house = (
        '<path d="M-52 -6 L0 -54 L52 -6"/>'
        '<path d="M-38 -18 L-38 44 L38 44 L38 -18"/>'
        '<path d="M0 -14 C-16 -14 -20 -4 -20 10 C-20 24 0 34 0 34 C0 34 20 24 20 10 C20 -4 16 -14 0 -14 Z"/>'
    )
    star = (
        '<polygon points="0,-56 13,-14 56,0 13,14 0,56 -13,14 -56,0 -13,-14"/>'
        '<polygon points="0,-30 8,-8 30,0 8,8 0,30 -8,8 -30,0 -8,-8" transform="rotate(45)"/>'
        '<circle cx="0" cy="0" r="5"/>'
    )
    wheat = (
        '<line x1="0" y1="50" x2="0" y2="-48"/>'
        '<path d="M0 -48 Q-19 -33, 0 -18 Q19 -33, 0 -48 Z"/>'
        '<path d="M0 -16 Q-30 -27, -26 -4 Q-11 3, 0 -10"/>'
        '<path d="M0 -16 Q30 -27, 26 -4 Q11 3, 0 -10"/>'
        '<path d="M0 8 Q-32 -3, -28 20 Q-13 27, 0 14"/>'
        '<path d="M0 8 Q32 -3, 28 20 Q13 27, 0 14"/>'
        '<path d="M0 30 Q-26 22, -22 41 Q-9 46, 0 36"/>'
        '<path d="M0 30 Q26 22, 22 41 Q9 46, 0 36"/>'
    )
    cells = [("1", 300, house), ("2", 540, star), ("3", 780, wheat)]
    return "\n".join(
        f"""
      <g id="wit-icon-{n}" transform="translate({x}, 1276)">
        <circle class="icon-aura" cx="0" cy="0" r="92" fill="url(#orbGlow)" opacity="0"/>
        <g class="icon-anim" stroke="#5B6C8E" stroke-width="2.6" fill="none"
           stroke-linecap="round" stroke-linejoin="round">{art}</g>
      </g>"""
        for n, x, art in cells
    )


# ---------------------------------------------------------------------------
# per-scene object art
# ---------------------------------------------------------------------------


def _vessel_svg() -> str:
    body = (
        "M487 1104 L593 1104 L593 1150 C593 1180 666 1192 672 1262 "
        "C678 1330 640 1384 540 1384 C440 1384 402 1330 408 1262 "
        "C414 1192 487 1180 487 1150 Z"
    )
    return f"""
      <svg class="object-svg" viewBox="0 0 1080 1920">
        <defs>
          <radialGradient id="jarHalo" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stop-color="#FFF2D4" stop-opacity="0.34"/>
            <stop offset="38%" stop-color="#E9CE93" stop-opacity="0.13"/>
            <stop offset="100%" stop-color="#C9AC70" stop-opacity="0"/>
          </radialGradient>
          <linearGradient id="jarLiquid" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="#FBE6B4" stop-opacity="0.92"/>
            <stop offset="34%" stop-color="#EDD096" stop-opacity="0.80"/>
            <stop offset="100%" stop-color="#B98A3C" stop-opacity="0.62"/>
          </linearGradient>
          <linearGradient id="jarGlass" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0%" stop-color="#FFF2D4" stop-opacity="0.10"/>
            <stop offset="40%" stop-color="#0B1226" stop-opacity="0.05"/>
            <stop offset="100%" stop-color="#FFF2D4" stop-opacity="0.06"/>
          </linearGradient>
          <clipPath id="jarClip"><path d="{body}"/></clipPath>
        </defs>
        <circle id="jar-halo" cx="540" cy="1250" r="340" fill="url(#jarHalo)" opacity="0"/>
        <ellipse id="jar-mist" cx="540" cy="1384" rx="185" ry="17" fill="#E9CE93" opacity="0"/>
        <g id="jar-droplets"></g>
        <g id="jar-group">
          <path d="{body}" fill="url(#jarGlass)"/>
          <g clip-path="url(#jarClip)">
            <g id="liquid-inner" transform="translate(0, 210)">
              <rect x="380" y="1234" width="320" height="220" fill="url(#jarLiquid)"/>
              <path id="liquid-wave" d="M380 1234 Q460 1222 540 1234 T700 1234 L700 1262 L380 1262 Z"
                    fill="#FBE6B4" opacity="0.88"/>
            </g>
          </g>
          <path id="jar-outline" d="M487 1104 L593 1104 M487 1150 C487 1180 414 1192 408 1262 C402 1330 440 1384 540 1384 C640 1384 678 1330 672 1262 C666 1192 593 1180 593 1150"
                fill="none" stroke="#E9CE93" stroke-width="3.4" stroke-opacity="0.96"
                stroke-linecap="round" stroke-linejoin="round"/>
          <path d="M480 1104 L600 1104" fill="none" stroke="#E9CE93" stroke-width="3.4"
                stroke-opacity="0.96" stroke-linecap="round"/>
          <rect x="482" y="1084" width="116" height="16" rx="7" fill="#C9AC70"/>
          <rect x="496" y="1078" width="88" height="7" rx="3.5" fill="#E9CE93" opacity="0.75"/>
          <path d="M438 1246 C424 1300, 438 1352, 486 1378" fill="none" stroke="#FFFFFF"
                stroke-width="4" stroke-opacity="0.17" stroke-linecap="round"/>
          <path d="M646 1252 C654 1298, 644 1344, 610 1366" fill="none" stroke="#FFF2D4"
                stroke-width="2.4" stroke-opacity="0.10" stroke-linecap="round"/>
        </g>
      </svg>"""

def _bars_svg() -> str:
    return """
      <svg class="object-svg" viewBox="0 0 1080 1920">
        <defs>
          <radialGradient id="pastGlow" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stop-color="#8FA3C6" stop-opacity="0.55"/>
            <stop offset="100%" stop-color="#8FA3C6" stop-opacity="0"/>
          </radialGradient>
        </defs>
        <line id="bar-track" x1="808" y1="1180" x2="296" y2="1180" stroke="#6C7891"
              stroke-width="2" stroke-dasharray="9 13" stroke-linecap="round" opacity="0"/>
        <g id="bar-past" opacity="0">
          <circle cx="808" cy="1180" r="26" fill="url(#pastGlow)" opacity="0.7"/>
          <circle cx="808" cy="1180" r="9" fill="#7C8DAE"/>
        </g>
        <g id="bar-orb" opacity="0">
          <circle cx="0" cy="0" r="58" fill="url(#orbGlow)"/>
          <circle cx="0" cy="0" r="16" fill="#FFF6E0"/>
        </g>
        <text x="270" y="1278" text-anchor="middle" fill="#E9CE93" font-family="Amiri, serif"
              font-size="38" font-weight="700" dir="rtl">الْآخِرَةُ</text>
        <text x="270" y="1316" text-anchor="middle" fill="#D9CFB4" font-family="Poppins, sans-serif"
              font-size="20" font-weight="500">yang menanti</text>
        <text x="808" y="1278" text-anchor="middle" fill="#8E9BB0" font-family="Amiri, serif"
              font-size="33" font-weight="700" dir="rtl">الْأُولَىٰ</text>
        <text x="808" y="1316" text-anchor="middle" fill="#8A94A8" font-family="Poppins, sans-serif"
              font-size="19" font-weight="500">yang lalu</text>
      </svg>"""

def _gen_tree() -> list[tuple[str, float, int]]:
    """Recursive bare-branch silhouette, trunk up. Returns (path, width, depth)."""
    segs: list[tuple[str, float, int]] = [("M540 1478 L540 1232", 16.0, 0)]

    def grow(x: float, y: float, angle: float, length: float, width: float, depth: int) -> None:
        x2 = x + math.sin(angle) * length
        y2 = y - math.cos(angle) * length
        bend = (0.16 if (depth * 7 + int(length)) % 3 else -0.16) * length
        cx = x + math.sin(angle) * length * 0.5 - math.cos(angle) * bend * 0.5
        cy = y - math.cos(angle) * length * 0.5 - math.sin(angle) * bend * 0.5
        segs.append((f"M{x:.1f} {y:.1f} Q{cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}", round(width, 2), depth))
        if depth >= 6:
            return
        for k in (-1, 1):
            grow(x2, y2, angle + k * (0.46 + 0.035 * depth), length * 0.76, width * 0.65, depth + 1)
        if depth >= 2 and depth % 2 == 0:
            grow(x2, y2, angle + (0.10 if depth % 4 else -0.10), length * 0.58, width * 0.5, depth + 1)

    for k in (-1, 1):
        grow(540.0, 1244.0, k * 0.46, 92.0, 10.4, 1)
    return segs


TREE_SEGS = _gen_tree()


def _tree_svg() -> str:
    branches = "\n".join(
        f'        <path class="tree-branch" d="{d}" fill="none" stroke="#070A12" '
        f'stroke-width="{w}" stroke-linecap="round"/>'
        for d, w, _ in TREE_SEGS
    )
    return f"""
      <svg class="object-svg" viewBox="0 0 1080 1920">
        <g id="tree">
          <g id="tree-limbs">
{branches}
          </g>
        </g>
      </svg>"""


def _cloud_svg() -> str:
    return """
      <svg class="object-svg" viewBox="0 0 1080 1920">
        <defs>
          <radialGradient id="cloudShade" cx="46%" cy="24%" r="82%">
            <stop offset="0%" stop-color="#3A435C"/>
            <stop offset="58%" stop-color="#2B3348"/>
            <stop offset="100%" stop-color="#20273A"/>
          </radialGradient>
        </defs>
        <g id="clouds" transform="translate(356, 1126) scale(0.74)">
          <g id="cloud-a">
            <path d="M-214 26 C-220 -20 -184 -54 -134 -50 C-126 -104 -66 -130 -16 -110
                     C16 -148 92 -148 126 -112 C176 -118 214 -84 214 -42
                     C238 -30 250 -4 250 18 C250 40 236 54 214 54
                     L-186 54 C-206 54 -216 44 -214 26 Z" fill="url(#cloudShade)"/>
          </g>
          <g id="cloud-b" opacity="0.0">
            <path d="M-120 30 C-122 -2 -92 -24 -58 -18 C-50 -54 -2 -68 26 -46
                     C52 -74 104 -68 122 -34 C160 -32 182 0 174 26
                     C166 52 132 60 106 58 L-86 58 C-112 56 -120 44 -120 30 Z" fill="#333B52"/>
          </g>
        </g>
        <g id="rain-streaks"></g>
        <g id="wildflowers"></g>
      </svg>"""

def _orbs_svg() -> str:
    return """
      <svg class="object-svg" viewBox="0 0 1080 1920">
        <g id="sun-orbs" transform="translate(540, 1272)"></g>
        <g id="heart">
          <path d="M540 826 C533 817, 514 820, 514 836 C514 852 530 863 540 871
                   C550 863 566 852 566 836 C566 820 547 817 540 826 Z"
                fill="#E9CE93" opacity="0.96"/>
          <path d="M540 833 C535 827, 522 829, 522 839 C522 850 533 857 540 863
                   C547 857 558 850 558 839 C558 829 545 827 540 833 Z"
                fill="#FFF2D4" opacity="0.5"/>
        </g>
      </svg>"""

def _beat_text_html(beat: QuranNumbersBeat) -> str:
    if beat.scene == "witnesses":
        rows = "".join(_witness_row_html(r) for r in beat.rows)
        mapping = "".join(
            f'<div class="map-line" id="map-{r.badge}">'
            f'<span class="map-id">{html.escape(r.mapping_id)}</span>'
            '<span class="map-arrow">→</span>'
            f'<span class="map-target">{html.escape(r.mapping_target)}</span>'
            "</div>"
            for r in beat.rows
        )
        return f"""
        <div class="wit-rows">{rows}</div>
        <div class="wit-source">{html.escape(beat.source)}</div>
        <div class="wit-mapping">{mapping}</div>
        <div id="eq">
          <div class="eq-side" id="eq-left">
            <div class="eq-num blue">3</div>
            <div class="eq-cap">Dia menemukanmu</div>
            <div class="eq-ar" dir="rtl" lang="ar">وجدك</div>
          </div>
          <div class="eq-arrow" id="eq-arrow">→</div>
          <div class="eq-side" id="eq-right">
            <div class="eq-num">3</div>
            <div class="eq-cap">Dia memberimu</div>
            <div class="eq-ar" dir="rtl" lang="ar">أعطاك</div>
          </div>
        </div>
        <div id="conclusion">
          <div class="conc-ar" dir="rtl" lang="ar">{html.escape(beat.conclusion_ar)}</div>
          <div class="conc-id">{html.escape(beat.conclusion_id)}</div>
        </div>"""

    verse = _verse_with_box(beat.verse_ar, beat.highlight, f"box-b{beat.beat_num}")
    note = f'<div class="note" id="note-b{beat.beat_num}">{html.escape(beat.note)}</div>' if beat.note else ""
    trans = f'<div class="trans" id="trans-b{beat.beat_num}">{html.escape(beat.translation)}</div>' if beat.translation else ""
    source = f'<div class="source" id="source-b{beat.beat_num}">{html.escape(beat.source)}</div>' if beat.source else ""
    extra = ""
    if beat.scene == "orbs":
        extra = f"""
        <div id="cta" class="cta">
          <div class="cta-ar" dir="rtl" lang="ar">{html.escape(beat.cta_ar)}</div>
          <div class="cta-id">{html.escape(beat.cta_id)}</div>
        </div>
        <div id="count-16" class="count">×16</div>
        <div id="count-64" class="count">×64</div>"""
    return f"""
        <div class="verse-block" id="text-b{beat.beat_num}">
          <div class="ar-hero" dir="rtl" lang="ar" style="font-size:{beat.verse_size}px">{verse}</div>
          {trans}
          {source}
          {note}
        </div>{extra}"""


def _beat_html(beat: QuranNumbersBeat) -> str:
    objects = {
        "vessel": _vessel_svg,
        "bars": _bars_svg,
        "tree": _tree_svg,
        "cloud": _cloud_svg,
        "orbs": _orbs_svg,
        "witnesses": lambda: ('<svg class="object-svg" viewBox="0 0 1080 1920">' + _witness_icons_html() + "</svg>"),
    }
    obj = objects[beat.scene]()
    return f"""
    <section id="beat-{beat.beat_num}" class="beat beat-{beat.scene}">
      {obj}
      {_beat_text_html(beat)}
    </section>"""


CSS = """@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Poppins:wght@400;500;600;700&display=swap');
:root{
  --gold:#C9AC70; --gold-bright:#E9CE93; --gold-pale:#FFF2D4;
  --ink:#F4F1E8; --ink-soft:#D9DEE8; --muted:#8E97A8;
  --night-0:#050A17; --night-1:#0B1226; --night-2:#1B2338;
  --blue:#5B6C8E; --surface:rgba(8,12,24,.58);
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:#050A17;
  font-family:'Poppins',sans-serif;-webkit-font-smoothing:antialiased}
#stage{position:relative;width:1080px;height:1920px;overflow:hidden;background:#050A17;color:var(--ink)}
#world{position:absolute;inset:0;width:1080px;height:1920px;z-index:1}
#god-rays{filter:blur(5px)}
#world text{user-select:none}
.header{position:absolute;top:176px;left:0;width:100%;display:flex;flex-direction:column;
  align-items:center;z-index:40}
.brand{display:flex;align-items:center;gap:18px;height:84px;padding:0 32px 0 18px;
  border:1.3px solid rgba(201,172,112,.55);border-radius:999px;background:var(--surface);
  box-shadow:0 10px 34px rgba(0,0,0,.28)}
.brand-seal{width:52px;height:52px;flex:0 0 52px}
.brand-copy{display:flex;flex-direction:column;line-height:1.05;text-align:center}
.brand-id{font-size:24px;font-weight:700;letter-spacing:.045em;color:#F6F0DF;white-space:nowrap}
.brand-ar{font-family:'Amiri',serif;font-size:22px;font-weight:700;color:var(--gold-bright);margin-top:4px}
.sub-wrap{position:relative;width:100%;height:48px;margin-top:14px}
.sub{position:absolute;left:0;top:0;width:100%;text-align:center;font-size:21px;font-weight:600;
  letter-spacing:.20em;color:var(--gold-bright);opacity:0;text-transform:uppercase}
.sub .ar{font-family:'Amiri',serif;font-size:24px;letter-spacing:0;text-transform:none;
  color:var(--gold);margin-left:12px;display:inline-block}
.sub .dot{opacity:.55;margin:0 9px}
.beat{position:absolute;inset:0;z-index:20;opacity:0;visibility:hidden}
.object-svg{position:absolute;inset:0;width:1080px;height:1920px;overflow:visible;pointer-events:none}
.verse-block{position:absolute;top:466px;left:70px;width:940px;text-align:center;z-index:24}
.ar-hero{font-family:'Amiri',serif;font-weight:700;line-height:1.72;color:var(--gold);
  direction:rtl;text-align:center;text-shadow:0 3px 16px rgba(5,10,23,.72);white-space:nowrap}
.ar-word{display:inline-block;margin:0 4px}
.ar-box{position:relative;display:inline-block;margin:0 4px;padding:1px 10px;vertical-align:middle}
.ar-box .ar-word-text{position:relative;z-index:2;display:inline-block;color:var(--gold)}
.box-svg{position:absolute;top:-8px;left:-6px;width:calc(100% + 12px);height:calc(100% + 16px);
  overflow:visible;z-index:1;pointer-events:none}
.box-rect{fill:rgba(233,206,147,.10);fill-opacity:0;stroke:var(--gold-bright);
  stroke-width:2.5;stroke-dasharray:100;stroke-dashoffset:100}
.box-rect.blue{stroke:var(--blue);stroke-opacity:.66;stroke-dashoffset:0;fill:rgba(91,108,142,.10);fill-opacity:.55}
.trans{margin-top:24px;font-size:24px;line-height:1.5;color:var(--ink-soft);
  text-wrap:balance;text-shadow:0 3px 18px rgba(5,10,23,.8)}
.source{margin-top:10px;font-size:16px;color:var(--muted);letter-spacing:.01em}
.note{margin-top:18px;font-size:19px;line-height:1.5;color:#A9B2C2;font-style:italic}
.wit-rows{position:absolute;top:356px;left:0;width:1080px;display:flex;flex-direction:column;
  align-items:center;z-index:24}
.wit-row{display:flex;align-items:center;justify-content:center;gap:18px;height:84px;opacity:0}
.wit-badge{flex:0 0 54px;width:54px;height:54px;border-radius:50%;
  border:1.8px solid var(--gold-bright);background:rgba(12,18,34,.82);
  color:var(--gold-bright);font-size:23px;font-weight:700;
  display:flex;align-items:center;justify-content:center}
.wit-ar{flex:0 0 auto;font-family:'Amiri',serif;font-size:46px;font-weight:700;line-height:1.42;
  color:var(--ink);direction:rtl;text-align:right;white-space:nowrap;
  text-shadow:0 2px 9px rgba(5,10,23,.72)}
.wit-ar .ar-box .ar-word-text{color:var(--ink)}
.wit-source{position:absolute;top:646px;left:70px;width:940px;text-align:center;
  font-size:16px;color:var(--muted);z-index:24}
.wit-mapping{position:absolute;top:682px;left:70px;width:940px;text-align:center;z-index:24}
.map-line{display:flex;align-items:center;justify-content:center;gap:16px;margin-bottom:5px;opacity:0}
.map-id{font-size:21px;font-weight:500;color:var(--ink-soft)}
.map-arrow{font-size:18px;color:var(--gold);opacity:.75}
.map-target{font-size:21px;font-weight:600;color:var(--gold-bright)}
#eq{position:absolute;top:826px;left:70px;width:940px;display:flex;align-items:flex-start;
  justify-content:center;gap:150px;z-index:24}
.eq-side{display:flex;flex-direction:column;align-items:center;gap:5px;opacity:0}
.eq-num{font-size:88px;font-weight:600;line-height:.98;color:var(--gold-bright);
  font-variant-numeric:tabular-nums;text-shadow:0 0 32px rgba(233,206,147,.35)}
.eq-num.blue{color:#8195BC;text-shadow:0 0 26px rgba(91,108,142,.45)}
.eq-cap{font-size:18px;color:var(--ink-soft);font-weight:500}
.eq-ar{font-family:'Amiri',serif;font-size:25px;color:var(--gold-bright);margin-top:1px}
.eq-arrow{font-size:58px;font-weight:500;color:var(--gold-bright);line-height:1.1;margin-top:22px;opacity:0}
#conclusion{position:absolute;top:1034px;left:70px;width:940px;text-align:center;opacity:0;z-index:24}
.conc-ar{font-family:'Amiri',serif;font-size:34px;font-weight:700;color:var(--ink);
  direction:rtl;line-height:1.5;text-shadow:0 4px 22px rgba(5,10,23,.8)}
.conc-id{font-size:20px;color:var(--muted);margin-top:4px}
#beat-3 .object-svg{opacity:1}
#count-16,#count-64{position:absolute;left:0;width:100%;top:1396px;text-align:center;
  font-size:28px;font-weight:600;color:#EFD6A6;letter-spacing:.14em;z-index:26;opacity:0;
  text-shadow:0 2px 18px rgba(28,16,6,.9),0 0 30px rgba(28,16,6,.7)}
#cta{position:absolute;top:926px;left:70px;width:940px;text-align:center;z-index:25;opacity:0}
.cta-ar{font-family:'Amiri',serif;font-size:35px;font-weight:700;color:var(--ink);
  direction:rtl;line-height:1.5;text-shadow:0 4px 22px rgba(5,10,23,.8)}
.cta-id{font-size:22px;color:var(--muted);margin-top:5px}
#outro{position:absolute;inset:0;z-index:50;opacity:0;visibility:hidden}
#outro-veil{position:absolute;inset:0;background:linear-gradient(180deg,
  rgba(4,7,16,.97) 0%,rgba(4,7,16,.95) 58%,rgba(4,7,16,.88) 100%)}
.outro-lock{position:absolute;top:820px;left:0;width:100%;display:flex;flex-direction:column;
  align-items:center;text-align:center;z-index:2}
.outro-badge{width:200px;height:200px}
.outro-title{margin-top:32px;font-size:30px;font-weight:700;letter-spacing:.20em;color:#F6F0DF}
.outro-ar{margin-top:10px;font-family:'Amiri',serif;font-size:30px;font-weight:700;color:var(--gold-bright)}
#vignette{position:absolute;inset:0;z-index:59;pointer-events:none;
  background:radial-gradient(ellipse at 50% 46%,transparent 46%,rgba(0,0,0,.32) 100%)}
"""


WORLD_SVG = """
    <svg id="world" viewBox="0 0 1080 1920" preserveAspectRatio="none">
      <defs>
        <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1">
          <stop id="sky0" offset="0%" stop-color="#050A17"/>
          <stop id="sky1" offset="40%" stop-color="#0B1226"/>
          <stop id="sky2" offset="58%" stop-color="#151C2F"/>
          <stop id="sky3" offset="68%" stop-color="#121828"/>
          <stop id="sky4" offset="74%" stop-color="#161C2C"/>
          <stop id="sky5" offset="100%" stop-color="#101626"/>
        </linearGradient>
        <radialGradient id="moonHalo" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#FFF2D4" stop-opacity="0.30"/>
          <stop offset="38%" stop-color="#E9CE93" stop-opacity="0.12"/>
          <stop offset="100%" stop-color="#C9AC70" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="sunHalo" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#FFF2D4" stop-opacity="0.58"/>
          <stop offset="34%" stop-color="#F2C27A" stop-opacity="0.24"/>
          <stop offset="70%" stop-color="#E8A268" stop-opacity="0.08"/>
          <stop offset="100%" stop-color="#E8A268" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="sunDisc" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#FFFBEC"/>
          <stop offset="62%" stop-color="#FDEEC8"/>
          <stop offset="100%" stop-color="#F8DCA8"/>
        </radialGradient>
        <radialGradient id="orbGlow" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#FFF2D4" stop-opacity="0.86"/>
          <stop offset="36%" stop-color="#E9CE93" stop-opacity="0.32"/>
          <stop offset="100%" stop-color="#C9AC70" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="rayGrad" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="1320">
          <stop offset="0%" stop-color="#FFF6DE" stop-opacity="0.42"/>
          <stop offset="26%" stop-color="#FFF2D4" stop-opacity="0.26"/>
          <stop offset="62%" stop-color="#F6D49A" stop-opacity="0.11"/>
          <stop offset="100%" stop-color="#F2B87E" stop-opacity="0"/>
        </radialGradient>
        <mask id="moonMask">
          <rect x="-80" y="-80" width="160" height="160" fill="#fff"/>
          <circle cx="24" cy="-18" r="54" fill="#000"/>
        </mask>
        <filter id="grainFilter">
          <feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="3" seed="7"/>
          <feColorMatrix type="saturate" values="0"/>
        </filter>
      </defs>
      <rect width="1080" height="1920" fill="url(#skyGrad)"/>
      <g id="starfield"></g>
      <g id="moon-holder" transform="translate(934,252)">
        <circle r="180" fill="url(#moonHalo)"/>
        <g id="moon-float">
          <circle r="58" fill="#FFF2D4" mask="url(#moonMask)"/>
        </g>
      </g>
      <g id="dawn-system" opacity="0">
        <g id="sun-mover" transform="translate(540,1520)">
          <circle r="360" fill="url(#sunHalo)"/>
          <g id="god-rays"></g>
          <circle id="sun-disc" r="92" fill="url(#sunDisc)"/>
        </g>
      </g>
      <path id="mtn-far" d="M-40 1470 C60 1430 140 1410 230 1445 C310 1476 370 1430 450 1425 C540 1420 600 1460 680 1465 C760 1470 820 1425 910 1415 C1000 1405 1060 1440 1120 1450 L1120 1920 L-40 1920 Z" fill="#0B1020"/>
      <path id="mtn-mid" d="M-40 1518 C60 1478 170 1462 270 1492 C370 1522 450 1476 540 1482 C640 1488 720 1530 820 1532 C920 1534 1000 1486 1120 1510 L1120 1920 L-40 1920 Z" fill="#080C16"/>
      <path id="mtn-near" d="M-40 1572 C80 1528 190 1508 300 1540 C410 1572 500 1520 600 1528 C700 1536 790 1584 890 1582 C990 1580 1060 1532 1120 1550 L1120 1920 L-40 1920 Z" fill="#05070F"/>
      <path id="mtn-rim" d="M-40 1572 C80 1528 190 1508 300 1540 C410 1572 500 1520 600 1528 C700 1536 790 1584 890 1582 C990 1580 1060 1532 1120 1550" fill="none" stroke="#E9CE93" stroke-width="1.6" stroke-opacity="0.05"/>
      <rect id="grain" width="1080" height="1920" filter="url(#grainFilter)" opacity="0.045"/>
    </svg>"""


def _outro_svg() -> str:
    return """
    <svg class="outro-badge" viewBox="-110 -110 220 220">
      <rect class="badge-sq" x="-74" y="-74" width="148" height="148" rx="6"
            fill="rgba(7,10,18,.72)" stroke="#E9CE93" stroke-width="2.2" pathLength="100"/>
      <rect class="badge-sq" x="-74" y="-74" width="148" height="148" rx="6"
            fill="none" stroke="#E9CE93" stroke-width="2.2" transform="rotate(45)" pathLength="100"/>
      <text x="0" y="19" text-anchor="middle" fill="#FFF2D4" font-family="Amiri,serif"
            font-size="62" font-weight="700">ق</text>
    </svg>"""


INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=1080, initial-scale=1.0"/>
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"/>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Poppins:wght@400;500;600;700&display=swap"/>
<link rel="stylesheet" href="styles.css"/>
<script src="../../node_modules/gsap/dist/gsap.min.js"></script>
</head>
<body>
<main id="stage" data-fps="{fps}" data-duration="{duration}">
  {world}
  <header class="header" id="header">
    <div class="brand" id="brand">
      <svg class="brand-seal" viewBox="-40 -40 80 80" aria-hidden="true">
        <path d="M0 -34 L24 -24 L34 0 L24 24 L0 34 L-24 24 L-34 0 L-24 -24 Z" fill="none" stroke="#E9CE93" stroke-width="1.6"/>
        <text x="0" y="9" text-anchor="middle" fill="#FFF2D4" font-family="Amiri,serif" font-size="28" font-weight="700">ق</text>
      </svg>
      <div class="brand-copy">
        <div class="brand-id">{brand}</div>
        <div class="brand-ar" dir="rtl" lang="ar">{brand_ar}</div>
      </div>
    </div>
    <div class="sub-wrap">{subs}</div>
  </header>
  <div id="beats">{beats}</div>
  <div id="outro">
    <div id="outro-veil"></div>
    <div class="outro-lock">
      <div id="outro-emblem">{badge}</div>
      <div class="outro-title">{brand}</div>
      <div class="outro-ar" dir="rtl" lang="ar">{brand_ar}</div>
    </div>
  </div>
  <div id="vignette"></div>
  <script src="timeline.js"></script>
</body>
</html>
"""


# ---------------------------------------------------------------------------
# choreography data + JS
# ---------------------------------------------------------------------------


def _schedule(project: QuranNumbersProject) -> dict:
    """Single source of truth for the JS timeline and the audio cues."""
    data: dict = {"duration": project.duration_sec, "fps": project.fps, "beats": []}
    for b in project.beats:
        s, e = b.start_sec, b.end_sec
        d: dict = {
            "n": b.beat_num,
            "start": round(s, 3),
            "end": round(e, 3),
            "scene": b.scene,
            "box": round(b.highlight_at, 3),
        }
        if b.scene == "vessel":
            d.update(fill_from=round(s + 0.55, 3), fill_to=round(b.highlight_at + 0.55, 3),
                     halo=round(b.highlight_at, 3))
        elif b.scene == "bars":
            d.update(baseline=round(s + 0.15, 3), past=round(s + 0.85, 3),
                     arrow=round(s + 1.35, 3), future_from=round(s + 1.5, 3),
                     future_to=round(b.highlight_at + 1.25, 3))
        elif b.scene == "witnesses":
            d["rows"] = [
                {
                    "badge": r.badge,
                    "at": round(r.problem_at, 3),
                    "sol": round(r.solution_at, 3),
                    "map": round(r.mapping_at, 3),
                }
                for r in b.rows
            ]
            d["eq_left"] = round(b.rows[0].solution_at if b.rows else s + 2.2, 3)
            d["eq_arrow"] = round(b.rows[1].problem_at if len(b.rows) > 1 else s + 4.2, 3)
            d["eq_right"] = round(b.rows[-1].problem_at if b.rows else s + 6.2, 3)
            d["conclusion"] = round(b.conclusion_at, 3)
        elif b.scene == "tree":
            d.update(sun_from=round(max(s - 0.15, 0), 3), sun_to=round(s + 1.9, 3),
                     tree=round(s + 1.1, 3), bloom=round(s + 2.75, 3))
        elif b.scene == "cloud":
            d.update(cloud=round(s + 0.08, 3), rain=round(s + 0.9, 3),
                     part=round(s + 2.95, 3), flower=round(s + 3.3, 3))
        elif b.scene == "orbs":
            d.update(heart=round(s + 0.55, 3), orbs=round(s + 0.95, 3),
                     count16=round(s + 1.75, 3), count64=round(s + 2.95, 3),
                     cta=round(b.cta_at, 3))
        data["beats"].append(d)
    return data


def _timeline_js(project: QuranNumbersProject) -> str:
    data = _schedule(project)
    head = "const TOTAL_DUR = %s;\nconst BEATS = %s;\n" % (
        json.dumps(round(project.duration_sec, 3)),
        json.dumps(data["beats"], ensure_ascii=False),
    )
    return head + TIMELINE_BODY


TIMELINE_BODY = r"""
const SVG_NS = "http://www.w3.org/2000/svg";
const $ = (s) => document.querySelector(s);
const $$ = (s) => Array.from(document.querySelectorAll(s));

function svgEl(tag, attrs) {
  const el = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs || {})) el.setAttribute(k, String(v));
  return el;
}
function det(i, salt) {
  const x = Math.sin((i + 1) * 12.9898 + salt * 78.233) * 43758.5453;
  return x - Math.floor(x);
}
const tl = gsap.timeline({ paused: true });

// ---------------------------------------------------------------------------
// Persistent world: starfield, rays, crescent
// ---------------------------------------------------------------------------
const starfield = document.getElementById("starfield");
for (let i = 0; i < 90; i++) {
  const cx = 40 + det(i, 1) * 1000;
  const cy = 110 + det(i, 2) * 1230;
  const dm = Math.hypot(cx - 882, cy - 360);
  const x = dm < 120 ? (cx < 882 ? cx - 150 : cx + 150) : cx;
  const sparkle = i % 7 === 0;
  let node;
  if (sparkle) {
    const r = 4 + det(i, 3) * 2.6;
    const ir = r * 0.26;
    node = svgEl("polygon", {
      points: `${x},${cy - r} ${x + ir},${cy - ir} ${x + r},${cy} ${x + ir},${cy + ir} ${x},${cy + r} ${x - ir},${cy + ir} ${x - r},${cy} ${x - ir},${cy - ir}`,
      fill: i % 14 === 0 ? "#FFF2B2" : "#E6ECF5",
      opacity: (0.3 + det(i, 4) * 0.4).toFixed(2),
    });
  } else {
    node = svgEl("circle", {
      cx: x.toFixed(1), cy: cy.toFixed(1),
      r: (1.3 + det(i, 3) * 1.5).toFixed(2),
      fill: i % 6 === 0 ? "#F7DC88" : "#E6ECF5",
      opacity: (0.22 + det(i, 4) * 0.45).toFixed(2),
    });
  }
  starfield.appendChild(node);
  const baseOp = Number(node.getAttribute("opacity"));
  const period = 1.5 + (i % 6) * 0.34;
  const cycles = Math.max(2, Math.floor(TOTAL_DUR / period));
  tl.fromTo(node, { opacity: baseOp * 0.45 },
    { opacity: Math.min(0.95, baseOp * 1.4), duration: period, repeat: cycles - 1,
      yoyo: true, ease: "sine.inOut" }, (i % 9) * 0.19);
}

const rays = document.getElementById("god-rays");
for (let i = 0; i < 13; i++) {
  const angle = -78 + i * 13;
  const spread = 2.6 + (i % 3) * 0.85;
  const len = 1420;
  const a1 = ((angle - spread) * Math.PI) / 180;
  const a2 = ((angle + spread) * Math.PI) / 180;
  const pt1 = `0,0 ${(Math.sin(a1) * len).toFixed(1)},${(-Math.cos(a1) * len).toFixed(1)} ${(Math.sin(a2) * len).toFixed(1)},${(-Math.cos(a2) * len).toFixed(1)}`;
  const wide = ((angle - spread * 2.6) * Math.PI) / 180;
  const wide2 = ((angle + spread * 2.6) * Math.PI) / 180;
  rays.appendChild(svgEl("polygon", {
    points: `0,0 ${(Math.sin(wide) * len).toFixed(1)},${(-Math.cos(wide) * len).toFixed(1)} ${(Math.sin(wide2) * len).toFixed(1)},${(-Math.cos(wide2) * len).toFixed(1)}`,
    fill: "url(#rayGrad)",
    opacity: 0.14,
  }));
  rays.appendChild(svgEl("polygon", {
    points: pt1,
    fill: "url(#rayGrad)",
    opacity: (0.30 + (i % 3) * 0.08).toFixed(2),
  }));
}
tl.fromTo("#moon-holder", { attr: { transform: "translate(934,244)" } },
  { attr: { transform: "translate(934,260)" }, duration: TOTAL_DUR, ease: "sine.inOut" }, 0);
tl.to("#starfield", { opacity: 0.25, duration: 2.0, ease: "power2.out" }, 11.0);
tl.to("#starfield", { opacity: 0, duration: 2.4, ease: "power2.in" }, 19.9);
tl.to("#moon-holder", { opacity: 0.62, duration: 1.6, ease: "power2.out" }, 11.0);
tl.to("#moon-holder", { opacity: 0, duration: 1.2, ease: "power2.in" }, 19.9);

// dawn
tl.to("#dawn-system", { opacity: 1, duration: 2.0, ease: "power2.out" }, 19.9);
tl.fromTo("#sun-mover", { attr: { transform: "translate(540,1520)" } },
  { attr: { transform: "translate(540,1360)" }, duration: 2.3, ease: "power2.out" }, 19.9);
tl.to("#god-rays", { opacity: 0.34, duration: 1.6, ease: "power2.out" }, 20.4);
tl.to("#god-rays", { rotation: 24, svgOrigin: "0 0", duration: TOTAL_DUR - 19.9, ease: "none" }, 19.9);

const SKY_DAWN = ["#0C1836", "#23305A", "#4A3A52", "#B0675A", "#EFB372", "#E8A268"];
const SKY_GOLD = ["#101A38", "#2A3A60", "#6E5468", "#D08A66", "#F7C58C", "#F0B078"];
["sky0", "sky1", "sky2", "sky3", "sky4", "sky5"].forEach((id, i) => {
  tl.to("#" + id, { attr: { "stop-color": SKY_DAWN[i] }, duration: 2.3, ease: "power2.inOut" }, 19.9);
  tl.to("#" + id, { attr: { "stop-color": SKY_GOLD[i] }, duration: 1.8, ease: "power2.inOut" }, 28.6);
});
tl.to("#mtn-far", { attr: { fill: "#2A2030" }, duration: 2.3, ease: "power2.inOut" }, 19.9);
tl.to("#mtn-mid", { attr: { fill: "#150F18" }, duration: 2.3, ease: "power2.inOut" }, 19.9);
tl.to("#mtn-rim", { attr: { "stroke-opacity": 0.42 }, duration: 2.3 }, 19.9);
tl.to("#mtn-rim", { attr: { "stroke-opacity": 0.62 }, duration: 1.6 }, 28.6);

// sun lifts and swells for the gratitude beat
tl.to("#sun-mover", { attr: { transform: "translate(540,1300)" }, duration: 1.4, ease: "power2.inOut" }, 24.3);
tl.to("#sun-mover", { attr: { transform: "translate(540,1272)" }, duration: 1.2, ease: "power2.inOut" }, 28.6);
tl.to("#sun-disc", { attr: { r: 104 }, duration: 1.2, ease: "power2.out" }, 28.6);

// ---------------------------------------------------------------------------
// helpers
// ---------------------------------------------------------------------------
function snapBox(boxId, at, dur = 0.38) {
  const wrap = document.getElementById(boxId);
  if (!wrap) return;
  const rect = wrap.querySelector(".box-rect");
  const txt = wrap.querySelector(".ar-word-text");
  if (!rect) return;
  tl.set(rect, { strokeDashoffset: 100, fillOpacity: 0 }, 0);
  tl.to(rect, { strokeDashoffset: 0, fillOpacity: 1, duration: dur, ease: "power2.inOut" }, at);
  tl.to(txt, { color: "#FFF2D4", textShadow: "0 0 18px rgba(247,220,136,0.55)",
    duration: dur * 0.7, ease: "power2.out" }, at + 0.06);
  tl.fromTo(wrap, { scale: 1 }, { scale: 1.035, duration: 0.16, yoyo: true, repeat: 1,
    ease: "power2.out" }, at + 0.04);
}
function prepDraw(selector, at) {
  $$(selector).forEach((p) => {
    const len = typeof p.getTotalLength === "function" ? p.getTotalLength() + 4 : 400;
    tl.set(p, { strokeDasharray: len, strokeDashoffset: len }, at);
  });
}
function fadeText(sel, at, y = 16) {
  tl.fromTo(sel, { y: y, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }, at);
}

// header
fadeText("#brand", 0.12, 12);
BEATS.forEach((b, i) => {
  const sub = "#sub-" + b.n;
  fadeText(sub, b.start + 0.02, 10);
  tl.to(sub, { opacity: 0, y: -10, duration: 0.3, ease: "power2.in" }, b.end - 0.45);
});

// ---------------------------------------------------------------------------
// per-beat choreography
// ---------------------------------------------------------------------------
BEATS.forEach((b) => {
  const base = "#beat-" + b.n;
  tl.set(base, { autoAlpha: 1 }, b.start);
  tl.to(base, { opacity: 0, duration: 0.3, ease: "power2.in" }, b.end - 0.3);
  tl.set(base, { autoAlpha: 0 }, b.end);

  if (b.scene === "vessel") {
    prepDraw("#jar-outline", b.start);
    tl.to("#jar-outline", { strokeDashoffset: 0, duration: 1.0, ease: "power2.out" }, b.start + 0.12);
    tl.to("#jar-mist", { opacity: 0.16, duration: 0.9, ease: "power2.out" }, b.start + 0.35);
    const group = document.getElementById("jar-droplets");
    for (let i = 0; i < 26; i++) {
      const sx = 524 + (det(i, 7) - 0.5) * 84;
      const ex = 534 + (det(i, 8) - 0.5) * 34;
      const sy = 690 + det(i, 15) * 150;
      const size = 1.9 + det(i, 9) * 2.4;
      const dt = b.start + 0.55 + i * 0.21;
      const landAt = dt + 0.78;
      const prog = Math.max(0, Math.min(1, (landAt - b.fill_from) / (b.fill_to - b.fill_from)));
      const ey = Math.round((1444 - 210 * prog - 4) * 10) / 10;
      const drop = svgEl("circle", { cx: sx.toFixed(1), cy: sy.toFixed(1), r: size.toFixed(1),
        fill: i % 3 === 0 ? "#FFF6D8" : "#F7DC88", opacity: 0 });
      group.appendChild(drop);
      tl.fromTo(drop, { attr: { cx: sx, cy: sy }, opacity: 0 },
        { attr: { cx: ex, cy: ey }, opacity: 0.9, duration: 0.78, ease: "power1.in" }, dt);
      tl.to(drop, { opacity: 0, duration: 0.12 }, landAt - 0.02);
      if (i % 3 === 0) {
        const ripple = svgEl("ellipse", { cx: ex.toFixed(1), cy: ey, rx: 4, ry: 1.5,
          fill: "none", stroke: "#FFF2B2", "stroke-width": 1.2, opacity: 0 });
        group.appendChild(ripple);
        tl.fromTo(ripple, { attr: { rx: 4, ry: 1.5 }, opacity: 0.36 },
          { attr: { rx: 19, ry: 5 }, opacity: 0, duration: 0.5, ease: "power2.out" }, landAt - 0.02);
      }
    }
    tl.fromTo("#liquid-inner", { attr: { transform: "translate(0, 210)" } },
      { attr: { transform: "translate(0, 0)" }, duration: b.fill_to - b.fill_from, ease: "power1.inOut" },
      b.fill_from);
    tl.to("#liquid-wave", { attr: { d: "M380 1236 Q460 1226 540 1236 T700 1236 L700 1262 L380 1262 Z" },
      duration: 1.3, repeat: 6, yoyo: true, ease: "sine.inOut" }, b.fill_from + 0.1);
    tl.to("#jar-halo", { opacity: 1, scale: 1.05, svgOrigin: "540 1250", duration: 0.6,
      ease: "back.out(1.4)" }, b.halo);
    tl.to("#jar-halo", { opacity: 0.72, scale: 1, duration: 0.6, ease: "sine.out" }, b.halo + 0.55);
    const words = $$(base + " .ar-hero > span");
    words.forEach((w, i) => {
      tl.fromTo(w, { y: 16, opacity: 0 }, { y: 0, opacity: 1, duration: 0.5,
        ease: "power3.out" }, b.start + 0.55 + i * 0.16);
    });
    fadeText("#source-b1", b.start + 2.35, 10);
    fadeText("#trans-b1", b.start + 3.95, 14);
    fadeText("#note-b1", b.start + 5.45, 12);
    snapBox("box-b1", b.box, 0.4);
  }

  if (b.scene === "bars") {
    tl.to("#bar-track", { opacity: 0.85, duration: 0.45, ease: "power2.out" }, b.baseline);
    fadeText("#text-b2", b.baseline + 0.05, 18);
    tl.fromTo("#bar-past", { opacity: 0 }, { opacity: 1, duration: 0.4 }, b.past);
    tl.fromTo("#bar-orb", { opacity: 0, attr: { transform: "translate(270, 1180) scale(0.25)" } },
      { opacity: 1, attr: { transform: "translate(270, 1180) scale(1)" },
        duration: 0.75, ease: "back.out(1.7)" }, b.future_from);
    $$(base + " text").forEach((t, i) => {
      tl.fromTo(t, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.45, ease: "power2.out" },
        b.past + 0.12 + i * 0.07);
    });
    snapBox("box-b2", b.box, 0.38);
  }

  if (b.scene === "witnesses") {
    tl.fromTo(base + " .wit-row", { y: 14, opacity: 0 },
      { y: 0, opacity: 0.26, stagger: 0.12, duration: 0.5, ease: "power2.out" }, b.start + 0.2);
    fadeText(".wit-source", b.start + 0.3, 10);
    b.rows.forEach((r, i) => {
      const row = "#wit-" + r.badge;
      const icon = "#wit-icon-" + r.badge;
      tl.to(row, { opacity: 1, duration: 0.3, ease: "power2.out" }, r.at);
      tl.to(icon, { opacity: 1, duration: 0.3, ease: "power2.out" }, r.at);
      tl.to(icon + " .icon-anim", { attr: { stroke: "#E9CE93" }, duration: 0.35 }, r.at);
      tl.to(icon + " .icon-aura", { opacity: 0.6, duration: 0.5, ease: "power2.out" }, r.at);
      tl.fromTo(icon + " .icon-anim", { attr: { "stroke-width": 2.6 } },
        { attr: { "stroke-width": 4.4 }, duration: 0.22, yoyo: true, repeat: 1,
          ease: "sine.inOut" }, r.at);
      snapBox("box-w" + r.badge + "a", r.at + 0.12, 0.34);
      tl.to(row + " .box-rect.blue", { attr: { "stroke-opacity": 1 }, duration: 0.35 }, r.sol);
      tl.to(row + " .box-rect.blue", { attr: { "stroke-opacity": 0.66 }, duration: 0.45 }, r.sol + 0.4);
      tl.fromTo("#map-" + r.badge, { y: 10, opacity: 0 },
        { y: 0, opacity: 1, duration: 0.42, ease: "power2.out" }, r.map);
    });
    tl.fromTo("#eq-left", { y: 14, opacity: 0, scale: 0.86 },
      { y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, b.eq_left);
    tl.fromTo("#eq-arrow", { x: -12, opacity: 0 },
      { x: 0, opacity: 1, duration: 0.4, ease: "power2.out" }, b.eq_arrow);
    tl.fromTo("#eq-right", { y: 14, opacity: 0, scale: 0.86 },
      { y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, b.eq_right);
    tl.to("#eq-left .eq-num, #eq-right .eq-num",
      { textShadow: "0 0 40px rgba(233,206,147,0.7)", duration: 0.5, yoyo: true, repeat: 1,
        ease: "sine.inOut" }, b.conclusion - 0.35);
    tl.fromTo("#conclusion", { y: 12, opacity: 0 },
      { y: 0, opacity: 1, duration: 0.5, ease: "power2.out" }, b.conclusion);
  }

  if (b.scene === "tree") {
    fadeText("#text-b4", b.start + 0.1, 18);
    tl.fromTo("#tree", { scaleY: 0.04, scaleX: 0.55, opacity: 0.25, svgOrigin: "540 1478" },
      { scaleY: 1, scaleX: 1, opacity: 1, duration: 1.15, ease: "power2.out" }, b.tree);
    tl.fromTo("#tree-limbs", { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "sine.out" },
      b.tree + 0.1);
    snapBox("box-b4", b.box, 0.4);
  }

  if (b.scene === "cloud") {
    fadeText("#text-b5", b.start + 0.15, 16);
    tl.fromTo("#cloud-a", { x: -180, opacity: 0 },
      { x: 0, opacity: 1, duration: 0.9, ease: "power2.out" }, b.cloud);
    tl.fromTo("#cloud-b", { x: 180, opacity: 0 },
      { x: 0, opacity: 0, duration: 0.9, ease: "power2.out" }, b.cloud + 0.06);
    tl.fromTo("#clouds", { scale: 0.90, svgOrigin: "356 1126" },
      { scale: 1, duration: 0.9, ease: "power2.out" }, b.cloud);
    const rg = document.getElementById("rain-streaks");
    for (let i = 0; i < 16; i++) {
      const rx = 232 + i * 13.2 + (i % 3) * 6;
      const ry = 1170 + (i % 4) * 26;
      const len = 16 + (i % 3) * 8;
      rg.appendChild(svgEl("line", { x1: rx, y1: ry, x2: rx - 9, y2: ry + len,
        stroke: "#BFD0E8", "stroke-width": 1.5, "stroke-linecap": "round", opacity: 0.34 }));
    }
    tl.to("#rain-streaks", { opacity: 1, duration: 0.3 }, b.rain);
    tl.fromTo("#rain-streaks", { attr: { transform: "translate(0,-24)" } },
      { attr: { transform: "translate(-22,210)" }, duration: 1.1, repeat: 2, ease: "none" },
      b.rain + 0.2);
    tl.to("#rain-streaks", { opacity: 0, duration: 0.3 }, b.part);
    tl.to("#cloud-a", { x: -300, opacity: 0, duration: 1.0, ease: "power2.inOut" }, b.part);
    tl.to("#cloud-b", { x: 300, opacity: 0, duration: 1.0, ease: "power2.inOut" }, b.part + 0.05);
    const fg = document.getElementById("wildflowers");
    const coords = [
      [175, 1470], [235, 1478], [310, 1462], [375, 1480], [445, 1494],
      [540, 1508], [635, 1490], [705, 1456], [775, 1478], [842, 1488], [895, 1462],
    ];
    coords.forEach(([fx, fy], i) => {
      const g = svgEl("g", { transform: `translate(${fx}, ${fy})` });
      const h = 34 + (i % 3) * 10;
      const lean = (i % 2 === 0 ? -1 : 1) * (6 + (i % 3) * 3);
      const stem = svgEl("path", { d: `M 0 18 Q ${(lean * 0.5).toFixed(1)} ${(-h * 0.4).toFixed(1)}, ${lean} ${-h}`,
        fill: "none", stroke: "#6F8C65", "stroke-width": 2.6, "stroke-linecap": "round" });
      const head = svgEl("g", { transform: `translate(${lean}, ${-h}) scale(0)` });
      for (let p = 0; p < 5; p++) {
        const ang = (p * 72 * Math.PI) / 180;
        head.appendChild(svgEl("circle", { cx: (Math.cos(ang) * 6.2).toFixed(1),
          cy: (Math.sin(ang) * 6.2).toFixed(1), r: 4.6,
          fill: i % 2 === 0 ? "#F7DC88" : "#FFF2B2" }));
      }
      head.appendChild(svgEl("circle", { cx: 0, cy: 0, r: 3.4, fill: "#FFFDF5" }));
      g.appendChild(stem); g.appendChild(head); fg.appendChild(g);
      const len = typeof stem.getTotalLength === "function" ? stem.getTotalLength() + 4 : 60;
      tl.set(stem, { strokeDasharray: len, strokeDashoffset: len }, b.start);
      tl.to(stem, { strokeDashoffset: 0, duration: 0.45, ease: "power2.out" }, b.flower + i * 0.045);
      tl.fromTo(head, { attr: { transform: `translate(${lean}, ${-h}) scale(0)` } },
        { attr: { transform: `translate(${lean}, ${-h}) scale(1)` }, duration: 0.45,
          ease: "back.out(1.7)" }, b.flower + 0.28 + i * 0.045);
    });
    snapBox("box-b5", b.box, 0.4);
  }

  if (b.scene === "orbs") {
    fadeText("#text-b6", b.start + 0.1, 16);
    tl.fromTo("#heart", { opacity: 0, scale: 0.6, svgOrigin: "540 840" },
      { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.6)" }, b.heart);
    tl.fromTo("#heart", { scale: 1.05, svgOrigin: "540 840" },
      { scale: 1, duration: 1.2, yoyo: true, repeat: 5, ease: "sine.inOut" }, b.heart + 0.5);

    const og = document.getElementById("sun-orbs");
    const GOLDEN = Math.PI * (3 - Math.sqrt(5));
    for (let i = 0; i < 64; i++) {
      const frac = (i + 0.5) / 64;
      const radius = Math.sqrt(frac) * 126;
      const angle = i * GOLDEN;
      const ox = Math.cos(angle) * radius;
      const oy = Math.sin(angle) * radius;
      const r = 12.4 + (1 - frac) * 2.6;
      const halo = svgEl("circle", { cx: "0", cy: "0", r: (r * 1.75).toFixed(1),
        fill: "#FFF6D8", opacity: 0 });
      const orb = svgEl("circle", { cx: "0", cy: "0", r: r.toFixed(1),
        fill: i % 4 === 0 ? "#FFFDF4" : "#FFF4CE", opacity: 0 });
      const g = svgEl("g", { transform: "translate(0, 0)" });
      g.appendChild(halo); g.appendChild(orb);
      og.appendChild(g);
      const wave = i < 5 ? 0 : i < 18 ? 1 : i < 38 ? 2 : 3;
      const ot = b.orbs + wave * 0.4 + (i % 10) * 0.028;
      tl.to(g, { attr: { transform: `translate(${ox.toFixed(1)}, ${oy.toFixed(1)})` },
        duration: 0.7, ease: "power2.out" }, ot);
      tl.to(orb, { opacity: 1, duration: 0.25 }, ot);
      tl.to(halo, { opacity: 0.16, duration: 0.4 }, ot + 0.05);
    }
    tl.fromTo("#count-16", { y: 10, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4 }, b.count16);
    tl.to("#count-16", { opacity: 0, duration: 0.35 }, b.count64);
    tl.fromTo("#count-64", { y: 10, opacity: 0, scale: 0.9 },
      { y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.5)" }, b.count64 + 0.1);
    snapBox("box-b6", b.box, 0.38);
    tl.to("#sun-disc", { attr: { r: 116 }, duration: 0.9, ease: "sine.inOut" }, b.cta - 0.2);
    tl.to("#sun-disc", { attr: { r: 104 }, duration: 1.1, ease: "sine.inOut" }, b.cta + 0.7);
    tl.fromTo("#cta", { y: 20, opacity: 0 },
      { y: 0, opacity: 1, duration: 0.55, ease: "back.out(1.4)" }, b.cta);
    tl.to("#cta", { scale: 1.025, duration: 0.4, yoyo: true, repeat: 1, ease: "sine.inOut" }, b.cta + 1.1);
  }
});

// ---------------------------------------------------------------------------
// outro
// ---------------------------------------------------------------------------
const OUTRO_BEAT = BEATS[BEATS.length - 1];
const OUTRO_START = OUTRO_BEAT.end;
tl.set("#outro", { autoAlpha: 1 }, OUTRO_START - 0.05);
tl.to("#outro", { opacity: 1, duration: 0.65, ease: "power2.out" }, OUTRO_START);
tl.to("#outro-veil", { opacity: 1, duration: 0.6 }, OUTRO_START);
tl.to("#brand", { y: -10, opacity: 0, duration: 0.45, ease: "power2.in" }, OUTRO_START);
prepDraw("#outro .badge-sq", OUTRO_START);
tl.fromTo("#outro-emblem", { scale: 0.9, opacity: 0 },
  { scale: 1, opacity: 1, duration: 0.5, ease: "power3.out" }, OUTRO_START + 0.18);
tl.to("#outro .badge-sq", { strokeDashoffset: 0, duration: 0.6, stagger: 0.1, ease: "power3.out" },
  OUTRO_START + 0.2);
tl.fromTo("#outro .outro-title", { y: 12, opacity: 0 },
  { y: 0, opacity: 1, duration: 0.5, ease: "power2.out" }, OUTRO_START + 0.62);
tl.fromTo("#outro .outro-ar", { y: 10, opacity: 0 },
  { y: 0, opacity: 1, duration: 0.45, ease: "power2.out" }, OUTRO_START + 0.76);
tl.to("#god-rays", { opacity: 0.18, duration: 1.2, ease: "sine.inOut" }, OUTRO_START + 0.3);
tl.to("#dawn-system", { opacity: 0, duration: 1.3, ease: "sine.inOut" }, OUTRO_START + 0.05);
tl.to("#outro", { opacity: 0, duration: 0.7, ease: "power2.in" }, TOTAL_DUR - 0.75);

// ---------------------------------------------------------------------------
// deterministic seek contract
// ---------------------------------------------------------------------------
window.__seek = (sec) => {
  const clamped = Math.max(0, Math.min(TOTAL_DUR, Number(sec) || 0));
  tl.seek(clamped, false);
};
window.__seek(0);
"""


def _css(_: QuranNumbersProject) -> str:
    return CSS


def compile_quran_numbers_scene(project: QuranNumbersProject, out_dir: Path) -> tuple[Path, list[dict]]:
    """Compile a QuranNumbersProject to 1080x1920 HTML/CSS/GSAP."""
    out_dir.mkdir(parents=True, exist_ok=True)
    cues: list[dict] = []

    beats_html: list[str] = []
    subs: list[str] = []
    for b in project.beats:
        beats_html.append(_beat_html(b))
        subs.append(
            f'<div class="sub" id="sub-{b.beat_num}">{html.escape(b.section_id)}'
            + (f'<span class="dot">·</span><span class="ar" dir="rtl" lang="ar">{html.escape(b.section_ar)}</span>' if b.section_ar else "")
            + "</div>"
        )
        cues.append({"time_sec": round(b.start_sec + 0.05, 2), "kind": "whoosh", "gain": 0.5})
        if b.highlight and b.highlight_at:
            cues.append({"time_sec": round(b.highlight_at, 2), "kind": "chime", "gain": 0.85})
        if b.scene == "vessel":
            cues.append({"time_sec": round(b.start_sec + 0.7, 2), "kind": "shimmer", "gain": 0.8})
            cues.append({"time_sec": round(b.start_sec + 2.6, 2), "kind": "shimmer", "gain": 0.55})
        if b.scene == "bars":
            cues.append({"time_sec": round(b.highlight_at, 2), "kind": "rise", "gain": 0.8})
        if b.scene == "witnesses":
            for i, r in enumerate(b.rows):
                cues.append({"time_sec": round(r.problem_at, 2), "kind": f"tick{i + 1}", "gain": 0.8})
                cues.append({"time_sec": round(r.solution_at, 2), "kind": "sparkle", "gain": 0.45})
            cues.append({"time_sec": round(b.conclusion_at, 2), "kind": "bloom", "gain": 0.7})
        if b.scene == "tree":
            cues.append({"time_sec": round(b.start_sec + 2.9, 2), "kind": "bloom", "gain": 0.95})
        if b.scene == "cloud":
            cues.append({"time_sec": round(b.start_sec + 1.0, 2), "kind": "rain", "gain": 0.7})
            cues.append({"time_sec": round(b.start_sec + 3.0, 2), "kind": "sparkle", "gain": 0.8})
        if b.scene == "orbs":
            cues.append({"time_sec": round(b.start_sec + 0.95, 2), "kind": "sparkle", "gain": 0.75})
            cues.append({"time_sec": round(b.start_sec + 2.95, 2), "kind": "bloom", "gain": 0.9})
            cues.append({"time_sec": round(b.cta_at, 2), "kind": "sparkle", "gain": 0.7})
    cues.append({"time_sec": round(project.beats[-1].end_sec + 0.25, 2), "kind": "bell", "gain": 1.0})

    index_html = INDEX_TEMPLATE.format(
        title=html.escape(project.title),
        fps=project.fps,
        duration=project.duration_sec,
        world=WORLD_SVG,
        brand=html.escape(project.brand),
        brand_ar=html.escape(project.brand_ar),
        subs="".join(subs),
        beats="".join(beats_html),
        badge=_outro_svg(),
    )
    js = _timeline_js(project)

    (out_dir / "styles.css").write_text(_css(project), encoding="utf-8")
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")
    (out_dir / "timeline.js").write_text(js, encoding="utf-8")
    (out_dir / "cues.json").write_text(json.dumps(cues, indent=2), encoding="utf-8")
    return out_dir / "index.html", cues

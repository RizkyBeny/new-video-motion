"""Minimalist Midnight-Navy Golden Orb Vector Motion Engine (re.mind.ai 1:1 style + synced SFX cues)."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

from modules.golden_orb_engine.sfx_engine import SfxCue

MetaphorKind = Literal[
    "bloom_flower",
    "shield_deflect",
    "stair_climb",
    "orbit_summary",
    "wallet_drain",
    "hands_ask",
    "phone_lock",
    "halal_scale",
    "burden_lift",
    "cukup_ripple",
]


class GoldenOrbBeat(BaseModel):
    beat_num: int = Field(..., ge=1)
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    metaphor: MetaphorKind
    hero_line: str
    sub_line: str = ""
    highlight_word: str = ""


class GoldenOrbProject(BaseModel):
    slug: str
    title: str
    subtitle: str = ""
    watermark: str = ""
    duration_sec: float = Field(..., gt=0.0)
    fps: int = 30
    beats: list[GoldenOrbBeat]


def _highlight_sub(text: str, word: str) -> str:
    esc = html.escape(text)
    if not word:
        return esc
    w_esc = html.escape(word)
    return esc.replace(w_esc, f'<span class="gold">{w_esc}</span>', 1)


def _metaphor_svg(kind: MetaphorKind, beat_id: str) -> str:
    if kind == "wallet_drain":
        return """
        <svg class="metaphor-svg" viewBox="0 0 600 380">
          <rect class="wallet-body" x="235" y="242" width="130" height="84" rx="12" fill="#0F172A" stroke="#E6E6DF" stroke-width="2.2"/>
          <path d="M325 270 H372 V298 H325 A14 14 0 0 1 325 270 Z" fill="#1E293B" stroke="#E6E6DF" stroke-width="1.8"/>
          <circle cx="332" cy="284" r="4" fill="#FACC15"/>
          <circle class="coin c1" cx="275" cy="222" r="11" fill="#FACC15"/>
          <circle class="coin c2" cx="305" cy="204" r="9" fill="#F4D77B"/>
          <circle class="coin c3" cx="335" cy="218" r="8" fill="#FFF5CC"/>
        </svg>"""
    if kind == "hands_ask":
        return """
        <svg class="metaphor-svg" viewBox="0 0 600 380">
          <circle class="orb-top" cx="300" cy="145" r="14" fill="#FACC15"/>
          <polygon class="ask-beam" points="300,162 232,312 368,312" fill="#FACC15" opacity="0.14"/>
          <path class="palm-l" d="M235 288 Q262 325 298 318 L298 282 Q268 278 245 256 Z" fill="#0F172A" stroke="#E6E6DF" stroke-width="2" stroke-linejoin="round"/>
          <path class="palm-r" d="M365 288 Q338 325 302 318 L302 282 Q332 278 355 256 Z" fill="#0F172A" stroke="#E6E6DF" stroke-width="2" stroke-linejoin="round"/>
        </svg>"""
    if kind == "phone_lock":
        return """
        <svg class="metaphor-svg" viewBox="0 0 600 380">
          <g class="phone-group">
            <rect x="262" y="218" width="76" height="112" rx="12" fill="#0F172A" stroke="#64748B" stroke-width="2.2"/>
            <line x1="288" y1="230" x2="312" y2="230" stroke="#64748B" stroke-width="2" stroke-linecap="round"/>
            <line class="cross-1" x1="284" y1="258" x2="316" y2="290" stroke="#94A3B8" stroke-width="2.2" stroke-linecap="round"/>
            <line class="cross-2" x1="316" y1="258" x2="284" y2="290" stroke="#94A3B8" stroke-width="2.2" stroke-linecap="round"/>
          </g>
          <path class="dawn-crescent" d="M358 145 A22 22 0 1 0 382 172 A17 17 0 1 1 358 145 Z" fill="#FACC15"/>
          <circle class="orb-dot" cx="300" cy="175" r="12" fill="#FFF5CC"/>
        </svg>"""
    if kind == "halal_scale":
        return """
        <svg class="metaphor-svg" viewBox="0 0 600 380">
          <line x1="300" y1="168" x2="300" y2="330" stroke="#E6E6DF" stroke-width="2.2" stroke-linecap="round"/>
          <line x1="255" y1="330" x2="345" y2="330" stroke="#E6E6DF" stroke-width="2.2" stroke-linecap="round"/>
          <g class="scale-beam" style="transform-origin:300px 185px;">
            <line x1="215" y1="185" x2="385" y2="185" stroke="#E6E6DF" stroke-width="2.2" stroke-linecap="round"/>
            <path d="M215 185 L192 248 H238 Z" fill="none" stroke="#94A3B8" stroke-width="1.6"/>
            <path d="M188 248 Q215 268 242 248 Z" fill="#1E293B" stroke="#94A3B8" stroke-width="1.8"/>
            <path d="M385 185 L362 248 H408 Z" fill="none" stroke="#E6E6DF" stroke-width="1.6"/>
            <path d="M358 248 Q385 268 412 248 Z" fill="#FACC15" fill-opacity="0.28" stroke="#FACC15" stroke-width="2"/>
            <circle cx="385" cy="236" r="10" fill="#FACC15"/>
          </g>
          <circle cx="300" cy="168" r="7" fill="#FFF5CC"/>
        </svg>"""
    if kind == "burden_lift":
        return """
        <svg class="metaphor-svg" viewBox="0 0 600 380">
          <rect class="block b1" x="260" y="294" width="80" height="32" rx="6" fill="#1E293B" stroke="#94A3B8" stroke-width="1.8"/>
          <rect class="block b2" x="266" y="256" width="68" height="30" rx="6" fill="#1E293B" stroke="#94A3B8" stroke-width="1.8"/>
          <rect class="block b3" x="274" y="220" width="52" height="28" rx="6" fill="#1E293B" stroke="#94A3B8" stroke-width="1.8"/>
          <circle class="lift-orb" cx="300" cy="182" r="13" fill="#FACC15"/>
        </svg>"""
    if kind == "cukup_ripple":
        return """
        <svg class="metaphor-svg" viewBox="0 0 600 380">
          <circle class="rip r1" cx="300" cy="242" r="38" fill="none" stroke="#FACC15" stroke-width="2.5" opacity="0.7"/>
          <circle class="rip r2" cx="300" cy="242" r="72" fill="none" stroke="#FACC15" stroke-width="1.8" opacity="0.45"/>
          <circle class="rip r3" cx="300" cy="242" r="108" fill="none" stroke="#F4D77B" stroke-width="1.3" opacity="0.25"/>
          <circle class="orb-core" cx="300" cy="242" r="16" fill="#FFF5CC"/>
        </svg>"""
    if kind == "bloom_flower":
        return f"""
        <svg class="metaphor-svg" viewBox="0 0 600 380">
          <g class="cloud-group" opacity="0">
            <path d="M235 92 H355 A24 24 0 0 0 355 44 A32 32 0 0 0 296 30 A28 28 0 0 0 245 48 A22 22 0 0 0 235 92 Z" fill="#0F172A" stroke="#64748B" stroke-width="2"/>
            <line class="rain r1" x1="265" y1="110" x2="255" y2="132" stroke="#64748B" stroke-width="1.8" stroke-linecap="round"/>
            <line class="rain r2" x1="300" y1="118" x2="290" y2="142" stroke="#64748B" stroke-width="1.8" stroke-linecap="round"/>
            <line class="rain r3" x1="335" y1="112" x2="325" y2="134" stroke="#64748B" stroke-width="1.8" stroke-linecap="round"/>
          </g>
          <circle class="orb-glow" cx="255" cy="316" r="28" fill="#FACC15" opacity="0.22"/>
          <circle class="orb-dot" cx="255" cy="316" r="11" fill="#FACC15"/>
          <g class="flower-group">
            <path class="stem" d="M332 330 Q332 272 332 232" fill="none" stroke="#E6E6DF" stroke-width="2.2" stroke-linecap="round"/>
            <path class="leaf-l" d="M332 292 Q310 278 302 288 Q314 300 332 292 Z" fill="none" stroke="#E6E6DF" stroke-width="1.6"/>
            <g class="bloom-head" style="transform-origin:332px 226px;">
              <circle cx="332" cy="212" r="10" fill="#FACC15"/>
              <circle cx="346" cy="222" r="10" fill="#FACC15"/>
              <circle cx="340" cy="238" r="10" fill="#FACC15"/>
              <circle cx="324" cy="238" r="10" fill="#FACC15"/>
              <circle cx="318" cy="222" r="10" fill="#FACC15"/>
              <circle cx="332" cy="226" r="8" fill="#FFF5CC"/>
            </g>
          </g>
        </svg>"""
    if kind == "shield_deflect":
        return f"""
        <svg class="metaphor-svg" viewBox="0 0 600 380">
          <circle class="shield-aura" cx="300" cy="274" r="76" fill="#FACC15" opacity="0.14"/>
          <circle class="shield-ring" cx="300" cy="274" r="54" fill="none" stroke="#FACC15" stroke-width="5"/>
          <circle class="orb-dot" cx="300" cy="274" r="10" fill="#FFF5CC"/>
          <g class="shard s1"><polygon points="0,-16 14,10 -14,10" fill="#1E293B" stroke="#94A3B8" stroke-width="1.8"/></g>
          <g class="shard s2"><polygon points="0,-14 12,10 -12,10" fill="#1E293B" stroke="#94A3B8" stroke-width="1.8"/></g>
          <g class="shard s3"><polygon points="0,-15 13,10 -13,10" fill="#1E293B" stroke="#94A3B8" stroke-width="1.8"/></g>
        </svg>"""
    if kind == "stair_climb":
        return f"""
        <svg class="metaphor-svg" viewBox="0 0 600 380">
          <defs>
            <pattern id="hatch_{beat_id}" width="8" height="8" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse">
              <line x1="0" y1="0" x2="0" y2="8" stroke="#334155" stroke-width="2"/>
            </pattern>
          </defs>
          <polygon class="stairs-fill" points="210,330 210,295 255,295 255,260 300,260 300,225 345,225 345,190 390,190 390,330" fill="url(#hatch_{beat_id})" opacity="0.75"/>
          <polyline class="stairs-line" points="210,330 210,295 255,295 255,260 300,260 300,225 345,225 345,190 390,190 390,330" fill="none" stroke="#E6E6DF" stroke-width="2.2" stroke-linejoin="round"/>
          <circle class="hop-orb" cx="232" cy="280" r="12" fill="#FACC15"/>
        </svg>"""
    return """
        <svg class="metaphor-svg" viewBox="0 0 600 380">
          <defs>
            <radialGradient id="summaryAura" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stop-color="#FFF5CC" stop-opacity="0.55"/>
              <stop offset="45%" stop-color="#FACC15" stop-opacity="0.22"/>
              <stop offset="100%" stop-color="#FACC15" stop-opacity="0"/>
            </radialGradient>
          </defs>
          <circle class="aura-big" cx="300" cy="235" r="115" fill="url(#summaryAura)"/>
          <circle class="orb-core" cx="300" cy="235" r="14" fill="#FFF5CC"/>
          <g class="orbit-ring" style="transform-origin:300px 235px;">
            <g transform="translate(300,148)">
              <circle cx="0" cy="0" r="11" fill="#FACC15" opacity="0.9"/>
              <circle cx="0" cy="-10" r="5" fill="#FFF5CC"/>
            </g>
            <g transform="translate(224,278)">
              <path d="M-10,-10 H10 V2 C10,10 0,15 0,15 C0,15 -10,10 -10,2 Z" fill="#FACC15" stroke="#FFF5CC" stroke-width="1.2"/>
            </g>
            <g transform="translate(376,278)">
              <polyline points="-12,10 -12,2 -4,2 -4,-4 4,-4 4,-10 12,-10 12,10" fill="#FACC15" stroke="#FFF5CC" stroke-width="1.2"/>
            </g>
          </g>
        </svg>"""


def compile_golden_orb_scene(project: GoldenOrbProject, out_dir: Path) -> tuple[Path, list[SfxCue]]:
    """Compile GoldenOrbProject into 1080x1920 HTML/CSS/GSAP and return synced SFX cues."""
    out_dir.mkdir(parents=True, exist_ok=True)
    sfx_cues: list[SfxCue] = []

    css = """@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Plus+Jakarta+Sans:wght@400;600;700&display=swap');
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px; height: 1920px; overflow: hidden;
  background: #07101E; color: #E6E6DF;
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  -webkit-font-smoothing: antialiased;
}
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background: radial-gradient(circle at 50% 48%, #0E1F38 0%, #07101E 68%);
}
.header {
  position: absolute; top: 155px; left: 0; width: 100%; padding: 0 56px; text-align: center; z-index: 20;
}
.watermark { font-size: 26px; color: #64748B; letter-spacing: 0.08em; margin-bottom: 16px; }
.title-gold {
  font-family: 'Amiri', 'Plus Jakarta Sans', serif;
  font-size: 82px; font-weight: 700; color: #F4D77B; line-height: 1.15;
}
.subtitle { font-size: 32px; color: #94A3B8; margin-top: 12px; }
.ambient-glow {
  position: absolute; top: 430px; left: 190px; width: 700px; height: 700px; border-radius: 50%;
  background: radial-gradient(circle, rgba(250, 204, 21, 0.11) 0%, rgba(250, 204, 21, 0) 68%);
  pointer-events: none; z-index: 2;
}
.ambient-motes {
  position: absolute; inset: 0; pointer-events: none; z-index: 3; overflow: hidden;
}
.mote {
  position: absolute; border-radius: 50%; background: #FACC15; opacity: 0.25;
  box-shadow: 0 0 10px rgba(250, 204, 21, 0.55);
}
.baseline {
  position: absolute; top: 1020px; left: 120px; width: 840px; height: 2px;
  background: linear-gradient(90deg, rgba(230,230,223,0) 0%, rgba(230,230,223,0.78) 20%, rgba(230,230,223,0.78) 80%, rgba(230,230,223,0) 100%);
  z-index: 5;
}
.beat {
  position: absolute; inset: 0; opacity: 0; visibility: hidden; z-index: 10;
}
.metaphor-wrap {
  position: absolute; top: 470px; left: 100px; width: 880px; height: 530px;
  display: flex; align-items: flex-end; justify-content: center;
}
.metaphor-svg { width: 100%; height: 100%; overflow: visible; }
.text-zone {
  position: absolute; top: 1080px; left: 64px; width: 952px; text-align: center;
}
.hero-line {
  font-family: 'Amiri', 'Plus Jakarta Sans', serif;
  font-size: 62px; font-weight: 700; color: #F8FAFC; line-height: 1.32;
}
.sub-line {
  font-size: 36px; color: #CBD5E1; margin-top: 22px; line-height: 1.42;
}
.gold { color: #FACC15; font-weight: 700; display: inline-block; }
"""

    beats_html = []
    beats_meta = []
    for b in project.beats:
        bid = f"go_beat_{b.beat_num}"
        beats_meta.append({"id": bid, "start": b.start_sec, "end": b.end_sec, "metaphor": b.metaphor})
        beats_html.append(
            f"""
    <section id="{bid}" class="beat">
      <div class="metaphor-wrap">{_metaphor_svg(b.metaphor, bid)}</div>
      <div class="text-zone">
        <div class="hero-line">{html.escape(b.hero_line)}</div>
        <div class="sub-line">{_highlight_sub(b.sub_line, b.highlight_word)}</div>
      </div>
    </section>"""
        )
        sfx_cues.append(SfxCue(time_sec=round(b.start_sec, 2), kind="whoosh", gain=0.8))
        if b.metaphor == "bloom_flower":
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 1.4, 2), kind="bloom_chime", gain=1.0))
        elif b.metaphor == "shield_deflect":
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 0.55, 2), kind="deflect_ping", gain=1.0))
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 1.15, 2), kind="deflect_ping", gain=0.9))
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 1.75, 2), kind="deflect_ping", gain=0.85))
        elif b.metaphor == "stair_climb":
            for step_idx, kind in enumerate(("step_tick_1", "step_tick_2", "step_tick_3", "step_tick_4")):
                sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 0.65 + step_idx * 0.45, 2), kind=kind, gain=1.0))
        elif b.metaphor == "orbit_summary":
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 0.25, 2), kind="aura_shimmer", gain=1.0))
        elif b.metaphor == "wallet_drain":
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 0.5, 2), kind="deflect_ping", gain=0.85))
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 1.1, 2), kind="deflect_ping", gain=0.75))
        elif b.metaphor == "hands_ask":
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 0.5, 2), kind="bloom_chime", gain=1.0))
        elif b.metaphor == "phone_lock":
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 0.45, 2), kind="step_tick_1", gain=0.9))
        elif b.metaphor == "halal_scale":
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 0.4, 2), kind="aura_shimmer", gain=0.95))
        elif b.metaphor == "burden_lift":
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 0.5, 2), kind="step_tick_1", gain=0.9))
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 1.1, 2), kind="step_tick_2", gain=0.9))
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 1.7, 2), kind="step_tick_3", gain=0.95))
        elif b.metaphor == "cukup_ripple":
            sfx_cues.append(SfxCue(time_sec=round(b.start_sec + 0.3, 2), kind="aura_shimmer", gain=1.0))

    wm_el = f'<div class="watermark">{html.escape(project.watermark)}</div>' if project.watermark else ""
    sub_el = f'<div class="subtitle">{html.escape(project.subtitle)}</div>' if project.subtitle else ""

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
    <div class="ambient-glow"></div>
    <div class="ambient-motes" id="ambient-motes"></div>
    <header class="header">
      {wm_el}
      <div class="title-gold">{html.escape(project.title)}</div>
      {sub_el}
    </header>
    <div class="baseline"></div>
    {''.join(beats_html)}
  </div>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script src="timeline.js"></script>
</body>
</html>
"""

    timeline_js = f"""const BEATS = {json.dumps(beats_meta)};
const tl = gsap.timeline({{ paused: true }});
const totalDur = BEATS.length ? BEATS[BEATS.length - 1].end : 10;

// Deterministic ambient golden motes + breathing aura across entire duration
const motesEl = document.getElementById("ambient-motes");
if (motesEl) {{
  for (let m = 0; m < 12; m++) {{
    const dot = document.createElement("div");
    dot.className = "mote";
    const size = 3 + (m % 4) * 2;
    const xPos = 80 + ((m * 173) % 920);
    const yStart = 500 + ((m * 241) % 1100);
    dot.style.width = size + "px";
    dot.style.height = size + "px";
    dot.style.left = xPos + "px";
    dot.style.top = yStart + "px";
    motesEl.appendChild(dot);
    tl.fromTo(
      dot,
      {{ y: 0, opacity: 0.08 + (m % 3) * 0.08 }},
      {{ y: -260 - (m % 4) * 60, opacity: 0.42, duration: totalDur, ease: "none" }},
      0
    );
  }}
}}
const glowEl = document.querySelector(".ambient-glow");
if (glowEl) {{
  const glowPulses = Math.max(2, Math.round(totalDur / 2.6));
  tl.to(glowEl, {{ scale: 1.14, opacity: 0.9, duration: totalDur / glowPulses, repeat: glowPulses - 1, yoyo: true, ease: "sine.inOut" }}, 0);
}}

BEATS.forEach((b, idx) => {{
  const el = document.getElementById(b.id);
  const t0 = b.start;
  const dur = Math.max(2.0, b.end - t0);
  const wrap = el.querySelector(".metaphor-wrap");
  tl.set(el, {{ autoAlpha: 1 }}, t0);
  if (idx > 0) {{
    tl.to(document.getElementById(BEATS[idx - 1].id), {{ autoAlpha: 0, duration: 0.25 }}, t0);
  }}

  // Expressive metaphor stage entrance + continuous subtle floating
  tl.fromTo(wrap, {{ scale: 0.9, opacity: 0, y: 18 }}, {{ scale: 1, opacity: 1, y: 0, duration: 0.55, ease: "back.out(1.4)" }}, t0);
  const floatCycles = Math.max(2, Math.round(dur / 1.4));
  tl.to(wrap, {{ y: -9, duration: (dur - 0.55) / floatCycles, repeat: floatCycles - 1, yoyo: true, ease: "sine.inOut" }}, t0 + 0.55);

  // Bold kinetic typography entrance + highlight pulse
  tl.fromTo(el.querySelector(".hero-line"), {{ opacity: 0, y: 26, scale: 0.95 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.48, ease: "power3.out" }}, t0 + 0.12);
  tl.fromTo(el.querySelector(".sub-line"), {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.48, ease: "power3.out" }}, t0 + 0.42);
  const goldWord = el.querySelector(".sub-line .gold");
  if (goldWord) {{
    tl.fromTo(goldWord, {{ scale: 0.92 }}, {{ scale: 1.07, duration: 0.45, yoyo: true, repeat: 1, ease: "sine.inOut" }}, t0 + 0.95);
  }}

  if (b.metaphor === "bloom_flower") {{
    tl.to(el.querySelector(".cloud-group"), {{ opacity: 1, duration: 0.45 }}, t0 + 0.1);
    tl.fromTo(el.querySelector(".stem"), {{ scaleY: 0, transformOrigin: "bottom" }}, {{ scaleY: 1, duration: 0.7, ease: "power2.out" }}, t0 + 0.6);
    tl.fromTo(el.querySelector(".bloom-head"), {{ scale: 0 }}, {{ scale: 1, duration: 0.55, ease: "back.out(2.0)" }}, t0 + 1.35);
    tl.to(el.querySelector(".bloom-head"), {{ rotation: 6, svgOrigin: "300 185", duration: Math.max(1.0, (dur - 1.9) / 2), repeat: 1, yoyo: true, ease: "sine.inOut" }}, t0 + 1.9);
    tl.to(el.querySelector(".cloud-group"), {{ opacity: 0.2, duration: 0.5 }}, t0 + 1.8);
  }} else if (b.metaphor === "shield_deflect") {{
    tl.fromTo(el.querySelector(".shield-ring"), {{ scale: 0.2, opacity: 0, transformOrigin: "center" }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.7)" }}, t0 + 0.1);
    const paths = [[120, 120, 240, 230, 90, 140], [480, 110, 355, 225, 510, 130], [490, 260, 360, 270, 520, 210]];
    el.querySelectorAll(".shard").forEach((sh, k) => {{
      const [sx, sy, hx, hy, rx, ry] = paths[k % paths.length];
      const st = t0 + 0.35 + k * 0.6;
      tl.fromTo(sh, {{ x: sx, y: sy, opacity: 0 }}, {{ x: hx, y: hy, opacity: 1, duration: 0.22, ease: "power2.in" }}, st);
      tl.to(sh, {{ x: rx, y: ry, opacity: 0, rotation: 140, duration: 0.38, ease: "power2.out" }}, st + 0.22);
    }});
  }} else if (b.metaphor === "stair_climb") {{
    tl.fromTo(el.querySelector(".stairs-fill"), {{ opacity: 0 }}, {{ opacity: 0.75, duration: 0.45 }}, t0 + 0.15);
    const hops = [[232, 280], [277, 245], [322, 210], [367, 175]];
    const orb = el.querySelector(".hop-orb");
    tl.set(orb, {{ attr: {{ cx: 205, cy: 316 }} }}, t0);
    hops.forEach(([hx, hy], k) => {{
      tl.to(orb, {{ attr: {{ cx: hx, cy: hy }}, duration: 0.34, ease: "bounce.out" }}, t0 + 0.6 + k * 0.45);
    }});
  }} else if (b.metaphor === "orbit_summary") {{
    tl.fromTo(el.querySelector(".aura-big"), {{ scale: 0.4, opacity: 0, svgOrigin: "300 235" }}, {{ scale: 1, opacity: 1, duration: 0.7, ease: "power2.out" }}, t0 + 0.15);
    tl.to(el.querySelector(".orbit-ring"), {{ rotation: 360, svgOrigin: "300 235", duration: dur, ease: "none" }}, t0 + 0.2);
  }} else if (b.metaphor === "wallet_drain") {{
    const wb = el.querySelector(".wallet-body");
    tl.fromTo(wb, {{ scale: 0.85, opacity: 0, svgOrigin: "300 284" }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.6)" }}, t0 + 0.1);
    tl.to(wb, {{ rotation: -4, svgOrigin: "300 284", duration: 0.55, repeat: Math.max(2, Math.floor(dur / 0.7)), yoyo: true, ease: "sine.inOut" }}, t0 + 0.5);
    const coins = el.querySelectorAll(".coin");
    const waves = Math.max(2, Math.floor((dur - 0.6) / 1.4));
    for (let w = 0; w < waves; w++) {{
      coins.forEach((c, k) => {{
        const ct = t0 + 0.35 + w * 1.35 + k * 0.35;
        if (ct < b.end - 0.5) {{
          tl.fromTo(c, {{ y: 42, opacity: 0, scale: 0.8 }}, {{ y: -58, opacity: 0.95, scale: 1.15, duration: 0.55, ease: "power2.out" }}, ct);
          tl.to(c, {{ y: -95, opacity: 0, duration: 0.45, ease: "power1.in" }}, ct + 0.55);
        }}
      }});
    }}
  }} else if (b.metaphor === "hands_ask") {{
    const beam = el.querySelector(".ask-beam");
    tl.fromTo(beam, {{ opacity: 0, scaleY: 0.6, transformOrigin: "bottom" }}, {{ opacity: 0.24, scaleY: 1, duration: 0.7, ease: "power2.out" }}, t0 + 0.25);
    tl.to(beam, {{ opacity: 0.12, duration: 1.1, repeat: Math.max(1, Math.floor((dur - 1.0) / 1.2)), yoyo: true, ease: "sine.inOut" }}, t0 + 0.95);
    tl.fromTo(el.querySelector(".palm-l"), {{ x: -24, y: 10, opacity: 0 }}, {{ x: 0, y: 0, opacity: 1, duration: 0.55, ease: "power3.out" }}, t0 + 0.2);
    tl.fromTo(el.querySelector(".palm-r"), {{ x: 24, y: 10, opacity: 0 }}, {{ x: 0, y: 0, opacity: 1, duration: 0.55, ease: "power3.out" }}, t0 + 0.2);
    tl.to([el.querySelector(".palm-l"), el.querySelector(".palm-r")], {{ y: -6, duration: 1.1, repeat: Math.max(1, Math.floor((dur - 0.8) / 1.2)), yoyo: true, ease: "sine.inOut" }}, t0 + 0.8);
  }} else if (b.metaphor === "phone_lock") {{
    tl.fromTo(el.querySelector(".phone-group"), {{ opacity: 1, y: 0, scale: 1 }}, {{ opacity: 0.28, y: 26, scale: 0.94, duration: 0.95, ease: "power2.inOut" }}, t0 + 0.45);
    const moon = el.querySelector(".dawn-crescent");
    tl.fromTo(moon, {{ scale: 0.4, opacity: 0, svgOrigin: "365 160" }}, {{ scale: 1.05, opacity: 1, duration: 0.65, ease: "back.out(1.8)" }}, t0 + 0.35);
    tl.to(moon, {{ rotation: 8, svgOrigin: "365 160", duration: 1.2, repeat: Math.max(1, Math.floor((dur - 1.0) / 1.2)), yoyo: true, ease: "sine.inOut" }}, t0 + 1.0);
  }} else if (b.metaphor === "halal_scale") {{
    const beam = el.querySelector(".scale-beam");
    tl.fromTo(beam, {{ rotation: -16, svgOrigin: "300 185" }}, {{ rotation: 0, duration: 1.25, ease: "elastic.out(1, 0.45)" }}, t0 + 0.25);
    tl.to(beam, {{ rotation: 2.2, svgOrigin: "300 185", duration: 1.4, repeat: Math.max(1, Math.floor((dur - 1.6) / 1.4)), yoyo: true, ease: "sine.inOut" }}, t0 + 1.55);
  }} else if (b.metaphor === "burden_lift") {{
    const blocks = [el.querySelector(".b3"), el.querySelector(".b2"), el.querySelector(".b1")];
    blocks.forEach((bk, k) => {{
      const bt = t0 + 0.45 + k * 0.75;
      tl.to(bk, {{ y: -48, x: (k % 2 === 0 ? -14 : 14), opacity: 0, duration: 0.75, ease: "power2.out" }}, bt);
    }});
    tl.to(el.querySelector(".lift-orb"), {{ y: -42, scale: 1.22, svgOrigin: "300 220", duration: Math.max(2.0, dur - 0.6), ease: "sine.out" }}, t0 + 0.45);
  }} else if (b.metaphor === "cukup_ripple") {{
    const rips = el.querySelectorAll(".rip");
    const waveCount = Math.max(2, Math.floor((dur - 0.3) / 1.5));
    for (let w = 0; w < waveCount; w++) {{
      rips.forEach((rp, k) => {{
        const rt = t0 + 0.2 + w * 1.45 + k * 0.35;
        if (rt < b.end - 0.4) {{
          tl.fromTo(rp, {{ scale: 0.35, opacity: 0.9, svgOrigin: "300 242" }}, {{ scale: 1.45, opacity: 0.08, duration: 1.35, ease: "power2.out" }}, rt);
        }}
      }});
    }}
  }}
}});

window.__seek = (sec) => {{ tl.seek(sec, false); }};
window.__seek(0);
"""

    (out_dir / "styles.css").write_text(css, encoding="utf-8")
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")
    (out_dir / "timeline.js").write_text(timeline_js, encoding="utf-8")
    return out_dir / "index.html", sfx_cues

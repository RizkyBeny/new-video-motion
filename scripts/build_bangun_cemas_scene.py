"""Build the Light Mode Continuous/Chaining Motion 9:16 scene for 'Bangun Tidur Langsung Cemas'."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path("scenes/bangun-tidur-cemas")


def _wrap_words(text: str, start_t: float, end_t: float) -> str:
    """Wrap words in <span class='kw' data-t='...'> for word-by-word kinetic reveal."""
    tokens = text.split()
    n = max(1, len(tokens))
    span_dur = max(0.4, end_t - start_t)
    parts = []
    for i, tok in enumerate(tokens):
        t = start_t + (i / n) * span_dur
        parts.append(f'<span class="kw" data-t="{t:.2f}">{tok}</span>')
    return " ".join(parts)


CSS = """@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;1,600;1,700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
  --bg-top: #E9E6DD;
  --bg-mid: #F2EFE6;
  --bg-bot: #F7F3E8;
  --navy: #1A2438;
  --navy-soft: #2C3A52;
  --slate: #7E8A97;
  --gold: #9E813E;
  --gold-bright: #C59B38;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

html, body {
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background: var(--bg-mid);
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  color: var(--navy);
  -webkit-font-smoothing: antialiased;
}

#stage {
  position: relative;
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background: radial-gradient(circle at 50% 58%, #FAF7EE 0%, #F1EDE3 52%, #DFDCD2 100%);
}

#geo-wrap {
  position: absolute;
  inset: -240px;
  opacity: 0.052;
  pointer-events: none;
  z-index: 1;
}

#grain-layer {
  position: absolute;
  inset: 0;
  opacity: 0.04;
  pointer-events: none;
  z-index: 2;
  background-image: radial-gradient(rgba(26, 36, 56, 0.45) 0.8px, transparent 0.8px);
  background-size: 6px 6px;
}

#dust-layer {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 3;
}

.dust-mote {
  position: absolute;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(197, 155, 56, 0.9) 0%, rgba(197, 155, 56, 0) 70%);
}

#camera-rig {
  position: absolute;
  inset: 0;
  transform-origin: 50% 54%;
  z-index: 5;
}

#world-canvas {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 346px;
  height: 820px;
  z-index: 12;
  pointer-events: none;
}

.world-svg {
  width: 1080px;
  height: 820px;
  overflow: visible;
}

#ground-plane {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 346px;
  z-index: 14;
  pointer-events: none;
  background: linear-gradient(180deg, rgba(235, 230, 218, 0.78) 0%, rgba(226, 220, 207, 0.95) 100%);
  border-top: 1.5px solid rgba(158, 129, 62, 0.38);
}

#ground-sheen {
  position: absolute;
  top: 0;
  left: 16%;
  right: 16%;
  height: 90px;
  background: radial-gradient(ellipse at 50% 0%, rgba(255, 252, 244, 0.72) 0%, rgba(255, 252, 244, 0) 75%);
}

#stepper {
  position: absolute;
  left: 50%;
  bottom: 242px;
  transform: translateX(-50%);
  display: flex;
  align-items: center;
  z-index: 20;
  opacity: 0;
}

.step-node {
  position: relative;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  border: 1.8px solid rgba(158, 129, 62, 0.48);
  background: #F4F0E6;
  display: flex;
  align-items: center;
  justify-content: center;
}

.step-node-inner {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: rgba(158, 129, 62, 0.35);
}

.step-node.active {
  border-color: var(--gold);
  box-shadow: 0 0 0 6px rgba(158, 129, 62, 0.24);
}

.step-node.active .step-node-inner {
  width: 11px;
  height: 11px;
  background: var(--gold);
}

.step-node.done {
  border-color: var(--gold);
  background: var(--gold);
}

.step-node.done .step-node-inner {
  background: #FAF7EE;
}

.step-line {
  width: 96px;
  height: 1.5px;
  background: rgba(158, 129, 62, 0.35);
}

.step-line.done {
  background: var(--gold);
}

#watermark {
  position: absolute;
  bottom: 132px;
  left: 50%;
  transform: translateX(-50%);
  font-size: 23px;
  font-weight: 600;
  letter-spacing: 0.12em;
  color: rgba(26, 36, 56, 0.46);
  z-index: 25;
}

.text-beat {
  position: absolute;
  top: 215px;
  left: 84px;
  right: 84px;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  z-index: 18;
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
}

.pill-tag {
  display: inline-block;
  padding: 10px 26px;
  border-radius: 999px;
  border: 1.5px solid rgba(158, 129, 62, 0.45);
  background: rgba(255, 252, 245, 0.78);
  font-size: 20px;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: var(--gold);
  text-transform: uppercase;
  margin-bottom: 26px;
}

.headline {
  font-size: 62px;
  font-weight: 800;
  line-height: 1.18;
  letter-spacing: -0.02em;
  color: var(--navy);
  margin-bottom: 22px;
}

.gold-em {
  position: relative;
  display: inline-block;
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-weight: 700;
  font-size: 72px;
  color: var(--gold);
  padding: 0 6px;
}

.gold-underline {
  position: absolute;
  left: 4px;
  right: 4px;
  bottom: 4px;
  height: 3px;
  background: var(--gold);
  border-radius: 2px;
  transform-origin: left center;
}

.kinetic-sub {
  font-size: 33px;
  font-weight: 500;
  line-height: 1.5;
  color: var(--navy-soft);
  max-width: 820px;
}

.kw {
  display: inline-block;
  opacity: 0;
  transform: translateY(10px);
}
"""


def build() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    beats = [
        {"id": "beat_1", "start": 0.00, "end": 7.85, "step": 0, "zoom": 1.03, "panX": 0},
        {"id": "beat_2", "start": 7.85, "end": 18.10, "step": 1, "zoom": 1.05, "panX": -18},
        {"id": "beat_3", "start": 18.10, "end": 26.55, "step": 2, "zoom": 1.06, "panX": 14},
        {"id": "beat_4", "start": 26.55, "end": 33.20, "step": 3, "zoom": 1.04, "panX": 0},
        {"id": "beat_5", "start": 33.20, "end": 38.80, "step": 4, "zoom": 1.01, "panX": 0},
    ]

    sub_1 = _wrap_words("Belum ngapa-ngapain, tapi dada udah sesak duluan? Kamu nggak sendiri.", 1.50, 7.20)
    sub_2 = _wrap_words("Itu cemas sebelum harimu mulai. Jangan langsung buka HP, tarik nafas dulu.", 8.30, 17.50)
    sub_3 = _wrap_words("Ya Allah, tenangkan hatiku hari ini, lapangkan dadaku, dan cukupkan aku.", 18.40, 26.20)
    sub_4 = _wrap_words("Kalau pagi ini kamu juga bangun dengan rasa cemas.", 29.20, 32.80)
    sub_5 = _wrap_words("Biar kita saling doakan pagi ini, biar harimu lebih ringan.", 33.60, 37.30)

    geo_svg = """
    <div id="geo-wrap">
      <svg width="1560" height="2400" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <pattern id="islamicStar" width="180" height="180" patternUnits="userSpaceOnUse">
            <g fill="none" stroke="#1A2438" stroke-width="1.4">
              <rect x="45" y="45" width="90" height="90" />
              <rect x="45" y="45" width="90" height="90" transform="rotate(45 90 90)" />
              <circle cx="90" cy="90" r="64" stroke-dasharray="4 6" />
              <path d="M 0,90 L 26,90 M 154,90 L 180,90 M 90,0 L 90,26 M 90,154 L 90,180" />
            </g>
          </pattern>
        </defs>
        <rect width="1560" height="2400" fill="url(#islamicStar)" />
      </svg>
    </div>
    """

    mote_coords = [
        (160, 420, 8), (280, 780, 6), (840, 360, 9), (920, 690, 7),
        (190, 1180, 7), (760, 1080, 10), (420, 1290, 6), (650, 920, 8),
        (510, 520, 6), (890, 1250, 7), (120, 960, 8), (970, 510, 6),
    ]
    dust_html = "\n".join(
        f'<div class="dust-mote" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;"></div>'
        for x, y, s in mote_coords
    )

    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=1080, initial-scale=1.0" />
  <title>Bangun Tidur Langsung Cemas — @sisitenang</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <div id="stage">
    {geo_svg}
    <div id="grain-layer"></div>
    <div id="dust-layer">{dust_html}</div>

    <div id="camera-rig">
      <!-- TEXT BEATS -->
      <section id="beat_1" class="text-beat">
        <div class="pill-tag">1 MENIT TENANG</div>
        <h1 class="headline">
          Bangun tidur, dada<br/>
          udah <span class="gold-em">sesak<span class="gold-underline"></span></span> duluan?
        </h1>
        <p class="kinetic-sub">{sub_1}</p>
      </section>

      <section id="beat_2" class="text-beat">
        <div class="pill-tag">JANGAN BUKA HP</div>
        <h1 class="headline">Tarik <span class="gold-em">nafas<span class="gold-underline"></span></span><br/>dulu sebentar.</h1>
        <p class="kinetic-sub">{sub_2}</p>
      </section>

      <section id="beat_3" class="text-beat">
        <div class="pill-tag">DOA PAGI</div>
        <h1 class="headline">“Ya Allah, <span class="gold-em">tenangkan<span class="gold-underline"></span></span><br/>hatiku hari ini.”</h1>
        <p class="kinetic-sub">{sub_3}</p>
      </section>

      <section id="beat_4" class="text-beat">
        <div class="pill-tag">SALING DOAKAN</div>
        <h1 class="headline">Tulis <span class="gold-em">AAMIIN<span class="gold-underline"></span></span><br/>di kolom komentar.</h1>
        <p class="kinetic-sub">{sub_4}</p>
      </section>

      <section id="beat_5" class="text-beat">
        <div class="pill-tag">SAVE PENGINGAT</div>
        <h1 class="headline">Biar harimu<br/><span class="gold-em">lebih ringan<span class="gold-underline"></span></span>.</h1>
        <p class="kinetic-sub">{sub_5}</p>
      </section>

      <!-- PERSISTENT LIGHT MODE WORLD CANVAS -->
      <div id="world-canvas">
        <svg class="world-svg" viewBox="0 0 1080 820">
          <defs>
            <linearGradient id="navyCloak" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#1A2438"/>
              <stop offset="100%" stop-color="#293852"/>
            </linearGradient>
            <linearGradient id="goldGrad" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#D4AE52"/>
              <stop offset="100%" stop-color="#9E813E"/>
            </linearGradient>
            <radialGradient id="warmGlow" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stop-color="rgba(212,174,82,0.58)"/>
              <stop offset="55%" stop-color="rgba(212,174,82,0.18)"/>
              <stop offset="100%" stop-color="rgba(212,174,82,0)"/>
            </radialGradient>
            <linearGradient id="hillBack" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#C9CFD4"/>
              <stop offset="100%" stop-color="#E5E0D3"/>
            </linearGradient>
            <linearGradient id="hillMid" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#98A3AE"/>
              <stop offset="100%" stop-color="#D7D2C5"/>
            </linearGradient>
          </defs>

          <g id="hills-back">
            <path d="M -260,820 L -260,625 Q 60,545 380,615 T 1020,585 T 1420,610 L 1420,820 Z" fill="url(#hillBack)" opacity="0.7" />
          </g>
          <g id="hills-mid">
            <path d="M -260,820 L -260,680 Q 160,620 540,675 T 1340,655 L 1340,820 Z" fill="url(#hillMid)" opacity="0.5" />
          </g>

          <circle id="horizon-glow" cx="540" cy="540" r="260" fill="url(#warmGlow)" />

          <!-- BEAT 2: Dimmed Phone moving aside + Breathing Circle -->
          <g id="layer-breath" opacity="0">
            <circle id="breath-ring" cx="540" cy="610" r="145" fill="none" stroke="rgba(158,129,62,0.5)" stroke-width="2.2" stroke-dasharray="8 6" />
            <circle id="breath-aura" cx="540" cy="610" r="115" fill="url(#warmGlow)" />
            <g id="phone-away" transform="translate(760, 560)">
              <rect x="-26" y="-44" width="52" height="88" rx="10" fill="#FAF7EE" stroke="#7E8A97" stroke-width="2.2" />
              <line x1="-36" y1="-36" x2="36" y2="36" stroke="#9E813E" stroke-width="2.5" stroke-linecap="round" />
            </g>
          </g>

          <!-- BEAT 3: 8-point Star & Calm Ripples -->
          <g id="layer-calm" opacity="0">
            <g id="calm-star" transform="translate(540, 560)" opacity="0.22">
              <rect x="-150" y="-150" width="300" height="300" fill="none" stroke="#9E813E" stroke-width="2" />
              <rect x="-150" y="-150" width="300" height="300" fill="none" stroke="#9E813E" stroke-width="2" transform="rotate(45)" />
            </g>
            <circle id="calm-ring-1" cx="540" cy="660" r="130" fill="none" stroke="rgba(197,155,56,0.55)" stroke-width="2" />
            <circle id="calm-ring-2" cx="540" cy="660" r="200" fill="none" stroke="rgba(197,155,56,0.35)" stroke-width="1.8" />
          </g>

          <!-- PERSISTENT HERO CHARACTER -->
          <g id="hero-char" transform="translate(540, 812)">
            <ellipse id="char-shadow" cx="0" cy="0" rx="58" ry="10" fill="rgba(26,36,56,0.16)" />
            <g id="char-body">
              <path d="M -38,-4 C -34,-75 -26,-150 -16,-196 C -6,-214 14,-214 22,-196 C 32,-146 38,-72 42,-4 Q 0,8 -38,-4 Z" fill="url(#navyCloak)" />
              <circle cx="3" cy="-232" r="24" fill="#1A2438" />
              <path id="scarf-tail" d="M -8,-204 C -42,-206 -76,-192 -102,-176 C -78,-178 -44,-184 -10,-190 Z" fill="url(#goldGrad)" />
              <path d="M -14,-208 Q 4,-196 20,-206 Q 16,-190 -10,-190 Z" fill="#B59449" />
              <g id="char-heart" transform="translate(8, -142)">
                <circle id="char-heart-aura" cx="0" cy="0" r="24" fill="rgba(197,155,56,0.28)" />
                <path d="M 0,10 C -12,2 -14,-8 -7,-12 C -2,-15 0,-9 0,-9 C 0,-9 2,-15 7,-12 C 14,-8 12,2 0,10 Z" fill="#C59B38" />
              </g>
            </g>
          </g>

          <!-- BEAT 4: AAMIIN Heart & Badge -->
          <g id="layer-aamiin" opacity="0">
            <circle cx="540" cy="510" r="250" fill="url(#warmGlow)" />
            <g id="big-heart" transform="translate(540, 500) scale(2.2)">
              <path d="M 0,18 C -24,4 -28,-16 -14,-24 C -4,-30 0,-18 0,-18 C 0,-18 4,-30 14,-24 C 28,-16 24,4 0,18 Z" fill="url(#goldGrad)" />
            </g>
            <g transform="translate(540, 625)">
              <rect x="-110" y="-26" width="220" height="52" rx="26" fill="#FAF7EE" stroke="#9E813E" stroke-width="2" />
              <text x="0" y="8" text-anchor="middle" font-family="Plus Jakarta Sans, sans-serif" font-weight="800" font-size="24" letter-spacing="4" fill="#9E813E">AAMIIN 🤍</text>
            </g>
          </g>

          <!-- BEAT 5: Save Bookmark Badge -->
          <g id="layer-save" opacity="0">
            <circle cx="540" cy="500" r="230" fill="url(#warmGlow)" />
            <g transform="translate(540, 500)">
              <g id="save-badge">
                <circle cx="0" cy="0" r="98" fill="rgba(250,247,238,0.92)" stroke="#9E813E" stroke-width="2.2" />
                <path d="M -32,-42 L 32,-42 L 32,44 L 0,20 L -32,44 Z" fill="none" stroke="#9E813E" stroke-width="3.6" stroke-linejoin="round" />
                <path d="M 0,-18 C -10,-25 -12,-33 -6,-36 C -2,-38 0,-33 0,-33 C 0,-33 2,-38 6,-36 C 12,-33 10,-25 0,-18 Z" fill="#C59B38" transform="translate(0, 14)" />
              </g>
            </g>
          </g>
        </svg>
      </div>
    </div>

    <div id="stepper">
      <div class="step-node" data-step="1"><div class="step-node-inner"></div></div>
      <div class="step-line" data-line="1"></div>
      <div class="step-node" data-step="2"><div class="step-node-inner"></div></div>
      <div class="step-line" data-line="2"></div>
      <div class="step-node" data-step="3"><div class="step-node-inner"></div></div>
      <div class="step-line" data-line="3"></div>
      <div class="step-node" data-step="4"><div class="step-node-inner"></div></div>
    </div>

    <div id="ground-plane"><div id="ground-sheen"></div></div>
    <div id="watermark">@sisitenang</div>
  </div>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script src="timeline.js"></script>
</body>
</html>
"""

    js = f"""const BEATS = {json.dumps(beats)};
const TOTAL_DUR = 38.8;
const rigEl = document.getElementById("camera-rig");
const stepperEl = document.getElementById("stepper");
const tl = gsap.timeline({{ paused: true }});

// 1. CONTINUOUS GLOBAL LIVING MOTION
tl.fromTo("#geo-wrap", {{ x: 0, y: 0, rotation: 0 }}, {{ x: -60, y: -90, rotation: 3, duration: TOTAL_DUR, ease: "none" }}, 0);

document.querySelectorAll(".dust-mote").forEach((m, i) => {{
  const dy = -110 - (i % 4) * 40;
  const dx = (i % 2 === 0 ? 1 : -1) * (18 + (i % 3) * 12);
  tl.to(m, {{ y: dy, x: dx, opacity: 0.35 + (i % 3) * 0.25, duration: 9 + (i % 4) * 2, repeat: 4, yoyo: true, ease: "sine.inOut" }}, 0);
}});

tl.to("#char-body", {{ scaleY: 1.028, transformOrigin: "50% 100%", duration: 2.2, repeat: 16, yoyo: true, ease: "sine.inOut" }}, 0);
tl.fromTo("#scarf-tail", {{ skewX: 4, rotation: 3, transformOrigin: "right center" }}, {{ skewX: -12, rotation: -6, duration: 1.7, repeat: 21, yoyo: true, ease: "sine.inOut" }}, 0);
tl.fromTo("#char-heart-aura", {{ scale: 0.82, opacity: 0.25 }}, {{ scale: 1.45, opacity: 0.72, transformOrigin: "50% 50%", duration: 1.3, repeat: 28, yoyo: true, ease: "sine.inOut" }}, 0);
tl.to("#horizon-glow", {{ scale: 1.12, opacity: 0.9, transformOrigin: "50% 50%", duration: 3.2, repeat: 11, yoyo: true, ease: "sine.inOut" }}, 0);

function setStepper(stepNum, atTime) {{
  if (stepNum === 0) {{
    tl.set(stepperEl, {{ opacity: 0 }}, atTime);
    return;
  }}
  tl.to(stepperEl, {{ opacity: 1, duration: 0.4, ease: "power2.out" }}, atTime);
  document.querySelectorAll(".step-node").forEach((n) => {{
    const s = Number(n.dataset.step);
    tl.call(() => {{
      n.classList.remove("active", "done");
      if (stepNum >= 4 || s < stepNum) n.classList.add("done");
      else if (s === stepNum) n.classList.add("active");
    }}, [], atTime);
  }});
  document.querySelectorAll(".step-line").forEach((l) => {{
    const ln = Number(l.dataset.line);
    tl.call(() => {{
      l.classList.toggle("done", stepNum >= 4 || ln < stepNum);
    }}, [], atTime);
  }});
}}

// 2. CONTINUOUS TEXT BEAT CHAINING
BEATS.forEach((b, idx) => {{
  const el = document.getElementById(b.id);
  const dur = Math.max(0.8, b.end - b.start);

  tl.to(rigEl, {{ scale: b.zoom, duration: dur * 0.5, ease: "sine.inOut" }}, b.start);
  tl.to(rigEl, {{ scale: 1.01, duration: dur * 0.5, ease: "sine.inOut" }}, b.start + dur * 0.5);
  tl.to("#hills-back", {{ x: b.panX, duration: dur, ease: "sine.inOut" }}, b.start);
  tl.to("#hills-mid", {{ x: b.panX * 1.6, duration: dur, ease: "sine.inOut" }}, b.start);

  if (idx === 0) {{
    tl.set(el, {{ autoAlpha: 1, y: 0 }}, 0);
  }} else {{
    const prev = document.getElementById(BEATS[idx - 1].id);
    tl.to(prev, {{ autoAlpha: 0, y: -26, duration: 0.32, ease: "power2.in" }}, b.start - 0.35);
    tl.fromTo(el, {{ autoAlpha: 0, y: 26 }}, {{ autoAlpha: 1, y: 0, duration: 0.42, ease: "power3.out" }}, b.start);
  }}

  setStepper(b.step, b.start);

  const head = el.querySelector(".headline");
  if (head) {{
    tl.fromTo(head, {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, b.start + 0.12);
  }}
  const uline = el.querySelector(".gold-underline");
  if (uline) {{
    tl.fromTo(uline, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.45, ease: "power3.out" }}, b.start + 0.35);
  }}

  el.querySelectorAll(".kw").forEach((kw) => {{
    const wt = Math.max(b.start + 0.1, Number(kw.dataset.t || b.start));
    tl.to(kw, {{ opacity: 1, y: 0, duration: 0.24, ease: "power2.out" }}, wt);
  }});
}});

// 3. CONTINUOUS WORLD CHAINING
// Beat 2 (7.85s): Phone fades & drifts away while breathing circle expands calmly
tl.fromTo("#layer-breath", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.65 }}, 7.85);
tl.fromTo("#breath-ring", {{ scale: 0.72 }}, {{ scale: 1.25, transformOrigin: "50% 50%", duration: 3.0, repeat: 2, yoyo: true, ease: "sine.inOut" }}, 8.00);
tl.to("#phone-away", {{ x: 860, opacity: 0.25, duration: 3.5, ease: "power2.out" }}, 8.50);
tl.to("#layer-breath", {{ opacity: 0, duration: 0.5 }}, 17.60);

// Beat 3 (18.10s): 8-point star rotates & golden calm ripples expand
tl.fromTo("#layer-calm", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6 }}, 18.10);
tl.fromTo("#calm-star", {{ rotation: -15, scale: 0.88 }}, {{ rotation: 20, scale: 1.05, transformOrigin: "50% 50%", duration: 8.4, ease: "sine.inOut" }}, 18.10);
tl.fromTo("#calm-ring-1", {{ scale: 0.55, opacity: 0.75 }}, {{ scale: 1.6, opacity: 0, transformOrigin: "50% 50%", duration: 2.4, repeat: 2, ease: "power1.out" }}, 18.25);
tl.fromTo("#calm-ring-2", {{ scale: 0.65, opacity: 0.55 }}, {{ scale: 1.7, opacity: 0, transformOrigin: "50% 50%", duration: 2.8, repeat: 2, ease: "power1.out" }}, 18.75);
tl.to("#layer-calm", {{ opacity: 0, duration: 0.5 }}, 26.05);

// Beat 4 (26.55s): Character merges into Heart + AAMIIN badge
tl.to("#hero-char", {{ opacity: 0, scale: 0.7, duration: 0.5, ease: "power2.in" }}, 26.20);
tl.fromTo("#layer-aamiin", {{ opacity: 0, scale: 0.85, transformOrigin: "540px 540px" }}, {{ opacity: 1, scale: 1.0, duration: 0.6, ease: "back.out(1.5)" }}, 26.55);
tl.to("#big-heart", {{ scale: 2.38, duration: 1.2, repeat: 4, yoyo: true, ease: "sine.inOut" }}, 27.15);
tl.to("#layer-aamiin", {{ opacity: 0, scale: 0.8, transformOrigin: "540px 540px", duration: 0.45 }}, 32.75);

// Beat 5 (33.20s): Save Bookmark Badge floats dead-center
tl.fromTo("#layer-save", {{ opacity: 0, scale: 0.78, transformOrigin: "540px 500px" }}, {{ opacity: 1, scale: 1.0, duration: 0.6, ease: "back.out(1.5)" }}, 33.20);
tl.to("#layer-save", {{ y: -10, scale: 1.04, transformOrigin: "540px 500px", duration: 1.5, repeat: 2, yoyo: true, ease: "sine.inOut" }}, 33.85);

window.tl = tl;
window.__seek = (sec) => {{
  tl.seek(sec, false);
}};
"""

    (OUT_DIR / "styles.css").write_text(CSS, encoding="utf-8")
    (OUT_DIR / "index.html").write_text(html, encoding="utf-8")
    (OUT_DIR / "timeline.js").write_text(js, encoding="utf-8")
    print(f"Built Light Mode continuous-motion {OUT_DIR} ({len(beats)} beats, 38.8s)")


if __name__ == "__main__":
    build()

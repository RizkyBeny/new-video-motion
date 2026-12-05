"""Build the upgraded DeenHub-style 9:16 Light Mode scene with Continuous/Chaining Motion."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path("scenes/4-tanda-allah-cinta")
TS_PATH = Path("assets/projects/4-tanda-allah-cinta/timestamps.json")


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


CSS = """@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Cormorant+Garamond:ital,wght@0,600;1,600;1,700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
  --bg-top: #E9E6DD;
  --bg-mid: #F2EFE6;
  --bg-bot: #F7F3E8;
  --navy: #1A2438;
  --navy-soft: #2C3A52;
  --slate: #7E8A97;
  --slate-light: #BCC3C9;
  --sand: #E6DCC6;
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

/* Subtle Islamic 8-point geometric star tile pattern (animated continuously on tl) */
#geo-wrap {
  position: absolute;
  inset: -240px;
  opacity: 0.052;
  pointer-events: none;
  z-index: 1;
}

/* Paper grain overlay */
#grain-layer {
  position: absolute;
  inset: 0;
  opacity: 0.04;
  pointer-events: none;
  z-index: 2;
  background-image: radial-gradient(rgba(26, 36, 56, 0.45) 0.8px, transparent 0.8px);
  background-size: 6px 6px;
}

/* Floating antique-gold dust motes */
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

/* Camera rig */
#camera-rig {
  position: absolute;
  inset: 0;
  transform-origin: 50% 54%;
  z-index: 5;
}

/* Persistent World Illustration Canvas (Continuous/Chaining) */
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

/* Clean horizontal ground plane at ~18% from bottom */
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

/* Persistent 4-node horizontal progress stepper */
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

/* Watermark */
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

/* Text beat overlays */
.text-beat {
  position: absolute;
  top: 205px;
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

.num-badge-slot {
  width: 68px;
  height: 68px;
  margin-bottom: 22px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.hero-numeral {
  width: 68px;
  height: 68px;
  border-radius: 50%;
  border: 1.8px solid var(--gold);
  background: rgba(250, 247, 238, 0.94);
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-weight: 700;
  font-size: 40px;
  color: var(--gold);
  box-shadow: 0 12px 32px rgba(158, 129, 62, 0.16);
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
  font-size: 32px;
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

.arabic-verse {
  margin-top: 22px;
  font-family: 'Amiri', serif;
  font-size: 54px;
  font-weight: 700;
  color: var(--gold);
  direction: rtl;
  line-height: 1.45;
  opacity: 0;
}

.citation-box {
  margin-top: 20px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
  opacity: 0;
}

.citation-rule {
  width: 90px;
  height: 1.5px;
  background: rgba(158, 129, 62, 0.55);
}

.citation-text {
  font-size: 20px;
  font-weight: 700;
  letter-spacing: 0.18em;
  color: var(--gold);
  text-transform: uppercase;
}
"""


def build() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    beats = [
        {"id": "beat_1", "start": 0.00, "end": 7.05, "step": 0, "zoom": 1.03, "panX": 0},
        {"id": "beat_2", "start": 7.05, "end": 23.60, "step": 1, "zoom": 1.06, "panX": -18},
        {"id": "beat_3", "start": 23.60, "end": 36.30, "step": 2, "zoom": 1.04, "panX": 22},
        {"id": "beat_4", "start": 36.30, "end": 48.10, "step": 3, "zoom": 1.06, "panX": -14},
        {"id": "beat_5", "start": 48.10, "end": 59.55, "step": 4, "zoom": 1.05, "panX": 14},
        {"id": "beat_6", "start": 59.55, "end": 68.55, "step": 5, "zoom": 1.03, "panX": 0},
        {"id": "beat_7", "start": 68.55, "end": 75.80, "step": 5, "zoom": 1.01, "panX": 0},
    ]

    sub_1 = _wrap_words("Bisa jadi ini empat tanda Allah justru lagi sayang sama kamu.", 2.15, 6.20)
    sub_2 = _wrap_words("Saat Allah mencintai suatu kaum, Dia menguji mereka untuk menaikkan derajatnya.", 9.80, 22.80)
    sub_3 = _wrap_words("Tiba-tiba hatimu rindu sholat malam, sedekah, atau dzikir lebih lama.", 26.80, 35.60)
    sub_4 = _wrap_words("Allah menjadikan hati orang-orang baik ikut menyayangimu dan mendoakanmu.", 39.60, 47.20)
    sub_5 = _wrap_words("Meski sempat jatuh, hatimu selalu gelisah sampai kembali bertaubat.", 51.00, 58.90)
    sub_6 = _wrap_words("Ujian, rindu ibadah, doa orang baik, dan taubat—semua cara Allah memelukmu.", 61.60, 67.80)
    sub_7 = _wrap_words("Biar saat hatimu mulai lelah, kamu ingat Allah nggak pernah menjauh.", 69.50, 74.30)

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
        (330, 1050, 7), (710, 620, 6), (480, 880, 8), (620, 1220, 7),
    ]
    dust_html = "\n".join(
        f'<div class="dust-mote" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;"></div>'
        for x, y, s in mote_coords
    )

    rain_lines = "\n".join(
        f'<line class="rain-streak" x1="{290 + i * 36}" y1="{170 + (i % 3) * 45}" x2="{268 + i * 36}" y2="{240 + (i % 3) * 45}" stroke="#6E8299" stroke-width="2.4" stroke-linecap="round" opacity="0.6" />'
        for i in range(14)
    )

    html = f"""<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=1080, initial-scale=1.0" />
  <title>4 Tanda Allah Sedang Mencintaimu — @sisitenang</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <div id="stage">
    {geo_svg}
    <div id="grain-layer"></div>
    <div id="dust-layer">{dust_html}</div>

    <div id="camera-rig">
      <!-- TEXT BEATS (Top Zone) -->
      <section id="beat_1" class="text-beat">
        <div class="pill-tag">1 MENIT TENANG</div>
        <h1 class="headline">
          Hidupmu terasa berat?<br/>
          Ini tanda Allah <span class="gold-em">sayang<span class="gold-underline"></span></span>
        </h1>
        <p class="kinetic-sub">{sub_1}</p>
      </section>

      <section id="beat_2" class="text-beat">
        <div class="num-badge-slot"><div class="hero-numeral">1</div></div>
        <h1 class="headline">Dia <span class="gold-em">mengujimu<span class="gold-underline"></span></span>.</h1>
        <p class="kinetic-sub">{sub_2}</p>
        <div class="citation-box">
          <div class="citation-rule"></div>
          <div class="citation-text">HR. TIRMIDZI 2396 · HASAN</div>
        </div>
      </section>

      <section id="beat_3" class="text-beat">
        <div class="num-badge-slot"><div class="hero-numeral">2</div></div>
        <h1 class="headline">Dia menarikmu ke ibadah <span class="gold-em">ekstra.<span class="gold-underline"></span></span></h1>
        <p class="kinetic-sub">{sub_3}</p>
        <div class="citation-box">
          <div class="citation-rule"></div>
          <div class="citation-text">HADITS QUDSI · SHAHIH BUKHARI</div>
        </div>
      </section>

      <section id="beat_4" class="text-beat">
        <div class="num-badge-slot"><div class="hero-numeral">3</div></div>
        <h1 class="headline">Dia menaruh <span class="gold-em">penerimaan<span class="gold-underline"></span></span> di bumi.</h1>
        <p class="kinetic-sub">{sub_4}</p>
        <div class="citation-box">
          <div class="citation-rule"></div>
          <div class="citation-text">HR. BUKHARI & MUSLIM</div>
        </div>
      </section>

      <section id="beat_5" class="text-beat">
        <div class="num-badge-slot"><div class="hero-numeral">4</div></div>
        <h1 class="headline">Kamu terus <span class="gold-em">kembali<span class="gold-underline"></span></span>.</h1>
        <p class="kinetic-sub">{sub_5}</p>
        <div class="arabic-verse">إِنَّ اللَّهَ يُحِبُّ التَّوَّابِينَ</div>
        <div class="citation-box">
          <div class="citation-rule"></div>
          <div class="citation-text">QS. AL-BAQARAH 2:222</div>
        </div>
      </section>

      <section id="beat_6" class="text-beat">
        <div class="pill-tag">RENUNGAN</div>
        <h1 class="headline">Tahan <span class="gold-em">sebentar<span class="gold-underline"></span></span> ya...</h1>
        <p class="kinetic-sub">{sub_6}</p>
      </section>

      <section id="beat_7" class="text-beat">
        <div class="pill-tag">SIMPAN PENGINGAT INI</div>
        <h1 class="headline"><span class="gold-em">Save<span class="gold-underline"></span></span> untuk hari<br/>yang terasa berat.</h1>
        <p class="kinetic-sub">{sub_7}</p>
      </section>

      <!-- PERSISTENT CONTINUOUS WORLD CANVAS -->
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
            <linearGradient id="stormCloud" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#223047"/>
              <stop offset="100%" stop-color="#45556E"/>
            </linearGradient>
          </defs>

          <!-- Continuous parallax hills (wide for panning) -->
          <g id="hills-back">
            <path d="M -260,820 L -260,625 Q 60,545 380,615 T 1020,585 T 1420,610 L 1420,820 Z" fill="url(#hillBack)" opacity="0.7" />
          </g>
          <g id="hills-mid">
            <path d="M -260,820 L -260,680 Q 160,620 540,675 T 1340,655 L 1340,820 Z" fill="url(#hillMid)" opacity="0.5" />
          </g>

          <!-- Central horizon warm glow -->
          <circle id="horizon-glow" cx="540" cy="540" r="260" fill="url(#warmGlow)" />

          <!-- SCENE 2 LAYER: Storm Cloud & Rain -->
          <g id="layer-storm" opacity="0">
            <g id="storm-cloud-body">
              <path d="M 320,170 C 320,120 385,102 428,126 C 462,78 565,75 606,122 C 660,102 742,126 742,180 C 776,192 780,240 735,246 L 325,246 C 280,242 282,184 320,170 Z" fill="url(#stormCloud)" opacity="0.94" />
            </g>
            <g id="rain-layer">{rain_lines}</g>
            <ellipse id="puddle-ring" cx="540" cy="816" rx="145" ry="9" fill="rgba(110,130,153,0.3)" />
          </g>

          <!-- SCENE 3 LAYER: Steps & Mihrab -->
          <g id="layer-steps" opacity="0">
            <g id="mihrab-door" transform="translate(650, 340)">
              <circle cx="95" cy="110" r="205" fill="url(#warmGlow)" id="mihrab-pulse" />
              <path d="M 30,220 L 30,90 C 30,25 160,25 160,90 L 160,220 Z" fill="#FBF7EA" stroke="#9E813E" stroke-width="2.5" />
              <path d="M 46,220 L 46,96 C 46,45 144,45 144,96 L 144,220 Z" fill="url(#warmGlow)" />
            </g>
            <g id="steps-stack" fill="#E5DAC1" stroke="rgba(158,129,62,0.38)" stroke-width="1.5">
              <rect class="step-bar" x="290" y="762" width="520" height="48" rx="4" />
              <rect class="step-bar" x="370" y="714" width="440" height="48" rx="4" />
              <rect class="step-bar" x="450" y="666" width="360" height="48" rx="4" />
              <rect class="step-bar" x="530" y="618" width="280" height="48" rx="4" />
              <rect class="step-bar" x="610" y="570" width="200" height="48" rx="4" />
            </g>
            <path id="tether-line" d="M 485,515 Q 600,468 725,452" fill="none" stroke="rgba(197,155,56,0.55)" stroke-width="2.4" stroke-dasharray="7 7" />
          </g>

          <!-- SCENE 4 LAYER: Acceptance Crowd & Ripples -->
          <g id="layer-crowd" opacity="0">
            <g id="crowd-left">
              <path d="M 275,812 C 278,747 288,692 296,667 C 304,654 320,654 328,667 C 336,692 344,747 348,812 Z" fill="#8B96A3" />
              <circle cx="312" cy="640" r="18" fill="#8B96A3" />
              <path d="M 380,812 C 384,757 392,712 398,692 C 405,680 418,680 424,692 C 430,712 436,757 440,812 Z" fill="#9BA5B0" />
              <circle cx="411" cy="668" r="15" fill="#9BA5B0" />
            </g>
            <g id="crowd-right">
              <path d="M 730,812 C 734,747 744,692 752,667 C 760,654 776,654 784,667 C 792,692 800,747 804,812 Z" fill="#8B96A3" />
              <circle cx="768" cy="640" r="18" fill="#8B96A3" />
              <path d="M 642,812 C 646,757 654,712 660,692 C 666,680 679,680 685,692 C 691,712 697,757 701,812 Z" fill="#9BA5B0" />
              <circle cx="672" cy="668" r="15" fill="#9BA5B0" />
            </g>
            <circle id="accept-ring-1" cx="540" cy="665" r="135" fill="none" stroke="rgba(197,155,56,0.52)" stroke-width="2" />
            <circle id="accept-ring-2" cx="540" cy="665" r="205" fill="none" stroke="rgba(197,155,56,0.32)" stroke-width="1.8" />
          </g>

          <!-- SCENE 5 LAYER: Geometric Star & Return Loop -->
          <g id="layer-return" opacity="0">
            <g id="big-star" transform="translate(540, 595)" opacity="0.22">
              <rect x="-145" y="-145" width="290" height="290" fill="none" stroke="#9E813E" stroke-width="2.2" />
              <rect x="-145" y="-145" width="290" height="290" fill="none" stroke="#9E813E" stroke-width="2.2" transform="rotate(45)" />
            </g>
            <path id="return-loop" d="M 540,745 C 320,745 310,470 540,470 C 770,470 760,745 568,745" fill="none" stroke="#B59449" stroke-width="3" stroke-linecap="round" />
            <polygon id="return-arrow" points="568,737 549,745 568,753" fill="#B59449" />
          </g>

          <!-- PERSISTENT HERO CHARACTER (Moves & breathes across Scenes 1-5) -->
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

          <!-- SCENE 6 LAYER: Central Heart & 4 Orbiting Icons -->
          <g id="layer-orbit" opacity="0">
            <circle cx="540" cy="500" r="250" fill="url(#warmGlow)" />
            <circle cx="540" cy="500" r="185" fill="none" stroke="rgba(158,129,62,0.35)" stroke-width="1.5" stroke-dasharray="6 8" />
            <g id="big-heart" transform="translate(540, 500) scale(2.2)">
              <path d="M 0,18 C -24,4 -28,-16 -14,-24 C -4,-30 0,-18 0,-18 C 0,-18 4,-30 14,-24 C 28,-16 24,4 0,18 Z" fill="url(#goldGrad)" />
            </g>
            <g id="orbit-ring">
              <g class="orbit-item" transform="translate(540, 315)">
                <circle cx="0" cy="0" r="34" fill="#FAF7EE" stroke="#9E813E" stroke-width="2" />
                <path d="M -14,6 L 14,6 C 18,6 18,-2 12,-4 C 10,-12 -4,-12 -8,-4 C -16,-4 -18,6 -14,6 Z" fill="#1A2438" />
              </g>
              <g class="orbit-item" transform="translate(725, 500)">
                <circle cx="0" cy="0" r="34" fill="#FAF7EE" stroke="#9E813E" stroke-width="2" />
                <path d="M -14,12 L -4,12 L -4,4 L 4,4 L 4,-4 L 14,-4 L 14,-12" fill="none" stroke="#1A2438" stroke-width="2.5" stroke-linecap="round" />
              </g>
              <g class="orbit-item" transform="translate(540, 685)">
                <circle cx="0" cy="0" r="34" fill="#FAF7EE" stroke="#9E813E" stroke-width="2" />
                <circle cx="0" cy="-7" r="6" fill="#1A2438" />
                <path d="M -12,12 C -12,4 12,4 12,12" fill="#1A2438" />
              </g>
              <g class="orbit-item" transform="translate(355, 500)">
                <circle cx="0" cy="0" r="34" fill="#FAF7EE" stroke="#9E813E" stroke-width="2" />
                <path d="M -10,-4 A 11,11 0 1,1 -6,9" fill="none" stroke="#1A2438" stroke-width="2.5" stroke-linecap="round" />
                <polygon points="-11,5 -6,13 -1,7" fill="#1A2438" />
              </g>
            </g>
          </g>

          <!-- SCENE 7 LAYER: Save Bookmark Badge -->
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

    <!-- Persistent 4-node horizontal progress stepper -->
    <div id="stepper">
      <div class="step-node" data-step="1"><div class="step-node-inner"></div></div>
      <div class="step-line" data-line="1"></div>
      <div class="step-node" data-step="2"><div class="step-node-inner"></div></div>
      <div class="step-line" data-line="2"></div>
      <div class="step-node" data-step="3"><div class="step-node-inner"></div></div>
      <div class="step-line" data-line="3"></div>
      <div class="step-node" data-step="4"><div class="step-node-inner"></div></div>
    </div>

    <!-- Clean reflective floor plane -->
    <div id="ground-plane"><div id="ground-sheen"></div></div>
    <div id="watermark">@sisitenang</div>
  </div>

  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script src="timeline.js"></script>
</body>
</html>
"""

    js = f"""const BEATS = {json.dumps(beats)};
const TOTAL_DUR = 75.8;
const rigEl = document.getElementById("camera-rig");
const stepperEl = document.getElementById("stepper");
const tl = gsap.timeline({{ paused: true }});

// 1. CONTINUOUS GLOBAL LIVING MOTION (All deterministically attached to tl!)
// Geometric pattern slow drift
tl.fromTo("#geo-wrap", {{ x: 0, y: 0, rotation: 0 }}, {{ x: -90, y: -140, rotation: 4, duration: TOTAL_DUR, ease: "none" }}, 0);

// Dust motes rising & drifting continuously
document.querySelectorAll(".dust-mote").forEach((m, i) => {{
  const dy = -140 - (i % 4) * 55;
  const dx = (i % 2 === 0 ? 1 : -1) * (24 + (i % 3) * 14);
  tl.to(m, {{ y: dy, x: dx, opacity: 0.35 + (i % 3) * 0.25, duration: 12 + (i % 5) * 3, repeat: 6, yoyo: true, ease: "sine.inOut" }}, 0);
}});

// Hero character continuous breathing, scarf flutter & heart pulse
tl.to("#char-body", {{ scaleY: 1.028, transformOrigin: "50% 100%", duration: 2.4, repeat: 31, yoyo: true, ease: "sine.inOut" }}, 0);
tl.fromTo("#scarf-tail", {{ skewX: 4, rotation: 3, transformOrigin: "right center" }}, {{ skewX: -12, rotation: -6, duration: 1.8, repeat: 41, yoyo: true, ease: "sine.inOut" }}, 0);
tl.fromTo("#char-heart-aura", {{ scale: 0.82, opacity: 0.25 }}, {{ scale: 1.45, opacity: 0.72, transformOrigin: "50% 50%", duration: 1.4, repeat: 53, yoyo: true, ease: "sine.inOut" }}, 0);
tl.to("#horizon-glow", {{ scale: 1.12, opacity: 0.9, transformOrigin: "50% 50%", duration: 3.5, repeat: 21, yoyo: true, ease: "sine.inOut" }}, 0);

function setStepper(stepNum, atTime) {{
  if (stepNum === 0) {{
    tl.set(stepperEl, {{ opacity: 0 }}, atTime);
    return;
  }}
  tl.to(stepperEl, {{ opacity: 1, duration: 0.45, ease: "power2.out" }}, atTime);
  document.querySelectorAll(".step-node").forEach((n) => {{
    const s = Number(n.dataset.step);
    tl.call(() => {{
      n.classList.remove("active", "done");
      if (stepNum >= 5 || s < stepNum) n.classList.add("done");
      else if (s === stepNum) n.classList.add("active");
    }}, [], atTime);
  }});
  document.querySelectorAll(".step-line").forEach((l) => {{
    const ln = Number(l.dataset.line);
    tl.call(() => {{
      l.classList.toggle("done", stepNum >= 5 || ln < stepNum);
    }}, [], atTime);
  }});
}}

// 2. CONTINUOUS TEXT BEAT CHAINING
BEATS.forEach((b, idx) => {{
  const el = document.getElementById(b.id);
  const dur = Math.max(0.8, b.end - b.start);

  // Camera breath + gentle horizontal parallax pan
  tl.to(rigEl, {{ scale: b.zoom, duration: dur * 0.5, ease: "sine.inOut" }}, b.start);
  tl.to(rigEl, {{ scale: 1.01, duration: dur * 0.5, ease: "sine.inOut" }}, b.start + dur * 0.5);
  tl.to("#hills-back", {{ x: b.panX, duration: dur, ease: "sine.inOut" }}, b.start);
  tl.to("#hills-mid", {{ x: b.panX * 1.6, duration: dur, ease: "sine.inOut" }}, b.start);

  if (idx === 0) {{
    tl.set(el, {{ autoAlpha: 1, y: 0 }}, 0);
  }} else {{
    const prev = document.getElementById(BEATS[idx - 1].id);
    tl.to(prev, {{ autoAlpha: 0, y: -26, duration: 0.35, ease: "power2.in" }}, b.start - 0.38);
    tl.fromTo(el, {{ autoAlpha: 0, y: 26 }}, {{ autoAlpha: 1, y: 0, duration: 0.45, ease: "power3.out" }}, b.start);
  }}

  setStepper(b.step, b.start);

  const heroNum = el.querySelector(".hero-numeral");
  if (heroNum) {{
    tl.fromTo(
      heroNum,
      {{ scale: 2.35, y: 310, opacity: 0 }},
      {{ scale: 2.35, y: 310, opacity: 1, duration: 0.45, ease: "power3.out" }},
      b.start + 0.05
    );
    tl.to(heroNum, {{ scale: 1.0, y: 0, duration: 0.72, ease: "power3.inOut" }}, b.start + 0.85);
  }}

  const head = el.querySelector(".headline");
  const textDelay = heroNum ? 1.15 : 0.15;
  if (head) {{
    tl.fromTo(head, {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, b.start + textDelay);
  }}
  const uline = el.querySelector(".gold-underline");
  if (uline) {{
    tl.fromTo(uline, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power3.out" }}, b.start + textDelay + 0.25);
  }}

  el.querySelectorAll(".kw").forEach((kw) => {{
    const wt = Math.max(b.start + 0.1, Number(kw.dataset.t || b.start));
    tl.to(kw, {{ opacity: 1, y: 0, duration: 0.26, ease: "power2.out" }}, wt);
  }});

  const arabic = el.querySelector(".arabic-verse");
  if (arabic) tl.to(arabic, {{ opacity: 1, duration: 0.65, ease: "power2.out" }}, b.start + 4.8);
  const cite = el.querySelector(".citation-box");
  if (cite) tl.to(cite, {{ opacity: 1, duration: 0.55, ease: "power2.out" }}, b.start + textDelay + 0.9);
}});

// 3. CONTINUOUS WORLD CHAINING (Morphing Props & Character Across Beats)
// Beat 1 -> Beat 2 (7.05s): Storm cloud descends & drifts; rain falls continuously; puddle ripples
tl.fromTo("#layer-storm", {{ opacity: 0, y: -60 }}, {{ opacity: 1, y: 0, duration: 0.9, ease: "power3.out" }}, 7.05);
tl.to("#storm-cloud-body", {{ x: 18, y: 6, duration: 4.0, repeat: 3, yoyo: true, ease: "sine.inOut" }}, 7.05);
tl.fromTo(".rain-streak", {{ y: -25, x: 10 }}, {{ y: 270, x: -100, duration: 1.15, repeat: 14, ease: "none" }}, 7.05);
tl.fromTo("#puddle-ring", {{ scaleX: 0.85, opacity: 0.2 }}, {{ scaleX: 1.15, opacity: 0.48, transformOrigin: "50% 50%", duration: 1.2, repeat: 13, yoyo: true, ease: "sine.inOut" }}, 7.05);
tl.to("#layer-storm", {{ opacity: 0, y: -70, duration: 0.65, ease: "power2.in" }}, 23.15);

// Beat 2 -> Beat 3 (23.60s): Steps cascade up; Character walks up onto step 2; Mihrab glows & pulses
tl.fromTo("#layer-steps", {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.75, ease: "power3.out" }}, 23.60);
tl.fromTo(".step-bar", {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, stagger: 0.08, duration: 0.5, ease: "power2.out" }}, 23.60);
tl.to("#hero-char", {{ x: 445, y: 714, scale: 0.92, duration: 1.35, ease: "power2.inOut" }}, 23.70);
tl.to("#hero-char", {{ x: 525, y: 666, duration: 4.5, ease: "sine.inOut" }}, 26.50);
tl.to("#mihrab-pulse", {{ scale: 1.18, opacity: 0.95, transformOrigin: "50% 50%", duration: 1.8, repeat: 6, yoyo: true, ease: "sine.inOut" }}, 23.60);
tl.to("#tether-line", {{ strokeDashoffset: -120, duration: 12.5, ease: "none" }}, 23.60);
tl.to("#layer-steps", {{ opacity: 0, y: 60, duration: 0.6, ease: "power2.in" }}, 35.80);

// Beat 3 -> Beat 4 (36.30s): Character returns center; Crowd glides in; Acceptance ripples expand
tl.to("#hero-char", {{ x: 540, y: 812, scale: 1.0, duration: 0.95, ease: "power3.inOut" }}, 36.15);
tl.fromTo("#layer-crowd", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "power2.out" }}, 36.35);
tl.fromTo("#crowd-left", {{ x: -75, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.9, ease: "power3.out" }}, 36.40);
tl.fromTo("#crowd-right", {{ x: 75, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.9, ease: "power3.out" }}, 36.40);
tl.fromTo("#accept-ring-1", {{ scale: 0.55, opacity: 0.75 }}, {{ scale: 1.55, opacity: 0, transformOrigin: "50% 50%", duration: 2.4, repeat: 4, ease: "power1.out" }}, 36.60);
tl.fromTo("#accept-ring-2", {{ scale: 0.65, opacity: 0.55 }}, {{ scale: 1.65, opacity: 0, transformOrigin: "50% 50%", duration: 2.8, repeat: 3, ease: "power1.out" }}, 37.20);
tl.to("#layer-crowd", {{ opacity: 0, duration: 0.55, ease: "power2.in" }}, 47.65);

// Beat 4 -> Beat 5 (48.10s): Geometric star spins slowly; Return loop draws & pulses
tl.fromTo("#layer-return", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.65, ease: "power2.out" }}, 48.10);
tl.fromTo("#big-star", {{ rotation: -20, scale: 0.85 }}, {{ rotation: 25, scale: 1.05, transformOrigin: "50% 50%", duration: 11.4, ease: "sine.inOut" }}, 48.10);
const loopPath = document.getElementById("return-loop");
const loopLen = loopPath && typeof loopPath.getTotalLength === "function" ? loopPath.getTotalLength() + 10 : 950;
tl.set("#return-loop", {{ strokeDasharray: loopLen, strokeDashoffset: loopLen }}, 48.10);
tl.to("#return-loop", {{ strokeDashoffset: 0, duration: 2.4, ease: "power2.inOut" }}, 49.00);
tl.fromTo("#return-arrow", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1.0, transformOrigin: "50% 50%", duration: 0.4, ease: "back.out(2)" }}, 51.20);
tl.to("#layer-return", {{ opacity: 0, scale: 0.92, transformOrigin: "540px 595px", duration: 0.55, ease: "power2.in" }}, 59.05);

// Beat 5 -> Beat 6 (59.55s): Character fades into central glowing Heart + 4 icons orbit 110 deg!
tl.to("#hero-char", {{ opacity: 0, scale: 0.65, y: 760, duration: 0.65, ease: "power2.in" }}, 59.25);
tl.fromTo("#layer-orbit", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "power2.out" }}, 59.55);
tl.fromTo("#big-heart", {{ scale: 0.6 }}, {{ scale: 2.35, duration: 0.8, ease: "back.out(1.6)" }}, 59.60);
tl.to("#big-heart", {{ scale: 2.15, duration: 1.4, repeat: 5, yoyo: true, ease: "sine.inOut" }}, 60.40);
tl.fromTo(".orbit-item", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, stagger: 0.12, duration: 0.5, ease: "back.out(1.7)" }}, 59.85);
tl.fromTo("#orbit-ring", {{ rotation: 0 }}, {{ rotation: 115, svgOrigin: "540 500", duration: 9.0, ease: "none" }}, 59.55);
tl.to("#layer-orbit", {{ opacity: 0, scale: 0.75, transformOrigin: "540px 500px", duration: 0.55, ease: "power2.in" }}, 68.05);

// Beat 6 -> Beat 7 (68.55s): Save Bookmark Badge floats & pulses gently
tl.fromTo("#layer-save", {{ opacity: 0, scale: 0.78, transformOrigin: "540px 500px" }}, {{ opacity: 1, scale: 1.0, duration: 0.65, ease: "back.out(1.5)" }}, 68.55);
tl.to("#layer-save", {{ y: -14, scale: 1.05, transformOrigin: "540px 500px", duration: 1.6, repeat: 4, yoyo: true, ease: "sine.inOut" }}, 69.20);

window.tl = tl;
window.__seek = (sec) => {{
  tl.seek(sec, false);
}};
"""

    (OUT_DIR / "styles.css").write_text(CSS, encoding="utf-8")
    (OUT_DIR / "index.html").write_text(html, encoding="utf-8")
    (OUT_DIR / "timeline.js").write_text(js, encoding="utf-8")
    print(f"Built continuous-motion {OUT_DIR} ({len(beats)} beats, {TOTAL_DUR if 'TOTAL_DUR' in locals() else 75.8}s)")


if __name__ == "__main__":
    build()

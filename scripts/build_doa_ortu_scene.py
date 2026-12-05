"""Build the Dark Mode Continuous/Chaining Motion 9:16 scene for 'Doa Orang Tua (QS. Al-Isra: 24)'."""

from __future__ import annotations

import json
from pathlib import Path

OUT_DIR = Path("scenes/doa-orang-tua-isra24")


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
  --bg-deep: #070C15;
  --bg-mid: #0E1728;
  --bg-glow: #1B2A45;
  --ivory: #F4EFE6;
  --ivory-soft: #C8D1E0;
  --gold: #D4AE52;
  --gold-dim: rgba(212, 174, 82, 0.38);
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
  background: var(--bg-deep);
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  color: var(--ivory);
  -webkit-font-smoothing: antialiased;
}

#stage {
  position: relative;
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background: radial-gradient(circle at 50% 58%, #1C2B46 0%, #0E1728 52%, #060A12 100%);
}

/* Subtle Islamic 8-point geometric star tile pattern in gold */
#geo-wrap {
  position: absolute;
  inset: -240px;
  opacity: 0.06;
  pointer-events: none;
  z-index: 1;
}

/* Subtle dark grain */
#grain-layer {
  position: absolute;
  inset: 0;
  opacity: 0.05;
  pointer-events: none;
  z-index: 2;
  background-image: radial-gradient(rgba(244, 239, 230, 0.45) 0.7px, transparent 0.7px);
  background-size: 6px 6px;
}

/* Floating luminous gold dust motes */
#dust-layer {
  position: absolute;
  inset: 0;
  pointer-events: none;
  z-index: 3;
}

.dust-mote {
  position: absolute;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(212, 174, 82, 0.95) 0%, rgba(212, 174, 82, 0) 70%);
}

/* Camera rig */
#camera-rig {
  position: absolute;
  inset: 0;
  transform-origin: 50% 54%;
  z-index: 5;
}

/* Persistent World Illustration Canvas */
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

/* Clean dark reflective ground plane at ~18% from bottom */
#ground-plane {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 346px;
  z-index: 14;
  pointer-events: none;
  background: linear-gradient(180deg, rgba(11, 18, 31, 0.88) 0%, rgba(6, 10, 18, 0.98) 100%);
  border-top: 1.5px solid rgba(212, 174, 82, 0.35);
}

#ground-sheen {
  position: absolute;
  top: 0;
  left: 16%;
  right: 16%;
  height: 95px;
  background: radial-gradient(ellipse at 50% 0%, rgba(212, 174, 82, 0.16) 0%, rgba(212, 174, 82, 0) 75%);
}

/* Persistent 5-node horizontal progress stepper */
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
  width: 22px;
  height: 22px;
  border-radius: 50%;
  border: 1.8px solid rgba(212, 174, 82, 0.45);
  background: #0B121F;
  display: flex;
  align-items: center;
  justify-content: center;
}

.step-node-inner {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: rgba(212, 174, 82, 0.35);
}

.step-node.active {
  border-color: var(--gold);
  box-shadow: 0 0 0 6px rgba(212, 174, 82, 0.22);
}

.step-node.active .step-node-inner {
  width: 10px;
  height: 10px;
  background: var(--gold);
}

.step-node.done {
  border-color: var(--gold);
  background: var(--gold);
}

.step-node.done .step-node-inner {
  background: #0B121F;
}

.step-line {
  width: 72px;
  height: 1.5px;
  background: rgba(212, 174, 82, 0.3);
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
  color: rgba(244, 239, 230, 0.44);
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
  border: 1.5px solid rgba(212, 174, 82, 0.48);
  background: rgba(212, 174, 82, 0.08);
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
  color: var(--ivory);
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
  color: var(--ivory-soft);
  max-width: 820px;
}

.kw {
  display: inline-block;
  opacity: 0;
  transform: translateY(10px);
}

.arabic-verse {
  margin-top: 18px;
  margin-bottom: 16px;
  font-family: 'Amiri', serif;
  font-size: 56px;
  font-weight: 700;
  color: var(--gold);
  direction: rtl;
  line-height: 1.45;
  text-shadow: 0 0 28px rgba(212, 174, 82, 0.35);
  opacity: 0;
}

.latin-verse {
  font-family: 'Cormorant Garamond', Georgia, serif;
  font-style: italic;
  font-size: 36px;
  font-weight: 600;
  color: var(--ivory);
  margin-bottom: 14px;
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
  background: rgba(212, 174, 82, 0.55);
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
        {"id": "beat_1", "start": 0.00, "end": 7.90, "step": 0, "zoom": 1.03, "panX": 0},
        {"id": "beat_2", "start": 7.90, "end": 19.40, "step": 1, "zoom": 1.05, "panX": -18},
        {"id": "beat_3", "start": 19.40, "end": 31.55, "step": 2, "zoom": 1.04, "panX": 18},
        {"id": "beat_4", "start": 31.55, "end": 45.70, "step": 3, "zoom": 1.06, "panX": 0},
        {"id": "beat_5", "start": 45.70, "end": 56.45, "step": 4, "zoom": 1.04, "panX": 16},
        {"id": "beat_6", "start": 56.45, "end": 64.45, "step": 5, "zoom": 1.03, "panX": 0},
        {"id": "beat_7", "start": 64.45, "end": 72.30, "step": 5, "zoom": 1.01, "panX": 0},
    ]

    sub_1 = _wrap_words("Sebelum berangkat, titipkan mereka lewat doa terbaik ini.", 3.60, 7.30)
    sub_2 = _wrap_words("Mungkin mereka menanggung beban yang nggak diceritakan, dan kamu jauh.", 8.50, 18.80)
    sub_3 = _wrap_words("Kirimkan doa yang langsung Allah ajarkan dalam Al-Quran pagi ini.", 20.40, 31.00)
    sub_4 = _wrap_words("Ya Allah, kasihilah keduanya sebagaimana mereka mendidikku di waktu kecil.", 38.20, 44.80)
    sub_5 = _wrap_words("Minta Allah ringankan sakitnya, lapangkan rezekinya, dan jaga hatinya.", 46.50, 55.60)
    sub_6 = _wrap_words("Sebaik-baik penjaga untuk orang tua kita adalah Allah Yang Maha Penyayang.", 57.00, 63.60)
    sub_7 = _wrap_words("Untuk pengingat tiap pagi, dan tulis doa terbaikmu untuk mereka di komentar.", 65.20, 70.30)

    geo_svg = """
    <div id="geo-wrap">
      <svg width="1560" height="2400" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <pattern id="islamicStar" width="180" height="180" patternUnits="userSpaceOnUse">
            <g fill="none" stroke="#D4AE52" stroke-width="1.4">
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
        (150, 410, 7), (290, 770, 5), (850, 370, 8), (930, 690, 6),
        (190, 1180, 6), (760, 1080, 9), (420, 1290, 5), (650, 920, 7),
        (510, 520, 5), (890, 1250, 6), (120, 960, 7), (970, 510, 5),
        (330, 1050, 7), (710, 620, 6), (480, 880, 8), (620, 1220, 7),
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
  <title>Doa untuk Orang Tua (QS. Al-Isra': 24) — @sisitenang</title>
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
          Pagi ini kepikiran<br/>
          <span class="gold-em">orang tuamu<span class="gold-underline"></span></span> lagi ya?
        </h1>
        <p class="kinetic-sub">{sub_1}</p>
      </section>

      <section id="beat_2" class="text-beat">
        <div class="pill-tag">JARAK &amp; RINDU</div>
        <h1 class="headline">Saat mereka <span class="gold-em">lelah<span class="gold-underline"></span></span><br/>atau sedang sakit.</h1>
        <p class="kinetic-sub">{sub_2}</p>
      </section>

      <section id="beat_3" class="text-beat">
        <div class="pill-tag">DOA MENEMBUS JARAK</div>
        <h1 class="headline">Doa anak tak<br/><span class="gold-em">terhalang<span class="gold-underline"></span></span> jarak.</h1>
        <p class="kinetic-sub">{sub_3}</p>
      </section>

      <section id="beat_4" class="text-beat">
        <div class="pill-tag">QS. AL-ISRA': 24</div>
        <div class="arabic-verse">رَبِّ ارْحَمْهُمَا كَمَا رَبَّيَانِي صَغِيرًا</div>
        <div class="latin-verse">“Rabbirḥamhumā kamā rabbayānī ṣaghīrā”</div>
        <p class="kinetic-sub">{sub_4}</p>
      </section>

      <section id="beat_5" class="text-beat">
        <div class="pill-tag">TITIPKAN PADA-NYA</div>
        <h1 class="headline">Ringankan <span class="gold-em">sakit<span class="gold-underline"></span></span><br/>&amp; beban mereka.</h1>
        <p class="kinetic-sub">{sub_5}</p>
      </section>

      <section id="beat_6" class="text-beat">
        <div class="pill-tag">PENJAGA TERBAIK</div>
        <h1 class="headline">Allah Yang Maha<br/><span class="gold-em">Penyayang<span class="gold-underline"></span></span>.</h1>
        <p class="kinetic-sub">{sub_6}</p>
      </section>

      <section id="beat_7" class="text-beat">
        <div class="pill-tag">DOA TIAP PAGI</div>
        <h1 class="headline"><span class="gold-em">Save<span class="gold-underline"></span></span> untuk<br/>pengingat tiap pagi.</h1>
        <p class="kinetic-sub">{sub_7}</p>
      </section>

      <!-- PERSISTENT DARK MODE WORLD CANVAS -->
      <div id="world-canvas">
        <svg class="world-svg" viewBox="0 0 1080 820">
          <defs>
            <linearGradient id="cloakDark" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#223352"/>
              <stop offset="100%" stop-color="#131E33"/>
            </linearGradient>
            <linearGradient id="parentCloak" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#2C3E5C"/>
              <stop offset="100%" stop-color="#18253B"/>
            </linearGradient>
            <linearGradient id="goldGrad" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0%" stop-color="#E6C775"/>
              <stop offset="100%" stop-color="#B58E38"/>
            </linearGradient>
            <radialGradient id="warmGlow" cx="50%" cy="50%" r="50%">
              <stop offset="0%" stop-color="rgba(212,174,82,0.48)"/>
              <stop offset="55%" stop-color="rgba(212,174,82,0.14)"/>
              <stop offset="100%" stop-color="rgba(212,174,82,0)"/>
            </radialGradient>
            <linearGradient id="hillNightBack" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#1A2942"/>
              <stop offset="100%" stop-color="#0E1728"/>
            </linearGradient>
            <linearGradient id="hillNightMid" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="#142136"/>
              <stop offset="100%" stop-color="#0A111D"/>
            </linearGradient>
          </defs>

          <!-- Continuous night hills -->
          <g id="hills-back">
            <path d="M -260,820 L -260,625 Q 60,545 380,615 T 1020,585 T 1420,610 L 1420,820 Z" fill="url(#hillNightBack)" opacity="0.85" />
          </g>
          <g id="hills-mid">
            <path d="M -260,820 L -260,680 Q 160,620 540,675 T 1340,655 L 1340,820 Z" fill="url(#hillNightMid)" opacity="0.9" />
          </g>

          <!-- Warm dawn glow on horizon -->
          <circle id="horizon-glow" cx="540" cy="560" r="280" fill="url(#warmGlow)" />

          <!-- Distant Parents Silhouettes (Beats 2-5) -->
          <g id="parents-group" opacity="0" transform="translate(760, 812)">
            <ellipse cx="0" cy="0" rx="82" ry="10" fill="rgba(0,0,0,0.35)" />
            <!-- Protective golden halo (Beat 5) -->
            <circle id="parents-halo" cx="0" cy="-120" r="145" fill="none" stroke="rgba(212,174,82,0.6)" stroke-width="2" stroke-dasharray="8 8" opacity="0" />
            <circle id="parents-glow" cx="0" cy="-120" r="150" fill="url(#warmGlow)" opacity="0" />
            <!-- Father silhouette -->
            <g transform="translate(-26, 0)">
              <path d="M -26,-4 C -24,-65 -18,-125 -12,-165 C -4,-178 10,-178 16,-165 C 22,-125 28,-65 30,-4 Z" fill="url(#parentCloak)" stroke="rgba(212,174,82,0.28)" stroke-width="1.2" />
              <circle cx="2" cy="-194" r="19" fill="#2A3C58" stroke="rgba(212,174,82,0.28)" stroke-width="1.2" />
            </g>
            <!-- Mother silhouette -->
            <g transform="translate(28, 0)">
              <path d="M -25,-4 C -23,-60 -17,-115 -11,-152 C -4,-164 10,-164 15,-152 C 21,-115 26,-60 28,-4 Z" fill="url(#parentCloak)" stroke="rgba(212,174,82,0.28)" stroke-width="1.2" />
              <circle cx="2" cy="-179" r="18" fill="#2A3C58" stroke="rgba(212,174,82,0.28)" stroke-width="1.2" />
            </g>
          </g>

          <!-- Dashed distance line (Beat 2) -->
          <line id="distance-line" x1="390" y1="670" x2="700" y2="670" stroke="rgba(244,239,230,0.24)" stroke-width="1.8" stroke-dasharray="6 8" opacity="0" />

          <!-- Luminous Golden Prayer Beam (Beat 3) -->
          <path id="prayer-beam" d="M 350,665 Q 550,435 760,655" fill="none" stroke="url(#goldGrad)" stroke-width="3.2" stroke-linecap="round" opacity="0" />
          <circle id="prayer-orb" cx="350" cy="665" r="9" fill="#E6C775" opacity="0" />

          <!-- Beat 4: Rotating 8-point geometric star & blessing ripples -->
          <g id="layer-ayat" opacity="0">
            <g id="ayat-star" transform="translate(540, 560)" opacity="0.28">
              <rect x="-155" y="-155" width="310" height="310" fill="none" stroke="#D4AE52" stroke-width="2" />
              <rect x="-155" y="-155" width="310" height="310" fill="none" stroke="#D4AE52" stroke-width="2" transform="rotate(45)" />
            </g>
            <circle id="ayat-ring-1" cx="540" cy="640" r="120" fill="none" stroke="rgba(212,174,82,0.55)" stroke-width="2" />
            <circle id="ayat-ring-2" cx="540" cy="640" r="190" fill="none" stroke="rgba(212,174,82,0.35)" stroke-width="1.8" />
          </g>

          <!-- PERSISTENT HERO CHARACTER (Child) -->
          <g id="hero-char" transform="translate(540, 812)">
            <ellipse id="char-shadow" cx="0" cy="0" rx="58" ry="10" fill="rgba(0,0,0,0.42)" />
            <g id="char-body">
              <path d="M -38,-4 C -34,-75 -26,-150 -16,-196 C -6,-214 14,-214 22,-196 C 32,-146 38,-72 42,-4 Q 0,8 -38,-4 Z" fill="url(#cloakDark)" stroke="rgba(212,174,82,0.38)" stroke-width="1.4" />
              <circle cx="3" cy="-232" r="24" fill="#1F2E49" stroke="rgba(212,174,82,0.38)" stroke-width="1.4" />
              <path id="scarf-tail" d="M -8,-204 C -42,-206 -76,-192 -102,-176 C -78,-178 -44,-184 -10,-190 Z" fill="url(#goldGrad)" />
              <path d="M -14,-208 Q 4,-196 20,-206 Q 16,-190 -10,-190 Z" fill="#D4AE52" />
              <g id="char-heart" transform="translate(8, -142)">
                <circle id="char-heart-aura" cx="0" cy="0" r="24" fill="rgba(212,174,82,0.34)" />
                <path d="M 0,10 C -12,2 -14,-8 -7,-12 C -2,-15 0,-9 0,-9 C 0,-9 2,-15 7,-12 C 14,-8 12,2 0,10 Z" fill="#E6C775" />
              </g>
            </g>
          </g>

          <!-- Beat 6: Central Luminous Heart & Protective Rings -->
          <g id="layer-care" opacity="0">
            <circle cx="540" cy="510" r="250" fill="url(#warmGlow)" />
            <circle id="care-ring-1" cx="540" cy="510" r="145" fill="none" stroke="rgba(212,174,82,0.45)" stroke-width="1.8" stroke-dasharray="10 8" />
            <circle id="care-ring-2" cx="540" cy="510" r="205" fill="none" stroke="rgba(212,174,82,0.28)" stroke-width="1.5" stroke-dasharray="4 10" />
            <g id="big-heart" transform="translate(540, 510) scale(2.3)">
              <path d="M 0,18 C -24,4 -28,-16 -14,-24 C -4,-30 0,-18 0,-18 C 0,-18 4,-30 14,-24 C 28,-16 24,4 0,18 Z" fill="url(#goldGrad)" />
            </g>
          </g>

          <!-- Beat 7: Save Bookmark Badge -->
          <g id="layer-save" opacity="0">
            <circle cx="540" cy="500" r="230" fill="url(#warmGlow)" />
            <g transform="translate(540, 500)">
              <g id="save-badge">
                <circle cx="0" cy="0" r="98" fill="rgba(14,23,40,0.9)" stroke="#D4AE52" stroke-width="2.2" />
                <path d="M -32,-42 L 32,-42 L 32,44 L 0,20 L -32,44 Z" fill="none" stroke="#D4AE52" stroke-width="3.6" stroke-linejoin="round" />
                <path d="M 0,-18 C -10,-25 -12,-33 -6,-36 C -2,-38 0,-33 0,-33 C 0,-33 2,-38 6,-36 C 12,-33 10,-25 0,-18 Z" fill="#E6C775" transform="translate(0, 14)" />
              </g>
            </g>
          </g>
        </svg>
      </div>
    </div>

    <!-- Persistent 5-node progress stepper -->
    <div id="stepper">
      <div class="step-node" data-step="1"><div class="step-node-inner"></div></div>
      <div class="step-line" data-line="1"></div>
      <div class="step-node" data-step="2"><div class="step-node-inner"></div></div>
      <div class="step-line" data-line="2"></div>
      <div class="step-node" data-step="3"><div class="step-node-inner"></div></div>
      <div class="step-line" data-line="3"></div>
      <div class="step-node" data-step="4"><div class="step-node-inner"></div></div>
      <div class="step-line" data-line="4"></div>
      <div class="step-node" data-step="5"><div class="step-node-inner"></div></div>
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
const TOTAL_DUR = 72.3;
const rigEl = document.getElementById("camera-rig");
const stepperEl = document.getElementById("stepper");
const tl = gsap.timeline({{ paused: true }});

// 1. CONTINUOUS GLOBAL LIVING MOTION (Deterministic on tl)
tl.fromTo("#geo-wrap", {{ x: 0, y: 0, rotation: 0 }}, {{ x: -90, y: -140, rotation: 4, duration: TOTAL_DUR, ease: "none" }}, 0);

document.querySelectorAll(".dust-mote").forEach((m, i) => {{
  const dy = -130 - (i % 4) * 50;
  const dx = (i % 2 === 0 ? 1 : -1) * (22 + (i % 3) * 14);
  tl.to(m, {{ y: dy, x: dx, opacity: 0.35 + (i % 3) * 0.25, duration: 11 + (i % 5) * 3, repeat: 6, yoyo: true, ease: "sine.inOut" }}, 0);
}});

tl.to("#char-body", {{ scaleY: 1.028, transformOrigin: "50% 100%", duration: 2.3, repeat: 30, yoyo: true, ease: "sine.inOut" }}, 0);
tl.fromTo("#scarf-tail", {{ skewX: 4, rotation: 3, transformOrigin: "right center" }}, {{ skewX: -12, rotation: -6, duration: 1.8, repeat: 39, yoyo: true, ease: "sine.inOut" }}, 0);
tl.fromTo("#char-heart-aura", {{ scale: 0.82, opacity: 0.28 }}, {{ scale: 1.48, opacity: 0.78, transformOrigin: "50% 50%", duration: 1.35, repeat: 52, yoyo: true, ease: "sine.inOut" }}, 0);
tl.to("#horizon-glow", {{ scale: 1.14, opacity: 0.92, transformOrigin: "50% 50%", duration: 3.4, repeat: 20, yoyo: true, ease: "sine.inOut" }}, 0);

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

  const head = el.querySelector(".headline");
  if (head) {{
    tl.fromTo(head, {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, b.start + 0.15);
  }}
  const uline = el.querySelector(".gold-underline");
  if (uline) {{
    tl.fromTo(uline, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power3.out" }}, b.start + 0.42);
  }}

  el.querySelectorAll(".kw").forEach((kw) => {{
    const wt = Math.max(b.start + 0.1, Number(kw.dataset.t || b.start));
    tl.to(kw, {{ opacity: 1, y: 0, duration: 0.26, ease: "power2.out" }}, wt);
  }});

  const arabic = el.querySelector(".arabic-verse");
  if (arabic) tl.fromTo(arabic, {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.7, ease: "power2.out" }}, b.start + 0.35);
  const latin = el.querySelector(".latin-verse");
  if (latin) tl.fromTo(latin, {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "power2.out" }}, b.start + 2.35);
}});

// 3. CONTINUOUS WORLD CHAINING
// Beat 2 (7.90s): Child moves left, distant parents appear on right hill, dashed distance line fades in
tl.to("#hero-char", {{ x: 335, y: 812, duration: 1.15, ease: "power2.inOut" }}, 7.90);
tl.fromTo("#parents-group", {{ opacity: 0, x: 830 }}, {{ opacity: 1, x: 760, duration: 1.1, ease: "power3.out" }}, 8.10);
tl.fromTo("#distance-line", {{ opacity: 0 }}, {{ opacity: 0.55, duration: 0.8, ease: "power2.out" }}, 9.20);

// Beat 3 (19.40s): Distance line fades; Golden prayer beam draws from child's heart to parents!
tl.to("#distance-line", {{ opacity: 0, duration: 0.45, ease: "power2.in" }}, 19.30);
const beamPath = document.getElementById("prayer-beam");
const beamLen = beamPath && typeof beamPath.getTotalLength === "function" ? beamPath.getTotalLength() + 10 : 620;
tl.set("#prayer-beam", {{ opacity: 1, strokeDasharray: beamLen, strokeDashoffset: beamLen }}, 19.60);
tl.to("#prayer-beam", {{ strokeDashoffset: 0, duration: 2.1, ease: "power2.inOut" }}, 19.70);
tl.fromTo("#prayer-orb", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 19.70);
tl.to("#prayer-orb", {{ cx: 760, cy: 655, duration: 2.1, ease: "power2.inOut" }}, 19.70);
tl.to("#prayer-orb", {{ opacity: 0, duration: 0.4 }}, 21.85);
tl.to("#parents-glow", {{ opacity: 0.75, duration: 1.0, ease: "power2.out" }}, 21.50);

// Beat 4 (31.55s): Beam fades, child & parents part slightly, rotating geometric star & blessing ripples appear
tl.to("#prayer-beam", {{ opacity: 0, duration: 0.5 }}, 31.30);
tl.to("#hero-char", {{ x: 540, y: 812, duration: 1.0, ease: "power3.inOut" }}, 31.55);
tl.to("#parents-group", {{ opacity: 0.25, duration: 0.8 }}, 31.55);
tl.fromTo("#layer-ayat", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.7 }}, 31.65);
tl.fromTo("#ayat-star", {{ rotation: -18, scale: 0.88 }}, {{ rotation: 24, scale: 1.06, transformOrigin: "50% 50%", duration: 14.0, ease: "sine.inOut" }}, 31.65);
tl.fromTo("#ayat-ring-1", {{ scale: 0.55, opacity: 0.75 }}, {{ scale: 1.6, opacity: 0, transformOrigin: "50% 50%", duration: 2.6, repeat: 4, ease: "power1.out" }}, 31.80);
tl.fromTo("#ayat-ring-2", {{ scale: 0.65, opacity: 0.55 }}, {{ scale: 1.7, opacity: 0, transformOrigin: "50% 50%", duration: 3.0, repeat: 4, ease: "power1.out" }}, 32.40);
tl.to("#layer-ayat", {{ opacity: 0, duration: 0.55 }}, 45.20);

// Beat 5 (45.70s): Protective golden halo surrounds parents while child looks toward them
tl.to("#hero-char", {{ x: 345, y: 812, duration: 0.9, ease: "power2.inOut" }}, 45.70);
tl.to("#parents-group", {{ opacity: 1, duration: 0.7 }}, 45.75);
tl.fromTo("#parents-halo", {{ opacity: 0, scale: 0.7, rotation: 0 }}, {{ opacity: 0.85, scale: 1.0, rotation: 45, transformOrigin: "50% 50%", duration: 10.5, ease: "sine.inOut" }}, 45.90);
tl.to("#parents-glow", {{ opacity: 1.0, duration: 1.2, repeat: 4, yoyo: true, ease: "sine.inOut" }}, 46.00);

// Beat 6 (56.45s): Child & parents dissolve into central luminous Heart with 2 rotating protective rings
tl.to(["#hero-char", "#parents-group"], {{ opacity: 0, scale: 0.75, duration: 0.6, ease: "power2.in" }}, 56.10);
tl.fromTo("#layer-care", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.65 }}, 56.45);
tl.fromTo("#big-heart", {{ scale: 0.6 }}, {{ scale: 2.35, duration: 0.85, ease: "back.out(1.6)" }}, 56.50);
tl.to("#big-heart", {{ scale: 2.15, duration: 1.4, repeat: 4, yoyo: true, ease: "sine.inOut" }}, 57.35);
tl.fromTo("#care-ring-1", {{ rotation: 0 }}, {{ rotation: 90, svgOrigin: "540 510", duration: 8.0, ease: "none" }}, 56.45);
tl.fromTo("#care-ring-2", {{ rotation: 0 }}, {{ rotation: -60, svgOrigin: "540 510", duration: 8.0, ease: "none" }}, 56.45);
tl.to("#layer-care", {{ opacity: 0, scale: 0.78, transformOrigin: "540px 510px", duration: 0.55 }}, 63.95);

// Beat 7 (64.45s): Save Bookmark Badge floats dead-center
tl.fromTo("#layer-save", {{ opacity: 0, scale: 0.78, transformOrigin: "540px 500px" }}, {{ opacity: 1, scale: 1.0, duration: 0.65, ease: "back.out(1.5)" }}, 64.45);
tl.to("#layer-save", {{ y: -12, scale: 1.05, transformOrigin: "540px 500px", duration: 1.6, repeat: 4, yoyo: true, ease: "sine.inOut" }}, 65.10);

window.tl = tl;
window.__seek = (sec) => {{
  tl.seek(sec, false);
}};
"""

    (OUT_DIR / "styles.css").write_text(CSS, encoding="utf-8")
    (OUT_DIR / "index.html").write_text(html, encoding="utf-8")
    (OUT_DIR / "timeline.js").write_text(js, encoding="utf-8")
    print(f"Built Dark Mode continuous-motion {OUT_DIR} ({len(beats)} beats, 72.3s)")


if __name__ == "__main__":
    build()

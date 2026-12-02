"""Compile SideScrollJourneyProject into a 1080x1920 continuous side-scrolling SVG + GSAP Camera Rig."""

from __future__ import annotations

from pathlib import Path
from typing import Literal
from pydantic import BaseModel


class SideScrollJourneyProject(BaseModel):
    slug: str
    title: str
    duration_sec: float = 11.5
    fps: int = 30
    theme: Literal["hifz", "sisi_tenang_dark"] = "hifz"
    header_text: str = "WHAT HIFZ FEELS LIKE."
    sign_up1: str = "JUZ 1"
    sign_up2: str = "JUZ 2"
    sign_down1: str = "JUZ 27"
    sign_down2: str = "JUZ 29"
    sign_down3: str = "JUZ 30"
    sign_flat: str = "HAFIZ!"
    sign_wall: str = "REVISION"
    prompt_title: str = "Which Juz made you tired?"
    prompt_sub: str = "Comment below"
    end_handle: str = "@hifz.mindset"
    end_tagline: str = "SMALL STEPS. EVERY DAY."


_CSS = """@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@500;600;700;800&family=Patrick+Hand&display=swap');

* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; width: 1080px; height: 1920px;
  overflow: hidden; background: #061411; color: #F3EED9;
  font-family: 'Inter', sans-serif;
}
#stage {
  position: relative; width: 1080px; height: 1920px; overflow: hidden;
  background: radial-gradient(circle at 50% 35%, #0c241d 0%, #061411 72%, #040d0b 100%);
}
#stage.theme-sisi_tenang_dark {
  background: radial-gradient(circle at 50% 40%, rgba(16, 44, 76, 0.55) 0%, #000000 68%);
  color: #EDEDEB;
}
#stage.theme-sisi_tenang_dark .top-header { font-family: 'Inter', sans-serif; color: #858A91; font-size: 24px; letter-spacing: 4px; }
#stage.theme-sisi_tenang_dark .prompt-title { font-family: 'Patrick Hand', cursive; color: #EDEDEB; font-size: 66px; }
#stage.theme-sisi_tenang_dark .prompt-sub { font-family: 'Patrick Hand', cursive; color: #D96B52; font-size: 38px; }
#stage.theme-sisi_tenang_dark .end-card { background: rgba(0, 0, 0, 0.90); }
#stage.theme-sisi_tenang_dark .end-handle { font-family: 'Patrick Hand', cursive; color: #EDEDEB; font-size: 80px; }
#stage.theme-sisi_tenang_dark .end-tagline { font-family: 'Inter', sans-serif; color: #D96B52; font-size: 22px; letter-spacing: 4px; }
#world-svg {
  position: absolute; inset: 0; width: 1080px; height: 1920px; overflow: visible;
}
.top-header {
  position: absolute; top: 155px; left: 0; right: 0; text-align: center;
  font-family: 'Inter', sans-serif; font-size: 28px; font-weight: 600;
  letter-spacing: 6px; text-transform: uppercase; color: #F3EED9; opacity: 0.92; z-index: 20;
}
.prompt-box {
  position: absolute; bottom: 260px; left: 0; right: 0; text-align: center;
  opacity: 0; z-index: 25;
}
.prompt-title {
  font-family: 'Cormorant Garamond', Georgia, serif; font-size: 64px; font-weight: 600;
  color: #F3EED9; line-height: 1.1;
}
.prompt-sub {
  font-family: 'Inter', sans-serif; font-size: 28px; font-weight: 500;
  color: #C7D1C9; margin-top: 10px; letter-spacing: 0.5px;
}
.end-card {
  position: absolute; inset: 0; display: flex; flex-direction: column;
  align-items: center; justify-content: center; background: rgba(4, 13, 11, 0.88);
  opacity: 0; z-index: 30;
}
.end-handle {
  font-family: 'Cormorant Garamond', Georgia, serif; font-size: 76px; font-weight: 700;
  color: #F3EED9; letter-spacing: 1px;
}
.end-tagline {
  font-family: 'Inter', sans-serif; font-size: 24px; font-weight: 600;
  letter-spacing: 5px; color: #D5C89E; margin-top: 14px;
}
"""


def compile_side_scroll_journey_scene(project: SideScrollJourneyProject, out_dir: Path) -> tuple[Path, Path, Path]:
    """Compile a SideScrollJourneyProject into index.html, styles.css, and timeline.js."""
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / "index.html"
    css_path = out_dir / "styles.css"
    js_path = out_dir / "timeline.js"

    is_st = project.theme == "sisi_tenang_dark"
    terrain_fill = "#0A1C30" if is_st else "#09241D"
    terrain_stroke = "#E6E6DF" if is_st else "#C5D4C9"
    sign_bg = "#081424" if is_st else "#061411"
    wall_stroke = "#D96B52" if is_st else "#FF7B5C"
    wall_fill = "rgba(217, 107, 82, 0.28)" if is_st else "rgba(218, 68, 42, 0.34)"
    moon_el = (
        '<path d="M792 436 A32 32 0 1 0 826 474 A25 25 0 1 1 792 436 Z" fill="#F4D77B" opacity="0.94"/>'
        if is_st
        else '<circle cx="810" cy="460" r="24" fill="#F5E9A8"/>'
    )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>{project.title}</title>
  <link rel="stylesheet" href="styles.css" />
  <script src="../../node_modules/gsap/dist/gsap.min.js"></script>
</head>
<body>
  <main id="stage" class="theme-{project.theme}" data-fps="{project.fps}" data-duration="{project.duration_sec}">
    <div class="top-header" id="topHeader">{project.header_text}</div>

    <svg id="world-svg" viewBox="0 0 1080 1920">
      <defs>
        <radialGradient id="moonHalo" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#F5E9A8" stop-opacity="0.72"/>
          <stop offset="45%" stop-color="#E5D47A" stop-opacity="0.24"/>
          <stop offset="100%" stop-color="#E5D47A" stop-opacity="0"/>
        </radialGradient>
        <radialGradient id="spotHalo" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#F5E9A8" stop-opacity="0.34"/>
          <stop offset="55%" stop-color="#D8C97A" stop-opacity="0.14"/>
          <stop offset="100%" stop-color="#D8C97A" stop-opacity="0"/>
        </radialGradient>
        <filter id="redNeon" x="-40%" y="-60%" width="180%" height="220%">
          <feGaussianBlur stdDeviation="16" result="blur"/>
          <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
        </filter>
        <filter id="goldGlow" x="-40%" y="-60%" width="180%" height="220%">
          <feGaussianBlur stdDeviation="14" result="blur"/>
          <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
        </filter>
      </defs>

      <!-- Fixed night sky stars & moon -->
      <g id="sky-layer">
        <path d="M220 420 L224 430 L234 434 L224 438 L220 448 L216 438 L206 434 L216 430 Z" fill="#D5C87C" opacity="0.65"/>
        <path d="M460 350 L463 357 L470 360 L463 363 L460 370 L457 363 L450 360 L457 357 Z" fill="#D5C87C" opacity="0.5"/>
        <path d="M620 490 L623 497 L630 500 L623 503 L620 510 L617 503 L610 500 L617 497 Z" fill="#D5C87C" opacity="0.55"/>
        <path d="M910 560 L913 567 L920 570 L913 573 L910 580 L907 573 L900 570 L907 567 Z" fill="#D5C87C" opacity="0.5"/>
        <path d="M310 690 L312 695 L317 697 L312 699 L310 704 L308 699 L303 697 L308 695 Z" fill="#D5C87C" opacity="0.45"/>
        <circle cx="810" cy="460" r="145" fill="url(#moonHalo)"/>
        {moon_el}
      </g>

      <!-- Camera-tracked scrolling world -->
      <g id="camera-world" style="transform-origin: 540px 1180px;">
        <!-- Continuous Terrain: uphill -> crest -> downhill -> flat -> 90 deg cliff wall -->
        <path id="terrain-fill" d="M -1200 1320 L 200 1240 L 1100 940 Q 1340 865 1540 945 L 2220 1265 Q 2380 1320 2580 1320 L 2980 1320 L 2980 -820 L 6400 -820 L 6400 4800 L -1200 4800 Z" fill="{terrain_fill}"/>
        <path id="terrain-stroke" d="M -1200 1320 L 200 1240 L 1100 940 Q 1340 865 1540 945 L 2220 1265 Q 2380 1320 2580 1320 L 2980 1320 L 2980 -820 L 6400 -820" fill="none" stroke="{terrain_stroke}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>

        <!-- Road Signs along the route -->
        <g id="sign-juz1">
          <line x1="250" y1="1222" x2="250" y2="1080" stroke="{terrain_stroke}" stroke-width="3"/>
          <rect x="162" y="1012" width="176" height="68" rx="8" fill="{sign_bg}" stroke="#F3EED9" stroke-width="3"/>
          <text x="250" y="1057" text-anchor="middle" fill="#F3EED9" font-family="Inter, sans-serif" font-size="30" font-weight="800">{project.sign_up1}</text>
        </g>
        <g id="sign-juz2">
          <line x1="780" y1="1046" x2="780" y2="904" stroke="{terrain_stroke}" stroke-width="3"/>
          <rect x="690" y="836" width="180" height="68" rx="8" fill="{sign_bg}" stroke="#F3EED9" stroke-width="3"/>
          <text x="780" y="881" text-anchor="middle" fill="#F3EED9" font-family="Inter, sans-serif" font-size="30" font-weight="800">{project.sign_up2}</text>
        </g>
        <g id="sign-juz27">
          <line x1="1580" y1="964" x2="1580" y2="822" stroke="{terrain_stroke}" stroke-width="3"/>
          <rect x="1480" y="754" width="200" height="68" rx="8" fill="{sign_bg}" stroke="#F3EED9" stroke-width="3"/>
          <text x="1580" y="799" text-anchor="middle" fill="#F3EED9" font-family="Inter, sans-serif" font-size="30" font-weight="800">{project.sign_down1}</text>
        </g>
        <g id="sign-juz29">
          <line x1="1940" y1="1134" x2="1940" y2="992" stroke="{terrain_stroke}" stroke-width="3"/>
          <rect x="1840" y="924" width="200" height="68" rx="8" fill="{sign_bg}" stroke="#F3EED9" stroke-width="3"/>
          <text x="1940" y="969" text-anchor="middle" fill="#F3EED9" font-family="Inter, sans-serif" font-size="30" font-weight="800">{project.sign_down2}</text>
        </g>
        <g id="sign-juz30">
          <line x1="2260" y1="1282" x2="2260" y2="1140" stroke="{terrain_stroke}" stroke-width="3"/>
          <rect x="2160" y="1072" width="200" height="68" rx="8" fill="{sign_bg}" stroke="#F3EED9" stroke-width="3"/>
          <text x="2260" y="1117" text-anchor="middle" fill="#F3EED9" font-family="Inter, sans-serif" font-size="30" font-weight="800">{project.sign_down3}</text>
        </g>
        <g id="sign-hafiz" filter="url(#goldGlow)">
          <line x1="2540" y1="1320" x2="2540" y2="1180" stroke="#F4D77B" stroke-width="3"/>
          <rect x="2430" y="1112" width="220" height="68" rx="10" fill="#F4D77B" stroke="#FFF6D6" stroke-width="3"/>
          <text x="2540" y="1157" text-anchor="middle" fill="#061411" font-family="Inter, sans-serif" font-size="30" font-weight="800">{project.sign_flat}</text>
        </g>
        <g id="sign-revision" filter="url(#redNeon)">
          <line x1="3300" y1="-820" x2="3300" y2="-910" stroke="{wall_stroke}" stroke-width="6"/>
          <rect x="2990" y="-1085" width="620" height="175" rx="18" fill="{wall_fill}" stroke="{wall_stroke}" stroke-width="6"/>
          <text x="3300" y="-965" text-anchor="middle" fill="#FFE6DE" font-family="Inter, sans-serif" font-size="96" font-weight="800" letter-spacing="4">{project.sign_wall}</text>
        </g>

        <!-- Cyclist + Spotlight Group -->
        <g id="cyclist-rig" transform="translate(260, 1220)">
          <circle cx="0" cy="-65" r="245" fill="url(#spotHalo)"/>

          <!-- Speed lines (downhill only) -->
          <g id="speed-lines" opacity="0" stroke="#C5D4C9" stroke-width="2" stroke-linecap="round">
            <line x1="-185" y1="-115" x2="-95" y2="-115"/>
            <line x1="-215" y1="-75" x2="-115" y2="-75"/>
            <line x1="-165" y1="-35" x2="-85" y2="-35"/>
          </g>

          <g id="bike-body" style="transform-origin: -38px -28px;">
            <!-- Wheels -->
            <circle cx="-38" cy="-28" r="28" fill="none" stroke="#F3EED9" stroke-width="5"/>
            <circle cx="42" cy="-28" r="28" fill="none" stroke="#F3EED9" stroke-width="5"/>
            <!-- Frame -->
            <path d="M-38 -28 L-4 -66 L30 -66 L42 -28 M-4 -66 L4 -28 L-38 -28 M26 -78 L36 -78" fill="none" stroke="#F3EED9" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>

            <!-- Rider Pose 1: Uphill Leaning Forward + Sweat -->
            <g id="pose-uphill">
              <path d="M-12 -66 L10 -122 L28 -78" fill="none" stroke="#F3EED9" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M-12 -66 L-4 -36" fill="none" stroke="#F3EED9" stroke-width="9" stroke-linecap="round"/>
              <circle cx="18" cy="-148" r="18" fill="#F3EED9"/>
              <rect x="3" y="-176" width="32" height="16" rx="2" transform="rotate(14 19 -168)" fill="#F3EED9"/>
              <g id="sweat-drops" fill="#7FA6B8">
                <circle cx="-12" cy="-146" r="5"/>
                <circle cx="-25" cy="-136" r="4"/>
                <circle cx="-36" cy="-124" r="3"/>
              </g>
            </g>

            <!-- Rider Pose 2: Downhill Wheelie Hands Up -->
            <g id="pose-wheelie" opacity="0">
              <path d="M-14 -66 L-28 -124" fill="none" stroke="#F3EED9" stroke-width="9" stroke-linecap="round"/>
              <path d="M-28 -124 L-44 -162 M-22 -120 L-12 -162" fill="none" stroke="#F3EED9" stroke-width="8" stroke-linecap="round"/>
              <path d="M-14 -66 L16 -52" fill="none" stroke="#F3EED9" stroke-width="9" stroke-linecap="round"/>
              <circle cx="-32" cy="-152" r="18" fill="#F3EED9"/>
              <rect x="-50" y="-180" width="32" height="16" rx="2" transform="rotate(-18 -34 -172)" fill="#F3EED9"/>
            </g>

            <!-- Rider Pose 3: Calm Upright Stop -->
            <g id="pose-calm" opacity="0">
              <path d="M-10 -66 L-6 -126 L26 -80" fill="none" stroke="#F3EED9" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
              <path d="M-10 -66 L-6 -32" fill="none" stroke="#F3EED9" stroke-width="9" stroke-linecap="round"/>
              <circle cx="-4" cy="-152" r="18" fill="#F3EED9"/>
              <rect x="-20" y="-180" width="32" height="16" rx="2" fill="#F3EED9"/>
            </g>
          </g>
        </g>
      </g>
    </svg>

    <div class="prompt-box" id="promptBox">
      <div class="prompt-title">{project.prompt_title}</div>
      <div class="prompt-sub">{project.prompt_sub}</div>
    </div>

    <div class="end-card" id="endCard">
      <div class="end-handle">{project.end_handle}</div>
      <div class="end-tagline">{project.end_tagline}</div>
    </div>
  </main>
  <script src="timeline.js"></script>
</body>
</html>
"""

    js = """const tl = gsap.timeline({ paused: true });
const world = document.getElementById("camera-world");
const cyclist = document.getElementById("cyclist-rig");
const bikeBody = document.getElementById("bike-body");
const poseUphill = document.getElementById("pose-uphill");
const poseWheelie = document.getElementById("pose-wheelie");
const poseCalm = document.getElementById("pose-calm");
const speedLines = document.getElementById("speed-lines");
const promptBox = document.getElementById("promptBox");
const endCard = document.getElementById("endCard");
const topHeader = document.getElementById("topHeader");

function terrainY(x) {
  if (x <= 1100) return 1240 - ((x - 200) / 900) * 300;
  if (x <= 1540) {
    const u = (x - 1100) / 440;
    return 940 - Math.sin(u * Math.PI) * 35 + u * 5;
  }
  if (x <= 2220) return 945 + ((x - 1540) / 680) * 320;
  if (x <= 2580) {
    const u = (x - 2220) / 360;
    return 1265 + u * 55;
  }
  return 1320;
}

function terrainAngle(x) {
  const dy = terrainY(x + 8) - terrainY(x - 8);
  return Math.atan2(dy, 16) * (180 / Math.PI);
}

const state = { cx: 260, wheelie: 0 };
function syncCyclist() {
  const x = state.cx;
  const y = terrainY(x);
  const ang = terrainAngle(x);
  cyclist.setAttribute("transform", `translate(${x.toFixed(1)}, ${y.toFixed(1)}) rotate(${ang.toFixed(2)})`);
  gsap.set(bikeBody, { rotation: -state.wheelie });
}
syncCyclist();

// 0.0 -> 3.5s: Uphill climb (JUZ 1 -> JUZ 2)
tl.to(state, { cx: 1120, duration: 3.5, ease: "sine.inOut", onUpdate: syncCyclist }, 0.0);
tl.fromTo(world, { x: 240, y: -120, scale: 1.0 }, { x: -580, y: 120, scale: 1.0, duration: 3.5, ease: "sine.inOut" }, 0.0);

// 3.5 -> 6.2s: Downhill wheelie (JUZ 27 -> JUZ 29 -> JUZ 30)
tl.set(poseUphill, { opacity: 0 }, 3.6);
tl.set(poseWheelie, { opacity: 1 }, 3.6);
tl.to(speedLines, { opacity: 0.75, duration: 0.25 }, 3.7);
tl.to(state, { cx: 2280, wheelie: 26, duration: 2.7, ease: "power1.inOut", onUpdate: syncCyclist }, 3.5);
tl.to(world, { x: -1720, y: -100, duration: 2.7, ease: "power1.inOut" }, 3.5);

// 6.2 -> 7.4s: Flat plateau (HAFIZ! -> stop before cliff)
tl.to(speedLines, { opacity: 0, duration: 0.2 }, 6.1);
tl.set(poseWheelie, { opacity: 0 }, 6.2);
tl.set(poseCalm, { opacity: 1 }, 6.2);
tl.to(state, { cx: 2790, wheelie: 0, duration: 1.2, ease: "power2.out", onUpdate: syncCyclist }, 6.2);
tl.to(world, { x: -2220, y: -120, duration: 1.2, ease: "power2.out" }, 6.2);

// 7.4 -> 9.6s: Dramatic Camera Zoom-Out revealing towering REVISION wall
tl.to(topHeader, { opacity: 0, duration: 0.5 }, 7.4);
tl.to(world, { x: -130, y: 290, scale: 0.28, duration: 1.65, ease: "power3.inOut" }, 7.4);
tl.fromTo(promptBox, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.6, ease: "power2.out" }, 8.35);

// 9.6 -> 11.5s: End Card
tl.to(promptBox, { opacity: 0, duration: 0.4 }, 9.7);
tl.to(endCard, { opacity: 1, duration: 0.65, ease: "power2.out" }, 9.8);

window.__seek = (sec) => {
  tl.seek(sec, false);
};
window.__seek(0);
"""

    html_path.write_text(html, encoding="utf-8")
    css_path.write_text(_CSS, encoding="utf-8")
    js_path.write_text(js, encoding="utf-8")
    return html_path, css_path, js_path

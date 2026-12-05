"""Compile NocturnalStorybookProject into a 1080x1920 Dark-Mode Animated SVG Storybook (Bang-Motion Build-On)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, Field

VignetteKind = Literal[
    "window_rug",
    "whale_ocean",
    "rain_pot",
    "desert_lantern",
    "father_house",
    "friday_hourglass",
    "night_bed",
    "mosque_lantern",
    "deep_pearl",
    "broken_chain",
    "star_compass",
    "golden_tree",
    "minaret_clock",
    "night_terrace",
    "morning_window",
    "parchment_quill",
    "pure_vessel",
    "morning_tree_birds",
    "golden_mountain",
    "horizon_path",
    "debt_thought_cloud",
    "burdened_traveler",
    "halal_scale",
    "self_reliance_break",
    "saved_phone_morning",
    "hurry_clock_bills",
    "three_steps_notebook",
    "subuh_dawn_sajadah",
    "debt_paper_birds",
    "phone_aside_breath",
    "opening_dawn_gate",
    "save_bookmark_badge",
    "empty_stall_morning",
]

GlowMood = Literal["navy", "slate", "sepia", "indigo", "sunrise", "parchment", "sage", "amber"]


class StorybookBeatSpec(BaseModel):
    beat_num: int = Field(..., ge=1)
    start_sec: float = Field(..., ge=0.0)
    end_sec: float = Field(..., gt=0.0)
    vignette: VignetteKind
    glow: GlowMood = "navy"
    cam_zoom: float = 1.07
    counter_label: str = ""
    title: str = ""
    title_accent: str = ""
    sub_hook: str = ""
    arabic: str = ""
    translit: str = ""
    quote: str = ""
    citation: str = ""
    cta_line1: str = ""
    cta_keyword: str = ""
    cta_line2: str = ""
    text_position: Literal["above", "split"] = "split"


class NocturnalStorybookProject(BaseModel):
    slug: str
    title: str
    duration_sec: float = Field(..., gt=0.0)
    fps: int = 30
    theme: Literal["dark", "light"] = "dark"
    watermark: str = ""
    beats: list[StorybookBeatSpec]


def _svg_vignette(kind: VignetteKind, theme: Literal["dark", "light"] = "dark") -> str:
    defs = """<defs>
        <radialGradient id="orbGlow" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#FFF5CC"/><stop offset="45%" stop-color="#F4D77B" stop-opacity="0.7"/><stop offset="100%" stop-color="#F4D77B" stop-opacity="0"/></radialGradient>
        <linearGradient id="beamGradDown" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#FFE89E" stop-opacity="0.38"/><stop offset="100%" stop-color="#F4D77B" stop-opacity="0.01"/></linearGradient>
        <linearGradient id="beamGradUp" x1="0" y1="1" x2="0" y2="0"><stop offset="0%" stop-color="#FFE89E" stop-opacity="0.32"/><stop offset="100%" stop-color="#F4D77B" stop-opacity="0.02"/></linearGradient>
        <filter id="softOrbBlur" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="5.5"/></filter>
        <linearGradient id="warmWoodGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#EAD8BC"/><stop offset="100%" stop-color="#CFB48C"/></linearGradient>
        <linearGradient id="skyWashGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#C9DFEE"/><stop offset="65%" stop-color="#F7E8C8"/><stop offset="100%" stop-color="#FDECC8"/></linearGradient>
        <linearGradient id="terracottaGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#DC745B"/><stop offset="100%" stop-color="#A8432E"/></linearGradient>
        <linearGradient id="waterDepthGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#BFE0F0" stop-opacity="0.82"/><stop offset="100%" stop-color="#6FA3C2" stop-opacity="0.88"/></linearGradient>
        <linearGradient id="goldMetalGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#F9DF96"/><stop offset="100%" stop-color="#C98A2C"/></linearGradient>
        <linearGradient id="sageCanopyGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#CFE0CB"/><stop offset="100%" stop-color="#8AA68A"/></linearGradient>
        <linearGradient id="parchmentGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#FBF6EC"/><stop offset="100%" stop-color="#E4D4B8"/></linearGradient>
        <linearGradient id="stoneGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#DDD5C8"/><stop offset="100%" stop-color="#ACA295"/></linearGradient>
      </defs>"""

    upward_kinds = {
        "deep_pearl",
        "golden_tree",
        "night_terrace",
        "pure_vessel",
        "morning_tree_birds",
        "self_reliance_break",
        "subuh_dawn_sajadah",
        "debt_paper_birds",
        "phone_aside_breath",
    }
    is_upward = kind in upward_kinds
    is_light = theme == "light"

    if kind == "broken_chain":
        ray_coords = (450, 118, 450, 420)
        beam_pts = "450,118 355,435 545,435"
        ripple_cx, ripple_cy = 450, 428
    elif kind == "star_compass":
        ray_coords = (500, 115, 350, 462)
        beam_pts = "500,115 265,468 435,468"
        ripple_cx, ripple_cy = 350, 462
    elif kind == "golden_mountain":
        ray_coords = (510, 112, 350, 462)
        beam_pts = "510,112 225,468 475,468"
        ripple_cx, ripple_cy = 350, 462
    elif is_upward:
        ray_coords = (350, 415, 505, 118)
        beam_pts = "505,118 280,435 420,435"
        ripple_cx, ripple_cy = 350, 435
    else:
        ray_coords = (505, 115, 350, 410)
        beam_pts = "505,115 245,478 455,478"
        ripple_cx, ripple_cy = 350, 478

    x1, y1, x2, y2 = ray_coords
    beam_grad = "url(#beamGradUp)" if is_upward else "url(#beamGradDown)"
    ray_dir_cls = "ray-up" if is_upward else "ray-down"
    ray_color = "#E5A93C" if is_light else "#FFF5CC"
    orb_core = "#F4BA4A" if is_light else "#FFF6D6"
    ripple_stroke = "#D89A2B" if is_light else "#F4D77B"

    if is_light:
        sky = f"""
      <circle class="star s1" cx="170" cy="126" r="2.2" fill="#E5A93C" opacity="0.55"/>
      <circle class="star s2" cx="255" cy="82" r="2.0" fill="#D98A4E" opacity="0.45"/>
      <circle class="star s3" cx="580" cy="108" r="2.4" fill="#E5A93C" opacity="0.5"/>
      <circle class="halo-pulse" cx="512" cy="106" r="54" fill="#FDE6A8" opacity="0.65" filter="url(#softOrbBlur)"/>
      <circle class="moon" cx="512" cy="106" r="28" fill="#F2B84B" stroke="#C87A28" stroke-width="1.4" opacity="0.95"/>
      <polygon class="divine-beam" points="{beam_pts}" fill="{beam_grad}" opacity="0"/>
      <line class="light-ray {ray_dir_cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ray_color}" stroke-width="1.8" stroke-linecap="round" opacity="0.82"/>
      <circle class="glow-orb orb-a" cx="350" cy="395" r="16" fill="url(#orbGlow)" filter="url(#softOrbBlur)"/>
      <circle class="glow-orb orb-b" cx="415" cy="285" r="12" fill="url(#orbGlow)" filter="url(#softOrbBlur)"/>
      <circle class="glow-orb orb-c" cx="465" cy="195" r="9" fill="url(#orbGlow)" filter="url(#softOrbBlur)"/>
      <circle class="golden-orb" cx="350" cy="395" r="5.5" fill="{orb_core}"/>
    """
    else:
        sky = f"""
      <circle class="star s1" cx="155" cy="118" r="2.2" fill="#E6E6DF"/>
      <circle class="star s2" cx="242" cy="76" r="1.8" fill="#F4D77B"/>
      <circle class="star s3" cx="565" cy="102" r="2.2" fill="#E6E6DF"/>
      <circle class="star s4" cx="622" cy="164" r="1.8" fill="#F4D77B"/>
      <circle class="star s5" cx="408" cy="68" r="1.6" fill="#E6E6DF"/>
      <path class="moon" d="M505 84 A32 32 0 1 0 539 122 A25 25 0 1 1 505 84 Z" fill="#F4D77B" opacity="0.92"/>
      <polygon class="divine-beam" points="{beam_pts}" fill="{beam_grad}" opacity="0"/>
      <line class="light-ray {ray_dir_cls}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ray_color}" stroke-width="1.6" stroke-linecap="round" opacity="0.88"/>
      <circle class="glow-orb orb-a" cx="350" cy="395" r="15" fill="url(#orbGlow)" filter="url(#softOrbBlur)"/>
      <circle class="glow-orb orb-b" cx="415" cy="285" r="11" fill="url(#orbGlow)" filter="url(#softOrbBlur)"/>
      <circle class="glow-orb orb-c" cx="465" cy="195" r="9" fill="url(#orbGlow)" filter="url(#softOrbBlur)"/>
      <circle class="golden-orb" cx="350" cy="395" r="5.5" fill="{orb_core}"/>
    """

    ripple = "" if is_upward else f"""
      <ellipse class="ground-ripple" cx="{ripple_cx}" cy="{ripple_cy}" rx="48" ry="12" fill="none" stroke="{ripple_stroke}" stroke-width="1.5" opacity="0"/>
      <ellipse class="ground-ripple-2" cx="{ripple_cx}" cy="{ripple_cy}" rx="78" ry="19" fill="none" stroke="{ripple_stroke}" stroke-width="1.1" opacity="0"/>
    """

    body = ""
    if kind == "mosque_lantern":
        body = """
      <path class="fill-layer" d="M135 486 V350 Q350 200 565 350 V486 Z" fill="#0B1F38"/>
      <path class="draw-line" d="M135 486 V350 Q350 200 565 350 V486" fill="none" stroke="#E6E6DF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
      <path class="draw-line" d="M165 486 V362 Q350 232 535 362 V486" fill="none" stroke="#C29D63" stroke-width="1.1" opacity="0.45"/>
      <path class="fill-layer" d="M224 486 V382 A126 126 0 0 1 476 382 V486 Z" fill="#132F4C"/>
      <path class="draw-line" d="M224 486 V382 A126 126 0 0 1 476 382 V486" fill="none" stroke="#C29D63" stroke-width="1.8" stroke-linecap="round"/>
      <path class="draw-line" d="M256 486 V396 A94 94 0 0 1 444 396 V486" fill="none" stroke="#E6E6DF" stroke-width="1.2" opacity="0.42"/>
      <rect class="fill-layer" x="206" y="382" width="18" height="104" fill="#163554" stroke="#C29D63" stroke-width="1.2"/>
      <rect class="fill-layer" x="476" y="382" width="18" height="104" fill="#163554" stroke="#C29D63" stroke-width="1.2"/>
      <g class="lantern-sway" style="transform-origin: 350px 250px;">
        <line x1="350" y1="250" x2="350" y2="318" stroke="#C29D63" stroke-width="2" stroke-linecap="round"/>
        <circle cx="350" cy="316" r="4" fill="#C29D63"/>
        <circle class="halo-pulse" cx="350" cy="396" r="54" fill="#FFE89E" opacity="0.18" filter="url(#softOrbBlur)"/>
        <path d="M332 326 Q350 308 368 326 Z" fill="#C29D63" stroke="#E6E6DF" stroke-width="1.3"/>
        <polygon points="324,326 376,326 388,360 312,360" fill="#8D4B3B" stroke="#E6E6DF" stroke-width="1.5" stroke-linejoin="round"/>
        <rect x="320" y="360" width="60" height="70" rx="5" fill="#F4D77B" fill-opacity="0.25" stroke="#E6E6DF" stroke-width="1.7"/>
        <line x1="338" y1="360" x2="338" y2="430" stroke="#C29D63" stroke-width="1.1" opacity="0.65"/>
        <line x1="362" y1="360" x2="362" y2="430" stroke="#C29D63" stroke-width="1.1" opacity="0.65"/>
        <polygon points="324,430 376,430 362,444 338,444" fill="#8D4B3B" stroke="#E6E6DF" stroke-width="1.3"/>
        <circle cx="350" cy="395" r="14" fill="#FFF3C4"/>
      </g>
      <path class="draw-line" d="M95 486 Q350 482 605 486" fill="none" stroke="#E6E6DF" stroke-width="1.6" stroke-linecap="round"/>
    """
    elif kind == "deep_pearl":
        body = """
      <path class="wave-back fill-layer" d="M55 276 Q165 248 275 276 T495 276 T645 276 V530 H55 Z" fill="#091B2E"/>
      <path class="wave-back draw-line" d="M55 276 Q165 248 275 276 T495 276 T645 276" fill="none" stroke="#E6E6DF" stroke-width="1.6" stroke-linecap="round"/>
      <path class="wave-front fill-layer" d="M55 322 Q180 348 300 322 T540 322 T645 322 V530 H55 Z" fill="#102A44" fill-opacity="0.7"/>
      <path class="wave-front draw-line" d="M55 322 Q180 348 300 322 T540 322 T645 322" fill="none" stroke="#E6E6DF" stroke-width="1.3" opacity="0.6" stroke-linecap="round"/>
      <path class="draw-line" d="M120 495 Q110 435 130 390 M138 495 Q150 445 138 405 M565 495 Q578 440 555 392" fill="none" stroke="#2D5A7B" stroke-width="2.2" stroke-linecap="round"/>
      <g class="bubbles" fill="none" stroke="#E6E6DF" stroke-width="1.2" opacity="0.65">
        <circle cx="318" cy="378" r="4"/><circle cx="382" cy="350" r="5.5"/><circle cx="348" cy="318" r="3"/><circle cx="362" cy="294" r="2.2"/>
      </g>
      <g class="whale-bob">
        <path class="fill-layer" d="M254 452 Q350 488 446 452 Q350 438 254 452 Z" fill="#173859"/>
        <path class="draw-line" d="M254 452 Q350 488 446 452 Q350 438 254 452 Z" fill="none" stroke="#E6E6DF" stroke-width="1.8" stroke-linejoin="round"/>
        <path class="shell-top" style="transform-origin:350px 446px;" d="M258 444 Q350 368 442 444" fill="#1E466E" stroke="#E6E6DF" stroke-width="1.8" stroke-linecap="round"/>
        <path class="draw-line" d="M300 440 L316 396 M350 442 V384 M400 440 L384 396" fill="none" stroke="#C29D63" stroke-width="1.1" opacity="0.55"/>
        <circle class="halo-pulse" cx="350" cy="426" r="38" fill="#FFE89E" opacity="0.26" filter="url(#softOrbBlur)"/>
        <circle cx="350" cy="426" r="17" fill="#FFF3C4" stroke="#E6E6DF" stroke-width="1.6"/>
      </g>
    """
    elif kind == "broken_chain":
        body = """
      <g class="cloud-drift">
        <path class="fill-layer" d="M110 278 Q102 244 136 238 Q158 208 202 218 Q238 210 254 240 Q282 246 276 276 Z" fill="#5D6773"/>
        <path class="draw-line" d="M110 278 Q102 244 136 238 Q158 208 202 218 Q238 210 254 240 Q282 246 276 276 Z" fill="none" stroke="#E6E6DF" stroke-width="1.6" stroke-linejoin="round"/>
        <path class="fill-layer" d="M210 296 Q205 276 228 272 Q245 254 274 262 Q294 256 304 276 Q320 282 316 296 Z" fill="#46505B" opacity="0.85"/>
      </g>
      <path class="draw-line" d="M130 436 Q360 430 590 436" fill="none" stroke="#E6E6DF" stroke-width="1.4" opacity="0.5" stroke-linecap="round"/>
      <g class="chain-left" stroke="#E6E6DF" stroke-width="2.4">
        <rect class="draw-line" x="255" y="392" width="70" height="30" rx="15" transform="rotate(-10 290 407)" fill="#3B434D"/>
        <rect class="draw-line" x="318" y="380" width="66" height="30" rx="15" transform="rotate(-18 351 395)" fill="#4A535E"/>
      </g>
      <g class="chain-right" stroke="#E6E6DF" stroke-width="2.4">
        <rect class="draw-line" x="516" y="380" width="66" height="30" rx="15" transform="rotate(18 549 395)" fill="#4A535E"/>
        <rect class="draw-line" x="576" y="392" width="70" height="30" rx="15" transform="rotate(10 611 407)" fill="#3B434D"/>
      </g>
      <circle class="halo-pulse" cx="450" cy="390" r="42" fill="#FFE89E" opacity="0.3" filter="url(#softOrbBlur)"/>
      <path class="chain-spark" d="M450 334 V442 M404 388 H496 M418 356 L482 420 M482 356 L418 420" stroke="#FFF3C4" stroke-width="2.4" stroke-linecap="round"/>
    """
    elif kind == "star_compass":
        body = """
      <path class="fill-layer" d="M55 438 Q195 398 350 432 T645 416 V530 H55 Z" fill="#4E3B26"/>
      <path class="fill-layer" d="M55 468 Q220 438 365 462 T645 446 V530 H55 Z" fill="#6A5236"/>
      <path class="draw-line" d="M55 438 Q195 398 350 432 T645 416" fill="none" stroke="#E6E6DF" stroke-width="1.5" stroke-linecap="round"/>
      <path class="draw-line" d="M135 446 Q185 436 235 446 M460 444 Q515 432 565 442" fill="none" stroke="#C29D63" stroke-width="1" opacity="0.45"/>
      <line class="draw-line" x1="350" y1="366" x2="350" y2="466" stroke="#C29D63" stroke-width="2.5" stroke-linecap="round"/>
      <circle class="fill-layer" cx="350" cy="354" r="84" fill="#171A22"/>
      <circle class="draw-line" cx="350" cy="354" r="84" fill="none" stroke="#C29D63" stroke-width="2.8"/>
      <circle class="draw-line" cx="350" cy="354" r="70" fill="none" stroke="#E6E6DF" stroke-width="1.2" stroke-dasharray="4 6"/>
      <path class="draw-line" d="M350 276 V292 M350 416 V432 M272 354 H288 M412 354 H428 M296 300 L306 310 M404 300 L394 310" stroke="#F4D77B" stroke-width="1.8" stroke-linecap="round"/>
      <g class="compass-needle" style="transform-origin:350px 354px;">
        <polygon points="350,288 364,354 350,366 336,354" fill="#D96B52" stroke="#E6E6DF" stroke-width="1.3" stroke-linejoin="round"/>
        <polygon points="350,420 364,354 350,366 336,354" fill="#E6E6DF" opacity="0.72"/>
      </g>
      <circle cx="350" cy="354" r="8" fill="#FFF3C4"/>
    """
    elif kind == "golden_tree":
        body = """
      <path class="fill-layer" d="M60 478 Q210 458 350 476 T640 468 V530 H60 Z" fill="#2A241C" opacity="0.5"/>
      <path class="draw-line" d="M90 478 Q350 472 610 478" fill="none" stroke="#E6E6DF" stroke-width="1.6" stroke-linecap="round"/>
      <path class="draw-line" d="M350 478 V322 Q350 284 308 260 M350 366 Q350 308 396 268" fill="none" stroke="#8D5B42" stroke-width="13" stroke-linecap="round"/>
      <g class="canopy-sway" style="transform-origin:350px 320px;">
        <circle class="fill-layer" cx="350" cy="252" r="82" fill="#1F3A32" stroke="#E6E6DF" stroke-width="1.6"/>
        <circle class="fill-layer" cx="278" cy="300" r="56" fill="#193029" stroke="#E6E6DF" stroke-width="1.5"/>
        <circle class="fill-layer" cx="422" cy="300" r="56" fill="#193029" stroke="#E6E6DF" stroke-width="1.5"/>
        <circle class="fill-layer" cx="316" cy="228" r="42" fill="#27473D" stroke="#E6E6DF" stroke-width="1.2"/>
        <circle cx="332" cy="248" r="3.5" fill="#F4D77B"/><circle cx="390" cy="288" r="3.5" fill="#F4D77B"/><circle cx="294" cy="306" r="3" fill="#F4D77B"/>
      </g>
      <path class="draw-line" d="M262 478 Q308 514 350 492 Q392 514 438 478 M296 496 Q350 532 404 496" fill="none" stroke="#F4D77B" stroke-width="2.4" stroke-linecap="round"/>
    """
    elif kind == "minaret_clock":
        body = """
      <path class="fill-layer" d="M165 488 V402 Q230 356 294 402 V488 Z" fill="#141933" stroke="#E6E6DF" stroke-width="1.3"/>
      <path class="fill-layer" d="M406 488 V402 Q470 356 535 402 V488 Z" fill="#141933" stroke="#E6E6DF" stroke-width="1.3"/>
      <path class="fill-layer" d="M286 488 V252 H414 V488 Z" fill="#181F3D"/>
      <path class="draw-line" d="M286 488 V252 H414 V488" fill="none" stroke="#E6E6DF" stroke-width="1.8" stroke-linejoin="round"/>
      <rect class="fill-layer" x="274" y="252" width="152" height="12" rx="4" fill="#C29D63" stroke="#E6E6DF" stroke-width="1.3"/>
      <path class="fill-layer" d="M284 252 Q350 164 416 252 Z" fill="#C29D63"/>
      <path class="draw-line" d="M284 252 Q350 164 416 252 Z" fill="none" stroke="#E6E6DF" stroke-width="1.6" stroke-linejoin="round"/>
      <path class="draw-line" d="M320 488 V422 A30 30 0 0 1 380 422 V488" fill="none" stroke="#C29D63" stroke-width="1.8" stroke-linecap="round"/>
      <circle class="fill-layer" cx="350" cy="332" r="44" fill="#111526" stroke="#F4D77B" stroke-width="2.4"/>
      <circle class="draw-line" cx="350" cy="332" r="36" fill="none" stroke="#E6E6DF" stroke-width="1" stroke-dasharray="2 7"/>
      <line x1="350" y1="332" x2="350" y2="300" stroke="#FFF3C4" stroke-width="2.8" stroke-linecap="round"/>
      <line class="clock-hand" style="transform-origin:350px 332px;" x1="350" y1="332" x2="375" y2="344" stroke="#D96B52" stroke-width="2.8" stroke-linecap="round"/>
    """
    elif kind == "night_terrace":
        body = """
      <path class="draw-line" d="M125 362 H575 M145 362 V442 M235 362 V442 M465 362 V442 M555 362 V442" fill="none" stroke="#E6E6DF" stroke-width="1.3" opacity="0.38"/>
      <path class="draw-line" d="M100 442 Q350 438 600 442" fill="none" stroke="#E6E6DF" stroke-width="1.8" stroke-linecap="round"/>
      <g class="fill-layer">
        <polygon points="155,448 430,448 476,522 114,522" fill="#8D4B3B" stroke="#E6E6DF" stroke-width="1.6" stroke-linejoin="round"/>
        <polygon points="175,458 412,458 446,508 144,508" fill="none" stroke="#C29D63" stroke-width="1.7" stroke-linejoin="round"/>
        <path d="M262 508 V482 Q294 464 326 482 V508" fill="none" stroke="#C29D63" stroke-width="1.3" opacity="0.75"/>
        <rect x="472" y="392" width="46" height="46" rx="6" fill="#A66E4E" stroke="#E6E6DF" stroke-width="1.6"/>
        <path d="M518 404 H532 A8 8 0 0 1 532 426 H518" fill="none" stroke="#E6E6DF" stroke-width="1.6"/>
        <ellipse cx="495" cy="440" rx="34" ry="5" fill="#C29D63" opacity="0.55"/>
      </g>
      <path class="steam-rise" d="M486 378 Q495 358 486 340 M504 378 Q513 358 504 340" fill="none" stroke="#FFE89E" stroke-width="1.8" stroke-linecap="round"/>
    """
    elif kind == "morning_window":
        body = """
      <ellipse class="fill-layer" cx="350" cy="472" rx="195" ry="11" fill="rgba(30, 36, 43, 0.11)"/>
      <path class="fill-layer" d="M168 468 V284 Q350 156 532 284 V468 Z" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="1.9" stroke-linejoin="round"/>
      <path class="fill-layer" d="M218 454 V304 A132 132 0 0 1 482 304 V454 Z" fill="url(#skyWashGrad)"/>
      <path class="fill-layer" d="M218 454 Q295 414 375 432 T482 422 V454 Z" fill="url(#sageCanopyGrad)" opacity="0.78"/>
      <path class="fill-layer" d="M375 436 V406 Q396 386 417 406 V436 Z" fill="#EFE6D5" stroke="#1E242B" stroke-width="1.2" opacity="0.75"/>
      <path class="fill-layer" d="M242 446 V310 A108 108 0 0 1 458 310 V446 Z" fill="#FDE6A8" fill-opacity="0.34"/>
      <path class="draw-line" d="M218 454 V304 A132 132 0 0 1 482 304 V454" fill="none" stroke="#1E242B" stroke-width="2" stroke-linecap="round"/>
      <path class="draw-line" d="M242 446 V310 A108 108 0 0 1 458 310 V446" fill="none" stroke="#C85A42" stroke-width="1.4" opacity="0.72"/>
      <line class="draw-line" x1="350" y1="176" x2="350" y2="454" stroke="#1E242B" stroke-width="1.2" opacity="0.38"/>
      <line class="draw-line" x1="218" y1="334" x2="482" y2="334" stroke="#1E242B" stroke-width="1.2" opacity="0.38"/>
      <rect class="fill-layer" x="125" y="468" width="450" height="14" rx="4" fill="url(#warmWoodGrad)" stroke="#1E242B" stroke-width="1.7"/>
      <g class="fill-layer">
        <rect x="324" y="416" width="52" height="46" rx="6" fill="url(#terracottaGrad)" stroke="#1E242B" stroke-width="1.7"/>
        <line x1="332" y1="422" x2="368" y2="422" stroke="#F9DF96" stroke-width="1.4" opacity="0.7" stroke-linecap="round"/>
        <path d="M376 426 H391 A8 8 0 0 1 391 448 H376" fill="none" stroke="#1E242B" stroke-width="1.7"/>
        <ellipse cx="350" cy="464" rx="38" ry="5" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="1.3"/>
      </g>
      <path class="steam-rise" d="M340 404 Q350 382 340 364 M360 404 Q370 382 360 364" fill="none" stroke="#C87A28" stroke-width="1.9" stroke-linecap="round"/>
    """
    elif kind == "parchment_quill":
        body = """
      <ellipse class="fill-layer" cx="345" cy="474" rx="205" ry="12" fill="rgba(30, 36, 43, 0.11)"/>
      <path class="draw-line" d="M110 472 Q350 468 590 472" fill="none" stroke="#1E242B" stroke-width="1.8" stroke-linecap="round"/>
      <rect class="fill-layer" x="172" y="292" width="336" height="24" rx="12" fill="url(#warmWoodGrad)" stroke="#1E242B" stroke-width="1.7"/>
      <circle class="fill-layer" cx="166" cy="304" r="9" fill="url(#goldMetalGrad)" stroke="#1E242B" stroke-width="1.4"/>
      <circle class="fill-layer" cx="514" cy="304" r="9" fill="url(#goldMetalGrad)" stroke="#1E242B" stroke-width="1.4"/>
      <path class="fill-layer" d="M192 316 Q350 308 488 316 L474 452 Q350 444 178 452 Z" fill="url(#parchmentGrad)"/>
      <path class="draw-line" d="M192 316 Q350 308 488 316 L474 452 Q350 444 178 452 Z" fill="none" stroke="#1E242B" stroke-width="1.8" stroke-linejoin="round"/>
      <rect class="fill-layer" x="162" y="444" width="334" height="24" rx="12" fill="url(#warmWoodGrad)" stroke="#1E242B" stroke-width="1.7"/>
      <path class="draw-line" d="M230 348 H442 M226 378 H424 M222 408 H382" fill="none" stroke="#7A736A" stroke-width="1.7" stroke-linecap="round"/>
      <circle class="fill-layer" cx="242" cy="422" r="15" fill="url(#terracottaGrad)" stroke="#1E242B" stroke-width="1.4"/>
      <rect class="fill-layer" x="488" y="422" width="36" height="46" rx="7" fill="#2F353D" stroke="#1E242B" stroke-width="1.7"/>
      <rect class="fill-layer" x="495" y="415" width="22" height="9" rx="2" fill="url(#goldMetalGrad)" stroke="#1E242B" stroke-width="1.2"/>
      <g class="lantern-sway" style="transform-origin:452px 412px;">
        <path class="fill-layer" d="M452 412 Q492 332 542 288 Q524 356 466 416 Z" fill="url(#terracottaGrad)" stroke="#1E242B" stroke-width="1.7" stroke-linejoin="round"/>
        <line x1="458" y1="414" x2="532" y2="300" stroke="#FBF6EC" stroke-width="1.3"/>
      </g>
    """
    elif kind == "pure_vessel":
        body = """
      <ellipse class="fill-layer" cx="350" cy="476" rx="145" ry="12" fill="rgba(30, 36, 43, 0.12)"/>
      <path class="draw-line" d="M115 476 Q350 472 585 476" fill="none" stroke="#1E242B" stroke-width="1.8" stroke-linecap="round"/>
      <path class="fill-layer" d="M266 300 H434 L418 326 H282 Z" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="1.8" stroke-linejoin="round"/>
      <path class="fill-layer" d="M282 326 Q230 394 266 472 H434 Q470 394 418 326 Z" fill="#E6F1F7"/>
      <path class="draw-line" d="M282 326 Q230 394 266 472 H434 Q470 394 418 326 Z" fill="none" stroke="#1E242B" stroke-width="2" stroke-linejoin="round"/>
      <path class="draw-line" d="M424 348 Q480 344 478 394 Q476 430 438 430" fill="none" stroke="#1E242B" stroke-width="2.4" stroke-linecap="round"/>
      <path class="wave-back fill-layer" d="M258 380 Q350 364 442 380 V468 H258 Z" fill="url(#waterDepthGrad)"/>
      <path class="wave-back draw-line" d="M258 380 Q350 364 442 380" fill="none" stroke="#1E242B" stroke-width="1.6" stroke-linecap="round"/>
      <path class="wave-front draw-line" d="M262 414 Q350 428 438 414" fill="none" stroke="#FFFFFF" stroke-width="1.5" opacity="0.72" stroke-linecap="round"/>
      <path class="draw-line" d="M292 346 Q276 384 282 444" fill="none" stroke="#FFFFFF" stroke-width="2.2" opacity="0.55" stroke-linecap="round"/>
      <circle class="halo-pulse" cx="350" cy="382" r="40" fill="#FDE6A8" opacity="0.62" filter="url(#softOrbBlur)"/>
    """
    elif kind == "morning_tree_birds":
        body = """
      <ellipse class="fill-layer" cx="350" cy="482" rx="175" ry="12" fill="rgba(30, 36, 43, 0.12)"/>
      <path class="fill-layer" d="M75 480 Q215 456 350 474 T625 466 V518 H75 Z" fill="#EFE6D5" opacity="0.65"/>
      <path class="draw-line" d="M95 480 Q350 475 605 480" fill="none" stroke="#1E242B" stroke-width="1.8" stroke-linecap="round"/>
      <path class="draw-line" d="M280 480 Q320 510 350 488 Q380 510 420 480" fill="none" stroke="#C87A28" stroke-width="2.4" stroke-linecap="round"/>
      <path class="draw-line" d="M350 480 V318 Q350 282 306 254 M350 366 Q350 308 400 266" fill="none" stroke="#8C5E3C" stroke-width="14" stroke-linecap="round"/>
      <g class="canopy-sway" style="transform-origin:350px 320px;">
        <circle class="fill-layer" cx="350" cy="244" r="84" fill="url(#sageCanopyGrad)" stroke="#1E242B" stroke-width="1.8"/>
        <circle class="fill-layer" cx="274" cy="296" r="60" fill="url(#sageCanopyGrad)" stroke="#1E242B" stroke-width="1.7"/>
        <circle class="fill-layer" cx="426" cy="296" r="60" fill="url(#sageCanopyGrad)" stroke="#1E242B" stroke-width="1.7"/>
        <circle class="fill-layer" cx="316" cy="218" r="44" fill="#D4E3D0" stroke="#1E242B" stroke-width="1.4"/>
        <circle class="fill-layer" cx="392" cy="224" r="40" fill="#D4E3D0" stroke="#1E242B" stroke-width="1.4"/>
        <circle cx="332" cy="248" r="4.5" fill="#F2B84B"/><circle cx="388" cy="286" r="4.5" fill="#F2B84B"/><circle cx="290" cy="304" r="4" fill="#F2B84B"/>
      </g>
      <g class="cloud-drift" stroke="#1E242B" stroke-width="1.9" fill="none" stroke-linecap="round">
        <path d="M438 192 Q452 178 464 192 Q476 178 490 192"/>
        <path d="M482 164 Q493 153 503 164 Q513 153 524 164"/>
        <path d="M412 162 Q422 152 431 162 Q440 152 450 162"/>
      </g>
    """
    elif kind == "golden_mountain":
        body = """
      <ellipse class="fill-layer" cx="350" cy="474" rx="255" ry="12" fill="rgba(30, 36, 43, 0.12)"/>
      <path class="fill-layer" d="M68 472 L215 266 L325 398 L442 220 L632 472 Z" fill="url(#stoneGrad)"/>
      <path class="fill-layer" d="M325 398 L442 220 L632 472 Z" fill="url(#goldMetalGrad)" fill-opacity="0.72"/>
      <path class="fill-layer" d="M122 472 L245 340 L348 472 Z" fill="#BEB3A4"/>
      <path class="draw-line" d="M68 472 L215 266 L325 398 L442 220 L632 472" fill="none" stroke="#1E242B" stroke-width="2" stroke-linejoin="round"/>
      <path class="draw-line" d="M442 220 L414 294 L446 312 L428 364" fill="none" stroke="#C87A28" stroke-width="1.8" stroke-linecap="round"/>
      <path class="draw-line" d="M55 472 Q350 468 645 472" fill="none" stroke="#1E242B" stroke-width="1.9" stroke-linecap="round"/>
    """
    elif kind == "horizon_path":
        body = """
      <path class="fill-layer" d="M55 382 Q210 346 350 372 T645 360 V530 H55 Z" fill="url(#parchmentGrad)"/>
      <path class="draw-line" d="M55 382 Q210 346 350 372 T645 360" fill="none" stroke="#1E242B" stroke-width="1.8" stroke-linecap="round"/>
      <path class="fill-layer" d="M332 370 Q312 440 226 518 H474 Q388 440 368 370 Z" fill="url(#warmWoodGrad)"/>
      <path class="draw-line" d="M332 370 Q312 440 226 518 M368 370 Q388 440 474 518" fill="none" stroke="#1E242B" stroke-width="2" stroke-linecap="round"/>
      <ellipse class="fill-layer" cx="350" cy="442" rx="22" ry="6" fill="#EFE6D5" stroke="#1E242B" stroke-width="1.2"/>
      <ellipse class="fill-layer" cx="350" cy="482" rx="34" ry="8" fill="#EFE6D5" stroke="#1E242B" stroke-width="1.3"/>
      <path class="draw-line" d="M210 426 Q216 406 206 394 M218 426 Q226 410 222 398 M478 418 Q484 398 474 386" fill="none" stroke="#7A8C72" stroke-width="1.9" stroke-linecap="round"/>
    """
    elif kind == "debt_thought_cloud":
        body = """
      <ellipse class="fill-layer" cx="350" cy="488" rx="235" ry="12" fill="rgba(30, 36, 43, 0.12)"/>
      <path class="draw-line" d="M95 476 Q350 471 605 476" fill="none" stroke="#1E242B" stroke-width="2.0" stroke-linecap="round"/>
      <rect class="fill-layer" x="115" y="476" width="470" height="20" rx="4" fill="url(#warmWoodGrad)" stroke="#1E242B" stroke-width="1.4"/>
      <g class="fill-layer">
        <polygon points="148,476 248,440 310,452 214,476" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="1.6" stroke-linejoin="round"/>
        <line x1="176" y1="464" x2="246" y2="452" stroke="#C85A42" stroke-width="1.6" stroke-linecap="round"/>
        <line x1="192" y1="470" x2="266" y2="458" stroke="#7A736A" stroke-width="1.3" stroke-linecap="round"/>
        <rect x="454" y="432" width="44" height="42" rx="6" fill="url(#terracottaGrad)" stroke="#1E242B" stroke-width="1.7"/>
        <path d="M498 442 H511 A7 7 0 0 1 511 462 H498" fill="none" stroke="#1E242B" stroke-width="1.6"/>
      </g>
      <g class="fill-layer">
        <path d="M282 476 Q286 424 350 422 Q414 424 418 476 Z" fill="url(#stoneGrad)" stroke="#1E242B" stroke-width="1.9" stroke-linejoin="round"/>
        <path d="M322 424 Q350 436 378 424" fill="none" stroke="#1E242B" stroke-width="1.4"/>
        <circle cx="350" cy="382" r="34" fill="#EFE4D6" stroke="#1E242B" stroke-width="1.9"/>
        <path d="M320 375 Q330 346 354 346 Q378 346 382 375" fill="#3B3F46" stroke="#1E242B" stroke-width="1.5"/>
        <path d="M322 442 Q308 414 324 398" fill="none" stroke="#1E242B" stroke-width="1.9" stroke-linecap="round"/>
      </g>
      <circle class="fill-layer" cx="352" cy="328" r="6" fill="#D6CFC4" stroke="#1E242B" stroke-width="1.3"/>
      <circle class="fill-layer" cx="348" cy="305" r="9.5" fill="#CFC8BC" stroke="#1E242B" stroke-width="1.4"/>
      <g class="cloud-drift">
        <path class="fill-layer" d="M206 278 Q190 232 242 220 Q272 176 340 188 Q402 172 428 214 Q482 220 470 272 Q456 292 418 286 Q350 296 254 286 Q218 290 206 278 Z" fill="url(#stoneGrad)" stroke="#1E242B" stroke-width="1.9" stroke-linejoin="round"/>
        <path class="draw-line" d="M264 242 Q288 214 308 244 Q328 270 350 232 Q372 204 394 244 Q412 268 432 234" fill="none" stroke="#C85A42" stroke-width="2.4" stroke-linecap="round"/>
        <circle class="draw-line" cx="286" cy="222" r="12" fill="none" stroke="#1E242B" stroke-width="1.5" stroke-dasharray="3 3"/>
        <path class="draw-line" d="M402 214 L416 228 M416 214 L402 228" stroke="#7A736A" stroke-width="1.6" stroke-linecap="round"/>
      </g>
    """
    elif kind == "burdened_traveler":
        body = """
      <path class="fill-layer" d="M70 472 Q210 448 350 462 T630 452 V520 H70 Z" fill="url(#parchmentGrad)"/>
      <path class="draw-line" d="M70 472 Q210 448 350 462 T630 452" fill="none" stroke="#1E242B" stroke-width="1.8" stroke-linecap="round"/>
      <g class="whale-bob">
        <circle class="fill-layer" cx="326" cy="356" r="22" fill="#EFE4D6" stroke="#1E242B" stroke-width="1.9"/>
        <path class="fill-layer" d="M306 378 Q330 378 346 466 H294 Z" fill="url(#stoneGrad)" stroke="#1E242B" stroke-width="1.9" stroke-linejoin="round"/>
        <line x1="348" y1="366" x2="368" y2="466" stroke="#8C5E3C" stroke-width="2.6" stroke-linecap="round"/>
        <path class="fill-layer" d="M236 338 Q222 290 278 286 Q322 290 318 344 Q288 372 236 338 Z" fill="url(#stoneGrad)" stroke="#1E242B" stroke-width="2.0"/>
        <path class="draw-line" d="M262 302 L292 352 M246 322 L298 312" fill="none" stroke="#7A736A" stroke-width="1.4"/>
      </g>
      <path class="draw-line" d="M408 462 Q478 440 562 456" fill="none" stroke="#C85A42" stroke-width="1.6" stroke-dasharray="6 7"/>
    """
    elif kind == "halal_scale":
        body = """
      <ellipse class="fill-layer" cx="350" cy="476" rx="165" ry="11" fill="rgba(30, 36, 43, 0.12)"/>
      <path class="draw-line" d="M115 474 Q350 470 585 474" fill="none" stroke="#1E242B" stroke-width="1.8" stroke-linecap="round"/>
      <path class="fill-layer" d="M304 474 Q350 444 396 474 Z" fill="url(#warmWoodGrad)" stroke="#1E242B" stroke-width="1.7"/>
      <line class="draw-line" x1="350" y1="252" x2="350" y2="462" stroke="#1E242B" stroke-width="2.8" stroke-linecap="round"/>
      <circle cx="350" cy="248" r="8" fill="url(#goldMetalGrad)" stroke="#1E242B" stroke-width="1.6"/>
      <g class="canopy-sway" style="transform-origin:350px 274px;">
        <line class="draw-line" x1="205" y1="286" x2="495" y2="262" stroke="#1E242B" stroke-width="2.6" stroke-linecap="round"/>
        <path class="fill-layer" d="M162 364 Q205 398 248 364 Z" fill="url(#stoneGrad)" stroke="#1E242B" stroke-width="1.7"/>
        <path class="fill-layer" d="M448 338 Q495 378 542 338 Z" fill="url(#goldMetalGrad)" stroke="#1E242B" stroke-width="1.8"/>
        <line x1="205" y1="286" x2="174" y2="364" stroke="#7A736A" stroke-width="1.3"/>
        <line x1="205" y1="286" x2="236" y2="364" stroke="#7A736A" stroke-width="1.3"/>
        <line x1="495" y1="262" x2="460" y2="338" stroke="#C87A28" stroke-width="1.5"/>
        <line x1="495" y1="262" x2="530" y2="338" stroke="#C87A28" stroke-width="1.5"/>
        <circle class="halo-pulse" cx="495" cy="332" r="28" fill="#FDE6A8" opacity="0.68" filter="url(#softOrbBlur)"/>
      </g>
    """
    elif kind == "self_reliance_break":
        body = """
      <path class="draw-line" d="M100 474 Q350 470 600 474" fill="none" stroke="#1E242B" stroke-width="1.7" stroke-linecap="round"/>
      <g class="chain-left" stroke="#1E242B" stroke-width="2.2">
        <rect class="draw-line" x="142" y="388" width="72" height="32" rx="16" transform="rotate(-10 178 404)" fill="#D6CFC4"/>
        <rect class="draw-line" x="208" y="376" width="68" height="32" rx="16" transform="rotate(-18 242 392)" fill="#C7BEB2"/>
      </g>
      <g class="chain-right" stroke="#1E242B" stroke-width="2.2">
        <rect class="draw-line" x="424" y="376" width="68" height="32" rx="16" transform="rotate(18 458 392)" fill="#C7BEB2"/>
        <rect class="draw-line" x="486" y="388" width="72" height="32" rx="16" transform="rotate(10 522 404)" fill="#D6CFC4"/>
      </g>
      <circle class="halo-pulse" cx="350" cy="378" r="42" fill="#FDE6A8" opacity="0.78" filter="url(#softOrbBlur)"/>
      <path class="chain-spark" d="M350 326 V430 M302 378 H398 M318 346 L382 410 M382 346 L318 410" stroke="#C85A42" stroke-width="2.6" stroke-linecap="round"/>
    """
    elif kind == "saved_phone_morning":
        body = """
      <ellipse class="fill-layer" cx="350" cy="480" rx="185" ry="12" fill="rgba(30, 36, 43, 0.11)"/>
      <rect class="fill-layer" x="125" y="472" width="450" height="16" rx="4" fill="url(#warmWoodGrad)" stroke="#1E242B" stroke-width="1.6"/>
      <g class="whale-bob">
        <rect class="fill-layer" x="268" y="218" width="164" height="254" rx="22" fill="#2A3038" stroke="#1E242B" stroke-width="2.0"/>
        <rect class="fill-layer" x="280" y="236" width="140" height="214" rx="12" fill="url(#skyWashGrad)" stroke="#1E242B" stroke-width="1.3"/>
        <line x1="330" y1="227" x2="370" y2="227" stroke="#7A736A" stroke-width="2.5" stroke-linecap="round"/>
        <path class="fill-layer" d="M322 276 H378 V352 L350 332 L322 352 Z" fill="url(#terracottaGrad)" stroke="#1E242B" stroke-width="1.8" stroke-linejoin="round"/>
        <circle class="halo-pulse" cx="350" cy="312" r="34" fill="#FDE6A8" opacity="0.55" filter="url(#softOrbBlur)"/>
        <path class="draw-line" d="M302 384 H398 M312 406 H388 M326 428 H374" fill="none" stroke="#1E242B" stroke-width="1.8" stroke-linecap="round" opacity="0.65"/>
      </g>
      <g class="fill-layer">
        <rect x="466" y="428" width="42" height="44" rx="5" fill="url(#terracottaGrad)" stroke="#1E242B" stroke-width="1.6"/>
        <path d="M508 438 H520 A7 7 0 0 1 520 456 H508" fill="none" stroke="#1E242B" stroke-width="1.6"/>
      </g>
      <path class="steam-rise" d="M480 416 Q488 398 480 382 M496 416 Q504 398 496 382" fill="none" stroke="#C87A28" stroke-width="1.6" stroke-linecap="round"/>
    """
    elif kind == "hurry_clock_bills":
        body = """
      <ellipse class="fill-layer" cx="350" cy="480" rx="195" ry="12" fill="rgba(30, 36, 43, 0.11)"/>
      <path class="draw-line" d="M115 474 Q350 470 585 474" fill="none" stroke="#1E242B" stroke-width="1.8" stroke-linecap="round"/>
      <g class="fill-layer">
        <rect x="178" y="416" width="126" height="58" rx="4" transform="rotate(-8 241 445)" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="1.6"/>
        <rect x="192" y="402" width="126" height="58" rx="4" transform="rotate(4 255 431)" fill="url(#stoneGrad)" stroke="#1E242B" stroke-width="1.6"/>
        <line x1="212" y1="420" x2="292" y2="424" stroke="#C85A42" stroke-width="2" stroke-linecap="round"/>
        <line x1="212" y1="436" x2="276" y2="440" stroke="#7A736A" stroke-width="1.6" stroke-linecap="round"/>
      </g>
      <g class="fill-layer">
        <circle cx="420" cy="346" r="76" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="2.2"/>
        <circle cx="420" cy="346" r="64" fill="#FFFFFF" fill-opacity="0.7" stroke="#C85A42" stroke-width="1.3" stroke-dasharray="3 7"/>
        <line x1="420" y1="346" x2="420" y2="302" stroke="#1E242B" stroke-width="3.2" stroke-linecap="round"/>
        <line class="clock-hand" style="transform-origin:420px 346px;" x1="420" y1="346" x2="458" y2="362" stroke="#C85A42" stroke-width="3" stroke-linecap="round"/>
        <circle cx="420" cy="346" r="6" fill="#C85A42"/>
      </g>
      <path class="draw-line" d="M352 252 Q380 234 408 244 M466 254 Q492 272 498 298" fill="none" stroke="#C85A42" stroke-width="2" stroke-linecap="round"/>
    """
    elif kind == "three_steps_notebook":
        body = """
      <ellipse class="fill-layer" cx="350" cy="482" rx="190" ry="12" fill="rgba(30, 36, 43, 0.11)"/>
      <path class="fill-layer" d="M192 256 H508 A14 14 0 0 1 522 270 V464 A14 14 0 0 1 508 478 H192 A14 14 0 0 1 178 464 V270 A14 14 0 0 1 192 256 Z" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="2.0"/>
      <line class="draw-line" x1="224" y1="256" x2="224" y2="478" stroke="#C85A42" stroke-width="1.6" opacity="0.65"/>
      <g class="fill-layer">
        <circle cx="268" cy="316" r="18" fill="url(#goldMetalGrad)" stroke="#1E242B" stroke-width="1.5"/>
        <text x="268" y="323" text-anchor="middle" fill="#1E242B" font-family="Inter, sans-serif" font-size="18" font-weight="800">1</text>
        <line x1="304" y1="316" x2="476" y2="316" stroke="#1E242B" stroke-width="2.4" stroke-linecap="round"/>
        <circle cx="268" cy="372" r="18" fill="url(#goldMetalGrad)" stroke="#1E242B" stroke-width="1.5"/>
        <text x="268" y="379" text-anchor="middle" fill="#1E242B" font-family="Inter, sans-serif" font-size="18" font-weight="800">2</text>
        <line x1="304" y1="372" x2="458" y2="372" stroke="#1E242B" stroke-width="2.4" stroke-linecap="round"/>
        <circle cx="268" cy="428" r="18" fill="url(#terracottaGrad)" stroke="#1E242B" stroke-width="1.5"/>
        <text x="268" y="435" text-anchor="middle" fill="#FFFFFF" font-family="Inter, sans-serif" font-size="18" font-weight="800">3</text>
        <line x1="304" y1="428" x2="442" y2="428" stroke="#1E242B" stroke-width="2.4" stroke-linecap="round"/>
      </g>
    """
    elif kind == "subuh_dawn_sajadah":
        body = """
      <ellipse class="fill-layer" cx="350" cy="486" rx="215" ry="12" fill="rgba(30, 36, 43, 0.11)"/>
      <path class="fill-layer" d="M165 442 V282 Q350 158 535 282 V442 Z" fill="url(#skyWashGrad)" stroke="#1E242B" stroke-width="1.8" stroke-linejoin="round"/>
      <path class="draw-line" d="M115 442 Q350 438 585 442" fill="none" stroke="#1E242B" stroke-width="1.9" stroke-linecap="round"/>
      <g class="fill-layer">
        <polygon points="182,446 438,446 482,512 138,512" fill="url(#terracottaGrad)" stroke="#1E242B" stroke-width="1.8" stroke-linejoin="round"/>
        <polygon points="204,456 418,456 450,500 172,500" fill="none" stroke="#F9DF96" stroke-width="1.6" stroke-linejoin="round"/>
        <path d="M275 500 V476 Q310 458 345 476 V500" fill="none" stroke="#F9DF96" stroke-width="1.4"/>
      </g>
      <circle class="halo-pulse" cx="350" cy="306" r="46" fill="#FDE6A8" opacity="0.65" filter="url(#softOrbBlur)"/>
    """
    elif kind == "debt_paper_birds":
        body = """
      <ellipse class="fill-layer" cx="350" cy="482" rx="185" ry="11" fill="rgba(30, 36, 43, 0.10)"/>
      <path class="draw-line" d="M125 474 Q350 470 575 474" fill="none" stroke="#1E242B" stroke-width="1.7" stroke-linecap="round"/>
      <rect class="fill-layer" x="235" y="430" width="130" height="44" rx="4" fill="url(#stoneGrad)" stroke="#1E242B" stroke-width="1.6"/>
      <g class="cloud-drift">
        <polygon class="fill-layer" points="285,356 335,326 318,368" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="1.6" stroke-linejoin="round"/>
        <polygon class="fill-layer" points="335,326 378,342 318,368" fill="url(#goldMetalGrad)" stroke="#1E242B" stroke-width="1.6" stroke-linejoin="round"/>
        <polygon class="fill-layer" points="382,258 432,226 414,270" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="1.6" stroke-linejoin="round"/>
        <polygon class="fill-layer" points="432,226 476,244 414,270" fill="url(#goldMetalGrad)" stroke="#1E242B" stroke-width="1.6" stroke-linejoin="round"/>
      </g>
      <path class="draw-line" d="M300 426 Q320 392 312 372 M352 318 Q384 292 396 272" fill="none" stroke="#C85A42" stroke-width="1.6" stroke-dasharray="5 6" stroke-linecap="round"/>
    """
    elif kind == "phone_aside_breath":
        body = """
      <ellipse class="fill-layer" cx="350" cy="482" rx="205" ry="12" fill="rgba(30, 36, 43, 0.10)"/>
      <path class="draw-line" d="M110 474 Q350 470 590 474" fill="none" stroke="#1E242B" stroke-width="1.8" stroke-linecap="round"/>
      <g class="fill-layer">
        <path d="M268 474 Q276 412 332 410 Q388 412 396 474 Z" fill="url(#sageCanopyGrad)" stroke="#1E242B" stroke-width="1.9" stroke-linejoin="round"/>
        <circle cx="332" cy="370" r="32" fill="#EFE4D6" stroke="#1E242B" stroke-width="1.9"/>
        <path d="M304 364 Q314 336 336 336 Q358 336 362 364" fill="#3B3F46" stroke="#1E242B" stroke-width="1.4"/>
      </g>
      <g class="fill-layer">
        <polygon points="452,474 522,456 544,474" fill="#2A3038" stroke="#1E242B" stroke-width="1.6" stroke-linejoin="round"/>
        <line x1="478" y1="444" x2="504" y2="418" stroke="#C85A42" stroke-width="1.8" stroke-linecap="round"/>
        <line x1="478" y1="418" x2="504" y2="444" stroke="#C85A42" stroke-width="1.8" stroke-linecap="round"/>
      </g>
      <circle class="halo-pulse" cx="332" cy="382" r="56" fill="#FDE6A8" opacity="0.48" filter="url(#softOrbBlur)"/>
    """
    elif kind == "opening_dawn_gate":
        body = """
      <ellipse class="fill-layer" cx="350" cy="482" rx="205" ry="12" fill="rgba(30, 36, 43, 0.10)"/>
      <path class="fill-layer" d="M196 474 V276 Q350 172 504 276 V474 Z" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="2.0" stroke-linejoin="round"/>
      <path class="fill-layer" d="M242 474 V298 A108 108 0 0 1 458 298 V474 Z" fill="url(#skyWashGrad)" stroke="#1E242B" stroke-width="1.8"/>
      <path class="fill-layer" d="M242 474 L298 446 V282 L242 298 Z" fill="url(#warmWoodGrad)" stroke="#1E242B" stroke-width="1.6" stroke-linejoin="round"/>
      <path class="fill-layer" d="M458 474 L402 446 V282 L458 298 Z" fill="url(#warmWoodGrad)" stroke="#1E242B" stroke-width="1.6" stroke-linejoin="round"/>
      <path class="fill-layer" d="M326 474 Q338 424 350 404 Q362 424 374 474 Z" fill="url(#goldMetalGrad)" opacity="0.72"/>
      <path class="draw-line" d="M115 474 Q350 470 585 474" fill="none" stroke="#1E242B" stroke-width="1.9" stroke-linecap="round"/>
    """
    elif kind == "save_bookmark_badge":
        body = """
      <ellipse class="fill-layer" cx="350" cy="482" rx="165" ry="11" fill="rgba(30, 36, 43, 0.10)"/>
      <path class="draw-line" d="M135 474 Q350 470 565 474" fill="none" stroke="#1E242B" stroke-width="1.7" stroke-linecap="round"/>
      <g class="whale-bob">
        <path class="fill-layer" d="M276 238 H424 V448 L350 392 L276 448 Z" fill="url(#terracottaGrad)" stroke="#1E242B" stroke-width="2.2" stroke-linejoin="round"/>
        <path class="draw-line" d="M294 256 H406 V416 L350 374 L294 416 Z" fill="none" stroke="#F9DF96" stroke-width="1.5"/>
        <circle class="halo-pulse" cx="350" cy="332" r="52" fill="#FDE6A8" opacity="0.52" filter="url(#softOrbBlur)"/>
      </g>
    """
    elif kind == "empty_stall_morning":
        body = """
      <ellipse class="fill-layer" cx="350" cy="484" rx="225" ry="12" fill="rgba(30, 36, 43, 0.11)"/>
      <path class="draw-line" d="M105 476 Q350 472 595 476" fill="none" stroke="#1E242B" stroke-width="1.9" stroke-linecap="round"/>
      <rect class="fill-layer" x="202" y="294" width="296" height="182" fill="url(#parchmentGrad)" stroke="#1E242B" stroke-width="1.9" stroke-linejoin="round"/>
      <rect class="fill-layer" x="224" y="316" width="252" height="92" rx="6" fill="url(#skyWashGrad)" stroke="#1E242B" stroke-width="1.6"/>
      <path class="fill-layer" d="M184 294 L208 238 H492 L516 294 Z" fill="url(#terracottaGrad)" stroke="#1E242B" stroke-width="1.9" stroke-linejoin="round"/>
      <path class="draw-line" d="M254 238 L244 294 M318 238 L314 294 M382 238 L386 294 M446 238 L456 294" fill="none" stroke="#FBF6EC" stroke-width="2.2" opacity="0.72"/>
      <rect class="fill-layer" x="188" y="408" width="324" height="16" rx="4" fill="url(#warmWoodGrad)" stroke="#1E242B" stroke-width="1.7"/>
      <g class="fill-layer">
        <rect x="256" y="366" width="44" height="42" rx="5" fill="#EFE6D5" stroke="#1E242B" stroke-width="1.5"/>
        <ellipse cx="278" cy="366" rx="22" ry="5" fill="url(#goldMetalGrad)" stroke="#1E242B" stroke-width="1.3"/>
      </g>
      <g class="lantern-sway" style="transform-origin:426px 322px;">
        <line x1="426" y1="316" x2="426" y2="338" stroke="#1E242B" stroke-width="1.5"/>
        <rect x="394" y="338" width="64" height="32" rx="5" fill="#FBF6EC" stroke="#1E242B" stroke-width="1.5"/>
        <text x="426" y="360" text-anchor="middle" fill="#C85A42" font-family="Inter, sans-serif" font-size="14" font-weight="800">OPEN</text>
      </g>
    """

    return f"""<svg class="vignette-svg" viewBox="0 0 700 620">{defs}<g>{sky}{ripple}{body}</g></svg>"""


_CSS_TEMPLATE = """@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Inter:wght@500;600;700&family=Patrick+Hand&display=swap');

* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0; width: 1080px; height: 1920px;
  overflow: hidden; background: #000000; font-family: 'Patrick Hand', cursive; color: #EDEDEB;
}
#stage { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #000000; }
#camera-rig { position: absolute; inset: 0; transform-origin: 50% 48%; }
.dust-layer {
  position: absolute; inset: 0; pointer-events: none; z-index: 6; opacity: 0.24;
  background-image: radial-gradient(#F4D77B 1.2px, transparent 1.2px), radial-gradient(#EDEDEB 1px, transparent 1px);
  background-size: 140px 140px, 210px 210px; background-position: 20px 40px, 90px 120px;
}
.beat {
  position: absolute; inset: 0; z-index: 10;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  padding: 130px 76px 140px 76px; opacity: 0; visibility: hidden;
}
.glow-navy { background: radial-gradient(circle at 50% 47%, rgba(16, 44, 76, 0.56) 0%, rgba(0, 0, 0, 0) 54%); }
.glow-slate { background: radial-gradient(circle at 50% 47%, rgba(68, 78, 90, 0.42) 0%, rgba(0, 0, 0, 0) 54%); }
.glow-sepia { background: radial-gradient(circle at 50% 47%, rgba(118, 90, 56, 0.48) 0%, rgba(0, 0, 0, 0) 54%); }
.glow-indigo { background: radial-gradient(circle at 50% 47%, rgba(36, 42, 74, 0.54) 0%, rgba(0, 0, 0, 0) 54%); }

.theme-light, .theme-light #stage { background: #FAF7F2; color: #1E242B; }
.theme-light .dust-layer {
  opacity: 0.35;
  background-image: radial-gradient(#E5A93C 1.4px, transparent 1.4px), radial-gradient(#C85A42 1px, transparent 1px);
}
.theme-light .glow-sunrise { background: radial-gradient(circle at 50% 47%, rgba(253, 230, 168, 0.52) 0%, rgba(250, 247, 242, 0) 56%); }
.theme-light .glow-parchment { background: radial-gradient(circle at 50% 47%, rgba(232, 212, 180, 0.46) 0%, rgba(250, 247, 242, 0) 56%); }
.theme-light .glow-sage { background: radial-gradient(circle at 50% 47%, rgba(184, 203, 184, 0.42) 0%, rgba(250, 247, 242, 0) 56%); }
.theme-light .glow-amber { background: radial-gradient(circle at 50% 47%, rgba(242, 184, 75, 0.34) 0%, rgba(250, 247, 242, 0) 56%); }
.theme-light .main-title, .theme-light .sub-hook, .theme-light .arabic-line, .theme-light .quote-line, .theme-light .cta-wrap { color: #1E242B; }
.theme-light .main-title .coral, .theme-light .beat-title, .theme-light .cta-wrap .coral-kw { color: #C85A42; }
.theme-light .title-underline { background: #C85A42; }
.theme-light .counter-label, .theme-light .citation-line, .theme-light .watermark { color: #7A736A; }
.theme-light .translit-line { color: #5C564E; }

.header-zone {
  text-align: center; min-height: 185px; display: flex; flex-direction: column;
  align-items: center; justify-content: flex-end; gap: 10px; margin-bottom: 14px;
}
.counter-label {
  font-family: 'Inter', sans-serif; font-size: 22px; font-weight: 700;
  letter-spacing: 3.5px; text-transform: uppercase; color: #858A91;
}
.main-title { font-family: 'Patrick Hand', cursive; font-size: 74px; line-height: 1.06; color: #EDEDEB; }
.main-title .coral { color: #D96B52; display: block; }
.beat-title { font-family: 'Patrick Hand', cursive; font-size: 64px; line-height: 1.08; color: #D96B52; }
.title-underline { width: 120px; height: 3.5px; background: #D96B52; border-radius: 2px; margin-top: 4px; transform-origin: center; }
.sub-hook { font-family: 'Patrick Hand', cursive; font-size: 38px; line-height: 1.25; color: #EDEDEB; opacity: 0.92; margin-top: 8px; max-width: 780px; }

.vignette-wrap {
  width: 960px; height: 790px; display: flex; align-items: center; justify-content: center;
  mask-image: radial-gradient(circle at 50% 48%, rgba(0, 0, 0, 1) 52%, rgba(0, 0, 0, 0) 88%);
  -webkit-mask-image: radial-gradient(circle at 50% 48%, rgba(0, 0, 0, 1) 52%, rgba(0, 0, 0, 0) 88%);
}
.vignette-svg { width: 100%; height: 100%; overflow: visible; }

.quote-zone {
  text-align: center; min-height: 280px; max-width: 860px;
  display: flex; flex-direction: column; align-items: center; justify-content: flex-start; gap: 14px; margin-top: 10px;
}
.arabic-line { font-family: 'Amiri', serif; font-size: 56px; font-weight: 700; line-height: 1.5; color: #EDEDEB; direction: rtl; }
.translit-line { font-family: 'Inter', sans-serif; font-style: italic; font-size: 26px; color: #B4B8BE; margin-top: -6px; }
.quote-line { font-family: 'Patrick Hand', cursive; font-size: 46px; line-height: 1.26; color: #EDEDEB; }
.citation-line { font-family: 'Inter', sans-serif; font-size: 22px; font-weight: 600; letter-spacing: 1px; color: #858A91; margin-top: 4px; }
.cta-wrap { font-family: 'Patrick Hand', cursive; font-size: 62px; line-height: 1.18; color: #EDEDEB; }
.cta-wrap .coral-kw { color: #D96B52; }

.watermark {
  position: absolute; bottom: 72px; left: 50%; transform: translateX(-50%);
  font-family: 'Inter', sans-serif; font-size: 22px; font-weight: 600;
  letter-spacing: 1px; color: #858A91; opacity: 0.72; z-index: 25;
}
"""


def compile_nocturnal_storybook_scene(project: NocturnalStorybookProject, out_dir: Path) -> tuple[Path, Path, Path]:
    """Compile a NocturnalStorybookProject into index.html, styles.css, and timeline.js."""
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / "index.html"
    css_path = out_dir / "styles.css"
    js_path = out_dir / "timeline.js"

    beats_html: list[str] = []
    beats_meta: list[dict] = []
    for idx, b in enumerate(project.beats):
        bid = f"sb_beat_{b.beat_num}"
        header_parts: list[str] = []
        if b.counter_label:
            header_parts.append(f'<div class="counter-label sb-blur" data-delay="0.08">{b.counter_label}</div>')
        if b.title_accent and b.title:
            header_parts.append(f'<div class="main-title sb-blur" data-delay="0.0">{b.title}<span class="coral">{b.title_accent}</span></div>')
        elif b.title:
            header_parts.append(f'<div class="beat-title sb-blur" data-delay="0.18">{b.title}</div><div class="title-underline"></div>')
        if b.sub_hook:
            header_parts.append(f'<div class="sub-hook sb-blur" data-delay="1.4">{b.sub_hook}</div>')
        if b.cta_line1:
            header_parts.append(
                f'<div class="cta-wrap sb-blur" data-delay="0.18">{b.cta_line1} <span class="coral-kw">{b.cta_keyword}</span><br/>{b.cta_line2}</div>'
            )

        quote_parts: list[str] = []
        if b.arabic:
            quote_parts.append(f'<div class="arabic-line sb-blur" data-delay="0.55">{b.arabic}</div>')
        if b.translit:
            quote_parts.append(f'<div class="translit-line sb-blur" data-delay="1.05">{b.translit}</div>')
        if b.quote:
            quote_parts.append(f'<div class="quote-line sb-blur" data-delay="{2.4 if b.arabic else 0.65}">{b.quote}</div>')
        if b.citation:
            quote_parts.append(f'<div class="citation-line sb-blur" data-delay="{3.0 if b.arabic else 1.15}">{b.citation}</div>')

        beats_html.append(
            f'      <section class="beat glow-{b.glow}" id="{bid}">\n'
            f'        <div class="header-zone">{"".join(header_parts)}</div>\n'
            f'        <div class="vignette-wrap">{_svg_vignette(b.vignette, theme=project.theme)}</div>\n'
            f'        <div class="quote-zone">{"".join(quote_parts)}</div>\n'
            f'      </section>'
        )
        beats_meta.append({"id": f"#{bid}", "start": b.start_sec, "end": b.end_sec, "zoom": b.cam_zoom, "isFirst": idx == 0})

    wm = f'<div class="watermark">{project.watermark}</div>' if project.watermark else ""
    html = (
        '<!DOCTYPE html>\n<html lang="id">\n<head>\n'
        '  <meta charset="UTF-8" />\n'
        f'  <title>{project.title}</title>\n'
        '  <link rel="stylesheet" href="styles.css" />\n'
        '  <script src="../../node_modules/gsap/dist/gsap.min.js"></script>\n'
        f'</head>\n<body class="theme-{project.theme}">\n'
        f'  <main id="stage" class="theme-{project.theme}" data-fps="{project.fps}" data-duration="{project.duration_sec}">\n'
        '    <div class="dust-layer"></div>\n'
        '    <div id="camera-rig">\n'
        + "\n".join(beats_html)
        + '\n    </div>\n'
        + f'    {wm}\n'
        '  </main>\n'
        '  <script src="timeline.js"></script>\n'
        '</body>\n</html>\n'
    )

    beats_json = json.dumps(beats_meta)
    js = f"""const BEATS = {beats_json};
const rigEl = document.getElementById("camera-rig");
const tl = gsap.timeline({{ paused: true }});

gsap.to(".dust-layer", {{ y: -45, x: 18, duration: 14, yoyo: true, repeat: -1, ease: "sine.inOut" }});

BEATS.forEach((b, idx) => {{
  const el = document.querySelector(b.id);
  const dur = Math.max(0.8, b.end - b.start);

  // Bang-Motion shot-size & parallax breath
  tl.fromTo(rigEl, {{ scale: 1.00 }}, {{ scale: b.zoom, duration: dur, ease: "sine.inOut" }}, b.start);

  if (idx === 0) {{
    tl.set(el, {{ autoAlpha: 1 }}, 0);
  }} else {{
    tl.fromTo(el, {{ autoAlpha: 0, y: 20 }}, {{ autoAlpha: 1, y: 0, duration: 0.42, ease: "power4.out" }}, b.start);
  }}

  // SVG stroke build-on -> color bloom
  el.querySelectorAll(".draw-line").forEach((p, pIdx) => {{
    const len = typeof p.getTotalLength === "function" ? p.getTotalLength() + 20 : 420;
    tl.set(p, {{ strokeDasharray: len, strokeDashoffset: len }}, b.start);
    tl.to(p, {{ strokeDashoffset: 0, duration: 0.72, ease: "power3.out" }}, b.start + 0.08 + pIdx * 0.06);
  }});
  el.querySelectorAll(".fill-layer").forEach((fl) => {{
    tl.fromTo(fl, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.55, ease: "power2.out" }}, b.start + 0.38);
  }});

  // Bang-Motion soft blur-in text reveal + underline draw
  el.querySelectorAll(".sb-blur").forEach((node) => {{
    const delay = Number(node.dataset.delay || 0);
    if (!(b.isFirst && delay === 0)) {{
      tl.fromTo(node, {{ opacity: 0, filter: "blur(7px)", y: 14 }}, {{ opacity: 1, filter: "blur(0px)", y: 0, duration: 0.48, ease: "power4.out" }}, b.start + delay);
    }}
  }});
  const uline = el.querySelector(".title-underline");
  if (uline) tl.fromTo(uline, {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.45, ease: "power3.out" }}, b.start + 0.35);

  // Bidirectional Light-Ray, Conical Beam, Multi-Orb Bokeh & Ground Ripples
  const orb = el.querySelector(".golden-orb");
  const beam = el.querySelector(".divine-beam");
  const ray = el.querySelector(".light-ray");
  const isUp = ray && ray.classList.contains("ray-up");
  if (ray) {{
    const rLen = typeof ray.getTotalLength === "function" ? ray.getTotalLength() + 10 : 360;
    tl.set(ray, {{ strokeDasharray: rLen, strokeDashoffset: rLen, opacity: 0.9 }}, b.start);
    tl.to(ray, {{ strokeDashoffset: 0, duration: 0.95, ease: "power2.out" }}, b.start + 0.55);
  }}
  if (beam) tl.fromTo(beam, {{ opacity: 0 }}, {{ opacity: 0.9, duration: 0.85, ease: "power2.out" }}, b.start + 0.85);
  if (orb) {{
    const startY = isUp ? 415 : 135;
    const endY = isUp ? 135 : 395;
    tl.fromTo(orb, {{ cy: startY, cx: isUp ? 350 : 495, opacity: 0.35 }}, {{ cy: endY, cx: isUp ? 495 : 350, opacity: 1, duration: Math.min(2.2, dur * 0.5), ease: "sine.inOut" }}, b.start + 0.35);
  }}
  el.querySelectorAll(".glow-orb").forEach((go, gIdx) => {{
    tl.fromTo(go, {{ opacity: 0.25, scale: 0.85 }}, {{ opacity: 0.95, scale: 1.2, y: isUp ? -28 : 16, duration: 2.1 + gIdx * 0.4, yoyo: true, repeat: -1, ease: "sine.inOut" }}, b.start + gIdx * 0.25);
  }});
  const gRip1 = el.querySelector(".ground-ripple");
  const gRip2 = el.querySelector(".ground-ripple-2");
  if (gRip1) tl.fromTo(gRip1, {{ opacity: 0, scale: 0.4, transformOrigin: "center" }}, {{ opacity: 0.65, scale: 1.15, duration: 1.4, ease: "power2.out", repeat: -1, repeatDelay: 0.8 }}, b.start + 1.0);
  if (gRip2) tl.fromTo(gRip2, {{ opacity: 0, scale: 0.4, transformOrigin: "center" }}, {{ opacity: 0.45, scale: 1.25, duration: 1.6, ease: "power2.out", repeat: -1, repeatDelay: 0.8 }}, b.start + 1.3);

  // Per-vignette hero kinetic life
  const cloud = el.querySelector(".cloud-drift");
  if (cloud) tl.to(cloud, {{ x: 14, y: -4, duration: 2.8, yoyo: true, repeat: -1, ease: "sine.inOut" }}, b.start);
  const waveFront = el.querySelector(".wave-front");
  if (waveFront) tl.to(waveFront, {{ x: -16, duration: 2.7, yoyo: true, repeat: -1, ease: "sine.inOut" }}, b.start);
  const shellTop = el.querySelector(".shell-top");
  if (shellTop) tl.fromTo(shellTop, {{ rotation: 0 }}, {{ rotation: -18, duration: 1.4, ease: "power2.out" }}, b.start + 0.8);
  const cLeft = el.querySelector(".chain-left");
  const cRight = el.querySelector(".chain-right");
  const cSpark = el.querySelector(".chain-spark");
  if (cLeft && cRight) {{
    tl.to(cLeft, {{ x: -24, rotation: -6, duration: 0.55, ease: "back.out(1.8)" }}, b.start + 1.1);
    tl.to(cRight, {{ x: 24, rotation: 6, duration: 0.55, ease: "back.out(1.8)" }}, b.start + 1.1);
    if (cSpark) tl.fromTo(cSpark, {{ scale: 0.3, opacity: 0 }}, {{ scale: 1.15, opacity: 1, duration: 0.4, ease: "back.out(2)" }}, b.start + 1.1);
  }}
  const needle = el.querySelector(".compass-needle");
  if (needle) tl.fromTo(needle, {{ rotation: -115 }}, {{ rotation: 0, duration: 1.25, ease: "back.out(1.7)" }}, b.start + 0.65);
  const clockHand = el.querySelector(".clock-hand");
  if (clockHand) tl.fromTo(clockHand, {{ rotation: -35 }}, {{ rotation: 45, duration: Math.max(2.0, dur - 0.6), ease: "sine.inOut" }}, b.start + 0.4);
  const steam = el.querySelector(".steam-rise");
  if (steam) tl.fromTo(steam, {{ y: 10, opacity: 0.2 }}, {{ y: -18, opacity: 0.85, duration: 1.8, yoyo: true, repeat: -1, ease: "sine.inOut" }}, b.start + 0.4);
  const lantern = el.querySelector(".lantern-sway");
  if (lantern) tl.to(lantern, {{ rotation: 4, duration: 2.0, yoyo: true, repeat: -1, ease: "sine.inOut" }}, b.start);
  const halo = el.querySelector(".halo-pulse");
  if (halo) tl.to(halo, {{ scale: 1.18, opacity: 0.34, duration: 1.6, yoyo: true, repeat: -1, ease: "sine.inOut" }}, b.start + 0.5);
  const canopy = el.querySelector(".canopy-sway");
  if (canopy) tl.to(canopy, {{ rotation: 2.2, duration: 2.4, yoyo: true, repeat: -1, ease: "sine.inOut" }}, b.start);
  const whale = el.querySelector(".whale-bob");
  if (whale) tl.to(whale, {{ y: -10, duration: 2.2, yoyo: true, repeat: -1, ease: "sine.inOut" }}, b.start);
  const waveBack = el.querySelector(".wave-back");
  if (waveBack) tl.to(waveBack, {{ x: 16, duration: 2.5, yoyo: true, repeat: -1, ease: "sine.inOut" }}, b.start);
  el.querySelectorAll(".star").forEach((st, sIdx) => {{
    tl.to(st, {{ opacity: 0.25, duration: 1.1 + sIdx * 0.25, yoyo: true, repeat: -1, ease: "sine.inOut" }}, b.start);
  }});

  if (idx < BEATS.length - 1) {{
    tl.to(el, {{ autoAlpha: 0, y: -22, duration: 0.28, ease: "power2.in" }}, Math.max(b.start + 0.4, b.end - 0.22));
  }}
}});

window.__seek = (sec) => {{
  tl.seek(sec, false);
}};
window.__seek(0);
"""

    html_path.write_text(html, encoding="utf-8")
    css_path.write_text(_CSS_TEMPLATE, encoding="utf-8")
    js_path.write_text(js, encoding="utf-8")
    return html_path, css_path, js_path

# MASTER PROMPT TEMPLATE: VOX SCRAPBOOK COLLAGE (9:16)

## 1. Base Archival Background Prompt (Generate Once per Project)
"Full-bleed 9:16 vertical vintage archival rag paper background, warm cream-sepia (#DFD2B8), subtle horizontal paper fold crease at 40% height, ultra-faint ghosted 1920s newsprint columns and delicate organic paper fibers, clean bright center, ZERO noisy digital grain, no foreground objects."

## 2. Hero & Support Asset Prompt Formula (1 Unique Asset per Keyword)
"Monochrome sepia-charcoal archival woodcut engraving illustration of <SUBJECT>, intricate cross-hatching, dramatic lighting, <ISOLATED_OR_SCENE>, Vox documentary scrapbook style, NO text."
- Every plate/cutout MUST have an irregular jagged torn-paper white border (#F2ECE0, 14px) and soft paper drop shadow (`drop-shadow(0 16px 28px rgba(0,0,0,0.42))`).
- Never reuse an asset across different scenes or keywords.

## 3. Non-Overlapping 85–95% Canvas Fill Placement Rules
- NEVER leave >20% empty beige background in the middle/bottom.
- Use ONLY these 3 placement patterns:
  1. **Quadrant Grid**: Center hero portrait (850px tall) + Top-Left + Top-Right + Bottom-Left + Bottom-Right support cutouts + torn labels.
  2. **3-Band Vertical Stack**: Full-width Top Band (y=0..480) + Mid Band (y=460..1280) + Bottom Band (y=1240..1920).
  3. **Full-Bleed Climax**: Full-bleed illustrated plate (1080×1580px) with torn-paper border + top-right corner accent + bottom torn label.

## 4. Word-by-Word Kinetic Subtitles & Audio
- Compile ALL spoken words from Whisper `timestamps.json` into real-time cues (1–3 words per window), uppercase `Inter 900`, `3.5px #111` stroke, active word `#7CFF2E` neon lime, inactive `#FFFFFF`.
- Audio: Expressive storyteller VO + subtle `-22dB` documentary underscore + micro-SFX (*paper slide / whoosh*) at every cut.

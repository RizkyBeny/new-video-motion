# Style Template: `quran-by-numbers-v1`

Night-to-dawn vector explainer for Quran verses, 9:16. Navy starfield and a gold
crescent open the film; each beat wears exactly **one** symbolic vector object;
the arc ends in sunrise, a pearl-filled sun, and an octagonal brand seal.

Reference episode: `assets/projects/quran-dalam-angka/` (39.8s, 1080×1920, 30fps).

## Pacing & Motion

- Target narration speed: ~120 WPM — slow, deliberate, one idea per beat.
- Primary GSAP easing: `power2.out`; text `power3.out`; pops `back.out(1.7)`.
- Word stagger: `0.16s`; highlight draw: `0.42s`; beat crossfade: `0.6s`.
- Camera drift: crescent slides 16px down over the whole runtime; starfield dims
  `1.0 → 0.25` at the tree beat, then to `0` as dawn takes over.
- Six beats + outro, driven by real Whisper word timestamps, never by guessed times.

## Beat grammar

| # | Scene | What is on screen |
|---|---|---|
| 1 | `vessel` | Empty glass jar on a rock; promise sparkles pour in, liquid rises to half |
| 2 | `bars` | Dashed horizontal timeline: gold orb "what is coming" ← → blue dot "what passed" |
| 3 | `witnesses` | Three dim verse rows → numbered badges → problem→solution mappings over house/star/wheat icons |
| 4 | `tree` | Bare black tree grows in front of the sun on a dawn gradient |
| 5 | `cloud` | One soft cloud drifts left of the sun with fine rain |
| 6 | `orbs` | 64 pearls fill the sun disc, muted counter, heart + CTA line |

## Typography

- Arabic hero: **Amiri 700**, 44–66px, RTL, gold `#E9CE93`, tight shadow
  `0 3px 16px rgba(5,10,23,.72)` — never the heavy 26px blur.
- Indonesian translation: **Poppins 400**, 25px, `#F4F1E8`, one line where possible.
- Source line: **Poppins 400**, 16px, `#8E97A8`, e.g. `QS. Ad-Dhuha 93:5 · سورة الضحى`.
- Eyebrow under the pill: `SECTION · Arabic` in 18px Poppins 600, gold, with a
  middle dot separator. It must be visible in every beat.

## Visual rules

- Never draw a solid chart. Beat 2 is a timeline, not bars.
- The tree is a silhouette in `#070A12` — no leaves, blossoms, or rim light.
- Exactly one cloud, and it must not cover the sun disc.
- Pearls pack inside the sun disc as a golden-angle spiral with no visible centre hole.
- Highlight boxes are SVG rects animated with `pathLength="100"` dash draw; blue
  "solution" boxes are already drawn and never re-animate.
- Bottom 400px stays near-black layered hills — all copy and objects stay above it.
- The outro fades the sun out completely before the octagonal seal appears.

## Copy rules

- Narration and all on-screen Indonesian copy are Bahasa Indonesia, spoken register.
- Arabic Qur'an verses stay in Arabic, with `سورة …` in the source line.
- Hook is a question in the viewer's own words; the payoff is a single imperative CTA.
- Never invent a citation: every source line names surah + ayah.

## Audio

- Procedural score (no library music) at ~`0.056` RMS, peak ceiling `0.40`.
- Cue vocabulary: `whoosh` on beat cuts, `chime` on highlight, `shimmer` in the jar,
  `rise` on the timeline, `sparkle` on mappings, `tick1-3` on witness rows, `rain`.
- Mix to `-14 LUFS` integrated, `-1.5 dBTP`, VO peaked at `0.94` before limiting.

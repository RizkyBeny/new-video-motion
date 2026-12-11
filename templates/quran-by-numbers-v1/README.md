# `quran-by-numbers-v1`

Reusable template for the "Quran by Numbers" style: a night-to-dawn vector
explainer that walks one Qur'an verse per beat, ends in sunrise and a brand seal,
and ships as a 9:16 `1080x1920` MP4 at 30fps.

- Reference episode: `assets/projects/quran-dalam-angka/` (39.8s)
- Engine: `modules/quran_by_numbers_engine/`
- Tokens and rules: [`style.json`](style.json), [`prompt.md`](prompt.md)

## What is templated

| Layer | Where it lives | Reuse |
|---|---|---|
| Art, CSS, SVG, GSAP timeline | `modules/quran_by_numbers_engine/scene_builder.py` | fixed, do not fork per episode |
| Beat data (verse, timings, copy) | `.../projects/<slug>.py` | new file per episode |
| Score + SFX + VO mix | `.../audio_engine.py`, driven by `cues.json` | fixed |
| Distilled design tokens | `style.json` | reference for the art layer |

One episode = one Python module with a `QuranNumbersProject` and a `SCRIPT_LINES`
list. Everything else is shared, so a new episode cannot drift off-style.

## Quick start

```bash
# 1. scaffold a project + vo.txt
python scripts/new_quran_video.py --slug janji-di-balik-ujian --title "Janji di Balik Ujian"

# 2. fill the Arabic verses, translations and copy
$EDITOR modules/quran_by_numbers_engine/projects/janji_di_balik_ujian.py

# 3. write the narration, then render VO + word timestamps
python scripts/quran_voiceover.py --project janji_di_balik_ujian

# 4. set beat times from timestamps.json, then compile the scene
python scripts/build_quran_video.py --project janji_di_balik_ujian

# 5. visual QA: 25 keyframes + overflow/bounds/console report
node scripts/qa_quran_scene.mjs scenes/janji-di-balik-ujian/index.html /tmp/qa-janji

# 6. score + SFX + VO mix (-14 LUFS, -1.5 dBTP)
python scripts/build_quran_audio.py --project janji_di_balik_ujian

# 7. final render
node modules/renderer/render_final.mjs \
  scenes/janji-di-balik-ujian/index.html \
  assets/projects/janji-di-balik-ujian/mix.wav \
  renders/janji-di-balik-ujian.mp4 30 <duration_sec>
```

## Beat map

Six beats + outro. Each beat owns exactly one scene kind, so the visual grammar
stays stable while the copy changes.

| Beat | Scene | Object | Copy fields |
|---|---|---|---|
| 1 | `vessel` | glass jar, sparkles, rising liquid | verse, translation, source, highlight |
| 2 | `bars` | dashed timeline, gold orb vs blue dot | verse, translation, source, highlight |
| 3 | `witnesses` | 3 dim rows → badges → mappings + icons | `rows[3].*`, conclusion |
| 4 | `tree` | bare silhouette in front of the sun | verse, translation, source, highlight |
| 5 | `cloud` | one soft cloud + rain, sun visible | verse, translation, source, highlight |
| 6 | `orbs` | 64 pearls fill the sun + heart + CTA | verse, highlight, `cta_ar`, `cta_id`, `cta_at` |

Timing rule: `start_sec` / `end_sec` come from `timestamps.json` word boundaries,
and every `*_at` field is the word timestamp of the phrase being revealed. The
build is deterministic — re-running it must produce the same scene.

## Tuning knobs

Style changes belong in the engine, not in episode files:

- palette / type: `:root` block in `scene_builder.py` (mirrored in `style.json`)
- rays, stars, tree recursion, cloud scale, orb packing: the `_*_svg` helpers
- motion timing: `TIMELINE_BODY` inside `scene_builder.py`
- score and SFX character: `audio_engine.py`

If you change a knob, update `style.json` so the template stays truthful.

## QA gate

`node scripts/qa_quran_scene.mjs` writes `kf_*.png` keyframes plus `qa.json` with
console errors, text overflow and out-of-bounds elements. A template run is only
green when all three lists are empty and the keyframe sheet shows no overlap.

## Approval gates

This repo requires explicit human approval before moving between production
phases — see `AGENTS.md`. In practice: hook → storyboard/VO script → assets/VO →
keyframes → final render. Never auto-render.

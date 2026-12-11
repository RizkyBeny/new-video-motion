# `case-file-poster-v1`

Measured reconstruction of a dark case-file poster explainer (reference: 107s,
720×1280, 23 cuts). Layout values in `style.json` were extracted from the
reference by frame-diff cut detection and per-region pixel statistics, not by eye.

## Structure

```
scenes/<slug>/
  index.html     shell: stage + fonts + gsap + data.js + timeline.js
  styles.css     poster frame, strip, lower third
  data.js        SEGMENTS: one object per beat (times, image, strip colour, copy)
  timeline.js    builds the DOM and the GSAP timeline from SEGMENTS
```

Each beat is a plain data object, so a new topic is a new `data.js`:

```js
{ start: 12.20, end: 19.80, img: 'code.jpg', strip: '#C9D6DA',
  kicker: 'RANTAI SERANGAN · 1',
  h: 'Dibobol <em>duluan.</em>',
  body: 'Dari laptop engineer itu, penyerang masuk ke <b>container</b>.',
  lt: 'KASUS BINANCE', ls: 'RANTAI', lsub: 'Satu per satu.' }
```

## Pipeline

1. Transcribe the reference: `modules/voiceover/align_whisper.py` → word timestamps.
2. Detect beats: frame diff at 10fps (threshold ~6.5/255, min segment 0.7s).
3. Measure the frame: per-row mean colour, black-band detection, text band edges.
4. Copy the measured geometry into `style.json`; copy the copy into `data.js`.
5. Render keyframes and compare before rendering the MP4.

## Rendering

```bash
node modules/renderer/render_final.mjs scenes/<slug>/index.html \
  assets/projects/<slug>/mix.wav renders/<slug>.mp4 30 <duration>
```

## Notes

- The reference has no scene-to-scene wipe; only a short opacity cut. Do not add slides.
- The poster push-in is the only camera move: `scale 1.02 → 1.10` across the beat.
- Reference top strips were sampled light blues and sand tones; keep them flat and quiet.

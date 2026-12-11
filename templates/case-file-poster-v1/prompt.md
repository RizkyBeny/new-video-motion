# Style Template: `case-file-poster-v1`

Dark, case-file poster explainer for 9:16. Each beat is one full-bleed image with a
condensed uppercase headline, a flat colour strip on top, and a solid black lower
third that carries the case label. Use it for incident breakdowns, true-crime
retellings, security post-mortems and "how it happened" documentaries.

## Beat grammar

| Part | Rule |
|---|---|
| Top strip | 108px tall, flat colour (#C3DAE3 / #E2DBCF / #EFEAE0), label left, `01 / 23` right |
| Poster | full-bleed image from 0 to 1500px, object-position center 32%, bottom scrim to black |
| Headline | Anton 112px uppercase at y=196, max 960px wide, one word in #D2382A |
| Subhead | Inter 38px at 65% white, max 2 lines |
| Body | Inter 35px at y=1128, 2–3 lines max, key numbers in Anton gold |
| Lower third | solid #0C0C0E, 360px tall, red rule, 52px Anton label + 22px tracked meta |
| Cut | 0.22s opacity cut, no wipes, no slides between beats |

## Pacing

- 2.5–8s per beat, 20–25 beats for ~2 minutes.
- Every beat is cut to a spoken clause; never hold a poster longer than one sentence.
- Numbers, names and accusations get their own beat with the number as the headline.

## Copy rules

- Headline = the claim, not the topic: "Kuncinya tidak bocor", not "Tentang kunci".
- Max 6 words per headline; the accent word carries the charge.
- Subhead answers "so what"; body adds the one fact that proves it.
- Lower third repeats the case name (KASUS BINANCE) and the beat's label (RESPONS, PRESEDEN).
- Source/attribution goes in the lower third meta, never in the headline.

## Image direction

- One dominant subject, dark, cinematic, single warm light source.
- Leave the upper 35% visually quiet so the headline can sit there.
- Desaturate and deepen blacks in CSS; add grain at 13% overlay.
- Never bake text into the image; all type is live HTML.

## Anti-patterns

- Cream cards, outlined boxes, charts or icon grids — this style has no UI chrome.
- Centred text, mixed weights, paragraph boxes floating in the middle of the poster.
- More than one accent colour per beat.

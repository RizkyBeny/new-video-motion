# Storyboard & Motion Spec: Quran Dalam Angka — Janji Allah

- **Target Scene Directory:** `scenes/quran-dalam-angka/` (`index.html`, `styles.css`, `timeline.js`)
- **Format & Frame Budget:** `1080×1920` (9:16 vertical), `30fps`, `40.0s` (`1,200` frames: `f0 – f1200`)
- **Animation Engine:** GSAP `3.15.1` (`../../node_modules/gsap/dist/gsap.min.js`) driving SVG & HTML DOM layers on `#stage[data-fps="30"][data-duration="40.0"]`
- **Source Alignment:** Derived from [creative-brief.md](file:///Users/beny/Documents/Project-self/new-video-motion/.video/creative-brief.md) and [script.md](file:///Users/beny/Documents/Project-self/new-video-motion/.video/script.md)

---

## 1. Canvas, Safe Zones & Vertical Band Architecture

### 1.1 Platform Safe Zones (`1080×1920`)
Designed to survive Instagram Reels, TikTok, and YouTube Shorts UI chrome without clipping or occlusion:

| Zone | Coordinates (`px`) | Rule |
| :--- | :--- | :--- |
| **Top Dead Zone** | `y: 0 – 160` | Platform status bar, notch, top tabs. **Zero text or key graphics.** |
| **Bottom Dead Zone** | `y: 1540 – 1920` | Captions, handle, audio ticker, scrub bar. Only **bleeding dark mountain base** (`#070A12`) lives here. |
| **Right UI Rail** | `x: 940 – 1080` (`y: 900 – 1540`) | Like / Comment / Share / Bookmark icons. Keep interactive/readable labels inside `x ≤ 930` in lower half. |
| **Safe Content Box** | `x: 88 – 930` (`width: 842px`), `y: 176 – 1510` | All pills, Arabic verses, Indonesian translations, icons, counters, and CTA stay inside this safe frame. |
| **Symmetrical Center Axis** | `x: 540` (or `510` for Band D lower-right clearance) | Upper sky & central metaphors anchor on `x = 540`; Beat 3 three-icon row shifts subtly left (`x = 220, 520, 820`) to clear the right UI rail. |

### 1.2 Four-Band Vertical Grid (Zero-Overlap Contract)
```text
y =    0 ─── [Top Dead Zone: 160px] ───────────────────────────────────
y =  176 ─── BAND A: Header Pill + Beat Sub-label + Surah Citation ────
y =  325 ─── [Crescent Moon: cx=875, cy=325 (above right-rail zone)] ──
y =  350 ─── BAND B: Arabic Hero Verse (Amiri) + Golden Highlight Box ─
         ───         Indonesian Translation (Plus Jakarta Sans) ────────
y =  710 ─── BAND C: Central Visual Metaphor Stage (610px height) ─────
         ───         Vessel / Comparison Bar / 3→3 / Sun+Tree / Orbs ──
y = 1270 ─── BAND D: Mountain Silhouettes (y: 1270 → 1920 bleed) ──────
         ───         Readable Lower Callouts & CTA Pill: y: 1350–1490 ─
y = 1540 ─── [Bottom Dead Zone: 380px — Dark Mountain Fill Only] ──────
y = 1920 ──────────────────────────────────────────────────────────────
```

---

## 2. Color System (Nocturnal → Pre-Dawn → Golden Dawn)

All background, mountain, and sky values are bound to CSS custom properties on `#stage` and interpolated smoothly by GSAP so transitions happen through continuous environmental progression rather than hard cuts.

### 2.1 Semantic Ink & Accent Tokens
| Token | Hex / Value | Usage & Contrast Note |
| :--- | :--- | :--- |
| `--ink-primary` | `#F4F6FA` | Primary Arabic calligraphy & outro title (`>16:1` on `#0B1020`, `>11:1` on `#1F2744`). |
| `--ink-secondary` | `#D7DCE6` | Indonesian translations & diagram captions (`>12:1` on midnight/dawn upper sky). |
| `--ink-muted` | `#8E9BB0` | Surah citations, context micro-note, dim `الأولى / Yang Lalu` label. |
| `--ink-dark` | `#070A12` | Text inside filled gold CTA pill & `→ 64` sun core badge. |
| `--gold-core` | `#FFF2B2` | Luminous sun core, highlighted Arabic word fill, blossom & orb centers. |
| `--gold-bright` | `#F7DC88` | Active `.ar-word-box` stroke, illuminated icon stroke, `3 → 3` numerals, CTA pill fill. |
| `--gold-warm` | `#E6C26E` | Top header pill stroke/text, vessel liquid gold, comparison bar top, wildflower petals. |
| `--gold-amber` | `#D9A44E` | Pre-dawn horizon glow, ascending bar base, god-ray tint. |
| `--gold-tint-12` | `rgba(247, 220, 136, 0.12)` | Soft interior tint of Arabic golden highlight boxes. |
| `--starlight` | `#E6ECF5` | Starfield particles, translucent glass vessel outline (`opacity: 0.72`). |
| `--storm-cloud` | `#1E2538` / `#2B344D` | Beat 4B drifting raincloud body & soft rim; rain streaks `#9BB0D1` (`opacity: 0.55`). |
| `--blossom-white` | `#FFFDF5` | Beat 4A tree blossoms; stems `#6F8C65`. |

### 2.2 Sky & Mountain Progression Tokens (Interpolated Across Time)
> **Bitrate & Contrast Guardrail:** Band B (`y: 350–710`) retains deep navy tones (`#0B1020` → `#1B2340`) even during Beat 4 Sunrise so white Arabic script never sits over bright peach/amber. Sunrise warmth stays concentrated in Band C/D (`y: 950–1380`).

| Phase | Timecode | `--sky-top` | `--sky-mid` | `--sky-horizon` | `--horizon-glow-op` | `--mtn-far` / `--mtn-mid` / `--mtn-near` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Midnight Sanctuary** | `00:00 – 00:13` | `#0B1020` | `#10172B` | `#131B32` | `0.00` | `#101628` / `#0B0F1C` / `#070A12` |
| **2. Pre-Dawn Anticipation** | `00:13 – 00:23` | `#0D1428` | `#17203B` | `#3A2E2A` | `0.48` (`#D9A44E`) | `#1A1B2B` / `#0E101B` / `#070910` |
| **3. Golden Dawn** | `00:23 – 00:40` | `#101933` | `#242B48` | `#D9934C` | `0.92` (`#F5BA68`) | `#241D26` / `#131018` / `#07090F` |
| **3b. Storm Dim Veil (4B)** | `00:28.5 – 00:31.2` | `#0C1224` | `#182036` | `#5B4B40` | `0.32` | `#171620` / `#0D0E14` / `#07090F` |

---

## 3. Typography System (`Amiri` + `Plus Jakarta Sans`)

Load via Google Fonts:
`Amiri:wght@400;700` & `Plus+Jakarta+Sans:wght@400;500;600;700;800`

| Role | Font Family | Size | Weight | Line-Height | Tracking / Style |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Top Brand Pill** | `Plus Jakarta Sans` | `20px` | `700` | `1.2` | `0.12em` uppercase; `rgba(19,27,50,0.72)` bg, `1px solid rgba(230,194,110,0.35)`, `rx: 999px` |
| **Beat Sub-Label** | `Plus Jakarta Sans` | `22px` | `700` | `1.2` | `0.14em` uppercase, `--gold-bright` |
| **Surah / Context Note** | `Plus Jakarta Sans` | `20px` | `500` | `1.35` | `0.02em`, `--ink-muted` |
| **Arabic Hero (Single Verse)** | `Amiri` | `64px` | `700` | `1.72` | `dir="rtl"`, `lang="ar"`, `--ink-primary` *(extra line-height clears harakat/shaddah)* |
| **Arabic Triple-Row (Beat 3)** | `Amiri` | `46px` | `700` | `1.65` | `dir="rtl"`, `lang="ar"`, `--ink-primary` |
| **Indonesian Translation** | `Plus Jakarta Sans` | `30px` | `400` | `1.45` | `max-width: 820px`, `text-wrap: balance`, `--ink-secondary` |
| **Diagram Labels / Pills** | `Plus Jakarta Sans` | `24px` | `600` | `1.3` | `white-space: nowrap` on short tags |
| **Numeric Callouts (`3`, `→ 64`)** | `Plus Jakarta Sans` | `56px–76px` | `800` | `1.05` | `font-variant-numeric: tabular-nums`, `--gold-bright` / `--ink-dark` |
| **Bottom CTA Pill (Beat 4C)** | `Plus Jakarta Sans` | `28px` | `700` | `1.2` | `--ink-dark` on linear-gradient(`#F7DC88`, `#E6C26E`), `padding: 18px 38px` |

### Golden Highlight Box (`.ar-word-box`) Component Spec
- Wraps each target Arabic anchor word inline (`display: inline-block; position: relative; padding: 2px 14px; margin: 0 4px;`).
- Overlaid `<svg class="box-svg" preserveAspectRatio="none">` renders a `<rect rx="12" ry="12" stroke="#F7DC88" stroke-width="2.5" fill="rgba(247,220,136,0.12)" vector-effect="non-scaling-stroke">`.
- **Snap Animation (`0.38s`):** `strokeDashoffset` animates `100% → 0%` (`ease: "power2.inOut"`), word text tints `#F4F6FA → #FFF2B2`, outer `drop-shadow(0 0 14px rgba(247,220,136,0.45))` blooms, subtle container scale pulse `1.0 → 1.035 → 1.0`.

---

## 4. Persistent World Layers & Motion Language

### 4.1 Persistent `#world-svg` (`viewBox="0 0 1080 1920"`)
1. **Layer 0 (`#sky-bg`):** Full-canvas `<rect>` with vertical linear gradient (`--sky-top → --sky-mid → --sky-horizon`) + `#horizon-bloom` radial gradient (`cx=540, cy=1360, r=680`).
2. **Layer 1 (`#starfield`):** 46 static-position stars (`y: 140 – 1260`, mix of `r=1.5–2.8px` dots and 4-point sparkles). Ambient twinkle (`opacity: 0.25 ↔ 0.85`, staggered `sine.inOut`) during Beats 1–2; fades `opacity → 0.18` in Beat 3 and `→ 0` by `00:24.5`.
3. **Layer 2 (`#crescent-moon`):** Anchored top-right at `(cx=875, cy=325)` (clear of Band B text and above right-rail UI). SVG `<mask>` crescent (`r=34` minus offset `r=30`) + soft radial `#moon-halo` (`r=145`). Subtle `±4px` vertical float over 40s; opacity `1.0` (Beats 1–2) → `0.55` (Beat 3) → `0.08` (Beats 4–5).
4. **Layer 3 (`#dawn-sun-system`):** Centered behind valley `(cx=540)`. Hidden (`opacity: 0, cy: 1410`) in Beats 1–2; warm underglow peeks in Beat 3; rises to `cy=1080` in Beat 4A (`r=95`); stays glowing behind clouds in Beat 4B; swells to `cy=1040, r=130` in Beat 4C. Includes 12 rotating radial `#god-rays` (`mix-blend-mode: screen`, continuous `+1.5°/sec` rotation).
5. **Layer 4 (`#mountains-persistent`):** Three continuous full-bleed silhouette paths (`x: -40 → 1120`, base `y: 1920`):
   - `#mtn-far`: Ridge peaks `y: 1275 – 1375`, dipping into a clean **V-valley at `(540, 1365)`** to frame the rising sun.
   - `#mtn-mid`: Asymmetric flanking peaks (`y: 1320 – 1435`).
   - `#mtn-near`: Foreground ridge (`y: 1385 – 1470`, solid down to `1920`) topped with a `1.5px` rim-light stroke (`#E6C26E`) whose `stroke-opacity` rises from `0.08` (night) → `0.50` (dawn).
6. **Layer 5 (`#stage-beats`):** Individual beat containers (`#beat-1` through `#beat-5`), positioned in Band B/C/D.
7. **Layer 6 (`#film-grain-overlay`):** Subtle animated SVG `<feTurbulence>` / noise overlay (`opacity: 0.035`, `mix-blend-mode: overlay`) across the entire `#stage` to eliminate 8-bit H.264 gradient banding in the dark sky.

### 4.2 Motion Language & Continuity Rules
- **No Dead Frames:** Even during VO holds, starlight motes, liquid meniscus ripples, god-rays, or gentle halo breaths keep subtle `1%–3%` motion alive.
- **Standard Entrances:** `y: +20px → 0`, `opacity: 0 → 1`, `0.55s`, `ease: "power3.out"`.
- **Standard Exits / Beat Crossfades:** `y: 0 → -16px`, `opacity: 1 → 0`, `0.40s`, `ease: "power2.in"`, overlapping next beat entrance by `0.15s`.

---

## 5. Scene-by-Scene Motion Spec (40.0s / 1,200 Frames)

### Beat 1: Hook & Janji — Nocturnal Vessel (`00:00.0 – 00:07.0` | `f0 – f210`)
- **Script Anchor:** QS. Ad-Dhuha 93:5 — *"Kalau hari ini hatimu terasa berat, ayat ini turun untukmu: Allah pasti memberimu, hingga hatimu sungguh ridha."*
- **Layout & Layers:**
  - **Band A (`y: 176–305`):** Top pill `QURAN DALAM ANGKA · القرآن بالأرقام` (`y=176`) + Sub-label `JANJI UNTUKMU` (`y=246`) + Context micro-note `Turun saat Nabi ﷺ sedang bersedih · QS. Ad-Dhuha 93:5` (`y=286`).
  - **Band B (`y: 380–670`):** Arabic `وَلَسَوْفَ يُعْطِيكَ رَبُّكَ فَتَرْضَىٰ` (`64px Amiri`, `y=430`), Indonesian translation below (`y=565`).
  - **Band C (`cx=540, cy=1050`):** Translucent glass amphora/vessel (`width: 220px, height: 300px`, `y: 890–1190`) resting on subtle horizon mist above the valley.
- **GSAP Choreography:**
  - `00:00.0 (f0)` — Persistent sky/stars/moon fade in (`0.4s`); Top Pill & `JANJI UNTUKMU` enter (`y: +14 → 0`, `power3.out`). Glass vessel outline (`stroke="#E6ECF5"`, `2px`) draws via `strokeDashoffset` (`0.7s`).
  - `00:00.6 – 00:05.4 (f18–f162)` — **Starlight Vessel Fill:** 18 golden droplets (`r: 3–6px`, `#FFF2B2`) spawn staggered from upper Band C (`y=710`) and stream down into the vessel neck (`y=890`, `power1.in`, fading on impact with a tiny ripple ring). Inside `#vessel-clip`, `#gold-liquid` rises smoothly from `y=1190` (`0%`) up to `y=945` (`82%`) with a gently undulating sine-wave surface path.
  - `00:02.4 (f72)` — Context micro-note fades in (`0.5s`).
  - `00:03.2 – 00:05.0 (f96–f150)` — Arabic words reveal RTL word-by-word (`stagger: 0.14s`, `y: +10 → 0`). Indonesian translation fades in at `00:03.8 (f114)`.
  - `00:05.2 (f156)` — **Golden Box Snap** draws around `فَتَرْضَىٰ` (`0.38s`); simultaneously, `#vessel-halo` (`r=270` radial gold bloom behind jar) pulses bright (`opacity: 0 → 0.72 → 0.55`, `back.out(1.4)`).
  - `00:06.5 – 00:07.0 (f195–f210)` — Band B text fades up (`y: -16`, `0.4s`); vessel scales down slightly (`1.0 → 0.85`) and dissolves into the Beat 2 horizontal baseline.
- **Audio / SFX Sync:** `[00:00.0]` Nocturnal pad + felt piano (`-18 LUFS`); `[00:00.5]` Shimmering starlight twinkle cascade; `[00:05.2]` Crystalline chime on `فَتَرْضَىٰ`.

---

### Beat 2: Perspektif Masa Depan — Comparison Bar (`00:07.0 – 00:13.0` | `f210 – f390`)
- **Script Anchor:** QS. Ad-Dhuha 93:4 — *"Sebab apa yang sedang Allah siapkan di depanmu, jauh lebih baik dari semua yang telah berlalu."*
- **Layout & Layers:**
  - **Band A:** Top Pill persists; Sub-label crossfades to `APA YANG MENANTI · QS. Ad-Dhuha 93:4` (`y=246`).
  - **Band B (`y: 390–660`):** Arabic `وَلَلْآخِرَةُ خَيْرٌ لَّكَ مِنَ الْأُولَىٰ` (`64px Amiri`, `y=430`), Indonesian translation (`y=560`).
  - **Band C (`y: 740–1250`):** Comparison Baseline at `y = 1210` (`x: 160 → 900`, `2px` `#E6ECF5` gradient-ended line):
    - **Right Anchor (`x=770`, Past):** Small dim slate bar (`width: 58px, height: 34px`, `#4A5568`, `rx=6`) + dot, label below/above: `الْأُولَىٰ` (`30px Amiri`) + `Yang Lalu` (`22px`).
    - **Center Connector (`x: 695 → 385, y=1140`):** Glowing horizontal arrow (`stroke="#F7DC88"`, `2.5px`) pointing left from Past to Future.
    - **Left Anchor (`x=290`, Future):** Tall ascending gold bar (`width: 88px, max-height: 390px`, vertical gradient `#D9A44E → #FFF2B2`, `rx=10`) crowned by a luminous floating orb (`r=22`, `#FFF2B2` + radial halo) + label `الآخرة` / `Yang Menanti`.
- **GSAP Choreography:**
  - `00:07.0 – 00:07.7 (f210–f231)` — Horizontal baseline draws outward from center (`scaleX: 0 → 1`, `power2.out`). Band B Arabic & translation enter (`00:07.3`, `0.5s`).
  - `00:08.1 (f243)` — Right-side `الْأُولَىٰ / Yang Lalu` small bar rises (`height: 0 → 34px`, `0.35s`, muted `opacity: 0.78`).
  - `00:09.0 – 00:09.8 (f270–f294)` — Glowing arrow draws leftward (`strokeDashoffset`, `power2.inOut`) directing eye to left column.
  - `00:09.8 – 00:11.6 (f294–f348)` — Left-side `الآخرة / Yang Menanti` tall gold bar ascends smoothly (`height: 0 → 390px`, `power3.out`), carrying the glowing orb upward to `y=775`.
  - `00:10.3 (f309)` — **Golden Box Snap** locks around `خَيْرٌ` (`0.38s`) synced to *"jauh lebih baik"*.
  - `00:12.5 – 00:13.0 (f375–f390)` — Comparison diagram & Band B fade out softly (`0.45s`) as the horizon begins warming behind the mountains.
- **Audio / SFX Sync:** `[00:07.0]` Warm sub-bass swell enters; `[00:07.2]` Muted UI whoosh; `[00:10.3]` Crystalline chime + rising tonal shimmer on bar growth.

---

### Beat 3: Bukti Pola Ilahi — `3 → 3` Icons (`00:13.0 – 00:23.0` | `f390 – f690`)
- **Script Anchor:** QS. Ad-Dhuha 93:6–8 — *"Lihat buktinya. Saat engkau yatim, Dia melindungi; saat engkau tersesat, Dia menuntun; saat kekurangan, Dia mencukupkan. Tiga kali Dia menemukanmu, tiga kali pula Dia memberimu."*
- **Layout & Layers:**
  - **Environment:** Sky & horizon smoothly transition to **Phase 2 Pre-Dawn Anticipation** (`00:13.0 – 00:15.5`, `--horizon-glow-op: 0 → 0.48`); crescent moon dims to `0.55`.
  - **Band A:** Sub-label `POLA PERTOLONGAN · QS. Ad-Dhuha 93:6–8`.
  - **Band B (`y: 350–635`):** Stacked 3-row Arabic clauses (`46px Amiri`, centered around `x=500`, paired with numbered circular gold badges `1`, `2`, `3` at `x=870` on the right):
    1. (`y=375`) Badge `1` + `أَلَمْ يَجِدْكَ يَتِيمًا فَآوَىٰ` (Box: `يَتِيمًا`)
    2. (`y=470`) Badge `2` + `وَوَجَدَكَ ضَالًّا فَهَدَىٰ` (Box: `ضَالًّا`)
    3. (`y=565`) Badge `3` + `وَوَجَدَكَ عَائِلًا فَأَغْنَىٰ` (Box: `عَائِلًا`)
  - **Band C Upper (`y: 740–930`):** Reserved clean space for the `3 → 3` Equation Payoff:
    - Left block (`x=330`): `3` (`76px` bold gold) + `Dia menemukanmu` (`20px` pill)
    - Center arrow (`x=520`): `→` (`56px` gold)
    - Right block (`x=710`): `3` (`76px` bold gold) + `Dia memberimu` (`20px` pill)
  - **Band C/D Ridge (`y: 1030–1310`):** Three crisp `2px` geometric SVG line icons positioned at `x = 220`, `x = 520`, `x = 820` *(keeps right edge clear of `x=940` UI rail)*:
    - `x=220`: **Rumah** (shelter house + interior roof shield) + label `Yatim → Dilindungi` (`y=1245`)
    - `x=520`: **Bintang** (8-point guiding star) + label `Tersesat → Ditunjuki` (`y=1245`)
    - `x=820`: **Gandum** (3-ear wheat stalk) + label `Kekurangan → Dicukupkan` (`y=1245`)
- **GSAP Choreography:**
  - `00:13.0 – 00:14.2 (f390–f426)` — All 3 Arabic rows + all 3 unlit outline icons enter dimly (`opacity: 0.28`, muted slate `#52607A`) so the viewer immediately sees the `1–2–3` pattern structure.
  - `00:14.5 (f435)` — **Item 1 Ignites:** Row 1 brightens (`opacity: 0.28 → 1.0`), golden box snaps on `يَتِيمًا` (`00:14.8`), Icon 1 (**Rumah**) strokes glow `#F7DC88` with radial aura (`scale: 0.92 → 1.06 → 1.0`, `back.out(1.5)`), label `Yatim → Dilindungi` lights up.
  - `00:16.5 (f495)` — **Item 2 Ignites:** Row 2 brightens, golden box snaps on `ضَالًّا` (`00:16.8`), Icon 2 (**Bintang**) ignites & rotates gently `+15°`, label `Tersesat → Ditunjuki` lights up.
  - `00:18.4 (f552)` — **Item 3 Ignites:** Row 3 brightens, golden box snaps on `عَائِلًا` (`00:18.7`), Icon 3 (**Gandum**) ignites, label `Kekurangan → Dicukupkan` lights up.
  - `00:20.2 – 00:22.4 (f606–f672)` — **Equation Payoff:** Left `3 (Dia menemukanmu)` pops in (`00:20.2`), arrow draws (`00:20.7`), Right `3 (Dia memberimu)` pops in (`00:21.1`) as all 3 icons pulse warmly in unison.
  - `00:22.5 – 00:23.0 (f675–f690)` — Stacked verses, equation, and 3 icons fade smoothly out (`0.45s`) as the dawn sun begins rising behind the valley.
- **Audio / SFX Sync:** `[00:13.0]` Hopeful string/pad lift; `[00:14.5 / 00:16.5 / 00:18.4]` Three ascending crystalline tonal clicks; `[00:20.2]` Warm resonant chord chime on `3 → 3`.

---

### Beat 4A: Fajar & Ganti yang Lebih Baik — Sunrise God-Rays & Blooming Tree (`00:23.0 – 00:28.5` | `f690 – f855`)
- **Script Anchor:** QS. Al-Anfal 8:70 — *"Maka jika ada yang diambil darimu, Allah sedang menumbuhkan ganti yang jauh lebih baik."*
- **Layout & Layers:**
  - **Environment:** Full **Phase 3 Golden Dawn** transition (`00:23.0 – 00:25.0`): horizon warms to `#D9934C`, stars vanish, crescent moon dims to `0.08`, mountain near-ridge gets `#E6C26E` golden rim-light (`0.50` opacity).
  - **Band A:** Sub-label `GANTI YANG LEBIH BAIK · QS. Al-Anfal 8:70`.
  - **Band B (`y: 380–670`):** Arabic `يُؤْتِكُمْ خَيْرًا مِّمَّا أُخِذَ مِنكُمْ` (`64px Amiri`), Indonesian translation below.
  - **Band C (`cx=540, cy=1080`):**
    - `#dawn-sun-system`: Glowing solar disc (`r=95`, gradient `#FFF2B2 → #E6C26E`) + 12 sweeping diagonal `#god-rays` radiating across Band C/mid-sky.
    - `#blooming-tree`: Organic SVG silhouette tree rooted in the mountain valley `(540, 1365)` rising upward (`y: 1365 → 900`) directly across the luminous sun disc: trunk + 6 branching limbs (`#070A12` with `1.5px` warm gold rim highlight) + 24 layered blossom clusters (`#FFFDF5` petals + `#FFF2B2` centers) + 10 rising golden pollen motes.
- **GSAP Choreography:**
  - `00:23.0 – 00:25.2 (f690–f756)` — Sun rises from behind mountain valley (`cy: 1410 → 1080`, `power2.out`) while god-rays fan open (`opacity: 0 → 0.42`, rotating slowly `+8°` continuously through Beat 4C).
  - `00:23.3 (f699)` — Band B Arabic & translation enter cleanly over dark-navy upper sky.
  - `00:23.6 – 00:25.4 (f708–f762)` — Bare tree trunk & branches draw upward rapidly (`strokeDashoffset`, `power2.out`).
  - `00:25.5 – 00:27.5 (f765–f825)` — 24 white-gold blossoms pop open across canopy branches (`scale: 0 → 1`, staggered `0.04s`, `back.out(1.6)`); 10 gentle pollen motes drift upward.
  - `00:26.8 (f804)` — **Golden Box Snap** locks around `خَيْرًا` (`0.38s`) synced to *"jauh lebih baik"*.
  - `00:28.1 – 00:28.5 (f843–f855)` — Blooming tree & Band B text dissolve cleanly (`0.4s`), leaving the glowing dawn sun anchored at `cy=1080`.
- **Audio / SFX Sync:** `[00:23.0]` Radiant dawn music swell; `[00:23.2]` Gentle morning breeze swell; `[00:26.5]` Organic bloom shimmer + crystalline tick on `خَيْرًا`.

---

### Beat 4B: Badai & Kebaikan Tersembunyi — Parting Clouds & Wildflowers (`00:28.5 – 00:33.5` | `f855 – f1005`)
- **Script Anchor:** QS. Al-Baqarah 2:216 — *"Badai yang kau benci hari ini, bisa jadi sedang menyirami kebaikan untukmu."*
- **Layout & Layers:**
  - **Band A:** Sub-label `KEBAIKAN TERSEMBUNYI · QS. Al-Baqarah 2:216`.
  - **Band B (`y: 380–670`):** Arabic `وَعَسَىٰ أَن تَكْرَهُوا شَيْئًا وَهُوَ خَيْرٌ لَّكُمْ` (`60px Amiri`), Indonesian translation below.
  - **Band C/D (`y: 940–1390`):**
    - `#storm-clouds`: Two overlapping dark slate SVG clouds (`#cloud-left`, `#cloud-right`, fills `#1E2538` / `#2B344D`, subtle silver top rim `#64748B`) hovering at `(cx=540, cy=1050)` across the sun.
    - `#rain-streaks`: 16 diagonal dashed rain lines (`#9BB0D1`, `opacity: 0.55`) clipped between cloud underside (`y=1110`) and mountain ridge (`y=1380`).
    - `#ridge-wildflowers`: 11 delicate SVG wildflowers (`#6F8C65` curved stems + `#F7DC88` / `#FFF2B2` 5-petal blooms) anchored along the mountain crests (`x: 160 – 900, y: 1270 – 1390`).
- **GSAP Choreography:**
  - `00:28.5 – 00:29.5 (f855–f885)` — `#cloud-left` and `#cloud-right` glide inward to eclipse the sun (`x: ±140 → 0`, `opacity: 0 → 0.96`); sky briefly dims via Phase 3b Storm Veil (`0.6s`). Band B verse enters at `00:28.8`.
  - `00:29.0 – 00:31.0 (f870–f930)` — Diagonal rain streaks animate continuously downward (`y: -60 → +180` loop, `linear`) watering the dark ridge.
  - `00:31.0 – 00:32.6 (f930–f978)` — **Clouds Part & Wildflowers Bloom:** Rain fades out (`0.3s`); clouds separate left & right (`x: 0 → ±260px`, `opacity: 0.96 → 0`, `power2.inOut`) as Storm Veil lifts back to bright Golden Dawn! Simultaneously, wildflower stems draw upward (`strokeDashoffset`, `0.5s`) and golden blooms pop open along the peaks (`scale: 0 → 1`, `back.out(1.7)`).
  - `00:31.8 (f954)` — **Golden Box Snap** draws around the two-word phrase `خَيْرٌ لَّكُمْ` (`0.4s`) synced to *"kebaikan untukmu"*.
  - `00:33.1 – 00:33.5 (f993–f1005)` — Wildflowers shimmer into warm mist & Band B crossfades into Beat 4C.
- **Audio / SFX Sync:** `[00:28.8]` Soft light rain patter (`00:28.8–00:31.0`); `[00:31.4]` Bright harmonic sparkle + soft chime on `خَيْرٌ لَّكُمْ` and flower bloom.

---

### Beat 4C: Pelipatgandaan Syukur & CTA — `→ 64` Sun Orbs (`00:33.5 – 00:38.5` | `f1005 – f1155`)
- **Script Anchor:** QS. Ibrahim 14:7 — *"Dan saat engkau bersyukur, Allah pasti menambahnya berlipat ganda. Tulis Alhamdulillah di komentar."*
- **Layout & Layers:**
  - **Band A:** Sub-label `JANJI SYUKUR · QS. Ibrahim 14:7`.
  - **Band B (`y: 380–670`):** Arabic `لَئِن شَكَرْتُمْ لَأَزِيدَنَّكُمْ` (`68px Amiri`), Indonesian translation below.
  - **Band C (`cx=540, cy=1040`):**
    - Expanded luminous dawn sun (`r=130`, intense `#FFF2B2` core).
    - **Multiplying Orbs (`#sun-orbs`):** 64 small glowing golden spheres (`r: 4–9px`, `#FFF2B2` & `#F7DC88`) arranged in expanding golden-angle Fibonacci phyllotaxis rings (`radius: 40 → 260px`) radiating from the sun center.
    - **Center Counter Badge:** Crisp numeric readout inside sun core (`→ 64`, `56px` bold `tabular-nums` `#070A12` on `#FFF2B2` core, or inside a clean `#0B1020` translucent ring with `#FFF2B2` text for guaranteed contrast). *Design choice: translucent dark-navy badge `rgba(11,16,32,0.78)` with `2px solid #F7DC88` ring around `→ 64` inside the sun center guarantees `>12:1` contrast regardless of glow intensity.*
  - **Band D Safe Lower Zone (`cx=515, y=1405`, well above `y=1540` dead zone):**
    - Bottom CTA Pill: `Tulis "Alhamdulillah" di komentar` (`Plus Jakarta Sans`, `28px` bold `#070A12` on `#F7DC88 → #E6C26E` pill with soft gold outer shadow).
- **GSAP Choreography:**
  - `00:33.5 – 00:34.2 (f1005–f1026)` — Sun swells (`r: 95 → 130`, `power2.out`); Band B Arabic & translation enter (`00:33.8`).
  - `00:34.4 – 00:36.6 (f1032–f1098)` — **Orb Multiplication (`1 → 4 → 16 → 64`):** Fibonacci orb burst animates outward in 4 accelerating waves (`scale: 0 → 1`, `power2.out`, subtle orbital drift); center counter ticks smoothly `1 → 64` (`roundProps`, `tabular-nums`, `2.0s`).
  - `00:35.3 (f1059)` — **Golden Box Snap** locks around `لَأَزِيدَنَّكُمْ` (`0.38s`) synced to *"berlipat ganda"*.
  - `00:36.8 (f1104)` — Bottom CTA Pill glides up (`y: +24 → 0`, `opacity: 0 → 1`, `back.out(1.4)`), followed by one gentle glow pulse (`1.0 → 1.04 → 1.0`) at `00:37.5`.
  - `00:38.2 – 00:38.5 (f1146–f1155)` — Top Pill, Band B text, orbs, and CTA pill fade cleanly out (`0.35s`) into the Beat 5 Outro.
- **Audio / SFX Sync:** `[00:33.5]` Dawn music emotional peak; `[00:35.2]` Cascading luminous sparkles on orb burst; `[00:36.9]` Soft tap/chime on CTA pill arrival.

---

### Beat 5: Outro / Brand Sting (`00:38.5 – 00:40.0` | `f1155 – f1200`)
- **Script Anchor:** *(No VO — pure warm resonance & clean fade)*
- **Layout & Layers:**
  - Centered in quiet upper-middle sky (`cx=540, cy=840`) over the glowing dawn horizon & dark mountain silhouettes:
    - **Octagonal Islamic Emblem (`#outro-badge`):** Two concentric rotated squares (`width: 170px, height: 170px`, `0°` and `45°` Rub el Hizb star-octagon, `stroke="#F7DC88"`, `stroke-width="2.5"`, `fill="rgba(11,16,32,0.72)"`).
    - **Inner Arabic Mark:** `ص 88` (`52px Amiri`, `#FFF2B2`, centered inside octagon).
    - **Title Lockup (`y=1005`):** Hairline gold rule (`width: 120px, height: 1.5px`) + `QURAN DALAM ANGKA` (`26px Plus Jakarta Sans`, weight `700`, `letter-spacing: 0.2em`, `#F4F6FA`).
- **GSAP Choreography:**
  - `00:38.5 – 00:39.0 (f1155–f1170)` — Octagon emblem strokes draw & scale (`0.90 → 1.0`, `power3.out`); `ص 88` and `QURAN DALAM ANGKA` fade up (`y: +12 → 0`, `0.4s`).
  - `00:39.0 – 00:40.0 (f1170–f1200)` — Clean contemplative hold while sun halo & god-rays breathe gently (`opacity: 0.45 → 0.35`)—no abrupt freeze or dead frame; subtle vignette darkens `5%` at `f1195–f1200` for loop/end polish.
- **Audio / SFX Sync:** `[00:38.6]` Single pure warm bell/harmonic resolve; `[00:38.5–00:40.0]` Music tapers smoothly to silence by `00:40.0`.

---

## 6. Reusable Components, Registry & Media Plan

### 6.1 Reusable Scene Components (Built in `scenes/quran-dalam-angka/`)
1. **`.ar-word-box` (Golden Box Highlight):** Parameterized inline wrapper + SVG `<rect>` stroke-draw helper (`snapBox(el, atTime)`) reused across all 8 Arabic anchor words (`فَتَرْضَىٰ`, `خَيْرٌ`, `يَتِيمًا`, `ضَالًّا`, `عَائِلًا`, `خَيْرًا`, `خَيْرٌ لَّكُمْ`, `لَأَزِيدَنَّكُمْ`).
2. **`#beat-header` (Top Pill + Dynamic Sub-Label):** Persistent top brand badge + crossfading beat sub-label.
3. **`#world-svg` (Persistent Environment Rig):** Sky CSS-var driver, procedural 46-star twinkle loop, crescent moon mask, 3-layer mountain silhouettes with dynamic dawn rim-light, rising sun + 12-ray `#god-rays`.
4. **`#film-grain-overlay` (Anti-Banding Grain):** Lightweight procedural noise overlay (`opacity: 0.035`) — conceptual equivalent to `hyperframes-registry`'s `grain-overlay` / `blur-in` text entrance primitives (note: this repo renders via Playwright + GSAP `modules/renderer/render_final.mjs` rather than `@hyperframes/cli`, so inline SVG/CSS implementations keep the scene 100% self-contained with zero external network asset dependencies besides Google Fonts).

### 6.2 Media & Audio Assets Required (`media-use`)
| Asset | Spec / Source | Sync Notes |
| :--- | :--- | :--- |
| **Voiceover (`vo.wav` + `timestamps.json`)** | `Charon` Indonesian baritone TTS (`98 words`, `~38.5s`), calm mentor pacing (`~2.5 wps`). | Beat markers at `0.2s`, `7.3s`, `13.3s`, `23.3s`, `28.8s`, `33.8s`; golden-box snaps synced directly to word timestamps! |
| **BGM Stem (`bgm_dawn.wav`)** | Sparse nocturnal ambient pad + soft felt piano → warm sub-bass (`0:07`) → string lift (`0:13`) → golden dawn swell (`0:23–0:38.5`) → clean resolve (`0:40`). | Duck to `-18 LUFS` under `Charon` VO; sidechain/dip gently during spoken phrases. |
| **Micro-SFX Pack** | 1) Starlight twinkle cascade (`0:00.5`)<br>2) Crystalline box chime (`×6` highlights)<br>3) Soft UI whoosh (`0:07.2`)<br>4) Ascending tonal clicks `1, 2, 3` (`0:14.5/16.5/18.4`)<br>5) Morning breeze & bloom shimmer (`0:23.2 / 0:26.5`)<br>6) Light rain patter (`0:28.8–0:31.0`)<br>7) Orb sparkle burst (`0:35.2`)<br>8) Warm bell resolve (`0:38.6`) | Mix `-20` to `-14 dB` relative to VO; zero harsh high-frequency clipping. |
| **Fonts** | `Amiri` (`400, 700`) & `Plus Jakarta Sans` (`400, 500, 600, 700, 800`) | Preload & await `document.fonts.ready` before frame capture in Playwright. |

---

## 7. Readability, Contrast & Pacing Risk Flags

1. **Beat 3 (`00:13 – 00:23`) Vertical & Spoken Density Risk:**
   - **Risk:** 3 stacked Arabic verses (`25 words` spoken in `10.0s`) + `3 → 3` equation + 3 ridge icons could crowd Band B/C or overrun `10.0s` if `Charon` pauses too long between semicolons.
   - **Mitigation:** Lock Beat 3 Arabic rows at `46px` (`y=375, 470, 565`), keep only active row at `100%` brightness during `14.5s–20.0s`, reserve `y=740–930` exclusively for `3 → 3`, and space the 3 icons at `x=220, 520, 820` to clear the right UI rail (`x>940`). Keep `Charon` inter-clause pauses crisp (`≤0.25s`).
2. **Beat 4A–4C Sunrise Contrast Risk:**
   - **Risk:** If the `#D9934C` / `#FFF2B2` sunrise gradient bleeds too high up the canvas, white Arabic text (`#F4F6FA`) and gold boxes (`#F7DC88`) in Band B could drop below `4.5:1` contrast after H.264 compression.
   - **Mitigation:** Pin `--sky-top: #101933` and `--sky-mid: #242B48` down through `y=750px` (`55%` vertical stop) even at full sunrise, confining `#D9934C` / `#F5BA68` glow to `y > 900px`.
3. **Beat 4C `→ 64` Counter Contrast Risk:**
   - **Risk:** Light gold numerals (`#F7DC88`) directly over the bright `#FFF2B2` sun core will wash out.
   - **Mitigation:** Seat `→ 64` inside a dark translucent pill/ring (`rgba(11,16,32,0.78)` with `2px solid #F7DC88`) centered on `(540, 1040)` so contrast stays `>12:1`.
4. **Beat 4C Bottom CTA Safe-Zone Risk:**
   - **Risk:** Placing `"Tulis Alhamdulillah di komentar"` below `y=1540` will be covered by TikTok/Reels captions.
   - **Mitigation:** Anchor CTA pill at `y=1405` (height `~68px`, bottom edge `y=1473`), giving `67px` safety buffer above the `1540px` dead zone.
5. **Beat 1 Arabic `Amiri` Diacritic Clipping:**
   - **Risk:** Tall harakat (`فَتَرْضَىٰ`, `لَأَزِيدَنَّكُمْ`) can clip against `.ar-word-box` borders at standard `1.2` line-height.
   - **Mitigation:** Enforce `line-height: 1.72` on Arabic hero text and `padding: 4px 16px` on `.ar-word-box` so SVG highlight strokes clear all tashkeel marks cleanly.

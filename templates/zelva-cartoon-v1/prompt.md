# Template: `zelva-cartoon-v1` — Zelva-Style Cartoon Shorts (12-Step Pipeline)

Template terisolasi bergaya **European 2D Animated Film Still** (palet *ultramarine blue, salmon pink, mustard ochre*, wajah karikatur dengan *hooked nose* & *dot pupils*, *rim light* hangat, *cut cepat* 0.5–3 detik pada kata narasi, *caption kuning* 2–3 kata di 75% layar, dan *date card*).

---

## Step 1–2: Audio First & `narration_timed.txt`
1. Tulis kisah nyata (60–90 detik): **mulai di tengah aksi (*in media res*) → kembali ke masa lalu → tutup dengan *twist***.
2. Siapkan VO (`narration.mp3` dari ElevenLabs atau `vo.wav` dari `tts_client.py` `Charon`/`Fenrir`).
3. Jalankan prompt timing (atau `align_whisper.py`) untuk menghasilkan `narration_timed.txt`:
   ```text
   In this folder there is narration.mp3, my voiceover for a YouTube Short. Listen to it and write narration_timed.txt: one line per sentence, in this format: start-end. sentence, with the start and end time in seconds with two decimals (for example 00.00-07.76. November 1916, a hospital ship is sinking.). Use the exact words spoken, and make the times match the audio as closely as you can.
   ```

---

## Step 3–4: `style_block.txt` & `shotlist.md`
Gunakan prompt berikut untuk menghasilkan `shotlist.md`:
```text
You are the storyboard artist for a 9:16 animated true-story YouTube Short. Read narration_timed.txt (every line of the voiceover with its start and end second) and style_block.txt in this folder, and listen to narration.mp3 if you can. Write shotlist.md: a markdown table with the columns shot, in-out seconds, narration words, IMAGE PROMPT and MOTION PROMPT. Rules: cut on the words, a new shot every 0.5 to 3 seconds; the first 5 seconds get at least 5 fast shots; the last shot is the longest and slowest. Mix shot sizes every time: extreme close-up of eyes, hands and object inserts, over-the-shoulder, low angle, overhead, wide establishing. Every IMAGE PROMPT starts with the full text of style_block.txt, then describes the shot: who is in it, what they do, their expression, camera angle, key light colour and direction, and the background, with period-correct props for <YEARS_AND_PROPS>. Always write the main character as 'the person from the <MAIN_CHAR> character sheet'. Never put words, letters or names inside a picture. Every MOTION PROMPT is one camera move plus one or two small actions, and ends with: keep the drawn 2D cel style exactly, no 3D, no realism, no morphing faces, no text, no music, no talking. Mark the 10 shots that most need movement with CLIP. If a character speaks on camera, mark that shot TALK and write the exact spoken line in quotes without 'no talking'. At the bottom, list every recurring character with one fixed line (age, build, face, hair, clothes) for their character sheet. Double-check every fact against the narration and fix any shot that repeats the one before it.
```

---

## Step 6–9: Character Sheets & Batch-of-8 Images (0 Credits)
- **Character Sheet Prompt:**
  ```text
  [paste style_block.txt], character model sheet on a plain warm light background, the same person shown full body front view, three-quarter view and side view, plus three head close-ups with different expressions (calm, shocked, relieved), no text, no labels: [paste fixed character line]
  ```
- **Older / New Clothes Variant:**
  ```text
  Use the attached character sheet. Make a new character sheet of the exact same person, [X] years older, in [new outfit]: [fixed line]. Same face, same proportions, new clothes.
  ```
- **Flow Agent Memory ("Ink cartoon house style"):**
  `Every image in this project uses this exact style: [paste style_block.txt]`
- **Batch of 8 Prompt:**
  ```text
  Make 8 separate images, one per numbered item, 9:16, using the Ink cartoon house style memory and its style reference image. Use the character sheets in this project for every person who appears: [mapping]. 1. [shot 1] ... 8. [shot 8]
  ```

---

## Step 10–11: Selective Video Animation (`Veo 3.1 Lite`, 9:16)
- Nyalakan **Return silent videos** di Flow Settings (kecuali untuk shot `TALK`).
- **Motion Prompt Pattern:**
  `[one camera move], [one or two small actions], keep the drawn 2D cel style exactly, no 3D, no realism, no morphing faces, no text, no music, no talking`
- **TALK Shot Pattern:** Matikan *Return silent videos* khusus klip ini, masukkan dialog pendek di dalam tanda kutip, dan hapus `no talking`.

---

## Step 12: Automated VO-Synced Edit & Hybrid Render (`modules/zelva_cartoon_engine/`)
1. **VO-First Chunking (`audio_chunks.json`):** Pecah audio VO menjadi micro-beat `1.5–3.5s` tepat di batas kata/klausa (`VoAudioChunk`). Setiap `ZelvaShotSpec` **wajib** cocok 1:1 dengan `audio_chunks.json` (`validate_vo_sync`, toleransi `±0.05s`) dan urut kronologis (tanpa lompat mundur).
2. **Flow MCP Zero-Credit Batch (`flow_agent_images`):** Generate seluruh keyframe dalam chunk-of-8 (`0` kredit) memakai referensi `asset:<Karakter>`.
3. **Motion Commandments (`build_zelva_motion_prompt`):** Gunakan default **`Omni 1.2 Flash` + resolusi `360p`** (untuk irit kuota/biaya) dengan pola: `[1 slow camera move], [1 gentle action], gentle subtle movement only, preserve exact 2D hand-drawn cel art style, no 3D, no morphing faces, no spinning, no flying objects, no text, no subtitles, no music, no talking.`
4. **Hybrid Supersampled Render (`scripts/render_zelva_story.py`):**
   - `build_base_video()` merender klip `.mp4` asli (dengan `-stream_loop` + `clip_start_sec`) dan still `2×` supersampled `zoompan` (`2160x3840 -> 1080x1920`) + fade `0.15s` antar lokasi.
   - Overlay HTML/GSAP transparan (`date-card` + caption kuning 2–3 kata di `74%` tinggi layar) di-composite di atas base video + `vo_mixed.wav`.

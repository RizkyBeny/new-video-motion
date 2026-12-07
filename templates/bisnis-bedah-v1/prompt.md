# Template: `bisnis-bedah-v1` (Isolated Reusable Business Explainer)

Template terisolasi bergaya **2D Indonesian Editorial Comic** (terinspirasi dari channel *Konglo*) dengan karakter host konsisten **"Mas Raka"** (`character.json` + `character_ref.png`) dan dukungan penuh rasio **9:16** (`1080×1920`) maupun **16:9** (`1920×1080`).

## Cara Memanggil untuk Topik Baru
1. Jalankan CLI:
   ```bash
   uv run python scripts/new_bisnis_video.py --slug <slug-topik> --title "<Judul Video>" --aspect 9:16
   ```
   *(atau `--aspect 16:9` untuk YouTube horizontal)*.
2. Gunakan `templates/bisnis-bedah-v1/character_ref.png` sebagai `references` pada `flow_agent_images` (0 kredit) dan awali setiap prompt dengan `flow_prompt_prefix` dari `character.json` agar **"Mas Raka"** selalu konsisten.
3. Generate VO memakai `Fenrir` dengan `director_cue` dari `style.json` + ekstrak `timestamps.json`.
4. Kompilasi scene lewat `modules/bisnis_bedah_engine/scene_builder.py` -> cek keyframe (`keyframes.mjs`) -> render final (`render_final.mjs`).

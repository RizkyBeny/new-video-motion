# TEMPLATE #2 — ISLAMI EXPLAINER 1 (`islami-explainer-1`, 9:16)

> **Posisi Katalog:** Template #2 (pendamping Template #1 [`cuan-chaos-v1`](../cuan-chaos-v1/prompt.md)).  
> **Inspirasi & Referensi:** `DeeHng_NupD` (2D Editorial Paper Diagram & Semantic Circle Icons) + Feed Cover Viral 1M+ Views (Visual Equation `≠`) + `bangtutorial/bang-motion` (VO-Synced Kinetic Choreography & Breathing Camera Rig).  
> **Cocok Untuk:** Konten Tadabbur Al-Qur'an, Refleksi Hati (*Qana'ah*, *Sabar*, *Doa*), Hukum Kebaikan, dan Edukasi Islami Syar'i-Safe (tanpa wajah manusia).

---

## BAGIAN 1: COPY-PASTE MASTER PROMPT (Siap Pakai Di Mana Saja)

Salin blok di bawah ini dan isi `[TOPIK]`, `[DALIL_ARAB]`, `[SUMBER_AYAT]`, dan `[AUDIENS]`:

```text
Buatkan video vertikal 9:16 (1080x1920, 30fps, durasi 40–50 detik) menggunakan Template #2: "Islami Explainer 1" tentang:
- Topik: [TOPIK]
- Dalil Utama: [DALIL_ARAB] ([SUMBER_AYAT])
- Audiens: [AUDIENS, mis. Muslim Gen-Z & Milenial]
- Bahasa: Indonesia

ATURAN VISUAL & LAYOUT (WAJIB):
1. KANVAS KERTAS & FRAMING:
   - Ukuran: 1080x1920px, background warm parchment #EAE5D4 dengan grid tipis 180px, 1 lingkaran drafting tengah (740px), L-bracket crop marks di sudut zona aktif, grain halus (opacity 0.045), dan vignette atas/bawah hangat.
   - TANPA top micro-header (mulai langsung dari hero headline agar bersih).

2. SISTEM WARNA SEMANTIK (4 AKSEN):
   - Surface Kartu & Subtitle Bar: #F6F3EA (sharp corner 3px + soft shadow).
   - Tinta Aktif: #1E1E1E | Tinta Upcoming: #9A968A.
   - Amber (#EBB523): Cover headline tape, langkah awal/waktu.
   - Emerald (#1E945A): Kebaikan, dzikir, janji Allah, checkmark [✓], hasil tenang.
   - Coral Red (#D9462F): Peringatan, red strikethrough [x], kesia-siaan dunia.
   - Royal Blue (#1D6EC7): Ikhtiar / relasi sesama.

3. COVER SOUND-OFF VIRAL (0.0s–4.4s, THUMBNAIL-READY):
   - Frame t=0.0s langsung menampilkan elemen lengkap (tidak blank):
     * Eyebrow Condensed (56px) + Tilted Amber Tape Headline (-1.5deg, Oswald 102px)
     * Sub-hook Playfair Italic (38px) + garis aksen kuning
     * Visual Equation (245px Coral Circle ≠ 245px Emerald Circle) + tag sumber di bawahnya.
   - Kinetic Cover Synced VO:
     * 0.04s: Headline tape slam-settle (-3.5deg -> -1.5deg) + underline draw (scaleX 0->1).
     * ~1.0s: Lingkaran kiri membesar ke sorotan (1.14x).
     * ~2.0s: Simbol ≠ berputar & pop (1.24x).
     * ~2.5s: Lingkaran kanan mengambil sorotan (1.15x) sambil lingkaran kiri meredup + tag sumber muncul.

4. IKON HALFTONE VIA FLOW MCP (0 KREDIT, SYAR'I-SAFE):
   - Prompt per ikon: "Minimalist black-and-white halftone dot-shaded editorial icon illustration of <OBJECT>, bold dark charcoal ink (#1E1E1E) with vintage newspaper halftone stipple shading, centered single object isolated on a solid pure white background, clean crisp edges, NO text, NO human faces, NO border, NO circle frame."
   - Post-process: key out white background + kontur putih #F6F3EA 8px, lalu pasang di dalam lingkaran berwarna semantik.

5. KOMPONEN BEAT (8 BEAT, KEPADATAN SEIMBANG):
   - Gunakan kombinasi: Comparison Rows (red strikethrough scaleX 0->1), Quote Card (footer SUMBER), Arabic Card (Amiri RTL + strokeDashoffset Green/Red Curved Feedback Loops), Left-Text/Right-Circle 3 Stacked Rows, Stat Counter Box ("0" kebaikan hilang + tape + ikon), dan Closing Contrast ("KARENA JANJI ALLAH").
   - Hindari layar sepi: setiap beat memiliki 3–4 elemen yang muncul bertahap tepat pada detik kata kunci voiceover.

6. KINETIC MOTION (ANTI-PPT / BANG-MOTION):
   - Bungkus semua beat di dalam #camera-rig yang terus bernapas (drift & shot-size zoom 1.01–1.09 per beat).
   - Exit cepat asimetris (power2.in 0.28s) beririsan dengan entrance tegas (power4.out / back.out 0.45s).
   - Subtitle bar #F6F3EA di lower-third menampilkan 3 kata per cue (#1E1E1E aktif / aksen emerald/coral vs #9A968A upcoming), sinkron Whisper timestamps.
```

---

## BAGIAN 2: REFERENSI IMPLEMENTASI DI REPOSITORY
- **Engine:** `modules/editorial_diagram_engine/scene_builder.py` (`EditorialDiagramProject`, `compile_editorial_diagram_scene`)
- **Contoh Proyek Lengkap:** `scenes/tadabbur-qanaah-diagram-v1/` (`output/tadabbur-qanaah-diagram-v1/final_1080x1920.mp4`, `45.90s`)
- **Unit Test:** `tests/test_editorial_diagram_engine.py` (`uv run pytest -v`)
- **Approval Gates:** Wajib pause di setiap fase sesuai `AGENTS.md` (Phase 1 Hook → Phase 2 Storyboard/VO → Phase 3 Assets → Phase 4 Keyframe Sample → Phase 5 Final MP4).

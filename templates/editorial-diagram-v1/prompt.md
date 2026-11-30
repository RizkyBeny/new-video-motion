# UNIVERSAL MASTER PROMPT PACK: EDITORIAL PAPER DIAGRAM (`editorial-diagram-v1`, 9:16)

> **Referensi Visual:** Modeled 1:1 on modular 2D editorial paper-card motion graphics (ala `@aguscputra` / `DeeHng_NupD`). **100% Pure SVG + HTML/GSAP** — tidak memerlukan gambar AI eksternal, cepat dirender, dan sangat cocok untuk konten **Tadabbur Islami, Psikologi, Self-Reminder, dan Edukasi Reflektif**.

---

## BAGIAN 1: COPY-PASTE MASTER PROMPT

```text
Buatkan video vertikal 9:16 (1080x1920, 30fps, durasi 40–50 detik) bergaya "2D Editorial Paper Diagram & Semantic Circle Icons" tentang:
- Topik: [TOPIK]
- Sumber/Dalil/Referensi: [QS. / HADIS / KONSEP UTAMA]
- Bahasa: [BAHASA, mis. Indonesia]

SPESIFIKASI WAJIB:
1. KANVAS & TEKSTUR KERTAS:
   - Ukuran viewport: 1080x1920px.
   - Background: warm off-white paper (#ECE8DA / #E8E3D3) dengan garis drafting grid halus, 1 lingkaran drafting tipis di tengah kanvas, L-shaped corner crop-marks di 4 sudut, dan vignette tepi atas/bawah lembut.
   - TANPA top micro-header (langsung mulai dari hero tape headline agar minimalis).

2. SISTEM WARNA SEMANTIK (4 AKSEN):
   - Surface Kartu & Subtitle Pill: #F5F2EA (brighter off-white paper + soft drop shadow).
   - Tinta Aktif: #1E1E1E | Tinta Upcoming/Muted: #9A968A.
   - Amber (#EBB523): Tilted tape headline pembuka, elemen waktu/proses.
   - Emerald (#1E945A): Kebaikan, janji Allah, ketenangan, checkmark [✓], hasil positif.
   - Coral Red (#D9462F): Peringatan, coretan salah (red strikethrough [x]), sifat negatif.
   - Royal Blue (#1D6EC7): Relasi manusia / komunitas / sesama.

3. TIPOGRAFI:
   - Condensed Bold Sans-Serif All-Caps (Oswald / Anton): Tape banners & punchwords.
   - Editorial Serif Regular & Italic (Playfair Display): Kalimat refleksi & kutipan.
   - Clean Geometric Sans-Serif (Inter): Micro-labels & lower-third subtitles.
   - Arabic Calligraphy (Amiri): Ayat Al-Qur'an / doa dengan harakat lengkap.

4. GRAMMAR VISUAL & 10-BEAT STRUCTURE:
   - Beat 1 (Cover 0–3s Sound-Off Friendly): Tilted Amber Tape Headline (-2deg) + white arrow tag ("TERTULIS DI AL-QUR'AN ->") + immediate subtitle pill.
   - Beat 2..10 (2–4s per beat, brisk pacing):
     * Comparison Cards dengan corner brackets + animasi Red Strikethrough (#D9462F).
     * Arabic Verse Card + Green vs Red curved feedback loops.
     * Halftone-styled monochrome SVG icons di dalam lingkaran berwarna semantik.
     * 3 Stacked Possibility Rows (Amber / Blue / Emerald).
     * Tilted Warning Tape Banners (Coral Red) + Encouraging Serif Italic + Closing Contrast ("KARENA JANJI ALLAH").

5. SUBTITLE PILL BAWAH:
   - Floating off-white paper pill (#F5F2EA) di lower-third (bottom: 110px) dengan soft drop shadow.
   - Kata yang sudah/sedang diucapkan berwarna #1E1E1E (atau aksen hijau/merah semantik), kata yang belum diucapkan berwarna #9A968A.
```

---

## BAGIAN 2: TOKEN & TIMING MOTION
- **Entrances:** `scale: 0.86 -> 1.0`, `y: 24 -> 0`, `duration: 0.36s`, `ease: "back.out(1.6)"`.
- **Strikethrough & Curved Loops:** `strokeDashoffset` reveal `0.45s`, `ease: "power2.out"`.
- **State Morphing:** Lingkaran semantik pusat berganti warna & ikon mulus antar beat tanpa hard cut kamera.

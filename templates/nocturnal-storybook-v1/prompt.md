# TEMPLATE #4 — NOCTURNAL STORYBOOK 2D (`nocturnal-storybook-v1`, 9:16)

> **Posisi Katalog:** Template #4 (pendamping [`cuan-chaos-v1`](../cuan-chaos-v1/prompt.md), [`islami-explainer-1`](../islami-explainer-1/prompt.md), dan [`monochrome-vox-v1`](../monochrome-vox-v1/prompt.md)).  
> **Referensi Visual:** *1:1 Reverse-Design* dari Instagram Reel `DfQRv-TNyro` (`@path.too.allah`, 37K likes) + Enhancement VO Storyteller & Subtle Camera Breath.  
> **Cocok Untuk:** Konten doa & dzikir, daftar amalan mustajab (`1 OF N`..`N OF N`), kisah nabi/hikmah malam, dan refleksi spiritual bernuansa tenang, hangat, serta *cozy storybook*.

---

## BAGIAN 1: COPY-PASTE MASTER PROMPT (Siap Pakai Untuk Codex / Agent Mana Pun)

Salin blok di bawah ini dan isi `[TOPIK]`, `[JUMLAH_POIN]`, dan `[BAHASA]`:

```text
Buatkan video vertikal 9:16 (1080x1920, 30fps, durasi 40–50 detik) menggunakan Template #4: "nocturnal-storybook-v1" tentang:
- Topik: [TOPIK, mis. 6 Doa yang Tidak Pernah Ditolak Allah]
- Jumlah Poin: [JUMLAH_POIN, mis. 6]
- Bahasa: [BAHASA, mis. Indonesia]

SPESIFIKASI VISUAL & MOTION WAJIB (1:1 REVERSE DESIGN DfQRv-TNyro):
1. MODE GELAP & RADIAL SPOTLIGHT:
   - Outer canvas: near-black #050507.
   - Di belakang setiap ilustrasi tengah, berikan radial spotlight glow lembut yang berganti temperatur tiap beat (navy #0E2844 untuk laut/jendela, storm slate #4A535E untuk hujan, sepia-umber #7D613D untuk gurun/kamar, indigo #2E2C3B untuk masjid).

2. PALET WARNA:
   - Teks utama & outline sketsa tipis (1.5px): #EDEDEB (off-white hangat).
   - Sitasi hadis & watermark opsional: #858A91 (muted slate gray).
   - Aksen judul & kata kunci: #D96B52 (coral terracotta).
   - Cahaya ilahi (motif berulang): #F4D77B / #FFE89E (golden-amber orb & light beam).
   - Warna isi ilustrasi: biru laut (#0E2844), sajadah merah marun-emas (#7A3530 / #C29D63), tanah liat (#A66E4E), pasir gurun (#9C7C53).

3. TIPOGRAFI & ZONA LAYOUT:
   - Headline & Quote: rounded hand-lettered sans-serif (Patrick Hand).
   - Counter ("1 OF 6" .. "6 OF 6") & Sitasi Hadis ("HR. Tirmidzi 3505 · Sahih"): Inter uppercase/lowercase bersih.
   - Arab & Transliterasi: Amiri Bold RTL + transliterasi Latin italic di bawahnya.
   - Posisi zona:
     * Header (y ~ 18–26%): Counter di atas judul #D96B52.
     * Center (y ~ 32–66%): Ilustrasi SVG animasi 2D bersih tanpa tertabrak teks.
     * Lower-Third (y ~ 68–82%): 1–2 baris kutipan #EDEDEB + sitasi kecil #858A91 (Opening & Closing membalik posisi ini: teks di atas jendela lengkung).
   - TANPA karaoke pill-box di bawah; gunakan fade-in tenang per frasa yang sinkron dengan VO.

4. MOTIF SIMBOLIK & ANIMASI WAJIB:
   - Di setiap beat:
     a) Ambient 2D SVG motion: ombak beriak, paus mengapung, tetes hujan jatuh, lentera berayun, pasir jam pasir menetes, bintang berkelip.
     b) Golden Orb Ascent: bola cahaya emas (#F4D77B) naik perlahan dari objek menuju bulan sabit (doa naik).
     c) Golden Light Beam Descent: 1–1.5 detik kemudian, berkas cahaya emas diagonal turun dari bulan sabit menyinari subjek (ijabah turun).
   - Seamless Loop: Opening & Closing menggunakan stage yang sama (jendela lengkung batu + langit berbintang + sajadah marun-emas).
   - Enhancement: VO Storyteller hangat (Charon), subtle #camera-rig breath (scale 1.00 -> 1.03), dan partikel debu emas lembut.
```

---

## BAGIAN 2: REFERENSI IMPLEMENTASI DI REPOSITORY
- **Engine:** `modules/nocturnal_storybook_engine/scene_builder.py` (`NocturnalStorybookProject`, `compile_nocturnal_storybook_scene`)
- **14 Built-in Animated SVG Vignettes:**
  - *Original Reference Set:* `window_rug`, `whale_ocean`, `rain_pot`, `desert_lantern`, `father_house`, `friday_hourglass`, `night_bed`
  - *Original Non-Duplicate Set (Recommended):* `mosque_lantern` (kubah & lentera gantung), `deep_pearl` (mutiara cahaya di palung laut), `broken_chain` (rantai terputus cahaya emas), `star_compass` (kompas bintang malam), `golden_tree` (pohon rindang berakar emas), `minaret_clock` (menara & jam mustajab), `night_terrace` (sajadah & cangkir hangat di teras malam)
- **Unit Test:** `tests/test_nocturnal_storybook_engine.py` (`uv run pytest -v`)
- **Approval Gates:** Wajib pause di setiap fase sesuai `AGENTS.md` sebelum menjalankan `render_final.mjs`.

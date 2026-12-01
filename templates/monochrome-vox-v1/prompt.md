# TEMPLATE #3 — MONOCHROME VOX KINETIC (`monochrome-vox-v1`, 9:16)

> **Posisi Katalog:** Template #3 (pendamping [`cuan-chaos-v1`](../cuan-chaos-v1/prompt.md) dan [`islami-explainer-1`](../islami-explainer-1/prompt.md)).  
> **Referensi Visual:** *1:1 Reverse-Design* dari Instagram Reel `Df1qwqAh58V` (`@pamitnyangantor`) + `bangtutorial/bang-motion` (VO-Synced Kinetic Choreography & Breathing Camera Rig).  
> **Cocok Untuk:** Video analisis kritis, bantahan argumen/miskonsepsi (*rebuttal*), bedah logika fiqih/hadis, filsafat, sejarah sains, dan komentar Vox-style.

---

## BAGIAN 1: COPY-PASTE MASTER PROMPT UNTUK CODEX (Siap Pakai)

Salin seluruh blok di bawah ini dan kirimkan ke **Codex** (isi `[TOPIK]` jika ingin topik baru, atau gunakan sample brief siap-eksekusi di Bagian 3):

```text
Buatkan video motion graphic vertikal 9:16 (1080x1920, 30fps, durasi 40–55 detik) menggunakan Template #3: "monochrome-vox-v1" di workspace ini.

TOPIK: [TOPIK]
WAJIB PATUHI ATURAN REPO:
- Baca dan ikuti AGENTS.md (Mandatory Approval Gates: STOP & minta approval user di Phase 1 Hook, Phase 2 Storyboard & VO, Phase 3 Assets, Phase 4 Keyframe Sheet sebelum render_final.mjs, Phase 5 MP4).
- Gunakan pipeline existing: modules/voiceover/tts_client.py (Gemini Charon) + align_whisper.py + Flow MCP (max_credits: 0) + modules/renderer/render_final.mjs.

SPESIFIKASI VISUAL & MOTION WAJIB (1:1 REVERSE DESIGN Df1qwqAh58V):
1. KANVAS & PENCAHAYAAN:
   - Viewport: 1080x1920px.
   - Background: cool off-white #F6F6F6 di tengah dengan square graph-paper grid halus (ukuran sel 72px, garis rgba(0,0,0,0.045)) dan radial edge vignette yang menggelap halus ke #BDBDBD di sudut-sudut frame.
   - TANPA watermark kanan-atas dan TANPA bar subtitle di bawah.

2. PALET 2 WARNA + 1 AKSEN TUNGGAL:
   - Tinta utama aktif: #111111.
   - Tinta redup / checklist selesai / lead-in sekunder: #888888.
   - Aksen tunggal: Crimson Red #D93B34 (HANYA untuk kotak highlight persegi panjang di belakang kata kunci, panah penunjuk, checkmark [✓], dan pushpin).

3. TIPOGRAFI KONTEKSTUAL (VO = KINETIC TYPOGRAPHY DI KANVAS):
   - JANGAN gunakan #subtitle-pill di bawah layar. Seluruh kalimat VO ditata langsung di kanvas di sekitar objek visual (atas-tengah, kiri/kanan objek, atau di bawah kartu).
   - Font utama: Plus Jakarta Sans / Inter — lead-in Regular/Medium (36–44px) dipasangkan dengan kata display ExtraBold (72–96px, letter-spacing: -0.03em, line-height: 1.05).
   - Font kutipan/framing: Playfair Display Italic (38–46px).
   - Font dalil Arab: Amiri Bold RTL (56–64px) di dalam kartu kertas miring (#FBFBFB, sudut 4px, soft shadow).
   - Highlight kata puncak: teks putih #FFFFFF di atas kotak persegi panjang #D93B34 (padding 4px 16px, animasi scaleX 0->1 dari kiri).

4. ASET CUTOUT MONOCHROME B&W (TANPA BORDER STIKER PUTIH):
   - Generate 6–8 aset via Flow MCP (max_credits: 0) dengan rumus prompt:
     "Editorial monochrome black-and-white photograph cutout of <SUBJECT>, high-contrast studio lighting, isolated centered on a solid pure white background, crisp silhouette edges, NO text, NO watermark, NO border."
   - Post-process: hapus background putih (edge flood-fill transparan) dengan border_px=0 (TANPA kontur putih ala stiker).
   - Styling CSS: filter: grayscale(100%) contrast(1.12) drop-shadow(0 18px 28px rgba(0,0,0,0.22));

5. KINETIC MOTION & CONTINUOUS CANVAS (ANTI-PPT / BANG-MOTION):
   - Bungkus semua beat di dalam #camera-rig yang terus bernapas (drift halus + variasi shot-size zoom 1.00–1.08 antar beat).
   - Blur-in Word Reveal: setiap kata/frasa muncul tepat pada timestamp Whisper (filter: blur(8px) -> blur(0px), opacity: 0 -> 1, duration: 0.28s).
   - Object Persistence: pertahankan objek lintas beat bila relevan (mis. objek mengecil di pojok lalu membesar ke tengah pada beat berikutnya; tangga kayu naik anak-tangga per premis lalu geser ke kiri saat kaca pembesar masuk).
   - Rack-Focus Blur: saat membandingkan dua objek, objek fokus tajam (blur(0)) sementara objek pembanding sedikit blur (blur(4px), opacity 0.65).
   - Cover (Beat 1, t=0.0s): Frame 0 harus langsung terbaca tanpa audio (judul 3-4 baris dengan 1 frasa di dalam kotak merah #D93B34 + 2-3 B&W cutouts + kaligrafi Arab bila relevan).
```

---

## BAGIAN 2: SPESIFIKASI TEKNIS UNTUK CODEX (`modules/monochrome_vox_engine/`)

Jika Codex diminta membangun engine Python baru di `modules/monochrome_vox_engine/scene_builder.py`, gunakan kontrak struktur berikut agar konsisten dengan `modules/editorial_diagram_engine/`:

### A. CSS & Layout Tokens Exact
```css
#stage {
  width: 1080px; height: 1920px; position: relative; overflow: hidden;
  background-color: #F6F6F6;
  background-image:
    linear-gradient(to right, rgba(0, 0, 0, 0.045) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(0, 0, 0, 0.045) 1px, transparent 1px);
  background-size: 72px 72px;
}
#stage::after {
  content: ''; position: absolute; inset: 0; pointer-events: none; z-index: 40;
  background: radial-gradient(circle at 50% 45%, transparent 52%, rgba(0, 0, 0, 0.24) 100%);
}
.vox-cutout {
  filter: grayscale(100%) contrast(1.12) drop-shadow(0 18px 28px rgba(0, 0, 0, 0.22));
}
.vox-highlight {
  display: inline-block; background: #D93B34; color: #FFFFFF;
  padding: 2px 16px 6px 16px; font-weight: 800; letter-spacing: -0.03em;
}
```

### B. Mekanisme Blur-In Word Sync (`GSAP`)
Setiap kalimat VO dipecah menjadi `<span class="kw" data-t="START_SEC">` berdasarkan `timestamps.json`:
```js
document.querySelectorAll(".kw").forEach((el) => {
  const t = Number(el.dataset.t || 0);
  tl.fromTo(el,
    { opacity: 0, filter: "blur(8px)", y: 12 },
    { opacity: 1, filter: "blur(0px)", y: 0, duration: 0.26, ease: "power3.out" },
    t
  );
});
```

### C. Checklist QA Sebelum Render (`Phase 4`)
- [ ] **No Bottom Subtitle Pill:** Pastikan tidak ada elemen `#subtitle-pill` di DOM; seluruh VO tampil kontekstual di kanvas.
- [ ] **No White Sticker Border:** Cutout B&W memakai `border_px=0` + `grayscale(100%)`.
- [ ] **Single Accent Discipline:** Hanya `#D93B34` yang muncul sebagai aksen warna di atas monokrom `#F6F6F6` / `#111111`.
- [ ] **Sound-Off Cover (`t=0.0s`):** Judul + red highlight box + cutout utama langsung terlihat penuh di frame 0.

---

## BAGIAN 3: SAMPLE BRIEF SIAP-EKSEKUSI UNTUK CODEX

Gunakan brief di bawah ini untuk langsung memproduksi video contoh Template #3:

- **Judul Proyek:** `bedah-logika-kaya-surga-vox-v1`
- **Hook & Cover (`0.0–4.2s`):**
  - Headline: `Benarkah orang kaya` / **`[lebih susah]`** *(kotak `#D93B34`)* / `masuk surga?`
  - Cutouts: Timbangan & koin dinar B&W (kiri) + Gerbang klasik (kanan) + Buku terbuka dengan kaligrafi Arab `"الغني الشاكر"`.
- **VO Script (~102 kata, ~45s):**
  1. *(0.0–4.2s)* "Benarkah orang kaya lebih susah masuk surga?"
  2. *(4.2–10.5s)* "Banyak yang mengutip hadis bahwa orang miskin masuk surga lima ratus tahun lebih dulu."
  3. *(10.5–17.0s)* "Kesimpulannya sah, tapi yang sering lupa dibaca adalah konteksnya."
  4. *(17.0–24.5s)* "Dalam Islam, yang dihisab bukan sekadar jumlah hartanya, melainkan dari mana didapat dan ke mana dipakainya."
  5. *(24.5–32.0s)* "Rasulullah bersabda: sebaik-baik harta yang baik adalah di tangan orang yang saleh." *(Kartu Arab: `نِعْمَ الْمَالُ الصَّالِحُ لِلْمَرْءِ الصَّالِحِ` — HR. Ahmad)*
  6. *(32.0–39.0s)* "Lihat Abdurrahman bin Auf dan Utsman bin Affan: hartanya melimpah, tapi menjadi jalan surga."
  7. *(39.0–45.0s)* "Jadi, bukan kayanya yang salah, tapi ke mana hartanya dibawa."
- **6 Aset B&W Cutout (Flow MCP, `0` kredit):**
  1. Antique brass balance scale with coins
  2. Ornate classical stone archway gate
  3. Open classical Arabic manuscript book
  4. Vintage brass hourglass
  5. Tall wooden ladder
  6. Traditional woven merchant sack with gold coins

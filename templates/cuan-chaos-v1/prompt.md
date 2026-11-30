# UNIVERSAL MASTER PROMPT PACK: EDITORIAL PAPER MOTION (`cuan-chaos-v1`, 9:16)

> **Portabilitas:** Dokumen ini berisi **Copy-Paste Master Prompt** + **Spesifikasi Teknis Lengkap** untuk membuat video vertikal `1080×1920` bergaya *Editorial Pen-and-Ink Collage on Analog Paper* di coding agent mana pun (Antigravity, Cursor, Claude Code, Codex) maupun sebagai *creative brief* untuk motion designer (After Effects / CapCut / AI Video).

---

## BAGIAN 1: COPY-PASTE MASTER PROMPT (Untuk Dipakai Di Mana Saja)

Salin blok prompt di bawah ini, lalu isi `[TOPIK]`, `[AUDIENS]`, dan `[BAHASA]`:

```text
Buatkan video vertikal 9:16 (1080x1920, 30fps, durasi 50–60 detik) bergaya "Editorial Pen-and-Ink Collage on Analog Paper" tentang:
- Topik: [TOPIK]
- Target Audiens: [AUDIENS]
- Bahasa: [BAHASA, mis. Indonesia]

SPESIFIKASI WAJIB (JANGAN DISIMPANGI):
1. FORMAT & CONTINUOUS WORLD CANVAS:
   - Jangan pakai hard-cut antar scene. Gunakan 1 kanvas dunia kontinu berukuran 9600x2400px (8 zona bersebelahan @ 1200px lebar: Zone 0 = COVER/FIG. 00 selama 0.0–2.2s, lalu Zone 1..7 = FIG. 01..07).
   - Kamera virtual (GSAP pan + zoom, scale 1.03–1.08) bergerak mulus melintasi kanvas mengikuti narasi.

2. PALET 3 WARNA KETAT & TEKSTUR KERTAS:
   - Background kanvas: #F4ECE0 (warm cream paper) dengan grid halus (22px dot + 540px grid) dan corner vignette radial rgba(42,32,20,0.22). ZERO noisy digital grain.
   - Tinta utama: #1A1A1A (charcoal ink).
   - Aksen tunggal: #C85A28 (burnt terracotta).
   - Kontur stiker die-cut: #F8F4EB (border putih krem 12px mengelilingi siluet).
   - Subtitle pill bawah: #1E1E1E (opacity 0.94) dengan teks #FFFFFF dan kata aktif #E6B83A (mustard gold).

3. TIPOGRAFI & CHROME EDITORIAL:
   - Top-Left HUD Card (#hud-card, 560px lebar, top:44px left:44px): kartu kertas lipat sudut kanan bawah (folded dog-ear), badge FIG. 00..07 (#C85A28), dan teks narasi Playfair Display (35px) efek mesin ketik.
   - Terra Pill (.terra-pill): label kategori uppercase Inter ExtraBold 26px (#C85A28 bg, #F8F4EB text, hard drop shadow).
   - Ransom-Note Tiles (.ransom-char): huruf/angka terpisah gaya potongan koran (Anton 76px, bergantian #1A1A1A, #F8F4EB, #C85A28, rotasi ringan -4.5deg s.d +1.5deg).
   - Margin Note (.margin-note): catatan tulisan tangan Caveat 46px (#4A4238) di kanan atas (x: zone+625, y: 260).
   - Compass Rose SVG halus di kanan bawah setiap zona (opacity 0.45).

4. ATURAN KEPADATAN LAYOUT (ANTI-SEPI & ZERO OVERLAP):
   - Zona COVER (t=0.0s thumbnail-ready, elemen utama langsung opacity:1 di frame 0):
     * Ransom headline 2 baris di y:315 & y:435 + Hero clipping 670px (x:85, y:600) + Secondary clipping 480–520px (x:500, y:420) + Accent clipping 420px (x:585, y:1040) + Terra Pill di y:1345.
   - Zona 2-Clipping Diagonal (FIG. dengan 2 ilustrasi):
     * Clipping 1: width 550px di (zone+25, y:305)
     * Clipping 2: width 600px di (zone+455, y:770)
     * Terra Pill di (zone+45, y:1100) & Ransom Group di (zone+45, y:1350).
   - Zona 1-Clipping Hero (FIG. fokus tunggal):
     * Hero Clipping: width 820px di (zone+130, y:365)
     * Panah vertikal ke bawah -> Terra Pill di (zone+55, y:1360) & Ransom Group di (zone+55, y:1455).
   - Area aman wajib: HUD Card (y < 295) dan Subtitle Pill (y > 1720) TIDAK BOLEH tertabrak elemen lain.

5. PANAH PUTUS-PUTUS SVG (TRUE TRIM-PATH):
   - Gunakan <mask id="trim-..." maskUnits="userSpaceOnUse" x="0" y="0" width="9600" height="2400"> berisi <path stroke="#FFFFFF" stroke-width="28"> yang dianimasikan strokeDashoffset-nya untuk mengungkap <path stroke-dasharray="14 10" stroke-width="6"> di z-index:22. Jangan pernah menganimasikan strokeDashoffset langsung pada garis putus-putus agar dash tidak berubah jadi garis solid.

6. PROMPT GENERATOR ASET ILUSTRASI (8 CLIPPINGS UNIK):
   - "Archival pen-and-ink stipple and cross-hatching editorial illustration of <SUBJECT>, bold black ink linework (#1A1A1A) with selective burnt terracotta orange accent (#C85A28), isolated centered subject on a solid pure white background, flat editorial print lighting, ZERO noisy digital grain, NO text, NO border, NO frame."
   - Post-process setiap gambar: hapus background putih (edge flood-fill) + beri kontur stiker die-cut #F8F4EB selebar 12px.

7. HOOK & RETENTION ENGINE:
   - Hook 0–3 detik wajib <= 12 kata, memicu Knowledge Gap tanpa membocorkan payoff akhir, dan langsung relevan ke audiens.
   - Sinkronkan subtitle 3 kata per pill dengan timestamp audio per kata (Whisper/alignment).
```

---

## BAGIAN 2: SPESIFIKASI TEKNIS & KOORDINAT SISTEM

### A. Peta Lapisan Z-Index (`1080×1920` Viewport)
| Layer | Selector | Z-Index | Peran |
| :--- | :--- | :---: | :--- |
| Vignette Overlay | `#viewport::after` | `40` | Radial shadow tepi kertas analog |
| Subtitle Pill | `#subtitle-pill` | `35` | 3-kata sinkron audio, kata aktif `#E6B83A` |
| HUD Folded Card | `#hud-card` | `30` | `FIG. 00–07` + Playfair typewriter |
| Vector Arrows | `svg.world-vectors` | `22` | Panah putus-putus SVG Trim-Path |
| Terra Pill | `.terra-pill` | `19` | Badge kategori terakota |
| Ransom Tiles | `.ransom-group` | `18` | Kata kunci potongan koran |
| Margin Note | `.margin-note` | `14` | Catatan tangan `Caveat` |
| Clippings | `.clipping` | `12` | Stiker die-cut `12px` `#F8F4EB` + shadow |
| Compass Rose | `.compass-rose` | `8` | Ornamen kompas halus kanan bawah |

### B. Formula Waktu Animasi per Zona
- **Camera Transition:** Mulai `0.55s` sebelum `act.start`, durasi `1.15s` (`power2.inOut`), lalu *continuous drift* hingga `act.end` (`sine.inOut`).
- **Pop-in Clipping 1:** `act.start + 0.25s` (`back.out(1.6)` + organic paper float `y += 7px` yoyo).
- **SVG Trim-Path Arrow:** `act.start + 0.85s` (`duration: 0.72s`, `power2.out`).
- **Pop-in Clipping 2:** `act.start + 1.15s` (setelah panah mulai mengarah).
- **Terra Pill & Ransom Tiles:** `act.start + 1.00s` & `act.start + 1.60s` (`back.out(1.8)`).

### C. Checklist QA Sebelum Render Final MP4
- [ ] **Cover Frame `t=0.0s`:** Judul ransom, hero clipping, dan pill sudah tampil penuh (`opacity: 1`) agar thumbnail Reels/TikTok langsung terbaca.
- [ ] **Zero Overlap:** Tidak ada stiker/panah yang menabrak `#hud-card` (`y < 295`), `#subtitle-pill` (`y > 1720`), atau teks `.terra-pill` / `.ransom-group`.
- [ ] **Dash Integrity:** Panah putus-putus tetap `14 10` saat terungkap oleh `<mask maskUnits="userSpaceOnUse">`.
- [ ] **Audio-Visual Sync:** Pergantian `FIG` tepat pada awal kalimat di `timestamps.json`.

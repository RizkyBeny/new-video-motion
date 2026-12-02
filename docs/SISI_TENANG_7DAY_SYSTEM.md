# Sistem Konten 7 Hari — Sisi Tenang (`@sisitenang`)

## Arsitektur Dual-Format
| Dimensi | Pagi: `1 Menit Tenang` (Solusi) | Malam: `1 Menit Jeda` (Renungan) |
| :--- | :--- | :--- |
| **Tema Visual** | Light Mode (`#FAF7F2` Warm Morning Parchment) | Dark Mode (`#000000` Nocturnal Storybook) |
| **Durasi Target** | `60 – 80 detik` | `45 – 60 detik` (tempo lebih pelan) |
| **Musik Latar** | `bgm_morning.wav` (Fmaj7 hangat, auto-ducked) | `bgm_slow.wav` (62 BPM dark pad, `-24 dB`) |
| **Pola Hook** | Masalah spesifik yang dirasakan pagi ini | Capeknya hari ini / kelelahan sebelum tidur |
| **Single-Action CTA** | **SAVE** | **KOMEN** |

## Format #3 (Booster Share & Komen): `Side-Scroll Journey` (`11.5 detik` Loop)
- **Engine:** `modules/side_scroll_journey_engine/` (terinspirasi `@hifz.mindset`)
- **Fungsi:** Konten visual pendek (*setup -> momentum -> plot-twist tembok*) untuk memancing *replay*, *share*, dan *komen* tinggi di sela jadwal Pagi/Malam.
- **Contoh Implementasi `@sisitenang`:** *"RASANYA BERJUANG TIAP HARI."* (`USAHA` -> `LELAH` -> `DOA` -> `TENANG` -> `HAMPIR SAMPAI` -> Tembok **`ISTIQOMAH`** + *"Di fase mana kamu lagi capek? Komen di bawah"*).

## Template 3 Pertanyaan (Wajib Sebelum Produksi)
1. **Sakitnya apa?** *(1 kalimat spesifik rasa sakit audiens)*
2. **Obatnya apa?** *(1 doa / 1 ayat / 1 kisah shahih)*
3. **Disuruh ngapain?** *(1 CTA tunggal: SAVE untuk pagi, KOMEN untuk malam)*

## Ritme Produksi Mingguan
- **Minggu Malam:** Pilih 7 topik pagi + 7 topik malam dari [sisi_tenang_7day_calendar.json](file:///Users/beny/Documents/Project-self/new-video-motion/config/sisi_tenang_7day_calendar.json).
- **Senin:** Produksi 3 video pagi sekaligus.
- **Rabu:** Produksi 3 video pagi berikutnya.
- **Sesi Malam:** Produksi 2 video malam sekaligus untuk stok Story / hari berikutnya.

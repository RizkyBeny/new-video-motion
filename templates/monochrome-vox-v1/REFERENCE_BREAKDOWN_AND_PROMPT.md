# Monochrome Vox — breakdown referensi dan master prompt reusable

## Sumber, metode, dan batas keyakinan

- Sumber: video Instagram `Df1qwqAh58V` yang diunggah pengguna; 160,37 detik, 720 × 1280, 30 fps, dengan satu stream audio. Metadata diukur menggunakan ffprobe.
- Analisis visual menggunakan contact sheet setiap 2 detik sepanjang video. Rentang di bawah bersifat perkiraan dan merupakan kelompok beat, bukan deteksi cut presisi. Sampel ini tidak membuktikan easing, durasi animasi, font, kode warna, atau gerak di antara frame secara persis.
- Audio belum didengarkan atau ditranskrip dalam analisis ini. Isi narasi, musik, efek suara, dan sinkronisasi kata dengan suara tidak diverifikasi. Kata-kata pada tabel adalah teks layar yang terlihat, bukan transkrip audio.
- **Teramati** berarti terlihat dalam frame. **Interpretasi** berarti pembacaan fungsi visual. **Usulan** adalah keputusan untuk reproduksi, bukan fakta tentang sumber.

## Breakdown urutan visual

| Waktu ± | Visual dan perubahan teramati | Fungsi / arah reproduksi |
|---|---|---|
| 0–4 s | Judul pertanyaan hitam bertingkat; frasa putih di blok merah. Potongan orang duduk di bawah, buku terbuka dan patung filsuf muncul di sekitar judul. Logo kuning kecil di kanan atas. | Cover cepat terbaca; kombinasikan pertanyaan, satu penekanan merah, dan 2–3 objek yang mewakili pertentangan. |
| 4–14 s | Orang tetap menjadi jangkar; klaim ditulis bertahap, lalu kucing, bulu, buku dan otak muncul bergantian. Kata besar abu-abu dan kaca pembesar menekankan istilah. | Kenalkan klaim lalu simbolkan permasalahan. Kaca pembesar berfungsi sebagai penanda pemeriksaan. |
| 16–20 s | Tangga tinggi di kanan; teks tentang cacat logika dibangun di kiri dengan aksen merah. | Metafora visual utama diperkenalkan sebagai struktur langkah berpikir. |
| 20–30 s | Patung filsuf di atas, dua figur klasik di bawah; panah merah menghubungkan figur. Buku terbuka muncul menjelang peralihan. | Ubah abstraksi menjadi diagram sebab–kesimpulan dengan sedikit elemen. |
| 30–40 s | Tangga kecil menjadi lebih besar; beberapa premis ditambahkan satu per satu di sampingnya. Buku hitam dan penegasan merah muncul kemudian. | Gunakan satu objek yang sama sebagai wadah daftar logika; tunjukkan akumulasi informasi. |
| 40–50 s | Kartu putih berisi Arab dan rujukan; lalu lingkaran berisi kucing. Berikutnya tangga, daftar cek merah, dan kaca pembesar. | Berpindah dari sumber ke penerapan; jaga keterbacaan kartu dan perbedaan hirarki teks. |
| 50–60 s | Nama ulama dalam aksara Arab, objek tanaman/kaktus dan garis horizontal; kemudian kartu kutipan dengan teks kecil dan aksen merah. | Bandingkan kategori memakai objek dan teks singkat, bukan ilustrasi penuh layar. |
| 60–70 s | Hewan laut, domba dan unta sebagai cutout, kata besar abu-abu; kemudian kartu putih dengan potongan figur manusia. | Contoh berganti sambil mempertahankan latar dan bahasa visual yang konsisten. |
| 70–80 s | Tangga dan daftar kembali; tangan penunjuk serta kartu dokumen menandai premis yang dipersoalkan. | Kembalikan metafora sebelumnya agar penonton memahami hubungan antarbagian. |
| 80–90 s | Pushpin merah, kucing dengan label, lalu bulu terpisah. Frasa disusun di atas objek. | Bedakan objek utuh dengan bagian yang dibicarakan. |
| 90–100 s | Orang menggendong kucing, lingkaran putus-putus dan kata sorotan; lalu anjing, angka besar dan keterangan. | Perlihatkan konsekuensi, kemudian beralih ke contoh kedua. |
| 100–110 s | Kepala anjing, label bagian tubuh, dokumen/kartu, baskom dan laras. | Pecah argumen ke pasangan objek dan label. |
| 110–120 s | Anjing, baskom dan laras dibandingkan; teks dengan kata di kotak merah; lalu foto persegi panjang dan keterangan. | Fokuskan satu persamaan/perbedaan dalam satu komposisi; gunakan foto berbingkai bila perlu. |
| 120–130 s | Anjing meredup; kartu kutipan Arab dan sumber, sepatu, otak, dan buku. | Bedakan contoh, sumber, dan interpretasi melalui skala serta kontras. |
| 130–136 s | Layar kutipan gelap merah-hitam dengan teks Arab putih, terjemahan dan atribusi di tengah. | Interupsi visual yang jarang dipakai untuk kutipan penting; bukan latar utama keseluruhan. |
| 136–150 s | Angka besar, dua kartu sumber, kucing dan bulu, lalu tangga dan kaca pembesar kembali. | Gabungkan dua rujukan menjadi diagram yang dapat dibandingkan. |
| 150–160,37 s | Kesimpulan tentang perbedaan premis, kata abu-abu dicoret merah, lalu pertanyaan awal dan figur/buku kembali. | Tutup loop ke cover dan berikan payoff dengan penekanan visual sederhana. |

## Bahasa visual dan motion

- **Teramati:** latar abu-abu terang di tengah dengan tepi gelap; banyak ruang kosong; tipografi sans-serif hitam dengan kombinasi regular dan bold; aksen merah berupa blok, panah, garis, tanda centang dan pin. Watermark sumber kuning berada di kanan atas. Dokumen putih, kutipan Arab, huruf italic, dan satu latar kutipan gelap menjadi variasi. Tidak terlihat pill subtitle bawah yang persisten.
- **Teramati:** fotografi/cutout monokrom dan beberapa foto persegi panjang dipadukan dengan elemen grafis sederhana. Kucing, tangga, kaca pembesar, buku dan figur kembali pada konteks yang berbeda. Beberapa objek atau teks tampak kabur/pudar dalam frame tertentu.
- **Interpretasi:** pengulangan tangga menjelaskan struktur premis; kaca pembesar menandai pemeriksaan; objek yang sama memberi kontinuitas konsep. Perubahan ukuran dan posisi antarsampel mengindikasikan komposisi dinamis, tetapi jalur dan easing tidak terukur dari contact sheet.
- **Usulan implementasi:** gunakan token template `#F6F6F6`, `#BDBDBD`, `#111111`, `#888888`, `#D93B34`, grid 72 px dan font yang disebut dalam template sebagai titik awal desain, bukan sebagai nilai yang telah diukur dari sumber. Gunakan word reveal blur 8 px → 0 dan 0,26–0,28 detik sebagai perkiraan kreatif, bukan pengukuran referensi.
- **Kontinuitas:** objek yang mewakili konsep sama harus mempertahankan identitas dan orientasi; hubungkan perubahan letak ke alasan naratif; jangan tukar panah, label, sumber, atau hubungan sebab-akibat. Pertahankan identitas tokoh atau produk hanya jika asetnya memang disediakan dan pengguna berhak memakainya.

## Master prompt — salin dan isi

```text
Anda adalah creative director, motion designer dan coding agent. Buat rancangan video editorial vertikal yang mengikuti bahasa visual referensi monochrome-vox-v1 dalam proyek ini. Gunakan sumber fakta yang saya berikan dan tandai hal yang belum terverifikasi. Jangan mengarang kutipan, rujukan, data atau klaim.

INPUT
Topik: [TOPIK]
Audiens: [AUDIENS]
Bahasa dan gaya tutur: [BAHASA / TONE]
Pesan utama / payoff: [PESAN]
Fakta dan sumber: [FAKTA, KUTIPAN, TAUTAN ATAU MATERI]
Durasi target: [DURASI; default 40–55 detik, dapat mengikuti kebutuhan]
Identitas visual / aset yang disediakan: [ASET ATAU TIDAK ADA]
Platform / rasio: [default 9:16, 1080×1920]
Nama proyek / slug: [SLUG]

ARAH KREATIF
1. Bangun argumen sebagai rangkaian visual yang saling terkait: pertanyaan pembuka → klaim atau konteks → uraian premis dan bukti → perbandingan → kesimpulan dan callback pembuka. Sesuaikan jumlah beat dengan isi dan durasi; jangan memaksa seluruh tema menjadi tujuh contoh yang identik.
2. Gunakan latar abu-abu/off-white terang di pusat dengan vignette gelap halus, ruang negatif luas dan grafis editorial minimal. Default desain: #F6F6F6, tinta #111111, teks sekunder #888888, aksen #D93B34. Grid 72px halus adalah pilihan template, bukan fakta terukur dari sumber. Jangan menyalin watermark sumber; gunakan identitas yang saya sediakan bila ada.
3. Jadikan teks bagian komposisi: lead-in kecil dan kata kunci besar, hierarki sans-serif medium–extra-bold, beberapa frasa pendek per tampilan. Pakai putih pada blok merah untuk puncak argumen; gunakan merah dengan hemat untuk panah, pin, garis, check dan coretan. Kutipan dapat memakai serif italic dan kartu putih; jika relevan, teks Arab harus benar, RTL, dan bersumber. Tidak ada subtitle pill permanen di bawah.
4. Gunakan foto/cutout hitam-putih berkualitas tinggi, tanpa kontur stiker putih; objek ditempatkan sebagai elemen penjelas, bukan dekorasi acak. Variasikan objek tunggal, perbandingan dua objek, daftar premis, kartu sumber, dan diagram sederhana. Jika diperlukan, sisipkan satu momen kutipan gelap sebagai kontras, bukan aturan wajib pada setiap video.
5. Pilih satu atau dua metafora visual yang sesuai isi dan gunakan kembali sepanjang cerita. Pertahankan identitas, orientasi dan hubungan antarobjek saat dipindah atau diubah ukurannya. Rancang setiap beat sebagai perubahan keadaan: apa yang tetap, apa yang masuk, apa yang keluar, posisi awal/akhir, durasi, easing, titik fokus, dan hubungan terhadap kata yang diucapkan.
6. Gunakan kamera virtual halus, perubahan skala/posisi, reveal bertahap dan fokus selektif bila mendukung penjelasan. Awal usulan: blur 8px → 0, opacity 0 → 1, sekitar 0,26–0,28 detik; sesuaikan dengan voiceover. Hindari slide statis, zoom berlebihan, efek tanpa fungsi, dan teks yang masuk sekaligus untuk seluruh paragraf.
7. Cover harus terbaca pada frame pertama tanpa audio: pertanyaan singkat, satu sorotan merah, objek yang relevan. Tutup dengan kesimpulan dan callback visual jika sesuai. Jagalah safe area platform, keterbacaan ponsel, kontras, serta tidak ada tabrakan teks dan objek.

PROSES WAJIB PROYEK
- Baca AGENTS.md dan gunakan approval gate yang berlaku. Pertama buat opsi hook melalui modules/hook_engine/ beserta formula, target audiens dan skor; berhenti sampai hook dipilih.
- Sesudah hook disetujui, sajikan VO lengkap, jumlah kata, estimasi durasi dan storyboard FIG. 01–07 sebagaimana diminta AGENTS.md, dengan subjek tiap clipping, pill label, ransom tile dan margin note bila sesuai gaya ini; tandai elemen yang tidak digunakan. Berhenti untuk approval storyboard dan naskah.
- Setelah approval, siapkan aset dan VO memakai kapabilitas yang tersedia; berikan prompt per aset, framing, konsistensi, dan negative prompt. Gunakan modules/voiceover/tts_client.py dan align_whisper.py bila tersedia, lalu cek hasil, pacing, dan timestamps. Untuk Flow MCP, max_credits: 0 hanya jika benar-benar didukung dan tersedia; laporkan bila tidak, jangan mengklaim biaya atau keberhasilan yang belum diverifikasi. Berhenti pada gate aset sesuai AGENTS.md.
- Bangun adegan melalui engine yang sesuai atau implementasi baru yang diperlukan; hasil harus menyediakan window.__seek(t) agar renderer deterministik dapat mencari frame. Susun gerak berdasarkan timestamps aktual, bukan asumsi sinkronisasi. Pastikan frame 0 terbaca dan tidak ada subtitle pill bawah.
- Buat dan periksa contact sheet keyframe pada beberapa beat termasuk transisi, frame 0 dan akhir. Periksa keterbacaan, safe area, overlap, relasi panah dan konsistensi aset. Tampilkan ke pengguna dan tunggu approval eksplisit sebelum render_final.mjs.
- Setelah approval, render MP4 sesuai parameter yang disetujui dan laporkan hasil verifikasi yang benar-benar dilakukan.

OUTPUT YANG DIMINTA PADA SETIAP GATE
Hook: opsi + formula + audiens + skor.
Storyboard: narasi, jumlah kata, estimasi durasi, FIG. 01–07, visual dan timing perkiraan, sumber, serta asset prompt dan arah gerak tiap beat.
Assets: status setiap aset, VO dan timestamps; sebutkan substitusi dan kendala.
Preview: contact sheet, hasil QA, dan permintaan approval render.

BATASAN
Jangan klaim kecocokan 1:1 hanya dari prompt. Jangan meniru watermark, menyalin klaim tanpa sumber, mengunci semua topik pada subjek referensi, atau membuat detail sumber yang tidak tersedia. Jika aset tidak siap, sebutkan secara eksplisit. Pertahankan proses approval; jangan menghasilkan VO, gambar atau render lebih awal.
```

## Prompt aset dan negative prompt

**Usulan formula:** `Editorial monochrome photograph of [SUBJEK DAN AKSI], [SUDUT / FRAMING], high contrast, isolated on a plain white background, crisp silhouette, realistic proportions, no text, no logo, no watermark, no decorative border.` Pakai satu prompt spesifik per subjek dan tentukan kecocokan arah cahaya dan sudut. Kartu teks, label, angka, panah, dan kutipan dibuat sebagai elemen HTML/SVG yang dapat diedit, bukan diminta di gambar generatif.

**Hindari:** ilustrasi berwarna acak; border stiker; logo/watermark yang tidak diminta; teks hasil generasi gambar; huruf Arab palsu; anatomi rusak; perubahan identitas antar-beat; panah menyesatkan; teks bertumpuk; paragraf kecil; bottom subtitle pill; zoom dan perpindahan yang tidak punya fungsi.

## Pemetaan ke engine proyek

| Kebutuhan | Kondisi yang diperiksa |
|---|---|
| Style pack | `StyleSpec` dan `wrap_up_template` menyimpan metadata dan skeleton dasar; tidak otomatis menganalisis video atau membangun motion lengkap. `prompt_engine.py` saat ini khusus Vox scrapbook, sehingga tidak otomatis menghasilkan gaya monokrom ini. |
| Hook dan storyboard | Generator/scorer hook dan gate storyboard tersedia. Skema storyboard memuat narasi, visual cue, camera move, SFX dan estimasi durasi; rincian FIG/label perlu dinyatakan dalam rancangan tambahan. |
| Cutout | `make_paper_cutout` memakai `rembg`, bukan edge flood-fill. `border_px=0` masih menempelkan layer berwarna dengan mask sebelum foreground; hasil bebas border/halo harus diuji secara visual, tidak diasumsikan. |
| Voice dan timing | `align_whisper.py` mengeluarkan daftar `words` dengan `word`, `start`, `end`; timestamps perlu dipetakan ke span kontekstual. Kualitas sinkronisasi belum diuji pada proyek baru. |
| Scene dan output | Engine Cuan Chaos dan editorial diagram tersedia, namun bukan engine monochrome khusus. Renderer membuka HTML pada viewport 1080×1920, mencari `window.__seek` atau GSAP global, lalu menggabungkan satu input audio. Mix musik/SFX memerlukan audio yang sudah dicampur atau perubahan pipeline. |
| Approval | Lima gate dalam `AGENTS.md` tetap berlaku untuk produksi, termasuk pemeriksaan dan approval keyframe sebelum render final. |

## Dua uji adaptasi konseptual

- **Sejarah sains:** topik teori penyakit; metafora kaca pembesar dan garis waktu; kartu sumber untuk bukti, objek mikroskop kembali saat kesimpulan. Aksen merah hanya untuk perubahan argumen dan penekanan.
- **Literasi keuangan:** topik bunga majemuk; metafora tangga dan tumpukan koin, angka bertahap dengan asumsi yang dinyatakan; contoh awal kembali di penutup. Jangan mengubahnya menjadi kisah kucing atau perdebatan fiqih.

Kedua uji ini memeriksa portabilitas brief secara konseptual; belum ada video atau render yang dihasilkan.

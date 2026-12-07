"""Build the first 9:16 sample video for `bisnis-bedah-v1`: POV: Lo Punya Kontrakan (Balik Modalnya 21 Tahun)."""

from __future__ import annotations

from pathlib import Path

from modules.bisnis_bedah_engine import (
    BisnisBeatSpec,
    BisnisBedahProject,
    compile_bisnis_bedah_scene,
)


def build() -> None:
    proj = BisnisBedahProject(
        slug="pov-kontrakan-21-tahun",
        title="POV: Lo Punya Kontrakan (Balik Modalnya 21 Tahun)",
        duration_sec=67.80,
        fps=30,
        aspect_ratio="9:16",
        layout_mode="full_storytelling",
        watermark="@konglo.id",
        beats=[
            BisnisBeatSpec(
                beat_num=1,
                start_sec=0.00,
                end_sec=14.00,
                pill_tag="POV: JURAGAN KONTRAKAN",
                headline="Rumah petak 10 pintu, balik modalnya 21 tahun?",
                highlight_word="21 tahun?",
                highlight_tone="red",
                metric_label="OMZET KOTOR",
                metric_value="Rp120 Jt / Thn",
                sub_text="Sewa sejuta sebulan per pintu, masuk terus tanpa lu harus berangkat kerja.",
                image_path="../../assets/projects/pov-kontrakan-21-tahun/scenes/scene_01.png",
                cam_zoom=1.06,
            ),
            BisnisBeatSpec(
                beat_num=2,
                start_sec=14.00,
                end_sec=21.35,
                pill_tag="HITUNG MODAL AWAL",
                headline="Tanah + bangun 10 pintu di pinggiran Bekasi.",
                highlight_word="10 pintu",
                highlight_tone="gold",
                metric_label="MODAL AWAL",
                metric_value="Rp1,8 Miliar",
                sub_text="Beli lahan & bangun rumah sederhana dari nol sampai siap huni.",
                image_path="../../assets/projects/pov-kontrakan-21-tahun/scenes/scene_02.png",
                cam_zoom=1.07,
            ),
            BisnisBeatSpec(
                beat_num=3,
                start_sec=21.35,
                end_sec=30.80,
                pill_tag="KOTOR VS NYATA",
                headline="Nggak semua pintu terisi penuh tiap bulan.",
                highlight_word="terisi penuh",
                highlight_tone="red",
                metric_label="KEBOCORAN",
                metric_value="Kosong & Nunggak",
                sub_text="Faktanya ada kamar kosong, ada penyewa nunggak, belum dipotong biaya wajib.",
                image_path="../../assets/projects/pov-kontrakan-21-tahun/scenes/scene_03.png",
                cam_zoom=1.06,
            ),
            BisnisBeatSpec(
                beat_num=4,
                start_sec=30.80,
                end_sec=42.50,
                pill_tag="BIAYA TERSEMBUNYI",
                headline="PPh 10%, PBB, & servis bocor memotong cuanmu.",
                highlight_word="memotong cuanmu.",
                highlight_tone="red",
                metric_label="CUAN BERSIH",
                metric_value="~Rp85 Jt / Thn",
                sub_text="Kena PPh final 10%, PBB tahunan, atap bocor, cat ulang, sampai pompa air.",
                image_path="../../assets/projects/pov-kontrakan-21-tahun/scenes/scene_04.png",
                cam_zoom=1.07,
            ),
            BisnisBeatSpec(
                beat_num=5,
                start_sec=42.50,
                end_sec=51.40,
                pill_tag="VS DEPOSITO AMAN",
                headline="Taruh Rp1,8 M di deposito tanpa pusing ngurusin.",
                highlight_word="tanpa pusing",
                highlight_tone="gold",
                metric_label="BUNGA DEPOSITO",
                metric_value="Rp72–90 Jt / Thn",
                sub_text="Angkanya mirip bersih kontrakan, tapi nol drama atap bocor atau penyewa.",
                image_path="../../assets/projects/pov-kontrakan-21-tahun/scenes/scene_05.png",
                cam_zoom=1.06,
            ),
            BisnisBeatSpec(
                beat_num=6,
                start_sec=51.40,
                end_sec=60.00,
                pill_tag="KENAPA TETAP DIBANGUN?",
                headline="Sewa itu gaji bulanan, tanah itu tabungan.",
                highlight_word="tabungan.",
                highlight_tone="green",
                metric_label="NILAI ASET",
                metric_value="Tanah Terus Naik",
                sub_text="Nilai tanahnya diam-diam naik terus di jangka panjang.",
                image_path="../../assets/projects/pov-kontrakan-21-tahun/scenes/scene_06.png",
                cam_zoom=1.06,
            ),
            BisnisBeatSpec(
                beat_num=7,
                start_sec=60.00,
                end_sec=67.80,
                pill_tag="PILIHAN LO?",
                headline="Pegang Rp1,8 M hari ini: kontrakan atau deposito?",
                highlight_word="kontrakan atau deposito?",
                highlight_tone="gold",
                metric_label="DISKUSI",
                metric_value="Tulis di Komen!",
                sub_text="Kalau lo pegang duitnya sekarang, tim properti atau tim deposito?",
                image_path="../../assets/projects/pov-kontrakan-21-tahun/scenes/scene_07.png",
                cam_zoom=1.04,
            ),
        ],
    )
    out = compile_bisnis_bedah_scene(proj, Path("scenes/pov-kontrakan-21-tahun"))
    print(f"Compiled {out}")


if __name__ == "__main__":
    build()

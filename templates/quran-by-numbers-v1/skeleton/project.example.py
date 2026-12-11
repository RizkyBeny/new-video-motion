"""Episode skeleton for the `quran-by-numbers-v1` template.

Copy this file to `modules/quran_by_numbers_engine/projects/<slug>.py`, then fill
in the Arabic verses, the Indonesian copy and the real timestamps.

Timing source of truth: `assets/projects/<slug>/timestamps.json` (Whisper word
alignment of `vo.wav`). Never guess a time — the visual beats are cut to words.

    python scripts/new_quran_video.py --slug <slug> --title "<Title>"

Beat map used by the reference episode (39.8s):

    0.00  7.10  vessel      hook + promise
    7.10 11.05  bars        comparison
   11.05 20.55  witnesses   three proofs
   20.55 24.45  tree        loss and replacement
   24.45 28.55  cloud       hidden good
   28.55 35.30  orbs        payoff + CTA
   35.30 39.80  outro       brand seal
"""

from __future__ import annotations

from modules.quran_by_numbers_engine.scene_builder import (
    QuranNumbersBeat,
    QuranNumbersProject,
    WitnessRow,
)

PROJECT = QuranNumbersProject(
    slug="__SLUG__",
    title="__TITLE__",
    brand="QURAN DALAM ANGKA",
    brand_ar="القرآن بالأرقام",
    duration_sec=39.8,
    fps=30,
    beats=[
        # 1 ─ vessel: empty jar on a rock, promise sparkles pour in -------------
        QuranNumbersBeat(
            beat_num=1,
            start_sec=0.0,
            end_sec=7.1,
            scene="vessel",
            section_id="JANJI UNTUKMU",
            section_ar="وعدك",
            verse_ar="",           # Arabic verse, no diacritics removed
            verse_size=62,
            translation="",        # one-line Bahasa Indonesia translation
            source="",             # QS. <Surah> <surah>:<ayah> · سورة <Surah>
            note="",               # optional asbabun nuzul / context line
            highlight="",          # exact phrase inside verse_ar to box
            highlight_at=0.0,      # seconds, from timestamps.json
        ),
        # 2 ─ bars: dashed timeline, gold orb vs blue dot ----------------------
        QuranNumbersBeat(
            beat_num=2,
            start_sec=7.1,
            end_sec=11.05,
            scene="bars",
            section_id="APA YANG MENANTI",
            section_ar="ما هو آت",
            verse_ar="",
            verse_size=56,
            translation="",
            source="",
            highlight="",
            highlight_at=0.0,
        ),
        # 3 ─ witnesses: three dim rows, then problem -> solution mappings ------
        QuranNumbersBeat(
            beat_num=3,
            start_sec=11.05,
            end_sec=20.55,
            scene="witnesses",
            section_id="DIA SUDAH MELAKUKANNYA",
            section_ar="فعلها من قبل",
            verse_ar="",
            verse_size=44,
            translation="",
            source="",
            rows=[
                WitnessRow(
                    badge=1,
                    ar_before="",   # verse fragment shown before the badge lands
                    problem="",     # e.g. "yatim"
                    solution="",    # e.g. "dilindungi"
                    mapping_id="",  # Indonesian mapping line
                    mapping_ar="",
                    mapping_target="",
                    problem_at=0.0,
                    solution_at=0.0,
                    mapping_at=0.0,
                ),
                WitnessRow(
                    badge=2,
                    ar_before="",
                    problem="",
                    solution="",
                    mapping_id="",
                    mapping_ar="",
                    mapping_target="",
                    problem_at=0.0,
                    solution_at=0.0,
                    mapping_at=0.0,
                ),
                WitnessRow(
                    badge=3,
                    ar_before="",
                    problem="",
                    solution="",
                    mapping_id="",
                    mapping_ar="",
                    mapping_target="",
                    problem_at=0.0,
                    solution_at=0.0,
                    mapping_at=0.0,
                ),
            ],
            conclusion_ar="",      # one-line takeaway, Arabic
            conclusion_id="",
            conclusion_at=0.0,
        ),
        # 4 ─ tree: bare silhouette grows in front of the sun -------------------
        QuranNumbersBeat(
            beat_num=4,
            start_sec=20.55,
            end_sec=24.45,
            scene="tree",
            section_id="GANTI YANG LEBIH BAIK",
            section_ar="العوض",
            verse_ar="",
            verse_size=42,
            translation="",
            source="",
            highlight="",
            highlight_at=0.0,
        ),
        # 5 ─ cloud: one soft cloud, fine rain, sun untouched -------------------
        QuranNumbersBeat(
            beat_num=5,
            start_sec=24.45,
            end_sec=28.55,
            scene="cloud",
            section_id="KEBAIKAN TERSEMBUNYI",
            section_ar="خير خفي",
            verse_ar="",
            verse_size=44,
            translation="",
            source="",
            highlight="",
            highlight_at=0.0,
        ),
        # 6 ─ orbs: 64 pearls fill the sun, CTA line ----------------------------
        QuranNumbersBeat(
            beat_num=6,
            start_sec=28.55,
            end_sec=35.3,
            scene="orbs",
            section_id="KUNCI",
            section_ar="المفتاح",
            verse_ar="",
            verse_size=52,
            translation="",
            source="",
            highlight="",
            highlight_at=0.0,
            cta_ar="",             # short Arabic imperative, max ~10 words
            cta_id="",             # one-line Indonesian CTA
            cta_at=0.0,
        ),
    ],
)

# Narration as spoken, with the real in/out times from timestamps.json.
SCRIPT_LINES = [
    (0.00, 0.00, ""),
]

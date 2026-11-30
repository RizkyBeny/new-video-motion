"""Selfstorming 360+ Social Media Hooks Taxonomy & Proven Multi-Angle Templates."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class HookTechnique:
    code: str
    category: str
    description: str
    id_template: str
    en_template: str
    visual_cue: str


SELFSTORMING_TECHNIQUES: tuple[HookTechnique, ...] = (
    HookTechnique(
        code="curiosity_gap",
        category="Curiosity & Surprise",
        description="Opens an irresistible knowledge gap without spoiling the payoff.",
        id_template="Kenapa {subject} justru melesat saat semua pesaingnya tumbang?",
        en_template="Why did {subject} explode right when its biggest rivals collapsed?",
        visual_cue="Close-up primary cutout + dashed arrow pointing to mystery '?' tile",
    ),
    HookTechnique(
        code="contrarian_interrupt",
        category="Controversial / Pattern Interrupt",
        description="Challenges conventional wisdom with a bold, unexpected contradiction.",
        id_template="Semua orang salah soal {subject}—bukan modal besar yang menyelamatkannya.",
        en_template="Most people get {subject} wrong—it wasn't big capital that saved it.",
        visual_cue="Bold red 'X' stroke drawing over common myth icon + contrarian badge",
    ),
    HookTechnique(
        code="data_statistic",
        category="Data & Statistics",
        description="Leads with a concrete year, number, or surprising milestone.",
        id_template="Dari 1 keputusan di {subject}, lahir kerajaan bisnis lintas negara.",
        en_template="One single decision behind {subject} sparked a global empire.",
        visual_cue="Ransom-note number tiles popping in beat-by-beat with upward arrow",
    ),
    HookTechnique(
        code="before_after",
        category="Before-and-After",
        description="Shows dramatic transformation contrast between origin and climax.",
        id_template="Dari titik terendah ke panggung dunia—begini transformasi gila {subject}.",
        en_template="From rock bottom to global dominance: the wild shift of {subject}.",
        visual_cue="Split comparison: vintage origin cutout -> dashed arrow -> modern climax",
    ),
    HookTechnique(
        code="direct_address",
        category="Direct Address",
        description="Calls out the target audience directly within 2 seconds.",
        id_template="Buat {audience}, rahasia di balik {subject} ini wajib kamu tahu.",
        en_template="If you're {audience}, you need to see the hidden rule behind {subject}.",
        visual_cue="Direct eye-contact portrait cutout + highlighted terracotta keyword pill",
    ),
    HookTechnique(
        code="insider_authority",
        category="Authority & Credibility",
        description="Positions the story as rare archival/insider knowledge few people know.",
        id_template="Hanya sedikit yang tahu fakta arsip di balik {subject} ini.",
        en_template="Only a small percentage of people know the archival truth behind {subject}.",
        visual_cue="Folded FIG. 01 archival dossier card + typewriter reveal",
    ),
    HookTechnique(
        code="comparison_versus",
        category="Comparison",
        description="Pits old way vs new way or two rivals against each other.",
        id_template="Cara lama tumbang, tapi {subject} menang telak lewat satu perubahan.",
        en_template="The old way collapsed, yet {subject} won with one sharp pivot.",
        visual_cue="Two cutouts side-by-side: left crossed out, right circled in terracotta",
    ),
    HookTechnique(
        code="story_stakes",
        category="Classics / Story Stakes",
        description="Promises an urgent narrative with real stakes and tension.",
        id_template="Satu langkah keliru di {subject} hampir saja menguburnya selamanya.",
        en_template="One wrong move almost erased {subject} forever—until this happened.",
        visual_cue="Dramatic zoomed-in archival plate + rapid pan to turning-point object",
    ),
)

"""Calibrated Hook Scoring Engine for 9:16 short-form explainer videos."""

from __future__ import annotations

import re
from pydantic import BaseModel, Field

FILLER_PATTERNS = (
    r"\bhalo\s+guys\b",
    r"\bhi\s+guys\b",
    r"\bwelcome\s+back\b",
    r"\bdi\s+video\s+kali\s+ini\b",
    r"\bpada\s+kesempatan\s+kali\s+ini\b",
    r"\bin\s+this\s+video\b",
    r"\btoday\s+we(?:'re|\s+are)\s+going\s+to\b",
    r"\bpernah\s+ga\s+sih\s+kalian\b",
    r"\bhave\s+you\s+ever\s+wondered\b",
    r"\blet(?:'s|s)\s+talk\s+about\b",
    r"\bmari\s+kita\s+bahas\b",
)

CURIOSITY_MARKERS = (
    r"\?",
    r"\bwhy\b",
    r"\bkenapa\b",
    r"\bmengapa\b",
    r"\bsecret\b",
    r"\brahasia\b",
    r"\bhidden\b",
    r"\btersembunyi\b",
    r"\bnever\b",
    r"\btidak\s+pernah\b",
    r"\bactually\b",
    r"\bternyata\b",
    r"\breal\s+reason\b",
    r"\balasan\s+sebenarnya\b",
    r"\bdisappeared\b",
    r"\bhilang\b",
    r"\bmisteri\b",
    r"\bmystery\b",
    r"\blied\b",
    r"\bbohong\b",
    r"\bmissing\b",
    r"\bgara-gara\b",
    r"\bpernah\b",
)

INTERRUPT_MARKERS = (
    r"\bbut\b",
    r"\btapi\b",
    r"\bnamun\b",
    r"\bexcept\b",
    r"\bkecuali\b",
    r"\bwrong\b",
    r"\bsalah\b",
    r"\bstop\b",
    r"\bberhenti\b",
    r"\bbukan\b",
    r"\bnot\b",
    r"\binstead\b",
    r"\bfailed\b",
    r"\bgagal\b",
    r"\bdestroyed\b",
    r"\bhancur\b",
    r"\bbanned\b",
    r"\bdilarang\b",
    r"\bdisaster\b",
    r"\bbangkrut\b",
    r"\bnever\b",
    r"\btidak\s+pernah\b",
)

STAKES_MARKERS = (
    r"\d+",
    r"%",
    r"\$",
    r"\brp\b",
    r"\bmillion\b",
    r"\bbillion\b",
    r"\bjuta\b",
    r"\bmiliar\b",
    r"\btriliun\b",
    r"\byears?\b",
    r"\btahun\b",
    r"\bhours?\b",
    r"\bjam\b",
    r"\bseconds?\b",
    r"\bdetik\b",
    r"\bworld\b",
    r"\bdunia\b",
    r"\beveryone\b",
    r"\bsemua\s+orang\b",
    r"\byour\b",
    r"\bmu\b",
)


class HookScore(BaseModel):
    structural_pacing: float = Field(ge=0, le=40)
    curiosity_gap: float = Field(ge=0, le=25)
    pattern_interrupt: float = Field(ge=0, le=20)
    specific_stakes: float = Field(ge=0, le=15)
    filler_penalty: float = Field(ge=0, le=40)
    total: float = Field(ge=0, le=100)


class HookCandidate(BaseModel):
    hook_id: str
    text: str
    angle: str = "general"
    technique: str = "general"
    word_count: int
    estimated_seconds: float
    scores: HookScore
    passed_gate: bool
    rationale: str
    clarity_2s: bool = True
    knowledge_gap_open: bool = True
    relevance_signal: bool = False
    fix_hint: str = ""
    visual_hook_idea: str = ""
    on_screen_hook_text: str = ""


def _count_matches(text_lower: str, patterns: tuple[str, ...]) -> int:
    return sum(1 for p in patterns if re.search(p, text_lower))


BLOATED_PHRASES = (
    r"\byang\s+merupakan\b",
    r"\badalah\s+sebuah\b",
    r"\bpada\s+dasarnya\b",
    r"\bwhich\s+is\s+actually\b",
    r"\bin\s+order\s+to\b",
)

RELEVANCE_MARKERS = (
    r"\bkamu\b",
    r"\banda\b",
    r"\byou\b",
    r"\byour\b",
    r"\bpebisnis\b",
    r"\bkreator\b",
    r"\bfounder\b",
    r"\bcreators?\b",
)


def score_hook(
    text: str,
    hook_id: str = "hook-1",
    angle: str = "general",
    threshold: float = 75.0,
    semantic_override: dict[str, float] | None = None,
    technique: str = "general",
    core_payoff: str = "",
    target_audience: str = "",
    visual_hook_idea: str = "",
    on_screen_hook_text: str = "",
) -> HookCandidate:
    """Score a short-form video hook with 3-Pillar Selfstorming checks (Curiosity, 2s Clarity, Relevance)."""
    clean = " ".join(text.strip().split())
    lower = clean.lower()
    words = clean.split()
    word_count = len(words)
    # Average Shorts narration speed ~2.7 words/sec
    est_seconds = round(word_count / 2.7, 2)

    # 1. Structural & Pacing (0-40)
    if 5 <= word_count <= 13 and est_seconds <= 4.8:
        structural = 40.0
    elif 3 <= word_count <= 16:
        structural = 30.0
    else:
        structural = max(10.0, 40.0 - abs(word_count - 10) * 2.5)

    # 2. Filler & 2-Second Clarity Check
    filler_hits = _count_matches(lower, FILLER_PATTERNS)
    bloated_hits = _count_matches(lower, BLOATED_PHRASES)
    clarity_2s = word_count <= 13 and bloated_hits == 0 and filler_hits == 0
    filler_penalty = min(40.0, filler_hits * 30.0 + bloated_hits * 10.0)

    # 3. Semantic Dimensions (60 pts total)
    if semantic_override:
        curiosity = min(25.0, max(0.0, float(semantic_override.get("curiosity_gap", 0))))
        interrupt = min(20.0, max(0.0, float(semantic_override.get("pattern_interrupt", 0))))
        stakes = min(15.0, max(0.0, float(semantic_override.get("specific_stakes", 0))))
    else:
        c_hits = _count_matches(lower, CURIOSITY_MARKERS)
        i_hits = _count_matches(lower, INTERRUPT_MARKERS)
        s_hits = _count_matches(lower, STAKES_MARKERS)

        curiosity = 25.0 if c_hits >= 2 else (20.0 if c_hits == 1 else 6.0)
        interrupt = 20.0 if i_hits >= 2 else (16.0 if i_hits == 1 else 5.0)
        stakes = 15.0 if s_hits >= 2 else (12.0 if s_hits == 1 else 4.0)

    # 4. Anti-Spoiler / Knowledge-Gap Check against core_payoff
    knowledge_gap_open = True
    spoiler_penalty = 0.0
    if core_payoff.strip():
        payoff_tokens = [tok for tok in re.findall(r"[a-z0-9]{4,}", core_payoff.lower())]
        leaked = sum(1 for tok in set(payoff_tokens) if re.search(rf"\b{re.escape(tok)}\b", lower))
        if len(payoff_tokens) >= 2 and leaked >= 2:
            knowledge_gap_open = False
            spoiler_penalty = 18.0

    # 5. Audience Relevance Signal
    rel_hits = _count_matches(lower, RELEVANCE_MARKERS)
    aud_tokens = [tok for tok in re.findall(r"[a-z0-9]{4,}", target_audience.lower())] if target_audience.strip() else []
    aud_match = any(re.search(rf"\b{re.escape(tok)}\b", lower) for tok in aud_tokens)
    relevance_signal = rel_hits > 0 or aud_match
    relevance_bonus = 5.0 if (relevance_signal and (target_audience.strip() or rel_hits > 0)) else 0.0

    raw_total = structural + curiosity + interrupt + stakes - filler_penalty - spoiler_penalty + relevance_bonus
    total = round(max(0.0, min(100.0, raw_total)), 2)
    passed = total >= threshold and filler_hits == 0 and word_count <= 16 and knowledge_gap_open

    reasons = []
    hints = []
    if filler_hits > 0:
        reasons.append("Contains weak filler opening")
        hints.append("Cut the greeting/intro and start mid-tension.")
    if not clarity_2s:
        hints.append("Trim to <= 12 punchy words for 2-second clarity.")
    if not knowledge_gap_open:
        reasons.append("Leaks core payoff (spoiler)")
        hints.append("Withhold the punchline/solution to keep the knowledge gap open.")
    if word_count > 16:
        reasons.append(f"Too long ({word_count} words / ~{est_seconds}s)")
    if curiosity >= 20:
        reasons.append("Strong curiosity gap")
    if interrupt >= 16:
        reasons.append("Clear pattern interrupt")
    if stakes >= 12:
        reasons.append("Concrete stakes/numbers")
    if relevance_signal:
        reasons.append("Direct audience relevance")

    return HookCandidate(
        hook_id=hook_id,
        text=clean,
        angle=angle,
        technique=technique,
        word_count=word_count,
        estimated_seconds=est_seconds,
        scores=HookScore(
            structural_pacing=structural,
            curiosity_gap=curiosity,
            pattern_interrupt=interrupt,
            specific_stakes=stakes,
            filler_penalty=filler_penalty,
            total=total,
        ),
        passed_gate=passed,
        rationale="; ".join(reasons) if reasons else "Baseline hook",
        clarity_2s=clarity_2s,
        knowledge_gap_open=knowledge_gap_open,
        relevance_signal=relevance_signal,
        fix_hint=" ".join(hints),
        visual_hook_idea=visual_hook_idea,
        on_screen_hook_text=on_screen_hook_text,
    )

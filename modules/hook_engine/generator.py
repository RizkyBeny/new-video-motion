"""Hook Engine v2: Multi-angle Selfstorming hook generator, visual hook pairing,
deterministic local fallback, and mandatory selection gate before storyboard creation.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from pydantic import BaseModel

from modules.hook_engine.rubric import HookCandidate, score_hook
from modules.hook_engine.taxonomy import SELFSTORMING_TECHNIQUES


class HookSelection(BaseModel):
    project_slug: str
    approved: bool
    selected_hook: HookCandidate


def _get_gemini_keys() -> list[str]:
    load_dotenv(".env.local")
    keys = [os.getenv("GEMINI_API_KEY_1", "").strip(), os.getenv("GEMINI_API_KEY_2", "").strip()]
    return [k for k in keys if k]


def _short_subject(brief: str) -> str:
    """Extract a crisp 3-4 word subject phrase from a brief for template fallback."""
    stop_tail = {"dari", "di", "ke", "dan", "yang", "untuk", "pada", "from", "of", "to", "in", "for", "and"}
    words = [w.strip(".,!?") for w in re.split(r"\s+", brief.strip()) if w.strip(".,!?")]
    picked = words[:4]
    while len(picked) > 2 and picked[-1].lower() in stop_tail:
        picked.pop()
    return " ".join(picked) or "topik ini"


def generate_hooks_fallback(
    brief: str,
    target_audience: str = "penonton umum",
    core_payoff: str = "",
    language: str = "id",
    count: int = 8,
) -> list[HookCandidate]:
    """Deterministic Selfstorming formula fallback when Gemini API is unavailable or rate-limited."""
    subject = _short_subject(brief)
    aud = target_audience.strip() or ("kamu" if language == "id" else "creators")
    candidates: list[HookCandidate] = []

    for idx in range(count):
        tech = SELFSTORMING_TECHNIQUES[idx % len(SELFSTORMING_TECHNIQUES)]
        tpl = tech.id_template if language == "id" else tech.en_template
        text = tpl.format(subject=subject, audience=aud)
        on_screen = " ".join(subject.upper().split()[:4]) + "?"
        candidates.append(
            score_hook(
                text=text,
                hook_id=f"hook-{idx + 1}",
                angle=tech.category,
                technique=tech.code,
                core_payoff=core_payoff,
                target_audience=target_audience,
                visual_hook_idea=tech.visual_cue,
                on_screen_hook_text=on_screen,
            )
        )
    return sorted(candidates, key=lambda c: c.scores.total, reverse=True)


def generate_hooks(
    brief: str,
    target_audience: str = "",
    core_payoff: str = "",
    language: str = "id",
    count: int = 8,
) -> list[HookCandidate]:
    """Generate and score 8-10 multi-angle hooks using Selfstorming principles with local fallback."""
    keys = _get_gemini_keys()
    if not keys:
        return generate_hooks_fallback(brief, target_audience, core_payoff, language, count)

    techniques_desc = "\n".join(f"- {t.code} ({t.category}): {t.description}" for t in SELFSTORMING_TECHNIQUES)
    prompt = (
        f"You are an elite short-form retention strategist using the Selfstorming 3-Pillar Hook Framework "
        f"(1. Knowledge Gap without spoiling payoff, 2. 2-Second Clarity <= 12 words, 3. Direct Audience Relevance).\n\n"
        f"Brief: {brief}\n"
        f"Target Audience: {target_audience or 'general audience'}\n"
        f"Core Payoff (DO NOT SPOIL THIS IN THE HOOK): {core_payoff or 'withhold the main reveal'}\n"
        f"Language: {language}\n\n"
        f"Generate {count} distinct hooks covering DIFFERENT techniques from:\n{techniques_desc}\n\n"
        "Return ONLY a JSON array of objects with keys: "
        "technique, angle, text (<= 12 words, < 3.5s spoken), visual_hook_idea (what appears in 0-3s), "
        "on_screen_hook_text (<= 5 uppercase words)."
    )

    for key in keys:
        try:
            client = genai.Client(api_key=key)
            resp = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config={"response_mime_type": "application/json"},
            )
            items = json.loads(resp.text)
            candidates = [
                score_hook(
                    item["text"],
                    hook_id=f"hook-{idx+1}",
                    angle=item.get("angle", "general"),
                    technique=item.get("technique", "general"),
                    core_payoff=core_payoff,
                    target_audience=target_audience,
                    visual_hook_idea=item.get("visual_hook_idea", ""),
                    on_screen_hook_text=item.get("on_screen_hook_text", ""),
                )
                for idx, item in enumerate(items)
            ]
            return sorted(candidates, key=lambda c: c.scores.total, reverse=True)
        except Exception:
            continue

    return generate_hooks_fallback(brief, target_audience, core_payoff, language, count)


def save_hook_selection(project_dir: Path, project_slug: str, hook: HookCandidate) -> Path:
    """Persist approved hook selection to unlock storyboard generation."""
    if not hook.passed_gate:
        raise ValueError(f"Hook '{hook.hook_id}' failed quality gate (score={hook.scores.total})")
    project_dir.mkdir(parents=True, exist_ok=True)
    out = project_dir / "hook_selection.json"
    payload = HookSelection(project_slug=project_slug, approved=True, selected_hook=hook)
    out.write_text(payload.model_dump_json(indent=2), encoding="utf-8")
    return out


def _cli() -> None:
    parser = argparse.ArgumentParser(description="Hook Engine v2 (Selfstorming Multi-Angle Generator)")
    parser.add_argument("--brief", required=True, help="Video topic or narrative brief")
    parser.add_argument("--audience", default="penonton umum", help="Target audience")
    parser.add_argument("--payoff", default="", help="Core reveal/payoff that hooks must NOT spoil")
    parser.add_argument("--lang", default="id", help="Language code (id or en)")
    parser.add_argument("--count", type=int, default=8, help="Number of hook candidates")
    args = parser.parse_args()

    hooks = generate_hooks(args.brief, args.audience, args.payoff, args.lang, args.count)
    for h in hooks:
        gate = "PASS" if h.passed_gate else "FAIL"
        print(f"[{gate} {h.scores.total:5.1f}] ({h.technique}) {h.text}")
        if h.on_screen_hook_text or h.visual_hook_idea:
            print(f"   Visual: {h.on_screen_hook_text} | {h.visual_hook_idea}")
        if h.fix_hint:
            print(f"   Fix Hint: {h.fix_hint}")


if __name__ == "__main__":
    _cli()

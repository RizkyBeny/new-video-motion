"""Calibration and Selfstorming v2 tests for Hook Engine."""

import json
from pathlib import Path
from modules.hook_engine.generator import generate_hooks_fallback
from modules.hook_engine.rubric import score_hook


def test_hook_engine_accuracy_under_10_percent_error():
    dataset_path = Path("modules/hook_engine/benchmark_dataset.json")
    dataset = json.loads(dataset_path.read_text(encoding="utf-8"))

    correct = 0
    failures = []
    for idx, item in enumerate(dataset):
        result = score_hook(item["text"], hook_id=f"bench-{idx}")
        if result.passed_gate == item["expected_pass"]:
            correct += 1
        else:
            failures.append((item["text"], item["expected_pass"], result.passed_gate, result.scores.total))

    accuracy = correct / len(dataset)
    margin_error = 1.0 - accuracy
    assert margin_error < 0.10, (
        f"Margin error {margin_error:.2%} >= 10% (accuracy={accuracy:.2%}). Failures: {failures}"
    )


def test_clarity_2s_and_anti_spoiler_checks():
    spoiled = score_hook(
        "Kenapa Kapal Api menang lewat inovasi kemasan sachet praktis?",
        core_payoff="inovasi kemasan sachet praktis",
    )
    assert spoiled.knowledge_gap_open is False
    assert spoiled.passed_gate is False
    assert "Withhold" in spoiled.fix_hint

    bloated = score_hook(
        "Pada dasarnya kisah ini adalah sebuah perjalanan panjang yang merupakan awal mula bisnis kopi modern di Surabaya.",
    )
    assert bloated.clarity_2s is False
    assert bloated.scores.filler_penalty > 0


def test_multi_angle_fallback_generates_8_unique_hooks():
    hooks = generate_hooks_fallback(
        brief="Sejarah Kopi Kapal Api dari pelabuhan 1927 sampai ekspor global",
        target_audience="pebisnis muda",
        core_payoff="inovasi kemasan sachet",
        language="id",
        count=8,
    )
    assert len(hooks) == 8
    techniques = {h.technique for h in hooks}
    assert len(techniques) == 8
    assert all(h.visual_hook_idea and h.on_screen_hook_text for h in hooks)

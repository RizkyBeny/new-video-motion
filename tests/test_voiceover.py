"""Unit tests for strict voiceover consistency and dual-key failover."""

from pathlib import Path
import pytest

from modules.voiceover.tts_client import (
    VoiceoverConfig,
    VoiceoverGenerationError,
    generate_voiceover,
)


def _write_env(tmp_path: Path, k1: str, k2: str) -> Path:
    env_file = tmp_path / ".env.local"
    env_file.write_text(f"GEMINI_API_KEY_1={k1}\nGEMINI_API_KEY_2={k2}\n", encoding="utf-8")
    return env_file


def test_auto_switch_on_quota_preserves_strict_voice(tmp_path: Path):
    env_file = _write_env(tmp_path, "key-one", "key-two")
    out_wav = tmp_path / "vo.wav"
    cfg = VoiceoverConfig(voice_name="Charon", strict=True)
    alerts: list[str] = []
    calls: list[tuple[str, str]] = []

    def fake_tts(api_key: str, text: str, c: VoiceoverConfig) -> bytes:
        calls.append((api_key, c.voice_name))
        if api_key == "key-one":
            raise RuntimeError("429 RESOURCE_EXHAUSTED: quota exceeded")
        return b"\x00\x01" * 100

    res = generate_voiceover(
        "Test narration",
        out_wav,
        cfg=cfg,
        env_path=env_file,
        tts_fn=fake_tts,
        alert_fn=alerts.append,
    )

    assert res["key_used"] == "GEMINI_API_KEY_2"
    assert res["voice_name"] == "Charon"
    assert calls == [("key-one", "Charon"), ("key-two", "Charon")]
    assert out_wav.exists()
    assert any("Auto-switching to GEMINI_API_KEY_2" in a for a in alerts)


def test_hard_fail_and_alert_when_both_keys_fail(tmp_path: Path):
    env_file = _write_env(tmp_path, "key-one", "key-two")
    out_wav = tmp_path / "vo.wav"
    alerts: list[str] = []

    def always_fail(api_key: str, text: str, c: VoiceoverConfig) -> bytes:
        raise RuntimeError("429 RESOURCE_EXHAUSTED")

    with pytest.raises(VoiceoverGenerationError) as exc_info:
        generate_voiceover(
            "Test narration",
            out_wav,
            env_path=env_file,
            tts_fn=always_fail,
            alert_fn=alerts.append,
        )

    assert "ALERT [VOICEOVER FAILED]" in str(exc_info.value)
    assert any("ALERT [VOICEOVER FAILED]" in a for a in alerts)
    assert not out_wav.exists()

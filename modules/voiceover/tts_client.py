"""Strict Voiceover Generator with dual Gemini API key failover (.env.local)."""

from __future__ import annotations

import json
import os
import wave
from pathlib import Path
from typing import Callable

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel


class VoiceoverGenerationError(RuntimeError):
    """Raised immediately when voiceover generation fails or violates strict voice lock."""


class VoiceoverConfig(BaseModel):
    provider: str = "gemini"
    model: str = "gemini-2.5-flash-preview-tts"
    voice_name: str = "Charon"
    strict: bool = True


def load_voice_config(config_path: Path = Path("config/pipeline.json")) -> VoiceoverConfig:
    if config_path.exists():
        data = json.loads(config_path.read_text(encoding="utf-8"))
        if "voice" in data:
            return VoiceoverConfig(**data["voice"])
    return VoiceoverConfig()


def _load_gemini_keys(env_path: Path = Path(".env.local")) -> list[tuple[str, str]]:
    load_dotenv(dotenv_path=env_path, override=True)
    pairs = []
    for name in ("GEMINI_API_KEY_1", "GEMINI_API_KEY_2"):
        val = os.getenv(name, "").strip()
        if val:
            pairs.append((name, val))
    return pairs


def _is_quota_or_rate_limit(exc: Exception) -> bool:
    msg = str(exc).lower()
    return any(tok in msg for tok in ("429", "resource_exhausted", "quota", "rate limit", "rate_limit"))


def _write_pcm_to_wav(pcm_bytes: bytes, output_path: Path, sample_rate: int = 24000) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(output_path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)  # 16-bit PCM
        wf.setframerate(sample_rate)
        wf.writeframes(pcm_bytes)


def _default_gemini_tts_call(api_key: str, text: str, cfg: VoiceoverConfig) -> bytes:
    client = genai.Client(api_key=api_key, http_options={"api_version": "v1alpha"})
    response = client.models.generate_content(
        model=cfg.model,
        contents=text,
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config=types.SpeechConfig(
                voice_config=types.VoiceConfig(
                    prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=cfg.voice_name)
                )
            ),
        ),
    )
    candidates = getattr(response, "candidates", None) or []
    for cand in candidates:
        parts = getattr(getattr(cand, "content", None), "parts", None) or []
        for part in parts:
            inline = getattr(part, "inline_data", None)
            if inline and getattr(inline, "data", None):
                return inline.data
    raise VoiceoverGenerationError("Gemini TTS returned empty audio payload.")


def generate_voiceover(
    text: str,
    output_wav: Path,
    cfg: VoiceoverConfig | None = None,
    env_path: Path = Path(".env.local"),
    tts_fn: Callable[[str, str, VoiceoverConfig], bytes] | None = None,
    alert_fn: Callable[[str], None] | None = None,
) -> dict[str, str]:
    """Generate voiceover with strict voice consistency and automatic Key 1 -> Key 2 failover."""
    cfg = cfg or load_voice_config()
    if cfg.provider != "gemini":
        raise VoiceoverGenerationError(
            f"Unsupported or non-strict provider '{cfg.provider}'. Refusing silent voice change."
        )

    keys = _load_gemini_keys(env_path)
    if not keys:
        msg = "ALERT: No GEMINI_API_KEY_1 or GEMINI_API_KEY_2 found in .env.local."
        if alert_fn:
            alert_fn(msg)
        raise VoiceoverGenerationError(msg)

    caller = tts_fn or _default_gemini_tts_call
    errors: list[str] = []

    for idx, (key_name, key_val) in enumerate(keys):
        try:
            audio_bytes = caller(key_val, text, cfg)
            if not audio_bytes:
                raise VoiceoverGenerationError(f"{key_name} returned empty audio bytes.")
            _write_pcm_to_wav(audio_bytes, output_wav)
            return {
                "output_wav": str(output_wav),
                "voice_name": cfg.voice_name,
                "model": cfg.model,
                "key_used": key_name,
            }
        except Exception as exc:
            errors.append(f"{key_name}: {exc}")
            has_next = idx + 1 < len(keys)
            if _is_quota_or_rate_limit(exc) and has_next:
                if alert_fn:
                    alert_fn(f"WARN: {key_name} hit quota/rate limit. Auto-switching to {keys[idx+1][0]} (same voice: {cfg.voice_name}).")
                continue
            # Non-quota error or no backup key left -> hard fail immediately
            break

    alert_msg = (
        f"ALERT [VOICEOVER FAILED]: Strict voice '{cfg.voice_name}' could not be generated. "
        f"Details: {' | '.join(errors)}"
    )
    if alert_fn:
        alert_fn(alert_msg)
    raise VoiceoverGenerationError(alert_msg)

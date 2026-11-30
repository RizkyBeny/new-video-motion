"""Direct Gemini Image Generation client with GEMINI_API_KEY_1 -> GEMINI_API_KEY_2 failover."""

from __future__ import annotations

import base64
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(".env.local")


def generate_image_gemini(
    prompt: str,
    out_path: Path,
    model: str = "gemini-2.5-flash-image",
) -> Path:
    """Generate an image via Gemini generateContent (IMAGE modality) with key failover."""
    keys = [k for k in (os.getenv("GEMINI_API_KEY_1"), os.getenv("GEMINI_API_KEY_2")) if k]
    if not keys:
        raise RuntimeError("No GEMINI_API_KEY_1 or GEMINI_API_KEY_2 found in .env.local")

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["IMAGE"]},
    }
    data = json.dumps(payload).encode("utf-8")
    last_err: Exception | None = None

    for key in keys:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={key}"
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"}, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                body = json.loads(resp.read().decode("utf-8"))
            for cand in body.get("candidates", []):
                for part in cand.get("content", {}).get("parts", []):
                    inline = part.get("inlineData") or part.get("inline_data")
                    if inline and inline.get("data"):
                        out_path.parent.mkdir(parents=True, exist_ok=True)
                        out_path.write_bytes(base64.b64decode(inline["data"]))
                        return out_path
            raise RuntimeError(f"No image bytes in response: {str(body)[:300]}")
        except urllib.error.HTTPError as e:
            last_err = RuntimeError(f"HTTP {e.code}: {e.read().decode('utf-8', 'ignore')[:300]}")
            continue
        except Exception as e:
            last_err = e
            continue

    raise RuntimeError(f"All Gemini keys failed for image generation: {last_err}")

"""Render 6s 16:9 (1600x900 @ 24fps, drawings on twos) Faraday Risograph PoC + 120 BPM Audio."""

from __future__ import annotations

import math
import subprocess
import wave
from pathlib import Path

import numpy as np
from PIL import Image

from modules.riso_python.faraday_3d import draw_faraday_scene
from modules.riso_python.press import RisoPress


def synth_120bpm_audio(out_wav: Path, duration: float = 6.0, sr: int = 24000) -> Path:
    """Synthesize a clean 120 BPM plucked + harmonic motif matching induction pulse."""
    n = int(duration * sr)
    t = np.linspace(0.0, duration, n, endpoint=False)
    notes = [261.63, 329.63, 392.00, 523.25, 392.00, 329.63]  # C4 E4 G4 C5 G4 E4
    beat_dur = 0.5  # 120 BPM
    audio = np.zeros(n, dtype=np.float32)

    for i in range(int(duration / beat_dur)):
        start_s = i * beat_dur
        idx0 = int(start_s * sr)
        idx1 = min(n, int((start_s + 0.65) * sr))
        local_t = t[idx0:idx1] - start_s
        freq = notes[i % len(notes)]
        env = np.exp(-local_t * 6.5) * (1.0 - np.exp(-local_t * 180.0))
        sig = (0.65 * np.sin(2 * math.pi * freq * local_t) + 0.25 * np.sin(4 * math.pi * freq * local_t)) * env
        audio[idx0:idx1] += sig * 0.35

    pcm = np.clip(audio * 32767.0, -32767, 32767).astype(np.int16)
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    return out_wav


def render_poc(out_dir: Path = Path("output/riso-faraday-poc"), duration: float = 6.0, fps: int = 24) -> tuple[Path, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    wav_path = synth_120bpm_audio(out_dir / "motif_120bpm.wav", duration=duration)
    mp4_path = out_dir / "faraday_riso_poc.mp4"
    sheet_path = out_dir / "faraday_riso_sheet.png"

    press = RisoPress(1600, 900)
    total_frames = int(duration * fps)

    ff = subprocess.Popen(
        [
            "ffmpeg", "-y",
            "-f", "image2pipe", "-vcodec", "png", "-r", str(fps), "-i", "pipe:0",
            "-i", str(wav_path),
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest",
            str(mp4_path),
        ],
        stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )

    sample_frames: list[Image.Image] = []
    cached_img: Image.Image | None = None
    last_drawing = -1

    for f in range(total_frames):
        # Drawings on twos (12 unique drawings/sec)
        drawing_idx = f // 2
        if drawing_idx != last_drawing or cached_img is None:
            tq = drawing_idx / 12.0
            press.begin(drawing_idx)
            draw_faraday_scene(press, tq)
            cached_img = press.composite()
            last_drawing = drawing_idx
            if drawing_idx in (0, 12, 24, 36):
                sample_frames.append(cached_img.copy())
        assert ff.stdin is not None
        cached_img.save(ff.stdin, format="PNG")

    assert ff.stdin is not None
    ff.stdin.close()
    rc = ff.wait()
    if rc != 0:
        raise RuntimeError(f"ffmpeg exited with code {rc}")

    # Build 2x2 inspection sheet
    sw, sh = 800, 450
    sheet = Image.new("RGB", (sw * 2, sh * 2))
    for i, im in enumerate(sample_frames[:4]):
        sheet.paste(im.resize((sw, sh)), ((i % 2) * sw, (i // 2) * sh))
    sheet.save(sheet_path)
    return mp4_path, sheet_path


if __name__ == "__main__":
    mp4, sheet = render_poc()
    print(f"Rendered: {mp4}\nSheet: {sheet}")

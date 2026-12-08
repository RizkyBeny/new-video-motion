"""Supersampled FFmpeg hybrid base-video builder (live MP4 clips + 2x supersampled Ken Burns + chapter fades)."""

from __future__ import annotations

import subprocess
from pathlib import Path

from modules.zelva_cartoon_engine.scene_builder import ZelvaShotSpec


def build_base_video(
    shots: list[ZelvaShotSpec],
    scene_dir: Path,
    out_mp4: Path,
    ffmpeg_bin: str,
    fps: int = 30,
    crossfade_sec: float = 0.15,
) -> Path:
    """Render each shot to exact 1080x1920@30fps duration and stitch chronologically."""
    work_dir = out_mp4.parent / "_cuts"
    work_dir.mkdir(parents=True, exist_ok=True)

    seg_paths: list[Path] = []
    for i, s in enumerate(shots):
        dur = round(max(0.25, s.end_sec - s.start_sec), 3)
        frames = max(1, round(dur * fps))
        seg_path = work_dir / f"seg_{s.shot_num:03d}.mp4"
        asset_abs = (scene_dir / s.asset_path).resolve()
        fade_filter = f",fade=t=in:st=0:d={crossfade_sec}" if (i > 0 and s.transition == "crossfade") else ""

        if s.asset_kind in ("video_silent", "video_talk"):
            c0 = max(0.0, s.clip_start_sec)
            cmd = [
                ffmpeg_bin, "-y", "-stream_loop", "-1", "-ss", str(c0), "-t", str(dur), "-i", str(asset_abs),
                "-vf", f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps={fps},setsar=1,setpts=PTS-STARTPTS{fade_filter}",
                "-t", str(dur), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                str(seg_path),
            ]
        else:
            if s.camera_motion == "pull_back":
                zp = f"zoompan=z='1.08-0.08*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps={fps}"
            elif s.camera_motion == "pan_left":
                zp = f"zoompan=z='1.07':x='(iw-iw/zoom)*(1-on/{frames})':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps={fps}"
            elif s.camera_motion == "pan_right":
                zp = f"zoompan=z='1.07':x='(iw-iw/zoom)*(on/{frames})':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps={fps}"
            else:
                zp = f"zoompan=z='1.0+0.08*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps={fps}"
            cmd = [
                ffmpeg_bin, "-y", "-loop", "1", "-i", str(asset_abs),
                "-vf", f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,{zp},setsar=1,setpts=PTS-STARTPTS{fade_filter}",
                "-t", str(dur), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                str(seg_path),
            ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        seg_paths.append(seg_path)

    concat_txt = work_dir / "concat.txt"
    concat_txt.write_text("".join(f"file '{p.resolve()}'\n" for p in seg_paths), encoding="utf-8")
    subprocess.run(
        [ffmpeg_bin, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(out_mp4)],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return out_mp4

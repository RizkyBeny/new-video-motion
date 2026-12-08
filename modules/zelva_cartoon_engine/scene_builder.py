"""Step 12 Hybrid Renderer for Zelva-Style Cartoon Shorts (still + video_silent + video_talk + yellow 2-3w captions + date cards)."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Literal, Optional

from pydantic import BaseModel, Field


class ZelvaCaptionChunk(BaseModel):
    start_sec: float
    end_sec: float
    text: str = Field(..., description="2-3 words displayed at ~74% screen height")


class ZelvaShotSpec(BaseModel):
    shot_num: int
    start_sec: float
    end_sec: float
    asset_kind: Literal["image", "video_silent", "video_talk"] = "image"
    asset_path: str
    camera_motion: Literal["push_in", "pull_back", "pan_left", "pan_right", "hold"] = "push_in"
    date_card: str = ""
    is_clip: bool = False
    talk_line: str = ""
    clip_start_sec: float = 0.0
    clip_end_sec: Optional[float] = None
    narration_text: str = ""
    transition: Literal["cut", "crossfade"] = "cut"


class ZelvaCartoonProject(BaseModel):
    slug: str
    title: str
    duration_sec: float
    fps: int = 30
    shots: list[ZelvaShotSpec]
    captions: list[ZelvaCaptionChunk] = Field(default_factory=list)


def build_caption_chunks(words: list[dict], chunk_size: int = 3) -> list[ZelvaCaptionChunk]:
    """Group word-level timestamps into 2-3 word yellow caption chunks."""
    if not words:
        return []
    size = max(1, min(3, chunk_size))
    chunks: list[ZelvaCaptionChunk] = []
    for i in range(0, len(words), size):
        group = words[i : i + size]
        txt = " ".join(str(w.get("word", "")).strip() for w in group if str(w.get("word", "")).strip())
        if not txt:
            continue
        start = float(group[0]["start"])
        end = float(group[-1]["end"])
        if end <= start:
            end = start + 0.35
        chunks.append(ZelvaCaptionChunk(start_sec=round(start, 2), end_sec=round(end, 2), text=txt))
    return chunks


def validate_zelva_pacing(shots: list[ZelvaShotSpec]) -> list[str]:
    """Validate Zelva pacing rules (fast 5s hook >= 5 shots, 0.5-3s cuts, longest final shot)."""
    warnings: list[str] = []
    if not shots:
        return ["No shots provided."]
    first_5s = [s for s in shots if s.start_sec < 5.0]
    if len(first_5s) < 5:
        warnings.append(f"First 5 seconds only have {len(first_5s)} shots (recommended >= 5 fast shots).")
    last_dur = shots[-1].end_sec - shots[-1].start_sec
    if len(shots) > 1:
        for s in shots[:-1]:
            sdur = s.end_sec - s.start_sec
            if sdur > 3.2:
                warnings.append(f"Shot {s.shot_num} ({sdur:.2f}s) exceeds 3.2s; Zelva pacing recommends 0.5-3.0s cuts.")
                break
        max_prev = max(s.end_sec - s.start_sec for s in shots[:-1])
        if last_dur < max_prev:
            warnings.append(f"Final shot ({last_dur:.2f}s) is shorter than an earlier shot ({max_prev:.2f}s); Zelva recommends holding the final shot longest.")
    return warnings


def compile_zelva_cartoon_scene(project: ZelvaCartoonProject, out_dir: Path) -> Path:
    """Compile 9:16 HTML/CSS/GSAP scene combining still images, Flow CLIPs, TALK shots, yellow captions, and date cards."""
    out_dir.mkdir(parents=True, exist_ok=True)

    css = """@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@700;800&family=Space+Grotesk:wght@700&display=swap');

* { box-sizing: border-box; margin: 0; padding: 0; }
html, body {
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background: #070B14;
  font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
  -webkit-font-smoothing: antialiased;
}

#stage {
  position: relative;
  width: 1080px;
  height: 1920px;
  overflow: hidden;
  background: #070B14;
}

.shot {
  position: absolute;
  inset: 0;
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
  overflow: hidden;
}

.shot-media {
  position: absolute;
  inset: 0;
  width: 1080px;
  height: 1920px;
  object-fit: cover;
  transform-origin: 50% 50%;
}

/* Subtle bottom vignette for crisp yellow caption legibility */
#caption-scrim {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 620px;
  background: linear-gradient(0deg, rgba(7, 11, 20, 0.72) 0%, rgba(7, 11, 20, 0.25) 55%, rgba(7, 11, 20, 0) 100%);
  pointer-events: none;
  z-index: 15;
}

/* Date card for time jumps */
.date-card {
  position: absolute;
  top: 135px;
  left: 50%;
  transform: translateX(-50%);
  padding: 12px 28px;
  border-radius: 10px;
  background: rgba(15, 23, 42, 0.88);
  border: 2px solid #D49B35;
  font-family: 'Space Grotesk', sans-serif;
  font-size: 26px;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: #F8FAFC;
  text-transform: uppercase;
  box-shadow: 0 10px 28px rgba(0, 0, 0, 0.45);
  z-index: 20;
  opacity: 0;
}

/* Yellow 2-3 word captions at ~74% down the screen */
#caption-layer {
  position: absolute;
  top: 74%;
  left: 72px;
  right: 72px;
  transform: translateY(-50%);
  display: flex;
  justify-content: center;
  text-align: center;
  z-index: 25;
  pointer-events: none;
}

.caption-box {
  position: absolute;
  opacity: 0;
  font-size: 56px;
  font-weight: 800;
  line-height: 1.15;
  letter-spacing: -0.015em;
  color: #FACC15;
  text-shadow:
    -3px -3px 0 #111827,
     3px -3px 0 #111827,
    -3px  3px 0 #111827,
     3px  3px 0 #111827,
     0px  6px 18px rgba(0, 0, 0, 0.75);
}
"""

    shots_html = []
    shots_meta = []
    for idx, s in enumerate(project.shots):
        sid = f"z_shot_{s.shot_num}"
        shots_meta.append(
            {
                "id": sid,
                "start": s.start_sec,
                "end": s.end_sec,
                "kind": s.asset_kind,
                "motion": s.camera_motion,
                "clipStart": s.clip_start_sec,
                "clipEnd": s.clip_end_sec,
            }
        )
        is_video = s.asset_kind in ("video_silent", "video_talk")
        talk_attr = 'data-talk="true"' if s.asset_kind == "video_talk" else 'muted'
        media_el = (
            f'<video class="shot-media" src="{html.escape(s.asset_path)}" {talk_attr} playsinline preload="auto"></video>'
            if is_video
            else f'<img class="shot-media" src="{html.escape(s.asset_path)}" alt="Shot {s.shot_num}" />'
        )
        date_el = f'<div class="date-card">{html.escape(s.date_card)}</div>' if s.date_card else ""
        shots_html.append(
            f"""
    <section id="{sid}" class="shot" data-kind="{s.asset_kind}">
      {media_el}
      {date_el}
    </section>"""
        )

    caps_html = []
    caps_meta = []
    for idx, c in enumerate(project.captions):
        cid = f"z_cap_{idx + 1}"
        caps_meta.append({"id": cid, "start": c.start_sec, "end": c.end_sec})
        caps_html.append(f'<div id="{cid}" class="caption-box">{html.escape(c.text)}</div>')

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=1080, initial-scale=1.0" />
  <title>{html.escape(project.title)}</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <div id="stage">
    {''.join(shots_html)}
    <div id="caption-scrim"></div>
    <div id="caption-layer">{''.join(caps_html)}</div>
  </div>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
  <script src="timeline.js"></script>
</body>
</html>
"""

    timeline_js = f"""const SHOTS = {json.dumps(shots_meta)};
const CAPTIONS = {json.dumps(caps_meta)};
const tl = gsap.timeline({{ paused: true }});

SHOTS.forEach((s, idx) => {{
  const el = document.getElementById(s.id);
  const dur = Math.max(0.25, s.end - s.start);

  // Hard word-cut visibility (Zelva signature fast cut)
  tl.set(el, {{ autoAlpha: 1 }}, s.start);
  if (idx > 0) {{
    const prev = document.getElementById(SHOTS[idx - 1].id);
    tl.set(prev, {{ autoAlpha: 0 }}, s.start);
  }}

  const media = el.querySelector(".shot-media");
  if (media && s.kind === "image") {{
    if (s.motion === "push_in") {{
      tl.fromTo(media, {{ scale: 1.0 }}, {{ scale: 1.08, duration: dur, ease: "none" }}, s.start);
    }} else if (s.motion === "pull_back") {{
      tl.fromTo(media, {{ scale: 1.09 }}, {{ scale: 1.0, duration: dur, ease: "none" }}, s.start);
    }} else if (s.motion === "pan_left") {{
      tl.fromTo(media, {{ scale: 1.07, x: 24 }}, {{ scale: 1.07, x: -24, duration: dur, ease: "none" }}, s.start);
    }} else if (s.motion === "pan_right") {{
      tl.fromTo(media, {{ scale: 1.07, x: -24 }}, {{ scale: 1.07, x: 24, duration: dur, ease: "none" }}, s.start);
    }}
  }}

  const dcard = el.querySelector(".date-card");
  if (dcard) {{
    tl.fromTo(dcard, {{ opacity: 0, y: -12 }}, {{ opacity: 1, y: 0, duration: 0.28, ease: "power2.out" }}, s.start + 0.05);
  }}
}});

CAPTIONS.forEach((c) => {{
  const cel = document.getElementById(c.id);
  tl.fromTo(cel, {{ opacity: 0, scale: 0.94 }}, {{ opacity: 1, scale: 1.0, duration: 0.1, ease: "power2.out" }}, c.start);
  tl.set(cel, {{ opacity: 0 }}, c.end);
}});

window.tl = tl;
window.__seek = async (sec) => {{
  tl.seek(sec, false);
  for (const s of SHOTS) {{
    if (sec >= s.start && sec <= s.end && (s.kind === "video_silent" || s.kind === "video_talk")) {{
      const el = document.getElementById(s.id);
      const vid = el && el.querySelector("video.shot-media");
      if (vid && Number.isFinite(vid.duration) && vid.duration > 0) {{
        if (vid.readyState < 2) {{
          await new Promise((res) => {{
            vid.addEventListener("loadeddata", res, {{ once: true }});
            setTimeout(res, 800);
          }});
        }}
        const clipIn = s.clipStart || 0;
        const clipOut = (s.clipEnd && s.clipEnd > clipIn) ? Math.min(s.clipEnd, vid.duration) : vid.duration;
        const span = Math.max(0.2, clipOut - clipIn);
        const localTime = clipIn + ((sec - s.start) % span);
        if (Math.abs(vid.currentTime - localTime) > 0.015) {{
          vid.currentTime = localTime;
          await new Promise((res) => {{
            const onSeeked = () => {{ vid.removeEventListener("seeked", onSeeked); res(); }};
            vid.addEventListener("seeked", onSeeked, {{ once: true }});
            setTimeout(res, 600);
          }});
        }}
      }}
    }}
  }}
}};
"""

    (out_dir / "styles.css").write_text(css, encoding="utf-8")
    (out_dir / "index.html").write_text(index_html, encoding="utf-8")
    (out_dir / "timeline.js").write_text(timeline_js, encoding="utf-8")
    return out_dir / "index.html"

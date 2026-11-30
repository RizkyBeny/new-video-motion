# Video Production Mandatory Approval Gates

Every video production or revision task in this repository **MUST** pause for explicit user approval at each phase below before proceeding to the next phase. Never auto-execute downstream generation or rendering without user confirmation.

## Phase 1: Hook & Angle Approval
- Present hook options (generated/scored via `modules/hook_engine/`) with their hook formula, target audience, and score.
- **STOP and wait** for the user to select/approve the hook before writing the full script or storyboard.

## Phase 2: Storyboard & VO Script Approval
- Present the full narration script, word count / estimated duration, and `FIG. 01–07` storyboard breakdown (visual subject per clipping, pill labels, ransom tiles, margin notes).
- **STOP and wait** for user approval before generating voiceover (`tts_client.py`) or images (`flow-mcp`).

## Phase 3: Asset & Voiceover Check
- After generating VO (`vo.wav` + `timestamps.json`) and raw clippings, confirm all assets are ready and summarize any substitutions or retries.
- **STOP and wait** if any asset prompt or VO pacing needs adjustment before compiling the scene.

## Phase 4: Layout & Keyframe Preview Approval (Before Final Render)
- Compile the HTML/CSS/GSAP scene (`scene_builder.py`) and extract a multi-FIG keyframe contact sheet (`*_kf.png`).
- Visually inspect the keyframe sheet for zero overlap, clean arrows, and proper visual density.
- Present the keyframe sheet to the user and **STOP and wait** for explicit approval (`"lanjut render"` / `"approve"`) before running `render_final.mjs`.

## Phase 5: Final MP4 Render & Delivery
- Only after Phase 4 approval, run `render_final.mjs` to produce the final `1080x1920` MP4.
- Deliver clickable `file://` links to the final MP4 and keyframe sheet, and offer social captions as an optional next step.

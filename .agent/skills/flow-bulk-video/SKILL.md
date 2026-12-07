---
name: flow-bulk-video
description: Produce 1 complete 9:16 @sisitenang video from 5-8 sequential AI video clips bulk-generated via Google Flow MCP (flow_agent_images 0-credit keyframes -> credit-gated flow_generate/flow_continue -> flow_video_engine + Charon VO + BGM).
---

# Hybrid Flow Agent Bulk Video Pipeline (`@sisitenang`)

Use this workflow when producing a multi-clip AI video using Google Flow (`flow-mcp` at `/Users/beny/flow-mcp`).

## Mandatory Approval & Credit Gates
Never spend Flow video credits without explicit user confirmation.

### Phase 1: Hook & Angle Approval
1. Score hook candidates with `modules/hook_engine/rubric.py`.
2. **STOP and wait** for the user to select/approve the hook.

### Phase 2: Storyboard, Prompts & VO Script Approval
1. Write the full narration script and 5–8 sequential beat breakdown (`4–8s` per clip).
2. Draft consistent visual prompts + shared character/style reference prompt for `flow_agent_images`.
3. **STOP and wait** for user approval before generating VO or Flow images.

### Phase 3A: 0-Credit Keyframe Batch + Voiceover
1. Check Flow session with `flow_status` (verify signed-in Chrome profile `~/.flow-mcp/chrome-profile` and credit balance).
2. Generate consistent keyframes (up to 50 scenes, **0 credits**) using `flow_agent_images` with `references` + `scene_references` so character/setting stay on-model across all 5–8 beats. Download as one verified ZIP into `assets/projects/<slug>/keyframes/`.
3. Generate `Charon` voiceover (`modules/voiceover/tts_client.py`) with the calm/deep Indonesian narrator director cue, extract word timestamps (`align_whisper.py`), and mix morning/night BGM into `assets/projects/<slug>/vo_mixed.wav`.
4. **CREDIT GATE — STOP and wait** for the user to inspect the keyframe images and approve spending Flow video credits (`max_credits` cap).

### Phase 3B: Bulk AI Video Generation
1. Animate the approved keyframes into 5–8 sequential `9:16` clips using `flow_generate` (passing `first_frame` + `max_credits`) and/or `flow_continue` (when chaining from the previous clip's last frame with a character locked).
2. Poll completion via `flow_wait` and download clips into `assets/projects/<slug>/clips/clip_01.mp4 ...`.

### Phase 4: Scene Compilation & Contact Sheet Approval
1. Compile `scenes/<slug>/` using `modules/flow_video_engine/scene_builder.py` (`compile_flow_video_scene`) with `theme="light"` or `"dark"` and `watermark="@sisitenang"`.
2. Extract keyframes via `node modules/renderer/keyframes.mjs`, inspect visually, and **STOP and wait** for `"lanjut render"` / `"approve"`.

### Phase 5: Final MP4 Render
1. Run `node modules/renderer/render_final.mjs scenes/<slug>/index.html assets/projects/<slug>/vo_mixed.wav output/<slug>.mp4 30 <duration_sec>`.
2. Deliver clickable `file://` links to the final MP4 and offer IG/TikTok captions.

# Handoff

## Objective and status
Fix the cover overlap between the front-facing figure and narration text. Complete: revised MP4 rendered and validated.

## User requests and decisions
Hook, shortened narration, storyboard, VO and assets were approved in conversation. All figures must be Muslim, modest and faceless; dua hands must be palms upward. Main image assets should reveal once and hold still. The front-facing figure was approved and rendered in v6. Latest feedback: the cover narration overlaps the seated figure and needs a spacing fix.

## Completed work
Moved and slightly reduced the cover cutout, and lowered the narration block to clear the figure. Generated and inspected keyframes at 1.5 and 5.2 seconds; the narration now sits below the figure with visible spacing. Rendered the approved revision.

## Changed files and systems
Project directory: `assets/projects/doa-lepas-utang-monochrome-vox/`, including updated `index.html`, `preview-cover-spacing.png`, `keyframes-cover-spacing/`, `cutouts/figur-faceless-front.png`, and `doa-lepas-utang-cover-spacing-v7.mp4`.

## Validation performed
Inspected the cover at 1.5 and 5.2 seconds. The 5.2-second frame shows clear separation between the figure and two-line narration. `ffprobe` reports H.264 1080×1920 at 30 fps with AAC audio, 64.067 seconds. FFmpeg decoded the final MP4 without errors.

## Remaining work
None for the requested cover spacing revision.

## Blockers, assumptions, and risks
None.

## First action for the next agent
Review user feedback on `doa-lepas-utang-cover-spacing-v7.mp4` if provided.

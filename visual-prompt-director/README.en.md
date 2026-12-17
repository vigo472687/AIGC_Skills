# Visual Prompt Director

[中文](README.md) · **English**

Use one skill for still images, text-to-video and image-to-video prompts. The skill returns text and needs no scripts or API keys. Unzip the package, copy the entire `visual-prompt-director` folder into `~/.codex/skills/`, and try this in a new chat.

> Use $visual-prompt-director to rewrite this in English. A girl smiles goodbye while holding back tears. Close shot, white background. Keep it brief.

```text
[Task] Capture a girl smiling goodbye in a close shot against white.
[Scene] At eye level, she looks at someone off frame to the right. The corners of her mouth lift slightly. A thin line of tears rests on her lower lids as she holds their gaze. Soft side light catches her eyes against a plain white background.
[References] None specified.
[Constraints] No tears have fallen. Only the girl is visible.
```

Follow up with “Only change her gaze. She can't look them in the eye.” Her gaze can drop to the other person's collar while the smile, framing, lighting and background stay fixed.

The skill adds detail where it carries meaning. A conflicted smile calls for precise facial cues. A spaceship dwarfing a city calls for scale, overlap and perspective. You can also say “Use image 1 for identity and image 2 for the courtyard” or “Keep future prompts short in this chat.” Output defaults to Chinese unless you request another language.

## Extend the same shot into video

> Write a six-second image-to-video prompt in English. Lock the camera. She looks away only at the end. Wind only.

```text
[Subject] The girl in the opening frame smiles goodbye and finally lowers her gaze.
[Style] Six seconds, white background, soft side light, locked close shot, one take.
[Action]
[0–2s] She holds her faint smile and looks off frame right. A strand of hair stirs.
[2–5s] She draws a small breath. Her smile holds. The moisture along her lower lids trembles.
[5–6s] Her gaze drops to the other person’s collar. Her head barely moves. Hold on the smile.
[Constraints] Preserve her features, framing and light. No tears fall. The other person stays off screen.
[Sound] Soft wind only. No dialogue or music.
```

Describe a story without an image for a text-to-video prompt, or ask for both a first-frame prompt and a motion prompt. The [19-second commute example in Chinese](examples/morning.txt) covers six shots, two lines of dialogue and prop continuity. These are sample prompts. Rendering depends on the tool you use.

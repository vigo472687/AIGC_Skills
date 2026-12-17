# Visual Prompt Director

[中文](README.md) · **English**

Turn a scene idea into an image prompt. The skill returns text and needs no scripts or API keys. Unzip the package, copy the entire `visual-prompt-director` folder into `~/.codex/skills/`, and try this in a new chat.

> Use $visual-prompt-director to rewrite this in English. A girl smiles goodbye while holding back tears. Close shot, white background. Keep it brief.

```text
[Task] Capture a girl smiling goodbye in a close shot against white.
[Scene] At eye level, she looks at someone off frame to the right. The corners of her mouth lift slightly. A thin line of tears rests on her lower lids as she holds their gaze. Soft side light catches her eyes against a plain white background.
[References] None specified.
[Constraints] No tears have fallen. Only the girl is visible.
```

Follow up with “Only change her gaze. She can't look them in the eye.” Her gaze can drop to the other person's collar while the smile, framing, lighting and background stay fixed.

The skill adds detail where it carries meaning. A conflicted smile calls for precise facial cues. A spaceship dwarfing a city calls for scale, overlap and perspective. You can also say “Use image 1 for identity and image 2 for the courtyard” or “Keep future prompts short in this chat.” Output defaults to Chinese unless you request another language.

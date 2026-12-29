# AIGC Skills

[中文](README.md) · **English**

I’m [Vigo](https://github.com/vigo472687). These are the AI skills I use in my creative work. Pick a project and try it with your own ideas and materials.

## Projects

### 01 · The Arc of Maoming · `city-arc-film`

[<img src="showcase/maoming/lychee.jpg" width="420" alt="Dew on a peeled Gaozhou lychee in shot 17 of The Arc of Maoming">](city-arc-film/README.en.md#film)

*Shot 17 · Gaozhou lychees. Notice the curve along the top of the peeled fruit.*

How do you connect oil shale, a lychee and a sesame ball in a 20-second film? Place their curves in roughly the same spot in each frame so the viewer’s eye can follow the shape across cuts.

[Illustrated guide](city-arc-film/README.en.md) · [Watch the film](city-arc-film/README.en.md#film) · [Download skill](downloads/city-arc-film.zip)

### 02 · Visual Prompt Director · `visual-prompt-director`

A girl smiles goodbye while holding back tears. How does her gaze change when a still becomes a six-second shot? Use one skill for image, text-to-video and image-to-video prompts.

| Original idea | Sample rewrite (excerpt) |
| --- | --- |
| A girl holds back tears as she smiles goodbye. | She looks at someone off frame to the right. The corners of her mouth lift slightly. A thin line of tears rests on her lower lids as she holds their gaze. |
| Animate this image for six seconds. She looks away only at the end. | Hold the smile for two seconds. She draws a small breath over the next three, then lowers her gaze in the final second. Locked camera, wind only. |

[Image and video guide](visual-prompt-director/README.en.md) · [19-second commute prompt (Chinese)](visual-prompt-director/examples/morning.txt) · [Download skill](downloads/visual-prompt-director.zip)

### 03 · Outfit Film Director · `libtv-outfit-writer`

**V4.2 · How long should one gesture take?** She reaches for her belt, tightens it once, then smiles as she lets go. Follow a nine-column shot list into a separate prompt for each shot, with directions for every second of movement, gaze and sound.

[10 seconds with voice-over](libtv-outfit-writer/examples/monday.en.md) · [6 seconds at the mirror](libtv-outfit-writer/examples/cardigan.en.md) · [Download V4.2](downloads/libtv-outfit-writer.zip)

**A · Before We Meet · From photos to a film**

[<img src="libtv-outfit-writer/media/five-looks.jpg" width="920" alt="Five looks from Before We Meet, with a bow, a denim jacket and a silver chain shaping the story">](libtv-outfit-writer/README.en.md#film)

*Five frames from the AI film Before We Meet. In the second, she notices her cardigan almost covers the bow behind her left ear.*

She lets go of the collar. “I’ll sit on his right, then.” Turn a detail in an outfit photo into a gesture that gives away a thought. For the whole look, keep her face and shoes in frame. For a product shot, watch the knit settle on her arm. A curtain connects five looks into one date-night story.

[Illustrated guide](libtv-outfit-writer/README.en.md) · [Watch the film](libtv-outfit-writer/README.en.md#film) · [One cardigan, three ways to film it](libtv-outfit-writer/examples/cardigan.en.md) · [Download skill](downloads/libtv-outfit-writer.zip)

**B · Five Days, Five Looks · Editing an existing film**

[<img src="libtv-outfit-writer/media/week-looks.jpg" width="920" alt="Five Days, Five Looks, from a belted camel coat on Monday to a blush skirt on Friday">](libtv-outfit-writer/examples/five-days.en.md#film)

*Monday to Friday in the 30-second cut. Each day plays out in three shots. Watch the bag change hands on Thursday.*

How do you show someone trying to look effortless? Cut closer while she adjusts her bag, give the gesture six frames, then let “Well then…” appear. See how 15 shots and 15 captions fit the existing soundtrack.

[Editing guide](libtv-outfit-writer/examples/five-days.en.md) · [Watch the 30-second film](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/five-days.mp4) · [All 15 shots](showcase/five-days/all-shots.jpg) · [English subtitles](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/five-days.en.srt) · [Both examples in one ZIP](downloads/libtv-outfit-writer.zip)

## New to skills?

A skill gives an AI assistant a reusable set of instructions. Tell the assistant what you want to make and it will apply those instructions to your material.

1. **Choose a skill.** Check the guide for the expected output and any materials or tools you’ll need. The short name in code next to each title is the skill name.
2. **Install it.** Download and unzip the package. Keep the folder containing `SKILL.md` intact. In Codex, open the workspace containing that folder and ask, “Please install the skill in this folder.”
3. **Describe your goal.** Start a new chat and attach any relevant files. Try “Use $skill-name to make … from these materials. Keep … and deliver it as …” Replace “skill-name” with the name above.
4. **Refine the result.** In the same chat, say what to keep and what to change. To try another subject, swap in your own material and goal.

**Example using Visual Prompt Director**

> Use $visual-prompt-director to write an image prompt in English about a girl waiting for someone at a train station on a rainy night. Keep the warm platform lighting and stay under 75 words.

Then try “Change only her gaze to show how long she’s been waiting. Keep everything else the same.”

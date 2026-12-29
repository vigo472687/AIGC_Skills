# Outfit Film Director · V4.2

[中文](README.md) · **English**　｜　[Download the bilingual skill](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/downloads/libtv-outfit-writer.zip) · [Before We Meet](#film) · [Five Days, Five Looks](examples/five-days.en.md#film) · [All projects](https://github.com/vigo472687/AIGC_Skills/blob/main/README.en.md)

**Start with what you have.** If you have photos, follow *Before We Meet* below, from flat lays to a first take. If you already have a cut, jump to [*Five Days, Five Looks*](examples/five-days.en.md) for a 30-second edit with 15 shots and timed captions.

[Write a shot second by second](#per-second) · [10 seconds with a Mandarin voice-over](examples/monday.en.md) · [6 seconds with room sound](examples/cardigan.en.md)

## A · Before We Meet

**She pulls her cardigan up, then lets it slip right back down. Why?**

The collar almost covers the bow behind her left ear. She tilts her head toward a mirror just out of frame, and an idea comes to her.

> The bow’s on my left. I’ll sit on his right, then.

[![Five frames showing a shearling-collar jacket, caramel cardigan, denim jacket, blue jacket and cream puffer](media/five-looks.jpg)](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/before-we-meet/before-we-meet.mp4)

*Frames from Before We Meet. Watch her shoulder in the second still and the smile she can’t hide in the third. In the fourth she plans to count to two. By the fifth, she’s forgotten all about it. Click the strip to open the film.*

Start with one outfit photo for a flat lay or a storyboard. Add a model reference and several looks to follow one character through a scene. If you already have footage, go straight to take selection, matching the action and caption timing.

## Try a six-second scene

> Use $libtv-outfit-writer to storyboard a six-second date-night outfit film. She’s wearing a caramel cardigan and wants him to notice the bow behind her left ear. Film her directly from beside an off-screen mirror. She enters and exits behind the left curtain. Give me the nine-column shot list and one prompt with directions for every second. Text only.

[Read the storyboard and video prompt](examples/cardigan.en.md) · [Skill instructions](SKILL.md)

<a id="install"></a>

**Install**　[Download the ZIP](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/downloads/libtv-outfit-writer.zip) and keep the extracted `libtv-outfit-writer` folder intact. In Codex, open the workspace containing that folder and ask the assistant to install the skill from it. Start a new conversation and paste the request above. You can also ask for installation from the repository.

> Please install libtv-outfit-writer from <https://github.com/vigo472687/AIGC_Skills/tree/main/libtv-outfit-writer>.

Writing takes no LibTV account. Image creation needs an available image tool. Video generation needs access to the chosen platform. Existing footage can be edited with an authorized local or connected editor. The package contains no platform plug-in, account, credits, private reference photos or full-length video. The workflow references are in Chinese. You can work with the assistant in English.

<a id="per-second"></a>

## V4.2 · Give the actor time to finish a gesture

> Use $libtv-outfit-writer to write five eight-second looks. Keep the same entrance and exit. Change the reason she pauses each time. Give me the full script, a nine-column shot list and one self-contained prompt per shot, with directions for every second. No generation.

If each look is one continuous shot, expect five rows, five prompts and 40 one-second intervals. Her hand can take several seconds to reach, tighten and release a belt. The camera keeps rolling across those time marks.

1. **Film brief.** Set the visual style, story and motivation, cast, looks, space, props and cameras. Separate what you saw in a reference from what you want to film now.
2. **Shot list.** Read across nine columns. Shot, duration, picture, framing, lighting and mood, dialogue or voice-over, sound, camera and the corresponding final prompt.
3. **One prompt per shot.** Repeat the relevant cast, setting, clothes, reference rules, story position, viewpoint and acting goal. Then give the timing, output constraints and visual style. Copy the whole block for a single take.

Each second specifies **time, picture, gaze and expression, body and fabric, position and orientation, camera, dialogue or voice-over, sound, what to avoid and what to maintain**. Start each shot at zero. A 2.4-second shot has a final 2–2.4 s interval. Keep the original lines intact and read them across second marks without pausing. Check the result against the footage. A written time mark cannot guarantee model timing.

- [Monday’s trench coat](examples/monday.en.md#shot-01) uses 10 seconds. The voice-over starts at second four. She looks into the lens without speaking on camera.
- [The caramel cardigan](examples/cardigan.en.md#shot-02) uses 6 seconds. She checks her shoulder in the off-screen mirror. The inner thoughts become captions in the edit.

For a revision try “Change only seconds 4–6 of shot 01. Let her eyes soften before her mouth does. Keep the wording and duration. Return the updated row and complete prompt.” For scripts or revisions alone, no account, upload or paid generation is needed. [Full script guidelines in Chinese](references/directing.md#script-output) · [Check a saved script locally](#check-script)

## Follow the five looks

### 01 · Separate the clothes from the person

> Use only my outfit photos. Make one flat lay per look with the outerwear, inner layers, bottoms, bag, shoes and accessories. Flag anything you can’t see. Stop before the try-on.

Work directly from a supplied outfit. When scouting alternatives, review candidates before making images. Keep the same look number on the flat lay and the try-on.

| Image | What it controls |
| --- | --- |
| Front, side and back body views | Proportions. Smooth every visible face completely, including facial relief in profile. |
| Separate face portrait | Identity. Restore clear, complete features in the try-on and the film. |
| Empty set | The standing mark, curtain, light and background. |
| Flat lay and optional styling reference | Garment construction, accessories and styling. Leave the reference model’s identity and gaze behind. |

Video usually takes three images, **the empty set, the portrait and the dressed full-body still**. Describe movement and gaze separately. The default setup has no reference video. [Image prompt templates](references/assets.md)

### 02 · Decide what the viewer should be able to see

| Same cardigan | How the performance changes |
| --- | --- |
| Six-second outfit check | Show her head to toe. She gathers the knit, lets go, slips her hand into a pocket and turns away smiling. Keep the face, waistband and shoes in view. |
| Eight-second product study | Establish the length. Cut to a separate head-to-waist view. Wait for the knit to settle on her arm and her hand to clear the edge before returning wide. |
| One piece, three outfits | Raise a hand at the same spot. Smooth the front for a meeting, lift the bag strap at a gallery and let the shoulder slip before a date. |

[Compare the three storyboards](examples/cardigan.en.md). Only the first draws on a scene in the finished film. The five stages can flow through a single shot. Change the gesture, pause and angle to suit what you want to show.

### 03 · She watches the mirror. We watch her.

![Overhead plan. A red dashed line points to the mirror, while a separate green line shows the camera filming her directly.](media/camera-en.png)

Place a mirror out of shot on the left, in front of her. Put the camera to its right. She checks her shoulder while we see both eyes and the collar. Keep the glass, frame and reflection out of the picture. When she leaves, her foot turns and her eyes move to the path ahead. If a friend calls out, she looks toward the voice. A direct-to-viewer demo can use eye contact.

For every shot, separate the **viewer’s perspective, camera position, gaze target and visible result**. [Directing notes](references/directing.md)

### 04 · Verify the setup and cost before a first take

> Open the director workbench for my project through the LibTV plug-in. Check camera A, then get a live quote for one six-second Seedance 2.0 Standard clip at 480p, 9∶16 with room sound. Three stills only. Wait for approval before submitting.

For a fixed camera, use the chosen platform’s plug-in or API to set, save and read back the camera controls. Report missing controls explicitly. A room image and a written instruction alone cannot verify a lock. If a verified lock is required, resolve any gap before submitting. Check model inputs, permissions and pricing for each job.

Review one take for expression, headroom, shoes, entrances, exits and background drift before continuing. Confirm a paid retake or a price increase separately. [Workbench and production checks](references/production.md)

### 05 · Let the next step carry the cut

![The first look exits left. The room clears and the shoe from the second outfit steps into view.](media/curtain-cut.jpg)

*Export frames 167, 176, 187, 193 and 202, counting from zero. Watch the bottom left. The last shoe clears the curtain before the next pair steps in.*

> Edit only the footage I supplied. Use the approved, slower full-body cut for Look 01 and keep the other four at normal speed. Let moments of hesitation breathe. Keep her face in frame, match the footsteps and animate her inner thoughts.

| Start | Action | Inner caption |
| --- | --- | --- |
| 0.000 s | She tries another angle in the brown jacket. | Left? Or right? |
| 7.875 s | She gathers the cardigan and lets go. | I’ll sit on his right, then. |
| 13.917 s | The denim jacket slips and she breaks into a smile. | Oops. I smiled first. |
| 19.958 s | In blue, her eyes turn first. | Count to two, then turn around. |
| 26.000 s | She touches her silver chain above the cream puffer. | Who remembers to count to two? |

The first look runs 7.875 seconds. Each of the other four six-second clips occupies 145 frames in the finished timeline. Use the measured frame counts. At 120 BPM each beat is half a second. The feet can land on the beat while the smile takes its time. In the fourth and fifth takes, a few glances drift toward the camera. Those moments remain in the chosen edit.

<a id="film"></a>

## Film · Before We Meet

**[▶ Watch or download the full MP4 · 32.04 seconds, about 25 MB](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/before-we-meet/before-we-meet.mp4)** · [English subtitles](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/before-we-meet/before-we-meet.en.srt) · [Credits and reuse](https://github.com/vigo472687/AIGC_Skills/blob/main/showcase/before-we-meet/CREDITS.md)

720 × 1280, 24 fps, animated Chinese text, room sound and an original instrumental. ImageGen created the fictional adult character and clothing references. Seedance 2.0 in LibTV generated the clips. The styling and transitions drew on work by Douyin creator 偷蛋小皮. The film illustrates the process. Use your own cleared material for new projects.

Curtain patches and captions were baked into copies of the clips before the final assembly, mix and export in LibTV. An SRT file cannot change that lettering. The original production did not verify a camera lock in the director workbench. Check it separately on new projects. A LibTV-only request stays within the platform’s available editing features.

## B · Five Days, Five Looks

[![Thursday’s three shots. She hears about the extra guests, moves the bag, then walks on.](media/week-thursday.jpg)](examples/five-days.en.md)

*Thursday, frames 460, 510 and 548. She wants to look relaxed. Her hands tell a different story.*

> Use $libtv-outfit-writer on my existing 30-second film. Keep the soundtrack. Show each outfit, come closer for a gesture, then go wide again for her private thought. Let the words wait until we see what her hands are doing.

The close shot starts at 19.958 seconds. Her caption comes in at 20.208. At 21.875 we’re back to her stride and “I’ll make it look easy.” See how to move a caption without shifting the next shot.

[Full editing guide](examples/five-days.en.md) · [Watch the 30-second film](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/five-days.mp4) · [15-shot contact sheet](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/all-shots.jpg) · [English SRT](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/five-days.en.srt) · [Timing exercise](examples/five-days.en.md#timing)

## Try another story or check the timing locally

> Make it a morning commute. Keep the curtain entrances and exits. Replace the mirror check with a glance at her watch. Let the cuff slide back on the first look and a bag strap lift the lapel on the second. Two storyboards only.

To try the timing tool, ask “Use $libtv-outfit-writer to run the Before We Meet example and show me the four cuts and captions.” Or run this from the skill folder with Python 3.9 or later. No extra packages are needed.

```sh
python3 scripts/timeline.py examples/before-we-meet.json --out review-01
```

Open `cuts.md` and `captions.srt` in the new folder. The sample contains 769 frames and 13 Chinese cues. Copy the [sample JSON](examples/before-we-meet.json) and change the frame counts and captions. Each cue uses local start and end frames followed by the text. Count from zero and exclude the end frame. Later cues shift with the preceding looks. Use a fresh output folder each time. The tool calculates timing only. Video rendering and motion graphics stay in the edit. [Editing reference](references/editing.md)

<a id="check-script"></a>

## Check a saved script locally

The optional [storyboard checker](scripts/check_storyboard.py) reads the Markdown layout used in both examples. Run it in the skill folder with Python 3.9 or later. No network access or extra packages are needed.

```sh
python3 scripts/check_storyboard.py examples/monday.en.md --seconds 10
python3 scripts/check_storyboard.py examples/cardigan.en.md --seconds 6
```

Use one nine-column table. In its last column use `Shot 01 in full` or a link with that label to `#shot-01`. Each prompt follows its own `## Shot 01` heading, in table order, inside a fenced text block. If linking, put `<a id="shot-01"></a>` on its own line just above the target heading. Use one labeled field per line. Begin the story position with the shot ID and duration, as in `Shot 01, 10 seconds`. For speech write only the exact words for that second, or `None`. Keep speaker and delivery notes in the character or performance section. The checker compares spoken text, IDs, field order, consecutive second marks and the final partial second. The optional `--seconds` checks the sum before any overlaps. It never writes files. Review gesture continuity, gaze, audio delivery and model limits separately.

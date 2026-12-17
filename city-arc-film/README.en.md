# City Arc Film · 城市圆弧短片

[中文](README.md) · **English**　|　[Download the bilingual skill](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/downloads/city-arc-film.zip) · [Watch the 20-second film](#film) · [All projects](https://github.com/vigo472687/AIGC_Skills)

**What connects a piece of oil shale, a tray of steamed rice sheets and a sesame ball?**

| 01 · Oil shale | 18 · Steamed rice sheets | 38 · Sesame ball |
| --- | --- | --- |
| ![The edge of a slab of oil shale in side light](media/shale.jpg) | ![Oil and sesame falling onto rice sheets inside a bamboo rim](media/sesame.jpg) | ![The golden crust of a sesame ball fills the foreground](media/golden-crust.jpg) |

Keep your eyes near the center of the frame. First you see a seam in the rock, then the edge of a bamboo tray, then a golden crust. Each cut gives your eye a familiar shape to land on.

I turned the most useful steps from nine iterations of *The Arc of Maoming* into this skill. Give your assistant a city and a few details. It can plan shots, test the framing, time the cuts and render your media as MP4. **You can direct the whole process in plain language.**

## Try a first prompt

Send this installation request in Codex, or download the ZIP above, extract it and ask the assistant to install the entire `city-arc-film` folder.

> Install city-arc-film from https://github.com/vigo472687/AIGC_Skills/tree/main/city-arc-film

Start a new chat and ask for three frames first.

> Use $city-arc-film for The Arc of Lisbon. Show me three clean 16∶9 storyboard frames side by side. Match the crest of a tiled roof, the rim of a custard tart and the setting sun over the river. Keep the walls vertical.

Direct one change at a time.

> Keep the first and third frames. Move closer to the tart so I can see the crackle of its crust. Leave just a hint of the bakery beyond it. Then expand the sequence to 12 shots in 15 seconds and deliver clean and subtitled versions.

## How the Maoming film works

### 01　Turn a pit into a lake

| Shot 04 · The former pit | Shot 05 · Haoxin Lake today |
| --- | --- |
| ![Terraces descend into the pit](examples/maoming/01.jpg) | ![Green slopes around the lake meet the same ridge](examples/maoming/02.jpg) |

Locate the highest point of the ridge and the shoulder on each side. Match those three landmarks across the two images, then cut directly. The dusty ground turns blue-green and the viewer sees what happened here. Both images are **AI reconstructions** made to illustrate the change.

### 02　Find the arc in the subject

![The separate alignment sheet compares the ridge and the painted sun](media/alignment.jpg)

Start with the crest **43%** down the frame and let the sides fall to **71%**. The dotted line appears only on the alignment sheet. In the third frame the painted sun sits a little higher, leaving room for the city name.

- **Keep the story inside the arc.** Hide the sky and the subject should still read as a pit, a festival table or a slice of dried pomelo peel.
- **Let the setting breathe.** Mist softens the mountains. Restaurant lights fall out of focus behind a dish. Keep the middle close and let the sides recede.
- **Protect straight edges.** If the left side of a factory curls back up, revisit the framing. Keep the stacks vertical and use the heights of the buildings to suggest the curve.

### 03　Pick one thing to move

| Scene | Let this move | Keep this still |
| --- | --- | --- |
| Department store | The sign, windows and nearby reflections light up | Window frames and sign lettering |
| Nianli banquet | A lazy Susan turns through a small angle | Guests and table edge |
| Madam Xian Temple | A wisp of smoke disperses in backlight | Plaque and roof, with incense sticks out of view |
| China’s First Beach | A wave leaves wet sand behind | Horizon |

The renderer can push, pull or pan across a still and crossfade two registered lighting states. For waves, a rotating banquet or a Ferris wheel, bring a prepared clip or make the motion separately. Generating new artwork depends on your assistant’s tools. You can also supply your own photos and video.

### 04　Save the longest hold for the end

The full cut has 600 frames at 30 fps. Shots start at 01 and frames at 0. The sesame ball gets just nine frames. The next shot lasts longer than any other in the film.

| Time | What to look for |
| --- | --- |
| 16.13 s · frame 484 | The golden crust catches the last run of quick beats. |
| 16.43 s · frame 493 | Gold becomes a painted sun. Lady Yang appears with lines by the poet Du Mu. |
| 17.90 s · frame 537 | The image holds. The city name and a small red seal appear inside the sun. |

For a new track, mark the accents and subtract adjacent frame numbers to get the shot lengths. For a readable companion cut, give the first 38 images two seconds each and the ending four seconds. That makes 80 seconds.

## Run the included exercise

The download includes three uncaptioned images and a [film.json](examples/maoming/film.json). Try this without sourcing anything first.

> Use $city-arc-film to run the included Maoming exercise in my workspace. Give me the alignment sheet, a six-second subtitled MP4 and a clean MP4. Check the Chinese lettering for missing glyphs.

<details>
<summary>Run it yourself from the command line</summary>

Use Python 3.10 or newer from the skill directory. A virtual environment is recommended. The included bilingual sample needs a font with Chinese glyphs.

```sh
python3 -m pip install -r requirements.txt
python3 scripts/arcfilm.py review examples/maoming/film.json --lang en --out build/review
python3 scripts/arcfilm.py build examples/maoming/film.json --size 1280x720 --lang en --out build/demo
```

Open `build/review/alignment.jpg` to check the crest and `build/demo/subtitled.mp4` to watch the result. Use a new output directory for each run. To plan another city or inspect the full 39-shot timeline, use one of these commands.

```sh
python3 scripts/arcfilm.py new lisbon --city Lisbon --seconds 15 --count 12 --lang en
python3 scripts/arcfilm.py new maoming-study --example --lang en
```

New projects require your own media. The 39-shot template supplies captions and timings. The three-shot exercise includes images. Exports are silent until you supply a cleared track.

</details>

[Art direction and prompts](references/direction.en.md) · [Setup and parameters](references/production.en.md) · [All 39 shots](references/maoming.en.csv) · [Skill instructions](SKILL.md)

<a id="film"></a>

## Finished film · The Arc of Maoming

**Cut 9　/　20 seconds　/　39 shots　/　1920×1080　/　30 fps　/　With sound**

The film combines photography, AI-assisted illustration, reconstructions and compositing. The closing painting interprets a poem by Du Mu. The origin of the fruit in the poem remains an open question. Shot 21 adapts *Yanjing Ridge* by 13zmlin1 under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). [Shot credits and soundtrack](https://github.com/vigo472687/AIGC_Skills/blob/main/showcase/maoming/CREDITS.md)

[![Open The Arc of Maoming with sound](media/maoming.jpg)](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/maoming/maoming.mp4)

[▶ Open or download MP4](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/maoming/maoming.mp4)　·　[Bilingual SRT](https://github.com/vigo472687/AIGC_Skills/blob/main/showcase/maoming/maoming.srt)

# Local production

[中文](production.md) · [English guide](../README.en.md)

The assistant handles setup, file paths and exports. Run commands from the skill folder or use the absolute path to its script and a writable working folder. Keep each version in a fresh directory. The renderer accepts prepared plates and clips. Source selection, art direction, music analysis and publication are separate steps.

## Try the included film first

Use Python 3.10 or later. Planning needs only the standard library. Review and export require Pillow and FFmpeg. Reuse a suitable Python environment or create a local one.

```sh
python3 -m venv .arc-env
.arc-env/bin/python -m pip install -r requirements.txt
.arc-env/bin/python scripts/arcfilm.py review examples/maoming/film.json --lang en --out build/first-review
.arc-env/bin/python scripts/arcfilm.py build examples/maoming/film.json --lang en --size 1280x720 --out build/first-video
```

On Windows use `py -3` to create the environment and `.arc-env/Scripts/python.exe` to run its Python. The renderer checks the `FFMPEG` environment variable, then the system command, then the bundled executable from `imageio-ffmpeg`. For bilingual text, supply a Chinese-capable font such as Noto Sans CJK using `--font "/path/to/font.ttc"` when font detection fails. Look for missing glyphs in place names.

The three supplied images produce a silent six-second exercise at 30 fps. The original project used 39 shots. Keep the full film separate from the exercise.

## Plan another city

```sh
python3 scripts/arcfilm.py new lisbon --city Lisbon --seconds 15 --count 12 --fps 30 --lang en
python3 scripts/arcfilm.py new maoming-study --example --lang en
```

These are alternatives. The first creates an English list of story ideas with blank captions. Adapt the suggestions to the place. The second uses the 39 original timings, captions and references. The full source media and soundtrack are separate. Each creates `film.json`, a generated `shots.csv` and a `media/` folder. Edit the JSON, then regenerate the outputs. The English planning option leaves bilingual captions intact.

| Field | Meaning |
| --- | --- |
| `city`, `fps`, `frames`, `lang` | City, integer fps, total frames and planning language (zh or en). The sum of all shot durations must equal the total. Start at frame zero and exclude each end frame. |
| `shots` | Array in playback order. Update the total and reveal timing when adding or removing shots. |
| `role`, `direction` | Story idea, framing, transition and motion notes for the person preparing the plate. |
| `file`, `frames` | Still or video path relative to the manifest and positive duration in frames. Use PNG, JPEG, MP4 or MOV. Media is scaled to cover and center-cropped. Prepare the target ratio first. |
| `zh`, `en`, `credit` | Chinese and English lines and an optional attribution. Use JSON line breaks to wrap. Leave a field empty to omit that language. |
| `pos`, `tone`, `max_width` | First-line center as fractional [x, y], default [0.5, 0.21]. Text tone is auto, light or dark. Width defaults to 0.88. |
| `motion` | For stills use hold, push, pull, left or right. A video clip keeps its own motion. |
| `lit_file` | Optional registered bright version of a still. Crossfade from 24% to 63% of the shot. Only lighting should change. |
| `slow_file` | Optional longer clip for slow viewing. Prepare the start of each clip before adding it. |
| `fact`, `source`, `rights`, `ai` | Text evidence, media author or source, permissions and limits, and the exact scope of generated or modified material. |
| `reveal` | Overlay on the last shot. Set `after` to an integer greater than zero and less than the shot length. Use zh, en, seal, pos and tone to style it. One to four Chinese seal characters sit beside the city name. Set reveal to null to omit it. |
| `arc` | Optional project-level pair such as [0.43, 0.71]. Guide heights for the center and edges, measured from the top. The line appears only on the alignment sheet. |
| `music` | Null by default. For a permitted track supply the object below. Offset is in seconds. |

A sample shot using two matching stills

```json
{
  "role": "Storefront at dusk",
  "frames": 30,
  "file": "media/03.png",
  "lit_file": "media/03-lit.png",
  "zh": "老百货·入夜亮灯",
  "en": "The old store lights up",
  "pos": [0.5, 0.19],
  "tone": "light",
  "motion": "hold",
  "direction": "Keep the sign central and cut as the warm window lights appear.",
  "fact": "Visible action",
  "source": "Project still 03",
  "rights": "Internal demonstration only",
  "ai": "Light simulation on the second plate"
}
```

Optional music settings

```json
{
  "file": "media/music.wav",
  "offset": 0.25,
  "source": "Track and artist",
  "rights": "Documented scope of use",
  "cleared": false
}
```

Set `cleared` to true only when the intended use is covered. The audio after the offset must span the whole film. The script drops audio from video clips. To include room tone, prepare a mixed track first.

## Check, preview and finish

Use the same Python environment as above. Every output folder must be new.

```sh
python3 scripts/arcfilm.py plan lisbon/film.json --out lisbon/plan-v2
python3 scripts/arcfilm.py review lisbon/film.json --out lisbon/review-v1
python3 scripts/arcfilm.py build lisbon/film.json --size 960x540 --out lisbon/preview-v1
python3 scripts/arcfilm.py build lisbon/film.json --out lisbon/final-v1
python3 scripts/arcfilm.py build lisbon/film.json --slow --out lisbon/slow-v1
```

- **plan** checks the timeline and exports the shot list and any nonempty SRT cues. Media can be absent.
- **review** exports labelled frames, an overview and a separate alignment sheet. It samples the middle of still motion and the start of video. The final preview includes the city reveal.
- **build** defaults to 1920×1080 H.264 with yuv420p. It produces silent `clean.mp4`, silent `subtitled.mp4`, an overview, CSV and any captions. A verified soundtrack adds `film.mp4` with AAC. Each clip starts at its beginning. Short clips raise an error. For portrait, recompose plates and lettering before selecting `--size 1080x1920`.
- **--slow** gives two seconds per shot and four seconds for the last, with recomputed still motion and no music. For 39 shots this is 80 seconds. Use slow_file to supply longer clips. Otherwise frames are resampled and may repeat.

Verify dimensions, frames, track count, both sides of each cut, caption timing and the final reveal. Music drift is often caused by an incorrect offset or frame rate. Check these before retiming a sequence. Review media permissions separately from the automatic missing-field checks.

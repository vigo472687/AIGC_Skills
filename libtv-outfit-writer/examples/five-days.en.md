# Five Days, Five Looks · What her clothes give away

[中文](five-days.md) · **English**　｜　[Back to the outfit guide](../README.en.md) · [Watch the 30-second film](#film) · [Try the timing example](#timing)

**He’s bringing friends. If she’s really so relaxed, why has she just switched her bag to the other arm?**

On Thursday we first see the whole look, a white puffer and a small smile. The cut takes us closer. She straightens the collar and moves her handbag. Two Chinese characters appear above her head, the equivalent of “Well then…” Only when she steps out again do we get the rest. “I’ll make it look easy.”

By now we know how much thought went into looking effortless.

[![Monday through Friday in a camel coat, a brown cape, a black jacket, a white puffer and a blush skirt](../media/week-looks.jpg)](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/five-days.mp4)

*Five departures in one week. She adjusts her cap on Monday. By Friday she’s stopped trying to hide her smile. Click to watch the cut with animated Chinese captions.*

[Open the 15-shot contact sheet](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/all-shots.jpg). Read each day down its column, from the outfit to the close detail to her decision.

## Start with the video you already have

> Use $libtv-outfit-writer to edit my 30-second outfit film. Keep the soundtrack and duration. Break my five inner monologues into short captions. Show me Thursday’s three shots first. Mark where we cut closer and when the words appear. No new footage.

In [*Before We Meet*](../README.en.md#film) the action was planned before the five takes were made. *Five Days, Five Looks* started with an edited portrait video, its music and five passages of text. Find what the character actually does on screen, then give the words a place to land. Her thoughts stay on screen. There’s no added voice-over.

## Three shots for one thought

The first shot shows the look she has chosen. The second moves closer to a gesture that gives the game away. The third returns to a wider view as she walks away with her decision.

| Start | What she wants | Watch for | The thought that lands |
| --- | --- | --- | --- |
| Mon · 0.000 s | Make an entrance | Her hand finds the lapel of a belted camel coat. She looks toward the window. | First, own the room. |
| Tue · 5.958 s | Soften yesterday’s sharp edges | Her fingers smooth the brown cape, revealing a diagonal row of buttons. A small smile. | He won’t see that coming. |
| Wed · 11.917 s | Stop guessing what he thinks | Black jacket and plaid mini. Her hand brushes the waist, then she looks up and smiles. | Just be myself. |
| Thu · 18.083 s | Look relaxed in front of his friends | She gathers the white collar and moves her bag to the other arm. | I’ll make it look easy. |
| Fri · 23.750 s | Stop planning his reaction | She lowers the compact and smiles. The blush skirt moves with her steps. | That’s when I look my best. |

These details are visible in the chosen footage. Let the backstory guide the edit without forcing it all on screen. On Friday, the compact and a smile tell us enough. We never need to see her date.

## How long is Thursday’s pause?

![Three shots on Thursday, the invitation, the held thought and the payoff](../media/week-thursday.jpg)

*The first shot poses a question. The middle holds the thought as she shifts the bag. We get the answer once she’s moving again. Frames 460, 510 and 548 of the captioned cut.*

| Time | Picture | Captions |
| --- | --- | --- |
| 18.083 s | Frame 434, a full-length view opens Thursday. | “He’s bringing friends?” |
| 19.958 s | Frame 479, cut closer while her hands are moving. | Give the gesture a moment. |
| 20.208 s | Six frames, or one quarter of a second, have passed. | “Well then…” appears. A hand-drawn line extends the pause. |
| 21.875 s | Frame 525, back to the wider walking shot. | “I’ll make it look easy.” The final phrase carries more weight. |
| 23.750 s | Frame 570, Friday begins. | “I’m done pretending.” It answers Thursday’s bravado. |

Frames are counted from zero at 24 fps. The closer shot originally began at frame 484. It now starts five frames sooner at 479. The caption waits another six frames. Picture cuts and words can follow different cues.

## Where to give her time

- **Listen first.** The track is roughly 126 BPM. Mark the actual accents and phrases. The 14 cuts land within about 16 ms of those marks. This cut preserves the supplied audio.
- **Save time for a reaction.** Wednesday’s middle shot grew from 59 to 68 frames. Those nine frames give her time to look up. Friday’s final step slows gradually, ending while her face is still in the frame. The film stays at 720 frames.
- **Let the words move with her.** Monday’s key phrase lands firmly. Tuesday’s lettering sways. The space between Wednesday’s characters opens up. A stroke stretches out Thursday’s pause. On Friday the Chinese character for “me” comes in a little later.
- **Respect the footage.** This edit moves in close and a mirror edge is visible at times. A new scene calling for an off-screen mirror still uses a separate third-person camera filming the person directly. Check the eyeline against that scene’s brief.

<a id="film"></a>

## Film and subtitles

**[▶ Watch the captioned film · about 31 MB](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/five-days.mp4)** · [English SRT](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/five-days.en.srt) · [Chinese SRT](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/five-days.zh.srt) · [15-shot contact sheet](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/showcase/five-days/all-shots.jpg) · [Production notes](https://github.com/vigo472687/AIGC_Skills/blob/main/showcase/five-days/CREDITS.md)

**30 seconds · 1080 × 1920 · 24 fps**. The creator supplied the video, its soundtrack and the story. AI assisted with arranging the inner thoughts, cut timing and animated lettering. The edit uses existing footage throughout. Animated captions are baked into the picture. SRT files carry text and timing alone. The film illustrates the method. Use material you have permission to work with.

<a id="timing"></a>

## Give the five days a new setting

> Turn it into the first week at a new job. Monday she’s running late. Tuesday is her first presentation. Wednesday she’s meeting friends after work. Thursday a client drops in. Friday she’s leaving on time. Show each look, catch one revealing gesture and finish on a private thought.

To try the example, [download the bilingual package](https://github.com/vigo472687/AIGC_Skills/raw/refs/heads/main/downloads/libtv-outfit-writer.zip) and follow the [installation guide](../README.en.md#install). You can also run the commands below in the extracted folder with Python 3.9 or later. No additional packages are required.

> Use $libtv-outfit-writer to run the Five Days, Five Looks timing example. Give me the 15-shot edit list and English captions. Explain why Thursday’s close shot comes in before the words.

```sh
python3 scripts/timeline.py examples/five-days.en.json --out review-week-en
python3 scripts/timeline.py examples/five-days.json --out review-week-zh
```

Each new folder contains `cuts.md` and `captions.srt`. The [English example](five-days.en.json) and [Chinese example](five-days.json) have the same 720 frames, 15 shots and 15 cues. The script calculates the edit list and text timings. It does not render footage or animate type.

**Try changing Thursday.** Copy the example and find `04B`. Each row is one shot. A, B and C mark the outfit, detail and closing shot of each day. Shot `04B` lasts 46 frames. In `[6, 46, "Well then…"]` the words wait six frames, and the end frame is exclusive. Change 6 to 12 and run it again with a fresh folder. “Well then…” now arrives at 20.458 seconds instead of 20.208, while the next cut stays at 21.875. For new footage, choose the cut points from the actual movement and music.

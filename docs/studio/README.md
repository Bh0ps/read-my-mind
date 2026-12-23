# Read My Mind production lab

[Download the self-contained lab](https://github.com/Bh0ps/read-my-mind/releases/latest/download/production-lab.html) and open it locally in a modern browser with H.264 and WAV support. It works offline. You can also open [the source HTML](production-lab.html) from a checkout if you keep the surrounding media in place. GitHub displays the HTML source.

The lab is separate from the skill installation. The agent can use [the video guide](../../read-my-mind/references/ai-video.md), [voice guide](../../read-my-mind/references/ai-voice.md), [game optimization guide](../../read-my-mind/references/game-performance.md) and [external study collection](../../read-my-mind/references/media-references.md) independently.

## Motion references

![Step through three short Blender renders](../images/production-lab.jpg)

These are original, silent Blender Cycles renders. Each uses modeled objects, physical camera positions, lights and 3D movement. The clips give a controlled reference for judging generated motion. They do not measure the performance of an AI video model. Each file is a 1920 × 1080 H.264 MP4 at 24 frames per second.

| Video file | Frames | What the animation shows | Inspection exercise |
|---|---|---|---|
| [The arch](roll.mp4) | 120 · 5 s | A striped orange ball crosses a wooden track under three arches as the camera follows. | Inspect frames 43, 61 and 71. The ball passes behind the teal post. Compare orientation before and after the hidden interval. Rotation follows distance divided by radius. |
| [The cup](cup.mp4) | 96 · 4 s | A camera arcs around a blue ceramic cup and descends. Its handle comes into view on the right. | Compare frames 1, 48 and 96. Track two narrow bands around the rim, the handle attachment and a moving reflection. |
| [The bounce](bounce.mp4) | 96 · 4 s | A yellow ball falls vertically onto a round platform, rebounds several times and comes to rest. | Compare frames 22, 23 and 36. Contact occurs at frame 23. A simplified gravity model uses 9.81 m/s² and 0.68 restitution for progressively smaller rebounds. |

Frames are numbered from one. The first frame begins at zero seconds. Player seek precision varies. Verify a final cut in a frame-accurate editor.

## Listening references

All six are synthetic speech, rendered locally with stock [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) English voices. Each file is a single mono 24 kHz, 16-bit PCM take. There is no music or sound design. The preset names are listed in the [voice catalog](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md). No models or speaker recordings are distributed with this project.

| Listen | Preset | Exact input | Duration |
|---|---|---|---|
| [Train A](train-a.wav) | `af_heart` | The last train leaves in five minutes. We can still make it if we run. | 4.425 s |
| [Train B](train-b.wav) | `am_michael` | The last train leaves in five minutes. We can still make it if we run. | 5.125 s |
| [Oven A](oven-a.wav) | `af_heart` | The bread is fresh from the oven, so please be careful, the tray is still hot. | 4.825 s |
| [Oven B](oven-b.wav) | `af_heart` | The bread is fresh from the oven. Careful! The tray is still hot. | 4.15 s |
| [Key A](turn-a.wav) | `af_bella` | The key was under the clock. I knew it. | 2.725 s |
| [Key B](turn-b.wav) | `af_bella` | The key was under the clock? I knew it! | 2.825 s |

**Casting.** The same words took 0.700 seconds longer with the second preset. For a strict four-second slot, both readings would need attention. Aim to keep the actor and exact script when those are fixed.

**Editing.** The tray warning illustrates a shorter, deliberately edited version. The script, rhythm and pause structure change together. Use this option only with permission to edit the line.

**Direction.** The punctuation in the key example changes. The two performances still sound quite similar. Direct a real change of thought and listen for it. Never select a take on punctuation alone.

The recordings retain their original levels. Match perceived loudness when comparing. The [listening notes](listening-notes.json) give durations, sample peaks, engine revisions, voice names, transcripts and checksums. [Whisper Tiny](https://huggingface.co/openai/whisper-tiny) returned the normalized words of all six selected samples. Each was also heard individually. No listener panel, language-wide evaluation or test of detectability was conducted.

## Frame time and art details

The chart uses 100 synthetic frames. Try changing the target from 60 to 90 FPS. Now the 99 ordinary 14 ms frames also exceed the budget. This is a demonstration of the arithmetic, independent of any deployed game or device.

All six art studies below are original AI-generated stills. Select a heading to open the full-size PNG.

| [Station · continuity](../images/field-notes/station.png) | [Booth · playback](../images/field-notes/sound.png) | [Town · scale](../images/field-notes/town.png) |
|---|---|---|
| ![Traveling with a bag, then a grip detail](../images/field-notes/station.png) | ![Singer at the microphone and the listening position](../images/field-notes/sound.png) | ![The harbor from above and a route on foot](../images/field-notes/town.png) |
| [**Festival · effects**](../images/field-notes/festival.png) | [**Car · joint work**](../images/field-notes/swarm.png) | [**Shops · specific copy**](../images/field-notes/shops.png) |
| ![The same crossing with different effect density](../images/field-notes/festival.png) | ![Vehicle components and the assembled car](../images/field-notes/swarm.png) | ![Cinnamon buns and a denim repair](../images/field-notes/shops.png) |

[Read how the release is checked](../SECURITY-VERIFICATION.md) or [return to the project](../../README.md).

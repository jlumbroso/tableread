# Table Read

**The same text in every synthetic voice.**

A table read is film's name for many voices reading one script around one table.
This repository holds one short text read by every core voice of a speech model,
and a page for comparing them: press play on one voice, then on another, and it
takes over at the same place in the text.

**Listen: https://jlumbroso.github.io/tableread/** (or open `index.html` in a browser).

## What's here

| Path | What it is |
|---|---|
| `index.html` | The page. Built from `src/page.html` and the data file. |
| `audio/owl-and-the-pussy-cat/gemini-3.8-flash-tts/` | 30 recordings, one per voice. MP3, 96 kbps, mono. |
| `data/owl-and-the-pussy-cat/gemini-3.8-flash-tts.json` | For each voice: the provider's style word, duration, the start time of every line, and median pitch. |
| `texts/owl-and-the-pussy-cat.txt` | The text exactly as it was sent to the model. |

## How the recordings were made

- **Text**: Edward Lear, "The Owl and the Pussy-Cat" (1871), public domain.
- **Model**: `google/gemini-3.8-flash-tts`, all 30 core voices, rendered on 2026-12-17.
- **Conditions**: the same text for every voice, no instructions about tone or pace,
  and one take per voice. Nothing was re-rendered or selected.

All of these voices are synthetic. No person recorded them.

## What the numbers mean, and their limits

- **Line start times** come from an automatic transcription of each recording,
  matched word by word to the poem. Where the transcriber missed a line's first word,
  the time is interpolated, and `line_exact` is `false` for that line.
- **Pitch** is the median fundamental frequency over voiced frames, in hertz, from a
  simple autocorrelation method. Treat it as a way to sort voices from low to high.
- **One take per voice** can't show how much a voice varies between readings.
- The style words are the provider's. This project adds no description of who a
  voice sounds like.

## Rebuilding and checking

```bash
python3 tools/build.py          # rebuild index.html
just gate                       # check recordings, timings and the page
```

## License

Everything in this repository is offered under
[Creative Commons Attribution 4.0](LICENSE). Credit "Table Read, Jérémie Lumbroso
and the Workprint crew" and link here.

The recordings are machine-generated, and in some places such output may not be
protected by copyright at all. Where it is, the license above applies.

Please don't use the recordings to imitate these voices or to train speech models.
The provider's terms restrict that, and it isn't what this project is for.

## Credits

Made by Jérémie Lumbroso and the Workprint crew. Powered by
[workprint.fm](https://workprint.fm).

Gemini is a trademark of Google LLC. This project isn't affiliated with or endorsed
by Google.

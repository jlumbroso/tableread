# Table Read

**The same text in every synthetic voice.**

A table read is film's name for many voices reading one script around one table.
This repository holds two short texts read by every core voice of a speech model,
and a page with a tab for each:

- **One voice: a poem.** Press play on one voice, then on another, and it takes
  over at the same place in the text.
- **Three voices: a scene.** Cast any voice in each of three roles, play the scene,
  and recast while it runs.

**Listen: https://jlumbroso.github.io/tableread/** (or open `index.html` in a browser).

## What's here

| Path | What it is |
|---|---|
| `index.html` | The page. Built from `src/page.html` and the data file. |
| `audio/owl-and-the-pussy-cat/gemini-3.8-flash-tts/` | 30 recordings, one per voice. MP3, 96 kbps, mono. |
| `data/owl-and-the-pussy-cat/gemini-3.8-flash-tts.json` | For each voice: the provider's style word, duration, the start time of every line, and median pitch. |
| `texts/owl-and-the-pussy-cat.txt` | The text exactly as it was sent to the model. |
| `audio/the-importance-of-being-earnest/gemini-3.8-flash-tts/<voice>/` | 25 clips per voice, one per line of the scene: 750 in all. MP3, 64 kbps, mono. |
| `data/the-importance-of-being-earnest/gemini-3.8-flash-tts.json` | The scene's lines, with role and part, and the starting cast. |
| `audio/the-importance-of-being-earnest/gemini-3.8-flash-tts/together/<cast>/` | Five casts recorded together, in five stretches each. |
| `data/the-importance-of-being-earnest/gemini-3.8-flash-tts.together.json` | Those casts, with the start time of every line in each stretch. |
| `texts/the-importance-of-being-earnest-act-1-excerpts.txt` | The scene as recorded. |

## How the recordings were made

- **Model**: `google/gemini-3.8-flash-tts`, all 30 core voices, rendered on 2026-12-17.
- **Conditions**: the same text for every voice, no instructions about tone or pace,
  and one take. Nothing was re-rendered or selected.
- **The poem**: Edward Lear, "The Owl and the Pussy-Cat" (1871), public domain. Each
  voice read it whole, in one recording.
- **The scene**: two stretches of Act I of Oscar Wilde's "The Importance of Being
  Earnest" (1895), public domain, from the
  [Standard Ebooks edition](https://standardebooks.org/ebooks/oscar-wilde/the-importance-of-being-earnest),
  with stage directions removed. Each line was recorded on its own in each voice.
  That allows any cast, and it means no voice heard the line it answers. A voice can
  also sound a little different from one line to the next.
- **The scene, together**: five casts were also recorded with the voices in the same
  take, a few lines at a time, so each reply follows the line before it. The page
  switches between the two on the same cast.

All of these voices are synthetic. No person recorded them.

## The colors

Each voice has one color, assigned in order of pitch: purple for the lowest, through
pink, orange and lime, to green and cyan for the highest. A color marks whose voice
is speaking and means nothing else.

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

Made by Jérémie Lumbroso and the Workprint crew. Powered by Workprint, the technology
behind [ThinkThrough](https://thinkthrough.fm).

Gemini is a trademark of Google LLC. This project isn't affiliated with or endorsed
by Google.

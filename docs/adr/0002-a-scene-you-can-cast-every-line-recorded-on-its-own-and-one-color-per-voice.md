<!-- adr template version: "adr-madr 3.12.0" -->
<!-- kept in deliberate homage to MADR — Markdown Architectural Decision Records, the lineage this template family descends from. This is the simple-decisions form: use it when a decision needs recording, not discussion. The deliberation-native form is adr.md. Mint with `just adr "<title>" madr`. -->

# A scene you can cast: every line recorded on its own, and one color per voice

* Status: accepted
* Deciders: Jérémie Lumbroso, Galley 5.2 (`galley@workprint`)
* Date: 2026-12-17

Technical Story: Jérémie, 2026-12-17: *"Could you add a second tab with multi-speaker? ... Pick any sample of it. I think the way to do it is to cast the three roles separately. User selects the roles, and then they get played. Can be changed mid stride. Maybe assign each voice a different hue to color code the lines."* On colors: *"I am looking for bold modern colors pinks, purples, greens of various shades."*

## Context and Problem Statement

The first tab compares voices one at a time. Workprint's own work is two voices together, so the page needed a scene. With 30 voices and 3 roles there are 27,000 possible casts. How can a listener try any of them, and change one mid-scene?

## Decision Drivers

* Any voice in any role, changeable while the scene plays
* The same conditions as the poem: same text, no directions, first take
* Say plainly what the method can't show
* Colors that tell voices apart without describing them

## Considered Options

* Record each line on its own, in every voice, and let the page assemble the scene
* Record whole scenes together for a few chosen casts
* Record each role's lines as one take per voice, then cut it into lines

## Decision Outcome

Chosen option: "Record each line on its own, in every voice", because it is the only one that lets a listener cast freely. It costs 750 short recordings (25 lines in 30 voices), which is small.

**The excerpt.** Two stretches of Act I, from the Standard Ebooks edition, with stage directions removed: the proposal that Lady Bracknell interrupts (three roles), and the handbag exchange (two roles). Jérémie asked for three roles; the model council he consulted singled out the handbag exchange. No single continuous passage has both, so the scene uses two.

**The colors.** One per voice, in pitch order: purple for the lowest voices, through pink, orange and lime to green and cyan for the highest. The anchor colors are the bold inks from the thirdx theme studies. Following Jérémie's rule from that project, color marks things and never carries text: lines get a colored edge and a tint, and all words stay in ink.

**Starting cast.** Jack is Charon, Gwendolen is Aoede, Lady Bracknell is Gacrux. Charon and Aoede are Workprint's two usual voices. This is only where the page starts.

### Positive Consequences

* Any of the 27,000 casts plays at once, and a role can be recast mid-line
* The page shows, by its absence, what a dialogue engine adds

### Negative Consequences

* No voice hears the line it answers. Lady Bracknell's "A handbag?" is said without knowing what it echoes. The page says so.
* A voice can sound slightly different from one line to the next, because each line was a separate request
* The repository grows by about 45 MB

## Pros and Cons of the Options

### Record whole scenes together for a few chosen casts

* Good, because the voices would respond to each other, which is the real test of dialogue
* Bad, because the listener could only hear the casts we chose, and couldn't recast

### Record each role's lines as one take per voice, then cut it into lines

* Good, because a voice would stay consistent across its own lines
* Bad, because cutting needs automatic alignment, and one-word lines such as "Found!" are where that goes wrong

## Open question

### QST-JOINT-CASTS: Should a few casts also be recorded together, so the two methods can be compared?
- Status: answered
- Why asking: the page currently shows only voices recorded apart. Hearing one cast both ways would show exactly what recording together adds, which is close to what Workprint claims to do well.
- Need: yes/no (or override — any shape answers)

Options:
- **A — Add it**: record the handbag exchange together for two or three casts, including Charon with Aoede, and add a switch between "recorded apart" and "recorded together". Gemini's joint mode takes two speakers at most, so this covers the handbag exchange and not the three-role part.
- **B — Leave it**: the page stays as it is.

**Recommendation**: (by galley, claude-fable-5-2, 2026-12-17)
**A — Add it.** *Rationale*: it turns a caveat into a demonstration, at the cost of a handful of recordings. *Confidence*: 0.7 — because I haven't heard the two versions side by side, so I don't know how audible the difference is. *If wrong*: if the two sound alike, the switch shows nothing and B is right.

**ANS:** (by Jérémie Lumbroso, 2026-12-17, in conversation; recorded by Galley 5.2)
"Yes, definitely would record some cast combinations together. Pick a few triplets. If I want to add a few I'll let you know."

---

## What was added on that answer (2026-12-17)

Five casts were recorded together. The model takes two voices per request, and Workprint's own pipeline keeps a take to seven lines, so the scene is recorded in five stretches (lines 1–4, 5–8, 9–12, 13–18, 19–25), each with two speakers. That covers the three-role part as well, which option A above wrongly said it could not.

| Jack | Gwendolen | Lady Bracknell | Why this cast |
|---|---|---|---|
| Charon | Aoede | Gacrux | The page's starting cast, with Workprint's two usual voices |
| Puck | Leda | Sulafat | Bright and quick voices |
| Algenib | Zephyr | Kore | A wide spread, from the second-lowest voice to one of the highest |
| Aoede | Charon | Fenrir | The usual two with their roles exchanged |
| Charon | Algieba | Schedar | Three low voices close in pitch, the hardest to tell apart |

Each take was transcribed and compared with its lines: between 96% and 100% of words matched, and none needed a second try. Line start times come from that transcription.

In the same change, at Jérémie's request: the voice pickers moved to a column that stays beside the text, and a line's color always follows the voice that plays it. When the speaking character is recast the voice and the color change at once; when another character is recast, that character's lines change color and the line being spoken keeps its own.

## Links

* [ADR-0001](0001-founding-table-read-what-it-holds-how-it-is-licensed-and-when-it-goes-public.md): founding, license and terms

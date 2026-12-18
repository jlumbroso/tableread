<!-- adr template version: "adr 3.12.0" -->
<!--
adr teaching map: the example is not the teaching — these are the up-links from this file to what teaches its form; load them rather than winging it. (Sibling: the template-version marker dates the mold this file was minted from.)
  skill: adr-authoring
  mcp: adrs4ai
  plugin: adr@adrs4ai
-->

# Founding Table Read: what it holds, how it is licensed, and when it goes public

- **Date**: 2026-12-17
- **Iteration**: 1
- **Status**: Implemented
- **Deciders**: Jérémie Lumbroso, Galley 5.2 (`galley@workprint`), Mint 5 (`mint@lumbroso-hq`)

**TL;DR**: Table Read is public under CC BY 4.0, recordings included; two of Google's documents seemed to pull in different directions on redistributing them, and the reading that lets Workprint exist at all settles it.

---

## Originating Context

**Source**:
- `Seed: workprint docs/adr/seed-2026-12-17-voice-test-as-service-and-reputational-strategy.md` (Jérémie, step 1: render Lear's poem in every Gemini voice and publish a comparison page)
- `Brief: workprint docs/inbox/2026-12-17-1905-mint-to-galley-the-voice-page-is-table-read-repo-tableread-on-the-jlumbroso-shelf.md` (Mint 5, hub ledger №172)

Jérémie, 2026-12-17, on the voices étude and the two naming briefs: *"You have the go-ahead for everything."* Galley's reply promised to read the providers' terms in full first, and to stop and say so if they raised a problem. They raised one, recorded below.

**Agency Grant**: build and prepare everything; publishing waits on the question below.

---

## Explicitation

**Settled at founding** (each is open to correction):

1. **Name and home.** Repo `tableread` on the `jlumbroso` account; page title "Table Read — the same text in every synthetic voice". Both from Mint's №172, which overruled Galley's lean toward `lumbroso-commons`: the page is a reputation piece for Workprint, and the commons should stay neutral.
2. **Contents.** Recordings, texts, timings and the page. No Workprint engine code, per the closed-source ruling (workprint ADR-0025, iteration 4). No provider generation IDs, because they identify an account.
3. **Conditions.** Same text for every voice, no instructions, first take. Stated on the page and in the README.
4. **Look.** The page uses Workprint's current colors and system fonts. The brand études are still open, so this is a placeholder and not a choice.
5. **Description.** The page gives the provider's style word, measured pitch and pace. It never says who a voice sounds like.

**What the terms say** (read in full on 2026-12-17; quotations are from the pages as served that day):

- *Gemini API Additional Terms* (effective 2026-03-23): "Some of our Services allow you to generate original content. Google won't claim ownership over that content." Also: "You're responsible for your use of generated content, and for the use of that content by anyone you share it with", and under Disclaimers, "Use discretion before relying on, publishing, or otherwise using content provided by the Services." These passages expect generated content to be shared and published.
- The same terms: "You may not use the Services to develop models that compete with the Services", and no attempt "to reverse engineer, extract or replicate any component of the Services".
- *Google APIs Terms of Service*, section 5(e), which the Additional Terms sit on top of: "Unless expressly permitted by the content owner or by applicable law, you will not... do the following with content returned from the APIs: Scrape, build databases, or otherwise create permanent copies of such content... Copy, translate, modify, create a derivative work of, sell, lease, lend, convey, distribute, publicly display, or sublicense to any third party".
- *Google APIs Terms*, section 6(c): no statement "which suggests partnership with, sponsorship by, or endorsement by Google".
- *Generative AI Prohibited Use Policy*: nothing that touches a nonsense poem read by stock voices. It forbids misrepresenting generated content as made "solely by a human, in order to deceive"; the page says plainly that the voices are synthetic. Google says this policy changes on 2027-01-05.
- *OpenRouter Terms* (2026-08-31), section 6.1: output ownership is "set forth in the Model Terms for each Model you use". It adds no limit of its own on publishing.

**The tension.** Section 5(e) reads as a ban on distributing or sublicensing anything an API returns. It was written for APIs that return other people's content, such as maps or search results, and it yields to "the content owner". The Additional Terms say Google doesn't claim to own generated content and expect it to be published. Galley's reading is that the specific terms govern and publishing is allowed. Galley is not a lawyer, and "sublicense" is exactly what a Creative Commons license does.

**A separate risk the terms don't settle.** Eighty clean seconds of each voice is enough for today's cloning tools to copy that voice. We would not be doing that ourselves, but we would be handing out the material.

**Assumptions**:
- The 30 recordings were made through a paid route (OpenRouter), so the "Paid Services" data terms apply.
- A static page that plays recordings is not an "API Client" in Google's sense, so the rule against clients "likely to be accessed by individuals under the age of 18" doesn't reach it, even though the poem is a children's classic.

**Confirm**: Jérémie

---

## Questions

### QST-RECORDINGS-LICENSE: On what terms do the recordings go public?
- Status: answered
- Why asking: the repo is ready, and this is the only thing between it and publication. Your seed asked for Creative Commons attribution; the terms reading above makes that the bolder of the available choices for the recordings specifically.
- Need: pick a letter (or override — any shape answers)

Options:
- **A — Everything CC BY**: the recordings, texts, timings and page all carry Creative Commons Attribution 4.0, with a request not to clone or train on the voices. This is what your seed asked for and how the repo is built today. It is the most reusable, and it leans hardest on the reading that section 5(e) doesn't apply to generated speech.
- **B — Page public, recordings listen-only**: texts, timings and the page are CC BY. The recordings are public and playable, and anyone may link to them or quote them with credit, but they carry no Creative Commons license and the README says they're for listening and comparison. Nothing is sublicensed, so 5(e)'s plainest word doesn't bite. Changing to this takes a few lines in the README and LICENSE.
- **C — Hold until someone qualified reads it**: the repo stays private until a lawyer, or Google's developer support, confirms that redistributing generated speech is fine.

**Recommendation**: (by galley, claude-fable-5-2, 2026-12-17)
**B — Page public, recordings listen-only.** *Rationale*: it delivers the purpose stated in the seed (a page people find by searching, which shows our expertise) while avoiding the one verb in section 5(e), "sublicense", that option A plainly performs. It also puts no license on material that could be used to clone a voice. The timings and the method, which are the parts we made, stay freely reusable. *Confidence*: 0.6 — because the Additional Terms' own wording expects generated content to be published, but I'm reading contract language without legal training and found no Google statement on publishing TTS output specifically. *If wrong*: if a lawyer reads 5(e) as not reaching generated content at all, A is strictly better and costs nothing extra; if they read it as reaching even public playback, only C is safe.

**Recommendation**: (by galley, claude-fable-5-2, 2026-12-17, revised the same day; this replaces the pick above)
**A — Everything CC BY.** *Rationale*: Jérémie's objection, which I couldn't answer: *"If we'd get in trouble for a dataset on sample sentences, what about the podcasts we're hoping to build??"* Workprint itself publishes Gemini-generated speech, in far larger amounts than this poem. If section 5(e) reached generated speech, Workprint would breach it every day, and so would every app built on a generative API. The only sensible reading is that 5(e) covers third-party content an API passes along, and the Additional Terms cover what we generate. The cloning worry falls the same way: published episodes already give anyone hours of these voices. So B protects nothing that Workprint doesn't already expose, and it costs the reusability the seed asked for. *Confidence*: 0.8 — because the argument is structural and doesn't depend on my reading of a clause; what keeps it under 0.9 is that no lawyer has looked. *If wrong*: the problem would be Workprint's as a whole and not this repo's, so the fix would be a legal review of Workprint as a whole; until one says otherwise, nothing here flips the pick back to B.

**ANS:** (by Jérémie Lumbroso, 2026-12-17, in conversation; recorded by Galley 5.2)
A — Everything CC BY. He asked for the repo to be published once its history was cleaned.

---

NOT: on your answer of A or B, Galley makes the repo public and serves the page with GitHub Pages at `jlumbroso.github.io/tableread`. A custom address can follow once the brand work settles.

---

## Decision

Option A. Everything in the repo is offered under CC BY 4.0, with a request not to clone the voices or train on them. Everything in "Settled at founding" stands unless Jérémie corrects it.

## Action Items

- [x] Found the repo from template-A, adopt the kintsugi lock, fill every placeholder — Owner: Galley 5.2
- [x] Bring in the 30 recordings, the text and the timings; build the page; add a gate that checks them — Owner: Galley 5.2
- [x] Read Google's and OpenRouter's terms in full — Owner: Galley 5.2
- [x] Answer `QST-RECORDINGS-LICENSE` — Owner: Jérémie Lumbroso
- [x] Apply the answer, make the repo public, turn on Pages — Owner: Galley 5.2 (live 2026-12-17 at https://jlumbroso.github.io/tableread/)
- [ ] Re-read the Prohibited Use Policy after its 2027-01-05 update — Owner: Galley 5.2
- [ ] Add the two-voice dialogue (Wilde's handbag scene, per the model council) — Owner: Galley 5.2

---

## Links

- Related repos: `jlumbroso/workprint` (private), where the recordings were made and the étude lives at `docs/brand/etudes-dials/`
- Terms read: `https://ai.google.dev/gemini-api/terms`, `https://developers.google.com/terms`, `https://policies.google.com/terms/generative-ai/use-policy`, `https://openrouter.ai/terms`

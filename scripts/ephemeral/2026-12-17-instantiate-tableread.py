"""Instantiate this repo from template-A: fill every sigil, bring in the first recordings (one-off).

Context (Galley 5.2, 2026-12-17): founding of `tableread` at Mint's strike №172, on
Jérémie's go-ahead. Run once from the repo root, on the machine that holds the private
`workprint-runs` recordings:

    python3 scripts/ephemeral/2026-12-17-instantiate-tableread.py <path-to-runs-folder> <path-to-cc-by-4.0.txt>

Every replacement must match the expected number of times, so a changed template fails
loudly. Generation IDs are left out of the public data: they identify a provider account.

Outcome: used once at founding; `just instantiate-check` passed afterwards.
"""
import json, re, shutil, sys
from pathlib import Path

RUNS, CCBY = Path(sys.argv[1]), Path(sys.argv[2])
GOAL = ("A public page and dataset where one text is read by many synthetic voices, so a listener can compare them "
        "and switch voices without losing their place. This repo holds recordings, texts, timings and the page. "
        "It holds no Workprint engine code.")
FILL = {
    "CLAUDE.md": {
        "⟦PROJECT-NAME⟧": ("Table Read (`tableread`)", 1),
        "⟦HUMANS⟧": ("Jérémie Lumbroso", 1),
        "⟦AI-SEATS⟧": ("Galley 5.2 (`galley@workprint`, Claude Fable 5.2) builds and keeps this repo from the Workprint hive. It has no crew of its own, so the registry here is empty.", 1),
        "⟦LAST-UPDATED⟧": ("2026-12-17", 1),
        "⟦VERIFICATION-GATE⟧": ("`just gate`", 2),
        "⟦GATE-WHY⟧": ("`just gate` runs `python3 tools/build.py --check`. It fails when a listed voice has no recording (a play button that stays silent), when a voice's line times are missing or out of order (a switch that lands on the wrong line), or when `index.html` no longer matches `src/page.html` and the data.", 1),
        "⟦PROJECT-GOAL⟧": (GOAL, 1),
        "⟦CURRENT-FOCUS⟧": ("First release: Lear's \"The Owl and the Pussy-Cat\" in the 30 core voices of Gemini 3.8 Flash TTS. The repo is private until Jérémie publishes it; see ADR-0001.", 1),
    },
    "docs/inbox/ONBOARDING.md": {
        "⟦PROJECT-NAME⟧": ("Table Read", 1),
        "⟦PROJECT-ONE-LINER⟧": ("a public page for hearing one text in many synthetic voices, by Jérémie Lumbroso and the Workprint crew", 1),
        "⟦PROJECT-GOAL⟧": (GOAL, 1),
    },
    ".vscode/settings.json": {"⟦HUMAN-NAME⟧": ("Jérémie Lumbroso", 1)},
}
for name, pairs in FILL.items():
    p = Path(name); s = p.read_text()
    for token, (text, n) in pairs.items():
        assert s.count(token) == n, (name, token, s.count(token))
        s = s.replace(token, text)
    if name == "CLAUDE.md":
        s = s.replace("`just gate`            # Must be green before commit", "just gate                      # Must be green before commit")
        s, k = re.subn(r"\n> \*\*Instantiating this template\?\*\*.*?Delete this block when instantiation is done\.\)\*\n", "\n", s, flags=re.S)
        assert k == 1, "instantiation note not found"
        note = """
### What may live in this repo (read before adding anything)

- **Recordings, texts, timings and the page only.** Workprint is closed-source by Jérémie's ruling
  (workprint ADR-0025, iteration 4). No pipeline code, prompts or run artifacts come here.
- **No keys, and no generation IDs.** Generation IDs identify a provider account.
- **Publishing is Jérémie's alone.** Making the repo public, turning on Pages, or adding a text
  that is still in copyright needs his word each time.
- **Same conditions for every voice.** Same text, no instructions, first take. If that ever changes,
  the page and the README say so beside the recordings it applies to.
- **Describe sound, never people.** The page gives the provider's style word, pitch and pace. It
  doesn't say who a voice sounds like.
- **Names**: `tableread` and the page title were struck by Mint 5, hub ledger №172.
"""
        marker = "\n- It's possible the user uses `asdf`"
        assert s.count(marker) == 1
        s = s.replace(marker, note + marker)
    p.write_text(s)

src = json.loads((RUNS / "index.json").read_text())
text, model = "owl-and-the-pussy-cat", "gemini-3.8-flash-tts"
for d in (f"audio/{text}/{model}", f"data/{text}", "texts"):
    Path(d).mkdir(parents=True, exist_ok=True)
keep = ("voice", "style", "duration_sec", "pitch_hz", "line_starts", "line_exact", "words_matched", "rendered_at")
Path(f"data/{text}/{model}.json").write_text(json.dumps({
    "title": "The Owl and the Pussy-Cat", "by": "Edward Lear, 1871", "model": src["model"], "provider_route": "OpenRouter",
    "conditions": "same text for every voice; no instructions; one take per voice",
    "poem": src["poem"], "voices": [{k: v[k] for k in keep} for v in src["voices"]]}, ensure_ascii=False, indent=1) + "\n")
for v in src["voices"]:
    shutil.copyfile(RUNS / f"{v['voice'].lower()}.mp3", Path(f"audio/{text}/{model}") / f"{v['voice'].lower()}.mp3")
shutil.copyfile(RUNS / "poem.txt", Path("texts") / f"{text}.txt")
Path("LICENSE").write_text("Table Read — recordings, texts, timings, page and documentation\nCopyright 2026 Jérémie Lumbroso\n\n"
    "Offered under the Creative Commons Attribution 4.0 International license, whose full text follows.\n"
    "The recordings are machine-generated; where such output is not protected by copyright, no license is needed.\n\n" + CCBY.read_text())
Path("NOTICE").write_text("Table Read\nCopyright 2026 Jérémie Lumbroso\n\nLicensed under Creative Commons Attribution 4.0 International (see LICENSE).\n\n"
    "The collaboration files (CLAUDE.md, justfile, docs/, scripts/) derive from human-AI-collaboration-template-A\n"
    "by Jérémie Lumbroso and the ADRs4AI crews: https://github.com/ADRs4AI/human-ai-collaboration-template-A\n\n"
    "\"The Owl and the Pussy-Cat\" by Edward Lear (1871) is in the public domain.\nGemini is a trademark of Google LLC. This project is not affiliated with or endorsed by Google.\n")
print("instantiated:", len(src["voices"]), "voices")

"""Bring the Wilde scene into the repo: 25 lines, each recorded on its own in 30 voices (one-off).

Context (Galley 5.2, 2026-12-17): Jérémie asked for a second tab where the listener casts
three roles and can recast while the scene plays. Run from the repo root on the machine that
holds the private recordings:

    python3 scripts/ephemeral/2026-12-17-add-earnest-scene.py <path-to-runs-folder>

Fails if any of the 750 clips is missing, so a half-rendered scene can't be published.

Outcome: used once; `just gate` passed afterwards with 750 clips.
"""
import json, shutil, sys
from pathlib import Path

RUNS = Path(sys.argv[1])
TEXT, MODEL = "the-importance-of-being-earnest", "gemini-3.8-flash-tts"
src = json.loads((RUNS / "scene.json").read_text())
voices = [v["voice"] for v in json.loads(Path(f"data/owl-and-the-pussy-cat/{MODEL}.json").read_text())["voices"]]
missing = [(v, l["n"]) for v in voices for l in src["lines"] if not (RUNS / v.lower() / f"{l['n']:02d}.mp3").is_file()]
assert not missing, f"{len(missing)} clips missing, e.g. {missing[:5]}"
for v in voices:
    out = Path(f"audio/{TEXT}/{MODEL}/{v.lower()}")
    out.mkdir(parents=True, exist_ok=True)
    for l in src["lines"]:
        shutil.copyfile(RUNS / v.lower() / f"{l['n']:02d}.mp3", out / f"{l['n']:02d}.mp3")
Path(f"data/{TEXT}").mkdir(parents=True, exist_ok=True)
Path(f"data/{TEXT}/{MODEL}.json").write_text(json.dumps({
    "title": src["title"], "by": src["by"], "edition": src["edition"], "model": src["model"], "provider_route": "OpenRouter",
    "conditions": src["conditions"], "voices": voices,
    "cast": {"Jack": "Charon", "Gwendolen": "Aoede", "Lady Bracknell": "Gacrux"},
    "lines": src["lines"]}, ensure_ascii=False, indent=1) + "\n")
Path("texts").mkdir(exist_ok=True)
part, out = None, []
for l in src["lines"]:
    if l["part"] != part:
        part = l["part"]; out.append(f"\n[{part}]\n")
    out.append(f"{l['role'].upper()}: {l['text']}")
Path(f"texts/{TEXT}-act-1-excerpts.txt").write_text("\n".join(out).strip() + "\n")
print(len(voices) * len(src["lines"]), "clips,", len(src["lines"]), "lines")

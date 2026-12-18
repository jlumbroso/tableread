"""Bring in the casts recorded together, and swap in the page's new scene code (one-off).

Context (Galley 5.2, 2026-12-17): Jérémie asked for a few casts recorded together, the voice
pickers beside the text, and line colors that always follow the voice actually playing.

    python3 scripts/ephemeral/2026-12-17-add-earnest-together.py <runs-scene-folder> <new-scene-block.js>

Outcome: used once; `just gate` passed afterwards.
"""
import json, shutil, sys
from pathlib import Path

RUNS, BLOCK = Path(sys.argv[1]) / "together", Path(sys.argv[2])
TEXT, MODEL = "the-importance-of-being-earnest", "gemini-3.8-flash-tts"
src = json.loads((RUNS / "index.json").read_text())
out = Path(f"audio/{TEXT}/{MODEL}/together")
for c in src["casts"]:
    (out / c["id"]).mkdir(parents=True, exist_ok=True)
    for w in c["windows"]:
        shutil.copyfile(RUNS / w["file"], out / w["file"])
keep = ("file", "lines", "starts", "exact", "duration_sec", "words_matched", "take")
Path(f"data/{TEXT}/{MODEL}.together.json").write_text(json.dumps({"model": src["model"], "conditions": src["conditions"],
    "casts": [{"id": c["id"], "cast": c["cast"], "windows": [{k: w[k] for k in keep} for w in c["windows"]]} for c in src["casts"]]}, ensure_ascii=False, indent=1) + "\n")

page = Path("src/page.html"); s = page.read_text()
a, b = s.index("/* ---------- three voices"), s.index("/* ---------- tabs ---------- */")
page.write_text(s[:a] + BLOCK.read_text() + s[b:])
print(len(src["casts"]), "casts,", sum(len(c["windows"]) for c in src["casts"]), "recordings")

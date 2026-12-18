"""Build index.html from src/page.html and the data file. With `--check`, verify instead.

    python3 tools/build.py          # write index.html
    python3 tools/build.py --check  # the gate: fail if anything a listener would hit is wrong

The check catches a voice listed without its recording (a silent play button), line
times that are missing or out of order (a switch that jumps to the wrong place), and
an index.html that no longer matches its source.
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT, MODEL = "owl-and-the-pussy-cat", "gemini-3.8-flash-tts"
data = json.loads((ROOT / "data" / TEXT / f"{MODEL}.json").read_text())
audio = f"audio/{TEXT}/{MODEL}/"
lines = sum(len(s) for s in data["poem"])

problems = []
for v in data["voices"]:
    name, starts = v["voice"], v["line_starts"]
    if not (ROOT / audio / f"{name.lower()}.mp3").is_file():
        problems.append(f"{name}: no recording")
    if len(starts) != lines:
        problems.append(f"{name}: {len(starts)} line times for {lines} lines")
    if starts != sorted(starts) or starts[-1] >= v["duration_sec"]:
        problems.append(f"{name}: line times out of order or past the end")
on_disk = {p.stem for p in (ROOT / audio).glob("*.mp3")}
problems += [f"{n}: recording with no entry in the data" for n in sorted(on_disk - {v["voice"].lower() for v in data["voices"]})]

page = {"title": data["title"], "by": data["by"], "model": data["model"], "audio": audio, "poem": data["poem"],
        "voices": [{k: v[k] for k in ("voice", "style", "duration_sec", "pitch_hz", "line_starts")} for v in data["voices"]]}
src = (ROOT / "src" / "page.html").read_text()
assert src.count("<!--DATA-->") == 1
html = src.replace("<!--DATA-->", "<script>const V=" + json.dumps(page, ensure_ascii=False).replace("</", "<\\/") + ";</script>")

if "--check" in sys.argv:
    out = ROOT / "index.html"
    if not out.is_file() or out.read_text() != html:
        problems.append("index.html is out of date: run python3 tools/build.py")
    for p in problems:
        print("✗", p)
    print(f"{len(data['voices'])} voices, {lines} lines, {len(problems)} problem(s)")
    sys.exit(1 if problems else 0)
(ROOT / "index.html").write_text(html)
print("index.html", len(html) // 1024, "KB,", len(data["voices"]), "voices")

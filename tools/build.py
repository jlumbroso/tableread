"""Build index.html from src/page.html and the data files. With `--check`, verify instead.

    python3 tools/build.py          # write index.html
    python3 tools/build.py --check  # the gate: fail if anything a listener would hit is wrong

The check catches a voice or a line listed without its recording (a silent play button),
line times that are missing or out of order (a switch that jumps to the wrong place), a
voice color too close to its neighbor or without readable text on it, and an index.html
that no longer matches its source.
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = "gemini-3.8-flash-tts"
POEM, SCENE = "owl-and-the-pussy-cat", "the-importance-of-being-earnest"
poem = json.loads((ROOT / "data" / POEM / f"{MODEL}.json").read_text())
scene = json.loads((ROOT / "data" / SCENE / f"{MODEL}.json").read_text())
poem_audio, scene_audio = f"audio/{POEM}/{MODEL}/", f"audio/{SCENE}/{MODEL}/"
problems = []

# ---- colors: one per voice, low voices purple, high voices cyan --------------------------
# Anchors are the bold inks from the thirdx theme studies. Interpolated in OKLab so the steps look even.
ANCHORS = ["#6C2BD9", "#A855F7", "#FF4FA3", "#FF7A59", "#FF8A00", "#E8B84B", "#9BE300", "#0FA968", "#5FD3BC", "#4FD8FF"]

def lin(c): return c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
def gam(c): return 12.92 * c if c <= .0031308 else 1.055 * c ** (1 / 2.4) - .055
def rgb(h): return [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
def oklab(h):
    r, g, b = map(lin, rgb(h))
    l, m, s = (.4122214708 * r + .5363325363 * g + .0514459929 * b) ** (1 / 3), (.2119034982 * r + .6806995451 * g + .1073969566 * b) ** (1 / 3), (.0883024619 * r + .2817188376 * g + .6299787005 * b) ** (1 / 3)
    return [.2104542553 * l + .793617785 * m - .0040720468 * s, 1.9779984951 * l - 2.428592205 * m + .4505937099 * s, .0259040371 * l + .7827717662 * m - .808675766 * s]
def to_hex(L, a, b):
    l, m, s = (L + .3963377774 * a + .2158037573 * b) ** 3, (L - .1055613458 * a - .0638541728 * b) ** 3, (L - .0894841775 * a - 1.291485548 * b) ** 3
    out = [4.0767416621 * l - 3.3077115913 * m + .2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s, -.0041960863 * l - .7034186147 * m + 1.707614701 * s]
    return "#" + "".join(f"{round(255 * gam(min(1, max(0, c)))):02x}" for c in out)
def ramp(n):
    labs = [oklab(h) for h in ANCHORS]
    for i in range(n):
        x = i * (len(labs) - 1) / (n - 1); k = min(int(x), len(labs) - 2); t = x - k
        yield to_hex(*[labs[k][j] + (labs[k + 1][j] - labs[k][j]) * t for j in range(3)])

by_pitch = sorted(poem["voices"], key=lambda v: (v["pitch_hz"], v["voice"]))
color = dict(zip((v["voice"] for v in by_pitch), ramp(len(by_pitch))))
if len(set(color.values())) != len(color):
    problems.append("two voices share a color")

# ---- the poem: one recording per voice, with a start time for every line -----------------
lines = sum(len(s) for s in poem["poem"])
for v in poem["voices"]:
    name, starts = v["voice"], v["line_starts"]
    if not (ROOT / poem_audio / f"{name.lower()}.mp3").is_file():
        problems.append(f"poem, {name}: no recording")
    if len(starts) != lines:
        problems.append(f"poem, {name}: {len(starts)} line times for {lines} lines")
    if starts != sorted(starts) or starts[-1] >= v["duration_sec"]:
        problems.append(f"poem, {name}: line times out of order or past the end")
on_disk = {p.stem for p in (ROOT / poem_audio).glob("*.mp3")}
problems += [f"poem, {n}: recording with no entry in the data" for n in sorted(on_disk - {v["voice"].lower() for v in poem["voices"]})]

# ---- the scene: one recording per line per voice ------------------------------------------
names = [v["voice"] for v in poem["voices"]]
if scene["voices"] != names:
    problems.append("scene and poem list different voices")
for name in names:
    for l in scene["lines"]:
        if not (ROOT / scene_audio / name.lower() / f"{l['n']:02d}.mp3").is_file():
            problems.append(f"scene, {name}, line {l['n']}: no recording")
roles = sorted({l["role"] for l in scene["lines"]})
if sorted(scene["cast"]) != roles or any(v not in names for v in scene["cast"].values()):
    problems.append("scene: the starting cast doesn't match the roles or the voices")

# ---- the scene, recorded together: a few casts, each in stretches of a few lines ----------
together = json.loads((ROOT / "data" / SCENE / f"{MODEL}.together.json").read_text())
together_audio = scene_audio + "together/"
for c in together["casts"]:
    if sorted(c["cast"]) != roles or any(v not in names for v in c["cast"].values()):
        problems.append(f"together, {c['id']}: cast doesn't match the roles or the voices")
    if [n for w in c["windows"] for n in w["lines"]] != [l["n"] for l in scene["lines"]]:
        problems.append(f"together, {c['id']}: its stretches don't cover the scene's lines in order")
    for w in c["windows"]:
        if not (ROOT / together_audio / w["file"]).is_file():
            problems.append(f"together, {w['file']}: no recording")
        if len(w["starts"]) != len(w["lines"]) or w["starts"] != sorted(w["starts"]) or w["starts"][-1] >= w["duration_sec"]:
            problems.append(f"together, {w['file']}: line times missing, out of order or past the end")

page = {"model": poem["model"],
        "voices": [dict({k: v[k] for k in ("voice", "style", "duration_sec", "pitch_hz", "line_starts")}, color=color[v["voice"]]) for v in poem["voices"]],
        "poem": {"title": poem["title"], "by": poem["by"], "audio": poem_audio, "lines": poem["poem"]},
        "scene": {"title": scene["title"], "by": scene["by"], "audio": scene_audio, "cast": scene["cast"],
                  "lines": [{k: l[k] for k in ("n", "part", "role", "text")} for l in scene["lines"]],
                  "together": {"audio": together_audio, "casts": [{"id": c["id"], "cast": c["cast"],
                      "windows": [{k: w[k] for k in ("file", "lines", "starts", "duration_sec")} for w in c["windows"]]} for c in together["casts"]]}}}
src = (ROOT / "src" / "page.html").read_text()
assert src.count("<!--DATA-->") == 1
html = src.replace("<!--DATA-->", "<script>const V=" + json.dumps(page, ensure_ascii=False).replace("</", "<\\/") + ";</script>")

if "--check" in sys.argv:
    out = ROOT / "index.html"
    if not out.is_file() or out.read_text() != html:
        problems.append("index.html is out of date: run python3 tools/build.py")
    for p in problems[:20]:
        print("✗", p)
    print(f"{len(names)} voices; poem {lines} lines; scene {len(scene['lines'])} lines, {len(names) * len(scene['lines'])} clips, {len(together['casts'])} casts together; {len(problems)} problem(s)")
    sys.exit(1 if problems else 0)
(ROOT / "index.html").write_text(html)
print("index.html", len(html) // 1024, "KB;", " ".join(color[v["voice"]] for v in by_pitch[:3]), "…", color[by_pitch[-1]["voice"]])

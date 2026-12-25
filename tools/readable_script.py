"""Write a script the owner can read from the film file. python tools/readable_script.py <script.film.txt> <out.md> "Title" """
import importlib.util, sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("v", Path(__file__).resolve().parents[1] / "studio/scene3d/film/voice.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
src, out, title = sys.argv[1:4]
o, ch = [f"# {title}", "", f"The script to read. Made from `{Path(src).name}`, which also holds the shots, the pauses and the sources."], None
for b in V.parse(Path(src).read_text(encoding="utf-8")):
    if b["chapter"] != ch: ch = b["chapter"]; o += ["", f"## {ch}"]
    o += ["", " ".join(l["text"] or f"*({l['hold']:.0f} seconds with no words)*" for l in b["lines"])]
Path(out).write_text("\n".join(o) + "\n", encoding="utf-8")

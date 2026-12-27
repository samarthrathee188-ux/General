#!/usr/bin/env python3
"""The table read: a finished script.md spoken from beginning to end, before anything is drawn.

    python studio/tableread.py scripts/<slug>/script.md <kokoro.onnx> <voices.bin> <out folder> [--jobs 3]

It uses the voice marks, the silences and film/say.json, so it sounds as the film will. Writes read.mp3 and timing.json, and the
same .film.txt that the production prompt turns into shots. Then run studio/voicecheck.py on the folder.
"""
from __future__ import annotations
import argparse, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def to_film(raw: str) -> str:
    """script.md without its story marks and notes, in the format voice.py speaks. One set a chapter, for now."""
    out, n = [], 0
    for line in raw.splitlines():
        x = line.strip()
        if x.startswith("== "):
            n += 1; out += ["", x, f"@ scene{n}"]; continue
        if not x or x[0] in "#>" or re.match(r"\[(?:turn|open|close)\b", x):
            continue
        m = re.fullmatch(r"\[hold ([\d.]+)\]", x)
        if m:
            out.append(f"~ {m[1]} [cam=hold]"); continue
        ids = re.findall(r"\{([^}]*)\}", x); x = re.sub(r"\s*\{[^}]*\}", "", x)
        x = x if x.startswith("[") else "[gap=.4] " + x
        out.append(x + (" {" + " ".join(ids) + "}" if ids else ""))
    return "\n".join(out).strip() + "\n"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script"); ap.add_argument("model"); ap.add_argument("voices"); ap.add_argument("out"); ap.add_argument("--jobs", type=int, default=3); a = ap.parse_args(argv)
    p, d = Path(a.script), Path(a.out); d.mkdir(parents=True, exist_ok=True); f = d / f"{p.parent.name}.film.txt"
    f.write_text(to_film(p.read_text(encoding="utf-8")), encoding="utf-8"); say = p.parent / "film" / "say.json"
    if say.is_file():
        shutil.copy(say, d / "say.json")
    subprocess.run([sys.executable, str(HERE / "scene3d/film/voice.py"), str(f), a.model, a.voices, str(d), "--jobs", str(a.jobs)], check=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(d / "vo.wav"), "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-b:a", "128k", str(d / "read.mp3")], check=True)
    print(d / "read.mp3"); return 0


if __name__ == "__main__":
    raise SystemExit(main())

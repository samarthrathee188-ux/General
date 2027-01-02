#!/usr/bin/env python3
"""The words of a script.md without marks, pictures and sources, for the owner to read on a phone.

    python studio/readcopy.py scripts/<slug>/script.md > scripts/<slug>/script-to-read.md
"""
from __future__ import annotations
import re, sys
from pathlib import Path


def plain(raw: str) -> str:
    out = []
    for x in map(str.strip, raw.splitlines()):
        if not x or x[0] == ">" or re.match(r"\[(turn|open|close)\b", x):
            continue
        if x.startswith("== "):
            x = "## " + x[3:]
        elif x.startswith("[hold"):
            x = "*(silence)*"
        elif not x.startswith("# "):
            x = re.sub(r"\s*\{[^}]*\}", "", re.sub(r"^\[[^\]]*\]\s*", "", x))
            x = re.sub(r"\s*\|\s*", " ", re.sub(r"\*([^*]+)\*", r"\1", x))
        out.append(x)
    return "\n\n".join(out) + "\n"


if __name__ == "__main__":
    sys.stdout.write(plain(Path(sys.argv[1]).read_text(encoding="utf-8")))

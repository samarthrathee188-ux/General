#!/usr/bin/env python3
"""Listens to every line the narrator speaks and says which ones to hear again.

    python studio/voicecheck.py <data folder>        # the folder with timing.json and vo.wav

A speech recogniser writes down what it hears and the words are compared with the script. It catches swallowed words, wrong
words and names it cannot make out. It does not judge beauty, and it stumbles on names people stumble on too: hear those once
yourself, and put a spelling that sounds right in say.json. Needs faster-whisper; the model is fetched the first time.
"""
from __future__ import annotations
import argparse, json, re, sys
from difflib import SequenceMatcher
from pathlib import Path

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()


def spoken(n: int) -> str:
    """A number the way the script writes it, so that 1872 and eighteen seventy-two are the same words."""
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + (" " + ONES[n % 10] if n % 10 else "")
    if 1100 <= n < 2000: return spoken(n // 100) + " " + (spoken(n % 100) if n % 100 >= 10 else "hundred" if n % 100 == 0 else "oh " + ONES[n % 100])
    if n < 1000: return ONES[n // 100] + " hundred" + (" and " + spoken(n % 100) if n % 100 else "")
    if n < 1_000_000: return spoken(n // 1000) + " thousand" + (" " + spoken(n % 1000) if n % 1000 else "")
    return spoken(n // 1_000_000) + " million" + (" " + spoken(n % 1_000_000) if n % 1_000_000 else "")


def bare(t: str) -> list[str]:
    t = re.sub(r"\$(\d[\d,]*)", r"\1 dollars", t.lower().replace("’", "'"))
    t = re.sub(r"\d[\d,]*", lambda m: " " + spoken(int(m[0].replace(",", ""))) + " " if len(m[0]) < 12 else m[0], t)
    return [w for w in re.findall(r"[a-z]+", t.replace("-", " ").replace("'", "").replace("colour", "color").replace("harbour", "harbor").replace("grey", "gray")) if w not in ("and", "a", "the", "oh")]


def compare(said: str, heard: str) -> tuple[float, list[str]]:
    """How much of the line came through, and the words that did not."""
    a, b = bare(said), bare(heard); m = SequenceMatcher(None, a, b, autojunk=False)
    if "".join(a) == "".join(b):
        return 1.0, []
    lost = [" ".join(a[i1:i2]) + (" -> " + " ".join(b[j1:j2]) if j2 > j1 else " (not heard)") for tag, i1, i2, j1, j2 in m.get_opcodes() if tag in ("replace", "delete")]
    return m.ratio(), lost


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data"); ap.add_argument("--model", default="small"); ap.add_argument("--threads", type=int, default=4); a = ap.parse_args(argv)
    import soundfile as sf
    from faster_whisper import WhisperModel
    d = Path(a.data); x, r = sf.read(str(d / "vo.wav"), dtype="float32"); L = [l for b in json.loads((d / "timing.json").read_text())["beats"] for l in b["lines"] if l["text"]]
    assert r == 24000, r
    import numpy as np
    w = WhisperModel(a.model, device="cpu", compute_type="int8", cpu_threads=a.threads); bad = 0
    for l in L:
        y = np.pad(x[int(l["a"] * r):int((l["b"] + .1) * r)], (r // 5, r // 5)); y = np.interp(np.arange(0, len(y), 1.5), np.arange(len(y)), y).astype("float32")
        heard = " ".join(s.text.strip() for s in w.transcribe(y, language="en", beam_size=3, condition_on_previous_text=False)[0]); ok, lost = compare(l["text"], heard)
        if lost:
            bad += 1; print(f"{int(l['a']) // 60}:{l['a'] % 60:04.1f}  {l['text']}\n        {'; '.join(lost)}")
    print(f"\n{len(L) - bad} of {len(L)} lines came through word for word"); return 0


if __name__ == "__main__":
    raise SystemExit(main())

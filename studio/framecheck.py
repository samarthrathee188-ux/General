#!/usr/bin/env python3
"""Does this frame look like a film or like a toy? Four numbers and a list of what to look at.

    python studio/framecheck.py still.jpg [more.jpg ...]          # stills
    python studio/framecheck.py --pair a.jpg b.jpg                # two moments of one shot: how much is alive?

The limits come from the owner's reference videos (27 December 2026): in four out of four, going from the toy version to the
finished one, all four numbers moved the same way. That is a warning light, not a verdict: fog, night and silence may break them.
"""
from __future__ import annotations
import argparse, sys
from pathlib import Path

LIMITS = {"flat": (None, .40), "range": (.50, None), "contrast": (.14, None), "texture": (.012, None), "clipped": (None, .03), "crushed": (None, .45)}
SAY = {"flat": "large areas of nothing: give the wall, sky or floor something to be (surface kind, bump, gobo, haze that drifts)",
       "range": "no real darks or no real lights: a stronger key, less fill, contact shadows",
       "contrast": "every part of the frame is as bright as the next: light the hero, darken what is behind it, add a rim",
       "texture": "smooth as plastic: roughness variation, bump, grain", "clipped": "lights burnt out: lower ex, or the lamp",
       "crushed": "nearly half the frame is black with nothing in it: a rim, a far light, haze behind the figure"}


def measure(im) -> dict:
    """im: height x width x 3, 0 to 1."""
    import numpy as np
    L = im @ np.array([.2126, .7152, .0722]); T = 16; h, w = (n // T * T for n in L.shape)
    t = L[:h, :w].reshape(h // T, T, w // T, T).transpose(0, 2, 1, 3).reshape(-1, T * T); s = t.std(1)
    return {"flat": float((s < .012).mean()), "range": float(np.percentile(L, 95) - np.percentile(L, 5)), "contrast": float(t.mean(1).std()),
            "texture": float(np.median(s)), "clipped": float((im.min(2) > .985).mean()), "crushed": float((L < .02).mean())}


def load(p, width=640):
    import numpy as np
    from PIL import Image
    im = Image.open(p).convert("RGB"); return np.asarray(im.resize((width, round(width * im.height / im.width)))).astype(float) / 255


def faults(m: dict) -> list[str]:
    return [k for k, (lo, hi) in LIMITS.items() if (lo is not None and m[k] < lo) or (hi is not None and m[k] > hi)]


def alive(a, b) -> float:
    """The share of the frame, in tiles, that changed between two moments."""
    import numpy as np
    d = np.abs(a - b).mean(2); T = 16; h, w = (n // T * T for n in d.shape)
    return float((d[:h, :w].reshape(h // T, T, w // T, T).mean((1, 3)) > .02).mean())


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stills", nargs="+"); ap.add_argument("--pair", action="store_true"); a = ap.parse_args(argv); bad = 0
    if a.pair:
        x = alive(load(a.stills[0]), load(a.stills[1])); print(f"{x:.0%} of the frame moved" + ("" if x > .04 else ": this shot is a photograph. What lives in it?")); return int(x <= .04)
    for p in a.stills:
        m = measure(load(p)); f = faults(m); bad += bool(f)
        print(f"{'look' if f else 'ok  '} {Path(p).name:<24}" + "  ".join(f"{k} {v:.3f}{'!' if k in f else ' '}" for k, v in m.items()))
        for k in f:
            print(f"       - {k}: {SAY[k]}")
    return int(bool(bad))


if __name__ == "__main__":
    raise SystemExit(main())

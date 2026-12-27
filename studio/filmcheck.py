#!/usr/bin/env python3
"""Watch a finished film with numbers: where does the picture stop, where does the sound never rest, and what does it look like?

    python studio/filmcheck.py film.mp4 --timing timing.json --sheets out/     # the report, and the film as pages of small frames
    python studio/filmcheck.py film.mp4 --strip 121.6 126 --sheets out/         # one movement, twelve frames, to judge how it moves
    python studio/filmcheck.py film.mp4 --name                                  # the short name of this exact file, for screening.md

About half a minute for a film of 12 minutes; use the phone copy. The limits are ours. They say where to look.
They do not say that a film is good.
"""
from __future__ import annotations
import argparse, hashlib, json, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np

FPS, W, H = 4, 96, 44                 # the picture without its lowest fifth, where the captions change
# Where .60 comes from is in docs/examples/loop-test/README.md, not here: the critic reads this file and must stay blind.
STILL, STILL_S = .60, 2.5             # a shot whose typical quarter second changes less than this (out of 255), for at least so long
HOLD_S = 14.0                         # one shot longer than this deserves a look
QUIET = -45.0                         # dBFS: nothing to hear


def clock(t: float) -> str:
    return f"{int(t // 60)}:{t % 60:04.1f}"


def name(film: Path) -> str:
    h = hashlib.sha256()
    with open(film, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()[:12]


def run(cmd: list[str]) -> subprocess.CompletedProcess:
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", *cmd], capture_output=True)
    if r.returncode:
        raise SystemExit("ffmpeg: " + r.stderr.decode(errors="replace")[-400:])
    return r


def picture(film: Path) -> np.ndarray:
    raw = run(["-v", "error", "-i", str(film), "-an", "-vf", f"fps={FPS},crop=iw:ih*0.8:0:0,scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"]).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)


def sound(film: Path) -> tuple[np.ndarray, dict]:
    """Loudness ten times a second, and the three numbers YouTube and our ears care about."""
    r = run(["-i", str(film), "-vn", "-filter_complex", "[0:a]asplit[a][b];[a]ebur128=peak=true:framelog=quiet,anullsink;[b]aresample=16000,aformat=sample_fmts=flt:channel_layouts=mono[c]", "-map", "[c]", "-f", "f32le", "-"])
    x = np.frombuffer(r.stdout, np.float32); n = len(x) // 1600
    db = 20 * np.log10(np.sqrt((x[:n * 1600].reshape(n, 1600).astype(np.float64) ** 2).mean(1)) + 1e-6)
    t = r.stderr.decode(errors="replace"); g = lambda k: float(re.findall(rf"{k}:\s+(-?[\d.]+)", t)[-1])
    return db, {"lufs": g("I"), "range": g("LRA"), "peak": g("Peak")}


def spans(yes: np.ndarray, rate: float, least: float) -> list[tuple[float, float]]:
    e = np.flatnonzero(np.diff(np.concatenate([[0], yes.astype(np.int8), [0]])))
    return [(a / rate, b / rate) for a, b in zip(e[::2], e[1::2]) if (b - a) / rate >= least]


def cuts(p: np.ndarray) -> list[float]:
    d = np.abs(np.diff(p, axis=0)).mean((1, 2)); out = []
    for i, v in enumerate(d):
        near = np.concatenate([d[max(0, i - 5):i], d[i + 1:i + 6]])
        if v > 9 and v > 3.2 * (np.median(near) + .4):
            out.append((i + 1) / FPS)
    return out


def measure(p: np.ndarray, db: np.ndarray, loud: dict, timing: dict | None = None) -> dict:
    d = np.abs(np.diff(p, axis=0)).mean((1, 2)); c = cuts(p); end = len(p) / FPS
    edges = [0, *c, end]; shots = [b - a for a, b in zip(edges, edges[1:])]
    m = {"seconds": end, **loud, "still": [(a, b) for a, b in zip(edges, edges[1:]) if b - a >= STILL_S and np.median(d[int(a * FPS) + 1:max(int(b * FPS) - 1, int(a * FPS) + 2)]) < STILL], "black": spans(p.mean((1, 2)) < 6, FPS, 1.0),
         "cuts": len(c), "shot": float(np.median(shots)), "long": [(a, b) for a, b in zip(edges, edges[1:]) if b - a > HOLD_S],
         "silent": spans(db < QUIET, 10, .4), "first_sound": float(np.argmax(db > QUIET)) / 10}
    k = np.convolve(10 ** (db / 10), np.ones(30) / 30, "same"); m["loudest"] = float(np.argmax(k)) / 10 / max(end, .1); top = []
    for i in np.argsort(-k):
        if all(abs(i - j) > 60 for j in top): top.append(int(i))
        if len(top) == 5: break
    m["loud5"] = [(i / 10, float(10 * np.log10(k[i] + 1e-12))) for i in top]
    if timing:
        L = [l for b in timing["beats"] for l in b["lines"] if l.get("text")]; gaps = [(x["b"], y["a"]) for x, y in zip(L, L[1:]) if y["a"] - x["b"] >= .9]
        lev = lambda a, b: float(np.median(db[int(a * 10):max(int(b * 10), int(a * 10) + 1)]))
        talk = np.median([lev(l["a"], l["b"]) for l in L]); m["rests"] = [(a, b, lev(a + .2, b - .1) - talk) for a, b in gaps]
        m["wpm"] = sum(len(l["text"].split()) for l in L) / (timing["dur"] / 60); m["opens"] = L[0]["a"]
    return m


def judge(m: dict) -> list[str]:
    s = [f"the picture stands still {clock(a)} to {clock(b)} ({b - a:.0f} s)" for a, b in m["still"]]
    s += [f"black {clock(a)} to {clock(b)}" for a, b in m["black"] if b < m["seconds"] - 2.5]
    s += [f"one shot {clock(a)} to {clock(b)} ({b - a:.0f} s): does something new happen inside it?" for a, b in m["long"]]
    if abs(m["lufs"] + 14) > 1: s.append(f"loudness {m['lufs']} LUFS; -14 is wanted")
    if m["peak"] > -.5: s.append(f"true peak {m['peak']} dB; -1 is wanted")
    if m["range"] < 5: s.append(f"loudness range {m['range']} LU: loud and quiet passages are nearly the same. 5 to 9 is usual for a film with an arc")
    if m["first_sound"] > .5: s.append(f"nothing to hear for the first {m['first_sound']:.1f} s")
    if m["loudest"] < .15: s.append(f"the loudest moment comes at {m['loudest']:.0%} of the film: everything after it is smaller")
    if "rests" in m:
        if not any(x < -18 for *_, x in m["rests"]): s.append("the sound never really stops: no pause between lines falls 18 dB under the voice")
        if m["opens"] > 2: s.append(f"nobody speaks for the first {m['opens']:.1f} s")
    return s


def pages(film: Path, out: Path, every: float, a: float | None = None, b: float | None = None) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True); strip = a is not None
    if strip:
        run(["-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(film), "-vf", f"fps={12 / (b - a):.5f},scale=480:-2,tile=4x3:padding=6", "-frames:v", "1", str(out / f"strip-{a:.0f}.jpg")])
        return [out / f"strip-{a:.0f}.jpg"]
    stamp = f"drawtext=text='%{{pts\\:hms}}':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.7"
    run(["-v", "error", "-y", "-i", str(film), "-an", "-vf", f"fps=1/{every},scale=384:-2,{stamp},tile=5x6:padding=4", "-q:v", "4", str(out / "page-%02d.jpg")])
    return sorted(out.glob("page-*.jpg"))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("film", type=Path); ap.add_argument("--timing", type=Path); ap.add_argument("--sheets", type=Path); ap.add_argument("--every", type=float, default=3)
    ap.add_argument("--strip", nargs=2, type=float); ap.add_argument("--name", action="store_true"); ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.name: print(name(a.film)); return 0
    if a.strip: print(*pages(a.film, a.sheets or Path("."), 0, *a.strip), sep="\n"); return 0
    with ThreadPoolExecutor(3) as ex:
        p, s, g = ex.submit(picture, a.film), ex.submit(sound, a.film), ex.submit(pages, a.film, a.sheets, a.every) if a.sheets else None
        m = measure(p.result(), *s.result(), json.loads(a.timing.read_text()) if a.timing else None); shown = g.result() if g else []
    if a.json: print(json.dumps(m)); return 0
    print(f"{a.film.name}  {clock(m['seconds'])}  about {m['cuts']} cuts (fades and hands before the lens can count too), median shot {m['shot']:.1f} s  |  {m['lufs']} LUFS, range {m['range']} LU, peak {m['peak']} dB, loudest at {m['loudest']:.0%}" + (f"  |  {m['wpm']:.0f} words a minute, {len(m['rests'])} pauses" if "wpm" in m else ""))
    print("loudest places: " + ", ".join(f"{clock(t)} ({v:.1f} dB)" for t, v in m["loud5"]))
    bad = judge(m); print(*(f"LOOK {b}" for b in bad), sep="\n") if bad else print("ok   nothing the numbers can see")
    print(*shown, sep="\n"); return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

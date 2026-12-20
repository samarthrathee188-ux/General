#!/usr/bin/env python3
"""Build a long-form documentary from a .film.md script.

  python film.py check   script.film.md
  python film.py narrate script.film.md --voice ~/varnish/voices/en_US-lessac-medium.onnx
  python film.py build   script.film.md --voice ... --out out/diamond-crash.mp4

check    parses the script, counts words, estimates length, and names every
         missing image before anything is rendered.
narrate  generates the narration only and reports the real running time.
build    narration, visuals, concat, mux, SRT, chapters and description.

Re-running build reuses narration and beat parts that are already there, so
a changed paragraph costs one beat, not the whole film. --fresh ignores them.
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from studio.film import (  # noqa: E402
    FilmSpec,
    ScriptError,
    apply_music,
    beat_duration,
    build_audio,
    check,
    load,
    mux,
    preflight,
    render_beat,
    slideshow_warnings,
    speak,
    timeline,
    write_sidecars,
)
from studio.film.build import _concat, gfx_sound_times  # noqa: E402
from studio.film.captions import from_script  # noqa: E402
from studio.film.narrate import Track, wav_seconds  # noqa: E402


def _mmss(sec: float) -> str:
    return f"{int(sec // 60)}:{int(sec % 60):02d}"


def _load(path: str):
    try:
        return load(path)
    except ScriptError as e:
        raise SystemExit(f"script error: {e}")


def _split_warnings(items):
    """preflight lines starting 'warning:' are shown but never block a build."""
    return ([i for i in items if not i.startswith("warning:")],
            [i for i in items if i.startswith("warning:")])


def cmd_check(a) -> int:
    script = _load(a.script)
    root = Path(a.script).resolve().parent
    problems = check(script, root) + preflight()
    problems, warns = _split_warnings(problems)
    warns += [f"warning: {w}" for w in slideshow_warnings(script)]
    for w in warns:
        print(f"  ! {w}")

    print(f"{script.title}")
    print(f"  beats      {len(script.beats)}")
    print(f"  words      {script.words:,}")
    print(f"  estimate   ~{script.estimated_minutes:.1f} min at {FilmSpec().wpm:g} wpm (measured)")
    print(f"  chapters   {len(script.chapters())}")
    for c in script.chapters():
        print(f"             - {c}")

    kinds = {}
    for b in script.beats:
        kinds[b.kind] = kinds.get(b.kind, 0) + 1
    print(f"  visuals    " + ", ".join(f"{v} {k}" for k, v in sorted(kinds.items())))

    if script.estimated_minutes < 8:
        print("\n  ! under 8 minutes. The measured winners in this lane run 8-12.")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for p in problems:
            print(f"  X {p}")
        return 1
    print("\nNo problems. Ready to build.")
    return 0


def _part_sig(b, tr, root: Path, spec) -> str:
    """What a rendered still part depends on. Keyed by content so an edited
    card, a replaced image or a changed narration length re-renders that beat
    and nothing else; the part file alone only says a beat with this number
    was once rendered."""
    h = hashlib.sha1()
    h.update(repr((b.kind, b.value, round(beat_duration(tr, spec), 3), spec.width,
                   spec.height, spec.fps, spec.zoom, spec.crf, spec.preset)).encode())
    if b.kind == "img":
        f = (root / b.value)
        if f.exists():
            st = f.stat()
            h.update(f"{st.st_size}:{st.st_mtime_ns}".encode())
    return h.hexdigest()


def _narrate(script, root: Path, work: Path, voice: str, python: str | None,
             fresh: bool, quiet: bool) -> list[Track | None]:
    tracks: list[Track | None] = []
    t0 = time.time()
    for b in script.beats:
        if not b.text:
            tracks.append(None)
            continue
        wav = work / f"vo_{b.index:03d}.wav"
        # Reuse only if the text that made this file is the text now: the cache
        # is keyed by beat number, so an edit or an inserted beat would
        # otherwise be narrated with the old words, silently.
        said = wav.with_suffix(".txt")
        same = said.exists() and said.read_text(encoding="utf-8") == " ".join(b.text.split())
        if wav.exists() and same and not fresh:
            tracks.append(Track(path=wav, seconds=wav_seconds(wav), words=b.words))
        else:
            tracks.append(speak(b.text, wav, voice, python=python))
        if not quiet:
            t = tracks[-1]
            print(f"  [{b.index:3d}] {b.kind:<5} {t.seconds:6.1f}s  {t.wpm:5.0f} wpm")
    if not quiet:
        spoken = sum(t.seconds for t in tracks if t)
        print(f"  narration {_mmss(spoken)} generated in {time.time() - t0:.0f}s")
    return tracks


def cmd_narrate(a) -> int:
    script = _load(a.script)
    root = Path(a.script).resolve().parent
    work = Path(a.work or root / ".film")
    work.mkdir(parents=True, exist_ok=True)
    tracks = _narrate(script, root, work, a.voice, a.python, a.fresh, quiet=False)

    total = sum(beat_duration(t, FilmSpec()) for t in tracks)
    print(f"\n  film length {_mmss(total)}  ({total / 60:.1f} min)")
    slow = [(b.index, t.wpm) for b, t in zip(script.beats, tracks) if t and t.wpm < 110]
    if slow:
        print(f"  ! {len(slow)} beat(s) under 110 wpm - likely a long number or an abbreviation "
              f"the voice is spelling out: {slow[:5]}")
    return 0


def cmd_build(a) -> int:
    script = _load(a.script)
    root = Path(a.script).resolve().parent
    problems, warns = _split_warnings(check(script, root) + preflight())
    for w in warns:
        print(f"  ! {w}")
    if problems:
        print("Refusing to build:")
        for p in problems:
            print(f"  X {p}")
        return 1

    work = Path(a.work or root / ".film")
    if a.fresh and work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True, exist_ok=True)
    spec = FilmSpec(zoom=a.zoom, crf=a.crf, preset=a.preset,
                    music=Path(a.music).expanduser() if a.music else None)
    started = time.time()

    print(f"{script.title}\n\n[1/5] narration")
    tracks = _narrate(script, root, work, a.voice, a.python, a.fresh, quiet=a.quiet)

    print("\n[2/5] visuals")
    parts = []
    t0 = time.time()
    for b, tr in zip(script.beats, tracks):
        part = work / f"part_{b.index:03d}.mp4"
        sig_file = part.with_suffix(".sig")
        sig = _part_sig(b, tr, root, spec)
        if (not part.exists() or a.fresh or b.kind in ("gfx", "clip")   # these have their own caches
                or not sig_file.exists() or sig_file.read_text() != sig):
            render_beat(b, tr, root, work, spec)
            sig_file.write_text(sig)
        parts.append(part)
        if not a.quiet:
            print(f"  [{b.index:3d}] {beat_duration(tr, spec):6.1f}s  {b.kind}")
    print(f"  {len(parts)} beats in {time.time() - t0:.0f}s")

    rows = timeline(script.beats, tracks, spec)

    print("\n[3/5] assemble")
    video = _concat(parts, work / "video.mp4", work, "video_list")
    audio = build_audio(tracks, work, spec)
    out = Path(a.out or root / "out" / "film.mp4")
    gfx_at = gfx_sound_times(script.beats, rows, root, spec)
    audio, normalise = apply_music(audio, spec, work, gfx_at)
    mux(video, audio, out, spec, normalise=normalise)
    size = out.stat().st_size / 1e6
    total = sum(r["duration"] for r in rows)
    print(f"  {out}  {_mmss(total)}  {size:.0f} MB")

    print("\n[4/5] captions")
    srt = None if a.no_srt else from_script(
        script.beats, rows, out.with_suffix(".srt"), lead_out=spec.tail)
    print(f"  {srt}" if srt else "  skipped")

    print("\n[5/5] chapters and description")
    info = write_sidecars(script, rows, out.parent, total)
    for stamp, name in info["chapters"]:
        print(f"  {stamp}  {name}")

    took = time.time() - started
    print(f"\nDone in {took / 60:.1f} min  ({total / took:.1f}x realtime)")
    print(f"  video        {out}")
    print(f"  captions     {out.with_suffix('.srt')}")
    print(f"  description  {out.parent / 'description.txt'}")
    print("\nWatch it on a phone before you upload. Sound off, then on.")
    return 0


def cmd_pick_rect(a) -> int:
    from studio.film.pickrect import run_picker
    if not Path(a.image).is_file():
        print(f"X image not found - {a.image}")
        return 1
    try:
        return run_picker(a.image, a.label)
    except Exception as e:   # no display, or tkinter missing
        print(f"X could not open the picker: {e}")
        return 1


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="film", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def shared(s, voice=True):
        s.add_argument("script")
        s.add_argument("--work", default=None, help="scratch dir (default <script>/.film)")
        if voice:
            s.add_argument("--voice", required=True, help="path to the piper .onnx model")
            s.add_argument("--python", default=sys.executable,
                           help="python that has piper installed")
            s.add_argument("--fresh", action="store_true", help="ignore cached work")

    s = sub.add_parser("check", help="validate the script, render nothing")
    s.add_argument("script")
    s.set_defaults(func=cmd_check)

    s = sub.add_parser("narrate", help="generate narration only")
    shared(s)
    s.set_defaults(func=cmd_narrate)

    s = sub.add_parser("build", help="build the whole film")
    shared(s)
    s.add_argument("--out", default=None)
    s.add_argument("--zoom", type=float, default=1.10)
    s.add_argument("--crf", type=int, default=20)
    s.add_argument("--preset", default="veryfast")
    s.add_argument("--no-srt", action="store_true")
    s.add_argument("--music", default=None,
                   help="a music bed (looped, ducked under the narration); omit for none")
    s.add_argument("--quiet", action="store_true")
    s.set_defaults(func=cmd_build)

    s = sub.add_parser("pick-rect",
                       help="drag a rectangle on a page image; prints a ready [gfx: doc] line")
    s.add_argument("image")
    s.add_argument("--label", default=None)
    s.set_defaults(func=cmd_pick_rect)

    a = p.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())

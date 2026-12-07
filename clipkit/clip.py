#!/usr/bin/env python3
"""clipkit CLI.

  python clip.py scan  source.mp4                  # transcribe + rank moments
  python clip.py cut   source.mp4 --moment 3       # render a shortlisted moment
  python clip.py cut   source.mp4 --start 612 --end 645 --reframe blur
  python clip.py batch source.mp4 --top 5          # render the top N moments
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from clipkit import (
    CaptionStyle,
    ClipSpec,
    find_moments,
    render,
    transcribe,
    words_in_range,
    write_ass,
)


def _moments_path(source: Path) -> Path:
    return source.with_suffix(".moments.json")


def cmd_scan(args: argparse.Namespace) -> int:
    source = Path(args.source)
    t0 = time.time()
    segments = transcribe(source, model_size=args.model)
    t_tx = time.time() - t0

    moments = find_moments(
        segments, min_len=args.min_len, max_len=args.max_len, top_k=args.top
    )
    _moments_path(source).write_text(
        json.dumps([m.__dict__ for m in moments], indent=1)
    )

    print(f"transcribed in {t_tx:.1f}s  ({len(segments)} segments)")
    print(f"{len(moments)} candidate moments -> {_moments_path(source).name}\n")
    for i, m in enumerate(moments):
        why = ", ".join(m.reasons) or "-"
        print(f"[{i:2d}] {m.start:8.2f} -> {m.end:8.2f}  ({m.duration:4.1f}s)  score {m.score:5.2f}  {why}")
        print(f"     {m.text[:150]}{'...' if len(m.text) > 150 else ''}\n")
    return 0


def _resolve_window(args: argparse.Namespace, source: Path) -> tuple[float, float]:
    if args.start is not None and args.end is not None:
        return float(args.start), float(args.end)
    if args.moment is None:
        raise SystemExit("give --moment N, or both --start and --end")
    mpath = _moments_path(source)
    if not mpath.exists():
        raise SystemExit(f"no {mpath.name}; run `scan` first")
    moments = json.loads(mpath.read_text())
    if args.moment >= len(moments):
        raise SystemExit(f"--moment {args.moment} out of range (0..{len(moments) - 1})")
    m = moments[args.moment]
    return float(m["start"]), float(m["end"])


def _render_one(
    source: Path, start: float, end: float, out: Path, args: argparse.Namespace
) -> float:
    out.parent.mkdir(parents=True, exist_ok=True)
    segments = transcribe(source, model_size=args.model)
    words = words_in_range(segments, start, end)

    ass = None
    if words and not args.no_captions:
        style = CaptionStyle(
            size=args.caption_size,
            words_per_card=args.words_per_card,
            margin_v=args.caption_margin,
        )
        ass = write_ass(words, out.with_suffix(".ass"), style=style)

    spec = ClipSpec(
        source=source,
        start=start,
        end=end,
        out=out,
        ass=ass,
        reframe=args.reframe,
        focus_x=args.focus,
        zoom=args.zoom,
        speed=args.speed,
        crf=args.crf,
        preset=args.preset,
        bottom=Path(args.bottom) if args.bottom else None,
    )
    t0 = time.time()
    render(spec)
    took = time.time() - t0
    if ass and not args.keep_ass:
        ass.unlink(missing_ok=True)
    return took


def cmd_cut(args: argparse.Namespace) -> int:
    source = Path(args.source)
    start, end = _resolve_window(args, source)
    out = Path(args.out) if args.out else Path("out") / f"{source.stem}_{int(start)}.mp4"
    took = _render_one(source, start, end, out, args)
    size_mb = out.stat().st_size / 1e6
    clip_len = end - start
    print(f"{out}  {clip_len:.1f}s clip  {size_mb:.1f} MB  rendered in {took:.1f}s "
          f"({took / clip_len:.2f}x realtime)")
    return 0


def cmd_batch(args: argparse.Namespace) -> int:
    source = Path(args.source)
    mpath = _moments_path(source)
    if not mpath.exists():
        raise SystemExit(f"no {mpath.name}; run `scan` first")
    moments = json.loads(mpath.read_text())[: args.top]
    outdir = Path(args.out) if args.out else Path("out")
    total = 0.0
    for i, m in enumerate(moments):
        out = outdir / f"{source.stem}_{i:02d}.mp4"
        took = _render_one(source, float(m["start"]), float(m["end"]), out, args)
        total += took
        print(f"[{i:2d}] {out.name}  {m['end'] - m['start']:.1f}s  {took:.1f}s")
    print(f"\n{len(moments)} clips in {total:.1f}s ({total / 60:.1f} min)")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="clip", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def common(sp):
        sp.add_argument("source")
        sp.add_argument("--model", default="small",
                        choices=["tiny", "base", "small", "medium"],
                        help="whisper size; small is the laptop sweet spot")

    def render_opts(sp):
        sp.add_argument("--reframe", default="crop", choices=["crop", "blur", "stack"])
        sp.add_argument("--focus", type=float, default=0.5,
                        help="horizontal crop focus, 0.0 left .. 1.0 right")
        sp.add_argument("--zoom", type=float, default=1.08, help="1.0 disables push-in")
        sp.add_argument("--speed", type=float, default=1.0)
        sp.add_argument("--crf", type=int, default=20)
        sp.add_argument("--preset", default="veryfast")
        sp.add_argument("--bottom", default=None, help="filler video for --reframe stack")
        sp.add_argument("--no-captions", action="store_true")
        sp.add_argument("--keep-ass", action="store_true")
        sp.add_argument("--caption-size", type=int, default=74)
        sp.add_argument("--words-per-card", type=int, default=3)
        sp.add_argument("--caption-margin", type=int, default=520)
        sp.add_argument("--out", default=None)

    sp = sub.add_parser("scan", help="transcribe and rank candidate moments")
    common(sp)
    sp.add_argument("--min-len", type=float, default=18.0)
    sp.add_argument("--max-len", type=float, default=55.0)
    sp.add_argument("--top", type=int, default=20)
    sp.set_defaults(func=cmd_scan)

    sp = sub.add_parser("cut", help="render one clip")
    common(sp)
    render_opts(sp)
    sp.add_argument("--moment", type=int, default=None)
    sp.add_argument("--start", type=float, default=None)
    sp.add_argument("--end", type=float, default=None)
    sp.set_defaults(func=cmd_cut)

    sp = sub.add_parser("batch", help="render the top N shortlisted moments")
    common(sp)
    render_opts(sp)
    sp.add_argument("--top", type=int, default=5)
    sp.set_defaults(func=cmd_batch)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())

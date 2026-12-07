"""Cut, reframe, animate and burn captions in a single ffmpeg pass.

One pass matters: every extra encode on a laptop without a GPU costs roughly
as much again in wall-clock time. Everything here is built as one filter
chain so the source is decoded once and encoded once.
"""

from __future__ import annotations

import json
import shlex
import subprocess
from dataclasses import dataclass
from pathlib import Path


class RenderError(RuntimeError):
    pass


@dataclass
class ClipSpec:
    source: Path
    start: float
    end: float
    out: Path
    ass: Path | None = None
    width: int = 1080
    height: int = 1920
    fps: int = 30
    # "crop"  - fill the frame, cutting the sides (best for a single speaker)
    # "blur"  - source centred over a blurred fill (keeps the whole 16:9 frame)
    # "stack" - source on top, space beneath for a B-roll/game-play strip
    reframe: str = "crop"
    # Horizontal focus as a fraction of the source width: 0.5 is centre.
    focus_x: float = 0.5
    zoom: float = 1.08          # slow push-in over the clip; 1.0 disables
    speed: float = 1.0          # 1.03-1.08 lifts retention a little
    crf: int = 20
    preset: str = "veryfast"
    loudnorm: bool = True
    bottom: Path | None = None  # filler video for reframe="stack"


def probe(path: str | Path) -> dict:
    cmd = [
        "ffprobe", "-v", "error", "-print_format", "json",
        "-show_streams", "-show_format", str(path),
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RenderError(f"ffprobe failed: {res.stderr.strip()}")
    return json.loads(res.stdout)


def duration(path: str | Path) -> float:
    return float(probe(path)["format"]["duration"])


def _video_chain(spec: ClipSpec) -> str:
    w, h = spec.width, spec.height
    steps: list[str] = []

    if spec.reframe == "blur":
        # Handled in build_command via a filter_complex with two branches.
        raise AssertionError("blur is built in build_command")

    if spec.reframe == "stack":
        top_h = int(h * 0.62) // 2 * 2
        steps.append(f"scale={w}:-2")
        steps.append(f"crop={w}:min(ih\\,{top_h})")
        steps.append(f"pad={w}:{top_h}:0:(oh-ih)/2:black")
    else:
        # Scale so the frame is covered, then crop to the focus point.
        steps.append(f"scale={w}:{h}:force_original_aspect_ratio=increase")
        x = f"(iw-{w})*{spec.focus_x:.3f}"
        steps.append(f"crop={w}:{h}:{x}:(ih-{h})/2")

    if spec.zoom and spec.zoom > 1.0:
        # zoompan drives the push-in. d=1 means "one output frame per input
        # frame", so the clip length is unchanged.
        per_frame = (spec.zoom - 1.0) / max(1, int(spec.fps * (spec.end - spec.start)))
        steps.append(
            f"zoompan=z='min(zoom+{per_frame:.6f},{spec.zoom})':d=1"
            f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            f":s={w}x{h}:fps={spec.fps}"
        )
    else:
        steps.append(f"fps={spec.fps}")

    if spec.speed and abs(spec.speed - 1.0) > 1e-3:
        steps.append(f"setpts=PTS/{spec.speed:.4f}")

    if spec.ass:
        steps.append(f"subtitles={shlex.quote(str(spec.ass))}")

    steps.append("format=yuv420p")
    return ",".join(steps)


def _audio_chain(spec: ClipSpec) -> str:
    steps: list[str] = []
    if spec.speed and abs(spec.speed - 1.0) > 1e-3:
        # atempo only accepts 0.5-2.0 per instance; our range is well inside.
        steps.append(f"atempo={spec.speed:.4f}")
    if spec.loudnorm:
        # -14 LUFS integrated is the level the social apps normalise toward.
        steps.append("loudnorm=I=-14:TP=-1.5:LRA=11")
    steps.append("aresample=48000")
    return ",".join(steps)


def build_command(spec: ClipSpec) -> list[str]:
    dur = spec.end - spec.start
    if dur <= 0:
        raise RenderError("clip end must be after start")

    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    # -ss before -i seeks by keyframe (fast); -t after sets the length.
    cmd += ["-ss", f"{spec.start:.3f}", "-t", f"{dur:.3f}", "-i", str(spec.source)]

    if spec.reframe == "stack":
        if not spec.bottom:
            raise RenderError('reframe="stack" needs a bottom video')
        cmd += ["-stream_loop", "-1", "-t", f"{dur:.3f}", "-i", str(spec.bottom)]

    if spec.reframe == "blur":
        w, h = spec.width, spec.height
        sub = f",subtitles={shlex.quote(str(spec.ass))}" if spec.ass else ""
        speed = f",setpts=PTS/{spec.speed:.4f}" if abs(spec.speed - 1.0) > 1e-3 else ""
        fc = (
            f"[0:v]split=2[bg][fg];"
            f"[bg]scale={w}:{h}:force_original_aspect_ratio=increase,"
            f"crop={w}:{h},gblur=sigma=28,eq=brightness=-0.09[bgb];"
            f"[fg]scale={w}:-2[fgs];"
            f"[bgb][fgs]overlay=(W-w)/2:(H-h)/2,fps={spec.fps}{speed}{sub},"
            f"format=yuv420p[v]"
        )
        cmd += ["-filter_complex", fc, "-map", "[v]"]
    elif spec.reframe == "stack":
        w = spec.width
        top_h = int(spec.height * 0.62) // 2 * 2
        bot_h = spec.height - top_h
        sub = f",subtitles={shlex.quote(str(spec.ass))}" if spec.ass else ""
        fc = (
            f"[0:v]scale={w}:-2,crop={w}:min(ih\\,{top_h}),"
            f"pad={w}:{top_h}:0:(oh-ih)/2:black[top];"
            f"[1:v]scale={w}:{bot_h}:force_original_aspect_ratio=increase,"
            f"crop={w}:{bot_h}[bot];"
            f"[top][bot]vstack=inputs=2,fps={spec.fps}{sub},format=yuv420p[v]"
        )
        cmd += ["-filter_complex", fc, "-map", "[v]", "-map", "0:a?"]
    else:
        cmd += ["-vf", _video_chain(spec)]

    cmd += ["-af", _audio_chain(spec)]
    cmd += [
        "-c:v", "libx264", "-preset", spec.preset, "-crf", str(spec.crf),
        "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-g", str(spec.fps * 2), "-movflags", "+faststart",
        "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
        str(spec.out),
    ]
    return cmd


def render(spec: ClipSpec) -> Path:
    spec.out.parent.mkdir(parents=True, exist_ok=True)
    cmd = build_command(spec)
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RenderError(
            "ffmpeg failed\n" + " ".join(shlex.quote(c) for c in cmd) + "\n" + res.stderr[-2500:]
        )
    if not spec.out.exists() or spec.out.stat().st_size == 0:
        raise RenderError("ffmpeg produced no output")
    return spec.out

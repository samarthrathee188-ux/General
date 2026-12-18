"""Assemble beats into a finished 1080p film.

Each beat is rendered to its own short MP4 at identical settings, then the
parts are concatenated with the concat demuxer and copied rather than
re-encoded. One giant filter_complex over forty zoompan inputs is where this
falls over on a laptop: memory climbs and a single bad frame loses the whole
render. Per-beat parts also mean a re-run only redoes what changed.
"""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path

from . import cards, graphics
from .cards import FONTS
from .cards import render as render_card
from .graphics import GraphicError, beat_spec, render_graphic
from .music import bed
from .narrate import Track, wav_seconds
from .script import MEASURED_WPM


class BuildError(RuntimeError):
    pass


@dataclass
class FilmSpec:
    width: int = 1920
    height: int = 1080
    fps: int = 30
    crf: int = 20
    preset: str = "veryfast"
    zoom: float = 1.10          # push-in across a still; 1.0 disables
    card_hold: float = 3.0      # seconds a silent card holds
    tail: float = 0.35          # breath added after each beat's narration
    wpm: float = MEASURED_WPM   # measured Piper rate; check() estimates with it
    loudness: float = -14.0     # LUFS; the level the platforms normalise to
    music: Path | None = None   # a bed under the narration; None = untouched audio
    notes: list[str] = field(default_factory=list)


def _run(cmd: list[str], what: str) -> None:
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise BuildError(f"{what} failed\n{' '.join(cmd[:14])} ...\n{res.stderr[-2000:]}")


def beat_duration(track: Track | None, spec: FilmSpec) -> float:
    if track is None:
        return spec.card_hold
    return round(track.seconds + spec.tail, 3)


def _probe_video(path: Path) -> dict:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
         "stream=codec_name,pix_fmt,width,height,r_frame_rate", "-of", "json", str(path)],
        capture_output=True, text=True)
    if res.returncode != 0:
        raise BuildError(f"could not probe {path.name}: {res.stderr[-500:]}")
    streams = json.loads(res.stdout).get("streams") or []
    if not streams:
        raise BuildError(f"{path.name} has no video stream")
    return streams[0]


def _verify_part(path: Path, spec: FilmSpec, index: int, what: str = "graphic part") -> None:
    """A part that differs from the film's format breaks `concat -c copy`
    much later and cryptically. Fail here, naming expected and actual."""
    got = _probe_video(path)
    want = {"codec_name": "h264", "pix_fmt": "yuv420p",
            "size": f"{spec.width}x{spec.height}", "fps": f"{spec.fps}/1"}
    have = {"codec_name": got.get("codec_name"), "pix_fmt": got.get("pix_fmt"),
            "size": f"{got.get('width')}x{got.get('height')}",
            "fps": got.get("r_frame_rate")}
    bad = [f"{k}: expected {want[k]}, got {have[k]}" for k in want if want[k] != have[k]]
    if bad:
        raise BuildError(f"beat {index}: {what} does not match the film format - "
                         + "; ".join(bad))


def verify_clip(path: Path, spec: FilmSpec, index: int) -> None:
    """A supplied shot must already be in the film's format; it is the only
    input the build cannot make conform by construction."""
    _verify_part(path, spec, index, what=f"clip {path.name}")


def _gfx_key(gspec: graphics.GraphicSpec) -> str:
    """Everything that changes the picture: the directive, the contents of any
    image it reads (by path AND bytes, so replacing a page in place is seen),
    the exact length, the frame format, and the renderer's own source."""
    h = hashlib.sha1()
    h.update(json.dumps([gspec.component, sorted(gspec.args.items()),
                         f"{gspec.seconds:.3f}", gspec.width, gspec.height, gspec.fps]).encode())
    src = gspec.args.get("src")
    if src:
        try:
            h.update(Path(src).read_bytes())
        except OSError as e:
            raise GraphicError(f"{gspec.component}: cannot read src {src} ({e.strerror})") from e
    # The components draw through cards' palette and font resolver too.
    for mod in (graphics, cards):
        h.update(Path(mod.__file__).read_bytes())
    return h.hexdigest()


def _render_gfx(beat, track, root: Path, work: Path, spec: FilmSpec, out: Path) -> Path:
    try:
        gspec = beat_spec(beat, root, beat_duration(track, spec),
                          spec.width, spec.height, spec.fps)
        gspec.validate()
        key = _gfx_key(gspec)
    except GraphicError as e:
        raise BuildError(f"beat {beat.index}: {e}") from e
    cached = work / f"gfx_{key}.mp4"
    if not cached.exists():
        tmp = work / f"gfx_{key}.partial.mp4"
        try:
            render_graphic(gspec, tmp)
            _verify_part(tmp, spec, beat.index)
        except GraphicError as e:
            tmp.unlink(missing_ok=True)
            raise BuildError(f"beat {beat.index}: {e}") from e
        except BuildError:
            tmp.unlink(missing_ok=True)
            raise
        tmp.replace(cached)
    else:
        _verify_part(cached, spec, beat.index)
    # _concat lists part_NNN.mp4 by name; any other name would be skipped.
    shutil.copyfile(cached, out)
    return out


def _render_clip(beat, track, root: Path, work: Path, spec: FilmSpec, out: Path) -> Path:
    """A supplied shot, trimmed from its start or held on its last frame to
    exactly the beat's length. Never looped. Cached on the resolved path and
    the file's content, so replacing a shot in place re-renders."""
    src = (root / beat.value).resolve()
    if not src.exists():
        raise BuildError(f"beat {beat.index}: clip not found - {beat.value}")
    verify_clip(src, spec, beat.index)
    dur = beat_duration(track, spec)
    frames = max(1, int(round(dur * spec.fps)))
    h = hashlib.sha1()
    h.update(json.dumps([str(src), frames, spec.width, spec.height, spec.fps,
                         spec.crf, spec.preset]).encode())
    h.update(src.read_bytes())
    cached = work / f"clip_{h.hexdigest()}.mp4"
    if not cached.exists():
        tmp = work / f"clip_{h.hexdigest()}.partial.mp4"
        # tpad clones the final frame for longer than the beat could need;
        # -frames:v then cuts to the exact count, so a long clip is trimmed
        # from its start and a short one is held, never looped.
        _run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(src),
            "-vf", f"tpad=stop_mode=clone:stop_duration={dur + 1:.3f},fps={spec.fps},"
                   f"setsar=1,format=yuv420p",
            "-frames:v", str(frames), "-c:v", "libx264", "-preset", spec.preset,
            "-crf", str(spec.crf), "-pix_fmt", "yuv420p", "-g", str(spec.fps * 2),
            "-an", "-f", "mp4", str(tmp),
        ], f"beat {beat.index} clip")
        try:
            _verify_part(tmp, spec, beat.index, what="clip render")
        except BuildError:
            tmp.unlink(missing_ok=True)
            raise
        tmp.replace(cached)
    shutil.copyfile(cached, out)
    return out


def render_beat(
    beat, track: Track | None, root: Path, work: Path, spec: FilmSpec
) -> Path:
    """One beat to a silent MP4 of exactly its narration's length."""
    out = work / f"part_{beat.index:03d}.mp4"
    dur = beat_duration(track, spec)

    if beat.kind == "gfx":
        return _render_gfx(beat, track, root, work, spec, out)
    if beat.kind == "clip":
        return _render_clip(beat, track, root, work, spec, out)
    if beat.kind == "img":
        still = (root / beat.value).resolve()
        if not still.exists():
            raise BuildError(f"beat {beat.index}: image not found - {beat.value}")
    elif beat.kind in ("card", "title"):
        still = render_card(beat.kind, beat.lines, work / f"card_{beat.index:03d}.jpg")
    else:
        raise BuildError(f"beat {beat.index}: unknown beat kind '{beat.kind}'")

    w, h, fps = spec.width, spec.height, spec.fps
    frames = max(1, int(round(dur * fps)))

    if beat.kind == "img" and spec.zoom > 1.0:
        # Scale up first: zoompan samples the source, so a small still
        # shimmers unless it is enlarged before the push-in.
        per = (spec.zoom - 1.0) / frames
        vf = (
            f"scale={w*2}:{h*2}:force_original_aspect_ratio=increase,"
            f"crop={w*2}:{h*2},"
            f"zoompan=z='min(zoom+{per:.7f},{spec.zoom})':d={frames}"
            f":x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={w}x{h}:fps={fps},"
            f"setsar=1,format=yuv420p"
        )
    else:
        vf = (
            f"scale={w}:{h}:force_original_aspect_ratio=increase,"
            f"crop={w}:{h},fps={fps},setsar=1,format=yuv420p"
        )

    _run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-loop", "1", "-t", f"{dur:.3f}", "-i", str(still),
        "-vf", vf, "-frames:v", str(frames),
        "-c:v", "libx264", "-preset", spec.preset, "-crf", str(spec.crf),
        "-pix_fmt", "yuv420p", "-g", str(fps * 2), "-an", str(out),
    ], f"beat {beat.index}")
    return out


def _concat(parts: list[Path], out: Path, work: Path, name: str) -> Path:
    listing = work / f"{name}.txt"
    listing.write_text(
        "".join(f"file '{p.resolve().as_posix()}'\n" for p in parts), encoding="utf-8"
    )
    _run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(listing), "-c", "copy", str(out),
    ], f"concat {name}")
    return out


def build_audio(tracks: list[Track | None], work: Path, spec: FilmSpec) -> Path:
    """One continuous narration track, silence where a card holds."""
    parts: list[Path] = []
    for i, t in enumerate(tracks):
        p = work / f"aud_{i:03d}.wav"
        if t is None:
            _run([
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                "-t", f"{spec.card_hold:.3f}", str(p),
            ], f"silence {i}")
        else:
            _run([
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-i", str(t.path),
                "-af", f"aresample=48000,apad=pad_dur={spec.tail}",
                "-ac", "2", "-t", f"{beat_duration(t, spec):.3f}", str(p),
            ], f"audio {i}")
        parts.append(p)
    return _concat(parts, work / "narration.wav", work, "audio_list")


def apply_music(narration: Path, spec: FilmSpec, work: Path,
                gfx_offsets: list[float]) -> tuple[Path, bool]:
    """Returns (audio to mux, whether mux still has to normalise it).

    Without music this returns the narration untouched and True: the audio
    path is exactly what it was before music existed. With music the bed has
    already been loudness-normalised after the mix, so mux must not do it
    again."""
    if spec.music is None:
        return narration, True
    return bed(narration, Path(spec.music), work / "mixed.wav", spec,
               transients=gfx_offsets), False


def mux(video: Path, audio: Path, out: Path, spec: FilmSpec,
        normalise: bool = True) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    af = ["-af", f"loudnorm=I={spec.loudness}:TP=-1.5:LRA=11,aresample=48000"] \
        if normalise else []
    _run([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(video), "-i", str(audio),
        *af,
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2",
        "-shortest", "-movflags", "+faststart", str(out),
    ], "mux")
    return out


def timeline(beats, tracks: list[Track | None], spec: FilmSpec) -> list[dict]:
    """Where every beat starts, for chapters and for checking the cut."""
    rows, t = [], 0.0
    for b, tr in zip(beats, tracks):
        d = beat_duration(tr, spec)
        rows.append({
            "index": b.index, "kind": b.kind, "chapter": b.chapter,
            "start": round(t, 3), "duration": d, "words": b.words,
        })
        t += d
    return rows


def gfx_sound_times(beats, rows: list[dict], root: Path, spec: FilmSpec) -> list[float]:
    """Where the mix places a transient for each graphic: the frame-exact
    contacts the component reports (the ledger total's landing, each bar top,
    the underline's arrival), offset to the beat's start in the film. A
    component that reports none keeps one transient at its start, as before."""
    out: list[float] = []
    for b, r in zip(beats, rows):
        if r["kind"] != "gfx":
            continue
        try:
            hits = graphics.sound_at(
                beat_spec(b, root, r["duration"], spec.width, spec.height, spec.fps))
        except GraphicError as e:
            raise BuildError(f"beat {b.index}: {e}") from e
        out.extend(round(r["start"] + h, 3) for h in (hits or [0.0]))
    return out


def _stamp(seconds: float) -> str:
    s = max(0, int(seconds))
    return f"{s // 3600}:{(s % 3600) // 60:02d}:{s % 60:02d}" if s >= 3600 \
        else f"{(s % 3600) // 60}:{s % 60:02d}"


def chapter_list(rows: list[dict]) -> list[tuple[str, str]]:
    """YouTube chapters. The first must be at 0:00 or none of them work."""
    out, seen = [], set()
    for r in rows:
        if r["chapter"] and r["chapter"] not in seen:
            seen.add(r["chapter"])
            out.append((_stamp(r["start"]), r["chapter"]))
    if out and out[0][0] != "0:00":
        out.insert(0, ("0:00", "Open"))
    return out


def write_sidecars(script, rows: list[dict], outdir: Path, total: float) -> dict:
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / "timeline.json").write_text(json.dumps(rows, indent=1))

    chapters = chapter_list(rows)
    desc = [script.title, "", "CHAPTERS"]
    desc += [f"{t} {n}" for t, n in chapters]
    desc += ["", "SOURCES", "(paste sources.md here - every figure needs one)", ""]
    desc += ["Narration is synthetic and disclosed on upload.",
             "Not affiliated with any brand or person featured."]
    (outdir / "description.txt").write_text("\n".join(desc), encoding="utf-8")

    return {"chapters": chapters, "minutes": round(total / 60.0, 2)}


def _inter_installed() -> bool:
    return Path(FONTS[0]).exists() or Path(FONTS[1]).exists()


def preflight() -> list[str]:
    problems = []
    if not _inter_installed():
        problems.append(
            "warning: Inter is not installed - cards and graphics fall back to DejaVu, "
            "and the film will look subtly wrong. Install Inter (see docs) first."
        )
    if not shutil.which("ffmpeg"):
        problems.append("ffmpeg not found on PATH")
    else:
        cfg = subprocess.run(["ffmpeg", "-version"], capture_output=True, text=True).stdout
        if "enable-libass" not in cfg:
            problems.append("ffmpeg has no libass - burned captions would fail silently")
    return problems

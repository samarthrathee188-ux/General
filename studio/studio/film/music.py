"""A quiet music bed, ducked under the narration.

Over twenty minutes, silence under a synthetic voice wears. The bed is a
short looped track kept well below the voice, pushed further down by a
sidechain compressor keyed on the narration, with a few synthesised
transients under graphic entrances. `loudnorm` runs last, on the mix: the
master level of a ducked mix is not the level of bare narration, so it has to
be set after the mix exists, then measured.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

SR = 48000

# Where the bed sits before ducking, in LU below the narration. A judgement
# call, not a measurement: loud enough to be heard in gaps, quiet enough that
# 12 dB of further ducking leaves it as texture under the voice.
BED_BELOW_NARRATION_LU = 14.0
# Used when the narration is silent (nothing to key on or to sit under).
BED_FALLBACK_LUFS = -30.0
# How far under the bed a graphic-entrance transient sits.
TRANSIENT_BELOW_BED_DB = 24.0
# Level of a transient file before gain (see transient()).
TRANSIENT_FILE_DB = -20.0
# Ratio used by the compressor; the threshold is placed so the reduction at
# the narration's level is duck_db: reduction = (level - threshold) * (1 - 1/ratio)
RATIO = 20.0
# Crossfade at the loop seam (linear: flat for correlated material, a mild
# 3 dB mid-seam dip for uncorrelated; far better than a tick).
LOOP_CROSSFADE_S = 2.0
# ebur128's floor: anything at or under this is silence, not a level.
SILENCE_LUFS = -69.0
# True-peak ceiling the master is limited to.
PEAK_CEILING_DB = -1.5


class MusicError(RuntimeError):
    pass


def _ffmpeg(args: list[str], what: str) -> subprocess.CompletedProcess:
    res = subprocess.run(["ffmpeg", "-y", "-hide_banner", "-nostats", *args],
                         capture_output=True, text=True)
    if res.returncode != 0:
        raise MusicError(f"{what} failed\n{res.stderr[-1500:]}")
    return res


def seconds(path: Path) -> float:
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    try:
        return float(res.stdout.strip())
    except ValueError:
        raise MusicError(f"could not read the length of {path}: {res.stderr[-300:]}")


def measure_lufs(path: Path) -> float:
    """Integrated loudness (EBU R128), the figure the platforms normalise to.
    ebur128 reports -70.0 for a file with nothing above its absolute gate."""
    res = _ffmpeg(["-i", str(path), "-af", "ebur128=peak=none", "-f", "null", "-"],
                  "loudness measurement")
    tail = res.stderr.split("Summary:")[-1]
    m = re.search(r"I:\s+(-?inf|-?[\d.]+)\s+LUFS", tail)
    if not m:
        raise MusicError(f"no integrated loudness in ffmpeg output for {path}")
    return float(m.group(1))


_TRANSIENTS = {
    # sine at 1.8 kHz, 60 ms, fast decay
    "tick": ("sine=f=1800:r=48000:d=0.06,afade=t=out:st=0.004:d=0.056,volume=8.3dB"),
    # filtered pink noise, 0.6 s, slow rise and fall
    "swell": ("anoisesrc=r=48000:d=0.6:c=pink:a=0.9,lowpass=f=1400,"
              "afade=t=in:d=0.35,afade=t=out:st=0.35:d=0.25,volume=3.9dB"),
}


def transient(kind: str, out: Path) -> Path:
    """A short synthesised sound for a graphic entrance, from ffmpeg's own
    sources: nothing licensed. Written near TRANSIENT_FILE_DB RMS so that
    bed() can place it a known distance under the bed."""
    if kind not in _TRANSIENTS:
        raise ValueError(f"unknown transient '{kind}' (have: {', '.join(_TRANSIENTS)})")
    _ffmpeg(["-f", "lavfi", "-i", _TRANSIENTS[kind] + ",aformat=channel_layouts=stereo",
             "-c:a", "pcm_s16le", str(out)], f"transient {kind}")
    return out


def bed(narration: Path, track: Path, out: Path, spec,
        duck_db: float = 12.0, attack_ms: float = 20.0, release_ms: float = 400.0,
        transients: list[float] | None = None,
        transient_kind: str = "tick") -> Path:
    """Mix `track` under `narration`, ducked, loudness-normalised to
    spec.loudness. Returns `out`: a 48 kHz stereo WAV as long as the narration.

    transients: offsets in seconds at which to place a short transient.
    """
    narration, track, out = Path(narration), Path(track), Path(out)
    if not track.exists():
        from .build import BuildError
        raise BuildError(f"music track not found: {track}")
    if duck_db <= 0 or duck_db > 40:
        raise MusicError(f"duck_db must be between 0 and 40, got {duck_db}")
    for name, v in (("attack_ms", attack_ms), ("release_ms", release_ms)):
        if not 0.01 <= v <= 2000:
            raise MusicError(f"{name} must be between 0.01 and 2000, got {v}")

    dur = seconds(narration)
    n_track = int(seconds(track) * SR)
    if n_track < SR // 2:
        raise MusicError(f"music track is under half a second long: {track}")

    narr_lufs = measure_lufs(narration)
    silent = narr_lufs <= SILENCE_LUFS
    bed_target = BED_FALLBACK_LUFS if silent else narr_lufs - BED_BELOW_NARRATION_LU
    track_lufs = measure_lufs(track)
    if track_lufs <= SILENCE_LUFS:
        raise MusicError(f"music track is silent: {track}")
    bed_gain = bed_target - track_lufs

    # Reduction at the narration's level is duck_db: place the threshold
    # duck_db / (1 - 1/ratio) below it. Clamped to the filter's range.
    key_db = (-30.0 if silent else narr_lufs)
    thr_db = max(key_db - duck_db / (1.0 - 1.0 / RATIO), -60.0)
    thr = 10 ** (thr_db / 20.0)

    # the track is opened twice: asplit+atrim into acrossfade yields an empty stream
    ins = ["-i", str(narration), "-i", str(track), "-i", str(track)]
    offsets = sorted(transients or [])
    chains = []
    # Seamless loop: crossfade the track's tail into its head and loop that.
    # unit = acrossfade(tail, body) is len - xf long and its last sample runs
    # straight into its first, so the wrap has no dip and no click.
    track_s = n_track / SR
    xf = min(LOOP_CROSSFADE_S, track_s / 4.0)
    n_unit = n_track - int(round(xf * SR))
    chains.append(
        f"[1:a]aresample={SR},aformat=channel_layouts=stereo,"
        f"atrim=start={track_s - xf:.4f},asetpts=PTS-STARTPTS[tl];"
        f"[2:a]aresample={SR},aformat=channel_layouts=stereo,"
        f"atrim=end={track_s - xf:.4f},asetpts=PTS-STARTPTS[bd];"
        f"[tl][bd]acrossfade=d={xf:.4f}:c1=tri:c2=tri[unit];"
        f"[unit]aloop=loop=-1:size={n_unit},atrim=duration={dur:.4f},"
        f"asetpts=PTS-STARTPTS,volume={bed_gain:.3f}dB[bed]")
    mix = "[bed]"
    if offsets:
        tfile = out.with_name(out.stem + f".{transient_kind}.wav")
        transient(transient_kind, tfile)
        ins += ["-i", str(tfile)]
        gain = bed_target - TRANSIENT_BELOW_BED_DB - TRANSIENT_FILE_DB
        k = len(offsets)
        labels = "".join(f"[t{i}]" for i in range(k))
        chains.append(f"[3:a]aresample={SR},volume={gain:.3f}dB,"
                      + (f"asplit={k}{labels}" if k > 1 else "anull[t0]"))
        for i, off in enumerate(offsets):
            ms = int(round(off * 1000))
            chains.append(f"[t{i}]adelay={ms}|{ms},apad=whole_dur={dur:.4f}[d{i}]")
        chains.append("[bed]" + "".join(f"[d{i}]" for i in range(k))
                      + f"amix=inputs={k + 1}:normalize=0:duration=first[bedx]")
        mix = "[bedx]"
    chains.append(f"[0:a]aresample={SR},aformat=channel_layouts=stereo,asplit=2[key][voice]")
    chains.append(f"{mix}[key]sidechaincompress=threshold={thr:.6f}:ratio={RATIO:g}"
                  f":attack={attack_ms:g}:release={release_ms:g}:makeup=1[ducked]")
    chains.append(f"[ducked][voice]amix=inputs=2:normalize=0:duration=first,"
                  f"aresample={SR},atrim=duration={dur:.4f}[mixed]")

    out.parent.mkdir(parents=True, exist_ok=True)
    pre = out.with_name(out.stem + ".pre.wav")
    _ffmpeg([*ins, "-filter_complex", ";".join(chains), "-map", "[mixed]",
             "-c:a", "pcm_f32le", "-ar", str(SR), "-ac", "2", str(pre)], "music bed")

    # Normalise AFTER the mix, with one static gain. ffmpeg's one-pass
    # loudnorm is dynamic: it rides the gain up in the gaps and down under the
    # voice, which distorts the very ducking just built (measured: a 12 dB
    # duck came out at 24 dB). A single measured gain keeps the mix as mixed.
    gain = spec.loudness - measure_lufs(pre)
    _ffmpeg(["-i", str(pre), "-af",
             f"volume={gain:.3f}dB,alimiter=limit={PEAK_CEILING_DB}dB:level=disabled",
             "-c:a", "pcm_s16le", "-ar", str(SR), "-ac", "2", str(out)], "music master")
    pre.unlink(missing_ok=True)
    return out

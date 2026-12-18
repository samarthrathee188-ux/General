"""The music bed: looping, ducking, loudness, and the no-music path.

These need ffmpeg (no piper). Audio is synthesised with ffmpeg's own sources
so every assertion is a measured quantity, not a type check.
"""

from __future__ import annotations

import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from studio.film import build as build_mod  # noqa: E402
from studio.film.build import BuildError, FilmSpec, apply_music, mux  # noqa: E402
from studio.film.music import bed, measure_lufs, transient  # noqa: E402

SR = 48000


def ff(*args: str) -> None:
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *args],
                   check=True)


def tone(path: Path, freq: int, dur: float, amp_db: float = -20.0) -> Path:
    ff("-f", "lavfi", "-i", f"sine=f={freq}:r={SR}:d={dur}",
       "-af", f"volume={amp_db}dB", "-ac", "2", str(path))
    return path


def speech(path: Path, dur: float, spans: list[tuple[float, float]],
           freq: int = 300) -> Path:
    """Stand-in narration: a tone that is on only inside `spans`."""
    gate = "+".join(f"between(t,{a},{b})" for a, b in spans) or "0"
    ff("-f", "lavfi", "-i", f"sine=f={freq}:r={SR}:d={dur}",
       "-af", f"volume='if({gate},1,0)':eval=frame,volume=-12dB",
       "-ac", "2", str(path))
    return path


def samples(path: Path, start: float, end: float) -> np.ndarray:
    ff("-i", str(path), "-f", "wav", "-ar", str(SR), "-ac", "1",
       str(path) + ".mono.wav")
    with wave.open(str(path) + ".mono.wav") as w:
        raw = w.readframes(w.getnframes())
    x = np.frombuffer(raw, dtype="<i2").astype(float) / 32768.0
    return x[int(start * SR):int(end * SR)]


def level_at(path: Path, freq: int, start: float, end: float) -> float:
    """dB of one frequency component in a window."""
    x = samples(path, start, end)
    spec = np.abs(np.fft.rfft(x * np.hanning(len(x)))) / len(x)
    bin_ = int(round(freq * len(x) / SR))
    return 20 * np.log10(spec[bin_ - 2:bin_ + 3].max() + 1e-12)


def duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


@pytest.fixture
def spec() -> FilmSpec:
    return FilmSpec()


def test_filmspec_has_no_music_by_default():
    assert FilmSpec().music is None


def test_bed_loops_a_short_track_to_fill_the_film(tmp_path, spec):
    narr = speech(tmp_path / "n.wav", 30, [(0.5, 4.5)])   # then 25 s of gap
    track = tone(tmp_path / "b.wav", 1000, 10)
    out = bed(narr, track, tmp_path / "o.wav", spec)
    assert abs(duration(out) - 30.0) < 0.1
    first = level_at(out, 1000, 6.0, 9.0)       # first pass of the bed
    third = level_at(out, 1000, 26.0, 29.0)     # after two loop points
    assert third > -60, f"bed went silent after the loop: {third:.1f} dB"
    assert abs(first - third) < 1.0, f"loop level drifted {first:.1f} -> {third:.1f}"


def test_bed_output_is_minus_14_lufs(tmp_path, spec):
    narr = speech(tmp_path / "n.wav", 30, [(1, 9), (12, 20), (22, 28)])
    track = tone(tmp_path / "b.wav", 1000, 10)
    out = bed(narr, track, tmp_path / "o.wav", spec)
    assert abs(measure_lufs(out) - (-14.0)) < 1.0


def test_bed_ducks_under_narration_by_about_duck_db(tmp_path, spec):
    narr = speech(tmp_path / "n.wav", 30, [(5, 15)])
    track = tone(tmp_path / "b.wav", 1000, 30)
    out = bed(narr, track, tmp_path / "o.wav", spec, duck_db=12.0, fade_ms=400)
    gap = level_at(out, 1000, 1.0, 4.0)
    ducked = level_at(out, 1000, 8.0, 13.0)       # well past the attack
    depth = gap - ducked
    assert 9.0 < depth < 15.0, f"ducked {depth:.1f} dB, asked for 12"
    # and it comes back after the voice stops
    back = level_at(out, 1000, 20.0, 28.0)
    assert abs(back - gap) < 1.0, f"bed did not recover: {gap:.1f} vs {back:.1f}"


def test_ducking_ramps_rather_than_steps(tmp_path, spec):
    """fade_ms is an attack, not a gate: no 400 ms-scale step at voice onset."""
    narr = speech(tmp_path / "n.wav", 20, [(5, 15)])
    track = tone(tmp_path / "b.wav", 1000, 20)
    out = bed(narr, track, tmp_path / "o.wav", spec, fade_ms=400)
    # Bed level in successive 50 ms windows around onset: no jump over 6 dB.
    lv = [level_at(out, 1000, 5.0 + i * 0.05, 5.05 + i * 0.05) for i in range(-2, 16)]
    steps = np.abs(np.diff(lv))
    assert steps.max() < 6.0, f"ducking stepped {steps.max():.1f} dB in 50 ms"


def test_transients_are_present_but_quiet(tmp_path, spec):
    narr = speech(tmp_path / "n.wav", 12, [])
    track = tone(tmp_path / "b.wav", 1000, 12, amp_db=-20)
    plain = bed(narr, track, tmp_path / "plain.wav", spec)
    withx = bed(narr, track, tmp_path / "withx.wav", spec, transients=[6.0])
    a = samples(plain, 0, 12)
    b = samples(withx, 0, 12)
    diff = b - a
    at = np.sqrt(np.mean(diff[int(6.0 * SR):int(6.06 * SR)] ** 2))
    elsewhere = np.sqrt(np.mean(diff[int(1.0 * SR):int(4.0 * SR)] ** 2))
    bed_rms = np.sqrt(np.mean(a[int(1 * SR):int(4 * SR)] ** 2))
    assert at > 10 * max(elsewhere, 1e-9), "no transient energy at the graphic's start"
    rel = 20 * np.log10(at / bed_rms)
    assert -30 < rel < -18, f"transient sits {rel:.1f} dB from the bed, wanted about -24"
    assert abs(measure_lufs(withx) - (-14.0)) < 1.0


def test_transient_kinds_are_short_and_distinct(tmp_path):
    t = transient("tick", tmp_path / "t.wav")
    s = transient("swell", tmp_path / "s.wav")
    assert 0.02 < duration(t) < 0.2
    assert 0.2 < duration(s) < 1.0
    with pytest.raises(ValueError, match="unknown transient 'boom'"):
        transient("boom", tmp_path / "x.wav")


def test_bed_refuses_a_missing_track(tmp_path, spec):
    narr = speech(tmp_path / "n.wav", 5, [(1, 2)])
    with pytest.raises(BuildError, match="music track not found"):
        bed(narr, tmp_path / "nope.wav", tmp_path / "o.wav", spec)


def test_no_music_leaves_the_audio_untouched(tmp_path, monkeypatch):
    spec = FilmSpec()
    narr = speech(tmp_path / "n.wav", 6, [(1, 4)])

    def boom(*a, **k):
        raise AssertionError("bed() must not run without music")

    monkeypatch.setattr(build_mod, "bed", boom)
    audio, normalise = apply_music(narr, spec, tmp_path, [])
    assert audio == narr and normalise is True

    # and the muxed file is byte-identical to the pre-music command
    video = tmp_path / "v.mp4"
    ff("-f", "lavfi", "-i", "color=c=black:s=64x64:r=30:d=6", "-pix_fmt",
       "yuv420p", str(video))
    new = mux(video, narr, tmp_path / "new.mp4", spec)
    ref = tmp_path / "ref.mp4"
    ff("-i", str(video), "-i", str(narr),
       "-af", f"loudnorm=I={spec.loudness}:TP=-1.5:LRA=11,aresample=48000",
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2",
       "-shortest", "-movflags", "+faststart", str(ref))
    assert new.read_bytes() == ref.read_bytes()


def test_music_path_does_not_normalise_twice(tmp_path, spec):
    narr = speech(tmp_path / "n.wav", 8, [(1, 4)])
    track = tone(tmp_path / "b.wav", 1000, 5)
    spec.music = track
    audio, normalise = apply_music(narr, spec, tmp_path, [])
    assert normalise is False
    assert audio != narr and audio.exists()

"""Checks on the long-form assembler.

No ffmpeg and no piper: these cover the parsing, timing and caption logic,
which is where the two real bugs in this tool were found.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from studio.film.build import FilmSpec, beat_duration, chapter_list, timeline  # noqa: E402
from studio.film.captions import _split, from_script  # noqa: E402
from studio.film.narrate import Track  # noqa: E402
from studio.film.script import ScriptError, check, parse  # noqa: E402

SCRIPT = """---
title: Test film
---

## Cold open

[img: a.jpg]
First beat. Two sentences here.

[card: ROUGH PRICES | 2019 to 2026 | down 46 per cent]

## Act one

[img: b.jpg]
Second beat, the last before a heading.

## Act two

[img: c.jpg]
Third beat.
"""


# --- parsing ---------------------------------------------------------------

def test_front_matter_and_beats():
    s = parse(SCRIPT)
    assert s.title == "Test film"
    assert len(s.beats) == 4
    assert [b.kind for b in s.beats] == ["img", "card", "img", "img"]


def test_heading_does_not_blank_the_beat_above_it():
    """The bug this tool shipped with.

    A heading flushes the beat above it, and the next directive flushes
    again immediately. An unconditional write blanked what the first flush
    had just set, silently losing the last paragraph of every chapter.
    """
    s = parse(SCRIPT)
    assert s.beats[2].text == "Second beat, the last before a heading."
    assert s.beats[0].text == "First beat. Two sentences here."


def test_no_narration_is_lost_anywhere():
    s = parse(SCRIPT)
    spoken = " ".join(b.text for b in s.beats if b.text)
    for phrase in ("First beat", "Second beat", "Third beat"):
        assert phrase in spoken


def test_silent_card_keeps_empty_text():
    s = parse(SCRIPT)
    assert s.beats[1].kind == "card"
    assert s.beats[1].text == ""


def test_chapters_in_order_without_duplicates():
    assert parse(SCRIPT).chapters() == ["Cold open", "Act one", "Act two"]


def test_card_lines_split_on_pipe():
    s = parse(SCRIPT)
    assert s.beats[1].lines == ["ROUGH PRICES", "2019 to 2026", "down 46 per cent"]


def test_narration_before_any_visual_is_refused():
    with pytest.raises(ScriptError, match="before any visual"):
        parse("Words with no image above them.")


def test_empty_script_is_refused():
    with pytest.raises(ScriptError, match="no visual directives"):
        parse("---\ntitle: x\n---\n\n## Only a heading\n")


def test_check_reports_missing_images(tmp_path):
    s = parse(SCRIPT)
    problems = check(s, tmp_path)
    assert sum("image not found" in p for p in problems) == 3


def test_check_flags_an_overlong_card():
    s = parse("[card: a | b | c | d]\nWords.\n")
    assert any("three is the most" in p for p in check(s, Path(".")))


# --- timing ----------------------------------------------------------------

def _tracks(seconds):
    return [None if x is None else Track(Path("x.wav"), x, 10) for x in seconds]


def test_beat_duration_adds_the_tail():
    spec = FilmSpec(tail=0.35)
    assert beat_duration(Track(Path("x"), 10.0, 5), spec) == 10.35


def test_silent_beat_uses_the_card_hold():
    spec = FilmSpec(card_hold=3.0)
    assert beat_duration(None, spec) == 3.0


def test_timeline_starts_are_cumulative():
    s = parse(SCRIPT)
    spec = FilmSpec(tail=0.0, card_hold=3.0)
    rows = timeline(s.beats, _tracks([10.0, None, 20.0, 5.0]), spec)
    assert [r["start"] for r in rows] == [0.0, 10.0, 13.0, 33.0]
    assert sum(r["duration"] for r in rows) == 38.0


def test_chapters_always_begin_at_zero():
    """YouTube ignores every chapter unless the first is at 0:00."""
    rows = [{"chapter": "Later", "start": 42.0}, {"chapter": "Even later", "start": 90.0}]
    assert chapter_list(rows)[0] == ("0:00", "Open")


def test_chapter_timestamps_are_formatted_for_youtube():
    rows = [{"chapter": "A", "start": 0.0}, {"chapter": "B", "start": 3725.0}]
    assert chapter_list(rows) == [("0:00", "A"), ("1:02:05", "B")]


# --- captions --------------------------------------------------------------

def test_captions_use_the_script_text_exactly(tmp_path):
    """Transcribing our own narration loses words; the script does not.

    A base Whisper model turned "The warehouses filled slowly, then all at
    once" into "The warehouse is filled slowly than all at once".
    """
    s = parse(SCRIPT)
    spec = FilmSpec(tail=0.0, card_hold=3.0)
    rows = timeline(s.beats, _tracks([6.0, None, 4.0, 2.0]), spec)
    out = from_script(s.beats, rows, tmp_path / "t.srt")
    text = out.read_text()

    words = lambda t: re.sub(r"[^a-z0-9 ]", " ", t.lower()).split()
    from_srt = words(" ".join(
        b.split("\n", 2)[2] for b in text.strip().split("\n\n") if b.count("\n") >= 2
    ))
    from_src = words(" ".join(b.text for b in s.beats if b.text))
    assert from_srt == from_src


def test_silent_beats_produce_no_cues(tmp_path):
    s = parse(SCRIPT)
    rows = timeline(s.beats, _tracks([6.0, None, 4.0, 2.0]), FilmSpec())
    text = from_script(s.beats, rows, tmp_path / "t.srt").read_text()
    assert "ROUGH PRICES" not in text


def test_cues_never_overlap_or_run_backwards(tmp_path):
    s = parse(SCRIPT)
    rows = timeline(s.beats, _tracks([6.0, None, 4.0, 2.0]), FilmSpec())
    text = from_script(s.beats, rows, tmp_path / "t.srt").read_text()

    def sec(t):
        h, m, rest = t.split(":")
        sx, ms = rest.split(",")
        return int(h) * 3600 + int(m) * 60 + int(sx) + int(ms) / 1000

    spans = [(sec(a), sec(b)) for a, b in
             re.findall(r"([\d:,]+) --> ([\d:,]+)", text)]
    assert spans
    for a, b in spans:
        assert b > a
    for (_, end), (start, _) in zip(spans, spans[1:]):
        assert start >= end - 1e-6


def test_long_sentence_is_broken_at_a_word_boundary():
    long = "word " * 60
    for piece in _split(long.strip() + ".", max_chars=80):
        assert len(piece) <= 80
        assert not piece.startswith(" ")


def test_split_keeps_sentences_whole_when_they_fit():
    assert _split("One. Two. Three.", 84) == ["One.", "Two.", "Three."]


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))


def test_gfx_directive_parses_component_and_args():
    s = parse("[gfx: stat | value=127 | label=PER CARAT]\nNarration.")
    assert s.beats[0].kind == "gfx"
    assert s.beats[0].component == "stat"
    assert s.beats[0].lines == ["value=127", "label=PER CARAT"]


def test_unknown_gfx_component_is_a_check_problem():
    s = parse("[gfx: piechart | value=1]\nWords.")
    problems = check(s, Path("."))
    assert any("piechart" in p and "beat 0" in p for p in problems)


def test_existing_directives_are_unchanged():
    s = parse("[card: A | B]\nWords.\n[title: T | sub]\nMore.")
    assert [b.kind for b in s.beats] == ["card", "title"]


# --- gfx wiring (Task 7) ----------------------------------------------------
# Written first (TDD): RED before build.py/script.py knew how to render or
# validate a gfx beat. Tests marked "after" were added once the code worked.

import json  # noqa: E402
import subprocess  # noqa: E402

from studio.film import build as build_mod  # noqa: E402
from studio.film.build import BuildError, render_beat  # noqa: E402
from studio.film.graphics import GraphicError  # noqa: E402


def _probe(p):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
         "-show_entries", "stream=codec_name,pix_fmt,width,height,r_frame_rate,nb_read_frames",
         "-of", "json", str(p)], capture_output=True, text=True, check=True).stdout
    return json.loads(out)["streams"][0]


def _frame(p, t):
    """Raw RGB bytes of the frame at t seconds."""
    return subprocess.run(
        ["ffmpeg", "-v", "error", "-ss", f"{t}", "-i", str(p), "-frames:v", "1",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True, check=True).stdout


def _delta(a: bytes, b: bytes) -> float:
    """Mean absolute pixel difference, 0-255."""
    import numpy as np
    return float(np.abs(np.frombuffer(a, np.uint8).astype(int)
                        - np.frombuffer(b, np.uint8).astype(int)).mean())


def _assert_animates(part):
    """A data card is a still. A stat counts up over 1.2 s, then holds. Lossy
    h264 makes 'identical' frames differ by noise, so compare magnitudes:
    motion is far above noise, the hold is at noise level."""
    early, mid, late1, late2 = (_frame(part, t) for t in (0.1, 0.5, 2.0, 2.5))
    assert len(early) == 1920 * 1080 * 3
    assert _delta(early, mid) > 0.05, "no motion during the count-up: a still, not a graphic"
    assert _delta(mid, late1) > 0.05, "count-up did not progress"
    assert _delta(late1, late2) < 0.01, "graphic should hold still once the count-up is done"


def _gfx_beat(text="Some narration for the graphic."):
    return parse(f"[gfx: stat | value=127 | label=PER CARAT]\n{text}\n").beats[0]


def test_gfx_beat_renders_a_part_of_its_narration_length(tmp_path):
    spec = FilmSpec()
    tr = Track(Path("x.wav"), 3.0, 10)
    part = render_beat(_gfx_beat(), tr, tmp_path, tmp_path, spec)
    assert part.name == "part_000.mp4"
    s = _probe(part)
    assert (s["codec_name"], s["pix_fmt"], s["width"], s["height"]) == ("h264", "yuv420p", 1920, 1080)
    assert s["r_frame_rate"] == "30/1"
    assert int(s["nb_read_frames"]) == round((3.0 + spec.tail) * 30)
    _assert_animates(part)                       # a card fallback cannot pass this
    assert len(list(tmp_path.glob("gfx_*.mp4"))) == 1


def test_silent_gfx_beat_uses_card_hold(tmp_path):
    part = render_beat(_gfx_beat(""), None, tmp_path, tmp_path, FilmSpec())
    assert int(_probe(part)["nb_read_frames"]) == round(FilmSpec().card_hold * 30)
    _assert_animates(part)


def test_gfx_part_is_reused_when_the_directive_is_unchanged(tmp_path):
    tr = Track(Path("x.wav"), 2.0, 10)
    render_beat(_gfx_beat(), tr, tmp_path, tmp_path, FilmSpec())
    cached = list(tmp_path.glob("gfx_*.mp4"))
    assert len(cached) == 1
    before = cached[0].stat().st_mtime_ns
    (tmp_path / "part_000.mp4").unlink()
    render_beat(_gfx_beat(), tr, tmp_path, tmp_path, FilmSpec())
    assert cached[0].stat().st_mtime_ns == before
    assert (tmp_path / "part_000.mp4").exists()      # copied back under its part name


def test_gfx_part_rerenders_when_narration_length_changes(tmp_path):
    render_beat(_gfx_beat(), Track(Path("x.wav"), 2.0, 10), tmp_path, tmp_path, FilmSpec())
    render_beat(_gfx_beat(), Track(Path("x.wav"), 3.0, 10), tmp_path, tmp_path, FilmSpec())
    assert len(list(tmp_path.glob("gfx_*.mp4"))) == 2


def _doc_beat(page):
    return parse(f"[gfx: doc | src={page} | highlight=0.1,0.1,0.3,0.05]\nA line.\n").beats[0]


def test_doc_src_resolves_against_script_root_not_cwd(tmp_path, monkeypatch):
    from PIL import Image
    root = tmp_path / "script_dir"
    (root / "images").mkdir(parents=True)
    Image.new("RGB", (800, 1000), "white").save(root / "images" / "page.jpg")
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)
    work = tmp_path / "work"
    work.mkdir()
    part = render_beat(_doc_beat("images/page.jpg"), Track(Path("x.wav"), 4.0, 10),
                       root, work, FilmSpec())
    assert part.exists()


def test_replacing_a_page_image_in_place_rerenders(tmp_path):
    from PIL import Image
    page = tmp_path / "page.jpg"
    Image.new("RGB", (800, 1000), "white").save(page)
    work = tmp_path / "work"
    work.mkdir()
    tr = Track(Path("x.wav"), 4.0, 10)
    render_beat(_doc_beat("page.jpg"), tr, tmp_path, work, FilmSpec())
    Image.new("RGB", (800, 1000), "black").save(page)      # same path, new content
    render_beat(_doc_beat("page.jpg"), tr, tmp_path, work, FilmSpec())
    assert len(list(work.glob("gfx_*.mp4"))) == 2


def test_gfx_part_with_wrong_dimensions_fails_loudly(monkeypatch, tmp_path):
    real = build_mod.render_graphic

    def wrong(spec, out, style=None):
        spec.width, spec.height = 1280, 720
        return real(spec, out, style)

    monkeypatch.setattr(build_mod, "render_graphic", wrong)
    with pytest.raises(BuildError, match=r"expected .*1920x1080.* got .*1280x720"):
        render_beat(_gfx_beat(), Track(Path("x.wav"), 2.0, 10), tmp_path, tmp_path, FilmSpec())
    assert not list(tmp_path.glob("gfx_*.mp4"))            # a bad render is never cached


def test_gfx_part_with_wrong_pixel_format_fails_loudly(monkeypatch, tmp_path):
    real = build_mod.render_graphic

    def full_range(spec, out, style=None):
        real(spec, out, style)
        bad = Path(out).with_name("bad.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(out),
                        "-pix_fmt", "yuvj420p", str(bad)], check=True)
        bad.replace(out)
        return out

    monkeypatch.setattr(build_mod, "render_graphic", full_range)
    with pytest.raises(BuildError, match=r"pix_fmt.*expected yuv420p"):
        render_beat(_gfx_beat(), Track(Path("x.wav"), 2.0, 10), tmp_path, tmp_path, FilmSpec())


def test_unknown_beat_kind_fails_instead_of_rendering_a_card(tmp_path):
    from studio.film.script import Beat
    with pytest.raises(BuildError, match="beat 4: unknown beat kind 'piechart'"):
        render_beat(Beat(kind="piechart", value="a | b", index=4), None, tmp_path, tmp_path, FilmSpec())


def test_cards_render_refuses_an_unknown_kind(tmp_path):
    from studio.film.cards import render
    with pytest.raises(ValueError, match="unknown card kind 'gfx'"):
        render("gfx", ["x"], tmp_path / "c.jpg")


def test_check_reports_missing_gfx_argument_with_beat_number():
    s = parse("[img: a.jpg]\nWords.\n[gfx: stat | label=X]\nSome words here.\n")
    problems = check(s, Path("."))
    assert any(p.startswith("beat 1:") and "value" in p for p in problems), problems


def test_check_reports_malformed_gfx_arg():
    s = parse("[gfx: stat | oops]\nWords.\n")
    assert any("beat 0" in p and "expected key=value" in p for p in check(s, Path(".")))


def test_check_flags_doc_beat_too_short_and_says_how_many_words(tmp_path):
    from PIL import Image
    Image.new("RGB", (200, 300), "white").save(tmp_path / "p.jpg")
    s = parse("[gfx: doc | src=p.jpg | highlight=0.1,0.1,0.3,0.05]\nToo short.\n")
    problems = check(s, tmp_path)
    msg = next(p for p in problems if "beat 0" in p)
    # (2.4 s - 0.35 s tail) at ryan-high's measured 197.7 wpm is 6.75 words: 7.
    # At the lessac rate of 173.1 it was 6, and at the discarded 179 it was 7 too.
    assert "2.4" in msg and "about 7 words" in msg and "has 2" in msg, msg


def test_check_passes_doc_beat_with_enough_words(tmp_path):
    from PIL import Image
    Image.new("RGB", (200, 300), "white").save(tmp_path / "p.jpg")
    s = parse("[gfx: doc | src=p.jpg | highlight=0.1,0.1,0.3,0.05]\n"
              "This page shows the price the dealer wrote down.\n")
    assert check(s, tmp_path) == []


def test_check_passes_silent_doc_beat(tmp_path):
    from PIL import Image
    Image.new("RGB", (200, 300), "white").save(tmp_path / "p.jpg")
    s = parse("[gfx: doc | src=p.jpg | highlight=0.1,0.1,0.3,0.05]\n")
    assert check(s, tmp_path) == []


def test_preflight_warns_when_inter_is_missing(monkeypatch):
    monkeypatch.setattr(build_mod, "_inter_installed", lambda: False)
    assert any("Inter" in p for p in build_mod.preflight())


def test_one_beat_gfx_part_joins_by_concat(tmp_path):
    part = render_beat(_gfx_beat(), Track(Path("x.wav"), 2.0, 10), tmp_path, tmp_path, FilmSpec())
    out = build_mod._concat([part], tmp_path / "video.mp4", tmp_path, "list")
    assert int(_probe(out)["nb_read_frames"]) == round((2.0 + 0.35) * 30)
    assert _delta(_frame(out, 0.1), _frame(out, 1.0)) > 0.05      # the joined part still animates


def test_format_guard_runs_on_the_cache_hit_path(monkeypatch, tmp_path):
    tr = Track(Path("x.wav"), 2.0, 10)
    render_beat(_gfx_beat(), tr, tmp_path, tmp_path, FilmSpec())
    cached = next(tmp_path.glob("gfx_*.mp4"))
    # Poison the cached file: same name, wrong size.
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(cached),
                    "-vf", "scale=1280:720", str(tmp_path / "poison.mp4")], check=True)
    (tmp_path / "poison.mp4").replace(cached)
    called = []
    monkeypatch.setattr(build_mod, "render_graphic", lambda *a, **k: called.append(1))
    with pytest.raises(BuildError, match=r"expected 1920x1080, got 1280x720"):
        render_beat(_gfx_beat(), tr, tmp_path, tmp_path, FilmSpec())
    assert not called                                  # it really was the hit path


def test_cache_key_changes_with_the_palette_module(monkeypatch, tmp_path):
    spec = build_mod.beat_spec(_gfx_beat(), tmp_path, 2.0)
    k1 = build_mod._gfx_key(spec)
    real = Path.read_bytes
    cards_file = Path(build_mod.cards.__file__)
    monkeypatch.setattr(Path, "read_bytes",
                        lambda self: real(self) + b"#" if self == cards_file else real(self))
    assert build_mod._gfx_key(spec) != k1


def test_missing_src_at_build_names_the_beat(tmp_path):
    with pytest.raises(BuildError, match=r"beat 0: .*(not found|cannot read)"):
        render_beat(_doc_beat("nope.jpg"), Track(Path("x.wav"), 4.0, 10), tmp_path, tmp_path, FilmSpec())


def test_check_estimate_follows_filmspec(monkeypatch, tmp_path):
    from PIL import Image
    Image.new("RGB", (200, 300), "white").save(tmp_path / "p.jpg")
    s = parse("[gfx: doc | src=p.jpg | highlight=0.1,0.1,0.3,0.05]\n"
              "This page shows the price the dealer wrote.\n")   # 8 words: ~2.9 s at 179 wpm
    assert check(s, tmp_path) == []
    real = build_mod.FilmSpec                                     # a much faster voice
    monkeypatch.setattr(build_mod, "FilmSpec", lambda: real(wpm=1000.0, tail=0.0))
    msgs = [p for p in check(s, tmp_path) if "beat 0" in p]
    assert msgs and "2.4" in msgs[0] and "has 8 words" in msgs[0], msgs


# --- clip directive (Task 11) -----------------------------------------------
# Written test-first: RED before `clip` existed.

def _make_clip(path, seconds, size="1920x1080", fps=30, color="0x335577", pix="yuv420p"):
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "lavfi",
         "-i", f"testsrc=size={size}:rate={fps}:duration={seconds}",
         "-c:v", "libx264", "-pix_fmt", pix, "-an", str(path)],
        check=True)
    return path


def _clip_beat(value="shot.mp4", text="Some narration for the shot."):
    from studio.film.script import parse
    return parse(f"[clip: {value}]\n{text}\n").beats[0]


def _track(seconds):
    return Track(Path("x.wav"), seconds, 10)


def test_clip_directive_parses():
    b = _clip_beat("shots/a.mp4")
    assert (b.kind, b.value) == ("clip", "shots/a.mp4")


def test_clip_longer_than_beat_is_trimmed_to_exact_frames(tmp_path):
    _make_clip(tmp_path / "shot.mp4", 4)                  # 120 frames
    spec = FilmSpec(tail=0.0)
    part = render_beat(_clip_beat(), _track(2.0), tmp_path, tmp_path, spec)
    st = _probe(part)
    assert int(st["nb_read_frames"]) == 60
    assert (st["width"], st["height"], st["codec_name"], st["pix_fmt"],
            st["r_frame_rate"]) == (1920, 1080, "h264", "yuv420p", "30/1")
    # trimmed from the START: the first frame is the clip's first frame
    src_first = _frame(tmp_path / "shot.mp4", 0)
    assert _delta(_frame(part, 0), src_first) < 6


def test_clip_shorter_than_beat_holds_last_frame_and_does_not_loop(tmp_path):
    _make_clip(tmp_path / "shot.mp4", 1)                  # 30 frames
    spec = FilmSpec(tail=0.0)
    part = render_beat(_clip_beat(), _track(3.0), tmp_path, tmp_path, spec)
    assert int(_probe(part)["nb_read_frames"]) == 90
    clip_end = _frame(part, 29 / 30)
    # frames well past the clip's end equal the final frame: a hold, not motion
    assert _delta(_frame(part, 1.5), clip_end) < 6
    assert _delta(_frame(part, 2.9), clip_end) < 6
    # and it is not a loop: the time the loop would restart is not the first frame
    assert _delta(_frame(part, 2.0), _frame(part, 0)) > 6


def test_clip_duration_comes_from_narration_plus_tail(tmp_path):
    _make_clip(tmp_path / "shot.mp4", 1)
    spec = FilmSpec()                                     # tail 0.35
    part = render_beat(_clip_beat(), _track(2.0), tmp_path, tmp_path, spec)
    assert int(_probe(part)["nb_read_frames"]) == round(2.35 * 30)


def test_clip_resolves_against_the_script_directory_not_cwd(tmp_path, monkeypatch):
    (tmp_path / "s").mkdir()
    (tmp_path / "elsewhere").mkdir()
    _make_clip(tmp_path / "s" / "shot.mp4", 1)
    monkeypatch.chdir(tmp_path / "elsewhere")
    work = tmp_path / "w"
    work.mkdir()
    part = render_beat(_clip_beat(), _track(1.0), tmp_path / "s", work, FilmSpec(tail=0.0))
    assert int(_probe(part)["nb_read_frames"]) == 30


def test_nonconforming_clip_fails_naming_expected_and_actual(tmp_path):
    _make_clip(tmp_path / "shot.mp4", 1, size="1280x720")
    with pytest.raises(BuildError) as e:
        render_beat(_clip_beat(), _track(1.0), tmp_path, tmp_path, FilmSpec())
    msg = str(e.value)
    assert "beat 0" in msg and "size: expected 1920x1080, got 1280x720" in msg


def test_wrong_fps_clip_fails_naming_expected_and_actual(tmp_path):
    _make_clip(tmp_path / "shot.mp4", 1, fps=24)
    with pytest.raises(BuildError, match="fps: expected 30/1, got 24/1"):
        render_beat(_clip_beat(), _track(1.0), tmp_path, tmp_path, FilmSpec())


def test_check_reports_missing_clip_with_beat_number(tmp_path):
    from studio.film.script import parse
    s = parse("[card: A]\n[clip: gone.mp4]\nNarration here.\n")
    assert check(s, tmp_path) == ["beat 1: clip not found - gone.mp4"]


def test_check_reports_nonconforming_clip_with_beat_number(tmp_path):
    from studio.film.script import parse
    _make_clip(tmp_path / "bad.mp4", 1, size="1280x720")
    s = parse("[card: A]\n[clip: bad.mp4]\nNarration here.\n")
    (p,) = check(s, tmp_path)
    assert p.startswith("beat 1: ") and "size: expected 1920x1080, got 1280x720" in p


def test_check_passes_a_conforming_clip(tmp_path):
    from studio.film.script import parse
    _make_clip(tmp_path / "ok.mp4", 1)
    s = parse("[clip: ok.mp4]\nNarration here.\n")
    assert check(s, tmp_path) == []


def test_clip_cache_follows_content_not_just_path(tmp_path):
    """Replacing a shot in place must not serve the old render."""
    spec = FilmSpec(tail=0.0)
    work = tmp_path / "w"
    work.mkdir()
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                    "color=c=red:size=1920x1080:rate=30:duration=1", "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", str(tmp_path / "shot.mp4")], check=True)
    part = render_beat(_clip_beat(), _track(1.0), tmp_path, work, spec)
    first = _frame(part, 0.5)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
                    "color=c=blue:size=1920x1080:rate=30:duration=1", "-c:v", "libx264",
                    "-pix_fmt", "yuv420p", str(tmp_path / "shot.mp4")], check=True)
    part = render_beat(_clip_beat(), _track(1.0), tmp_path, work, spec)
    assert _delta(_frame(part, 0.5), first) > 50

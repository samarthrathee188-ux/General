"""Tests for the script measurement tool.

The two artefacts it exists to handle are the whole point: our scripts spell
numbers out, and some auto-caption tracks carry no punctuation at all. Get
either wrong and the comparison is worse than useless, because it is wrong
with a number attached.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import scriptstats as S  # noqa: E402


def _transcript(tmp: Path, name: str, text: str, seconds=1200, channel="Ch") -> Path:
    p = tmp / f"{name}.json"
    p.write_text(json.dumps({
        "id": name, "title": name, "channel": channel, "seconds": seconds,
        "words": len(text.split()), "has_captions": True,
        "segments": [{"t": 0.0, "text": text}],
    }), encoding="utf-8")
    return p


# ------------------------------------------------- spelled-out numbers -----

def test_spelled_out_numbers_are_counted():
    """Our scripts write 'fifty thousand dollars' because Piper reads digits
    badly. Counting only digits reported them as having no numbers at all."""
    spelled = S.measure("He paid fifty thousand dollars for three hundred stones.", 1.0)
    digits = S.measure("He paid $50,000 for 300 stones.", 1.0)
    assert spelled["numbers_per_1k"] > 0
    assert digits["numbers_per_1k"] > 0


def test_a_long_number_word_is_not_read_as_a_short_one():
    """'eighteen' must not count as 'eight' as well, or every date doubles."""
    m = S.measure("eighteen seventy two", 1.0)
    assert len(S.NUMBER_RE.findall("eighteen seventy two")) == 3, \
        S.NUMBER_RE.findall("eighteen seventy two")
    assert m["numbers_per_1k"] == 1000.0


def test_number_words_inside_other_words_are_not_counted():
    for word in ("tenant", "oneself", "sixties bands", "nineteenth"):
        assert "nine" not in str(S.NUMBER_RE.findall(word)) or word == "nineteenth", word
    assert S.NUMBER_RE.findall("tenant stonework") == []


# -------------------------------------------------- unpunctuated tracks ----

def test_an_unpunctuated_transcript_is_detected():
    assert not S.punctuated("so he went to london and bought the stones " * 40)
    assert S.punctuated("He went to London. He bought the stones. It worked. " * 20)


def test_sentence_figures_are_omitted_rather_than_wrong():
    """One auto-caption track with no full stops made the corpus report a
    median sentence of 3,306 words. Omitting is right; guessing is not."""
    m = S.measure("so he went to london and bought the stones " * 40, 10.0)
    assert "sentence_words" not in m
    assert "questions_per_10min" in m, "the other figures must still be reported"


def test_an_unpunctuated_transcript_is_named_not_silently_dropped(tmp_path, capsys):
    _transcript(tmp_path, "good", "He went. He bought. It worked. " * 30)
    _transcript(tmp_path, "bad", "so he went and bought and it worked " * 40)
    import types
    S.cmd_corpus(types.SimpleNamespace(corpus=str(tmp_path)))
    out = capsys.readouterr().out
    assert "no punctuation" in out and "bad" in out


# ------------------------------------------------------------ the bands ----

def test_bands_are_percentiles_not_the_full_range(tmp_path):
    """One freak video must not widen the band so far that nothing is ever
    outside it - which would make the whole tool agree with everything."""
    for i in range(10):
        _transcript(tmp_path, f"v{i}", ("Who did it? " * (i + 1)) + "He went. " * 50)
    _transcript(tmp_path, "freak", "Why? " * 400)
    rows = S.load_corpus(tmp_path)
    bands = S.corpus_bands(rows)
    q = bands["questions_per_10min"]
    assert q["high"] < max(S.measure(d["_text"], d["_minutes"])["questions_per_10min"]
                           for d in rows)


def test_an_empty_corpus_says_how_to_fill_it(tmp_path):
    with pytest.raises(S.StatsError) as e:
        S.load_corpus(tmp_path)
    assert "transcripts.py channels" in str(e.value)


def test_the_corpus_folder_can_be_pointed_elsewhere(tmp_path):
    """Bound at def time, the default path could never be overridden - so a
    test, or a second corpus, had no way in."""
    _transcript(tmp_path, "only", "He went. He bought. It worked. " * 30)
    rows = S.load_corpus(tmp_path)
    assert [d["id"] for d in rows] == ["only"]


def test_a_corpus_of_caption_less_videos_is_refused(tmp_path):
    (tmp_path / "a.json").write_text(json.dumps(
        {"id": "a", "title": "a", "segments": [], "seconds": 600}))
    with pytest.raises(S.StatsError) as e:
        S.load_corpus(tmp_path)
    assert "missing captions" in str(e.value)


def test_questions_are_per_ten_minutes_not_per_video():
    """A 40-minute video with eight questions is sparser than a 10-minute one
    with six. Per-video counts would say the opposite."""
    long_v = S.measure("Why? " * 8 + "He went. " * 400, 40.0)
    short_v = S.measure("Why? " * 6 + "He went. " * 100, 10.0)
    assert short_v["questions_per_10min"] > long_v["questions_per_10min"]


def test_check_reports_a_missing_script_rather_than_crashing(tmp_path, capsys):
    import types
    rc = S.cmd_check(types.SimpleNamespace(script=str(tmp_path / "nope.film.md"),
                                           corpus=None))
    assert rc == 1
    assert "not found" in capsys.readouterr().err


# ------------------------------------------------ comparing like with like ---

def test_a_channel_can_be_picked_loosely(tmp_path):
    _transcript(tmp_path, "a", "He went. " * 50, channel="MagnatesMedia")
    _transcript(tmp_path, "b", "He went. " * 50, channel="How Money Works")
    rows = S.load_corpus(tmp_path)
    assert [d["id"] for d in S.pick_channel(rows, "magnates")] == ["a"]
    assert [d["id"] for d in S.pick_channel(rows, "how money works")] == ["b"]


def test_an_unknown_channel_lists_the_ones_there_are(tmp_path):
    _transcript(tmp_path, "a", "He went. " * 50, channel="MagnatesMedia")
    with pytest.raises(S.StatsError) as e:
        S.pick_channel(S.load_corpus(tmp_path), "fern")
    assert "MagnatesMedia" in str(e.value)


def test_an_ambiguous_match_is_refused_rather_than_guessed(tmp_path):
    _transcript(tmp_path, "a", "He went. " * 50, channel="Money Weekly")
    _transcript(tmp_path, "b", "He went. " * 50, channel="How Money Works")
    with pytest.raises(S.StatsError) as e:
        S.pick_channel(S.load_corpus(tmp_path), "money")
    assert "matches 2" in str(e.value)


def test_pooling_channels_can_hide_a_real_difference(tmp_path):
    """The reason --like exists. One channel asks no questions, another asks
    many. Pooled, a script matching the quiet one looks 'low'; against its
    own format it is exactly right."""
    for i in range(4):
        _transcript(tmp_path, f"q{i}", "Why? " * 30 + "He went. " * 200,
                    channel="Chatty", seconds=1200)
    for i in range(4):
        _transcript(tmp_path, f"s{i}", "He went. " * 200, channel="Quiet", seconds=1200)
    rows = S.load_corpus(tmp_path)
    pooled = S.corpus_bands(rows)["questions_per_10min"]
    quiet = S.corpus_bands(S.pick_channel(rows, "quiet"))["questions_per_10min"]
    assert quiet["high"] < pooled["median"], (quiet, pooled)


def test_channels_are_listed_sorted_and_unique(tmp_path):
    _transcript(tmp_path, "a", "He went. " * 50, channel="Beta")
    _transcript(tmp_path, "b", "He went. " * 50, channel="Alpha")
    _transcript(tmp_path, "c", "He went. " * 50, channel="Alpha")
    assert S.channels(S.load_corpus(tmp_path)) == ["Alpha", "Beta"]

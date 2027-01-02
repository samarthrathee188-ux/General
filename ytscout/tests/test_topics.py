"""The topic checker: counts, drift, and the recommended-channel trap."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import topics as T


def test_own_count_is_not_a_recommended_channels():
    page = '{"simpleText":"155K subscribers"} ... "accessibilityLabel":"4.92 million subscribers, 295 videos"'
    assert T.own_subscribers(page) == 4_920_000
    assert T.own_subscribers('"accessibilityLabel":"404 thousand subscribers, 169 videos"') == 404_000
    assert T.own_subscribers('"accessibilityLabel":"812 subscribers, 9 videos"') == 812
    assert T.own_subscribers('{"simpleText":"155K subscribers"}') is None


def test_view_sorted_results_that_drift_are_dropped():
    rows = [dict(title="I Survived 100 Days in Minecraft"), dict(title="Amelia Earhart: what we know")]
    assert T.on_topic(rows, "amelia earhart plane found") == rows[1:]
    cooper = [dict(title="Dyatlov Pass mystery"), dict(title="D.B. Cooper vanished")]
    assert T.on_topic(cooper, "db cooper mystery", "cooper") == cooper[1:]


def test_unknown_subscriber_count_is_never_a_small_channel():
    row = dict(views=900_000, channel_id="x", title="t")
    assert T.summarise([row], [row], [], {"x": None})["small_wins"] == 0
    assert T.summarise([row], [row], [], {"x": 5_000})["small_wins"] == 1


def test_english_filter():
    assert T.english("The Genius Escape of Alcatraz Prison") and T.english("How Red Bull Built Its Empire 😱")
    assert not T.english("El Hombre que Hackeó al Pentágono")
    assert not T.english("अल्काट्राज: The Impossible Alcatraz Escape")
    assert not T.english("IMPERIOS OLVIDADOS")


def test_a_missing_ytdlp_stops_aloud_instead_of_finding_nothing(monkeypatch):
    import importlib.util, sys
    from pathlib import Path
    import pytest
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import month, outliers, topics
    monkeypatch.setattr(importlib.util, "find_spec", lambda name: None)
    for call in (lambda: topics.search("brooklyn bridge"), lambda: outliers.usual("UC1"), lambda: month.listing("https://www.youtube.com/@x/videos", 5)):
        with pytest.raises(SystemExit, match="yt-dlp is missing"):
            call()

"""Checks on the analysis maths and the honesty of its failure reporting.

No network: everything here runs on synthetic metadata so the suite stays
fast and does not depend on YouTube being reachable or in a good mood.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from ytscout.analyse import opportunity_score, report, watch_hours_needed  # noqa: E402
from ytscout.fetch import Channel, HydrateStats, Video, normalise_channel_url  # noqa: E402


def _vid(i: int, views: int, mins: float, title: str, date: str | None = None) -> Video:
    return Video(
        id=f"id{i}", title=title, duration=mins * 60,
        view_count=views, upload_date=date,
    )


def _channel(videos, subs=10_000) -> Channel:
    return Channel(name="Test", channel_id="UC0", subscribers=subs,
                   url="https://youtube.com/@test", videos=videos)


# --- the watch-hour arithmetic, which the whole plan rests on ---------------

def test_8000_hours_is_480000_minutes():
    m = watch_hours_needed(median_views=1, median_minutes=1.0, avd=1.0)
    assert m["views_for_8000h"] == 480_000


def test_longer_videos_need_proportionally_fewer_views():
    ten = watch_hours_needed(1, 10.0, avd=0.4)["views_for_8000h"]
    twenty = watch_hours_needed(1, 20.0, avd=0.4)["views_for_8000h"]
    assert twenty * 2 == ten


def test_halving_retention_doubles_the_views_needed():
    high = watch_hours_needed(1, 20.0, avd=0.40)["views_for_8000h"]
    low = watch_hours_needed(1, 20.0, avd=0.20)["views_for_8000h"]
    assert low == high * 2


def test_known_case_20min_at_40pct():
    m = watch_hours_needed(1, 20.0, avd=0.40)
    assert m["minutes_per_view"] == 8.0
    assert m["views_for_8000h"] == 60_000


# --- report structure -------------------------------------------------------

def test_shorts_are_excluded_from_long_form_stats():
    vids = [_vid(i, 1000, 0.5, "short") for i in range(5)]
    vids += [_vid(i + 5, 1000, 18, "long") for i in range(5)]
    r = report(_channel(vids))
    assert r.sampled == 5
    assert any("excluded 5 Shorts" in n for n in r.notes)


def test_median_and_outlier_ratio():
    vids = [_vid(i, v, 15, "t") for i, v in enumerate([100, 200, 300, 400, 10_000])]
    r = report(_channel(vids))
    assert r.median_views == 300
    assert r.max_views == 10_000
    assert r.outlier_ratio and r.outlier_ratio > 1


def test_views_per_sub_is_computed():
    vids = [_vid(i, 50_000, 15, "t") for i in range(5)]
    r = report(_channel(vids, subs=10_000))
    assert r.views_per_sub == 5.0


def test_cadence_from_dates():
    dates = ["20260101", "20260201", "20260301", "20260401"]
    vids = [_vid(i, 1000, 15, "t", d) for i, d in enumerate(dates)]
    r = report(_channel(vids))
    assert r.first_seen == "2026-01-01"
    assert r.last_seen == "2026-04-01"
    assert r.uploads_per_month and 1.0 < r.uploads_per_month < 1.6


def test_missing_dates_are_flagged_not_guessed():
    vids = [_vid(i, 1000, 15, "t") for i in range(5)]
    r = report(_channel(vids))
    assert r.uploads_per_month is None
    assert any("no upload dates" in n for n in r.notes)


def test_title_patterns_extracted():
    vids = [
        _vid(0, 1000, 15, "Why Rome Fell in 5 Days?"),
        _vid(1, 1000, 15, "Why Rome Built 7 Walls"),
        _vid(2, 1000, 15, "The Lost City of Gold"),
    ]
    r = report(_channel(vids))
    assert r.pct_numeric_titles == 2 / 3
    assert r.pct_question_titles == 1 / 3


# --- scoring ----------------------------------------------------------------

def test_young_overperforming_channel_scores_above_old_coasting_one():
    young = report(_channel(
        [_vid(i, 80_000, 18, "t", d) for i, d in enumerate(
            ["20260301", "20260401", "20260501", "20260601"])],
        subs=15_000,
    ))
    old = report(_channel(
        [_vid(i, 2_000, 4, "t", d) for i, d in enumerate(
            ["20200301", "20210401", "20230501", "20260601"])],
        subs=500_000,
    ))
    assert opportunity_score(young)[0] > opportunity_score(old)[0]


def test_score_explains_itself():
    r = report(_channel([_vid(i, 80_000, 18, "t") for i in range(5)], subs=10_000))
    score, why = opportunity_score(r)
    assert why, "a score with no stated reasons is not reviewable"


# --- failure honesty --------------------------------------------------------

def test_hydrate_stats_reports_bot_blocks():
    st = HydrateStats(attempted=6, succeeded=0, blocked=6)
    assert not st.ok
    assert "bot check" in st.summary()
    assert "0/6" in st.summary()


def test_hydrate_stats_ok_when_most_succeed():
    assert HydrateStats(attempted=6, succeeded=5, blocked=1).ok


# --- url handling -----------------------------------------------------------

def test_channel_url_normalisation():
    want = "https://www.youtube.com/@x/videos"
    for given in ("@x", "x", "https://www.youtube.com/@x",
                  "https://www.youtube.com/@x/", "https://www.youtube.com/@x/videos"):
        assert normalise_channel_url(given) == want


if __name__ == "__main__":
    import pytest

    raise SystemExit(pytest.main([__file__, "-v"]))

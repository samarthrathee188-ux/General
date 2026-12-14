"""Turn raw channel metadata into the few numbers that decide a niche.

The question these metrics answer is narrow: *could a new channel with no
audience win here in the next twelve months?* Not "is this channel big."
Big channels are evidence of a past opportunity; what you want is evidence
of a present one.
"""

from __future__ import annotations

import datetime as dt
import re
import statistics as stats
from collections import Counter
from dataclasses import dataclass

from .fetch import Channel, Video

STOPWORDS = {
    "the", "a", "an", "of", "and", "or", "to", "in", "on", "for", "is", "was",
    "that", "this", "it", "with", "at", "by", "from", "as", "be", "are", "but",
    "you", "your", "i", "we", "they", "he", "she", "his", "her", "их", "how",
    "what", "why", "who", "when", "where", "did", "do", "does", "can", "will",
}


def _ints(vs: list[Video], attr: str) -> list[float]:
    return [float(getattr(v, attr)) for v in vs if getattr(v, attr) is not None]


@dataclass
class ChannelReport:
    name: str
    url: str
    subscribers: int | None
    sampled: int

    median_views: float | None
    p90_views: float | None
    max_views: float | None
    outlier_ratio: float | None       # p90 / median
    views_per_sub: float | None       # median views / subscribers

    median_minutes: float | None
    long_form_share: float | None     # share of sample >= 10 min

    first_seen: str | None            # earliest upload_date in sample
    last_seen: str | None
    uploads_per_month: float | None
    months_active: float | None

    title_median_chars: float | None
    title_starts: list[tuple[str, int]]
    title_phrases: list[tuple[str, int]]
    pct_numeric_titles: float | None
    pct_question_titles: float | None

    best: list[Video]
    worst: list[Video]
    notes: list[str]


def _parse_date(s: str | None) -> dt.date | None:
    if not s or len(s) != 8 or not s.isdigit():
        return None
    try:
        return dt.date(int(s[:4]), int(s[4:6]), int(s[6:]))
    except ValueError:
        return None


def _phrases(titles: list[str], n: int = 2, top: int = 8) -> list[tuple[str, int]]:
    counter: Counter[str] = Counter()
    for t in titles:
        words = [w for w in re.findall(r"[a-z']+", t.lower()) if w not in STOPWORDS]
        for i in range(len(words) - n + 1):
            counter[" ".join(words[i : i + n])] += 1
    return [(p, c) for p, c in counter.most_common(top) if c > 1]


def report(channel: Channel, exclude_shorts: bool = True) -> ChannelReport:
    vids = list(channel.videos)
    notes: list[str] = []

    if exclude_shorts:
        before = len(vids)
        vids = [v for v in vids if (v.duration or 0) >= 70 or v.duration is None]
        if before != len(vids):
            notes.append(f"excluded {before - len(vids)} Shorts (<70s)")

    if not vids:
        raise ValueError("no videos to analyse")

    views = _ints(vids, "view_count")
    mins = [v.minutes for v in vids if v.minutes is not None]

    median_views = stats.median(views) if views else None
    p90 = None
    if len(views) >= 5:
        p90 = sorted(views)[int(len(views) * 0.9) - 1]
    elif views:
        p90 = max(views)

    dates = sorted(d for d in (_parse_date(v.upload_date) for v in vids) if d)
    uploads_per_month = months_active = None
    if len(dates) >= 2:
        span_days = (dates[-1] - dates[0]).days
        if span_days > 0:
            months_active = span_days / 30.44
            uploads_per_month = len(dates) / months_active
    elif dates:
        notes.append("only one dated video; cadence unknown")
    else:
        notes.append("no upload dates in sample - run with --dates for cadence")

    titles = [v.title for v in vids if v.title]
    starts = Counter(
        " ".join(t.split()[:2]).lower() for t in titles if len(t.split()) >= 2
    )

    by_views = sorted(
        (v for v in vids if v.view_count is not None),
        key=lambda v: v.view_count or 0,
        reverse=True,
    )

    long_share = None
    if mins:
        long_share = sum(1 for m in mins if m >= 10) / len(mins)

    return ChannelReport(
        name=channel.name,
        url=channel.url,
        subscribers=channel.subscribers,
        sampled=len(vids),
        median_views=median_views,
        p90_views=p90,
        max_views=max(views) if views else None,
        outlier_ratio=(p90 / median_views) if (p90 and median_views) else None,
        views_per_sub=(median_views / channel.subscribers)
        if (median_views and channel.subscribers) else None,
        median_minutes=stats.median(mins) if mins else None,
        long_form_share=long_share,
        first_seen=dates[0].isoformat() if dates else None,
        last_seen=dates[-1].isoformat() if dates else None,
        uploads_per_month=uploads_per_month,
        months_active=months_active,
        title_median_chars=stats.median([len(t) for t in titles]) if titles else None,
        title_starts=[(s, c) for s, c in starts.most_common(6) if c > 1],
        title_phrases=_phrases(titles),
        pct_numeric_titles=(
            sum(1 for t in titles if re.search(r"\d", t)) / len(titles) if titles else None
        ),
        pct_question_titles=(
            sum(1 for t in titles if "?" in t) / len(titles) if titles else None
        ),
        best=by_views[:5],
        worst=by_views[-5:][::-1],
        notes=notes,
    )


def watch_hours_needed(
    median_views: float, median_minutes: float, avd: float = 0.35
) -> dict:
    """How a channel at this performance tracks toward 8,000 watch hours.

    avd is average view duration as a fraction. It is an assumption - YouTube
    does not publish other channels' retention - so it is a parameter, and
    the caller should vary it rather than trust one figure.
    """
    minutes_per_view = median_minutes * avd
    hours_per_video = (median_views * minutes_per_view) / 60.0
    return {
        "minutes_per_view": round(minutes_per_view, 2),
        "hours_per_video": round(hours_per_video, 1),
        "videos_for_8000h": (
            round(8000 / hours_per_video, 1) if hours_per_video > 0 else None
        ),
        "views_for_8000h": (
            round(480_000 / minutes_per_view) if minutes_per_view > 0 else None
        ),
    }


def opportunity_score(r: ChannelReport) -> tuple[float, list[str]]:
    """Heuristic: does this channel look like a *copyable, current* opening?

    Deliberately rewards young channels that outperform their subscriber
    count, because that is the signature of a format the algorithm is
    pushing rather than an audience someone spent years building.

    This ranks candidates for you to read. It is not a verdict.
    """
    score = 0.0
    why: list[str] = []

    if r.views_per_sub is not None:
        if r.views_per_sub >= 3:
            score += 4; why.append(f"views are {r.views_per_sub:.1f}x subs - algorithm-driven, not audience-driven")
        elif r.views_per_sub >= 1:
            score += 2.5; why.append(f"views {r.views_per_sub:.1f}x subs - healthy reach beyond subscribers")
        elif r.views_per_sub < 0.3:
            score -= 2; why.append("views well below sub count - coasting on an old audience")

    if r.months_active is not None:
        if r.months_active <= 14:
            score += 3.5; why.append(f"channel is young (~{r.months_active:.0f} months of uploads sampled)")
        elif r.months_active <= 30:
            score += 1.5

    if r.median_minutes is not None and 10 <= r.median_minutes <= 30:
        score += 2; why.append(f"median {r.median_minutes:.0f} min - watch-hour efficient")
    elif r.median_minutes is not None and r.median_minutes < 5:
        score -= 1.5; why.append("short videos - poor watch-hour yield")

    if r.long_form_share is not None and r.long_form_share >= 0.8:
        score += 1

    if r.outlier_ratio is not None and r.outlier_ratio >= 3:
        score += 1.5; why.append(f"top videos {r.outlier_ratio:.1f}x the median - format rewards good picks")

    if r.uploads_per_month is not None:
        if r.uploads_per_month <= 9:
            score += 1.5; why.append(f"~{r.uploads_per_month:.1f} uploads/month - matchable part-time")
        elif r.uploads_per_month > 20:
            score -= 2; why.append(f"~{r.uploads_per_month:.0f} uploads/month - a team, not a person")

    if r.median_views is not None and r.median_views >= 20_000:
        score += 1.5

    return round(score, 2), why

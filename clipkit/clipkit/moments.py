"""Pick candidate clip windows from a word-level transcript.

This is a cheap local shortlist, not a judgement of what is funny. It exists
so you review twenty ranked candidates instead of scrubbing a two-hour
source. Final selection stays human: that is the part that decides whether a
clip earns.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .transcribe import Segment, Word

# Openers that tend to precede a self-contained point.
HOOK_PATTERNS = [
    r"\bthe (?:reason|problem|truth|point|thing) (?:is|was)\b",
    r"\bnobody (?:talks about|tells you|knows)\b",
    r"\bmost people (?:don'?t|never|think)\b",
    r"\bhere'?s (?:the|why|what|how)\b",
    r"\bi (?:was|used to|never|almost)\b",
    r"\bwhat (?:actually|really) happen",
    r"\bthe (?:first|biggest|worst|best) (?:time|thing|mistake)\b",
    r"\blet me (?:tell you|explain)\b",
    r"\bthat'?s when\b",
    r"\bturns out\b",
    r"\bi'?ll be honest\b",
    r"\bno one\b",
]

PAYOFF_PATTERNS = [
    r"\b\d+(?:[.,]\d+)?\s*(?:percent|%|million|billion|thousand|k|x)\b",
    r"\b(?:insane|crazy|wild|unbelievable|ridiculous|brutal)\b",
    r"\b(?:never|always|everyone|nobody|literally)\b",
]


@dataclass
class Moment:
    start: float
    end: float
    text: str
    score: float
    reasons: list[str]

    @property
    def duration(self) -> float:
        return self.end - self.start


def _window_text(words: list[Word]) -> str:
    return " ".join(w.text for w in words)


def find_moments(
    segments: list[Segment],
    min_len: float = 18.0,
    max_len: float = 55.0,
    top_k: int = 20,
) -> list[Moment]:
    """Return the top_k non-overlapping candidate windows, best first."""
    words: list[Word] = [w for s in segments for w in s.words]
    if not words:
        return []

    # Sentence-ish boundaries make better clip edges than arbitrary cuts.
    starts = [0] + [
        i + 1
        for i, w in enumerate(words[:-1])
        if w.text.endswith((".", "!", "?")) or (words[i + 1].start - w.end) > 0.7
    ]

    candidates: list[Moment] = []
    for si in starts:
        for ei in range(si + 8, min(si + 260, len(words))):
            dur = words[ei].end - words[si].start
            if dur < min_len:
                continue
            if dur > max_len:
                break
            win = words[si : ei + 1]
            text = _window_text(win)
            low = text.lower()

            score = 0.0
            reasons: list[str] = []

            for pat in HOOK_PATTERNS:
                if re.search(pat, low[:160]):
                    score += 3.0
                    reasons.append("opens on a hook")
                    break

            payoffs = sum(1 for p in PAYOFF_PATTERNS if re.search(p, low))
            if payoffs:
                score += 1.5 * payoffs
                reasons.append("concrete payoff")

            if low.rstrip().endswith((".", "!", "?")):
                score += 1.0
                reasons.append("lands on a full stop")

            # Dense speech holds attention; long gaps kill it.
            wps = len(win) / max(dur, 0.1)
            if 2.6 <= wps <= 4.4:
                score += 1.5
                reasons.append("steady pace")
            elif wps < 1.9:
                score -= 2.0

            gaps = [
                win[i + 1].start - win[i].end
                for i in range(len(win) - 1)
                if win[i + 1].start - win[i].end > 1.1
            ]
            if gaps:
                score -= 1.2 * len(gaps)

            # 25-40s is the sweet spot for campaign minimums with retention.
            if 25.0 <= dur <= 40.0:
                score += 1.2

            if "?" in text[:120]:
                score += 0.8
                reasons.append("question up front")

            candidates.append(
                Moment(
                    start=round(words[si].start, 2),
                    end=round(words[ei].end, 2),
                    text=text,
                    score=round(score, 2),
                    reasons=sorted(set(reasons)),
                )
            )

    candidates.sort(key=lambda m: m.score, reverse=True)

    chosen: list[Moment] = []
    for cand in candidates:
        if any(not (cand.end <= c.start or cand.start >= c.end) for c in chosen):
            continue
        chosen.append(cand)
        if len(chosen) >= top_k:
            break
    return chosen

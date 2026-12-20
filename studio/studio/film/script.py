"""Parse a .film.md script into beats.

A beat is one visual plus the narration spoken over it. The format is
Markdown so a person and Claude can both write it without a schema:

    ---
    title: The Diamond Crash Nobody in the Trade Will Talk About
    ---

    ## Cold open

    [img: images/01-rough.jpg]
    In twenty twenty two a one carat rough stone sold for about...

    [card: ROUGH DIAMOND PRICES | 2022 to 2026 | down 74 per cent]
    That is not a correction. That is a collapse.

Directives
    [img: path]              still image, held with a slow push-in
    [card: A | B | C]        full-frame data card, up to three lines
    [title: TEXT | SUB]      chapter title card
    [clip: path]             pre-rendered silent shot (1920x1080 h264 30fps), trimmed
                             or held on its last frame to the narration's length
    [gfx: NAME | k=v | ...]  animated graphic (parsed and checked here; rendered later)
    ## Heading               chapter marker, written into the description

A visual holds until the next directive, so one image can carry several
paragraphs. Narration is everything that is not a directive or a heading.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from pathlib import Path

DIRECTIVE = re.compile(r"^\[(img|card|title|gfx|clip)\s*:\s*(.+?)\]\s*$", re.I)
MEASURED_WPM = 197.7   # Piper en_US-ryan-high over the full 3,937-word video-two script
# 173.1 was the rate of en_US-lessac-medium, the voice before ryan-high. Keeping it
# made check over-estimate every film by about 14%: video two was called 22.7 min
# and came out at 21:15. Re-measure and change this if the narrator changes again.


def _gfx_components() -> frozenset:
    """Whatever graphics.register() has been given: no list to keep in step."""
    from .graphics import components
    return frozenset(components())
HEADING = re.compile(r"^##\s+(.+?)\s*$")
FRONT = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)


class ScriptError(ValueError):
    pass


@dataclass
class Beat:
    kind: str                 # "img" | "card" | "title" | "gfx" | "clip"
    value: str                # path, or the card's raw "A | B | C"
    text: str = ""            # narration spoken over this visual
    chapter: str | None = None
    index: int = 0

    @property
    def component(self) -> str:
        """The graphic's name: the word before the first pipe. Gfx beats only."""
        return self.value.split("|", 1)[0].strip().lower()

    @property
    def lines(self) -> list[str]:
        """Card and title text, split on the pipe. For a gfx beat, the parts
        after the component name."""
        parts = [p.strip() for p in self.value.split("|") if p.strip()]
        return parts[1:] if self.kind == "gfx" else parts

    @property
    def words(self) -> int:
        return len(self.text.split())


@dataclass
class FilmScript:
    title: str
    beats: list[Beat] = field(default_factory=list)
    meta: dict[str, str] = field(default_factory=dict)

    @property
    def words(self) -> int:
        return sum(b.words for b in self.beats)

    @property
    def estimated_minutes(self) -> float:
        # Measured: piper en_US-lessac-medium at default settings runs
        # 197.7 wpm, measured over the full 3,937-word video-two script.
        # Real durations replace this as soon as the narration is generated.
        return self.words / MEASURED_WPM

    def chapters(self) -> list[str]:
        seen, out = set(), []
        for b in self.beats:
            if b.chapter and b.chapter not in seen:
                seen.add(b.chapter)
                out.append(b.chapter)
        return out


def parse(text: str) -> FilmScript:
    meta: dict[str, str] = {}
    m = FRONT.match(text)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip()
        text = text[m.end():]

    beats: list[Beat] = []
    chapter: str | None = None
    current: Beat | None = None
    pending: list[str] = []

    def flush() -> None:
        # Only write when there is something to write. A heading flushes the
        # beat above it, and the next directive flushes again straight after;
        # an unconditional assignment would blank what the first one just set.
        if current is not None and pending:
            current.text = " ".join(" ".join(pending).split())
        pending.clear()

    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue

        h = HEADING.match(line)
        if h:
            flush()
            chapter = h.group(1)
            continue

        d = DIRECTIVE.match(line)
        if d:
            flush()
            current = Beat(kind=d.group(1).lower(), value=d.group(2).strip(),
                           chapter=chapter, index=len(beats))
            beats.append(current)
            continue

        if line.startswith(("#", ">")):
            continue  # other Markdown furniture is not narration

        if current is None:
            raise ScriptError(
                f"narration before any visual directive: {line[:60]!r}. "
                "Start the script with an [img: ...] or [title: ...] line."
            )
        pending.append(line)

    flush()

    if not beats:
        raise ScriptError("no visual directives found - the script is empty")

    title = meta.get("title") or "Untitled"
    return FilmScript(title=title, beats=beats, meta=meta)


def load(path: str | Path) -> FilmScript:
    return parse(Path(path).read_text(encoding="utf-8"))


def _check_gfx(b: Beat, root: Path) -> list[str]:
    """Validate a graphic's arguments now, so a bad one fails here and not
    twenty minutes into a render. No narration audio exists yet, so the beat's
    length is estimated from its word count."""
    from .build import FilmSpec
    from .graphics import DOC_MIN_SECONDS, GraphicError, beat_spec

    fs = FilmSpec()   # one source of truth: check can never drift from build
    WPM, TAIL, CARD_HOLD = fs.wpm, fs.tail, fs.card_hold
    est = (b.words / WPM) * 60.0 + TAIL if b.words else CARD_HOLD
    try:
        # Validate everything else at a length that cannot trip the duration
        # rule, so the duration problem is reported once, in plain words.
        beat_spec(b, root, max(est, DOC_MIN_SECONDS)).validate()
    except GraphicError as e:
        return [f"beat {b.index}: {e}"]
    if b.component == "doc" and est < DOC_MIN_SECONDS:
        need = math.ceil((DOC_MIN_SECONDS - TAIL) / 60.0 * WPM)
        return [
            f"beat {b.index}: doc needs at least {DOC_MIN_SECONDS:.1f} s on screen to be "
            f"readable, but its narration has {b.words} words (about {est:.1f} s). "
            f"Write about {need} words for it (add roughly {need - b.words} more)."
        ]
    return []


def _check_clip(b: Beat, root: Path) -> list[str]:
    from .build import BuildError, FilmSpec, verify_clip
    p = (root / b.value).resolve()
    if not p.exists():
        return [f"beat {b.index}: clip not found - {b.value}"]
    try:
        verify_clip(p, FilmSpec(), b.index)
    except BuildError as e:
        return [str(e)]
    return []


# --------------------------------------------------- the slideshow detector ---
# The laws below are ported from bang-motion (MIT, Bang Tutorial), whose
# references/anti-ppt.md names the failure mode our first two films had:
#
#   "One image + one sentence per scene, changing every scene -> still a
#    slideshow even if the camera moves."
#   "Ken Burns as the only motion -> PPT."
#   "No subject persisting between scenes: nothing is carried for the viewer."
#
# A script can satisfy every other rule in this file and still be a slideshow,
# so these are measured from the beat list rather than left to judgement.
# They are warnings, not errors: a film may have a good reason. But the
# default must be that a slideshow is visible before it is rendered.

STATIC_KINDS = frozenset({"statement", "quote", "stat", "delta"})
RUN_LIMIT = 3            # consecutive beats on one component
STATIC_SHARE = 0.55      # share of beats that are a still image or flat card
MOTION_GAP_S = 180.0     # seconds a film may run with nothing that moves


def _visual_kind(b: "Beat") -> str:
    """What the viewer sees, collapsed to one word per beat."""
    return b.component if b.kind == "gfx" else b.kind


def slideshow_warnings(script: "FilmScript") -> list[str]:
    """Measure the three slideshow signatures that this format can see."""
    beats = [b for b in script.beats if b.kind != "title"]
    if len(beats) < 6:
        return []
    out: list[str] = []

    # 1. a run of one component. Four statements in a row is a deck.
    run_start, run_kind, run = 0, _visual_kind(beats[0]), 1
    runs: list[tuple[str, int, int]] = []
    for i in range(1, len(beats) + 1):
        kind = _visual_kind(beats[i]) if i < len(beats) else None
        if kind == run_kind:
            run += 1
            continue
        if run > RUN_LIMIT:
            runs.append((run_kind, beats[run_start].index, run))
        if i < len(beats):
            run_start, run_kind, run = i, kind, 1
    for kind, first, n in runs:
        out.append(
            f"beats {first}+: {n} '{kind}' beats in a row. Past {RUN_LIMIT} the "
            f"viewer reads a deck, not a film; break the run with a different "
            f"visual or carry one subject across them"
        )

    # 2. the share of the film that does not move.
    static = sum(1 for b in beats if b.kind == "img" or _visual_kind(b) in STATIC_KINDS)
    share = static / len(beats)
    if share > STATIC_SHARE:
        out.append(
            f"{static} of {len(beats)} beats are a still or a flat card "
            f"({share:.0%}); above {STATIC_SHARE:.0%} the film reads as a "
            f"slideshow with lighting. Give some of them a camera move "
            f"(studio/parallax.py) or a graphic that builds"
        )

    # 3. a long stretch with nothing moving in it.
    wpm = MEASURED_WPM
    gap, gap_from, elapsed = 0.0, beats[0].index, 0.0
    worst = (0.0, beats[0].index)
    for b in beats:
        secs = len(b.text.split()) / wpm * 60.0 if b.text else 2.0
        elapsed += secs
        if b.kind == "clip" or _visual_kind(b) in {"ledger", "bars", "timeline", "doc"}:
            gap, gap_from = 0.0, b.index
        else:
            gap += secs
            if gap > worst[0]:
                worst = (gap, gap_from)
    if worst[0] > MOTION_GAP_S:
        out.append(
            f"beats {worst[1]}+: {worst[0] / 60:.1f} minutes pass with nothing "
            f"that moves or builds. Put a clip, a ledger, bars, a timeline or a "
            f"document somewhere in that stretch"
        )
    return out


def check(script: FilmScript, root: Path) -> list[str]:
    """Problems worth stopping for, before anything is rendered."""
    problems: list[str] = []
    for b in script.beats:
        if b.kind == "img":
            p = (root / b.value).resolve()
            if not p.exists():
                problems.append(f"beat {b.index}: image not found - {b.value}")
        elif b.kind == "clip":
            problems.extend(_check_clip(b, root))
        elif b.kind == "gfx":
            known = _gfx_components()
            if b.component not in known:
                problems.append(
                    f"beat {b.index}: unknown graphic '{b.component}'; "
                    f"expected one of {sorted(known)}"
                )
            else:
                problems.extend(_check_gfx(b, root))
        else:
            if not b.lines:
                problems.append(f"beat {b.index}: {b.kind} has no text")
            elif len(b.lines) > 3:
                problems.append(
                    f"beat {b.index}: {b.kind} has {len(b.lines)} lines; three is the most that reads"
                )
        if b.kind == "img" and not b.text:
            problems.append(f"beat {b.index}: image with no narration over it")
    return problems

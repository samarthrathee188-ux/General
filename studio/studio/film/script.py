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

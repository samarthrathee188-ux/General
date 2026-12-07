"""Word-level animated captions as an ASS subtitle file.

Burned in with ffmpeg's `subtitles` filter. ASS is used rather than drawtext
because it gives per-word timing, outlines and scale animation in one pass,
which keeps CPU render time down.

Style notes that matter for short-form retention:
  * 2-3 words on screen at a time, so the eye never scans
  * the active word pops in scale and colour
  * caption block sits above the bottom UI furniture of each app
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from .transcribe import Word


@dataclass
class CaptionStyle:
    font: str = "DejaVu Sans"
    size: int = 74
    # Style-line colours are &HAABBGGRR; inline \c overrides are &HBBGGRR&.
    primary: str = "&H00FFFFFF"       # white
    primary_inline: str = "&HFFFFFF&"
    highlight: str = "&H0000F0FF"     # yellow
    highlight_inline: str = "&H00F0FF&"
    outline_colour: str = "&H00000000"
    outline: int = 5
    shadow: int = 2
    # Distance from the bottom of a 1920px-tall frame. Instagram and TikTok
    # overlay their own UI across roughly the bottom 420px, so sit above it.
    margin_v: int = 520
    words_per_card: int = 3
    pop_scale: int = 112              # percent, applied to the active word
    uppercase: bool = True
    # A card lingers after its last word so captions never blink out between
    # cards; capped so a long pause still clears the screen.
    hold_after: float = 0.7


def _ass_time(t: float) -> str:
    t = max(0.0, t)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):d}:{int(m):02d}:{s:05.2f}"


def _escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("{", "(").replace("}", ")")


def _cards(words: list[Word], per_card: int) -> list[list[Word]]:
    """Group words into cards, breaking early on a long pause or sentence end."""
    cards: list[list[Word]] = []
    current: list[Word] = []
    for w in words:
        current.append(w)
        ends_sentence = w.text.endswith((".", "!", "?", ","))
        long_gap = False
        if len(current) > 1:
            long_gap = (w.start - current[-2].end) > 0.45
        if len(current) >= per_card or ends_sentence or long_gap:
            cards.append(current)
            current = []
    if current:
        cards.append(current)
    return cards


def build_ass(
    words: list[Word],
    width: int = 1080,
    height: int = 1920,
    style: CaptionStyle | None = None,
) -> str:
    """Render word-timed captions to an ASS document."""
    st = style or CaptionStyle()

    header = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {width}
PlayResY: {height}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Pop,{st.font},{st.size},{st.primary},{st.primary},{st.outline_colour},&H64000000,-1,0,0,0,100,100,0,0,1,{st.outline},{st.shadow},2,80,80,{st.margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

    lines: list[str] = []
    cards = _cards(words, st.words_per_card)
    for ci, card in enumerate(cards):
        next_start = cards[ci + 1][0].start if ci + 1 < len(cards) else None
        # Where the card as a whole leaves the screen.
        card_end = card[-1].end + st.hold_after
        if next_start is not None:
            # Never run into the next card: that would double-render.
            card_end = min(card_end, next_start)
        else:
            card_end = max(card_end, card[-1].end + 0.12)
        card_end = max(card_end, card[-1].start + 0.08)

        for active_idx, active in enumerate(card):
            start = active.start
            if active_idx + 1 < len(card):
                end = card[active_idx + 1].start
            else:
                end = card_end
            if end <= start:
                continue

            parts: list[str] = []
            for i, w in enumerate(card):
                text = w.text.upper() if st.uppercase else w.text
                text = _escape(text)
                if i == active_idx:
                    parts.append(
                        f"{{\\c{st.highlight_inline}\\fscx{st.pop_scale}\\fscy{st.pop_scale}}}"
                        f"{text}"
                        f"{{\\c{st.primary_inline}\\fscx100\\fscy100}}"
                    )
                else:
                    parts.append(text)
            body = " ".join(parts)
            # Short fade only on the card's first word, so it appears rather
            # than flickers on every word change.
            fade = "{\\fad(90,0)}" if active_idx == 0 else ""
            lines.append(
                f"Dialogue: 0,{_ass_time(start)},{_ass_time(end)},Pop,,0,0,0,,{fade}{body}"
            )

    return header + "\n".join(lines) + "\n"


def write_ass(words: list[Word], path: str | Path, **kwargs) -> Path:
    path = Path(path)
    path.write_text(build_ass(words, **kwargs), encoding="utf-8")
    return path

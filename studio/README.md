# studio

Production kit for a faceless long-form YouTube channel.

## Thumbnails

```bash
python thumb.py make  "Rome's Lost Recipe" --bg source.jpg
python thumb.py ab    "Variant A" "Variant B" "Variant C" --bg source.jpg
python thumb.py check existing.jpg
```

Built to YouTube's **current** published spec (verified 14 Dec 2026), which
is not what most guides say:

| | Official now | Guides still say |
|---|---|---|
| Resolution | **3840 × 2160** | 1280 × 720 |
| Min width | 640 px | — |
| Max size | **50 MB** | 2 MB |

### The 168px rule

Every render writes a **legibility strip** — the thumbnail at 168, 246 and
360 px, side by side. 168 px is about how wide a suggested video is on a
phone, so it is the only size that decides your click-through.

> If you can't read the headline in the leftmost tile, the design failed.

The tool enforces that rather than suggesting it:

- caps headlines at **four words** and says so
- checks text/background contrast with the WCAG ratio and warns below 4.5:1
- rejects widths under 640 px, flags non-16:9 and oversize files
- covers and crops backgrounds, never distorts them

The contrast function is validated in the tests against published WCAG
values (white on black = 21.0, identical colours = 1.0).

## Tests

```bash
python -m pytest tests/ -q
```

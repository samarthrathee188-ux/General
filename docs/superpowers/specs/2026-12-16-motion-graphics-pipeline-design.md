# Varnish motion-graphics pipeline — design

**Date:** 16 December 2026
**Status:** awaiting approval

## Intent and why

Varnish has a script tool (`studio/film.py`) that turns a `.film.md` script
into a narrated film of stills with Ken Burns moves, data cards, chapter
titles, captions and a mixed soundtrack. That output is competent and it is
not competitive. The channels this project is measured against — James Jani,
fern, MagnatesMedia — hold attention with motion: figures that count up,
charts that build, typography that lands on the beat, documents that
highlight themselves.

The owner is a student doing this alongside study, and intends to publish
roughly weekly. So the pipeline has to produce that quality **without a
designer in the loop and without per-video cost**, on a four-core Windows
laptop with no GPU.

**Why now:** video one is written and sourced. The script is built on primary
documents — an Anglo American results slide, a 10-K, a company history page —
and those documents are the channel's actual edge. Presenting them as static
screenshots wastes the edge. This pipeline is what turns research into a
watchable film.

## Goals

1. **Designer-level motion graphics**, generated from the script, with no
   manual design work per video.
2. **Weekly-sustainable**: a full rebuild after a script edit in minutes, not
   hours.
3. **Near-zero marginal cost**: no per-video spend for a normal episode.
4. **One command** produces an upload-ready MP4, SRT, chapters and description.
5. **House style enforced in code** — a Varnish film is recognisable as one.

## Non-goals

- Live-action footage, filming, or any on-camera presence.
- A GUI timeline editor. The script is the timeline.
- Frame-perfect manual animation. Components are parameterised, not bespoke.
- Shorts and vertical repurposing (separate work, `clipkit` already exists).

## Anti-goals — things that would make this a failure even if it worked

- **A pipeline that needs a human to "fix the timing" every episode.** That
  reintroduces the designer the whole project exists to avoid.
- **Templates so rigid every video looks identical.** Recognisable is the
  goal; monotonous is the failure.
- **Any per-video API spend that scales with runtime.** A 20-minute film must
  not cost credits to assemble, or the weekly cadence dies with the budget.
- **Motion for its own sake.** If a graphic does not make a number clearer, it
  is decoration, and decoration on a documentary reads as cheap.

## Constraints

| Constraint | Consequence |
|---|---|
| 4 CPU cores, no GPU, mid-spec laptop | Cannot render 20 min of full-frame animation per build |
| vidIQ: 150 credits/month; compose costs 1 credit per 4s | vidIQ cannot assemble a 20-minute film (that is 300 credits) |
| Owner's time is the scarcest input | No manual step may be required between script and MP4 |
| Channel rule: every figure traces to `sources.md` | Graphics render figures from the script; they never invent or round silently |
| Channel rule: every image needs a licence line | Generated graphics are first-party and need none — a reason to prefer them |
| Synthetic narration must be disclosed | Unchanged; packaging already handles it |

## Approaches considered

**A — The archival grade (fern).** Real footage, heavy colour grade,
restrained typography, long holds, sound design carrying the emotion.
*Trades off:* depends entirely on footage selection, which is a taste
judgement automation does not have, and on a stock/archive supply that costs
money or carries licensing risk. Rejected.

**B — The explainer (James Jani).** Animated charts, kinetic typography,
count-up figures, diagrams that build. Weight comes from making information
move. *Trades off:* needs a real component library and a design system up
front; footage becomes filler between graphics.

**C — The document thriller.** The primary documents are the visual: pages
drift, figures highlight themselves, redaction-style reveals. *Trades off:*
visually narrow over 20 minutes; risks looking like a slideshow of PDFs.

**Chosen: B, with C's document treatment folded in.** The owner picked this.
It matches the material — a film whose spine is a table of per-carat costs
wants that table to build on screen — and it is the cheapest to produce
well, because text and vector shapes are exactly what renders fast on a CPU
and still looks expensive. C alone would be visually thin across twenty
minutes; A alone depends on judgement the pipeline cannot supply.

## The design

### Shape

Three layers, composited by ffmpeg:

```
  overlay layer   transparent motion graphics (WebM, VP9 + alpha)
  base layer      stills with Ken Burns, or flat brand backgrounds
  audio           narration + music bed + sound design, normalised to -14 LUFS
```

**Only the graphic moments are rendered as animation** — roughly two to
three minutes of a twenty-minute film. Everything else is the existing fast
path. This is the decision that makes the whole thing viable on four cores:
a rebuild stays in minutes because ffmpeg compositing is cheap and only
changed graphics re-render.

### Script surface

One new directive, consistent with the existing four:

```
[gfx: stat | value=127 | unit=$ | label=REALISED PRICE PER CARAT | hold=4]
[gfx: ledger | 127 IN | 86 COST | 3 ROYALTIES | 48 OTHER | =-10 MARGIN]
[gfx: bars | 2024=24.7 | 2025=21.7 | unit=Mct | label=PRODUCTION]
[gfx: doc | src=images/09-anglo-results.jpg | highlight=0.41,0.62,0.30,0.05 ]
[gfx: quote | "DE BEERS BUILDS CONSUMER DEMAND" | De Beers, Our History ]
```

Existing scripts keep working untouched; `[card: ...]` stays as the cheap
static option.

### The component library

Ten components, each a Remotion composition with typed props, each obeying
the house motion rules:

| Component | What it does | Where video one uses it |
|---|---|---|
| `stat` | One hero figure, counts up, label beneath | "$127 a carat" |
| `ledger` | Rows stack, then a rule, then the total lands in lacquer red | **the −$10 per carat** |
| `bars` | Two to five bars grow from zero, labelled | production vs sales volume |
| `line` | Time series draws left to right | price index over years |
| `delta` | Two figures side by side, arrow and percentage between | revenue up 6%, EBITDA down |
| `quote` | Pull quote, source line, mark drawn on | "De Beers builds consumer demand" |
| `doc` | A document page, pushed in, a highlight sweeping onto one line | slide 39, the per-carat table |
| `timeline` | Dates march across, one lands | 1888 → 1939 → 1947 |
| `lower` | Lower third naming a source, enters and leaves | every document citation |
| `kinetic` | Narration text, word-by-word weight shift | the thesis line |

### House motion rules, enforced in the components

These are what separate "animated" from "designed", and they are code, not
guidance:

- **One entrance per element.** Fade plus slide, never fade plus slide plus
  scale.
- **Stagger is 80 ms.** Lists cascade; they do not arrive together.
- **Easing is a single spring** for entrances, linear for count-ups.
  Count-ups ease out over 1.2 s and land 200 ms before the narration
  says the number.
- **Nothing moves while a number is being read.** The move happens, then it
  holds. Motion under narration competes with it.
- **Lacquer red is reserved for the payoff.** If everything is red, nothing is.
- **Type is Inter** (SIL Open Font License — free, redistributable,
  no licence line needed in the video).

### Audio

- **Narration:** Piper, unchanged. Already approved, already measured at 179 wpm.
- **Music:** a small library of CC0 beds, built once and reused across
  episodes, ducked 12 dB under narration with a 400 ms fade. Zero per-video
  cost. One vidIQ-generated signature theme is an option at 25 credits, once.
- **Sound design:** short synthesised transients for graphic entrances,
  generated with ffmpeg rather than licensed. Quiet — about −24 dB under the
  bed.
- **Master:** unchanged at −14 LUFS.

### Cost and time budget

| Item | Per video |
|---|---|
| Narration | £0 |
| Graphics render | £0 |
| Music and sound design | £0 after the library is built |
| Stock stills | £0 (CC0/CC BY, licence lines recorded) |
| **Total** | **£0** |

Estimated build on four cores: graphics render roughly real-time per second
of animation, so ~3 minutes of graphics is ~3–5 minutes, plus the existing
~8 minutes for a 20-minute assembly. A script-only edit re-renders nothing.

### What is deliberately NOT in this pipeline

vidIQ's `compose` and `generate_video` are not the backbone — at 1 credit per
4 seconds they cannot carry a weekly 20-minute film on 150 credits a month.
They stay available for Shorts, for a one-off signature theme, and for
`find_broll` when a specific shot is genuinely needed.

## What is left to the builder

- Exact spring constants and the precise easing curve per component.
- The internal prop API of each Remotion composition.
- Whether graphics render as VP9+alpha WebM or PNG sequences — whichever
  composites faster and cleaner in testing.
- How `film.py` caches unchanged graphics between builds.
- The CC0 music shortlist.

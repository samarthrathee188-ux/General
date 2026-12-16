# Varnish motion-graphics pipeline — design

**Date:** 16 December 2026
**Status:** approved 16 December 2026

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

## Decisions the owner made

**Video one ships first, on the existing static path.** It is not held back
for this pipeline. The script is finished and sourced; a published film and
a real retention graph teach things no amount of tooling will. The
components are then applied to video two, and video one can be re-rendered
later if wanted, since its script does not change. This makes backward
compatibility with `[card:]` **load-bearing, not a courtesy**.

**Varnish films carry a music bed.** A quiet one, ducked 12 dB under
narration, drawn from a CC0 library built once and reused. Over twenty
minutes, silence under a synthetic voice gets wearing. This is a new
editorial decision for the channel, recorded here because nothing previously
settled it, and it means the measured -14.4 LUFS master has to be
re-measured: loudnorm after sidechain ducking does not behave like loudnorm
over bare narration.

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

**A graphic is its own beat, rendered full-frame.** *(My call. The first
draft described graphics as a transparent overlay on a running shot. A
review caught that this contradicts the existing architecture: in
`script.py` any directive ends the current beat, and `build.py` joins
per-beat MP4s with `ffmpeg -f concat -c copy`. Compositing onto a running
beat would force a re-encode of that beat and break the cheap concat the
whole viability argument rests on. Full-frame graphic beats are purely
additive: `timeline`, `chapter_list`, `from_script` and `build_audio` keep
working unchanged.)*

```
  beat types   img (still + Ken Burns) | card (static) | title | GFX (animated)
  audio        narration, plus later a bed and sound design, at -14 LUFS
```

**Only the graphic beats are rendered as animation** - roughly two to three
minutes of a twenty-minute film. Everything else stays on the existing fast
path, and unchanged graphics are cached between builds.

**This also resolves narration timing.** The house rule "the count-up lands
before the narration says the number" needs word-level timing, which this
project does not have and has deliberately avoided (`captions.py` apportions
cues by character count rather than transcribing our own narration). Because
a graphic is its own beat, it simply precedes the narration beat that
discusses it. The rule becomes an ordering fact, not a timing problem. No
forced alignment, no new dependency, and no author-supplied offsets, which
would have reintroduced exactly the per-episode human tuning that anti-goal
one forbids.

The one component that genuinely needs overlay-on-a-running-shot is `lower`
(a source caption under continuing narration). It is therefore deferred to
phase two, where it can be built with a per-beat re-encode confined to the
beats that use it.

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
| Narration | GBP 0 |
| Graphics render | GBP 0 |
| Music and sound design | GBP 0 after the library is built |
| Stock stills | GBP 0 (CC0/CC BY, licence lines recorded) |
| **Total** | **GBP 0** |

**Render throughput is the one number here that is not measured, and
`CLAUDE.md` says measured, not estimated.** Remotion drives headless
Chromium frame by frame, and alpha encoding is slow; on four cores without a
GPU it could plausibly run three to ten times slower than realtime rather
than at realtime. If it is five times slower, three minutes of graphics is
twenty minutes a build and the weekly cadence goal fails.

*My call: the first step of the plan is a throughput benchmark, not a
component.* Render one representative graphic at 1080p and measure. The
renderer choice is contingent on that number:

| Measured | Decision |
|---|---|
| Under about 2x realtime | Remotion, as designed |
| Over about 2x realtime | Generate frames in Python (Pillow/cairo) and encode with ffmpeg, removing the Node and Chromium toolchain entirely |

Building a ten-component Remotion library and then discovering the number
would waste the library. A script-only edit re-renders nothing either way.

### Shipping set

*My call:* **five components ship first** - `stat`, `ledger`, `bars`,
`quote` and `doc`. Those are the five video one actually uses. `line`,
`delta`, `timeline`, `kinetic` and `lower` are phase two. Ten components
built shallowly and five built to the standard of the house motion rules are
weeks apart, and the anti-goal about rigid templates argues for depth over
breadth.

`doc` ships with a small helper (`film.py pick-rect <image>`) that opens the
image, takes a click-drag and prints the directive line. Hand-measuring four
normalised coordinates per highlight in an image editor is per-video manual
design work, which anti-goal one forbids; without the helper, `doc` is not
shippable.

### Licensing

Remotion is **not** MIT. Its free tier covers individuals, non-profits and
for-profit organisations with **up to three employees**, commercial use
included; larger organisations need a paid company licence, counted across
all personnel whether or not they use it. Sources:
https://github.com/remotion-dev/remotion/blob/main/LICENSE.md
https://www.remotion.dev/pricing

A solo operator running a monetised channel qualifies for free use today.
**If Varnish ever becomes a company of four or more people, this needs
revisiting** - recorded here so it is not discovered late. Inter is SIL OFL
1.1 and its terms explicitly do not extend to documents produced with it, so
the films need no font attribution.

### Verification

Built and verified on Linux here, where ffmpeg, Node and Chromium are
present. The target is a four-core Windows laptop, which this session cannot
reach, so the benchmark above is an **owner-run step with a go/no-go on the
renderer**. Windows ffmpeg, headless Chromium and path handling stay
unverified until then; `preflight()` already fails loudly on a missing
libass and will be extended the same way.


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

# Varnish — brand sheet

Finalised 14 December 2026. Asset specs verified against YouTube's own
[Manage your channel branding](https://support.google.com/youtube/answer/10456525)
page on that date.

---

## Identity

**Name:** Varnish
**Handle:** take the first free of `@varnishfilms` · `@varnishdoc` · `@watchvarnish`
**Tagline:** The shine is the product.

### Bio

**Replaced on 25 December 2026 by `docs/channel-description.md`.** The text below is the old one, kept for history.


```
Varnish

The shine is the product. Nothing expensive is priced by accident.

Diamonds, gold, watches, handbags, art, wine — somebody built the story
that sets the price, and somebody else got rich on it. Some of it is real.
Some of it is a very good fake.

Varnish takes those apart: how the price was made, who defended it, what
it actually cost, and who paid.

Every figure comes from the public record — filings, court documents,
trade data — and the sources are listed in every description.

New film every week.

Not affiliated with any brand or person featured.
```

---

## Palette

| Role | Hex | Use |
|---|---|---|
| **Lacquer red** | `#D81E28` | Avatar field, banner field, thumbnail accent rule |
| **Ink** | `#0A0A0A` | The mark, banner type |
| Thumbnail base | `#1A1012` → `#070505` | Gradient behind thumbnail imagery |
| Thumbnail text | `#FFFFFF` | Headlines |

Red was chosen on three grounds. A varnish *is* a lacquer. It is the highest
contrast against the dark thumbnails that dominate this niche. And it is
unclaimed in the competitive set — **fern owns electric green, MagnatesMedia
owns orange.**

**Type:** Inter Display Black, with Inter Black and DejaVu Sans Bold as
fallbacks. Uppercase for the wordmark and thumbnails; sentence case in
descriptions.

---

## The mark

`clipkit/brand/varnish/avatar_1024.png`

A single frame-filling **V** in ink on a lacquer field. Nothing else.

This was reached by studying fern's avatar (5.77M subscribers) directly. It
works on three things the first attempt got wrong:

1. **A screaming field colour.** In a feed of dark thumbnails the eye catches
   the colour, not the letter. The first mark used a dark field and vanished.
2. **The glyph fills the frame and bleeds off it.** No safe margins.
3. **Two shapes at most. No decoration.** The first mark had an accent bar
   that added nothing.

### Three rejected concepts, and why

Each failed the 40px test, which is the only one that matters:

| Concept | Failure |
|---|---|
| A drop below the V | Reads as an **exclamation mark** |
| A drop attached to the vertex | Reads as a **pin** |
| Bottom of the letter "dipped" | **Destroys the vertex** — and a V without its vertex is not a V |

The rejected function is kept in `brand/make_mark.py` with that reasoning
recorded, so it isn't retried. The conclusion: at feed size, colour and scale
carry a mark. Added devices do not survive.

---

## Asset specs — verified, not assumed

| Asset | YouTube's stated requirement | File |
|---|---|---|
| Profile picture | JPG/GIF/BMP/PNG, no animated GIF, **under 15 MB**, *"renders at 98 × 98 px"* | `avatar_1024.png` (0.02 MB) |
| Banner | Min **2048 × 1152** (16:9); **safe area 1235 × 338**; recommended **2560 × 1440**; under **6 MB**; *"Do not include any additional file embellishments (e.g. shadows, borders, and frames)"* | `banner_2560x1440.png` (0.04 MB) |
| Watermark | Square, min **150 × 150**, under 1 MB | `watermark_300.png` |

At 2560 × 1440 the safe area scales to **1543 × 422**. Everything that must be
read on a phone sits inside it; the rest is field colour. Two proof files are
generated and are **not for upload**: `banner_guides_proof.png` (safe-area
overlay — the spec forbids borders on the real file) and
`banner_mobile_proof.png` (the crop a phone actually shows).

Regenerate the whole set with:

```bash
python clipkit/brand/make_channel_assets.py --out clipkit/brand/varnish
```

---

## Thumbnails

The brand is wired into the tool, so no one has to remember hex codes:

```bash
python studio/thumb.py ab "The Diamond Crash" "Worth 10% Of 2022" --brand varnish --bg hero.jpg
```

That applies the lacquer accent, white headline and dark base, then writes the
legibility strip at 168 / 246 / 360 px. Measured on the first run: **19.62:1
contrast**, well clear of the 4.5:1 floor.

House rules, from the measured pattern across the eight biggest videos in this
niche:

- **A human face in 7 of 8** — never the creator's, always the subject's.
  (Check image rights separately; press photographs are agency-owned.)
- **One saturated accent over an otherwise dark frame.** Here that accent is
  lacquer red.
- **Two to four words.** The tool caps at four and says so.
- **Serious or troubled expressions.** No smiles, no open-mouth shock face.
- **Pick on the 168px tile.** If it fails there it has failed.

---

## The seven sub-niches

Diamonds are the anchor, not the ceiling. The structure follows how the target
channels actually handle range: **fern's posture over MagnatesMedia's
recognisable nouns.**

| # | Sub-niche | Share | Why it earns a slot |
|---|---|---|---|
| 1 | Diamonds & gems | ~20% | The unfakeable edge |
| 2 | Luxury houses | ~20% | Brand-anchored; Magnates' Rolex 1.8M, Chanel 1.6M, Gucci 1.2M |
| 3 | Gold & precious metals | ~15% | A 1.8K-sub channel took 644K views three weeks ago |
| 4 | The fake economy | ~15% | Counterfeits, superfakes, replica supply chains |
| 5 | Status goods | ~10% | Watches, sneakers, handbags, wine |
| 6 | Art & collectibles | ~10% | Forgery, auction manipulation |
| 7 | What things actually cost | ~10% | Markups and resale — Jani's two biggest videos use this frame |

**Why both axes matter.** fern spans eight unrelated sub-niches with no common
topic — only a posture: *something hidden, investigated*. MagnatesMedia unifies
oppositely: nearly every video is anchored to a brand the viewer already knows,
so the title carries no explanation cost. Varnish needs both, or it becomes
either random or too narrow to catch an outlier.

**Permanent exclusions:** cartels, conflict diamonds, extremism, anything
touching violence. YouTube caps documentary coverage of criminal organisations
at limited ads. Stay on commerce, pricing, grading and deception.

---

## Voice

- **Past and present tense only.** Never what anyone should buy, sell or hold.
  With a synthetic narrator, a forward-looking financial claim puts the channel
  inside YouTube's "AI personas on sensitive topics" rule.
- Every figure traced to a named published source, listed in the description.
- Allegations labelled as allegations.
- Synthetic narration disclosed on every upload.

# What 26 competitor transcripts actually say

**Measured 20 December 2026** from `research/transcripts/`, fetched with
`studio/transcripts.py`. **26 videos, 90,777 words, 8.6 hours of narration**
across ColdFusion, How Money Works, James Jani, Logically Answered and The
Infographics Show.

Measure a draft against it:

```bash
python studio/scriptstats.py corpus
python studio/scriptstats.py check scripts/02-diamond-hoax/script.film.md
```

## The bands

| Figure | 10th | Median | 90th |
|---|---|---|---|
| Questions per 10 minutes | 0.0 | **4.24** | 9.63 |
| Numbers per 1,000 words | 12.9 | **23.75** | 53.2 |
| "you"/"your" per 1,000 words | 2.1 | **9.0** | 40.7 |
| Median sentence, words | 11 | **14** | 21 |
| Sentences over 25 words, % | 3.1 | **10.3** | 35.7 |

## Two corrections to what I told you earlier

**"Winners plant a question in the first minute" was too strong.** Measured:
the first question arrives at a **median of 79 seconds**, but only **12 of 26
have one inside 90 seconds**, and **3 of 26 contain no question mark at all**.
It is a common move, not a law, and a film without one is not broken.

**The first thirty seconds are quieter than I implied.** Median **90 words,
one number, zero instances of "you".** The opening is a statement, not a
barrage. At ninety seconds it is 262 words and four numbers.

## The openings are not one shape

Verbatim first lines of the four biggest:

> Let this circle represent one million dollars. This is what ten million
> dollars would look like…  — *James Jani, 19.5M*

> In 2003 professional boxer and heavyweight champion Mike Tyson filed for
> bankruptcy with thirty million dollars in debt…  — *James Jani, 9.4M*

> What you're looking at, depending on who you ask, is either a revolution for
> the internet… or the greatest Ponzi scheme in human history.  — *7.8M*

> If we are clearly never going to pay down our debt, why are people still
> lending us money?  — *How Money Works, 3.1M*

A unit of scale, a named person's collapse, a contested claim, a question.
There is no single hook formula to copy, which is itself the finding.

## Where video two sits

| Figure | Ours | Median | Inside the band? |
|---|---|---|---|
| Questions per 10 min | 1.51 | 4.24 | yes, low |
| Numbers per 1,000 words | 49.3 | 23.75 | yes, near the top |
| "you" per 1,000 words | 4.8 | 9.0 | yes, low |
| Median sentence | 11.0 | 14.0 | yes, at the floor |
| Long sentences, % | 10.1 | 10.3 | yes |

**Every figure is inside the range the corpus occupies.** That is worth
sitting with, because it means the prose was never the problem. The script
reads like the scripts that work. What it lacked was pictures: the slideshow
detector measures the same film at **93% stills and flat cards**.

It does sit low on three of the five — fewer questions, fewer direct
addresses, shorter sentences. Each is a reason to reach for a gap or speak to
the viewer, not a fault.

## Two artefacts the tool handles, and why they matter

**Digits.** Our scripts spell numbers out, because Piper reads "$50,000"
badly. Auto-captions write digits. Counting only digits reported our script as
having **zero numbers**, which is the opposite of true. `scriptstats` counts
both.

**Punctuation.** Three James Jani tracks carry no punctuation at all, so the
whole transcript parses as one sentence. Left in, they reported a median
sentence of **3,306 words** and widened the band to meaninglessness. They are
excluded from sentence figures and named in the output rather than dropped
quietly.

## What is still missing

Six of the ten channels returned nothing on the first run — rate limiting and
two wrong handles, both now fixed. **MagnatesMedia, fern, Business Casual,
Modern MBA and New Money are not in these numbers yet**, and three of those
are the closest comparisons the channel has. Re-running the fetch will add
them, and every figure above should be read again afterwards.

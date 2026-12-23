# What 36 competitor transcripts actually say

**Measured 23 December 2026** from `research/transcripts/`, fetched with
`studio/transcripts.py`. **36 videos, 153,133 words, 14.3 hours of narration**
across seven channels.

| Channel | Videos | Median length | Median views |
|---|---|---|---|
| fern | 6 | 27.0 min | 9.27M |
| James Jani | 4 | 18.2 min | 8.61M |
| MagnatesMedia | 4 | 39.9 min | 3.47M |
| How Money Works | 6 | 19.9 min | 2.56M |
| ColdFusion | 4 | 22.0 min | 1.94M |
| The Infographics Show | 6 | 15.7 min | 0.95M |
| Logically Answered | 6 | 14.6 min | 0.59M |

Median length of all 36: **19.5 minutes**. These are each channel's most-viewed
films, so they show what a hit looks like, not what a typical upload does.

```bash
python studio/scriptstats.py corpus
python studio/scriptstats.py check <script>.film.md --like fern
```

## The bands

| Figure | 10th | Median | 90th |
|---|---|---|---|
| Questions per 10 minutes | 0.62 | **4.24** | 9.39 |
| Numbers per 1,000 words | 12.9 | **21.75** | 49.9 |
| "you"/"your" per 1,000 words | 2.3 | **7.75** | 23.3 |
| Median sentence, words | 10.5 | **14** | 21 |
| Sentences over 25 words, % | 2.2 | **10.3** | 34.9 |

**Compare with one channel, not the pool.** The question rate runs from 0
(James Jani, three of four) to 9.1 (ColdFusion). It is a signature, not a law.

## Sentence rhythm: the figure that caught the film out

A median hides rhythm. The share of short and long sentences shows it:

| | 6 words or fewer | 15 words or more | Median |
|---|---|---|---|
| fern, six films | 13-24% | 23-46% | 10-14 |
| SALTED, first draft | **46%** | **5%** | 7 |
| SALTED, as filmed | 19% | 42% | 13 |

The first draft read as one long list of punches, and every line looked strong
on its own. A short line only lands after a long one. `test_salted_film.py` now
fails a draft outside fern's range.

---

*Everything below was measured on the first 26 transcripts, on 20 December
2026, and has not been re-measured.*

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

Business Casual, Modern MBA and New Money returned nothing. MagnatesMedia and
fern are now in the tables at the top.

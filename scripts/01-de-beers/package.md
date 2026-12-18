# Packaging — Video 1

## Title candidates

Scored against the measured pattern for this niche: name a recognisable
entity, lead with "The", make one absolute or superlative claim, stay
under about sixty characters, and be deliverable in the first minute.

| # | Title | Chars | Note |
|---|---|---|---|
| 1 | **De Beers Lost Ten Dollars On Every Diamond It Sold** | 50 | Current working title. Specific, checkable, delivered at 0:30. |
| 2 | The Diamond Giant That Now Loses Money On Every Carat | 53 | Softer, less falsifiable-sounding. |
| 3 | How De Beers Became Worth Less Than Its Own Story | 49 | Thesis-led; weaker hook. |
| 4 | De Beers Is Being Sold. The Numbers Explain Why. | 48 | News-pegged; dates faster. |

**Recommendation: title 1.** It is the one number nobody else is leading
with, and the film proves it inside thirty seconds. Run all four through
`vidiq_score_title` before committing — that is five credits well spent.

## Thumbnail

```bash
python studio/thumb.py ab "LOST $10 A CARAT" "WORTH $2.3bn" --brand varnish --bg images/09-anglo-results.jpg
```

Judge on the 168px tile and nothing else. Contrast must be at least 4.5:1.
Two or three words maximum — the measured pattern across the eight biggest
videos in this niche is a face or an object plus a very short phrase, never
a sentence.

## Description

Paste this whole block. Chapter timestamps come out of `film.py build` —
paste the generated list in place of the marker.

---

De Beers sold more diamonds in 2025 than it had the year before, and lost
ten dollars on every carat.

This film goes through Anglo American's own 2025 full year results, De
Beers' own published history and Diamond Report, and Signet Jewelers'
annual report to the SEC, to work out what happened to the price of a
diamond and who is still telling the old story.

Narration in this video is synthetic (AI-generated). Every figure is taken
from the primary documents listed below, each of which is free to read.

[PASTE CHAPTERS FROM film.py build HERE]

SOURCES

Anglo American plc — 2025 Full Year Results, 20 February 2026
Results presentation (slides 13, 18, 39, 43, 48):
https://www.angloamerican.com/~/media/Files/A/Anglo-American-Group-v9/PLC/documents/ar-2025/2025-results-presentation.pdf
Prepared remarks:
https://www.angloamerican.com/~/media/Files/A/Anglo-American-Group-v9/PLC/documents/ar-2025/2025-annual-results-script.pdf
2026 Half Year Results factsheet:
https://www.angloamerican.com/~/media/Files/A/Anglo-American-Group-v9/PLC/documents/hy-2026/half-year-results-2026-factsheet.pdf

De Beers Group — Our History
https://www.debeersgroup.com/about-us/our-history

De Beers Group — The Diamond Report, Edition 1
https://www.debeersgroup.com/news-insights/reports-and-results/the-diamond-report-edition-1

Signet Jewelers Ltd — Form 10-K, year ended 31 January 2026
https://www.sec.gov/Archives/edgar/data/832988/000083298826000055/sig-20260131.htm

Corrections go in a pinned comment, not quietly in the description.

---

## Upload settings

- [ ] **Altered or synthetic content: TICK IT.** The narration is Piper.
      Disclosing does not reduce monetisation eligibility; not disclosing is
      the problem.
- [ ] Not made for kids
- [ ] Upload `film.srt` as the caption file — do not let YouTube transcribe
- [ ] Language: English
- [ ] Category: Education, or News & Politics
- [ ] Schedule, do not publish at a random hour
- [ ] End screen: subscribe only

## Tags

diamonds, de beers, anglo american, diamond industry, lab grown diamonds,
signet jewelers, diamond prices, business documentary, commodities, botswana

Accurate ones only. A tag dump does nothing and reads as spam.

## Pinned comment, ready to post

> Every number in this video comes from documents anyone can open — Anglo
> American's own results deck, De Beers' own website, and Signet's SEC
> filing. All three are linked in the description. If you find an error,
> say so and I will pin the correction.

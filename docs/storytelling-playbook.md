# Storytelling playbook

Written 19 December 2026 for the second Varnish film. It exists because film one
(`scripts/01-de-beers/script.film.md`) was rejected: *"the animations feel poor,
it would not keep me hooked… a boring informative video, not an animated film."*

**Method, and its limits.** I pulled the full caption transcripts of 8 videos
through vidIQ (`vidiq_video_transcript`) and read them. I read the rejected
script line by line. I ran 3 keyword lookups. That is all of it.

| What | Status |
|---|---|
| Opening lines, structure, gap timings below | **Read from transcripts.** Timestamps are the transcript's own. |
| Retention, "what viewers did" | **Not available.** vidIQ gave me no retention curves for other people's videos. Everything here is about what the videos *contain*, not proof of *why* they performed. |
| Visual rhythm (cut rate, footage/graphics/stills mix, longest static shot) | **Not measured.** `vidiq_video_watch` costs 25 credits per video; I had 75 credits at the start and spent 55 on transcripts and keywords. §5 says what the transcripts imply and nothing more. |
| Channel-level numbers (median views, outlier ratios) | From `docs/first-video-a-to-z.md` (measured 14 Dec 2026). Not re-checked. |
| Facts about the three candidate topics | **From my memory, unverified.** Per `CLAUDE.md` rule 1 none of them may enter a script until traced to a line in `sources.md`. |

Transcripts differ in quality. Louis Vuitton's is word-by-word auto-captions with
no punctuation; Jani's *Fake Genius* transcript stopped at 1:00:xx of a 64.9 min
video, so **its ending is unverified**. Counts of "gaps" are from the segments I
read and are lower bounds.

## The eight videos

| # | Channel | Video | Views (14 Dec) | Length | Transcript id |
|---|---|---|---|---|---|
| A | James Jani | The Fake Genius: a $30 BILLION Fraud | 11M | 64.9 min | w3EYKuFGJ5c |
| B | James Jani | The Dark World of Megachurches | 15M | 32.3 min | hTfKpAWkgJY |
| C | fern | The Most Disgusting Influencer Campaign of 2026 | 12M | 20.8 min | WOOwVvYoq5I |
| D | MagnatesMedia | The Homeless Teen Who Created Louis Vuitton | 5.3M | 15.6 min | v2OYxD_7uuI |
| E | Business Casual | Lamborghini: Never Insult a Tractor Tycoon | 4.5M | 12.7 min | T5p4sAkjLSI |
| F | Business Casual | How Rockefeller Built His Trillion Dollar Oil Empire | 5.6M | 9.1 min | 9saLsvWcppw |
| G | ColdFusion | Samsung is in Crisis | 3.5M | 17.5 min | ar1sCqwAvAs |
| H | Logically Answered | $1 Billion To Forgotten: How Dollar Shave Club Lost Everything | 1.5M | 15.5 min | 35ExeVMzuqk |

ColdFusion's Samsung is its most-viewed video in the 80-video sample (3.5M vs an
842k median). The others are top-5 for their channel in the same sample. I chose
by view rank, so this is a sample of winners; I did not read any losers and
cannot say which of the patterns also appear in videos that failed.

---

## 1. The first 90 seconds

### Quotes, word for word (captions, light punctuation added)

**D · Louis Vuitton (0:00–0:35).** "…the most valuable luxury fashion brand in the
world. It's CEO Bernard Arnault is also the second wealthiest man on the planet,
with a net worth of around 180 billion dollars. Looking at the success of today,
you would never guess that the company was started by a man who was homeless
during his teenage years, had no education, and slept in a forest… this is the
insane story of Louis Vuitton." → title music 0:35.

**F · Rockefeller (0:00–0:17).** "When you look at the wealthiest men alive today,
topping the charts are tech billionaires like Jeff Bezos and Bill Gates. But
actually, the wealthiest businessman to have ever lived died almost a century
ago… a business empire so vast that even after a hundred years… no man has
managed to overtake its founder. This is the history of Standard Oil." Sponsor
read 0:17–0:34. Story starts 0:34.

**H · Dollar Shave Club (0:00–~0:50).** "You've probably seen this ad." → "Dollar
Shave Club might've been the biggest direct to consumer brand… It bent Gillette
into lowering prices. Customers loved it. So, how did it go from this to this?
Unfortunately, Dollar Shave Club was broken from the start. This is the rise and
strange fall of Dollar Shave Club. CHAPTER 1 – The $4500 Ad." At 1:14 it plants a
clue: "On their Australian website you'll see 'No Subscription Required.' That's a
clue to what happened, and the problem they had, from the start."

**G · Samsung (0:00–2:08).** Sponsor credit in the first sentence, then "Samsung's
management has stated that the company is in crisis but Samsung is more than just
a company, it's a dynasty." 1:06 "such a company started by selling vegetables and
dried noodles". 1:22 "they lost $122 billion in value in just a few months, almost
half the company's market cap wiped out." 1:37 "so what's behind the panic". 1:53
"are there major problems with Samsung or is this just overblown market
sentiment?" 2:08 "in today's episode we investigate…" → title music.

**C · fern, Polymarket (0:00–2:08).** "This video is made possible by Shopify."
(three seconds, no ad yet.) 0:03 "Around mid 2025, a certain type of video starts
appearing on social media. Small-time influencers placing huge weird bets…" 0:16
"…and the players almost never lose." 0:31 "Shaky phone footage shows them in their
living rooms shrieking with joy… but something about them seems off. So, a team of
journalists… set out to investigate." 0:48 "He uncovered an enormous scandal and
what might just be the most disgustingly deceitful influencer campaign of recent
times." 0:48–1:51: **interview soundbites cut like a trailer** ("a bombshell…",
"a shady social media army acting on covert instructions…", "we're living in a
manufactured reality"). 1:51 source credit. 2:08 the chronological story begins.

**A · Jani, Fake Genius (0:00–2:11).** Opens on archive interview clips: "I'm very
excited to introduce you to Sam Bankman-Fried. Everybody likes a story about an
underdog… the Michael Jordan of crypto… **this is not one of those stories.** In the
span of about one week Sam Bankman-Fried went from a crypto billionaire to
bankruptcy… [arrest footage] … This is worse than Theranos, this is worse than
Madoff… the devil in nerd's clothes… I wanted to find the pieces of the puzzle, a
puzzle that had managed to fool so many." 1:53 "Some people think this story begins
and ends with SBF. But that's wrong. It is doomed to repeat." → title music 2:11.
Sponsor 2:28–4:18. First story beat 4:35.

**B · Jani, Megachurches (0:00–2:14).** Personal entry, not a fact: "I was raised as
a Catholic but I wouldn't really describe myself as religious today. I had never
heard of things like mega churches or televangelism or the prosperity gospel, that
was until I stumbled across an infamous interview" → clip of a journalist asking
Kenneth Copeland why he won't fly commercial ("a tube with a bunch of demons"). 0:50
"This entire thing is a rabbit hole." 1:03–2:14 a montage of preachers' wealth
("I got 22 chandeliers", "for 54 million dollars… imagine how many homeless could
have places to sleep"). Ends on "if you were willing to pay the price you could talk
directly to God" → title music 2:14. No sponsor in the first 6 minutes.

**E · Lamborghini (0:00–0:31)** is the weak one: a series recap ("Previously on
Behind the Business…"), then "Enzo Ferrari… was a demanding, proud and spirited
man. It is precisely this incendiary mix… that eventually and rather amusingly led
to the creation of Ferrari's greatest rival." That is a hook (a feud), but it then
spends 5:40 on tractors before the feud scene ("Enzo basically brushed him off and
told him to stick to driving tractors", 5:40). The inciting incident sits at 45% of
runtime. It is the only video here that does this, and it is the oldest-style
upload. I cannot tell from a transcript whether it won on structure or on search
demand for "Lamborghini history".

### What the 8 openings share

| Feature | Count | Where |
|---|---|---|
| A **person** is named or shown in the first 60 s | 7 of 8 | all but G (company is the subject) |
| An **impossible or contradictory fact**, not a statistic, is the hook ("homeless → richest", "players almost never lose", "a tube with demons") | 6 of 8 | A, B, C, D, F, H |
| The **outcome is told in the first minute** and what's withheld is *how* | 4 of 8 | A (fall at 0:47), D (rags to $180B), F (richest ever), H ("fall") |
| A **sentence of promise** just before the title card: "this is the insane story of…" / "this is the rise and strange fall of…" / "in today's episode we investigate…" | 5 of 8 | D 0:35, F 0:17, H ~0:45, G 2:08, C 0:48 (paraphrase) |
| **Title card/music** timing | 0:17–2:14 | F 0:17, D 0:35, H ~0:45, G 2:08, C ~2:08, A 2:11, B 2:14 |
| Sponsor mention in the first 3 minutes | 4 of 8 (F 0:17, G 0:00, C a 3 s credit at 0:00, A 2:28) | Not for us to copy: we have no sponsor |
| A **trailer montage** of 1–2 minutes before the title | 2 of 8 | A, B (and C's 0:48–1:51) → so 3 of 8 |
| **Thesis stated as dry claim** in the first 90 s | **0 of 8** | |
| Any **document/source credibility talk** in the first 90 s | 1 of 8 | C credits two outlets at 1:51, *after* the hook |

### Template: the first 2 minutes

```
0:00–0:20  A PERSON + A CONTRADICTION. One sentence of "you'd never guess".
           No number unless the number is the contradiction.
0:20–0:45  THE ESCALATION. Two or three more facts, each stranger than the last.
           End on the promise sentence: "This is the story of ___ and how ___."
0:45–1:50  (optional, used by 3 of 8) TRAILER PASS: 6–12 soundbites/clips, each
           ≤10 s, hinting at the worst parts without explaining them.
           Plant the SPINE QUESTION in plain words ("how did anyone believe it").
1:50–2:10  Title card.
```

`first-video-a-to-z.md` already found that titles with a colon (intrigue : payoff)
do better; the *opening* does the same job in speech.

---

## 2. Curiosity gaps: where they open, how long they are held

By "gap" I mean a question the viewer is made to want answered, either asked or
strongly implied, and later answered. I counted by reading; they are lower bounds
and the timestamps are the transcript's.

### C · fern, Polymarket (20.8 min): 8 gaps, one every ~2.6 min

| # | Opens | Closes | Held | The question |
|---|---|---|---|---|
| 1 | 0:16 "players almost never lose… something seems off" | 6:27 | **6:11** | How do they win every time? (spine) |
| 2 | 4:31 "we just could not find these trades" | 6:27 | 1:56 | Where are the trades? |
| 3 | 5:36 "Something doesn't add up… how is that possible?" | 6:11–6:27 | ~0:45 | The screen shows a confirmed bet |
| 4 | 6:43 "But why fake these bets?" | 7:14 | 0:31 | Why? (they were paid) |
| 5 | 9:43 "turns out there's even more" | 9:58 | 0:15 | A second scheme (Politico) |
| 6 | 13:27 "But there's more." | 13:43 | 0:16 | A third (a streamer) |
| 7 | 15:49 "What's the endgame?" | 16:06 | 0:17 | Why spend millions? |
| 8 | 17:44 "Why is Poly Market targeting people in the US when its site is still banned?" | 18:00 | 0:16 | Answer: it bought a licensed exchange |

The answer to gap 1 is a single image: a capital **I** looks like a lowercase
**l** ("poIymarket.com"). It is the most visual, repeatable, screenshot-able fact
in the film, and it arrives at 29% of runtime. **Shape: one long spine gap, with
short 15–30 s gaps stacked on top of it, and "there's more" escalations after the
spine is solved.**

### H · Dollar Shave Club (15.5 min): 5 gaps

| # | Opens | Closes | Held |
|---|---|---|---|
| 1 | 0:37 "how did it go from this to this?" | 14:00 "GRAND PAYOFF: online revenue down to $43M" and 14:40 "its business model was broken to begin with" | **~14 min** (spine) |
| 2 | 1:14 "No Subscription Required… that's a clue to what happened" | 7:15–7:36 (customers cancelled after stockpiling blades) | ~6 min |
| 3 | 4:39 ad crashed the site "over 12,000 orders" → "People loved it, and it was growing. Fast." | 6:22 "things were going to get much, much worse" | the viewer is *told* a fall is coming |
| 4 | 6:42 "Unilever had big plans… But first, they had a problem to solve" | 6:57 "even though DSC was generating hundreds of millions it wasn't really making money" | 0:15 |
| 5 | 14:58 "How do you die after being first and having the entire market? Click this video to find out how." | next video | **opens the next film** |

### A · Jani, Fake Genius (read to 60:00 of 64.9): at least 8 gaps

| # | Opens | Closes | Held |
|---|---|---|---|
| 1 | 0:47 collapse told; 1:37 "pieces of the puzzle" | 57:48 "orchestrating a massive yearslong fraud, diverting billions of customer funds" | **~57 min** (spine) |
| 2 | 6:12 "The real twist of this ad came at the end" | 6:31 | 0:19 |
| 3 | 11:13 "who was this guy really, how did he achieve his status in such a short time?" | answered by the biography 11:29–13:22 | ~2 min |
| 4 | 13:39 "little did MacAskill realize just how much damage his new convert would cause" | pays off ~48:00+ | long foreshadow |
| 5 | **22:05** "something happened in April, an event that would be kept secret for a long time… that would expose a side of his character that would foreshadow much of what was to come" | 26:20 begins, 27:40 "the April Fiasco" | **~5 min 15 s**, with a 3-minute detour (Binance, Bahamas, Washington) in the middle |
| 6 | 34:12 "that's not the real stroke of genius here" | immediately | ~0 |
| 7 | 40:21 "how could things possibly go wrong from here? But you're not paying attention… something started happening in August" | 41:11 "then it finally arrived: the CoinDesk report" | 0:50 |
| 8 | 46:36 "it simply meant a liquidity crunch… solvable" → 47:09 "now hold on… something much more sinister" | 47:42 acquisition collapses | reversal inside a gap |

### B · Jani, Megachurches (32.3 min): 7 gaps

Gaps open at 0:50 ("rabbit hole"), 4:18 ("how is it possible to be this
braggadocious… and have followers help fund it"), 12:10 ("trust me, you haven't seen
the worst of it yet" → Hinn's miracle crusades), 13:09 ("is this an actual miracle?"
→ 13:53 an insider says it was deceptive), 18:27 ("why don't these people go to
hospitals?" → Derren Brown trick at 19:27 → placebo explanation at 23:17, **~5 min**),
and 26:36: "surely there's justice to this story, surely there's a happy ending…
surely" → 26:36 Hinn announces he's done with the prosperity gospel → 27:51 "watch
what they go back to", he went back. **A resolution offered and then withdrawn.**

### What the counts say

- **A gap roughly every 2–3 minutes** in the 20-minute fern video; Jani's long
  videos run ~one named gap per 4–8 minutes with continuous micro-hooks
  ("but that's not all", "then something happened") between them.
- The **spine question is planted by 0:50–1:40 and held to 55–90% of runtime**.
- Mid-length gaps (2–6 minutes) are held *across a detour*. Jani deliberately puts
  unrelated-looking material between the plant (22:05) and the answer (26:20).
- Gaps are closed in **one concrete image or sentence** (capital I / lowercase l;
  "No Subscription Required"; "the April Fiasco"), not with a paragraph of
  explanation.
- **Our script has zero question marks in 3,930 words.** It has 9 sections and, by
  my reading, no planted question that is answered later. The nearest, "the
  mechanism that connected the two is not on the page" (in Part one), is a gap that
  the script *declares it will not close*.

---

## 3. Story structure over the full runtime

Percentages are of each video's own length.

### H · Dollar Shave Club (15.5 min) — chaptered, easiest to copy

| Time | % | Beat |
|---|---|---|
| 0:00–0:50 | 0–5% | Hook: ad, then "from this to this" (AI-slop ad); the promise "rise and strange fall" |
| 0:50 | 5% | **CHAPTER 1 – The $4500 Ad** (explicit on-screen chapter titles) |
| 1:14–4:00 | 8–26% | How the razor market worked (Gillette's handle-cheap/blades-dear margins "above 60%"), Dubin's problem (a warehouse of imported razors) |
| 4:03–5:31 | 26–36% | **Peak.** $4,500 ad, 12,000 orders in a day, $3.5M → $19M → $65M → $120M → $240M → **sold for $1 billion** (5:20) |
| 6:22 | 41% | **Reversal.** "for DSC, things were going to get much, much worse." **CHAPTER 2 – Cost of Conglomerates** |
| 6:57–10:08 | 45–65% | Why it fails: stockpiling, Gillette cuts prices, Unilever turns it "corporate". Dubin exits (9:00) |
| 10:08 | 65% | **CHAPTER 3 – Managed Absurdity.** Cheaper blades, customer quotes ("I just cancelled my membership after 8 years"), Unilever bails (11:21), AI ads (13:46) |
| ~14:00 | 90% | **"GRAND PAYOFF."** Online revenue down to $43M |
| 14:40–15:17 | 94–100% | Lesson (competing on both price and differentiation) + cliffhanger to the next video |

Protagonist: Michael Dubin and, in the second half, a corporate antagonist
(Unilever). The "shine" (the ad) and the "reality" (broken unit economics) are both
on screen in the first 40 seconds.

### A · Jani, Fake Genius (64.9 min) — five movements

| Time | % | Beat |
|---|---|---|
| 0:00–2:11 | 0–3% | Cold open: the hero worship, the fall, "worse than Theranos" |
| 4:35–10:42 | 7–16% | The world (crypto mania), the Super Bowl ad, the "genius billionaire" image ($26B at 8:27) |
| 10:42–21:48 | 16–34% | Skeptic appears (11:13), the origin (effective altruism, Jane Street), Alameda's first success (arbitrage, "$10M to $30M") |
| **22:05–27:40** | **34–43%** | **First reversal: the April Fiasco.** The planted secret, its detour, its reveal (staff wanted him out; he refused) |
| 29:50–40:04 | 46–62% | The lie scales: "no risk" loans, Binance deal, FTT token, political money; *the viewer now knows the collapse is coming (told at 0:47)* |
| **40:21** | **62%** | **The collapse begins** ("you're not paying attention… something started happening in August") |
| 43:02–48:33 | 66–75% | The run: Binance dumps FTT, the Twitter standoff, the rescue deal, "now hold on… something much more sinister", bankruptcy |
| 57:32–60:00+ | 88%+ | **The legal answer** to gap 1: SEC/CFTC filings, indictment, "115 years" |
| 60:00–64.9 | — | **Unverified** (transcript ends) |

Protagonist: Sam Bankman-Fried, with Caroline Ellison, Changpeng Zhao and the
journalist/skeptic (Mark Cuban's name does not appear; the skeptic is "Mark Codes"
in the caption) as supporting roles. The narrator is a fourth protagonist: "I
wanted to find the pieces of the puzzle."

### B · Jani, Megachurches (32.3 min) — investigation, not biography

| Time | % | Beat |
|---|---|---|
| 0:00–2:14 | 0–7% | Narrator-as-curious-outsider; the confrontation clip; the wealth montage |
| 2:14–9:39 | 7–30% | Definitions kept short (megachurch, prosperity gospel, tithing, "sowing a seed") with a jet: "$17 million more… hangar" |
| 12:10–18:27 | 38–57% | "You haven't seen the worst of it yet": Hinn's crusades, the screeners, the boy with brain tumours who died seven weeks later |
| 18:27–25:19 | 57–78% | **"How does it work?"** Derren Brown, the leg-growing trick, crowd psychology, placebo: the explanatory part of the film, placed in the back third, once the audience cares |
| 26:36–27:51 | 82–86% | **False resolution** (Hinn quits) then **reversal** ("watch what they go back to") |
| 28:48–32:16 | 89–100% | Narrator's personal reflection ("hope, purpose and community… can be exploited") and a next-video tease ("my documentary on new age gurus… a whole other rabbit hole") |

### C · fern, Polymarket (20.8 min) — mystery, then escalation

0:00–2:08 hook + trailer · 2:08–3:11 background (founder, the ban) · 3:59–6:27 **the
mystery and its solution** (29%) · 6:43–9:26 the money and the clippers (the
scheme grows: "viewed over 140 million times" at 8:52) · 9:43–13:43 "even more" ×2
(a second scheme, then a streamer) · 14:46–17:44 the economic logic ("85% of traders
lose money overall", 16:06) · 18:00–19:53 consequences: lawsuit, CFTC, and then **the
anti-payoff** at 19:22: "an older CFTC investigation… was dropped within half a year"
→ 19:53 "once upon a time a huge deceitful social media scandal like this might have
led to a company reckoning. Now we're not so sure." → 20:10–20:40 thesis: "manufactured reality".

### The common spine (7 of 8 videos fit it; Samsung is the exception, see §4)

1. **Hook:** a person and a contradiction (0–45 s).
2. **The world and the want** (to ~25% of runtime).
3. **The rise** (H peak at 36%; A's "genius" image at 7–16%).
4. **The reversal** between **31% and 43%** in the three chronological stories
   (LV 4:54 "tragedy was about to strike" = 31%; A's April Fiasco 22:05 = 34%;
   H 6:22 = 41%); in the investigations (B, C) the equivalent is the **turn from
   "what" to "worse than that"** at 38–47%.
5. **Escalation in the back half**, each step worse (A 62–75%; C "even more" at
   47% and 65%; B "haven't seen the worst" at 38%).
6. **The payoff at 88–94%** (A legal answer 88%; H 90%; C anti-payoff 91–95%).
7. **A short coda, 4–10% of runtime:** thesis in one sentence + a pointer to the
   next film (H 94–100%; B 89–100%; D 15:02–15:35 "next video in my series of luxury
   brands").

Endings, as read: **B** reflects and teases the next video; **D** asks the audience
a comment-bait question then the next video ("the story of the orphan who built
Rolex"); **F** ends on the headline number ($400B) and then a sponsor joke; **H**
ends on a lesson and a cliffhanger question for the next film; **C** ends on an
unresolved moral; **A**'s is unverified.

The **LV sponsor insert at 5:10** comes immediately after a cliffhanger ("tragedy
was about to strike once again for Louis Vuitton" at 4:54), which is the standard
place a creator puts an ad. For us the equivalent is to end every act on a line that
forces the next one.

---

## 4. How information is rationed

The rejected script puts its best fact at 0:30 and its thesis at ~1:30, then spends
the rest *re-proving* it. What the winners do instead:

- **The outcome is not the secret; the mechanism is.** A says the man falls at 0:47
  and holds *how* for 57 minutes. H says "it fell" at 0:37 and holds *why* to 14:00.
  F says Rockefeller is richest ever at 0:17 and holds the empire's machinery.
  Therefore, "$10 lost per carat" can open the film, but the film must not then
  explain it.
- **The numbers ascend through the film.** C: ~$900k of fake wins (6:59) → 140M views
  (8:52) → $2.5M to 800 people (11:36) → "85% of traders lose" (16:06). H: $4,500
  (4:21) → $1B (5:20) → $43M (14:00). Each is a *new* number, not a repeat. The
  biggest-feeling number is not the first.
- **Our script repeats the one number it has**: "one hundred and twenty seven
  dollars" appears on 5 lines and "one hundred and thirty seven" or "minus ten" on 3
  more, and Part four opens "Which brings us back to where we started", then
  restates the cold open's table line for line.
- **Definitions are delayed or fused with a scene.** B explains "prosperity gospel"
  at 4:18, only after 4 minutes of preachers' jets, and explains "how the faith
  healing works" at 18:27–25:19, once the audience wants to know. H teaches razor
  margins at 1:50–2:21 *as the setup to a problem*, not as a lecture.
- **The "explainer" middle is hung on a person's decision.** Gillette's handle/blade
  trick is explained as *why Dubin's warehouse of imported razors was a business*.
- **Samsung (G) is the counter-example and should be taken seriously.** It
  front-loads $122B at 1:22, then runs an enumerated essay ("three big factors":
  5:12, then 5:30, 8:29, 10:35) with a verdict at 14:25, and it is that channel's best
  video in the sample. What it has that our script lacks: an explicit question
  (1:37, 1:53), a *current* crisis the viewer may already have heard of, a
  roadmap that tells the viewer how many turns to expect, and a verdict. An essay can
  work if it is a *question* with a *roadmap* and a *verdict*. Ours was a
  statement. But note Samsung's sample is one video, and its median is far lower.

---

## 5. Visual rhythm: what I can and cannot say

**Not measured.** I did not watch these videos. Do not treat anything below as
evidence of cut rates.

What the transcripts imply, flagged as inference:

- **A** (0:00–2:11) strings together ≥12 distinct audio clips (my count: interview,
  news anchor, arrest report, "worse than Theranos", Twitter clips…): a new source
  roughly every 10 s or faster. **C**'s 0:48–1:51 trailer has ≥8 soundbites in 63 s.
  Both are montage built from other people's footage.
- **H**'s captions include `[Hein Schumacher, Unilever CEO]:` and `CHAPTER 1 – The $4500 Ad` /
  `GRAND PAYOFF` as text that appears on screen, so on-screen titled chapters and
  lower-third attributions exist. At 13:16 it says "This video has about 600 views"
  about a brand ad, so it shows the footage as evidence instead of describing it.
- **D** and **E** are narration over footage/stills with no soundbites; they are
  older upload styles and lowest on the hook table.

**To close this gap cheaply:** spend 25 credits on `vidiq_video_watch` for H (fits
our production style best: chaptered, graphics-led), with the prompt "list every
shot change with timestamp and classify footage / graphic / still / text; give the
longest static shot". Then update this section. One video, not all.

---

## 6. What was wrong with `scripts/01-de-beers/script.film.md`

Be blunt: **it is a briefing, not a story.** Specifically:

1. **No protagonist.** The subject of nearly every sentence is "De Beers", "Anglo",
   "the company" or "the documents". The only people are Sir Ernest Oppenheimer
   (one line, line 55), the
   copywriter Frances Gerety (one line, 61, "wrote four words") and Al Cook (line
   496, quoted *at the end*). Seven of eight winners lead with a human. We have a
   human story sitting in the history (the copywriter; the man who built the
   stockpile) and used it as a footnote.
2. **The cold open states the thesis, not a gap.** Lines 5–34 hand over the number
   ($127 revenue, $137 cost, −$10), its source (slide 39, 20 February 2026), the write
   down ($2.3B) and the *argument* ("This film is about the distance between those
   two documents"). The viewer is told what the film will conclude and that the
   evidence is accounting. A winning opener gives a contradiction and withholds the
   argument. "Documents" is the opposite of a promise.
3. **Zero questions in 3,930 words; no planted gap.** The nearest is "the mechanism
   that connected the two is not on the page", and the script then says "I am not
   going to tell you what that page leaves out" which *refuses* the gap rather than
   opening it.
4. **The first reversal is missing and the inciting incident is late.** The collapse
   (the film's actual story) is Part two (line 110). Part one is a chronology that
   starts "De Beers Consolidated Mines was founded in South Africa in eighteen eighty
   eight. That date is not in dispute." The winners put the contradiction on screen
   in the first minute and the history in service of it.
5. **The payoff is the cold open repeated.** Part four ("The ten dollars", line 249)
   opens "Which brings us back to where we started" and re-reads the same five numbers.
   Nothing new arrives at the 60% mark where the winners' escalation lives. The
   closing section restates it again (the closing section: "One hundred and twenty seven
   dollars a carat, against one hundred and thirty seven dollars of cost").
6. **Section titles are topics, not beats.** "The machine that built the price",
   "What actually broke", "Who is actually left holding this", "What the shop still
   says". Compare H: "The $4500 Ad", "Cost of Conglomerates", "Managed Absurdity".
   These name an *object and a turn*. Ours name a *subject area*.
7. **The narrator lectures.** I count 12 lines of throat-clearing about the script
   itself ("Take those one at a time, because the order matters", "It is worth
   sitting with", "I am not going to tell you…", "Here is something the history
   page does not say"). That is a defence against being wrong, which is correct
   under our sourcing rule, but it is not a story voice.
8. **No ladder of numbers.** One figure, repeated; the winners escalate.
9. **No coda that points forward.** The film ends on an irony ("Inherent value is a
   strong phrase… the one kind of value this industry has never been able to rely
   on"), which is a good line, then a sources paragraph. No next-film gap.

The facts and the sourcing discipline are fine; the shape is the problem. The
fixes below do **not** require relaxing any rule in `CLAUDE.md`: a story can be told
with named people, in the past tense, with every number sourced, and no one told
what to buy.

---

## 7. The template (25 minutes, ≈4,300 words at the measured 173 wpm)

Every beat has a job, a time and a test. Percentages are targets taken from §3.

| Beat | Time | % | Job | Test it must pass |
|---|---|---|---|---|
| **1 Cold open** | 0:00–0:45 | 0–3 | A person and a contradiction; one "you'd never guess"; ends "This is the story of ___ and how ___" | No thesis, no source talk, ≤1 number |
| **2 Trailer pass** (optional) | 0:45–1:50 | 3–7 | 6–10 quick glimpses of the worst moments; the **spine question** in plain words | Viewer can state the question in one sentence |
| **Title card** | ~1:50 | 7 | | |
| **3 The want** | 1:50–5:00 | 7–20 | Protagonist, what they want, what the shiny thing is. **First micro-gap by 3:00** | A named human on screen every time |
| **4 Rise to peak** | 5:00–8:30 | 20–34 | Things work. The shine at its brightest; the numbers go *up* (3–4 ascending figures) | Ends with "and then" or "but" |
| **5 Reversal #1** | 8:30–10:30 | 34–42 | Something cracks; **a planted secret** ("an event that would be kept secret") that is held to ~13–14 min | A detour of ≥2 min *between* plant and reveal |
| **6 Why it breaks** | 10:30–15:00 | 42–60 | The explanatory middle. Each explanation is **a character's decision**, not a lecture. A gap every 2–3 min | No explanation longer than ~60 s without a person, a quote or a visual |
| **7 Escalation** | 15:00–20:00 | 60–80 | "It gets worse": two or three "there's more" steps. Highest-impact numbers. A **false resolution then withdrawal** (B 26:36) | Each step bigger than the last |
| **8 Payoff** | 20:00–22:30 | 80–90 | The spine question **answered in one concrete sentence/image**, then the biggest number | New information, not a restatement |
| **9 Coda** | 22:30–25:00 | 90–100 | One-sentence thesis, what it cost/who was lying (past tense), one forward gap for the next film | Next-film question is stated, not just "subscribe" |

**Gap ledger (required for a 25-min film):** 1 spine gap (planted ≤1:40, closed at
80–90%), 3 medium gaps (2–6 min, held across a detour), ≥6 micro gaps (≤30 s). That is
~10, matching C's 8 in 20.8 min. Write them in a table **before** the script and
check each is both opened and closed.

**Number ledger:** list every figure with the minute it appears. Ascending in
significance. A figure may be restated once as a callback, not five times.

**People ledger:** every section has a named person doing something. Where the story
is a company, the person is the decision-maker, the whistleblower, the customer or the
narrator-as-investigator (A and B and C all use an investigator).

**Chapter cards:** name each with a *thing and a turn* ("The $4,500 Ad"). The format
already supports `[title: … | Part n]`.

**Voice:** stop justifying. The rule "never source a fact" is satisfied by
`sources.md`, not by narrating the evidential position. Put the receipts on screen as
cards (a pattern of H) and say less about them.

### Compatibility with the channel's rules

- Rule 2, past and present tense only: the coda says what *happened* and what it
  *cost*, never what to do. Next-film gap is a question about the past.
- Rule 4, no cartels, conflict diamonds, extremism or violence: all three topics
  below are commerce, pricing and deception.
- Rule 3: licences. Archive and period images will be the pinch point; see each topic.

---

## 8. Three candidate topics (ranked by story, not volume)

**Everything about the three stories is from my memory, not research; none of it is
usable until traced into `sources.md`.** Search demand is from `vidiq_keyword_research`
on 19 Dec 2026 (estimated monthly YouTube searches; "competition" 0–100).

### 1. The Great Diamond Hoax of 1872 (Philip Arnold and John Slack) — **recommended**

- **Why it has story shape.** A two-man con with named protagonists, a plot
  (salting a remote site with stones, taking a bank's mining expert to see it,
  getting investors that include famous names), a detective (a geologist,
  Clarence King, who walks the site and notices the problems), and a public exposure.
  It's a *mystery with a solution*, built like fern's "capital I".
- **The reversal.** The diamonds in the ground were real; **the mine was not.** The
  stones had been brought there. The geologist's evidence is the "capital I": a small
  physical detail that closes the gap. (Mechanism: from memory, unverified.)
- **The payoff number/fact.** The sum the investors put in. My memory says
  hundreds of thousands of 1870s dollars, with a famous jeweller's appraisal
  at a six-figure figure; **I cannot verify the numbers and will not give them.**
  The film's closing question can be about the *story*: "the stones were real, so
  what exactly were people paying for?" which is precisely the channel's lane
  (the shine vs what it actually is) and links back to the owner's trade.
- **Demand.** "1872 diamond hoax" ≈ 21,900/month (+103% growth), "great diamond
  hoax" ≈ 20,200 (+34%), "diamond hoax 1872" ≈ 18,600; competition 17–27 of 100.
  The best-fit combination of demand with low competition of the three.
- **Fit.** Diamonds (owner's edge). No ad-tier risk (a 150-year-old fraud; no named
  living persons). Period illustrations and photographs are very likely public
  domain, which fixes the `LICENCES.md` problem.
- **Risk.** It may be seen as a "history" story. Mitigate by treating it as a
  heist film that names two living-room schemers, not a lecture on gem geology.

### 2. Rudy Kurniawan: the man who faked the world's greatest wines

- **Why story.** One protagonist, a rise (the man whom the wine world treated as
  its best palate), a fall (a lawsuit and a raid), an FBI investigation. Counterfeits
  are the lane. Plenty of named, quotable people.
- **The reversal.** The wine's most prized collector turns out to be the
  *manufacturer*. A winning "capital I" would be a small physical tell on a label
  or a vintage that did not exist (from memory; verify).
- **Payoff.** The amount he was ordered to forfeit/repay and the sentence;
  **unverified, to source.**
- **Demand.** "rudy kurniawan" ≈ 13,900/month (+101%); competition 47 (about double
  the hoax). A documentary exists on the subject (*Sour Grapes*, from memory), so
  this audience has a known reference point; **check it before committing.**
- **Fit/risk.** Counterfeit/luxury/pricing, past tense. Requires licensed or
  public-record images of real people; the `images/LICENCES.md` problem is harder than #1.

### 3. The Hunt brothers and the silver squeeze (1979–80)

- **Why story.** Two named brothers try to corner a commodity, then the exchange
  changes the rules and the price collapses in a day. A clean rise/peak/reversal
  with a datable "Silver Thursday".
- **The reversal.** The thing that made them rich on paper (silver) made them
  insolvent when the exchange restricted purchases on margin. (From memory; verify.)
- **Payoff.** The price at the peak and after the fall, and the amount they owed;
  **unverified.**
- **Demand.** "hunt brothers silver" ≈ 30,700/month but **−72%**; "hunt brothers" ≈
  41,000 (−42%) with top markets Pakistan, Indonesia and the UAE (14% each), a low-RPM
  geography profile. Demand is the largest in absolute terms and the most likely to
  attract the wrong audience; it's also *shrinking*. Competition 25–30.
- **Fit/risk.** Commodity story; archive photos and exchange documents need
  licence checking. Because silver prices are in the news, take care to keep every
  sentence in the past tense.

**Ranking logic.** #1 has the cleanest mystery with a solution, the owner's
sub-niche, the lowest competition, and the most licence-friendly images. #2 is the
strongest *character* story but with higher competition and the hardest image
rights. #3 has the largest raw search volume but demand is falling and the audience
skews to low-RPM markets, so it's third despite a good arc.

---

## 9. What I could not do, in order of how much it matters

1. **Retention.** No audience-retention data for other channels was available. The
   patterns above are *what winners contain*, not proof of what holds a viewer.
   After film two ships, the channel's own retention curve is the first real test of
   this playbook. Look for drops at (a) 0:30, (b) the title card, (c) 4:00–6:00, and
   (d) any 3-minute stretch with no gap.
2. **Visual rhythm** (item 5 of the brief). See §5. 25 credits, one video.
3. **Losers.** I read only winners. A pattern is only a pattern if the weak videos
   lack it; `docs/first-video-a-to-z.md` found weak videos are about companies and
   processes (e.g. *The Fall of Trello*), but I did not read their transcripts.
4. **Two transcripts are poor quality** (D word-by-word, A truncated at 1:00).
5. **vidIQ credits remaining: 20 of 75.** I did not call `vidiq_outliers` or
   `vidiq_channel_analytics`; the brief's question needed transcripts and
   keywords, not those.

# The faceless long-form channel: build sheet

Built 14 December 2026. Every number is measured on a 4-core CPU with no
graphics card, or read from a primary source on that date. Where something
is an assumption or unverified, it says so.

---

## 0. Why there is no channel name in this document yet

You asked for the name and logo first. I'm deliberately not giving you one,
and the reason is not stalling.

A channel name is downstream of the niche. "Operator Tape" worked for the
clipping account because we had already settled the lane from campaign-supply
data. Name a long-form channel before you know the sub-niche and you get one
of two failures: a name so generic it signals nothing ("Daily Facts Hub"), or
a name so specific it traps you in a topic the data has not yet justified.

**The logo generator is already built and takes any initials.** It is a
30-second job the moment the name exists:

```bash
python clipkit/brand/make_logo.py --initials XX --out brand/out
```

So: niche first, in §2. Name and logo the same day we have it.

What I will commit to now are the **naming rules**, because they are
niche-independent:

- Two words or one compound word. No numbers, no underscores, no "Official".
- **Write the initials down and look at them cold.** This killed "Founder
  Tape" last week — FT reads as the Financial Times.
- Say it out loud. If it has to be spelled, it is wrong.
- Avoid "Facts", "Hub", "Daily", "Insider", "Explained". They are the
  vocabulary of the exact content category under the most scrutiny.
- It must survive you getting bored of the first twenty videos.

---

## 1. How I analyse channels — answered, and the answer is "nothing needed"

You asked how to enable me to search YouTube and analyse channels. I tested
it: **you don't need to enable anything.** No API key, no Google Cloud
project, no quota, no cost.

`yt-dlp` reads the same public pages a browser does. I built `ytscout/`
around it.

```bash
cd ytscout

# find what already ranks for an idea
python scout.py search "how roman concrete was made" --limit 20

# scan a whole niche across several queries, see who owns it
python scout.py niche "roman engineering" "ancient construction" "lost technology"

# tear a single channel down
python scout.py channel @SomeChannel --sample 60 --dates 12

# pull a channel's best thumbnails to study side by side
python scout.py thumbs @SomeChannel --top 9

# the watch-hour arithmetic for any assumption you want to test
python scout.py maths --views 40000 --minutes 18
```

### What the teardown tells you

Real output, run against a known faceless channel:

```
  views    median 315.0K   p90 893.0K   max 2.5M
  outlier ratio (p90/median)  2.8x
  median length               17.8 min   (100% are 10min+)
  titles   median 49 chars
           20% contain a number, 2% are questions
```

The metrics that matter, and why:

| Metric | What it tells you |
|---|---|
| **Views per subscriber** | Above ~1.0 means the algorithm is pushing them, not their audience. That is a niche a newcomer can enter. Below 0.3 means an old channel coasting — unwinnable. |
| **Outlier ratio** (p90/median) | High means format and topic choice decide outcomes. Low means the subscriber base is the ceiling. You want high. |
| **Months active** | A channel 10 months old at 300K median views is proof the opening is *current*, not historical. |
| **Uploads/month** | Above ~20 is a team. You cannot match it; don't pick that fight. |
| **Median length** | Feeds straight into the watch-hour maths below. |

The tool prints an **opportunity score** with its reasons listed. It ranks
candidates for you to read. It is not a verdict, and it cannot tell you
whether a topic is interesting.

### One honest limitation

Per-video lookups (needed for upload dates and cadence) get refused by
YouTube's bot check from this cloud container — I measured **0 of 6
succeeding**. Search and channel listings work fine. From your home
broadband this should mostly work; the tool now counts failures and tells
you, rather than silently reporting "no dates".

---

## 2. Choosing the niche — the method, and the trap

### The arithmetic that sets the target

8,000 watch hours = **480,000 watch minutes**. At 40,000 views and 18 minutes
per video:

| Retention | min/view | Views for 8,000h | Videos needed |
|---|---|---|---|
| 20% | 3.60 | 133,333 | 3.3 |
| 30% | 5.40 | 88,889 | 2.2 |
| 40% | 7.20 | 66,667 | 1.7 |
| 50% | 9.00 | 53,333 | 1.3 |

Retention is the lever. Halving it doubles everything. Retention percentages
are assumptions — YouTube publishes nobody's but your own.

### The screening criteria

A sub-niche qualifies only if **all** of these hold:

1. **At least two channels under ~18 months old with views per subscriber above 1.0.** Proof the opening is current.
2. **Median length 12–25 minutes** on those channels. Watch-hour efficient.
3. **Uploads 4–8 per month.** Matchable by one person with a degree to finish.
4. **Evergreen, not trending.** The test: would this video still make sense in two years? If no, your back catalogue stops earning the moment you stop posting, and the whole model dies.
5. **Facts exist and are checkable.** You need primary sources. This is what makes the content yours rather than a reskin.
6. **No sensitive-advice overlap.** YouTube bars monetization for AI personas giving health, legal, financial or political advice. With an AI voice you are squarely in scope. **Stay off medical, legal, financial and political advice entirely.** History, engineering, nature, disasters, logistics, archaeology, aviation, infrastructure are all clear.

### The trap, stated plainly

You said "by analysing existing channels." Analysis is fine — everyone does
it. The failure is specific and I want it named before we start:

> **Copy structure. Never copy substance.**

Pacing, title grammar, chapter rhythm, thumbnail contrast, how long before
the first hook — copy freely. **Subject, research and argument must be
yours.** The policy text is unambiguous: content that "mimics existing
formats or stories to a degree that the videos feel interchangeable" is not
eligible to monetize, and it is judged on the channel as a whole, by a human,
after you have done all the work.

The prompts in the screenshots you sent say "picks the easiest 1 to copy" and
"follow the 3 repeatable title templates." Used as written, they build exactly
the channel that reaches 8,000 hours and then fails review.

---

## 3. The voiceover decision — measured

You said ElevenLabs and/or free alternatives. I benchmarked the free one.

**Piper** (ONNX, runs offline on CPU), `en_US-lessac-medium`, 63 MB:

| Script | Audio produced | Time | Speed |
|---|---|---|---|
| 390 words | 2.0 min | 3.8s | 31× realtime |
| 1,950 words | 9.8 min | 17.9s | 33× realtime |
| 7,800 words | 39.2 min | 63.3s | **37× realtime** |

**A 20-minute narration renders in about 32 seconds, free, offline, with no
quota and no account.**

| | Piper | ElevenLabs |
|---|---|---|
| Cost | £0, forever | paid, per-character |
| Speed | 37× realtime on your laptop | network round-trip |
| Offline | yes | no |
| Quota | none | yes |
| Naturalness | clearly synthetic but clean | substantially better |

**My recommendation: start on Piper.** Not because it sounds better — it
doesn't — but because at month one you have no revenue, and voice is the
easiest thing in this entire stack to swap later. The script is a text file;
changing narrator is a re-render, not a rebuild.

Move to ElevenLabs when ad revenue pays for it, and judge the upgrade on
*measured retention*, not on how it sounds to you in isolation.

Two honest caveats:
- **I cannot assess voice quality — I can't listen.** Generate a 60-second sample on your own machine and judge it on your own ears and headphones before you commit.
- **I have not verified ElevenLabs' current pricing**; check it yourself rather than trusting any figure from a guide.

AI narration is permitted. YouTube explicitly allows "using AI to edit your
video scripts or generate a unique background visual." The thing that is
barred is generic templated content with no original insight — which is a
statement about substance, not about voice.

---

## 4. Thumbnails — and a spec correction

**Every guide online is out of date on this.** YouTube's current published
recommendation, read 14 Dec 2026:

| | Current official spec | What guides still say |
|---|---|---|
| Resolution | **3840 × 2160** | 1280 × 720 |
| Minimum width | 640 px | — |
| File size | **50 MB** (mobile and desktop) | 2 MB |
| Format | JPG or PNG | — |
| Aspect | 16:9 | 16:9 |

Custom thumbnails need a **verified account**. Thumbnails are also subject to
Community Guidelines — a violating thumbnail earns a strike, and repeat
offences can cost you custom thumbnails for 30 days or the channel.

### The kit

```bash
cd studio
python thumb.py make "Rome's Lost Recipe" --bg source.jpg
python thumb.py ab "Variant A" "Variant B" "Variant C" --bg source.jpg
python thumb.py check existing.jpg
```

Every render writes a **legibility strip**: the thumbnail at 168 px, 246 px
and 360 px, side by side on grey. 168 px is roughly how wide a suggested
video is on a phone — the size that actually decides your click-through.

> If you cannot read the headline in the leftmost tile, the design has
> failed, no matter how good it looks full size.

The tool enforces this rather than suggesting it:

- **Caps the headline at four words** and tells you it did. Measured: more does not read at 168 px.
- **Checks contrast** against the actual pixels behind the text, using the WCAG ratio (validated against the known values: white-on-black 21.0, identical colours 1.0). Below 4.5:1 it warns.
- Rejects anything under YouTube's 640 px minimum, flags non-16:9, flags over 50 MB.
- Covers and crops backgrounds — never distorts them.

---

## 5. Titles

Use `scout.py channel` to extract the real patterns from channels that are
already winning — it reports median title length, the share containing a
number, the share that are questions, repeated openers and repeated phrases.

Then: copy the *grammar*, not the *topic*. If a channel's pattern is
`"The <adjective> <noun> That <verb>ed <consequence>"`, that structure is
free to use. Their actual subjects are not.

Keep titles under about 60 characters so they don't truncate on mobile, and
make sure the video delivers the title's promise inside the first minute —
otherwise retention collapses and you've also walked into the "malicious
clickbait" line in the Spam Policy.

---

## 6. The production workflow

### Measured machine cost per 20-minute video

| Step | Measured | Notes |
|---|---|---|
| Narration (Piper, CPU) | **~32 s** | 37× realtime |
| Render 1080p, stills + slow pan + audio | **~3.3 min** | 6× realtime, measured |
| Thumbnail | ~2 s | |
| **Total compute** | **under 5 minutes** | |

**The computer is not your bottleneck. Not even close.** Everything that
costs real time is judgement: picking the topic, doing the research, writing
a script that holds for 20 minutes, and sourcing images you have the right to
use.

Honest estimate — *my estimate, not a measurement* — for the human half:
**4–7 hours per video** at the start, falling toward 3–4 once the format is
settled. At one video a week that fits a student timetable. At two it does not.

### The loop

| # | Step | Where | Roughly |
|---|---|---|---|
| 1 | `scout.py niche` / `channel` to pick the topic | Laptop | 20 min |
| 2 | Research from primary sources; collect citations | Laptop | 60–120 min |
| 3 | Draft the script (AI-assisted, you edit hard) | Laptop | 60–90 min |
| 4 | Fact-check every claim against your sources | Laptop | 30 min |
| 5 | Source images; record licences as you go | Laptop | 45 min |
| 6 | `piper` narration | Laptop | 1 min |
| 7 | Render | Laptop | 4 min |
| 8 | `thumb.py ab` three variants, pick on the 168px tile | Laptop | 10 min |
| 9 | **Review the whole video on your phone** | Phone | 20 min |
| 10 | Upload, title, description with sources, chapters | Phone or laptop | 15 min |
| 11 | Check retention graph 48h later | Phone | 5 min |

**Step 4 is not optional.** It is the difference between a channel that
passes review and one that doesn't, and it's the step the "automated faceless
channel" guides leave out entirely.

**Step 11 is where you actually learn.** The retention graph tells you where
people left. Fix that point in the next script. Do this for ten videos and
you'll beat anyone following a template.

### What stays manual, permanently

- Topic choice
- Fact-checking
- The first 30 seconds of the script
- Thumbnail selection
- Reading the retention graph

Automate the rest as hard as you like.

---

## 7. Image rights — the thing that gets channels struck

With no footage of your own, every visual is someone's property unless you
establish otherwise. Safe sources: public-domain archives, Creative Commons
with attribution honoured, properly licensed stock, and images you generate
yourself.

**Keep a licence note per image, per video, in the project folder.** When a
claim arrives — and on a channel that works, one will — the note is the whole
defence. Reconstructing it later is impossible.

---

## 8. What I need from you to go further

1. **Three to six topic areas you'd genuinely not mind reading about for a year.** Not what you think pays — the RPM list you were sent is a lead magnet and I won't pick from it. Interest is the only reliable predictor of whether video 30 gets made, and video 30 is where this is decided.
2. **Hours per week you'll actually give it**, honestly. One video a week needs 4–7 hours. If it's 3, we design a different cadence rather than pretend.

Give me the topic areas and I'll run the screen in §2 across them with real
channel data, come back with the two or three sub-niches that survive, and
then we name the channel and build the logo the same day.

---

## Sources

Verified 14 Dec 2026: [Custom thumbnails](https://support.google.com/youtube/answer/72431) ·
[Channel monetization policies](https://support.google.com/youtube/answer/1311392) ·
[Spam Policy](https://support.google.com/youtube/answer/2801973) ·
[Changes to the YPP](https://support.google.com/youtube/answer/12843009) ·
[YPP overview & eligibility](https://support.google.com/youtube/answer/72851)

Benchmarks: 4 CPU cores, 15 GB RAM, no GPU. Piper `en_US-lessac-medium`;
ffmpeg 6.1.1 libx264 `veryfast` CRF 21.

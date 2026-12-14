# First video: A to Z

Research and workflow, 14 December 2026. Data measured from public YouTube
pages on that date; policy quoted from YouTube's own help centre.

---

## 0. What I could and could not do

**vidIQ: not possible.** It is a browser extension and an authenticated web
app. I have no connector for it and I will not invent its numbers.

What I did instead: listed 80 uploads each from 11 channels with `yt-dlp` and
measured them directly. That covers views, durations, title patterns, outlier
ratios, subscriber counts where YouTube returns them, and thumbnails.

**What vidIQ would add that I genuinely cannot get:** search-volume estimates
for keywords, competition scores, per-video tag lists, and its own subjective
"score". Of those, only **search volume** is a real loss. If you install the
free tier yourself, use it for exactly that and ignore the scores.

**Also not available from here:** per-video upload dates. YouTube's bot check
refuses those lookups from a datacenter IP (measured 0 of 6 succeeding). Run
`python scout.py channel @X --dates 12` on your own laptop and it should work.
That gives upload cadence and channel age, which I've had to leave out.

---

## 1. The eleven channels, measured

| Channel | Subs | Median views | Max | Outlier ratio | Median length | n |
|---|---|---|---|---|---|---|
| **James Jani** | 2,220,000 | 1,700,000 | 19,000,000 | **5.5×** | 21.1 min | **22** |
| fern | 5,770,000 | 4,700,000 | 16,000,000 | 1.8× | 25.6 min | 80 |
| Wendover | ? | 1,400,000 | 3,900,000 | 2.0× | 21.6 min | 80 |
| MagnatesMedia | ? | 1,150,000 | 12,000,000 | 3.5× | 23.3 min | 80 |
| How Money Works | ? | 950,500 | 3,300,000 | 1.8× | 16.5 min | 80 |
| ColdFusion | 5,270,000 | 842,500 | 3,500,000 | 1.9× | 20.1 min | 80 |
| Bright Sun Films | ? | 706,000 | 5,000,000 | 2.1× | 17.6 min | 80 |
| Business Casual | ? | 628,000 | 5,600,000 | 4.5× | 9.0 min | 80 |
| Modern MBA | ? | 620,500 | 3,500,000 | 2.4× | 34.3 min | 80 |
| Asianometry | 977,000 | 216,000 | 924,000 | 2.1× | 23.3 min | 80 |
| Logically Answered | 930,000 | 186,500 | 1,500,000 | 2.5× | 15.4 min | 80 |

**James Jani is the right model and the data says why.** 2.22 million
subscribers on **22 videos**. The highest outlier ratio in the set at 5.5×.
That is a channel that posts rarely and swings for the fence — which is
exactly the shape a student with one video a week needs. Compare Asianometry:
80 uploads, 216,000 median. Excellent work, far more of it, a tenth the reach.

---

## 2. The pattern, from 55 breakouts vs 55 underperformers

A "breakout" here is a video at **≥1.5× its own channel's median**, so this
compares like with like rather than big channels against small ones.

### 2.1 The topic rule — the strongest finding by far

> **Breakouts are about people and crimes. Underperformers are about companies and processes.**

| Won | Lost |
|---|---|
| The Fake Genius: a $30 BILLION Fraud | The Fall of Trello |
| The Secret Chinese Company That Owns Everything | The Slow Decline Of Exxon |
| Rockefeller: The World's First Billionaire | Intel's 30 Years in Costa Rica |
| The Homeless Teen Who Created Louis Vuitton | Why Airlines Don't Make Airplanes |
| The Most Illegal Business In The World: Silk Road | The Business of Halloween |

Both columns are competently made by capable channels. The right-hand column
explains *how a thing works*. The left-hand column tells you *what someone
did*. Same niche, five to fifty times the audience.

**Every video idea must name a person and a transgression, or a person and an
improbable achievement.** If your idea is an industry or a mechanism, you have
the losing column.

### 2.2 Length

| | Median | IQR |
|---|---|---|
| Breakouts | **23.0 min** | 17–30 min |
| Underperformers | 16.8 min | — |

The very biggest run far longer: 41, 49, 54, 65, 79 minutes.

**This revises the earlier plan.** We said 15–25 minutes; the data says
**20–30 minutes**, and going longer is rewarded rather than punished. It also
improves the watch-hour arithmetic: at 25 minutes and 35% retention you need
roughly 55,000 views total for 8,000 hours, not 76,000.

### 2.3 Titles — and three pieces of received wisdom that are wrong here

| Feature | Breakouts | Weak |
|---|---|---|
| Median characters | 40 | 40 |
| Median words | 7 | 7 |
| **Contains a number** | **0%** | **0%** |
| **ALL-CAPS word** | **0%** | **0%** |
| Is a question | 5% | 11% |
| **Contains a colon** | **24%** | **9%** |

- **Length is not a differentiator.** Both groups sit at 40 characters.
- **Nobody in this niche uses numbers in titles. Nobody uses caps.** The
  standard faceless-channel advice ("7 Shocking Facts…", "INSANE") is simply
  not how this lane works, in either column.
- The one real signal is the **colon**: a two-part title, intrigue then payoff.
  *"The Fake Genius: a $30 BILLION Fraud."* Honest caveat — that's 13 videos
  versus 5. It's suggestive, not statistically strong.

### 2.4 Thumbnails

From the eight biggest videos in the set (7.8M–19M views):

- **7 of 8 contain a human face — never the creator's.** It is the *subject's*
  face: Sam Bankman-Fried, Rockefeller, an FBI agent. A faceless channel still
  needs a face; it just isn't yours.
- **Red is the single accent colour in 6 of 8**, over an otherwise dark or
  desaturated frame.
- **Text is 2–4 words**, often split across two weights: "THE UNTOLD TRUTH
  ABOUT" small, "MONEY" huge.
- **Faces are serious or troubled.** No smiles, no open-mouth shock face.

Two schools: cinematic and restrained (James Jani, fern) versus saturated and
maximalist (MagnatesMedia). **Copy the cinematic school** — see §3.

> **Rights warning.** Those faces are press and archive photographs owned by
> agencies. Large channels license them or carry the risk. You cannot assume
> fair dealing. §5.5 covers what to do instead.

---

## 3. The cross-reference you asked for: where views and revenue come apart

I checked the breakout topics against YouTube's advertiser-friendly content
guidelines. The tiers are worded "can earn ad revenue" / "will receive limited
ad earnings" / "will receive no ad earnings".

**Several of the biggest videos in this niche sit in restricted tiers.**

| Topic | Tier, in YouTube's words |
|---|---|
| International drug trade *as a whole* | can earn ad revenue |
| "Educational or documentary content on DTOs" | **limited** |
| "Non-educational videos focused on specific DTOs, DTO leaders" | **none** |
| Controversial issues (abuse, self-harm, suicide, abortion) — "artistic, educational, documentary, or scientific representation" | **limited** |
| Sensitive events | YouTube "may prevent monetization of any content related to a sensitive event" |
| Shocking content | full only when "obscured or shown in context" |

So fern's cartel documentary at 9.9M views is **limited ads at best**. The
Nazi and KKK videos sit near sensitive-events and hateful-content lines.

**Financial fraud and financial crime are not addressed anywhere in the text I
could verify.** A line about "Documentaries about crime" earning full ads
appeared only in a model-generated summary of the page's tail, not verbatim —
I am marking it unverified rather than leaning on it.

### The conclusion that should drive every topic choice

Split the niche's winners in two:

| **Work here** | **Avoid, despite the view counts** |
|---|---|
| Financial fraud and fraudsters | Drug cartels and their leaders |
| Corporate collapse and cover-ups | Nazis, extremism, hate movements |
| Business empires and their founders | Abuse and institutional abuse exposés |
| Scams, Ponzi schemes, market manias | Anything touching a live sensitive event |

The left column is James Jani's actual lane: *The Fake Genius*, *Crypto: The
World's Greatest Scam*, *The Untold Truth About Money*. The right column is
fern's, and it is a worse business even at higher view counts.

**Do not use raw view counts as your target metric.** They mislead by design here.

---

## 4. One-time setup (about 2 hours, once)

### 4.1 Accounts

1. **New Google account** for the channel. Not your personal one.
2. **2-Step Verification on** before anything else.
3. youtube.com → create a **Brand Account** channel (not the personal one). A
   Brand Account can be transferred and can have managers; a personal channel
   cannot.
4. YouTube Studio → Settings → Channel → **Basic info**: country, keywords.
5. **Verify the account** (Settings → Channel → Feature eligibility →
   intermediate features, phone verification). **Custom thumbnails require a
   verified account.** Do this on day one or you cannot upload a thumbnail.
6. Settings → Channel → Advanced → set whether content is **made for kids**:
   answer **No** at channel level, and per video.
7. Upload a banner, profile picture, and a channel description.

### 4.2 Tooling

```bash
git clone <this repo> && cd General

cd clipkit  && bash setup.sh          # ffmpeg, whisper, yt-dlp
cd ../ytscout && python -m pytest tests/ -q
cd ../studio  && python -m pytest tests/ -q

pip install piper-tts
python -m piper.download_voices en_US-lessac-medium     # 63 MB
```

Verify ffmpeg has libass or captions silently fail:
```bash
ffmpeg -version | grep enable-libass
```

### 4.3 The name and logo

Still deferred until you confirm the lane, and still a 30-second job:
```bash
python clipkit/brand/make_logo.py --initials XX --out brand/out
```
Naming rules from the earlier sheet still stand — two words, write the initials
down and look at them cold, avoid "Facts/Hub/Daily/Explained".

---

## 5. Making the first video

### 5.1 Pick the subject (30 min)

Run the niche scan, then apply the §2.1 rule.

```bash
cd ytscout
python scout.py search "financial fraud documentary" --limit 25
python scout.py channel @JamesJani --sample 60 --dates 12
```

Your idea must pass **all five**:

1. **Names a person.** Not an industry, not a company, a person.
2. **Has a transgression or an improbable achievement.** Fraud, collapse, a
   cover-up, or someone who built something absurd from nothing.
3. **Is settled history.** Court documents, filings, published reporting. No
   live cases, no speculation.
4. **Clears §3.** Financial crime — yes. Cartels, extremism, abuse — no.
5. **Has at least six independent sources** you can actually read.

Write the title before the script. If you cannot write a title you'd click,
the idea is wrong, and you've lost twenty minutes instead of six hours.

### 5.2 Research (90–120 min — the step that cannot be skipped)

Open a folder per video: `videos/01-<slug>/`.

```
videos/01-slug/
  sources.md      every claim -> url, author, date, retrieved date
  script.md
  images/
    LICENCES.md   every image -> source, licence, link
  audio/
  out/
```

Primary sources only: SEC filings and litigation releases, court judgments,
company annual reports, contemporaneous reporting from named outlets,
published books with page numbers.

**`sources.md` is not optional admin.** It is the artefact that makes this
channel yours rather than a reskin, and it is what you paste into the video
description. It is also your only defence if a claim is challenged.

### 5.3 Script (90 min with AI, and you edit hard)

Target **3,500–4,500 words** for a 23–28 minute video.

Structure that the breakouts share:

| Section | Length | Job |
|---|---|---|
| Cold open | 0:00–0:30 | The single most incriminating fact. No logo, no "hey guys", no channel intro. |
| The promise | 0:30–1:00 | What the viewer will understand by the end. |
| Act 1 | ~25% | Who this person was before. Make them sympathetic or impressive. |
| Act 2 | ~45% | The mechanism. How it actually worked. This is where your research shows. |
| Act 3 | ~25% | The collapse, and what it cost real people. |
| Close | final 60s | What it means. No call to action beyond a single subscribe line. |

Use Claude for: synthesising your `sources.md` into an outline; drafting each
act; tightening. **Never** for sourcing facts — it will produce plausible
citations that do not exist, and one fabricated claim in a fraud documentary
is the whole channel.

**Then fact-check every claim against `sources.md`, line by line.** Delete
anything you cannot source. This is the 30 minutes that decides whether the
channel survives review.

### 5.4 Narration (1 min of machine time)

```bash
cd videos/01-slug
piper -m ~/voices/en_US-lessac-medium.onnx -f audio/vo.wav < script.txt
```

Measured: **37× realtime**, so a 25-minute narration takes about 40 seconds.

Script it for a synthetic voice: short sentences, commas where you want a
breath, spell out numbers ("thirty billion dollars", not "$30bn"), avoid
abbreviations it will mangle. Listen to the first 60 seconds before generating
the rest — **I cannot judge voice quality, I can't listen. You must.**

Move to ElevenLabs (Creator, $22/month, 121k credits ≈ 7 videos) only once ad
revenue covers it.

### 5.5 Visuals, and the rights problem

**Safe sources, in order:**
1. Public domain archives — Library of Congress, National Archives, Wikimedia
   Commons (check each file's licence, not the page's).
2. Court and regulatory documents — filings, exhibits, charts. Often public
   domain, and they look authoritative because they are.
3. Your own charts — make the data visual rather than using a photo.
4. Properly licensed stock.

**For living people:** press photographs are agency-owned. Rather than lift
them, use the public record — the court sketch, the SEC complaint header, the
company's own filed documents, a chart of the share price. It is lower risk
and it looks more credible.

Record a licence line per image in `images/LICENCES.md` as you go.
Reconstructing it later is impossible, and a claim will come eventually.

### 5.6 Assembly (~4 min of machine time)

12–20 stills with a slow push-in over the narration. Measured: a 20-minute
1080p render takes **about 3.3 minutes** at 6× realtime on 4 CPU cores.

One image per 60–100 seconds, cutting on sentence boundaries. Match the cut to
the narration beat, not to a timer.

### 5.7 Thumbnail and title (30 min — do not rush this)

```bash
cd studio
python thumb.py ab "The Fake Genius" "Trusted By Everyone" "Thirty Billion Gone" --bg images/hero.jpg
```

Apply §2.4: subject's face, dark or desaturated frame, one red accent, 2–4
words, serious expression. Built to YouTube's current spec — **3840×2160,
640px minimum, 50 MB cap**, not the 1280×720/2MB every guide still quotes.

**Pick on the 168px tile only.** That is the width a suggested video renders
at on a phone. If you can't read it there, it has failed.

Title: ~40 characters, seven words, two parts with a colon, no number, no caps.

### 5.8 Upload — every field

| Field | What to do |
|---|---|
| Title | §5.7. |
| Description | First two lines carry the hook (that's all that shows). Then **your full source list**. This is what separates you from a content farm, and reviewers read descriptions. |
| Thumbnail | Custom. Requires the verified account from §4.1. |
| Playlists | Create one for the series before you upload. |
| Audience | **"No, it's not made for kids."** |
| Age restriction | None unless genuinely warranted. |
| Paid promotion | Tick only if there genuinely is one. |
| Altered content / AI disclosure | **Disclose synthetic narration.** YouTube says disclosure "is not a free pass to violate our policies", but non-disclosure is itself a problem. Disclosing does not reduce monetization eligibility. |
| Tags | Low value. A handful of accurate ones. Not a keyword dump — that is listed as a spam signal. |
| Category | Education, or News & Politics if it fits better. |
| Language & captions | Set the language. Upload a caption file — you have the transcript already. |
| Chapters | Put timestamps in the description. Helps retention and watch time. |
| End screen | One: subscribe. Nothing else on video one. |
| Monetization | Not available yet. Leave it. |
| Comments | On, held for review. |
| Publish | Schedule rather than publish instantly, so you upload when you're calm, not at 1am. |

### 5.9 The first 48 hours

Do **not** post the link everywhere. Traffic from off-platform with no watch
time is worse than no traffic.

At 48 hours, open Analytics and read, in this order:

1. **The retention graph.** Where did they leave? That exact timestamp is your
   note for the next script.
2. **Average view duration in minutes.** This is the number the watch-hour
   target is made of. Percentage is vanity; minutes are the business.
3. **Impressions click-through rate.** Low with good retention means the
   thumbnail failed. High with poor retention means the title over-promised —
   which is also the "malicious clickbait" line in the Spam Policy.
4. **Traffic source.** Browse and suggested mean the algorithm is testing you.
   External only means it isn't.

Change **one** thing on the next video. Changing three teaches you nothing.

---

## 6. Pre-publish checklist

- [ ] Idea names a person and a transgression
- [ ] Topic is in the left-hand column of §3
- [ ] Six or more independent sources in `sources.md`
- [ ] Every claim in the script traced to one of them
- [ ] No forward-looking claim; nothing that reads as financial advice
- [ ] 3,500+ words, 20+ minutes
- [ ] Cold open is the strongest fact, inside 30 seconds
- [ ] Narration listened to end to end by you
- [ ] Every image has a licence line
- [ ] Thumbnail legible at 168px
- [ ] Title: no number, no caps, ~40 chars, colon
- [ ] Description has the hook and the full source list
- [ ] "Not made for kids" set
- [ ] AI narration disclosed
- [ ] Captions uploaded
- [ ] Chapters in the description

---

## 7. What is still missing, honestly

1. **Upload cadence and channel age** for these 11 channels — blocked by
   YouTube's bot check from this container. Run `scout.py channel @X --dates 12`
   on your laptop and send me the output.
2. **Search volume per topic** — needs vidIQ or similar. Free tier is enough.
3. **The name and logo** — waiting on your confirmation of the lane.
4. **Retention data** — nobody's but your own, and only after video one.

---

## Sources

Channel data: 80 uploads each from 11 channels via yt-dlp, 14 Dec 2026.
Raw data in `research/niche-teardown-2026-12-14.json`; scripts alongside it.

Policy, read 14 Dec 2026:
[Advertiser-friendly content guidelines](https://support.google.com/youtube/answer/6162278) ·
[Channel monetization policies](https://support.google.com/youtube/answer/1311392) ·
[Spam Policy](https://support.google.com/youtube/answer/2801973) ·
[Custom thumbnails](https://support.google.com/youtube/answer/72431) ·
[Changes to the YPP](https://support.google.com/youtube/answer/12843009)

Benchmarks: 4 CPU cores, no GPU. Piper 37× realtime; 1080p render 6× realtime.

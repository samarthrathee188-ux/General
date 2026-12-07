# Paid clipping: the complete operating manual

Built 7 December 2026. Every number here is either measured on this machine
or read from a primary source on that date. Where I could not verify
something, it says so.

---

## 0. Before anything: the one thing that changes this plan

**Which country are you operating from, and is TikTok usable there?**

It changes three things, and I have not assumed an answer:

1. **TikTok availability.** TikTok carries the most clipping campaigns of any
   platform (539 live). If you cannot use it, Instagram is your primary
   (522 live) and the plan barely changes. If you *can*, you post the same
   clip to both and roughly double the revenue per unit of work.
2. **Payouts.** Clipping platforms pay in USD. Which methods reach you, and
   what the fees and tax treatment are, depends on your country.
3. **Audience gating.** This is the one that actually decides whether you
   earn. See §2.

Everything below works either way. Answer this and I will collapse the
branches.

---

## 1. What you are actually running

You are not building an audience. You are building **a small distribution
asset that brands rent by the view.**

The unit of work is one clip. The unit of revenue is 1,000 views. You are
paid on *views that qualify*, not on clips produced. Everything in this
manual exists to raise views-per-hour-of-your-time.

### The market, read 7 Dec 2026, 16:38 UTC

| | |
|---|---|
| Live campaigns, all types | 986 |
| Live **clipping** campaigns | 608 |
| …above the quality floor | 100 |
| Unspent budget across the market | $2,290,166 |
| New campaigns that day | 32 |
| **Median listed rate** | **$1.50 per 1,000 views** |
| 25th–75th percentile | $1.00 – $2.00 |

Read that median carefully, because it is the whole business:

> **1,000,000 views ≈ $1,500 gross.** After platform fees, typically
> $1,350–$1,800 net depending on the campaign.

| Monthly views | Net at $1.80/1k | Net at $1.35/1k |
|---|---|---|
| 50,000 | $90 | $68 |
| 250,000 | $450 | $338 |
| 1,000,000 | $1,800 | $1,350 |
| 3,000,000 | $5,400 | $4,050 |

Anyone showing you a clipping income screenshot without a view count is
showing you nothing.

---

## 2. The gate nobody warns you about

The best-paying campaigns require a **minimum share of Tier-1 viewers**.
From the live board:

| Campaign | Rate (net/1k) | Audience requirement |
|---|---|---|
| Boxabl "The Deranged AI" | $1.80 | ≥40% US, UK, Canada, Australia |
| Topps × Clipfarm | $0.90 | ≥40% US |
| Backyard Breaks | $1.80 | ≥50% US |
| Sad Baby × Nook Nooks | $1.80 | ≥30% US |
| First Press (podcast) | $1.35 | ≥40% US, UK, CA, AU |
| Theinsidedeal × Ryan Serhant | $1.13 | ≥40% US, CA, AU, UK |

**This, not your editing, is the binding constraint.** A clip with 500,000
views from the wrong countries can pay nothing on these campaigns.

Your audience geography is set almost entirely by **what is in the frame and
what language is spoken in it** — not by your location, and not by any
"VPN trick," which violates platform terms and gets accounts banned.

So the entire niche decision reduces to: *what footage reliably attracts
American viewers?*

---

## 3. The niche

### How I chose it

Live clipping campaigns by niche, 7 Dec 2026:

| Niche | Live campaigns | Above quality floor |
|---|---|---|
| **Podcast** | **117** | **29** |
| Gaming | 74 | 9 |
| Film & TV | 66 | 14 |
| Streams | 47 | 8 |
| Sports | 30 | 7 |

Podcast is not a close call. It is 19% of all clipping campaigns and **29% of
the ones worth taking** — nearly double the next niche on quality-adjusted
supply. It is also the most durable: podcasts are produced continuously and
need clipping permanently, whereas gaming and film campaigns spike around
launches and then vanish.

By platform: TikTok 539 campaigns, Instagram 522, YouTube 372. Post to all
three you can reach; the clip is the same file.

### The actual lane

**Business and money podcast moments — founders, operators and investors
saying one concrete thing.**

Narrow enough that the algorithm learns who to show you to. Wide enough that
it absorbs finance, tech, startup, real-estate, career and self-improvement
campaigns as they appear.

Why this lane specifically:

- **It is natively Tier-1.** Business-podcast audiences skew heavily US/UK/CA/AU.
  That is the §2 gate solved by content choice rather than by trickery.
- **It is advertiser-safe.** No 18+ label, no gambling or crypto gates. Those
  campaigns pay more per view ($3.00/1k on the MyStake one) but restrict
  reach, carry age limits, and in many countries carry legal exposure.
- **It works with zero voiceover.** The value is in what the speaker said.
  You add framing, captions and selection. This matters because you have
  ruled out recording your own voice.
- **Supply is permanent.** New episodes weekly, forever.

### What I rejected and why

- **Gaming** — 74 campaigns but only 9 above floor, and it is the most
  saturated clipping lane there is.
- **Gambling / crypto** — highest rates on the board, but age-gated,
  reach-limited, and a regulatory problem in many jurisdictions.
- **Music / sound campaigns** — you are competing on edit aesthetics against
  people who have done it for years.
- **Sports** — only 30 campaigns, and the rights position on sports footage is
  the most aggressive of any category.

---

## 4. Name, handle, logo

### The name

**Operator Tape** — handle **@operatortape**

- *Operator* is insider business language for someone who actually runs a
  company. It signals the lane to both viewers and brands.
- *Tape* means recordings, and in markets "the tape" means the live feed.
- Two words, nine letters plus one, reads at a glance, no numbers, no
  underscores, no "clips" in the name — which is what makes brands treat you
  as a media account rather than a repost farm.

**Backups, in order:** `@quietleverage` · `@thesignalcut` · `@ninefiguretape` · `@operatorcut`

**I cannot verify that any of these handles are free, and I have not run a
trademark search.** Check each on every platform before you commit, and
search the name as a company name too.

**One name I actively rejected:** my first pick was *Founder Tape*, which
monograms to **FT** — the Financial Times. For a business-media account that
is a genuine confusion risk, so it is out. Apply the same test to anything
you pick: write the initials down and look at them cold.

### The logo

Generated, in the repo, at `clipkit/brand/out/`:

```bash
python clipkit/brand/make_logo.py --initials OT --out clipkit/brand/out
```

Six variants (three palettes × circle and rounded-square), 1024×1024 PNG.
**Take `logo_ot_ink_circle.png`** — black field, white monogram, yellow
accent bar matching your caption highlight colour.

The script also writes `preview40_*.png`: the logo crushed to 40 pixels and
blown back up. That is the only size that matters, because that is how it
appears in a feed. If a design fails that test it is a bad logo however good
it looks large.

To rebrand, change `--initials`. To recolour, edit `PALETTES` in the script.

### Bio

```
Operator Tape
The one thing they actually said.
Business podcasts, cut short. New clips daily.
```

No link in bio for now. A link that goes nowhere useful costs you credibility
with brands and does nothing for you.

---

## 5. Account setup — every setting

Do this once, on your phone, in about 30 minutes.

### Before you create anything

- **A separate email** for this account. Not your personal one.
- **Two-factor authentication** on that email *first*. Clipping accounts get
  targeted precisely because they have payout methods attached.

### Instagram

1. Create the account **as a new profile**, not a rename of an existing one.
2. Settings → Account type → **Professional → Creator**. You need this for
   Insights, which is where you read your audience-country split — the number
   §2 turns on.
3. Profile: logo, name "Operator Tape", the bio above.
4. Settings → Privacy → **Public**. Private accounts earn nothing.
5. Settings → **Two-factor authentication → on**.
6. Settings → Creator → **Branded content → allow brand partners**, and learn
   where the **paid partnership label** lives. Some campaigns require it.
7. Reels → **Allow downloads: off**. Your clips get re-stolen otherwise.

### TikTok — only if usable where you are

1. New account, logo, same name and bio.
2. Settings → Account → **Switch to Business Account**. Again: for Analytics.
3. Privacy → **Public**, downloads **off**.
4. Security → **2FA on**.
5. Know where the **"Branded content" / paid-promotion toggle** is.

### YouTube — Shorts only, as a third surface

Only worth doing because 372 campaigns accept YouTube and the clip already
exists. **Do not expect YouTube ad revenue from this account** — re-cut
third-party podcast footage sits squarely inside YouTube's reused-content and
spam policies, and that path is covered in the separate analysis. You are
posting here purely for campaign-counted views.

1. Create a **Brand Account** channel (not your personal one), logo, name.
2. Settings → Channel → Advanced → set country.
3. 2FA on the Google account.

### Clipping platforms

Create accounts on the boards the campaigns sit on — Content Rewards,
Clipster, Clipstake, Promote.fun, Vyro, Evangelist. Most campaigns are
**open-join**: no application.

Then, per campaign: **join → read the brief → cut → post on your own account
→ submit the post link on the platform.** The platform counts your views and
pays. Nothing posts on your behalf, ever.

### Payouts

Set the payout method up **before** your first submission, and complete any
tax form the platform asks for. Getting this wrong is the most common way
people's first payment stalls.

---

## 6. The toolchain — verified, 7 Dec 2026

Everything below I confirmed exists, is current, and runs on CPU.

### Install these

| Tool | Version verified | What it does | Cost |
|---|---|---|---|
| **ffmpeg** | 6.1.1 | every cut, crop, caption burn, encode | free |
| **yt-dlp** | 2026.12.6 | download campaign-supplied source footage | free |
| **faster-whisper** | 1.2.1 | word-level transcription on CPU | free |
| **auto-editor** | 31.11.0 | strips silence and dead air | free |
| **PySceneDetect** | 0.7.4 | finds hard cuts in source | free |
| **LosslessCut** | current | manual trim with no re-encode | free |
| **Kokoro** | 0.7.16 | TTS, if you ever want a voiceover | free |
| **Demucs** | 4.1.0 | split speech from background music | free |

One pin matters and will bite you otherwise:

> **`av<16` is required.** faster-whisper 1.2.1 calls
> `av.open(..., metadata_errors=...)`, which PyAV removed in 16.x.
> With a current PyAV, transcription crashes with
> `TypeError: open() got an unexpected keyword argument 'metadata_errors'`.
> I hit this during the build; `requirements.txt` pins it.

### What I checked and am not recommending

- **Real-ESRGAN, MotionClone, video-retalking** — real projects, but
  diffusion/upscaling models that are impractically slow on a laptop with no
  GPU. Not worth the wall-clock time for short-form.
- **Manim** — real, excellent, and for mathematical animation. Wrong tool.
- **Remotion** — real and genuinely good, but it is a React render farm.
  Heavy setup for an overlay you can do in ffmpeg in one line.

### About the repo lists in those screenshots

I verified them. The results:

- **`hyperframes`** — the infographic lists it at ★94K as a free repo. The
  GitHub repository at that name contains **one file, a README**, pointing at
  `hyperframes.app`, a **commercial cloud rendering product**. It is not a
  free local tool and the star count is not credible.
- **`FavStash`, `OpenMontage`, `video-use`, `agent-video-toolkit`** — I could
  not find repositories at these names at all.
- **Real entries**: yt-dlp, Whisper, whisperX, auto-editor, PySceneDetect,
  LosslessCut, Remotion, editly, Kokoro, Piper, OpenCut, rembg, Real-ESRGAN,
  Demucs, Manim, captacity all exist and are legitimate.

That infographic is a lead magnet with a "Comment EDITOR for the full guide"
call to action. **Roughly half of what I spot-checked was wrong.** Treat star
counts in that format as decoration.

### The pipeline I built and tested for you

`clipkit/` in this repo. Installed, run end-to-end, and unit-tested on
4 CPU cores with no graphics card.

```bash
cd clipkit
bash setup.sh
source .venv/bin/activate
python -m pytest tests/ -q          # 6 passed

python clip.py scan  source.mp4     # transcribe + rank clip windows
python clip.py batch source.mp4 --top 5
```

**Measured, not estimated:**

| Step | Measured | Means |
|---|---|---|
| Transcribe 73.5s (`base`) | 3.4s | 21× realtime → 60-min podcast ≈ **2.8 min** |
| Transcribe 73.5s (`small`) | 8.1s | 9× realtime → 60-min podcast ≈ **6.6 min** |
| Render 30.6s clip, crop + push-in + captions | 9.0s | 0.29× realtime |
| Render 30.6s clip, blurred background | 12.8s | 0.42× realtime |

So **ten finished clips from one hour-long episode costs about 3 minutes of
transcription and 2 minutes of rendering.** The rest of your time is
selection, which is the part that actually determines earnings.

A caveat I want on the record: these were measured against a synthetic
`testsrc2` source, which is noisier and harder to encode than real video.
Real podcast footage should render at least this fast.

---

## 7. Sourcing: where the footage comes from

**Only ever from the campaign.** This is the single most important rule in
the document.

Every clipping campaign supplies its own footage and a brief. You cut from
*that*. You do not go and clip a podcast you like and hope someone pays for
it — that earns nothing and, on YouTube, is a policy violation.

So the order is inverted from what people assume:

> **Pick the campaign first. Find the moment second. Never the reverse.**

### Choosing a campaign — the five checks

1. **Budget left.** A campaign with $843 remaining (SypherPK, as of the 7th)
   will be gone before your clip matures. Want four figures left.
2. **Drain forecast.** Boxabl is forecast to run out around 14 Feb 2027.
   Backyard Breaks, around 17 Dec. That is your working window.
3. **Audience gate.** Can you realistically hit 30–50% US? If not, skip it
   however good the rate.
4. **Open join.** Prefer no-application campaigns while you have no track
   record.
5. **Rate after fees.** Use the net figure, not the headline.

### Which creators to focus on

Not individual creators — **agencies**. The same handful appear across the
board repeatedly: Clip Farm, Reach, Clip Influence, ClipHouse, Clipping
Culture, ClipUp Official, Acrune, BloxClips, The Clip Ship.

Deliver well on one campaign from an agency and their next campaign is
easier to get into. **That relationship is the only compounding asset in this
business.** Pick two agencies in the podcast lane and become reliable for
them, rather than spraying across twenty brands.

---

## 8. The two kinds of clip

You asked about this directly, and the distinction is real.

| | **Account clips** | **Campaign clips** |
|---|---|---|
| Purpose | train the algorithm, build T1 audience | get paid |
| Source | campaign footage you already have rights to use | the active campaign's footage |
| Share | ~30% of what you post, front-loaded | ~70%, rising over time |
| Measured by | views, watch-through, audience country | qualifying views |

**Why you need both:** a brand-new account shows clips to almost nobody. If
your first 30 posts are all campaign submissions, you will earn roughly
nothing from them and conclude the model does not work. The account clips
exist to get the account's distribution to a level where campaign clips are
worth submitting.

**Weeks 1–3:** post mostly to learn what travels. Submit anything that
qualifies, expect little.
**Week 4 onward:** your Insights now show which audience you actually reach.
Choose campaigns to match it, and flip the ratio toward campaign clips.

The hard rule: **never post filler.** Both platforms down-rank accounts whose
recent posts underperform, so a bad clip costs you reach on the next one.
Fewer, better.

---

## 9. The daily workflow

### Phone vs laptop — the split

| Step | Where | Why |
|---|---|---|
| Browse campaigns, read briefs, join | **Phone** | it is a web page; do it on a commute |
| Download source footage | **Laptop** | files are large |
| Transcribe + shortlist moments | **Laptop** | this is the CPU work |
| Choose which moments to cut | **Phone or laptop** | reading a shortlist |
| Render clips | **Laptop** | ffmpeg |
| Review clips before posting | **Phone** | *always.* see below |
| Post | **Phone** | native upload beats desktop upload for reach |
| Submit links to the platform | **Phone** | paste a URL |
| Check analytics | **Phone** | |

**Review on a phone, without exception.** Your captions, crop and pacing are
judged at 6 inches with the sound off. A clip that looks fine on a laptop can
have captions sitting under the app's own buttons. The default
`--caption-margin 520` is set to clear that UI, but check it on your actual
device once and adjust.

### Weekly: the batch session (laptop, ~90 minutes, once)

Do this on one evening. It produces the whole week's content.

```bash
cd clipkit && source .venv/bin/activate

# 1. Source footage from the campaign (5 min)
yt-dlp -f "bv*[height<=1080]+ba/b" -o "src/%(title)s.%(ext)s" "<campaign URL>"

# 2. Transcribe and shortlist (3 min for a 60-min episode)
python clip.py scan src/episode.mp4 --model base --top 20

# 3. Read the 20 candidates. Pick 8-10. This is the only part that matters.

# 4. Render them (2 min)
python clip.py cut src/episode.mp4 --moment 2  --reframe crop --focus 0.45
python clip.py cut src/episode.mp4 --moment 7  --reframe blur
python clip.py cut src/episode.mp4 --moment 11 --reframe crop

# 5. Move out/ to your phone
```

Step 3 is where your judgement lives. The shortlist is ranked on speech
heuristics — hook phrases, pacing, whether it lands on a full stop. It cannot
tell you what is surprising. **Read the transcript text of all 20 and pick
on meaning.**

### Daily (phone, ~10 minutes)

1. Post 2–3 clips, spaced through the day.
2. Write the caption fresh each time — never paste the same text twice.
   Repetitive metadata is itself a spam signal.
3. Submit yesterday's links to the campaign platform.
4. Once a week, not daily, read Insights: **audience country split** first,
   watch-through second, views third.

**Realistic weekly load: ~90 min on the laptop once, plus ~10 min a day on
your phone. Call it 2.5 hours a week.**

---

## 10. Making clips that stand out

Three things decide a clip's performance, in this order.

### 1. Selection (worth more than everything else combined)

A great cut of a boring moment loses to a plain cut of a surprising one. What
travels: a specific number, a reversal of something the viewer assumed, an
admission of failure, a concrete story with a time and a place.

What does not: general advice, anything that sounds like a motivational
poster, anything requiring context you did not include.

### 2. The first second

- Start **on the sentence**, never on a breath or a filler word. The moment
  shortlist already prefers windows that open on a hook phrase.
- The first caption must be on screen in frame one.
- No intro, no logo sting, no "in this clip."

### 3. The treatment

What `clipkit` applies, and why each one is there:

| Treatment | Why |
|---|---|
| 9:16 crop to the speaker | full-screen beats letterboxed |
| Slow push-in (`--zoom 1.08`) | continuous motion suppresses the scroll reflex |
| Word-level captions, active word highlighted | most viewers watch muted |
| Captions at margin 520 | clears the bottom UI of both apps |
| Loudness normalised to −14 LUFS | the level both platforms normalise toward |
| 1080×1920, 30fps, CRF 20, faststart | clean, fast to upload |

Vary `--reframe`, `--focus` and caption size between clips. Identical
treatment across every post is both visually monotonous and, on YouTube,
exactly the "templated" pattern its policies describe.

### Animation, motion and voiceover

- **Motion:** the push-in is enough. Heavier motion graphics cost render time
  you do not have and rarely change retention on talking-head clips.
- **Voiceover:** you ruled it out, and for clipping you do not need it — the
  speaker's own audio *is* the content, and most briefs require you keep it.
  If you ever want narration, Kokoro is installed and free.
- **B-roll:** `--reframe stack --bottom filler.mp4` puts a second video strip
  underneath. Use it rarely. It is a well-worn format and brands increasingly
  dislike it.

---

## 11. Staying inside the rules

### The brief is the contract

Read it per campaign, every time. It governs minimum length, required
hashtags or mentions, whether the brand's logo or link must appear, whether
the paid-promotion label is required, and how long a post must stay up. **A
clip that breaks the brief does not get approved, and unapproved clips pay
nothing regardless of views.**

### Disclosure

If a campaign is a commercial relationship — and it is — use the platform's
own paid-promotion tool: Instagram's branded content label, TikTok's branded
content toggle, YouTube's paid promotion checkbox. Your local advertising
regulator may require this independently of what the brief says.

### Rights

You may use campaign footage **for that campaign, on the terms in that
brief.** Not afterwards, not for a different campaign, not as your own
showreel. When the campaign ends, stop posting its footage.

### YouTube specifically

The clips you post to YouTube Shorts for campaign views sit inside YouTube's
reused-content and spam policies. That is a deliberate, accepted trade — you
are there for campaign-counted views, not YPP. Do not later try to monetize
that same channel through the Partner Program; apply with a separate channel
and original content.

### Never

- Buying views, engagement, or using bots. Every platform and every campaign
  treats this as fraud, and it is the fastest way to lose both the account
  and the earnings.
- VPN or location spoofing to beat audience gates.
- Running many accounts to multiply submissions, unless a campaign explicitly
  allows it.
- Re-uploading someone else's finished clip.

---

## 12. What to expect, honestly

**Months 1–2:** most clips get a few hundred views. You will likely earn
somewhere between nothing and $50 total. This is normal and is not evidence
the model is broken.

**Month 3:** if the account has found an audience, individual clips start
reaching five figures of views. First meaningful payout.

**Months 4–6:** 200,000–600,000 monthly views is a realistic good outcome for
one account run at this cadence. At $1.35–$1.80 net per 1,000, that is
**roughly $270–$1,080 a month.**

Those are my estimates from the measured rates and campaign structure, **not
data about your results.** The rates are verified; the view counts are a
projection.

### Kill criteria — decide these now, while you are calm

Write these down and hold yourself to them:

- **After 60 days and ~120 posts:** if no clip has passed 20,000 views, the
  niche or the selection is wrong. Change the lane, not the effort.
- **After 90 days:** if total earnings are under $50, stop and reassess
  whether this model suits your audience geography at all.
- **If your Insights show under 15% Tier-1 audience at day 60:** the §2 gate
  is closed to you. Either change the content so it is natively American, or
  switch to campaigns with no audience requirement — accepting lower rates.

The failure mode here is not losing money. It is spending nine months on
something that was never going to clear the audience gate, because nobody
told you the gate existed.

---

## 13. What I would do in your first week

| Day | Task | Where | Time |
|---|---|---|---|
| 1 | Check handle availability, create the three accounts, apply settings in §5 | Phone | 45 min |
| 1 | Generate and upload the logo | Laptop → phone | 10 min |
| 2 | `bash clipkit/setup.sh`, run the tests | Laptop | 20 min |
| 2 | Join 3 open podcast campaigns with healthy budgets | Phone | 20 min |
| 3 | Download one source, `scan`, read all 20 candidates | Laptop | 30 min |
| 3 | Render 8 clips, move to phone | Laptop | 15 min |
| 4–7 | Post 2/day, review each on the phone first, submit links | Phone | 10 min/day |
| 7 | Read Insights. Audience country split only. | Phone | 5 min |

Total: a little under four hours in week one, then roughly 2.5 hours a week.

---

## Sources

Policy, read 7 Dec 2026:
[YouTube Spam Policy](https://support.google.com/youtube/answer/2801973) ·
[Channel monetization policies](https://support.google.com/youtube/answer/1311392) ·
[YPP overview & eligibility](https://support.google.com/youtube/answer/72851) ·
[Changes to the YPP](https://support.google.com/youtube/answer/12843009) ·
[Shorts monetization policies](https://support.google.com/youtube/answer/12504220) ·
[Paid promotion disclosure](https://support.google.com/youtube/answer/154235)

Market data: ClippingAlpha live campaign board, read 7 Dec 2026 16:38 UTC.
Rates, budgets, audience requirements and drain forecasts are as listed by
the campaigns on that date and **change daily** — re-read before committing.

Tool versions: verified against PyPI and GitHub on 7 Dec 2026. Benchmarks
measured on 4 CPU cores, 15 GB RAM, no GPU.

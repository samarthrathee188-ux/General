# Varnish — build checklist

Tick as you go. Phases 0–4 are setup and happen once. Phases 5–10 are the
loop you repeat every video.

Menu paths are as YouTube's own help pages described them on 14 Dec 2026.
YouTube moves things; if a path is wrong, the setting still exists — search
for it by name in Studio.

---

## Phase 0 — Before you touch YouTube  ·  ~15 min  ·  any device

- [ ] Create a **new Gmail address** for the channel. Not your personal one.
      If the channel ever gets sold, transferred or compromised, you want it
      isolated.
- [ ] Turn on **2-Step Verification** on that Google account **before**
      anything else. A monetised channel is a target.
- [ ] Save the recovery codes somewhere offline.
- [ ] Decide where project files live on your laptop, e.g. `~/varnish/`.

---

## Phase 1 — Create the channel  ·  ~30 min  ·  laptop

- [ ] Sign in to youtube.com with the new account.
- [ ] Create a **Brand Account** channel — *not* the personal channel tied to
      your name. Profile picture → **Create a channel** → give it a name.
      **Why this matters:** a Brand Account can be transferred to another
      owner and can have managers added. A personal channel can do neither.
- [ ] Set the channel name to **Varnish**.
- [ ] Claim the handle. Try in order, take the first free one:
  - [ ] `@varnishfilms`
  - [ ] `@varnishdoc`
  - [ ] `@watchvarnish`
- [ ] **Verify the account.** YouTube Studio → **Settings → Channel → Feature
      eligibility** → intermediate features → verify by phone.
      **Do not skip this.** Custom thumbnails are locked until you do, and
      every thumbnail decision in this project assumes you have them.
- [ ] Confirm under Feature eligibility that **custom thumbnails** now shows
      as enabled.

---

## Phase 2 — Brand it  ·  ~20 min  ·  laptop

Files are in `clipkit/brand/varnish/`.

- [ ] YouTube Studio → **Customization → Profile**.
- [ ] Upload **`avatar_1024.png`** as the picture. Click **CHANGE**, select
      the file, adjust the crop so the V stays centred, **DONE**.
- [ ] Upload **`banner_2560x1440.png`** as the banner. Check the preview for
      TV / desktop / mobile — the wordmark should be fully visible in all
      three.
- [ ] **Do not upload** `banner_guides_proof.png` or
      `banner_mobile_proof.png`. They are proofs. YouTube's spec forbids
      borders and frames on the real file.
- [ ] Paste the description:

```
The shine is the product.

Diamonds, gold, luxury and fakes — what they cost to make,
what you pay, and who profits from the gap.

New film every week. Every figure sourced.
```

- [ ] Leave **links** empty for now. A link to nothing costs credibility.
- [ ] Add a **contact email** — a separate one from your login, for business
      enquiries.
- [ ] Click **PUBLISH**. Nothing applies until you do.
- [ ] Settings → Channel → Branding → upload **`watermark_300.png`** as the
      video watermark. Set it to show for the **entire video**.

---

## Phase 3 — Settings  ·  ~15 min  ·  laptop

- [ ] Settings → **Channel → Basic info** → set **Country of residence**.
- [ ] Keywords: add a handful of accurate ones — `diamonds`, `luxury`,
      `documentary`, `business`. **Do not keyword-stuff.** Repetitive
      metadata is itself listed as a spam signal.
- [ ] Settings → **Channel → Advanced settings** → audience →
      **"No, set this channel as not made for kids."**
- [ ] Settings → **Upload defaults** → set default category, language, and a
      description template holding your standard sources block.
- [ ] Settings → **Community → Defaults** → comments: **Hold potentially
      inappropriate comments for review.**
- [ ] Settings → **Permissions** → confirm only you have access.
- [ ] Leave the channel **Earn** tab alone. You are not eligible yet; there
      is nothing to do there until 1,000 subscribers.

---

## Phase 4 — Tools  ·  ~45 min  ·  laptop

- [ ] Connect the channel to **vidIQ** (`app.vidiq.com`). This unlocks
      retention, CTR and traffic sources — the numbers that actually teach
      you anything.
- [ ] Clone the repo and install:

```bash
cd ~/varnish
git clone <this repo> . && cd clipkit
bash setup.sh
source .venv/bin/activate
python -m pytest tests/ -q          # expect 6 passed
```

- [ ] Confirm ffmpeg has **libass** — captions silently fail without it and
      raise no error:

```bash
ffmpeg -version | grep enable-libass
```

- [ ] Install the voice:

```bash
pip install piper-tts
python -m piper.download_voices en_US-lessac-medium
```

- [ ] **Generate a 60-second sample and listen to it on headphones.**

```bash
echo "The first diamond you ever bought was priced by a company that also decided how many diamonds the world would see that year. This is how that worked, and why it stopped." | piper -m en_US-lessac-medium.onnx -f test.wav
```

- [ ] **Decide now, not later:** is this voice good enough to carry 12
      minutes? If not, budget **£22/month for ElevenLabs Creator** (121k
      credits ≈ 7 videos at 17k characters each). I cannot judge this — I
      can't hear it. You have to.
- [ ] Run the other two test suites so you know the tools work:

```bash
cd ../studio  && python -m pytest tests/ -q   # 12 passed
cd ../ytscout && python -m pytest tests/ -q   # 15 passed
```

---

## Phase 5 — Video #1 research  ·  2–3 hours  ·  laptop

**Subject: the lab-grown diamond collapse.**
Working title: *The Diamond Crash Nobody in the Trade Will Talk About*

- [ ] Create the folder:

```bash
mkdir -p ~/varnish/videos/01-diamond-crash/{images,audio,out}
cd ~/varnish/videos/01-diamond-crash
touch sources.md script.md images/LICENCES.md
```

- [ ] Pull **rough and polished price indices** — find published series, note
      the publisher and date of each figure.
- [ ] Pull **listed miners' annual reports** for revenue and volume.
- [ ] Pull **Indian gem & jewellery export data** for Surat volumes and
      employment.
- [ ] Pull **two or three contemporaneous trade-press reports**, by outlet
      name and date.
- [ ] Record every one in `sources.md` as: claim → URL → author → publication
      date → date you retrieved it.
- [ ] **The part only you have:** write down one or two *specific, checkable*
      things from your family's side of the trade — what changed in orders,
      pricing or staffing, and when. Not opinion. Not an unsourceable quote.
      One concrete observation is what makes this video unrepeatable.
- [ ] Count your sources. **Fewer than six independent ones means stop and
      keep reading.**

---

## Phase 6 — Script  ·  ~90 min  ·  laptop

- [ ] Target **1,600–1,900 words** for 10–12 minutes. (The diamond-lane
      winners run 8–12 min, not the 23-min business-channel median.)
- [ ] Write to this structure:

| Section | Share | Job |
|---|---|---|
| Cold open | 0:00–0:25 | The single hardest number. No intro, no logo. |
| The promise | 0:25–0:50 | What the viewer will understand by the end |
| Act 1 | ~25% | How the price was held up for a century |
| Act 2 | ~45% | What lab-grown actually did — cost, volume, timeline |
| Act 3 | ~25% | Who absorbed the loss |
| Close | 60s | What a diamond is priced on now |

- [ ] Use AI to **synthesise your sources, outline, and draft**. Never to
      source facts — it will produce plausible citations that do not exist,
      and one fabricated figure in a fraud documentary ends the channel.
- [ ] **Fact-check every claim against `sources.md`, line by line.** Delete
      anything you cannot source.
- [ ] Read it aloud once. Cut every sentence you stumble on.
- [ ] **Scrub for forward-looking statements.** No "will", no "is undervalued",
      no "you should". Past and present tense only.
- [ ] Write the script for a synthetic voice: short sentences, commas where
      you want a breath, numbers spelled out ("thirty billion dollars").

---

## Phase 7 — Produce  ·  ~1 hour  ·  laptop

- [ ] Generate narration (~40 seconds of machine time):

```bash
piper -m en_US-lessac-medium.onnx -f audio/vo.wav < script.txt
```

- [ ] Listen to the whole thing. Fix any mangled word in the script and
      regenerate — it's cheap.
- [ ] Source **12–20 images**. Safe, in order: public-domain archives; court
      and regulatory documents; charts you make yourself; properly licensed
      stock.
- [ ] **For living people, use the public record** — filings, court
      documents, price charts — not press photographs. Agency photos are
      owned and you cannot assume fair dealing.
- [ ] Record a licence line for **every** image in `images/LICENCES.md` as you
      go. Reconstructing this later is impossible, and a claim will come.
- [ ] Render (~3 min of machine time for a 12-minute video).
- [ ] Watch the whole render **on your phone**, sound off, then sound on.
- [ ] If the script has `[gfx:]` graphics, check and re-render. Add
      `[gfx: stat|ledger|bars|quote|doc | ...]` beats where a figure needs to
      land (worked example: `scripts/01-de-beers/script.gfx.film.md`). For a `doc`, run `film.py pick-rect` on the
      page image and paste the line it prints. A `ledger` refuses rows that do
      not sum to its total. Watch for: nothing moves while a number is read, and
      red only on the payoff. (Last in the phase so existing ticks keep their
      place.)

```bash
python studio/film.py check <script>.film.md
python studio/film.py pick-rect <page>.jpg --label "SLIDE 39"
python studio/film.py build <script>.film.md --voice ~/varnish/voices/en_US-lessac-medium.onnx
```

---

## Phase 8 — Package  ·  ~45 min  ·  laptop

- [ ] Build three thumbnail variants:

```bash
cd ~/varnish/studio
python thumb.py ab "The Diamond Crash" "Worth 10% Of 2022" "Nobody Will Say It" \
  --brand varnish --bg ../videos/01-diamond-crash/images/hero.jpg
```

- [ ] Open `compare.png` and **choose on the leftmost 168px tile only.** That
      is how wide a suggested video is on a phone. If you can't read it
      there, it has failed, however good it looks large.
- [ ] Check the tool reported **contrast ≥ 4.5:1** and no warnings.
- [ ] Write 3–5 title candidates using the measured formula: **"The" +
      an absolute or superlative claim + a specific noun**, optionally split
      by a colon. Under ~60 characters.
- [ ] Score them in vidIQ (`vidiq_score_title`, 5 credits each) and pick.
- [ ] Sanity check: **can the video deliver the title's promise in the first
      minute?** If not, change the title — over-promising is the
      "malicious clickbait" line in the Spam Policy.

---

## Phase 9 — Upload  ·  ~30 min  ·  laptop

- [ ] **Title** — the one you chose.
- [ ] **Description** — first two lines carry the hook (that's all that
      shows). Then your **full source list**. This is what separates you
      from a content farm, and reviewers read descriptions.
- [ ] **Thumbnail** — upload the custom one.
- [ ] **Playlist** — create the series playlist first, then add it.
- [ ] **Audience** — "No, it's not made for kids."
- [ ] **Age restriction** — none unless genuinely warranted.
- [ ] **Altered content / AI disclosure** — **tick it.** You are using
      synthetic narration. Disclosing does not reduce monetization
      eligibility; not disclosing is itself a problem.
- [ ] **Paid promotion** — only if there genuinely is one.
- [ ] **Tags** — a handful of accurate ones. Not a keyword dump.
- [ ] **Category** — Education, or News & Politics if it fits better.
- [ ] **Language** — set it. **Upload a caption file** — you already have the
      transcript.
- [ ] **Chapters** — timestamps in the description.
- [ ] **End screen** — one element: subscribe. Nothing else on video one.
- [ ] **Schedule** rather than publish instantly. Upload when you're calm,
      not at 1am.

---

## Phase 10 — After publish  ·  ongoing

- [ ] **Do not** spam the link anywhere. Off-platform traffic with no watch
      time is worse than no traffic.
- [ ] At **48 hours**, open Analytics and read in this order:
  - [ ] **Retention graph** — where exactly did they leave? That timestamp is
        your note for the next script.
  - [ ] **Average view duration in minutes** — this is what the 8,000-hour
        target is made of. Percentage is vanity; minutes are the business.
  - [ ] **Impressions CTR** — low CTR with good retention means the thumbnail
        failed. High CTR with poor retention means the title over-promised.
  - [ ] **Traffic source** — browse and suggested mean the algorithm is
        testing you. External only means it isn't.
- [ ] Change **one** thing on the next video. Changing three teaches you
      nothing.
- [ ] Repeat from Phase 5.

---

## Never

- [ ] Buy views, subscribers or engagement
- [ ] Re-upload anyone else's footage or finished video
- [ ] Make a forward-looking financial claim in a synthetic voice
- [ ] Publish an image with no licence line
- [ ] Cover cartels, conflict diamonds or extremism — capped at limited ads
- [ ] Publish a figure you cannot point to a source for

---

## Milestones

| Target | Threshold |
|---|---|
| Fan funding, Shopping | 500 subs + 3,000 watch hours (or 3M Shorts views) |
| **Full YPP (ads)** | **1,000 subs + 8,000 watch hours** from 1 Feb 2027 |

At 12 minutes and 35% retention, 8,000 hours is roughly **114,000 total
views** — about 1,900 views each across 60 videos. That is the number.

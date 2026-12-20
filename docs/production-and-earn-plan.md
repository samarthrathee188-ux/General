# The visual stack, and the Earn pivot

**Written 20 December 2026.** Every speed figure below was measured on this
container — four cores, no GPU, which is the same shape of machine as the
laptop. Every price was read on the vendor's own page on that date.

---

## Part 1 — "A tool for real 3D", answered by measurement

Five approaches, all benchmarked here rather than guessed at. The column that
decides everything is seconds of compute per second of finished 1080p video.

| Approach | s per second of video | Per frame | Cost |
|---|---|---|---|
| Blender Cycles, 1080p, 48 samples | **658** | 21.9 s | free |
| Blender EEVEE on software OpenGL | **1,167** | 38.9 s | free |
| Blender Cycles, 720p, 16 samples | **110** | 3.65 s | free |
| WebGL / three.js through headless Chrome | **6.6** | 0.22 s | free |
| Pillow cards (what the films use now) | 0.31–0.38 | 11 ms | free |
| **Depth parallax from one still** | **0.33–0.61** | **20 ms** | free |
| Generative video (MiniMax H3, 8 s, 768p) | n/a | n/a | 48 credits |

Method: Blender was installed as `bpy` 5.3.1 from PyPI — it is a pip module,
no GUI, fully scriptable, and it installs on the laptop the same way. The test
scene was a lit, faceted solid on a ground plane with a key and a rim light,
rendered at the settings shown.

### What this rules out

**Blender is not viable for a film on this hardware.** At 1080p a ten-second
shot costs **110 minutes** of CPU. Dropped to 720p and 16 samples it is still
18 minutes for ten seconds, and the frame is noticeably noisier. There is no
GPU on either machine, so the usual answer — render on the card — is not
available. Blender stays worth having for a *single* overnight hero shot that
nothing else can produce, and for nothing else.

**EEVEE, the fast rasteriser, is slower than the ray tracer here** — 38.9 s a
frame against 21.9 — because with no GPU it falls back to software OpenGL.
That is counter-intuitive and worth recording so nobody tries it again.

### What this makes the answer

**Depth parallax.** A depth map from one picture, then an inverse warp that
slides near pixels further than far ones while the camera pushes in. It
produces a genuine camera move through a scene with real separation between
foreground and background — and it runs **a thousand times faster than
Blender** and **ten times faster than WebGL**.

Built, tested and committed as `studio/parallax.py`:

```bash
python studio/parallax.py shot photo.jpg shot.mp4 --seconds 6 --path arc
```

Output is 1920×1080, 30 fps, h264, yuv420p — the format contract — so a shot
drops into any script as `[clip: shot.mp4]` with no change to the assembler.
Four camera paths: `dolly`, `crane`, `arc`, `push`. Easing is smoothstep, so
no move starts at full speed, as the craft rules require.

**The limit, stated honestly.** Parallax cannot invent what was behind the
foreground. Past about five per cent displacement the holes behind near edges
start to show, so the tool refuses a strength above 0.25 and the sensible
working range is 0.03–0.05. It is a camera move through a photograph, not a
rebuilt 3D scene. For the shots a documentary actually needs — a slow move
into a landscape, a drift across a document, a push onto a face — that is
exactly enough.

---

## Part 2 — The visual stack, by tier

Each tier is only used when the tier below cannot do the shot.

### Tier 0 — free, unlimited, instant

- Typographic cards: `stat`, `ledger`, `bars`, `quote`, `doc`, `statement`,
  `timeline`, `delta`
- Public-domain archive: the Library of Congress alone has 179 more
  O'Sullivan prints in the same lot, all under "No known restrictions"
- **Parallax moves on any of the above**

### Tier 1 — free, slow

WebGL and three.js through the director skill, at 6.6 s per second of video.
A 15-second hero shot is about 100 seconds of compute. Use for things that
must be genuinely dimensional: an object assembling, a diagram rotating.

### Tier 2 — $30 a month, and this is the lever

Higgsfield's **Plus** plan, read from `higgsfield.ai/pricing.md` on
20 December 2026: $30/month billed annually ($360/year), list $59/month.

What matters is not its 1,200 video credits. It is this, verbatim from the
plan's own feature list:

- **Nano Banana — Unlimited**, 365 days on web while the subscription is active
- **Seedream 4.5 — Unlimited**
- **Seedream 5.0 Lite — Unlimited**
- **Flux.2 Pro (2K) — Unlimited**
- **Kling Image 4.0 (2K) — Unlimited**
- Soul 2.0 & Cinema — 3,000 free generations

**Every "unlimited" offer on every Higgsfield plan is an image model. None is
video.** That is the whole insight. Generative *video* is metered and
expensive everywhere. Generative *images* at 2K are flat-rate unlimited for
$30 a month.

And an unlimited supply of 2K images, fed into a parallax renderer that costs
0.33 s per second of video, is **an unlimited supply of moving shots for a
flat $30 a month.** Not per second, not per clip. Flat.

Starter at $19/month gives a thinner version — Seedream 5.0 Lite and Flux.2
Pro at 1K unlimited, 300 Soul generations, 270 credits — and **two free Kling
4.5 video drafts at 480p, up to 45 seconds each**, which is free generative
video for testing a shot before paying for it.

### Tier 3 — metered, last resort

True generative video, for the handful of shots nothing above can make: a
person moving, fluid, fire, a crowd. Priced per clip. Through the vidIQ
connector an 8-second MiniMax H3 clip is 48 credits against a 150-credit
monthly allowance — about three clips a month, or 24 seconds.

**Rule: never spend Tier 3 on a shot Tier 0 or 2 can make.**

---

## Part 3 — The Earn pivot

The decision has been made to pursue Higgsfield Earn and the affiliate
program. What follows is the plan to do it properly, plus the one thing that
must be checked first.

### Check this before anything else, because it costs nothing

Higgsfield's help centre states: *"Availability is regional. Access to the
program and to individual campaigns depends on your country."* The country
list is **not published**, and *"Payout rates are confidential."*

So: create an account at `creators.higgsfield.ai`, connect an Instagram
account, open the campaign dashboard. **If campaigns appear, the plan below
runs. If none appear, this country is not served and nothing else here
matters.** That is a fifteen-minute, zero-cost test and it should happen
before any subscription.

### On the demand surge

Higgsfield's own claims are a $1.3B valuation and 25 million users; its
payout claim appears as both "$500,000" and "$1 million to over 10,000
creators" depending on which secondary source is reporting it. **Those are
company figures, they disagree with each other, and I found no independent
study of what Earn creators actually make.** On the higher of the two
figures, $1M across 10,000 creators averages $100 each.

The demand for the *tool* is real and large. Whether that converts into
creator income at scale is not established. Both things can be true, and the
plan is built so the downside is a wasted evening rather than a wasted budget.

### The two-surface rule

| Surface | What it is | What goes on it |
|---|---|---|
| **@watchvarnish** | the documentary channel | films only. No campaign content, ever |
| New Instagram + a second YouTube | the AI-video surface | campaign work, build-in-public, affiliate links |

Varnish exists to strip the shine off things that look valuable. Running paid
promotion there is the thing it exposes. Keep them apart and both can work.

### What goes on the new surface

Three content lines, which share production and reinforce each other.

**1. Campaign work (the paid line).** Each Higgsfield campaign supplies a
brief, creative assets, required hashtags and mentions, and a minimum length.
Produce to the brief in 9:16. Published caps are $1,000 on a video's first day
and $2,500 lifetime per video, with multiple videos allowed per campaign —
those are ceilings, not expectations.

**2. Build-in-public (the affiliate line).** How these films are actually
made: the benchmark that killed Blender, parallax from a single photograph,
depth maps, the renderer. This audience buys AI tools, which is what makes the
affiliate program worth anything. Varnish's audience does not.

**3. The crossover (the line that compounds).** Short vertical cuts of the
documentary work — a single figure, a single quote, a single 1872 column —
which build the second surface *and* drive to Varnish.

### The affiliate arithmetic, so nobody is surprised

From the terms dated 11 November 2026: 10% below $2,500 lifetime referral
revenue, rising to 25% above $100,000. **Net-60. Minimum payout US$50. Bank
transfer only — no PayPal, Wise or cryptocurrency.** An annual plan pays in
twelve monthly portions, not up front.

A $19/month referral pays **$1.90 a month**. Clearing the $50 minimum once
takes roughly 27 referral-months. This is a slow compounding line, not a fast
one, and it only works at volume.

### Long-form from clips, which the pipeline already does

`film.py` accepts `[clip: file.mp4]`. Any shot — parallax, WebGL, generative,
or a campaign cut — drops into a script as a beat, gets trimmed to its
narration, and joins the film by stream copy. Nothing new is needed to stitch
vertical campaign work into a horizontal YouTube film beyond reframing, and
the same script format carries both.

---

## Part 4 — Cost, and the gates

| Month | Spend | On what |
|---|---|---|
| Now | **$0** | Parallax, Pillow, WebGL, the LoC archive. Everything in Part 1 Tier 0 and 1 is already built and free |
| After the dashboard test passes | **$19** | Higgsfield Starter: unlimited Flux.2 Pro at 1K, 2 free Kling video drafts, 270 credits |
| After the first campaign pays | **$30** | Upgrade to Plus annual: unlimited 2K images across five models, 1,200 credits |
| Never until revenue | $129+ | Ultra. There is no shot a documentary needs that justifies it |

**Gate 1.** Do not subscribe to anything until the Earn dashboard shows
campaigns for this country.

**Gate 2.** Do not upgrade from Starter to Plus until a campaign has actually
paid out.

**Gate 3.** Do not spend Tier 3 video credits on a shot Tier 0 or Tier 2 can
make. Check the tier table before every generated clip.

Free, today, with nothing bought: unlimited typographic cards, the whole
Library of Congress, unlimited parallax moves on any image, WebGL 3D for hero
shots, Piper narration, and an assembler that builds a 21-minute film in under
eight minutes.

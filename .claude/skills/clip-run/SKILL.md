---
name: clip-run
description: Use when working on the paid-clipping operation - choosing or vetting a clipping campaign, cutting clips from campaign footage with clipkit, checking a clip or caption against campaign and platform rules, reviewing account analytics, or deciding what to post. Triggers on "clip", "clipping campaign", "cut clips", "which campaign", "Operator Tape", "clipkit", "submit clips".
---

# Running the clipping operation

## First, always

Campaign rates, budgets and audience gates **change daily**. Never answer
from memory or from this file's examples. Read the live board first:

- `mcp__ClippingAlpha__top_alpha_now` — best live campaigns now
- `mcp__ClippingAlpha__search_campaigns` — filter by type/niche/platform
- `mcp__ClippingAlpha__get_brief` — the operative rules for one campaign

State the read timestamp whenever you quote a number.

## The operating constraints

These are settled. Do not re-litigate them each session.

- **Niche:** business/money podcast moments. Chosen because podcast had 117
  live clipping campaigns and 29 above the quality floor on 7 Dec 2026 —
  roughly double the next niche on quality-adjusted supply.
- **Account:** Operator Tape / @operatortape. Instagram primary, TikTok if
  available, YouTube Shorts as a third surface for campaign views only.
- **No voiceover.** The user has ruled out recording their own voice. Do not
  propose workflows that need it.
- **Laptop is mid-spec, no GPU.** Reject any tool that needs CUDA. Everything
  must run on CPU.
- **Low time budget.** The user is studying. Target ~90 min of laptop work a
  week plus ~10 min a day on the phone. If a proposal exceeds that, say so.

Full reasoning: `docs/clipping-workflow.md`.

## Vetting a campaign — all five, every time

1. **Budget left** — under ~$1,000 means it will drain before a clip matures.
2. **Drain forecast** (`drainP50`) — that is the working window.
3. **Audience gate** — many campaigns require 30–50% US or US/UK/CA/AU
   viewers. This is the binding constraint on earnings, not edit quality.
   If the user's audience cannot clear it, say so plainly and skip it.
4. **Open join** vs application.
5. **Net rate** (`netPer1kUsd`), never the headline `ratePer1kUsd`.

Flag `ageRestricted` / `18+` campaigns (gambling, crypto, prediction markets)
as reach-limiting and a possible legal issue, even when the rate is highest
on the board.

## Cutting clips

```bash
cd clipkit && source .venv/bin/activate
python clip.py scan  src/episode.mp4 --model base --top 20
python clip.py cut   src/episode.mp4 --moment 7 --reframe crop --focus 0.45
python clip.py batch src/episode.mp4 --top 5
```

- `--model base` for clear speech (21× realtime), `small` for accents or
  noise (9× realtime).
- Vary `--reframe`, `--focus` and caption size between clips. Identical
  treatment across every post is monotonous and, on YouTube, matches the
  "templated" pattern its policies describe.
- Transcripts cache to `<name>.words.json`. Re-cutting a source is free.

**The moment shortlist ranks on speech heuristics only** — hook phrases,
pacing, sentence endings. It does not know what is surprising or funny.
Always present the candidate *text* and let the user choose. Never pick for
them and never claim a clip will perform.

## Rules that are not negotiable

- Footage comes **only from the campaign you are cutting for**, used only for
  that campaign, only on that brief's terms. Stop when the campaign ends.
- Never suggest buying views or engagement, bots, VPN or location spoofing to
  beat an audience gate, or re-uploading another person's finished clip.
- Commercial relationships get the platform's paid-promotion label.
- The brief overrides this file and overrides your defaults. Read it.

## Known breakages

- **`av>=16` breaks transcription.** faster-whisper 1.2.1 calls
  `av.open(metadata_errors=...)`, removed in PyAV 16. `requirements.txt`
  pins `av<16`. Symptom: `TypeError: open() got an unexpected keyword
  argument 'metadata_errors'`.
- **ffmpeg without libass renders no captions and raises no error.** Check
  with `ffmpeg -version | grep enable-libass` before debugging anything else.
- Single-frame screenshots land in gaps between caption cards. To check
  captions visually, tile several frames:
  `ffmpeg -i clip.mp4 -vf "select='not(mod(n,37))',scale=270:480,tile=3x2" -frames:v 1 -fps_mode vfr tiled.png`

## Reporting

Give view counts with every earnings figure — a rate without views is
meaningless. Separate verified figures (live board, measured benchmarks) from
projections, and label projections as such.

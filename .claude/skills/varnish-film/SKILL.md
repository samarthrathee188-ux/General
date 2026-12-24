---
name: varnish-film
description: Use when working on a Varnish video - researching or sourcing a subject, writing or checking a .film.md script, choosing a title or thumbnail, rendering with studio/film.py, or preparing an upload. Triggers on "video one", "script", "sources.md", "film.md", "narration", "thumbnail", "render", "upload", "varnish".
---

# Making a Varnish film

Read `CLAUDE.md` first. It holds the lane, the five hard rules and the
measured figures. This file is the procedure, not the reasoning.

## Order of work

Research → sources → script → `check` → images → `build` → thumbnail →
title → upload. Never skip `check`; it is cheaper than a failed render.

## The 3D pipeline (use this one for films)

`studio/film.py` below makes the older stills-and-cards format. Films are now
made in three.js, scene by scene. SALTED is the worked example:

1. `scripts/<slug>/film/<name>.film.txt`: the script, one line per shot, with
   its source ids in braces.
2. `voice.py`: Kokoro `am_fenrir`, the settled narrator. Writes `timing.json`,
   the voice track and the SRT. Everything else reads `timing.json`.
3. `studio/scene3d/film/`: the sets. `render.js --stills` for one frame a shot,
   then a 640 px, 6 fps preview for motion, then `render_all.sh` (resumable).
4. `score.py` then `master.sh`: music and effects, all synthesised, tied to
   beats, mastered to -14 LUFS.

Look at a still of every shot and scan the preview for jumps **before** the
full render. It costs about 2.5 hours; the checks cost ten minutes.

## 0. Choose the idea

Run it through the six-part gate in `docs/growth-playbook.md`. Demand comes
first; the owner's own background is not a criterion. Write
`scripts/<slug>/brief.md` and a first `sources.md`, get the owner's yes, then
run the `prompt-director` agent. Its `production-prompt.md` governs the script
and the build.

## 1. Research and sources

Build `~/varnish/videos/<slug>/sources.md` before any script line exists.
Every figure that will be spoken gets a line here first: the number, the
document it came from, and a link or citation.

**Never supply a figure or a citation yourself.** Synthesise the owner's
research, outline it, draft prose around their numbers. If a number is
missing, say the script has a hole — do not fill it. One invented figure in
a fraud documentary ends the channel.

## 2. Script

Start from `studio/templates/video.film.md`. Four directives only:
`[img: path]`, `[card: A | B | C]`, `[title: TEXT | SUB]`, `## Heading`.

- **160 words a minute overall** (196 while speaking): 20 min is about 3,200 words.
- Length: the 36 measured hits have a median of **19.5 minutes**; fern 27.0.
- **Rhythm like fern's:** 13-24% of sentences at six words or fewer, 23-46% at
  fifteen or more. Join sentences; keep short ones for the punch.
- **Past and present tense only.** No buy/sell/hold, no forecast, no "will".
- Cards: at most three lines, last line is the payoff.
- Name the person or the crime in the title and the first 30 seconds.
  Measured: breakouts are about people; underperformers about processes.

## 3. Images

Every image gets a line in `images/LICENCES.md` **as it is added** — source,
licence, and the URL. Reconstructing this later is impossible.

Prefer the public record: court filings, SEC complaint headers, charts built
from published data. Agency press photographs are the usual claim.

## 4. Build

```bash
python studio/film.py check <script>.film.md
python studio/film.py build <script>.film.md \
  --voice <voice>.onnx \
  --out   ~/varnish/videos/<slug>/out/film.mp4
```

`check` refuses to build on a missing image, a four-line card, or an ffmpeg
without libass. Narration and beats are cached; pass `--fresh` to rebuild
from nothing. Expect roughly 4 minutes for a 11-minute film, 40 s for a
rebuild after an edit.

Outputs: the MP4, an SRT taken from the script's own words, chapter
timestamps and a description skeleton.

## 5. Package

```bash
python studio/thumb.py ab "Variant A" "Variant B" --brand varnish --bg hero.jpg
```

**Judge on the 168px tile only** — that is a phone's suggested-video width.
Contrast must be at least 4.5:1.

Titles: `The` + an absolute or superlative claim + a specific noun, under
about 60 characters. Then ask whether the first minute of the film actually
delivers it. If not, change the title, not the viewer's expectation.

## 6. Upload

Set **AI use** to Yes (it was called "altered or synthetic content"). Upload the caption file rather than
letting YouTube transcribe. Put the full source list in the description.
Not made for kids. Schedule rather than publish at random hours.

## What not to do

- Source a fact, invent a citation, or estimate a figure into a script.
- Make a forward-looking financial claim in the synthetic voice.
- Publish an image with no licence line.
- Cover cartels, conflict diamonds, extremism or violence — capped at
  limited ads regardless of views.
- Transcribe our own narration for captions. The script holds the exact
  words; transcription can only lose them.
- Buy views or engagement, or push the link anywhere it earns no watch time.

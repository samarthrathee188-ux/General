# Varnish

A faceless long-form YouTube documentary channel, and the toolkit that builds it.
This file is the handover. Read the linked docs before acting on anything here.

## First, every session

1. Read **`STATUS.md`**: what we are doing right now.
2. If a tool, voice or skill is missing, read **`docs/toolbox.md`** and run its installer. Everything needed is in this repository or fetched by it.
3. **Save as you go (the owner's standing rule, 25 December 2026).** When something important exists, a tool, a skill, a decision, a source or a
   lesson, write it into this repository, update `STATUS.md` and push at once, so that any session on any device can carry on. The repository is public:
   no personal details, keys or private figures.

## Where things stand

- Channel is **live**: **@watchvarnish**, named Varnish. Branding uploaded,
  settings done, tools installed, narration voice approved.
- **First upload: SALTED** (`scripts/02-diamond-hoax/`), an 18-minute animated
  film on the 1872 diamond hoax, **live since 24 December 2026** as "The Fake
  Diamond Mine That Fooled Tiffany" (`SCG-EwoxuCE`). The De Beers film (`01`) was
  built and rejected by the owner.
- **Film two: `scripts/04-mariana-trench/`**, the 1960 dive to the deepest place on
  Earth. **Live** (`Pd-xqSzNDd8`, second cut, 12:06; confirmed 27 December 2026). It beat Alcatraz 90 to 61 on an English-only test (`docs/growth-playbook.md`).
  Lines marked LEAD in its `sources.md` must be confirmed before they are spoken.
  `scripts/03-mona-lisa/` is parked; its production prompt shows the agent's output.
- Nothing is monetised yet. YPP needs 1,000 subscribers and 8,000 watch hours
  (from 1 Feb 2027, up from 4,000).

## The lane

**Changed by the owner on 24 December 2026: views and monetisation first.** Topics
are true stories with mass appeal, anchored on something the whole world knows. A
personal link to the topic is not a criterion.

> **A place or an event everybody knows, and the viewer is taken there: how it came to be, what it fought, what went wrong, what nobody told you.**

**The owner, 2 January 2027: the place or the event is the main character, not one man in it.** People come through it, a scene each. One question pulls through the whole subject, so it never
becomes facts in a row. 18 to 25 minutes when the chapters hold. Why, and how: `docs/studies/place-films.md`; rules 9 and 23 of `docs/rulebook.md`. It replaces "one ordinary person quietly beats something enormous".

**Widened by the owner on 2 January 2027:** explainers, how things work and true "what if" are in, beside stories. Titles begin with how, what if, when, where or why.
Look first at what won in the last month (`ytscout/month.py`), learn its form, make our own. What the numbers say about this, and why invented stories wait for a second channel:
`docs/studies/question-explainers.md`. An explainer still needs something that is wanted, tried and nearly lost (lesson 1).

Every idea must pass the six-part gate in **`docs/growth-playbook.md`**, which holds
the evidence, the title form, the slate and the lessons of film one. The topics
roam; the look, the voice and the way we handle evidence stay the same. The older
seven-sub-niche plan is in `docs/varnish-launch.md` and `docs/varnish-brand.md`; the
brand assets there still stand.

**vidIQ** (2,000 credits a month) is part of the loop: `.claude/skills/varnish-vidiq/`. It finds what is blowing up; its scores cannot tell a hit from a flop (tested, `docs/studies/vidiq.md`).

**Order of work:** `/varnish-film` (or, on a laptop, `claude --agent showrunner`) runs the whole loop, agents in `.claude/agents/`:
topic, owner's pick, facts, five leads, plan, script, fact-check, three blind viewers, judge, production prompt and work orders, picture design, sound,
a cold reading of the stills with the sound off, the build, a cold screening, owner watches, title and thumbnail, upload sheet, owner uploads, then what viewers taught us. **`python studio/storygate.py <slug>` says what is done,
what is missing and who is next; a step it stops is not finished.** Every agent reads `python studio/lessons.py for <step>` first. **Whatever the owner praises, rejects or
corrects is a lesson at once** (`lessons.py add --proof owner`). `research/story-ledger.json` lists every subject, shape and
ending already used.

## Rules that are not style preferences

1. **Never source a fact.** Use AI to synthesise the owner's research, outline
   and draft. Never to supply figures or citations — it invents plausible ones
   that do not exist, and one fabricated number in a fraud documentary ends the
   channel. Every figure traces to a line in that video's `sources.md`.
2. **Past and present tense only.** Never what anyone should buy, sell or hold.
   A forward-looking financial claim in a synthetic voice puts the channel
   inside YouTube's "AI personas on sensitive topics" rule.
3. **Every image gets a licence line** in that video's `images/LICENCES.md`, as
   it is added. Reconstructing this later is impossible and a claim will come.
4. **No cartels, conflict diamonds, extremism or violence.** YouTube caps
   documentary coverage of criminal organisations at limited ads regardless of
   views. Commerce, pricing, grading and deception only.
5. **Disclose the synthetic narration** on every upload.

## Layout

```
docs/     growth-playbook.md    start here: what gets views now, the idea gate, the slate
          rulebook.md           22 rules from marketing and psychology, each with its evidence
          craft-library.md      motion, light, texture, faces, attention; feeds prompt-director
          visual-rulebook.md    how to design every object on screen; the method of the visual-director agent
          packaging-rulebook.md title and thumbnail as one thing, each rule with its evidence; the method of package-architect
          varnish-launch.md     the first lane, title formula, first twelve videos
          varnish-brand.md      palette, asset specs, seven sub-niches
          varnish-checklist.md  the 84-step build checklist
          first-video-a-to-z.md research method and the measured patterns
studio/   scene3d/film/         the 3D film pipeline: sets, renderer, score (films are made here)
          film.py               the older stills-and-cards assembler
          parallax.py           a moving camera shot from one still
          transcripts.py        competitor transcripts (run on the laptop)
          thumb.py              thumbnails, --brand varnish
          templates/video.film.md  the script format
ytscout/  scout.py              channel and niche analysis, no API key needed
clipkit/  clip.py               short vertical clips; brand/ holds the logo tools
research/ measured channel data behind every claim in the docs; lessons.json, what our own films taught us
docs/studies/ channels taken apart for their principles; docs/examples/loop-test/ how the agents were tested
```

Working files live outside the repo, in `~/varnish/` (Windows:
`C:\Users\<user>\varnish`): `videos/`, `assets/`, `voices/`.

## Commands

```bash
# 3D films. DATA holds timing.json, the voice track and the archive images
python studio/scene3d/film/voice.py scripts/<slug>/film/<name>.film.txt <kokoro.onnx> <voices.bin> $DATA --jobs 3   # --first N: only the first N chapters
python studio/tableread.py scripts/<slug>/script.md <kokoro.onnx> <voices.bin> <out>   # hear a whole script before drawing anything
python studio/voicecheck.py $DATA       # a speech recogniser hears every line and lists the ones that came out wrong
node studio/scene3d/film/render.js $DATA <dir> --stills 12.5,40 --threeDir <three>
node studio/scene3d/film/render.js $DATA probe.json --probe --rw 320 --w 320 --threeDir <three>  # one-frame snaps, no drawing
python studio/scene3d/film/snaps.py $DATA/timing.json probe.json  # run both before the full render
bash studio/scene3d/film/render_all.sh $DATA <out dir> <three>     # resumable
bash studio/scene3d/film/splice.sh <pieces> <patches> <out> NN <frame> <patch>...   # put a redrawn shot back into a piece
python scripts/<slug>/film/score.py $DATA/timing.json $DATA/vo.wav mix.wav   # built on studio/scene3d/film/synth.py; SALTED's is studio/scene3d/film/score.py
bash studio/scene3d/film/master.sh mix.wav master.wav
bash studio/scene3d/film/assemble.sh <out dir> master.wav <film name>  # upload copy and phone copy

# older format: validate a script before rendering anything
python studio/film.py check <script>.film.md

# build: narration, visuals, concat, mux, SRT, chapters, description
python studio/film.py build <script>.film.md \
  --voice ~/varnish/voices/en_US-lessac-medium.onnx \
  --out   ~/varnish/videos/<slug>/out/film.mp4

# thumbnails - pick on the 168px tile, nothing else
python studio/thumb.py ab "Variant A" "Variant B" --brand varnish --bg hero.jpg

# which true stories are beating their own channels now? (about a minute, no key)
python ytscout/outliers.py --channels 90 --out wins.json

# which how / what if / why explainers won in the last month, and does the channel repeat it? (73 seconds)
python ytscout/month.py --out month.json     # --titles @Channel: do question titles beat plain ones there?

# is an idea in demand, crowded, winnable? one "slug|search words|must-have word" per line
python ytscout/topics.py ideas.txt --english --score --out out.json

# the whole loop: is every step good enough, and who works next?
python studio/storygate.py <slug>        # --topic for the topic sheet, --step after once it is live, --lines numbers the spoken lines, --freeze keeps a draft
python studio/lessons.py for script      # what our own films taught that step; add, again, sure 45 100, check

# a finished film in numbers: still shots, long shots, loudness, silence; and the film as pages of small frames
python studio/filmcheck.py film-phone.mp4 --timing timing.json --sheets out/     # --strip 121.6 126 for one movement

# the picture: is every object designed in words our renderer can carry out? does a still look like a film or a toy?
python studio/shotcheck.py scripts/<slug>/design.md     # --words prints the dictionary, studio/visual_words.json
python studio/framecheck.py still.jpg                   # --pair a.jpg b.jpg: how much of the shot is alive?

python studio/silent.py stills/ blind/                  # the test with the sound off: numbered pages for somebody who has read nothing

# the title and thumbnail: the real shelf, who beat their own channel, can it be read, does it stand out?
python studio/thumbcheck.py --fetch "search words" --out shelf/ && python studio/thumbcheck.py --outliers shelf/
python studio/thumbcheck.py thumb.jpg --title "The title" --shelf shelf/       # --feed hides ours among rivals

# does the script turn, hold together, keep its sources, sound human, and direct the voice?
python studio/scriptcheck.py scripts/<slug>/script.md

# niche and competitor data
python ytscout/scout.py channel @SomeChannel --sample 60 --dates 12
```

Tests: `python -m pytest clipkit/tests studio/tests ytscout/tests -q` (530 tests;
in four parallel parts it takes two and a half minutes. `KOKORO_DIR=<voices folder>` adds the one that listens to the voice).

## Measured, not estimated

- **Kokoro `am_fenrir`, the settled narrator**: 196 words per minute while
  speaking, **160 overall** with its pauses, on the full SALTED script (2,973
  words, 18:38). The two Piper voices ran at 197.7 and 173.1.
- **The voice is clearest in passages, not lines** (27 December 2026). Kokoro's own notes say so (VOICES.md: best at 100 to 200 sounds, weak on short
  utterances). A script with voice marks is now spoken several lines at a time and cleaned up for the mix. The owner chose the directed voice and heard
  glitches in it; the causes were a lone "a" read as "ay", a stray sound at a cut, and stretched consonants. All three are fixed and tested.
- **3D film render, 1920x1080 at 24 fps, 4 cores, no GPU:** 0.97 s a
  frame per process on average (0.81-1.23), so about 2 h 20 min for 18:38 with
  three or four running, then 23 min to join. Run `--probe` and `snaps.py`
  first: they found the snaps and pop-ins that stills missed.
- **Sending a film to the owner:** one ordinary file can be 400 MiB at most
  (a video may be up to 500). `split -b 355000000`, check the joined
  sha256, and give them `copy /b` to put it back together.
- **Sentence rhythm decides whether a script sounds human.** fern: 13-24% of
  sentences at six words or fewer, 23-46% at fifteen or more. Our first draft
  was 46% and 5%. See `docs/script-corpus.md`.
- Older format, video two, full build, cold, 4 cores: **21:15 film in 7.8 min**, about 2.7x
  realtime - narration 169 s, 85 beats of visuals 277 s, assemble, mix, mux and
  captions the rest. Master **-14.0 LUFS, true peak -1.1 dBFS**, no music bed.
- Build, on real Piper, cold: the 4:08 graphics excerpt (687 words, 5 graphics)
  built in **77-83 s** (about 19 s per minute of film; narration 14 s, visuals
  50 s, assemble and mix 15 s). Graphics render at 0.19-0.30 s per output
  second, the `doc` at 0.49. Rebuild with nothing changed: **15 s** (the
  fixed cost of concat, mix and mux). After a one-word edit: **26 s** in a
  still beat, **35 s** in a ledger beat.
- Render output: 1920x1080, 30fps. Master loudness, measured on the muxed MP4
  with `ebur128` on real Piper narration (bare narration -17.0 LUFS):
  **-14.3 LUFS with no music, -14.1 LUFS with a ducked bed**; true peak
  -1.4 and -1.2 dBFS. With a bed, `loudnorm` runs after the mix as one static
  gain (the one-pass dynamic mode distorted a requested 12 dB duck into 24 dB).
  Real speech ducks the bed by a median **13.8 dB** (10th-90th percentile
  8.7-17.9), not a flat 12: deeper on loud passages. The bed used was a
  synthesised drone; no real track is sourced, see `docs/music-library.md`.
  Music: `film.py build --music <file>`.
- **`scene` is the default beat now.** A world, 2-5 elements arriving across
  the beat, and a camera, in one directive: 0.78 s per second of video.
  `film.py check` warns when a script is more than 55% stills and flat cards,
  when one component runs more than three beats, or when three minutes pass
  with nothing that moves. Video two measures 93% static; the rebuilt opening
  passes clean. Rules and the ported laws: `docs/varnish-craft.md`.
- Parallax from one still: **0.33-0.61 s per second of video**. Blender via
  `bpy` is 658 s/s at 1080p and 110 s/s even at 720p/16 samples, so it cannot
  carry a film without a GPU; EEVEE is *slower* than Cycles here because it
  falls back to software OpenGL. `docs/production-and-earn-plan.md`.
- Length: the earlier claim that winners run 8-12 minutes is **wrong for this
  corpus**. 36 measured videos have a median of 19.5 minutes; fern 27.0 and
  MagnatesMedia 39.9. **For a small channel telling one true story, aim for 12 to 17 minutes**
  (26 hits read by hand, median 17.5; `docs/growth-playbook.md`, 25 Dec 2026). How fern and MagnatesMedia build a film, a title and a
  thumbnail: `docs/reverse-engineering.md`.

## Settled — do not reopen without new evidence

- Long-form over paid clipping. Clipping was built, costed and set aside.
- Topics are chosen by demand, not by the owner's background (24 Dec 2026).
- Synthetic narration (free, local) over ElevenLabs until revenue covers it.
- **Narrator: Kokoro-82M `am_fenrir`** (Apache-2.0, so commercial use is
  allowed), picked by the owner by ear on 23 Dec 2026. Its pace comes from the
  pauses, not from slowing the words. **Never publish with Piper
  `en_US-ryan-high`**: its MODEL_CARD gives the training data as CC BY-NC-SA 4.0,
  which is non-commercial.
- VoiceStudio (debpalash/VoiceStudio, 130k stars) is **not** usable: its default
  OmniVoice weights are CC-BY-NC per its own README, and a monetised channel is
  commercial use. The AGPL code is not the constraint; the model weights are.
  Revisit only if the Model Manager offers a commercially-licensed voice.
- **A film that is live is finished** (the owner, 27 Dec 2026). Its mistakes become lessons for the next one; it is not repaired or uploaded again.
- Captions come from the script, never from transcribing our own narration.
- Channel name, handle, palette and logo are final.

## Working style

**The owner follows on a phone.** Before you start, tell them in a sentence or two what you plan to do. While you work, give a short update whenever you start
a major new part, change your plan, or launch something slow, and after every finished step: what is done, what comes next, whether they are needed. They
should never have to type "status". Decide small things yourself (the owner gave that power on 27 December 2026); ask about money, publishing, deleting
what they made, or a fact the story stands on that fell.

**The weekly limit has stopped this film once.** Model, effort and memory of each helper are set in `.claude/agents/` and explained in `docs/helper-settings.md`. Two helpers
at once, three at most, small jobs, and a new chat for each film.

**What they care about most in a film** (same day): animation without errors or glitches, where picture, word and voice match and hit, the first time.

State what you measured, not what you assume. If a claim cannot be checked,
say so. If something fails, show the error rather than working around it
quietly. The owner is a student doing this alongside study — an honest "this
will take six hours" beats an optimistic plan that collapses in week three.

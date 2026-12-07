# clipkit

A CPU-only pipeline for cutting short-form clips from long-form video.
Transcribe once, shortlist the moments worth cutting, then cut / reframe /
caption / render in a single ffmpeg pass.

No graphics card. No subscriptions. No cloud render.

## Why it is built this way

Every extra encode costs roughly a full pass of wall-clock time on a laptop
without a GPU, so the whole treatment — crop to 9:16, slow push-in, burned
captions, loudness normalisation — is expressed as one filter chain and
encoded once.

Transcription is cached next to the source as `<name>.words.json`, so
re-cutting the same two-hour podcast a week later costs nothing.

## Install

```bash
bash setup.sh
source .venv/bin/activate
python -m pytest tests/ -q
```

`setup.sh` checks that your ffmpeg was built with **libass**. Without it the
`subtitles` filter silently renders nothing and you get clips with no
captions and no error message.

## Use

```bash
# 1. transcribe and rank candidate moments (writes <name>.moments.json)
python clip.py scan source.mp4

# 2. render one shortlisted moment
python clip.py cut source.mp4 --moment 3

# 3. or an exact window
python clip.py cut source.mp4 --start 612 --end 645 --reframe blur

# 4. or the top 5 at once
python clip.py batch source.mp4 --top 5
```

### Reframe modes

| mode | what it does | use when |
|---|---|---|
| `crop` | fills 9:16, cutting the sides | one speaker, centred |
| `blur` | whole 16:9 frame over a blurred fill | two people, or on-screen text matters |
| `stack` | source on top, `--bottom` filler beneath | you want a second video strip |

`--focus 0.35` shifts the crop left, `--focus 0.65` right — use it when the
speaker is not centred.

### Options worth knowing

- `--model base` is ~2.4× faster than `small` with similar word timings on
  clear speech. Use `small` for accents or noisy audio.
- `--zoom 1.0` disables the push-in and saves roughly 15% of render time.
- `--speed 1.05` shortens the clip slightly; keep it subtle.
- `--caption-margin` moves captions up or down. The default of 520 keeps
  them clear of the bottom UI on Instagram and TikTok.

## Measured on 4 CPU cores, no GPU

Transcription of 73.5s of speech:

| model | time | speed | a 60-min source |
|---|---|---|---|
| tiny | 3.0s | 24.4× realtime | ≈ 2.5 min |
| base | 3.4s | 21.4× realtime | ≈ 2.8 min |
| small | 8.1s | 9.1× realtime | ≈ 6.6 min |

Rendering one 30.6s vertical clip with burned captions:

| treatment | time | vs realtime |
|---|---|---|
| crop + push-in | 9.0s | 0.29× |
| crop, no push-in | 7.8s | 0.25× |
| blurred background | 12.8s | 0.42× |

Caveat: these were measured against a synthetic `testsrc2` source, which is
high-entropy and therefore harder to encode than real footage. Expect real
podcast video to render somewhat faster, not slower.

## Layout

```
clip.py              CLI
clipkit/transcribe.py  word-level timings, cached to JSON
clipkit/moments.py     heuristic shortlist of clip windows
clipkit/captions.py    word-timed ASS with an active-word pop
clipkit/render.py      single-pass ffmpeg: cut, reframe, animate, burn
brand/make_logo.py     profile-picture generator
tests/                 caption-structure and coverage checks
```

## Known limits

- `moments.py` ranks on speech-pattern heuristics. It finds *candidates*; it
  does not know what is funny or surprising. The shortlist is there so you
  review 20 windows instead of scrubbing two hours. The pick stays yours.
- Transcription is English-first (`language="en"`). Pass another code to
  `transcribe()` for other languages; timings are less reliable.
- `stack` mode needs a `--bottom` video and does not re-time it; it loops.

---
name: film-sound
description: Use when planning, writing, mixing or judging the sound of a Varnish film - music, effects, ambience, silence, loudness - or when a film feels flat, tiring, cheap or small although the pictures are good.
---

# Sound for a film told by one voice

The voice carries the story. Sound decides how it feels and when to lean in. You cannot hear: say nothing about how something sounds without a measurement or a listener.

## Rules
| | Rule | Stands on |
|---|---|---|
| S1 | **The voice wins, always.** Under speech the bed is at least 10 dB lower; `synth.py` prints the figure as "bed under voice" | People over fifty wanted at least 7 LU between speech and the rest in one study; more was better in another (read as summaries only) |
| S2 | **Clean voice before anything else.** A bad recording makes people trust the speaker less, with the same words | Newman and Schwarz 2018, two experiments (summary) |
| S3 | **One loudest moment, in the last two thirds,** on the film's biggest turn. The cold open may hint at it, quietly | Lesson 9: both our Mariana cuts peak at 6% and measure a range of 3.9 LU |
| S4 | **Write the silences first.** Three to five places where everything stops, the longest just before the biggest turn. Silence is planned, or it does not happen. `Mix.hush()` writes it, **after** the last `M.verb`, or the reverb fills it again; `r=.03` to `.05` for a hard stop | Tested on noise: a second of silence written before the reverb is only 7 dB down in its first half |
| S4b | **No pause may swell.** `Mix.finish` lets the music up whenever the voice stops: use `finish(path, hold=1.6)`; it holds music and room, never effects. It then lists the lines where the bed is too near and the pauses that swell | In one minute of the Mariana film the bed got louder in all 11 pauses, by 1 to 9 dB |
| S5 | **One motif, three to five notes or one object's sound.** Plant it in the first minute, bend it at each turn, complete it only at the end | Craft; the fifth note of the Mariana theme |
| S5b | **Never answer the question before the story does.** A sound that gives away what comes next goes | The sounder "replied" four seconds before "Nothing comes back" |
| S6 | **Every effect has a cause on screen,** starts on the exact frame of contact, and fits its material and size. Huge is low and slow. Far is quieter, duller, wetter | Craft; lesson 16 |
| S7 | **Few effects.** About five in ten seconds at most; none on an ordinary cut; a repeated sound comes from four or more takes | Craft, measured on advertising films by ToggleOps "Film sound" |
| S8 | **Each place has its own air.** The room changes when the place changes, and at no other time | Viewers feel a new event above all when the *action* changes, less when place or time does (Magliano and Zacks 2011, abstract read): so mark a new chapter with a new action and sound, not only a new room |
| S9 | **The voice marks lead.** `close`: strip the bed to almost nothing. `urgent`: pulse, no melody. `[turn]`: something stops. `[hold]`: one sound tells the story alone | `varnish-script/format.md` |
| S10 | **Numbers at the end:** -14 LUFS, true peak at or under -1 dB, range 5 to 9 LU, first sound within half a second, a tail into silence | The first two as we deliver; the range is usual for films with an arc, and ours have missed it |
| S11 | **Only sounds we made, or with a licence line.** | `CLAUDE.md` |

## Levels to start from, against the voice (house figures, to be corrected by ear)
| | dB |
|---|---|
| Music and room together, under speech | -12, never nearer than -10 |
| A planned silence | -30 or lower, with one thin real sound left in it |
| A small effect (coin, latch, breath) | -8 to -14 |
| A contact that matters | -3 to 0 |
| The one 10 | +8 to +10, and at least 6 above every other hit in the film |

The limiter in `master.sh` flattens a tall peak. A hit feels big because of the quiet before it and the body in it, not because of a taller spike.
When the picture is early or late on its word, keep the sound with the picture and ask for the picture to be moved. No voice marks in the script? Take the turns and holds from the plan. The longest pause belongs to the script: ask for it before the voice is recorded.

## Cheap, and how to tell
A whoosh on every cut. A boom on every title. Beeps and sparkles. The same sample again and again. Music that never stops. A close sound for a far thing. Strings that tell the viewer to be sad.

## Tools
`studio/scene3d/film/synth.py` (instruments, rooms, `Mix.add`, `hush`, `finish`), a film's own `score.py` placed from `timing.json`, `master.sh`, `studio/filmcheck.py` (range, loudest moment, pauses). Never type a time by hand: take it from a line, a word or a hit in `timing.json`.

## A cue, done well
| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| line 57, "each" | the second note leaves his thumb | one coin on wood, then the rain alone for 1.2 s | `bell` two octaves down, .06 s, dry; `hush(mus)` | the price is the turn: let them hear it land |

Method learned in part from ToggleOps "Film sound" (Toggle Studio), in our own words.

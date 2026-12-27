# Sound: the bang, 4:10 to 5:20 of the Mariana film

Script: none. This is a test on one minute of a finished film, written from `timing.json` (sha256 `9e2063104d3a`) and the delivered phone copy (`e8e87ca83d99`).
Lines are counted over the spoken lines of that file: the minute runs from line 52, "At thirty-one thousand feet", to the first word of line 64.
"The hit" is the moment `ball.js` shakes the picture: the start of the empty line with `cam=bang`, plus .62 s. The score must use the same number.
Under speech the voice sits at -16 dBFS as delivered. All levels below are on that scale.

**The idea.** They send a sound down and wait for the answer. The bang is the answer they get. So the minute has one question, asked by a sound, and the sound track
must not reply to it before the picture does.

## The arc

Scaled to one minute: a line for each beat. 10 is the loudest moment of the whole film, because this minute is treated as its biggest turn.

| Lines | Loud | Full | What plays | The room |
|---|---|---|---|---|
| 52, outside | 3 | 2 | The sounder, four pulses going down | Black water. Near: the sounder. Middle: water. Far: nothing at all |
| 52, the rings shrink | 1 | 1 | Nothing. The water sinks away under the rings | The same water, a tenth of it left |
| 53 "Nothing comes back" | 1 | 1 | The oxygen, a thin hiss. The hull has stopped humming | Inside the ball, dry |
| the empty line after 53 | **10**, then 1 | 5, then 1 | The bang, its last note, one creak, two breaths | The steel rings, then no room at all, then the hull comes back |
| 54 to 56, the dials | 2 | 1 | The hull, exactly as it was before the bang. One note after line 56 | Inside the ball |
| 57 and 58, outside | 2, then 0 | 1 | Water, thinner as the craft gets smaller | Outside, then nothing |
| 59 and 60, the lever | 5 | 3 | One tick of iron, then a pulse for as long as his hand is on it | Inside the ball, close |
| 61 and 62, they look, they go on | 1, then 4 | 2 | The hull. Then the film's four falling notes, once, on a bare piano | Inside the ball |
| 63, "nobody can tell them" | 2 | 1 | Water, and the sounder's note, left hanging | Outside, far away |

For the rest of the film to leave room: the same bang at 0:41 has to come down to a 4, and the landing in the mud at 6:18 to a 7. Today both are within half a decibel of this one.

## The returning sound

**The sounder's note: G, 784 Hz (note 79).** The film keeps its own four-note theme; this is the sound of this minute.

- **Planted** on line 52, "send": four pulses, one for each ring on screen, each one quieter and duller. No reply.
- **Bent** at the hit. The highest partial of `bang` in `score.py` is 790 Hz. Tune it to 784 and let it ring longest, so the last thing left of the bang is the note
  they sent out.
- **Bent again** after line 56, "they both felt it": the same note once, very quiet, in the pause. The needles say nothing is wrong; the note does not agree.
- **Bent again** after line 63, "nobody can tell them that": the same note, far off, as music and not as a second sounding. It hangs a fourth above the D of this film.
- **Completed** outside this minute, on line 65, "coming back at them off the floor": G falls half a step to F sharp (note 78). The score already plays a D major
  chord there (38, 50, 57, 62, 66, 69), so the answer costs one new note. Today the sounder is at 1480 Hz, which is F sharp already: the answer is given away before the
  question is asked.

## Silences

| When | What stops | How long | What the viewer hears instead | Why there |
|---|---|---|---|---|
| From line 52, "floor", to the hit | Music is absent. The water falls to a tenth in the first 1.4 s after the line. The hull hum does not start when we cut inside | About 5 s, the longest in the film, with three words in it. After "back" nobody speaks for 1.7 s | The rings going down without a sound, then "Nothing comes back" with no room round it, then only the oxygen they were listening to in line 48 {B7} | It is the answer to the sounder, and it empties the ear before the loudest moment |
| Line 58, the last "dead", to the cut back inside | Everything, in .03 s, with no tail | 1.0 s | Nothing | It does what the sentence says: "dead before we knew we were dead" |

Both have to be written after the `M.verb` lines. `hush` works on the buses, and reverb added later fills the hole again: in a test
with this film's reverb, a silence of 1.0 s was only 7 dB down in its first half and 16 dB in its second. Use `r=.03` to `.05`: the ramps lie inside
the two times, so the usual .25 makes a silence of 1.0 s only .5 s deep.

## Cues

| When | Seen or said | Sound | Made of | Why |
|---|---|---|---|---|
| line 52, "send" | Four rings leave the craft, .42 s apart | Four pulses of the sounder, then no reply | Sine at 784 Hz, `exp(-3.2 q)`, first pulse gain .10, each next one x .72 and filtered at 3000, 1500, 1000, 750 Hz. The loop of five late repeats goes | They wait for an answer, and so must we |
| line 53, the cut inside | Two men, not moving | The oxygen hiss, alone, until the hit | Noise 3 to 7 kHz, about -50 dBFS, dry, from the start of the beat to the hit. No `hum`, no `creak`, no `drop` | It was planted 30 seconds earlier. Something thin has to be there, or the silence sounds like a broken phone |
| the empty line after 53, at the hit | Everything jumps, every drop on the wall lets go | The bang. The one 10 | `bang()`, contact unchanged, the click in it lower (2.2 to 1.5); top partial 784 Hz, falling at .55 a second instead of 3.5, gain .10, six seconds long; the oxygen stops on the same frame | The hull answers in the note they sent |
| the same line, hit + 2.4 s | Half a second later Walsh turns to the right of the picture | One creak, on the right | `creak(.17, 150, 1.3)`, pan +.30 | They hear it, then they look. Today they look first |
| the same line, hit + 5.0 s | The first breath we can see since the bang: Walsh, then Piccard .4 s later | Two breaths out, right and left, and the hull fades in under them, back to its usual level at the cut | `breath` twice, two different takes, pan +.2 and -.2; `hum` from 0 to .10, its 3rd and 4th harmonics (129 and 172 Hz) raised 6 dB so that a phone can play them | They held their breath, so we did too |
| line 56, after "it" | Two faces, no words | The sounder's note, once | `strings(79, 1.0)` at -40 dBFS, gone at the cut | The dials say no; this says yes |
| line 59, "now" | His hand closes on the lever | One small tick of iron, and with it a slow pulse | `tock(420, .12)` gain .12 with `tock(1300, .05)` gain .06, dry; `low(42, .8, .06)` every 1.05 s, gain .15. Hand on the lever at the start of `release` + 1.1 s | The pulse belongs to the hand. It has a cause we can see |
| line 60, "But" | He lets go | The pulse stops, and does not come back | The end of the loop, taken from the same point in the line as `ball.js` uses (30% of line 60) | The decision is heard six seconds before Walsh says it |
| line 62, "down" | They go on sinking | The four falling notes, once | `piano` 62, 60, 57, 53, .92 s apart, gain .10, nothing under them but the hull | The notes go down on the word "down". Said once, they mean something |
| line 63, after "that" | The craft is a dot of light | The sounder's note, far away, not resolved | `bell(79, 3.2)` gain .05, wet, ringing over the cut into line 64 | We know how near the floor is and they do not |

## Left out

- **A faint echo of the sounder.** Everybody adds one, and the present score did: five repeats. An echo is the one thing that did not happen {B9}.
- **Breaking glass, or an alarm, at the bang.** It was a window in the flooded tunnel {W7}. The men do not know that yet and the film keeps it for later, so the sound may only
  say "steel, struck".
- **A rising tone before the bang.** It tells the viewer that something is coming. The men had no warning.
- **Water dripping afterwards.** On screen all the drops leave the wall within the first second. A drip after that says the ball is leaking, and it is not.
- **Ticks while they read the dials.** The needles only tremble in that shot; nothing on screen ticks.

## Rules used

| Skill or rule | Where | What it changed |
|---|---|---|
| film-sound | line 52, "send" | The question "what would I hear if I stood there?" took out the string note under the sounder; there was a low D under it before |
| director | line 59, "now" | "Every visible move gets a sound that fits the material": the hand on the lever had none; it now has a tick of iron |
| S1 | lines 59, 60 and 62 | The bed was 9.6, 9.4 and 9.1 dB under the voice. Without the chords and with the pulse 2.5 dB lower it is planned at 12 or more |
| S3 | the hit, in the empty line after 53 | The bang at 0:41 was exactly as loud as this one. That one becomes a 4, so that this one is the only 10 |
| S4 | line 52 "floor" to the hit; line 58 "dead" | There was 1.0 s of quiet before the bang and none after "dead". Both are now written first, and the rest is placed round them |
| S5 | lines 57, 62 and 63 | The four-note theme was played whole three times in 27 seconds, always the same four notes. It is played once, on "down" |
| S6 | lines 55 and 59 | Eleven ticks with nothing moving on screen are gone; the pulse that ran through the whole scene now starts and ends with the hand |
| S9 | the empty line after 53 | The hold had a creak, two drips and two late breaths. One thing tells it now: the steel, until they breathe |
| lesson 9 | the pauses after lines 53 to 63 | "Leave real quiet between": the bed rose in all eleven pauses; seven of them now hold only the room, or nothing |
| lesson 16 | line 52, "send"; hit + 2.4 s | The sounder started on "feet", before the sentence says it; and the creak came after the look it should cause |

## Measured

What is wrong with the present sound of this minute. From `mix.wav`, `master2.wav` and the phone copy; the bed is the mix with the voice taken out, by repeating what
`Mix.finish` does to it.

| | Now | Wanted |
|---|---|---|
| Loudest .4 s: here, at 0:41, at 6:18 | -8.5, **-8.5**, -8.9 dBFS | Here -8.5; the others at least 6 and 3 dB lower |
| Loudest 3 s here, against the rest of the film | -15.1 dBFS; **nine other places are louder**, five of them in the first third | -14 or louder, from a longer ring, and first in the film |
| What the limiter in `master.sh` takes off the first twentieth of a second of the bang | **6.2 dB** | Under 3 dB: less click, more body |
| Bang over voice, .4 s | 9.6 dB in the mix, 7.5 as delivered | 7.5 is enough once nothing else is as loud |
| Quiet before the bang | -40 dBFS for 1.0 s; the room before it is at -30 | About 5 s near -50, hiss only |
| The oxygen that line 48 tells us to listen to, 3 to 8 kHz, before the bang | -68 dBFS, 52 dB under the voice | About -50 |
| The sounder's "reply" at 254.6 s, just after "floor" | its band jumps 10 dB, to -49 dBFS, **four seconds before "Nothing comes back"** | No jump |
| The sounder's first pulse | 251.8 s, on "feet"; "send" is spoken at about 252.5 | On "send" |
| The bed in the 11 pauses between lines, against the second before | **louder in all 11**, by 1 to 9 dB; after "dead" -33 goes to -27 | Quieter, or the same |
| Bed under voice, lines 59, 60, 62 | -9.6, -9.4, -9.1 dB | -12 or lower |
| Creak and look after the bang | He turns at hit + 2.9 s, to the right. The creak starts at + 3.1 s, on the left | Creak first, same side |
| First breath we see, first breath we hear | hit + 5.0 s, hit + 8.6 s | Together |
| Range, 4:33 to 5:19 (after the bang scene) | **2.4 LU** | 5 or more |
| Range of this minute, of the film | 17.9 LU, 3.9 LU | The minute is not the problem in this figure: its 12 quiet seconds after the bang make it. The film is |
| Loudness, true peak, whole film | -14.1 LUFS, -0.9 dB in the phone copy | -14, -1 |

**Why the pauses swell.** `Mix.finish` turns the music down while he speaks and lets it back up when he stops: 8.4 dB for music, 5.2 for effects, 4.4 for the room.
So a pause is never quiet by itself. Each one needs its own `hush`, or `finish(..., hold=1.6)`, which was added while this was written. **Take care with `hold` here:** it holds effects down too, by
5.2 dB. The bang comes 1.72 s after "back" and just escapes (0.1 dB lost); with `hold=2.0`, or a pause a little shorter, the loudest moment of the film loses 5 dB.
The notes after lines 56 and 63 are music in a pause: with `hold` they come out 8.4 dB lower than their gains above say.

**Good already, keep it.** The bang starts on the frame of the picture's jump (261.20 s, both). The 12.5 s after it hold no words and no music. The bed is on average 12.6 dB under the
voice over the whole film.

**Not known.** None of this has been built or heard. The gains are starting points. Word times come from a speech recogniser and the voice's own level, good to about .2 s.

## For the film-builder

1. The rings in `floor.js` start 1.4 s after the cut; they have to start on "send", about .7 s later. Move the rings and the pulses together. Until the picture is redrawn the pulses
   stay with the rings.
2. The bang at 0:41 is this same `bang()`. Play it with `far=1` and lower, until its loudest .4 s is at or under -14.5 dBFS.
3. The highest partial of `bang()`, 790 Hz, becomes 784 in both places.
4. Line 65, "back": `bell(78, 4)`, gain .05. It lies outside this minute, and without it the note is never answered.

## Listen for first

After the bang: can you hear a single high note staying behind when the rest has died, and does it remind you of the sound they sent down? If not, the idea of this minute has failed
and the note must be louder or longer.

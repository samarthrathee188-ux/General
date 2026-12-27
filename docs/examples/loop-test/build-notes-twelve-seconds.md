# Build notes: the London street beat, a test of the role

Script: none (test; lines 342 to 344 of `scripts/02-diamond-hoax/film/salted.film.txt`, words untouched, copied to `script/london.film.txt`)
Film: 7580f4fac7e7 (`london-test-phone.mp4`). Joined file: `london-test.mp4`, 640x360, 0:11.8. Both in this folder.
Open: 2

## Next command
To go on: `. env.sh; cd $B; node studio/scene3d/film/render.js data out/next --stills 1.70,3.30 --threeDir $THREE`, after taking the orange signboard out of shot 1.
To bring the repairs home: `cd /home/user/General && git apply --check buildtest/changes.patch` (london.js, cast.js, render_all.sh). Not applied: this test may change nothing there.

## What existed, what was new
Existing: the whole set (`london.js`), hands, sleeves, wet road, synth, renderer. New: `score.py` (this beat only). Changed in the copy: camera names in the script, `london.js`, one line of `cast.js`, two optional settings in `render_all.sh`. `kit.js` had to be copied by hand.

## Shots
Times are in the clip (design time minus 899.14).

| shot | set | new or reused | seen at full size and in motion: what I saw | changed because of it |
|---|---|---|---|---|
| 1, line 342, 0.00-3.49 | street london, `meet` | reused | Reveal lands on "two". His coat was the brightest cloth in the frame, orange; red awnings. Still open: an orange signboard on the right, and large flat fog | lamps 0, 1, 2 turned down so he starts dark; awnings slate. NOT finished |
| 2, line 343, 3.49-5.93 | street london, `deal` (pay) | reused, grip rebuilt | In the strip the coins rode on the outside of his fingers, and his fingertips went through the palm; far lid white. Still open: sleeves read grey, the sheet says navy | stack held between finger and thumb, hand opens and leaves upwards; far gold roughness .30 to .50. NOT finished |
| 3, line 343, 5.93-8.63 | street london, `deal` (oath) | reused | Reads at 320 pixels; gather, rise, lamp covered at 6.75. Neck lit from the front; two light shafts swapped sides five times a second | sky light down to .35 and moon to .3; tremble slowed; shafts k .08 to the sheet's .06 |
| 4, line 344, 8.63-11.81 | street london, `send` | reused | Coats went beige behind drifting fog; both knees jumped 10 cm in one frame | near fog puffs hidden; legs ease into full stretch |

## Measured
- **Voice:** 34 words, 11.81 s, the same length as the design's beat. `voicecheck.py`: 2 of 3 word for word; the third is "jeweller" heard as "jeweler", a spelling.
- **Speed:** ten frames at 640 wide .59 s (oath) and .83 s (street) a frame, alone; four processes at once, drawn at 1280 and shrunk to 640, 1.32 to 1.50 s. 283 frames in 1 min 49 s. Not a figure for 1920.
- **Probe:** first run 4 to look at, last run 1: the cut inside line 343 at 5.93, planned. The other three were knees (joint at 0.45 m) and are gone.
- **Knees:** the clip was drawn with softness .045, which lifts standing feet 4 to 7 mm. Tested afterwards: .012 leaves one jump, .02 none, and feet stay within .1 mm. `cast.js` here and `changes.patch` now say .02; the clip has not been redrawn with it.
- **Shafts:** largest step between two frames 11.2 of 255 before, 3.5 after.
- **`framecheck.py`:** shot 2 passes. Shots 1, 3 and 4 fail on range and contrast, 1 and 3 on flat as well. 3 is a lamp being covered. 1 is not excused.
- **`splice.sh`:** seams .986 and .960 (piece 02), .983 and .975 (piece 01). The low ones are where the picture was meant to change.
- **`synth.py`:** bed under voice -16.9 dB. **`master.sh`:** -14.1 LUFS, LRA 1.8, peak -1.5 dBFS.
- **Silence:** -96.5 dB from 8.42 to 8.60, no bed at all from 6.77. The voice speaks "oath of secrecy" inside it.
- **Coin:** attack at 4.98 s in the finished file, contact written at 4.972. It stands over the voice above 5.5 kHz for about .1 s.
- **`filmcheck.py`:** 0:11.8, -14.2 LUFS, range 1.8, peak -1.4, loudest at 49%. "9 cuts" is wrong, there are 3: it counts the fades, the hand and the lamp.
- LOOK, range 1.8 LU: three lines in one tone cannot have an arc; the figure means something for a whole film.
- LOOK, the sound never stops: it only tests pauses of .9 s or more, and this script has none (longest .40 s). The silence is measured above.
- **Nobody has listened to it.** I cannot hear. That the coin sounds like coins is a guess.

## Rules used

| skill or rule | shot | what it changed |
|---|---|---|
| film-build | 3 | drew 7.26 s first, before any other frame, because the sheet was least sure of the hand |
| animation-principles | 2 | the hand opens before it lifts and goes up first, then right, so nothing sweeps the coins |
| object-reasoning | 2 | followed the chain from palm to finger to coin and found that he was holding nothing |
| director | 1, 4 | the brightest spot goes back to the hero: Arnold darker in 1, the night behind the men darker in 4 |
| B2 | 1-4 | no new set, only the score was written; every repair is a few lines inside what exists |
| B4 | 3 | timed ten frames of two shots before starting the render, so its length was known |
| B8 | 3 | piece 02 was looked at while the others still ran, and showed the flickering shafts |
| B6 | 3 | the sheet's shaft strength .06 replaced the .08 that the set had drifted to |
| V4 | 2 | the coin sits on the contact of the second stack, not on the start of the word |
| lesson 14 | 4 | the probe found the knees, which no still shows; run again after the last change to the set |
| lesson 3 | 2 | the payment was judged as a strip of twelve frames: reach, meet, let go, leave |

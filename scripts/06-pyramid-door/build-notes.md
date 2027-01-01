# Build notes: He Found the Pyramid's Door. He Couldn't Fit

Script: e194e3e6b5fd
Film: 1fe8919c8342 (fourth cut, 15:57.0, 22,968 frames, -14.1 LUFS, peak -0.8 dB; 205 frames cut at frame 21089 of timing.json, the sentences about the servant and the credit; before it: a2550c363b7f)

**Where this stands (1 January 2027).** All 153 shots are drawn at 1,920 x 1,080 and joined with the sound. Next: the first cold screening.

**How it began (28 December 2026).** This was not the build. It is the proof of the four movements that could sink the film, before any set is made. All four are drawn at film size, with the finished sound under them, and looked at frame by frame by their maker only. Nobody else has seen them.

| proof | verdict | contact sheet in `film/rough/` | the clip |
|---|---|---|---|
| 1a. Belzoni goes down into the gap and stops at the stone (shots 6 and 7) | **works** | `proof-1a-belzoni-goes-down.jpg` | `proof1a-belzoni.mp4`, 19.0 s |
| 1b. Argian sets down the candle, lifts it, turns his head, gets up (shot 150) | **works** | `proof-1b-argian-and-the-candle.jpg` | `proof1b-argian.mp4`, 5.3 s |
| 2. The coin into the palm (shot 2) | **works** | `proof-2-the-coin.jpg` | `proof2-coin.mp4`, 2.3 s |
| 3. A mouth that talks (shot 132, line 167; and the interpreter, line 168) | **works for Belzoni**; for the interpreter the mouth works at the size of shots 131 and 133, his face is not good enough for any closer | `proof-3-a-mouth-that-talks.jpg` | `proof3-mouth.mp4`, 10.3 s |
| 4. The crowd gets up into the pyramid, up to the cut (shot 4) | **works** | `proof-4-the-crowd-gets-up.jpg` | `proof4-crowd.mp4`, 3.9 s |

The clips are in the scratch folder `build6/clips/` and will vanish with this machine. "How to draw one again" makes them in a few minutes.

## The second run: numbers 1 to 8 and 63 to 73, and all type (28 December 2026). Stopped in good order at the usage limit

**Files.** `film/rows_slab.py` has the rows of these shots, `film/rows_giza.py` those of the other builder; `shots.py` reads every `rows_*.py`. A camera may be a list `[(camera, from), ...]` where a shot has cuts in it.
`film/titles.py` holds every word on the screen for the whole film, whose account it is, where RECONSTRUCTION is off and where the caption steps aside (`python film/titles.py` holds each word against the script); `film/sets/type.js` draws them for every set. A set moves a title with `draw()` -> `at:{name:[x,y]}`, in 1920 by 1080. Serif: Libre Caslon Text.
`crew.js`: `arms()` (two arms at work, the man out of the picture), `workman()` (a whole man, tunic or bare back, feet with soles), `gripBar` (fists that close round a bar), `crawl` (hands and knees, or flat), `lookAt`, `hisHand` (the hand of the coin, with its scar). `levering.js`: bars, stones that go under, grit, dust, the passage with our wall away, `gap6` and `gap70`. The granite is dull now (P11): no clear coat, roughness .47 to .5.

| shot | set, cameras | state | what is still wrong, or missing |
|---|---|---|---|
| 6 | `lift`: way, lift | **done** | nothing that I know of |
| 7 | `slab`: gap | **done** | after the last repair (the light went out for two frames at 33.29 and 37.33: his arm stood in it; no part of him but the hand throws a shadow now) nobody has run `jumps.py` again |
| 8 | `knees`: hands | **done** | the hands could be dustier. `HANDS` in `knees.js` is the place on the screen for shot 9 |
| 65 | `face`: face | good in stills | not seen in movement; at 361 the two arms that drag the stone end in the air at the shoulder; the breath on the slab (370.2) is too grey; the lamp floats a finger above his palm |
| 66 | `foot`: stones | good in stills | not seen in movement. The same picture serves 113 |
| 67 | `face`: straw, cut | half | the straw reads; the left of the picture is empty black, thumb and finger lie beside the straw more than round it, `straw` needs a strip of twelve frames. `cut` is too dark and the hatching too strong: one does not see that the slab goes up into an empty slot |
| 68 | `face`: look | half | only slab and lamp. Wanted: he looks at his own arm. No flash of the stage (left out by the producer) |
| 70 | `levers`: levers | good in stills | not seen in movement. CAM, LOOK, FOV in `levers.js` are the camera of 163 and 171. The place between second and third man is narrow |
| 71 | `slab`: gap, then `after`: still | good in stills | not seen in movement; the small man leans over Belzoni's back in the first second |
| 72 | `after`: take, under | good in stills | one clip was looked at by `jumps.py`: the light flickered at 421.71, 424.62 and worst at 425.58. The cause was probably the arm that carries the candle; its shadow is off now, look again; the shadows on the far wall are weak; when the voice comes back the light under the stone is nearly gone |
| 73 | `foot`: back | good in stills | not seen in movement; his collar hides half the beard |
| 1, 3 | `fair` | **not begun** | 1: he gets up from the chair; 3: the climb. The five men are statues still: give them `rig.js` skins (`man` in `fair.js` has their clothes) |
| 2 | `coin` | to 7.75, as before | the camera pulling back, 6.9 to 8.5 |
| 4 | `fair`: pile | as proof 4 | the giant's face can be made out in the lit half |
| 5 | `giza`: match | the other builder's | its first picture must fit the outline of shot 4 |
| 63, 64, 69 | none | **not begun** | the slope and the day that shrinks; the bent giant with 4 FEET and 6 FEET 6; two backs and an elbow. `passageCut`, `workman` and `belzoni` are ready for 64 and 69 |

After these: 75, 76, 90, 128, 129, 135, 138, 139, 147, 150 to 153. 90 is 66 again, 128 and 147 are `slab` without him, 129 and 135 are `levers` with one man more.

**Changed against the design:** 6 is two pictures (the slab from wall to wall; then only fists, bars and the stone), because behind his back nobody saw the stone move. 70 is seen from the side and a little from behind, or the men hide the gap. 72 has a cut at 420.30 between the hand and the soles.
**Seconds a frame** at 640 wide, two drawings at once: 6 .56, 7 .78, 8 .68, 72 1.47 (four bodies, two lights with shadows). At film size nothing of this run has been measured.
Sheets: `film/rough/shots-06-07-08.jpg`, `shots-65-66-67.jpg`, `shots-70-to-73.jpg`; three stills of each in `stills/` (not in git). Points 1, 7 and 9 of "Still wrong" below are older than this table.

## The third run: all of the granite passage and the slab (1 January 2027)

**This table goes before the one of the second run.** Every row of `film/rows_slab.py` is drawn, and was looked at by its maker in movement (clips 480 wide, `studio/jumps.py`). Nobody else has seen them. Nothing was drawn as a whole film. Three stills of each in `stills/`; sheets `film/rough/slab-1.jpg`, `slab-2.jpg`, `slab-3-the-end.jpg`. Nothing in `studio/scene3d/film/` was changed.
New sets: `ending.js` (152, 153), `tells.js` (150 from 957.98, 151), `fairback.js` (end of 151: `fair3.js` with another clock; if `fair3.js` changes, look at it again), `slope.js` (63, 64, 69), `strong.js` (68), `soles.js` (139, 147), `crystal.js` (76), `athan.js` (Athanasi without his shirt), `walkers.js` (men who walk bent double). New cameras: `slab.js` empty 128, waits 147, passby 138, through 75; `levers.js` five 129, turn 135; `foot.js` burn 75, and 90.

| shot | what `jumps.py` names, and why it stays | what is still weak |
|---|---|---|
| 2 | her hand and his fist at the edge of the picture, fast | the camera does not pull back at the end: he weighs the fist and takes it away |
| 4 | 15.29, small | nothing that I know of; the giant's face is dark from the first frame |
| 7 | none | |
| 63 | 350.3 to 350.9 his shadow as he steps into the door; 355.4 to 355.7 the camera turns round (planned) | the slope is felt, not seen |
| 64 | the two white measures as they grow | |
| 65 | 364.6 to 364.9 the workman passes close to the lens with the last stone (planned) | |
| 66 | 373.71, his hand turns | |
| 67 | the hand between pushes; the straw as it comes in | the hand goes back along the straw very fast, .2 s |
| 68 | 391.9, his shadow on the wall | |
| 69, 70, 128, 90, 135, 147, 150 from 958 | none | 69: of the other man's face nothing is seen |
| 71 | 415.21, the quotation comes | he and the small man are close together at 409.2 |
| 72 | 420.04, Belzoni's open hand in the light | |
| 73 | 427.67, his head comes in | his collar hides half the beard |
| 75 | 436.04 two hours in half a second; 438.1 to 439.1 his body before the candle | |
| 76 | the cut | |
| 129 | 801.21, the man is there (planned) | |
| 138 | 861.33, the shirt flies | the scrape on his back is hardly seen |
| 139 | the three cuts; 868.29, the light when his boot goes | |
| 151 | the shadow of his arm | his face is dark when the arm passes before the candle |
| 152 | 972.92, the other hand comes between flame and giant | |
| 153 | the edge of his own shadow on the right wall | |

**Changed against the design.** 68: no stage, because the eleven people stay in the passage; he looks at his own arm, puts both hands under the edge, strains through the drum roll, and at 392.72, when it breaks off, nothing has moved. 75: no dissolve but the two hours themselves in half a second. 76: the rope hangs from a bar over the shaft, and we see him go down it. 150: after his head has left the picture (957.98) he is seen from the side, folded under the roof; then the fish to the end of the line, without .4 s of his face again. 151: our wall is away, so that his arms have room; he sends one arm up and not back. 152: it is the hand that shields the flame that takes the light from Belzoni's face, chin first, eyes last; on "the other one's got the name" his eyes go up to the man. 135: the quotation stands further right, or it covers the face.

**Seconds a frame** at film size (1,600 inside, 1,920 out), one drawing of ours while two other builders drew too, load 6 on 4 cores, so too high: 72 3.7, 151 2.8, 76 2.1, 69 2.1, 153 1.3. At 480 wide, same load: .25 (153) to 1.35 (138), most between .45 and .9.
**For the full render:** the same sets are built again for each shot (up to 35 s for 72, 151, 129); `fairback` builds the whole fair for 1.5 s of film.

## Repairs 1: what the blind reader read wrongly (1 January 2027)

The list is `film/packs/repairs1.md`. All 22 shots were drawn again and looked at by their maker in stills, and in movement where something moves (clips 384 wide, `studio/jumps.py`). No stranger has seen them since. Sheet: `film/rough/repairs-1.jpg`; new stills in `stills/` under the old names. Words, times and `hits.json` are untouched. **For these shots this table goes before every older one.**

| shot | set | what it was | what it is now | `jumps.py`, and why it stays |
|---|---|---|---|---|
| 1 | `fair3` | a black figure with no face; "a circus act waits" | light on his face, a chair that is too small, the heads in front only as high as his boots, feathers bent on the canvas | none |
| 2 | `coin` | a sliver of coin on its edge, a torn cuff | the coin lies flat, head up, while the camera comes near; then the fingers close. Both cuffs have a whole edge | 11: her hand going in and out of the picture, his fingers, the fist leaving; all movement |
| 7 | `slab` | "he waits outside and looks in" | first from the front and close: face, shoulder and hand in the gap, and it stops; cut at 30.56 to the old picture | 1 planned |
| 43 | `tunnel_old` | a doorway coming out of dust | the slab lies crooked and low on broken stones, pick and sandal half under it in the light | 2 small after the cut (244.75, 244.79), the light coming up |
| 44a | `tunnel_old` | the same doorway | the same crooked slab over the man; 44b got nothing but that slab | with 43 |
| 46 | `tunnel_old` | a black patch | a real hole between the stones, strokes of a pick on them; the lamp goes in, shows more stones, and comes out with the dark | 2 small, the lamp entering |
| 67 | `face` | the straw was a stick beside a hand | a straw with ribs and joints between thumb and finger, and it goes up into an empty slot | 45 in 381.0 to 384.7, 1 cut: the three strokes of his hand in and out, blurred by the shutter |
| 68 | `strong` with `stage11` | a man under a slab, and words about eleven people | the stage first: the eleven people on the iron frame, he rises in the drum roll; when it breaks off (393.22) the slab, and nothing moves | 1 small, 1 cut |
| 69 | `slope` | two backs, no faces | seen from the front, both walls in the picture; his elbow comes up, hits the wall, and dust falls | 1 small |
| 79 | `room_empty` | "he is looking for something on the floor" | the camera rises and looks down into it: an open red box sunk in the floor, its rim lit | none |
| 80 | `room_empty` | "it only just fits" | the white outline of the coffin is pushed at the door and overlaps the stone on both sides in red; then the thumb on the red inch | 3 planned, 1 cut |
| 84 | `room_coffin` | a hand on a wall | in front of his fingers stands what looks like a line of handwriting; it is a crack, and it runs off down the wall. Nothing was written there (N58), so there are no letters | none |
| 89b | `tunnel_old` | the same black patch | cold light on the hole and the strokes of the pick | none |
| 91 | `room_coffin` | his face, looking at nothing | the two Arabic lines are on the wall beside him, and his eyes open at "name" | 3 small, his lids and head |
| 92 | `room_copy` | the writing went dark and nobody knew why | Belzoni stands there with the candles and puts his own hand in front of the flame, then takes it away; the copyist sits and writes | 2, the hand in front of the flame |
| 107a | `room_names` | a chain that hung by itself | two men pull it tight, and a rod with black and white feet leans between them | 3 small, sleeve at the edge |
| 129 | `levers` | "they lift the stone and prop it" | the heave stands still at 801.30, the others go dark and Athanasi has the light | 1 planned |
| 139, 147b | `soles` | the bare feet were read as fists | real soles: round heel, arch, ball, short toes | none |
| 147a | `slab` | | the feet only | |
| 148 | `cairo_palm` | a bright spot that looked like a second coin | the wax on the thumb and the pale spots at the fingers are gone; only two coins shine | none |
| 38b | `tunnel_old` | nothing: the second half of 38 was never drawn | after the lamp through a way broken between blocks: pick marks run inward, rubble, grit from 213.4, and black beyond the last stones | none; the cut at 211.6 is planned |
| 98b | `room_names` | nothing: the second half of 98 was never drawn | his line of 97, near on "2. Mar. 1818." in the middle of the frame; the candle's light sinks away to the lower left from 604.1. 98a shows no written date, so the date stands where its black door stood | none; the cut at 600.3 is planned |
| 151 | `tells` | two listeners and no story | he draws the three rooms on the wall in chalk, and the doors light up at "all the rooms" | 13 small, his arm and the lines |
| 152 | `ending` | "somebody passes a candle" | the candle stands by his face, a hand takes it away, and his face goes black | none |

**Changed against the design, for the producer.** 7 has a cut. 68 has the stage again, which an earlier run had left out: a stranger said "a man lifts a stone" and the eleven people were lost. It comes from Grimaldi's memoirs (`sources.md`, T5), so `titles.py` no longer says AS BELZONI TELLS IT over it (that label now ends at 389.10 and comes back at 393.22). 69 is seen from the front. 84 shows no carved signs. 89b shows strokes of a pick and not Othman's name: no source says his name was cut there. 92: Belzoni is in the picture. 107a: the two men have no names, and the label stays as it was. 151: no listeners; the chalk lines are ours.
**For the render.** 68 builds a stage with fifteen people besides the slab. `fair3.js` only got the word `export` before `giant`; `stage11.js` uses him, so look at 68 when `fair3.js` changes.
**Still weak.** 2: for four frames (6.9 to 7.05) the skin between the closing fingers stands up in folds. 107a: the two men are plain and say nothing. 84: one has to know that it is a crack; it runs away in the last second only. 89b: dark and short. The stills of 147 and 139 show that the boots still look like planks with nails.

| skill or rule | shot | what it changed |
|---|---|---|
| film-build, B9 (a second failure wants another method) | 139, 147 | the soles are made as soles, no longer as a hand-like block |
| object-reasoning, the visible chain | 107a, 67 | whatever is held has somebody who holds it |
| animation-principles, one thing at a time | 2, 129 | the coin lies still before the fingers move; the heave stands still before the light picks one man |
| director, one reading for each picture | 68, 92 | the cause is in the picture, not only what follows from it |
| lesson 29 | 2, 67, 92 | judged from clips, not from stills alone |


## Next command

The rows of `screening.md` under Must fix. Redraw a shot with `render.js`, put it into its part with `splice.sh`, join with `assemble.sh`. The parts (f00 to f24, 40 s each) are only on the machine of 1 January 2027.

## How to draw one again

1. `export NODE_PATH=$(npm root -g)`. `$VOICE` is the folder with `timing.json` of the recording v7.
2. `python scripts/06-pyramid-door/film/shots.py $VOICE $DATA <shot> ...` writes `$DATA/timing.json` with only these shots in it (2, 4, 5, 6, 132, 133x, 150; the table `SHOTS` grows with the film) and copies `film/hits.json` to `sets/hits.js`.
3. `node studio/scene3d/film/render.js $DATA out.mp4 --from 21.5833 --to 40.625 --sets scripts/06-pyramid-door/film/sets --threeDir studio/scene3d/node_modules/three` (or `--stills 25,28.5`). Times are seconds of the film. `--look lit=1` on `slab` and `far` switches the lights on, to see the cloth.
   For a whole render: `EXTRA="--sets scripts/06-pyramid-door/film/sets" bash studio/scene3d/film/render_all.sh ...`.
4. Sound: `ffmpeg -i out.mp4 -ss 21.5833 -i master.wav -map 0:v -map 1:a -c:v copy -c:a aac -shortest clip.mp4`.
5. After a new recording: `mouth.py` again (its first lines say how), then `shots.py`.

**Contacts come from `film/hits.json`,** never from `design.md` or `words.json`. The sets read them by name (`HIT["6 second heave"]`); `slab.js` bends all its keys to them with `warp`. To move a contact, change `score.py`, run it, run `shots.py`.

## What there is now

**For every film, in `studio/scene3d/film/`:**
- `rig.js`: `track` (a value over time; `"hit"` arrives at full speed and stops dead), `build` and `solve` (a man as numbers: bones keep their length, hands and feet stay where they are planted), `sprung` and `warp`, and **`skin`**: a surface found once and carried. Each frame it is moved by the bones, laid on the true shape of the new pose, crumpled (cloth keeps the length of its threads, so it folds where a joint shortens it and goes flat where it is pulled), and pushed back by floor and stone.
- `fingers.js`: `skinHand`, a hand that opens, shuts and is pressed by what lies on it; `pinch`, thumb and first finger that really meet on something.
- `live.js`: `liveHead`, eyes, lids, brows, neck, jaw, lips, teeth; beard and moustache go with the jaw.
- `clay.js`, `palm.js`, `face1818.js`, `folk1818.js` and the two surfaces `granite` and `lime` moved here from `film/new/`. A set whose name `film.js` does not know is taken as `<name>.js`; `render.js --sets <folder>` looks for it there first.
- The two older films draw the same: three stills of each, before and after, not one pixel different.

**For this film:** `film/sets/`: `people.js` (Belzoni and Argian: what each is made of, one place), `granite.js` (passage, slab, stones, oil lamp), `slab.js` (camera `gap`), `far.js`, `coin.js`, `fair.js` (cameras `pile` and `giza`), `talk.js` (a bare corner, only for the proof), `mouths.js` and `hits.js` (written by tools). In `film/`: `shots.py`, `mouth.py`.

## Still wrong, and what I changed

1. **Shots 6 and 7.** Of the second man there is a sleeve and a fist; the second lever is not there. Of the man beyond the slab there is a hand and a forearm, nothing follows it when it goes; his back and soles belong in the slit. Belzoni's bar is hardly seen behind his body. His cuffs and collar are quick work.
   *Changed against the design:* the camera begins .75 m further back and comes to its place by 28.8, or he fills the picture with his back; from then on it is `gap` as designed, and that is the frame to return to. His lamp stands on the floor at the right-hand wall, where we see it, and not behind him on the left: from there he throws his own shadow over the slab the moment he leans aside.
2. **Shot 150.** The camera cannot be still from the first frame: from .80 m high the floor is out of the picture. It follows the flame up from the floor to his face and rests from 954.95. He leaves the picture by coming forward over us, because the roof allows him 11 cm. A thin crease at his waist cuts through itself while he sits. Sleeve ends are plain.
3. **Shot 2.** Only 5.4 to 7.75 is drawn; the camera pulling back, 6.9 to 8.5, waits for the giant of shot 3. For four frames (6.9 to 7.05) the skin between two fingers is sharper than skin is.
4. **The interpreter's face** is a puppet's when it is large: long jaw, hard cheeks. The mouth is not the trouble. He must be sculpted again before 131, 133 and 134. The rule he was drawn by (V16) is not met yet. If a second sculpting fails: 131 over his shoulder, with the giant's mouth moving at his ear and only his cheek and brow turned to us; 133 as designed, full figures, where his head is an eighth of the picture. No other shot needs a mouth nearer than that: 151 and 119 are seen from two metres and more.
5. **A lid that is shut** shows a ring round the ball. In a blink of two frames nobody sees it; at 820.9, where Belzoni shuts his eyes with satisfaction, it can be seen at full size.
6. **Shot 4.** The five men on the giant are still statues that sway by a finger's breadth: they must be made with `rig.js` for shot 3, the climb. The pyramid after the cut is the first blockout, not finished stone.
7. **No on-screen type** is made yet: LONDON, 1803, the empty plate, ARGIAN, captions at 30 px, the account captions.
8. **Line 167 moves a mouth** that `sound.md` (point 8) does not know of. Belzoni forms the narrator's own words, on time. No second voice is wanted there; the sound-director should know.
9. **Law 1 at the fair:** in the lit half of shot 4 the giant's face can be made out at full size. It should be darker before line 17.

10. **When Argian leans forward (957.1) his own head takes the light from the hand on the wall** in two frames. It is a true shadow, but it takes the hand away while he pushes. A little more light on the wall, or the candle further forward.

## Shots

The film as joined on 1 January 2027. The makers looked at every shot in movement; what they saw and changed stands in the file named in the last column. The producer then looked at all 25 parts as sheets, one frame every two seconds or so, and at the 48 largest jumps frame by frame.

| shot | seconds | set | what was seen and changed |
|---|---|---|---|
| 1 | 0.0 to 3.2 | `fair3` | `build-notes-cairo.md`, `build-notes.md` |
| 2 | 3.2 to 8.5 | `coin` | `build-notes-books.md`, `build-notes.md` |
| 3 | 8.5 to 14.9 | `fair3` | `build-notes-books.md`, `build-notes-cairo.md`, `build-notes.md` |
| 4 | 14.9 to 17.3 | `fair` | `build-notes.md` |
| 5 | 17.3 to 21.6 | `giza` | `build-notes-giza.md`, `build-notes.md` |
| 6 | 21.6 to 28.7 | `lift` | `build-notes.md` |
| 7 | 28.7 to 40.6 | `slab` | `build-notes.md` |
| 8 | 40.6 to 46.2 | `knees` | `build-notes.md` |
| 9 | 46.2 to 49.9 | `cairo_day` | `build-notes-books.md`, `build-notes-cairo.md` |
| 10 | 49.9 to 58.8 | `cairo_day` | `build-notes-cairo.md` |
| 11 | 58.8 to 61.6 | `cairo_day` | `build-notes-cairo.md` |
| 12 | 61.6 to 67.2 | `cairo_day`, `cairo_snow` | `build-notes-cairo.md` |
| 13 | 67.2 to 69.5 | `cairo_day` | `build-notes-books.md`, `build-notes-cairo.md` |
| 14 | 69.5 to 74.4 | `cairo_face` | `build-notes-cairo.md` |
| 15 | 74.4 to 79.3 | `river` | `build-notes-cairo.md` |
| 16 | 79.3 to 87.1 | `cairo_night` | `build-notes-cairo.md` |
| 17 | 87.1 to 96.2 | `giza` | `build-notes-giza.md` |
| 18 | 96.2 to 101.9 | `giza` | `build-notes-giza.md` |
| 19 | 101.9 to 107.0 | `giza` | `build-notes-giza.md` |
| 20 | 107.0 to 113.5 | `books` | `build-notes-books.md` |
| 21 | 113.5 to 116.8 | `books` | `build-notes-books.md` |
| 22 | 116.8 to 121.3 | `cairo_palm` | `build-notes-cairo.md` |
| 23 | 121.3 to 127.4 | `giza` | `build-notes-giza.md` |
| 24 | 127.4 to 135.3 | `river` | `build-notes-cairo.md` |
| 25 | 135.3 to 138.6 | `river` | `build-notes-cairo.md` |
| 26 | 138.6 to 145.9 | `river` | `build-notes-cairo.md` |
| 27 | 145.9 to 152.8 | `giza` | `build-notes-giza.md` |
| 28 | 152.8 to 157.6 | `giza` | `build-notes-giza.md` |
| 29 | 157.6 to 165.1 | `cairo_deputy` | `build-notes-cairo.md`, `build-notes.md` |
| 30 | 165.1 to 167.2 | `giza` | `build-notes-giza.md` |
| 31 | 167.2 to 172.7 | `giza` | `build-notes-giza.md` |
| 32 | 172.7 to 179.1 | `cairo_palm` | `build-notes-cairo.md` |
| 33 | 179.1 to 183.3 | `giza` | `build-notes-giza.md`, `build-notes.md` |
| 34 | 183.3 to 189.0 | `giza` | `build-notes-giza.md` |
| 35 | 189.0 to 194.7 | `giza` | `build-notes-giza.md` |
| 36 | 194.7 to 198.1 | `giza` | `build-notes-giza.md` |
| 37 | 198.1 to 203.5 | `giza` | `build-notes-giza.md` |
| 38 | 203.5 to 215.9 | `giza`, `tunnel_old` | `build-notes-giza.md`, `build-notes.md` |
| 39 | 215.9 to 220.3 | `books` | `build-notes-books.md` |
| 40 | 220.3 to 227.9 | `giza`, `books` | `build-notes-books.md`, `build-notes-giza.md` |
| 41 | 227.9 to 234.5 | `tunnel_old` | `build-notes-books.md`, `build-notes-room.md` |
| 42 | 234.5 to 237.3 | `tunnel_old` | `build-notes-room.md` |
| 43 | 237.3 to 244.4 | `tunnel_old` | `build-notes-room.md`, `build-notes.md` |
| 44 | 244.4 to 252.2 | `tunnel_old` | `build-notes-room.md`, `build-notes.md` |
| 45 | 252.2 to 259.8 | `drawing` | `build-notes-books.md` |
| 46 | 259.8 to 263.7 | `tunnel_old` | `build-notes-room.md`, `build-notes.md` |
| 47 | 263.7 to 269.6 | `giza` | `build-notes-giza.md` |
| 48 | 269.6 to 276.0 | `giza` | `build-notes-giza.md` |
| 49 | 276.0 to 278.8 | `giza` | `build-notes-giza.md` |
| 50 | 278.8 to 283.7 | `giza` | `build-notes-giza.md` |
| 51 | 283.7 to 290.3 | `giza` | `build-notes-giza.md` |
| 52 | 290.3 to 295.5 | `giza` | `build-notes-giza.md` |
| 53 | 295.5 to 297.9 | `giza` | `build-notes-giza.md` |
| 54 | 297.9 to 301.0 | `giza` | `build-notes-giza.md` |
| 55 | 301.0 to 307.8 | `giza` | `build-notes-giza.md` |
| 56 | 307.8 to 312.4 | `giza` | `build-notes-giza.md` |
| 57 | 312.4 to 324.1 | `giza` | `build-notes-giza.md` |
| 58 | 324.1 to 329.6 | `giza` | `build-notes-giza.md` |
| 59 | 329.6 to 339.2 | `giza` | `build-notes-giza.md` |
| 60 | 339.2 to 341.4 | `giza` | `build-notes-giza.md` |
| 61 | 341.4 to 345.8 | `giza` | `build-notes-giza.md` |
| 62 | 345.8 to 349.5 | `giza` | `build-notes-giza.md` |
| 63 | 349.5 to 357.5 | `slope` | `build-notes.md` |
| 64 | 357.5 to 360.6 | `slope` | `build-notes.md` |
| 65 | 360.6 to 371.3 | `face` | `build-notes.md` |
| 66 | 371.3 to 377.4 | `foot` | `build-notes.md` |
| 67 | 377.4 to 389.1 | `face` | `build-notes.md` |
| 68 | 389.1 to 394.1 | `strong` | `build-notes.md` |
| 69 | 394.1 to 399.8 | `slope` | `build-notes.md` |
| 70 | 399.8 to 406.0 | `levers` | `build-notes.md` |
| 71 | 406.0 to 418.3 | `slab`, `after` | `build-notes.md` |
| 72 | 418.3 to 426.7 | `after` | `build-notes.md` |
| 73 | 426.7 to 430.0 | `foot` | `build-notes.md` |
| 74 | 430.0 to 433.7 | `books` | `build-notes-books.md` |
| 75 | 433.7 to 439.3 | `foot`, `slab` | `build-notes.md` |
| 76 | 439.3 to 446.8 | `crystal` | `build-notes.md` |
| 77 | 446.8 to 452.6 | `room_empty` | `build-notes-room.md` |
| 78 | 452.6 to 459.5 | `room_empty` | `build-notes-room.md` |
| 79 | 459.5 to 466.0 | `room_empty` | `build-notes-room.md`, `build-notes.md` |
| 80 | 466.0 to 477.4 | `room_empty` | `build-notes-room.md`, `build-notes.md` |
| 81 | 477.4 to 487.2 | `drawing` | `build-notes-books.md` |
| 82 | 487.2 to 494.1 | `drawing` | `build-notes-books.md` |
| 83 | 494.1 to 501.4 | `room_coffin` | `build-notes-room.md` |
| 84 | 501.4 to 507.9 | `room_coffin` | `build-notes-room.md`, `build-notes.md` |
| 85 | 507.9 to 513.5 | `room_coffin` | `build-notes-room.md` |
| 86 | 513.5 to 518.7 | `room_coffin` | `build-notes-room.md` |
| 87 | 518.7 to 525.1 | `room_wall` | `build-notes-room.md` |
| 88 | 525.1 to 534.6 | `room_wall` | `build-notes-room.md` |
| 89 | 534.6 to 543.5 | `room_wall`, `tunnel_old` | `build-notes-room.md`, `build-notes.md` |
| 90 | 543.5 to 548.6 | `foot` | `build-notes.md` |
| 91 | 548.6 to 557.2 | `room_coffin` | `build-notes-room.md`, `build-notes.md` |
| 92 | 557.2 to 562.5 | `room_copy` | `build-notes-room.md`, `build-notes.md` |
| 93 | 562.5 to 570.2 | `room_copy` | `build-notes-books.md`, `build-notes-room.md` |
| 94 | 570.2 to 574.5 | `room_copy` | `build-notes-room.md` |
| 95 | 574.5 to 579.0 | `cairo_night` | `build-notes-cairo.md` |
| 96 | 579.0 to 588.7 | `cairo_night` | `build-notes-cairo.md` |
| 97 | 588.7 to 599.0 | `room_names` | `build-notes-room.md` |
| 98 | 599.0 to 605.5 | `giza`, `room_names` | `build-notes-giza.md`, `build-notes.md` |
| 99 | 605.5 to 614.1 | `room_names` | `build-notes-room.md` |
| 100 | 614.1 to 620.0 | `room_coffin` | `build-notes-room.md` |
| 101 | 620.0 to 626.8 | `books` | `build-notes-books.md` |
| 102 | 626.8 to 636.4 | `books` | `build-notes-books.md` |
| 103 | 636.4 to 644.2 | `books` | `build-notes-books.md` |
| 104 | 644.2 to 654.0 | `books` | `build-notes-books.md` |
| 105 | 654.0 to 661.5 | `room_names` | `build-notes-room.md` |
| 106 | 661.5 to 668.7 | `room_names` | `build-notes-room.md` |
| 107 | 668.7 to 676.0 | `room_names` | `build-notes-room.md`, `build-notes.md` |
| 108 | 676.0 to 680.3 | `room_names` | `build-notes-room.md` |
| 109 | 680.3 to 685.9 | `books` | `build-notes-books.md` |
| 110 | 685.9 to 688.8 | `books` | `build-notes-books.md` |
| 111 | 688.8 to 696.9 | `books` | `build-notes-books.md` |
| 112 | 696.9 to 701.9 | `books` | `build-notes-books.md` |
| 113 | 701.9 to 707.1 | `books` | `build-notes-books.md` |
| 114 | 707.1 to 711.7 | `books` | `build-notes-books.md` |
| 115 | 711.7 to 719.4 | `books` | `build-notes-books.md` |
| 116 | 719.4 to 726.3 | `sand` | `build-notes-cairo.md` |
| 117 | 726.3 to 733.2 | `sand` | `build-notes-cairo.md` |
| 118 | 733.2 to 741.5 | `sand`, `cairo_palm` | `build-notes-cairo.md` |
| 119 | 741.5 to 743.6 | `sand` | `build-notes-cairo.md` |
| 120 | 743.6 to 752.6 | `sand` | `build-notes-cairo.md` |
| 121 | 752.6 to 760.9 | `sand` | `build-notes-cairo.md` |
| 122 | 760.9 to 767.2 | `books` | `build-notes-books.md` |
| 123 | 767.2 to 770.2 | `sand` | `build-notes-cairo.md` |
| 124 | 770.2 to 779.8 | `books` | `build-notes-books.md` |
| 125 | 779.8 to 785.5 | `books` | `build-notes-books.md` |
| 126 | 785.5 to 790.3 | `books` | `build-notes-books.md` |
| 127 | 790.3 to 796.1 | `river` | `build-notes-cairo.md` |
| 128 | 796.1 to 799.0 | `slab` | `build-notes.md` |
| 129 | 799.0 to 802.9 | `levers` | `build-notes.md` |
| 130 | 802.9 to 813.9 | `cairo_deputy` | `build-notes-cairo.md` |
| 131 | 813.9 to 817.2 | `cairo_deputy` | `build-notes-cairo.md` |
| 132 | 817.2 to 822.0 | `cairo_deputy` | `build-notes-cairo.md`, `build-notes.md` |
| 133 | 822.0 to 830.2 | `cairo_deputy` | `build-notes-cairo.md`, `build-notes.md` |
| 134 | 830.2 to 833.1 | `cairo_deputy` | `build-notes-cairo.md` |
| 135 | 833.1 to 837.4 | `levers` | `build-notes.md` |
| 136 | 837.4 to 850.9 | `books` | `build-notes-books.md` |
| 137 | 850.9 to 857.6 | `giza` | `build-notes-giza.md` |
| 138 | 857.6 to 866.1 | `slab` | `build-notes.md` |
| 139 | 866.1 to 868.9 | `soles` | `build-notes.md` |
| 140 | 868.9 to 875.7 | `books` | `build-notes-books.md` |
| 141 | 875.7 to 887.2 | `books` | `build-notes-books.md` |
| 142 | 887.2 to 901.5 | `tunnel_old` | `build-notes-books.md`, `build-notes-room.md` |
| 143 | 901.5 to 909.7 | `books` | `build-notes-books.md` |
| 144 | 909.7 to 918.8 | `giza` | `build-notes-giza.md` |
| 145 | 918.8 to 927.5 | `books` | `build-notes-books.md` |
| 146 | 927.5 to 932.2 | `books` | `build-notes-books.md` |
| 147 | 932.2 to 940.1 | `slab`, `soles` | `build-notes.md` |
| 148 | 940.1 to 942.9 | `cairo_palm` | `build-notes-cairo.md`, `build-notes.md` |
| 149 | 942.9 to 952.6 | `books` | `build-notes-books.md` |
| 150 | 952.6 to 962.8 | `far`, `tells` | `build-notes.md` |
| 151 | 962.8 to 968.2 | `tells`, `fairback` | `build-notes.md` |
| 152 | 968.2 to 976.1 | `ending` | `build-notes.md` |
| 153 | 976.1 to 981.9 | `ending` | `build-notes.md` |

## The proofs, as they stood on 28 December 2026

Only what has been drawn. The other shots of the design have no row, because nobody has drawn them.

| shot | set | new or reused | seen at full size and in motion: what I saw | changed because of it |
|---|---|---|---|---|
| 2, to 7.75 | `coin` | new, from `coinB.js` | A thread of skin between her thumb and finger when they opened; the coin was a white button; the coin still lay there when the hand was shut; her hand covered RECONSTRUCTION | Her hand is found open and closed on the coin, not the other way round; dark in the hollows of the coin, so that the head is seen; the fist closes further; she comes from the right, below the caption |
| 4 | `fair` | new crowd, pile from `fairB.js` | A raised hat broke the outline; a stage floor cut the heads off; the faces glowed red in the dark; light beside the giant's legs | Only hats inside the triangle go up; no floor, a black bench at the lowest edge; skin goes to a tenth on the word; two people with their arms up stand before the light. Outline off by .8 percent on average, 2.7 at worst |
| 5, first second | `fair`, cam `giza` | the designer's blockout | The point and the sides fit | nothing yet |
| 6 and 7, the proof of the first run, drawn again since | `slab` | new, from `gapA.js` | The sash came through the coat; hand and light hidden behind the sleeve; the tall stone was suddenly there (27.2); the second man's fist went out like a lamp (28.17); the candle appeared (30.6); the wall was brighter than the flame | Coat and sash are one surface; the arm lies nearly straight, so that the hand is seen reaching; the stones stand ready from the start and a fist shoves them; it leaves the picture before it goes; the candle comes from far off under the edge; that wall is matt |
| 132, 133 | `talk` | new, only for the proof | Ten single teeth like pegs; hair through the cap; the interpreter's eyes stared | One row of teeth, the upper one shown; hair only below the cap; lids at rest |
| 150, to 957.9 | `far` | new, from `argB.js` | The lap was a box, then a dome; lace at the sleeve ends; scales at the edge of the light; the candle's hand hung in the air beside his knee | The cloth hangs from thigh to thigh; the sleeve is a tube with a wall; a closed skin throws its shadow from its far side; the hand lies on the thigh |

## Measured

**What a frame costs,** 28 December 2026, 1,600 wide inside and 1,920 out, this machine with nothing else on it, frames 2 to 20 of a run:

| | one drawing alone | four at once, each |
|---|---|---|
| Belzoni goes down (28.0) | 1.68 s | 1.80 s |
| he lies, the candle moves (33.0) | 1.88 s | 2.01 s |
| Argian (955.0) | 1.76 s | 1.87 s |
| the coin, two hands (5.6) | 1.35 s | 1.46 s |
| Belzoni talks (819.0) | 1.43 s | 1.51 s |
| the crowd gets up (15.2) | 1.68 s | 1.78 s |
| the pyramid (17.6) | .29 s | .35 s |

- **The limit of 1.5 s is not met by the two bodies in the passage.** Of 1.9 s, the carrying is .14 (Belzoni, 99,000 points, wool that crumples), the shadows about .4, the lens blur .3. Before I took 200,000 faces out of the shadows it was .15 more. What would help next: a coarse coat that throws the shadow of the fine one.
- Building a set: 8 s with one man, 5 the coin, 20 to 30 the fair.
- **The whole film: about 2 hours 20 minutes with four processes,** and ten minutes for building the sets, against 100 minutes in the order. Seconds of film by set, times 24, times what a frame costs: giza 202 x 1.0, slab 183 x 1.95, books 179 x .8, room 156 x 1.55, cairo 92 x 2.0, sand 45 x 1.6, tunnel 42 x 1.6, river 29 x 1.6, drawing 24 x .5, palm 15 x 1.46, fair 12 x 1.78 = 32,800 s of drawing, by four. Only slab, palm, fair and one man in a room are measured; the rest is judged by them and by the two older films.
- `--probe`: nothing in 2, 4, 5, 132, 133, 150. In 6 and 7 the second man's arm and the candle come and go, each of them out of the picture.
- **`--probe` cannot see a carried skin or a shadow,** because it follows objects. So there is `studio/jumps.py`, which looks at the finished frames in small blocks. In 6 and 7 it names 25.96 (the fist comes into the picture) and 28.17 (its shadow leaves the stone); in 2 only the edges of her fast hand; in 4 the cut; in 150 the shadow on the hand (957.12) and a fold in the armpit that jumps by a finger's breadth when the arm starts (956.33). The last one is not planned.

**The joined film, 1 January 2027.** 23,566 pictures, 16:21.9, 24 a second; upload copy 889 MB, phone copy 168 MB. Loudness -14.1 LUFS, peak -0.7 dB, range 5.1. Cuts about 341, median shot 2.2 s. Drawing took .9 to 3.1 s a picture with four at once.
`jumps.py` on all 25 parts: 618 places in 124 moments. The 48 largest were looked at frame by frame: cuts, or quick movements that were planned (page turns, hatchets, the pistol, whip pans, a time-lapse at 436 s where the stones change). The 76 smaller ones were not opened. Nothing unplanned was found.

Jumps: 0
Open: 0

## Repairs after the first screening (A)
Three shots from "Must fix" in `screening.md`. The patches are drawn at full size and NOT spliced yet: `$D/patch/`, D = the folder of the full render.

| Shot | Patch | First frame, number of frames | What was wrong | What it is now | Still weak |
|---|---|---|---|---|---|
| 72 | `s72.mp4` | 10040, 202 (10040 is the last frame of 71, drawn again the same) | the fist a glowing stump, the other hand on the wrist, the candle jumped | `after.js`: a longer candle held low in his left hand, flame well above both hands, a soft light from our side; the thin hand closes on the wax above his (419.14 to 419.36), both hold it (to 419.70), his fingers open, his hand goes back, the candle goes on with the thin hand | the join of the thin hand and its forearm shows as a faint edge; both hold it for a third of a second only, the words leave no more |
| 75a | `s75a.mp4` | 10410, 78 | the stones went black, with glowing slits and holes | `foot.js`, `burning()` only: one solid stone each side; in the time-lapse two flat ones of the same kind slide in on top of it, one at each heave | the two on the right are half under the label; the chipped edge of the slab has its old dark ovals |
| 118b | `s118b.mp4` | 17729, 68 | plaster crust, coins sunk in, two ghost coins | `cairo_palm.js`, `owed()` only: the sand is gone, two coins lie on bare skin with a shadow, two faint round marks where the others should be; the counting hand leaves the picture at 741.3 | the round marks are faint on a phone; the counting finger tells it, not the marks |

Other shots from the same files, one still each beside the joined film: 22, 32, 66, 71, 73, 113, 148 look the same. Rounding the end of a beat (`round(s*24)`) would have left one old frame of 72 and of 118b in the film: take the numbers above.

## The second cut: what changed (1 January 2027)
- **Redrawn:** 35, 43, 44a, 44b, 72, 75a, 111 (now 111a and 111b), 118b, 142a. Tables: (A) above, (B) in `build-notes-giza.md`.
- **One sentence is out of the finished film**, though `script.md` still has it: "So before we go and ask who had that candle, turn back to an earlier page." The first critic found it postponed the answer. `score.py ... --mute 714.1 719.3` keeps every measurement and silences those words; shot 115 was drawn again without their caption; then 80 frames of turning pages (17144 to 17223) became 16, and the same 64 frames (715.0 to 717.667 s) came out of the master with a quarter-second crossfade. **Every time after 11:55 is 2.67 s earlier than in `timing.json`.** The captions file is shifted the same way.
- **Checked:** 23,502 frames, 979.25 s, -14.1 LUFS, peak -0.6 dB. `jumps.py` on the seven changed parts: what it marks inside the new shots is axe blows, turning pages, name plates and the stones sliding in.

## Repairs after the second screening (A)
Four shots from "Must fix" in `screening.md`, second cut. The patches are drawn at full size and NOT spliced yet: `$D/patch3/`, D = the folder of the full render.

| Shot | Patch | First frame, number of frames | What was wrong | What it is now | Still weak |
|---|---|---|---|---|---|
| 37 | `s37.mp4` | 4754, 131 | the forearm folded back from a stump of an elbow; the rock cut his cap into a wedge with two white threads | `giza_s2.js`, shot `ARM` only: the arm is straight and already in the hole at the first frame, and goes in to the shoulder on "get his arm into it"; he stands beside his arm, head and cap whole and clear of the rock; the camera of the middle part is more frontal. The stick part is as it was | the hole itself is hidden behind the sleeve, and from 199.6 the end of the sleeve meets the rock with a ragged edge; the two light seams are still in the rock, now beside his head |
| 69 | `s69.mp4` | 9460, 135 | Belzoni's near arm a loose piece between them, his empty fist jumped to his chest | `slope.js`, `wedged()` only: both men's arms hang straight and whole from the shoulder, pinned between the other man and the wall; they shove together at 395.35, the bare one at 397.05, Belzoni's outer shoulder turns up into the granite at 398.55 (the sound that is there); everything comes back | the movements are small, a few centimetres, on purpose; Belzoni's sleeve and coat are the same dark blue, so his near arm shows only by its edge |
| 71b | `s71b.mp4` | 9819, 222 (the last one is 10040; the old patch of 72 also began with it, showing the OLD pose of 71: take all 222 from here) | nine seconds with almost no movement | `after.js`, cam `still` only: from 413.55 he goes down on his hands, head and shoulder in under the edge, sticks on "bulk" (415.90), strains, backs out at 416.75 and is up in the body pose of 72 by 418.15; the two behind lean in and start as he sticks, the man at the gap leans aside | we do not see his face; no sound belongs to his sticking; in 72 he has a candle in his left hand that 71b does not show him take |
| 26 | `s26.mp4` | 3327, 174 | a big left fist without a sleeve held nothing | `river.js`, `letter()` only: the left hand opens and shuts the letter, leaves the picture by 141 and does not come back | the picture is quieter between 141 and 143.5; on its way out (140.5 to 141) the left hand shows no sleeve, the cuff is under the edge; while the letter turns (143.5 to 143.8) two fingertips of the right hand show apart from it, as before |

Other shots from the same files, one still each beside the joined second cut (72 two and one): 15, 24, 25, 33, 35, 36, 63, 64, 72, 127 look the same. Shot 34 was not compared. `jumps.py` on the four: the two planned cuts in 37; in 69 the tremor of the shoving, one or two pixels; in 71b the title coming on and one faint mark; in 26 the folding letter, as in the second cut.

## The third cut: what changed (1 January 2027)
- **Redrawn:** 26, 37, 44a, 66, 69, 71b, 100, 111a, 152, 153.
- **The Italian's payoff is out** (script lines "One man might have settled it" to "says Salt"; the second critic wanted to leave there): frames 21930 to 22258 of the picture, and the same 329 frames (13.71 s) from 913.5 s of the sound, in the silence before the line. "Where Belzoni was standing at noon, we can't settle." now runs into "Which leaves Athanasi."
- **Film time = timing.json time, minus 2.67 s after 715, minus 16.38 s after 927.5.**

## Repairs after the third screening (A)
Four rows from "Must fix" in `screening.md`, third cut. The patches are drawn at full size and NOT spliced by this builder: `$D/patch4/`, D = the folder of the full render. Frame numbers are those of `timing.json` (time x 24), before the two cuts of the film.

| Shot | Patch | First frame, number of frames | What was wrong | What it is now | Still weak |
|---|---|---|---|---|---|
| 118a | `s118a.mp4` | 17597, 132 | two fists with candles beside the three sailors, with nobody on them | `sand_men.js`, `up()` only: the two men behind (boy, shy), their candles, blades and lights are out; the three in front are as they were. Two small candles of the crowd, which stood alone at the lower right edge at the end, sink out of the picture from 736.9 (the first patch had sunk only one; drawn again) | the crowd behind is only seen for the first three seconds |
| 131 | `s131.mp4` | 19535, 78 | the deputy a purple lump without a head, a hole in his sleeve | `cairo_deputy.js`, `ear()` only: he sits on his bench as in 130, with both hands and his beads, sleeves closed; the camera is a little wider and further right. Belzoni, interpreter and deputy are all in the frame; he lifts his eyes when the interpreter turns to him | the giant's whisper is a little smaller on a phone than before |
| 107a | `s107a.mp4` | 16049, 105 | the two surveyors had one face | `room_names.js`, `bare()`: the man on the right has his own head (`chainman`), black hair and beard, a brown hat and a dark coat | the back of his hair is rough at full size. 107b shows no man and is as it was |
| 105, 106a | `s105.mp4`, `s106a.mp4` | 15697, 179; 15876, 99 | the names were loose letters | new `room_hands.js`: our own stroke letters write plain first names and years from 1819 to 1832, each with another slant, width, pen and shake, no two laid over each other; between them only tallies, rubbed waves and wiped places. Belzoni's line is the same tracing, in the same place | the hands are still cousins: one alphabet, bent in many ways |

Other shots from the same files, one still each beside the joined third cut: 1, 4, 15, 24, 29, 38a, 40a, 48a, 78, 84, 88, 93, 97, 98b, 99, 106b, 107b, 108, 111b, 119, 120, 121, 123, 127, 130, 132, 133, 134 look the same. `tunnel_old.js` loads `room_kit.js` too; the other builder was changing it, so its shots were not compared here.

## Rules used

| skill or rule | shot | what it changed |
|---|---|---|
| film-build, "hardest shot first" and B4 | 2, 4, 6, 7, 132, 150 | The four movements before any set. The speed was measured alone and with four at once before a time was promised |
| film-build, B9 | 150, the lap | Two repairs of the same shape failed; the third was another method, cloth from thigh to thigh |
| film-build, B6 and B2 | 6, 7, 150 | Two cameras differ from the design, each for a reason that can be measured; the numbers of the gap and every spoken time stand |
| animation-principles, "anticipation and follow-through sell physical motion" | 4, 6, 7 | Everybody in the crowd leans forward before he rises; Belzoni goes up before each heave; coat and head arrive later than the shoulder that stops |
| object-reasoning, "trace the visible chain from torso through every supporting or moving part" | 6, 7, 150 | A body is a chain of bones that keep their length, with hands and feet that stay where they are planted |
| director, "Hits land on the exact frame of contact" | 2, 4, 6, 7, 132, 150 | The sets read their contacts from the sound's own list |
| lesson 29 | 2 | The coin was judged from a strip of single frames: the thread of skin and the peg teeth were in no still |
| lesson 33 | 2, 6 | The second man's arm has a sleeve and leaves the picture; before that it was a stump |
| V16 | 131 to 134 | The interpreter's face is reported as not good enough, though his mouth works |

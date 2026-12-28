# Build notes: He Found the Pyramid's Door. He Couldn't Fit

Script: e194e3e6b5fd
Film: not joined yet

**Where this stands (28 December 2026).** This is not the build. It is the proof of the four movements that could sink the film, before any set is made. All four are drawn at film size, with the finished sound under them, and looked at frame by frame by their maker only. Nobody else has seen them.

| proof | verdict | contact sheet in `film/rough/` | the clip |
|---|---|---|---|
| 1a. Belzoni goes down into the gap and stops at the stone (shots 6 and 7) | **works** | `proof-1a-belzoni-goes-down.jpg` | `proof1a-belzoni.mp4`, 19.0 s |
| 1b. Argian sets down the candle, lifts it, turns his head, gets up (shot 150) | **works** | `proof-1b-argian-and-the-candle.jpg` | `proof1b-argian.mp4`, 5.3 s |
| 2. The coin into the palm (shot 2) | **works** | `proof-2-the-coin.jpg` | `proof2-coin.mp4`, 2.3 s |
| 3. A mouth that talks (shot 132, line 167; and the interpreter, line 168) | **works for Belzoni**; for the interpreter the mouth works at the size of shots 131 and 133, his face is not good enough for any closer | `proof-3-a-mouth-that-talks.jpg` | `proof3-mouth.mp4`, 10.3 s |
| 4. The crowd gets up into the pyramid, up to the cut (shot 4) | **works** | `proof-4-the-crowd-gets-up.jpg` | `proof4-crowd.mp4`, 3.9 s |

The clips are in the scratch folder `build6/clips/` and will vanish with this machine. "How to draw one again" makes them in a few minutes.

## The second run: shots 1 to 8 and 63 to 73, and all type (28 December 2026, in work)

- **`film/rows_slab.py`** holds the rows of these shots, `film/rows_giza.py` those of the other builder; `shots.py` reads every `rows_*.py`. A camera may be a list `[(camera, from), ...]` where a shot has cuts in it.
- **`film/titles.py`**: every word on the screen for the whole film, in seconds of the film, with whose account it is, where RECONSTRUCTION is off and where the caption steps aside. `python film/titles.py` holds each word against the TO READ notes of the script. **`film/sets/type.js`** draws them; `render.js --sets` takes it instead of the studio's `type.js`, so every set of this film has it without doing anything. A set can move a title: `draw()` returns `at:{name:[x,y]}` in 1920 by 1080. The serif is Libre Caslon Text (OFL, `studio/fonts/`).
- **`crew.js`**: `arms()` (two arms that work while the man is out of the picture), `workman()` (a whole man in a cotton tunic, or bare to the waist: bare arms, legs, feet with soles), `gripBar` (fists that close round a bar and follow their own forearm), `crawl` (hands and knees, or flat on the belly), `lookAt`, `hisHand` (Belzoni's hand of the coin, with the scar). **`levering.js`**: the bars, the stones that go under, grit, dust, floating specks, the passage with our wall taken away; `gap6` and `gap70`, the one number for the slab in each scene.
- Sets: `lift.js` (6), `slab.js` (7 and 71a), `knees.js` (8), `levers.js` (70; its CAM, LOOK, FOV are the camera of 163 and 171), `after.js` (71b, 72).
- Scratch: `build6/g.sh <name> "<shots>" stills|clip|probe ...` draws from a copy of the sources; `l.sh` makes a sheet.

**Done so far, looked at in stills and in movement, small:** 6, 7, 8, 71, 72; 70 in stills. **Not begun:** 63 to 69, 73, 1, 3; 2 and 4 want their second half and their men that move; 5 comes from the other builder.

## Next command

Go on with the shots of `rows_slab.py` that have no row yet (see "Not begun"). To look at what stands: `python scripts/06-pyramid-door/film/shots.py $VOICE $DATA 6 7 8 70 71a 71b 72` and then

`node studio/scene3d/film/render.js $DATA out --stills 25.4,31.6,45.9,400.4,417.4,419.8,424 --rw 960 --w 960 --sets scripts/06-pyramid-door/film/sets --threeDir studio/scene3d/node_modules/three`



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

Only what has been drawn. The other shots of the design have no row, because nobody has drawn them.

| shot | set | new or reused | seen at full size and in motion: what I saw | changed because of it |
|---|---|---|---|---|
| 2, to 7.75 | `coin` | new, from `coinB.js` | A thread of skin between her thumb and finger when they opened; the coin was a white button; the coin still lay there when the hand was shut; her hand covered RECONSTRUCTION | Her hand is found open and closed on the coin, not the other way round; dark in the hollows of the coin, so that the head is seen; the fist closes further; she comes from the right, below the caption |
| 4 | `fair` | new crowd, pile from `fairB.js` | A raised hat broke the outline; a stage floor cut the heads off; the faces glowed red in the dark; light beside the giant's legs | Only hats inside the triangle go up; no floor, a black bench at the lowest edge; skin goes to a tenth on the word; two people with their arms up stand before the light. Outline off by .8 percent on average, 2.7 at worst |
| 5, first second | `fair`, cam `giza` | the designer's blockout | The point and the sides fit | nothing yet |
| 6 and 7 | `slab` | new, from `gapA.js` | The sash came through the coat; hand and light hidden behind the sleeve; the tall stone was suddenly there (27.2); the second man's fist went out like a lamp (28.17); the candle appeared (30.6); the wall was brighter than the flame | Coat and sash are one surface; the arm lies nearly straight, so that the hand is seen reaching; the stones stand ready from the start and a fist shoves them; it leaves the picture before it goes; the candle comes from far off under the edge; that wall is matt |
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

Jumps: 1
Open: 153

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

# Build notes: Giza out of doors (set `giza`)

The part of the film-builder for shots 5, 17 to 19, 23, 27, 28, 30, 31, 33 to 38, 40, 47 to 62, 98, 137, 144. The other parts are in `build-notes.md`. Third sitting, 1 January 2027 (pack `film/packs/giza3.md`).

Every row of `film/rows_giza.py` is drawn, seen as three stills 960 wide and seen moving as a clip 384 wide. Stills: `stills/shot-NN-a.jpg` to `-c.jpg` (not in git). Sheets of them: `film/rough/giza-1.jpg` to `giza-5.jpg`.

## Next command

None for this part. For the producer: a stranger reads the stills with the sound off. Four wishes for `film/titles.py`, which is not ours, are under "Wishes".

## How it is made (all in `film/sets/`)

- `giza_land.js`: the place in metres. Second pyramid on 0,0; north is +z, east is -x (so east is on the left from the north side); the Great Pyramid stands at -328, 344. `earth` (one material for stone and sand), `pyramid` (block by block, `keep` leaves out what the frame does not show), `land`, `patch`, `sky`, `sun` (`fit` closes the shadow in with the camera), `kite`.
- `giza_heap.js`: the heap. Hole at x 0, door at x -9.1. `site(D,{at,half,st:{hole:1,door:1},skip,chips})` gives ground and stones; `G.top(x,z)` is where a foot stands. `backWall` is the wall of a cut. `st.door` is used from 55 on.
- `giza_men.js`: `worker` (close), `plain` (middle), `crew` (many, movement baked), `blow`, `walk`, `sit`, hats and coats for Europeans, `giant` (Belzoni by day), `BZFAR` (Belzoni far off), `plant`, `hatchet`.
- `giza_air.js`: dust, haze, stones that roll and fly. `giza_s2.js`: 31 to 37, and `day(D,"dawn|morning|noon|evening|grey")`. `giza_s3.js`: 38 to 51, and `hollow` (the cut with the hole). `giza_s1.js`: 5. `giza_s4.js`: 52 to 56. `giza_s5.js`, `giza_s6.js`, `giza_s7.js`: 17 to 30, 49, 57 to 62, 98, 137, 144. `lean(D)` in `giza_s3.js` lays rubble round a hole so that no slab shows. `giza_test.js`: a bench for one workman, not in the film.
- **To see whether a foot stands on the ground:** `--look "eye=x,y,z,tx,ty,tz,fov"` looks at any shot from somewhere else.

## Traps

1. A leg that cannot reach floats: Belzoni's hips stand at most 1.05 m above the ground, a workman's .915.
2. The Great Pyramid is north-east: from the foot of the second one it can only stand on the right in 17 if the lens stands south-east of it and looks north-west.
3. A stone or a piece of ground in front of the hole looks like a grey plate in it: see `open` in `hollow`.
4. 53 and 54 on the same pixels: 26 m from the foot of the Great Pyramid, 38.6 m from the foot of the second one, same tilt (25.5 degrees), same lens (62). The line and the rings go into `over(x,s)`, which film.js draws in 1920 by 1080.
5. A man who bends forward with his back to us has no head: in 58 and 59b he turns about 50 degrees to the bag first.
6. Something that is switched on or off (`visible`) inside the picture is a pop. Let it come from outside, as in 38a, or start far off, as the shadow in 57.
7. White type on pale stone is weak. Darken the place behind it in the set, as in 28, or move the title with `at`.
8. One random number for each stone, not one for each colour channel: otherwise the rubble turns pink and green (51).

## Shots

The first rows are from December, the others from 1 January.

| shot | set | new or reused | what I saw | changed because of it, and what is still wrong |
|---|---|---|---|---|
| 5 | giza match | new | a wall of bricks, holes like ink, a man nobody could find | seen from 8 km and 4.6 degrees from the west, so a strip of shade shows and the slope still fits; a bank of clean sand behind the man, who is drawn 1.3 times too large and walks at 2.1 m a second. `tri.py` cannot measure a pale pyramid; the fit is computed, off by 8 px at most |
| 31 | giza line | new | a boulder in front of the men; everything orange | the men come out of thinning dust instead of a dissolve. Far end of the line is a tight knot |
| 33 | giza child | new | belts coming through the cloth, stones like foam | no belts, split stones. Tunics are a little like trousers |
| 34 | giza north | new | boots in the air | hips lower, shadow closes in with the lens. The boot still stands about 2 cm high at the heel |
| 35 | giza blade | new | a leg before the blow; the blow in the shade | lens on his left. The piece that flies off is thin and dark, easy to miss |
| 36 | giza shout | new | the stopped hatchets were outside the picture | seen along the line instead of from behind |
| 37 | giza arm1 to 3 | as 36 | Belzoni ran with bare legs | trousers. He runs like a walker |
| 38a, 40a | giza hole | new | ground in front of the hole, a tunnel like a barrel, a lamp without a hand | all three repaired. 1 January: Belzoni and his shadow popped in at 205.1 and out at 211.4, the lamp flashed; now he comes in from the right, stays, and the lamp rises over .9 s. Still very dark on the right; 38 after 211.6 (inside) and the page in 40 belong to `tunnel` and `books` |
| 40c | giza companions | as 38 | rows of stones like teeth | stones thrown by chance. Hands of the near men are red in the shade |
| 47 | giza hello | new | the puff was white on white | blue sky. The Great Pyramid's lowest row is too clean |
| 48a, 48b | giza top, heads | new, as 47 | people too small, heads too low | lens of 3 degrees instead of 9; the people on the top stay in the picture behind the heads, so that they wave on "hello" |
| 50a, 50b | giza holeout, hats | as 38, new | dolls with waists, milk in the air | loose coats. Sun from behind left, not from the right: we look north-east in the afternoon. The donkey is plain |
| 51 | giza wrong | as 38 | a square slab round the hole, no rolling stone to see | lighter, stones over the edge; 1 January: rubble leans round the hole, the slab is gone. The stone in his hand is small |
| 17 | giza | new | he slid out of the picture | the camera keeps him in it; the two pyramids are named |
| 18 | giza | new | a man beside a wall, doing nothing | flat hand strokes, fist, knock at 100.76, ear to the stone; his shadow on the wall. Cloth is plain |
| 19 | giza | new | small people in a large shade | the shade's edge wanders over them. They stay dots at phone size |
| 23 | giza | new | the hand hung in front of the course | palm slides along the top of the lowest course while the heap comes into view |
| 27 | giza | new | three pegs far away | nearer lens, calmer robes, the loaded donkey passes. The bodies are stiff |
| 28 | giza | new | title over a light crowd | dark cloth over the crowd; title over the turban; cooler light |
| 30 | giza | new | empty sand | more small stones. Empty on purpose ("it isn't"), lowest contrast of the set |
| 49 | giza | as 47 | smoke lay over the pistol | the puff starts at the muzzle and rises clear of it |
| 52 | giza | new | nothing wrong | he points up at the gable |
| 53, 54 | giza | new | nothing wrong | same pixels for both pyramids: line, ring, EAST |
| 55 | giza | as 38 | a slab round the hole; both sorts of stone alike | rubble ring; the loose stones are paler than the hard ones |
| 56 | giza | new | title beside his nose | camera a little further left. Title nearly touches the right edge (see Wishes) |
| 57 | giza | as 31 | the giant shadow was not to be seen | it passes over the backs from 322.3 and stays on the nearest two. Hatchets cross the word "madman" |
| 58, 59b | giza | new | a hump without a head | he turns to the bag; straw hat; hand to the brow on "one more night" |
| 59a | giza | as 55 | nothing wrong | hatchet, granite laid bare, arrow along the slope. The arrow is thin |
| 60 | giza | new | nothing wrong | three blocks, sand runs off |
| 61, 98a | giza | as 60 | Belzoni stood by | he kneels, palm on the sill |
| 62a | giza | new | nothing wrong | the sheet lies face down, so the figures are mirrored, as in the design. The plate covers a corner of it |
| 62b | giza engraving | new | the rings were 18 px wide | push in; rings 54 px |
| 137 | giza | as 61 | plate over people | plate over an empty place. Belzoni is not there |
| 144 | giza | as 61 | the Italian was lost in the crowd | nearer, he stands in the middle with his bag |

## Measured

Seconds a frame at film size (1,600 inside, 1,920 out), two drawings at once, one still each, the other builder working beside: 5: 1.3; 31: 2.0; 33: 1.6; 34: 1.6; 35: 1.3 (about 9 while the shutter is open, 11 frames); 36: 2.3; 37: 2.2; 38a: 2.8; 40a: 2.3; 40c: 3.4; 47: 1.0; 48a: .6; 48b: 1.8; 50a: 1.2; 50b: .9; 51: 1.9. Building a set: 1 to 16 s. All 16 loaded without an error in the last run. `framecheck.py`: only shot 5 was looked at (flat .49, because of the sky; range .49).

On 1 January, 384 wide, three drawings at once: .6 to 1.4 s a frame. `framecheck.py` on the middle still of 23 shots: 12 ok, 11 LOOK (23, 27, 28, 30, 49, 52, 53, 54, 55, 62a, 62b). All 11 are wide sky, open sand, paper or a crowd in the dark and are left: sky and sand are what those shots are about.

### Movement

`studio/jumps.py` on a clip of every row, 384 wide. It is not `--probe` on the joined film; that is still to be done there.

| shots | jumps | what they are |
|---|---|---|
| 19, 23, 27, 30, 36, 40a, 47, 48a, 48b, 50b, 51, 52, 53, 54, 56, 59b, 60 | 0 | |
| 37 | 0 | two planned cuts |
| 17, 55, 58 | 3, 1, 1 | 6 to 12 of 255 in one or two blocks of 112: fine relief at 384 wide |
| 5, 31, 61 | 1, 4, 2 | titles and plates that wipe |
| 18, 49 | 1, 1 | the knock; the shot |
| 28 | 1 | the crowd's cut |
| 33, 34, 40c, 50a, 62a | 1, 1, 1, 32, 4 | legs and people passing close or in front of a white opening |
| 35 | 9 | flying blade, fast camera |
| 38a | 4 | the stone that falls in; Belzoni coming in. Before: 6, three of them real |
| 57 | 24, then 18 on 320.9 to 324.05 | hatchets close to the lens, the shadow passing |
| 59a | 6 | hatchet; Belzoni's arm reaching in |
| 62b | 1 | the date plate leaving |
| 98a, 137, 144 | 1, 13, 27 | arms waving at the edge, on the beat of the arms |

### Wishes for `titles.py` (not ours)

1, 2 and 4 are done (1 January 2027, see `build-notes-books.md`); 3 is left.

1. 56 "my pyramidical brains": x about 1040, or size 58.
2. 28 "the laughter of all the world": give it an `at`.
3. Plates 1 MARCH and IN CAIRO are wider than their words.
4. 57 "madman": moderate contrast, and hatchets cross it; its `at` place can move.

Jumps: 0
Open: 0

## Second repairs, 1 January 2027 (`film/packs/repairs2.md`)

The cold reader misread these. Each has three new stills that I opened; all of them on one sheet: `film/rough/repairs-2.jpg`.

| shot | it was | it is now |
|---|---|---|
| 38a | read as a cave-in; his shoulder filled half the picture | a laid wall with a ragged hacked hole, pick scars, a heap of thrown-out stones; he stands further right. No broken tool: `sources.md` has none |
| 18 | a man feeling a wall | his ear is on the stone by 97.25, one knock at 100.76 (the sound has one), he listens |
| 37 | stick not seen, head without a face | a thick pale stick as long as the man runs in until only his fist is outside; he is in profile |
| 5 | the walking man could not be found | a large man in indigo walks in from the right to the foot of the pyramid |
| 50a | men without heads in a hole | people come over the brow, down loose stone; one slips at 279.55 and loses his hat; six more behind |
| 50b | sacks with parasols | legs in trousers, no parasols, no donkey; the stepped corner of the pyramid with two men climbing down, Cairo behind |
| 62a | the figure was mirrored | 20,000 pounds the right way round, a full keg beside it, a foot treads on the sheet |
| 62b | an old engraving with rings nobody understood | two ink drawings: a keg, struck out in red at 348.48, and the door in three blocks, ringed at 348.9. The print of 1819 is no longer in this shot |
| 137 | the same crowd for the fourth time | Belzoni stands there and dissolves (853.2 to 854.15); a pool of light on the empty place, IN CAIRO |
| 144 | people cheering | a quiet, dim crowd looks at the door; Belzoni half appears and goes; the man in the straw hat is large and lit |
| 27 | a small donkey covered Belzoni; robes like chessmen | three backs, Belzoni points away; the donkey comes in large in front at 149.4 with a rolled tent and hatchets and stops; robes show slippers |

Seen in motion (384 wide, `studio/jumps.py`, strips of twelve frames): 27, 50a, 50b and 144 have 0 marks; 37 two planned cuts, 144 one. What is left is meant: 38a 3 (the stone that falls out), 18 2 (the knock), 5 1 (the plate), 62a 22 (feet and shadows pass close to the lens), 62b 11 (the two red strokes), 137 7 (arms in the air). `framecheck.py`, LOOK left standing: 38a (a hole in the evening: dark on dark is the shot), 5 (sky over sand), 62b (bare paper round two drawings).

### After the third blind reading
- 144 (and 137, the same code): Belzoni fades smoothly, his depth is written first and his colour after it; no grain. His shadow goes with him.
- 50b: knee-length frock coats with a cut hem (`cut`, `tailr` in `giza_men.js`), wider and darker trousers; the two on the steps start lower, clear of the plate.
- 38a: the lamp is placed from the wrist his arm really reaches, so hand and lamp stay one; before, the arm was too short for the lamp's path.
- Seen in motion after that: 0 marks for 144 and 50b; 38a 2 (the stone that falls in, 203.9); 137 2 (arms of the crowd); 117 1 (the captain's arm); 100 1 (the arm comes up); 24 15 (reeds, water, the plate).

## Repairs after the first screening (B)

Four shots from `screening.md`. Voice, captions and every other shot are as they were. Patches: `<data>/patch/`, 1920x1080, 24 frames a second.

| shot | it was | it is now | patch: first frame, frames |
|---|---|---|---|
| 43, 44a, 44b | an empty gap for five seconds; nobody was seen to be pulled out | his bare back is in the gap as the dust thins, moving; the lamp comes; two hands close round his upper arms and draw him towards us in two heaves, the bruise on his back | `s43.mp4`: 5694, 359 |
| 142a | two lumpy backs, frozen for seven seconds | he loosens the neck, takes the hem, pulls in three tugs, over the head, throws it at 895.7; Belzoni, crouched, takes the width of the hole between his hands, stands up and lays it against his own shoulders. Cut to a wider view at 891.04 | `s142a.mp4`: 21293, 276 |
| 35 | blank stone and a knee; the hatchet unseen until 191.4 | both hands and the hatchet from the first frame, short chops on the five blows the sound has; the blade breaks at 193.64, the heap from 194.06. No red sash in this shot: so near, it read as a wound | `s35.mp4`: 4536, 137 |
| 111a, 111b | print | 111a: the clerk in the coffin (the code of 100, 71.35 s later), the bone, PIERI; cut at 692.49; 111b: the Italian walks in from behind us with hat and bag, CHEVALIER FREDIANI, Belzoni ahead looks round | `s111.mp4`: 16530, 197 |

- **Rows changed**: 111 is now 111a (`room_coffin`) and 111b (`room_second`, a new set made of old pieces: `room_kit.js`, `people.js`, the traveller and the bag of `giza_s5.js`), in `film/rows_books.py` and `film/titles.py`. The drawing data with these rows is a copy, `dataB`; `data2` was not touched. Any later drawing of 688.76 to 696.93 needs `dataB`.
- **One frame more than round() gives.** The picture changes at the first whole frame after a beat's start, so frame round(end*24) can still belong to the old shot: seen in the joined film at 4672, 6052 and 16726. A patch that stops at round(end*24) leaves one frame of the old picture there. These three go one frame further.
- Files changed: `tunnel_old.js` (43, 44a, 44b, 142a), `giza_s2.js` (only `S2.blade`), `room_coffin.js` (a late start for the clerk), `room_second.js` (new). Ten other shots of these files drawn again and laid beside the joined film, no difference seen: 33, 36, 38b, 41, 42, 46, 85, 89b, 100, 142b.
- Still weak: the heap in 35 is on screen only 0.6 s, because the sounds of the break and the fall are fixed; the hem in 142a is stiff around 893.8 to 895.6; the bruise of 44b does not show on the same back in 44a; 43 and 44a are dark.
- Sound: nothing new. The footsteps of 111b are silent, and the mix still has the two old sounds of 111, at 691.66 and 695.12.

## Repairs after the second screening (B)

Five pieces from the "Must fix" of `screening.md`. Voice, times, captions and every other shot are as they were. Patches: `<data>/patch3/`, 1920x1080, 24 frames a second, drawn from `dataB`. Frames are those whose time n/24 lies inside the beat.

| shot | it was | it is now | patch: first frame, frames |
|---|---|---|---|
| 44a | a flame in the air beyond an arm; no bruise | the clay lamp, spout and ear seen, on an open palm that comes in from the right; the bruise of 44b is on his back and comes up with the lamp's light | `s44a.mp4`: 5865, 124 |
| 66 | a flame on a "thumb tip": it was the lamp's spout, cut off by the frame | a hand holds the lamp by its ear, sets it down at 371.85 and goes; from then on the whole lamp stands on the floor inside the picture. The camera looks a little further right from 372.4. The hand under the slab turned over in one frame; it now takes ten | `s66.mp4`: 8913, 145 |
| 152, 153 | a second, overlit hand with ragged edges; the walk opened on one huge leg | 152: one hand, lit by a small light of its own, no second hand. 153: he starts 2 m further on, whole, and ends where he ended before | `s152.mp4`: 23238, 329 (the cut is at its frame 189) |
| 100 | ribbed tubes for legs, among lit candles | blue trousers with a cut hem, stockings, one knee bend each, shoes up, kicking; the candles stand on the floor more than a metre beyond him | `s100.mp4`: 14739, 143 |
| 111a | the same man | the same code | `s111a.mp4`: 16531, 89 |

- Files changed: `tunnel_old.js` (only `under`), `foot.js` (only 66), `ending.js`, `room_coffin.js` (only `clerk`), `room_men.js` (`gent` has a new option `smooth`; without it nothing changes).
- Other shots of these files drawn again and laid beside the joined film, no difference seen: 38b, 41, 42, 43, 44b, 46, 73, 75a, 80, 85, 89b, 90, 91, 97, 106a, 142a, 142b, and the men of `gent` at 130, 279.2 and 727.
- `jumps.py`: 44a, 66, 100, 111a none; 152/153 the cut and 3 small marks in the walk (the joined film had 4).
- Still weak: in 66 the flame is pale against the pale stone from 375; in 100 the front shoe throws a hard black shadow on the other trouser leg; 43 shows the same back just before, still without the bruise; the last half second of 152 is almost black, as before.

## Repairs after the third screening (B)

Two places from the "Must fix" of `screening.md`. Voice, times, captions and every other shot are as they were. Patches: `<data>/patch4/`, 1920x1080, 24 frames a second, drawn from `dataB`.

| shot | it was | it is now | patch: first frame, frames |
|---|---|---|---|
| 142a | two flies drawn as black specks over rock and shirt; the hem crushed into white splinters as the shirt came off | no flies; the hem rolls up as one smooth piece; from 894.625 to 896.375 (first wide frame) a nearer view: he holds the whole shirt, throws it at 895.69, it lands on the rock; then back to the wide view | `s142a.mp4`: 21294, 275 |
| 142b | the same specks; straight stripes on the boulder and the left wall; boot soles like planks | no specks; no stripes; rounded soles and heels | `s142b.mp4`: 21569, 68 |
| 150 | as he rose the throat filled the picture, with a dark hole in it | the camera goes back as he rises and keeps his face in the picture to the cut; the hole is closed | `s150.mp4`: 22863, 129 |
| 150b | the wide shot | not changed, no patch | none |

- **The stripes were not a texture.** They were the screen's own contact shading (`ao`) on rock seen at a flat angle: with `ao:0` in 142b they are gone, without the detail texture they stayed.
- Files changed: `tunnel_old.js` (only `thebes`), `far.js` (150), `people.js` (two new options, `pit:0` for Argian and `sole:1` for Belzoni's boots; without them nothing changes).
- Ten stills of other shots, old code against new, are the same file: 38b, 41, 42, 43, 44a, 44b, 46, 89b, 150b, 151.
- `jumps.py`: 142a the cuts at 891.04, 894.62 and 896.38, and three marks (the plate coming on, the hem passing the belt, the throw); 142b none; 150 three marks, of which the labels at 954.12 and 957.79.
- Still weak: the shirt is stiff, like clay, for the second he holds it over his head; 142a has two cuts more than the design; a seam where his bare upper arm meets the shoulder, and a dark slit in the shirt at the shoulder blade before that; the rock's grain is coarse at full size; in 150 half his face is in shade from 957.2, and his cap touches the top of the picture in the last quarter of a second.

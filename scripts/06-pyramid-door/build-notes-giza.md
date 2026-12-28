# Build notes: Giza out of doors (set `giza`)

The part of the film-builder for shots 5, 17 to 19, 23, 28, 30, 31, 33 to 38, 40, 47, 48, 50 to 62. The other parts are in `build-notes.md`. Stopped on 28 December 2026 because the weekly usage ran out, not because it was finished.

**16 rows of `film/rows_giza.py` are drawn, 19 are not** (17, 18, 19, 23, 28, 30, 52, 53, 54, 55, 56, 57, 58, 59a, 59b, 60, 61, 62a, 62b). Their cameras are in the table but not in the sets: `giza.js` then says "giza has no camera ...".
Shots 27, 49, 98, 137 and 144 were given to this builder as well. They have **no row** in any `rows_*.py` yet, and nothing of them exists.

## Next command

`$PY film/shots.py $VOICE $DATA 51` and then `node studio/scene3d/film/render.js $DATA out --stills 284.6,288.9 --rw 640 --w 640 --sets scripts/06-pyramid-door/film/sets --threeDir studio/scene3d/node_modules/three`: this proves that everything loads. Then write `film/sets/giza_s4.js` with `export const S4={nextdoor, plumb1, plumb2, marks, pleased}` (shots 52 to 56), import it in `giza.js` beside `S3`, and go on with 60 and 61 (`three`, `noon`: 137 and 144 return to that picture).

## How it is made (all in `film/sets/`)

- `giza_land.js`: the place in metres. Second pyramid on 0,0; north is +z, east is -x (so east is on the left from the north side); the Great Pyramid stands at -328, 344. `earth` (one material for stone and sand), `pyramid` (block by block, `keep` leaves out what the frame does not show), `land`, `patch`, `sky`, `sun` (`fit` closes the shadow in with the camera), `kite`.
- `giza_heap.js`: the heap. Hole at x 0, door at x -9.1. `site(D,{at,half,st:{hole:1,door:1},skip,chips})` gives ground and stones; `G.top(x,z)` is where a foot stands. `backWall` is the wall of a cut. **`st.door` works in the ground but nothing has been drawn with it.**
- `giza_men.js`: `worker` (close), `plain` (middle), `crew` (many, movement baked), `blow`, `walk`, `sit`, hats and coats for Europeans, `giant` (Belzoni by day), `BZFAR` (Belzoni far off), `plant`, `hatchet`.
- `giza_air.js`: dust, haze, stones that roll and fly. `giza_s2.js`: 31 to 37, and `day(D,"dawn|morning|noon|evening|grey")`. `giza_s3.js`: 38 to 51, and `hollow` (the cut with the hole). `giza_s1.js`: 5. `giza_test.js`: a bench for one workman, not in the film.
- **To see whether a foot stands on the ground:** `--look "eye=x,y,z,tx,ty,tz,fov"` looks at any shot from somewhere else.

## Traps

1. A leg that cannot reach floats: Belzoni's hips stand at most 1.05 m above the ground, a workman's .915.
2. The Great Pyramid is north-east: from the foot of the second one it can only stand on the right in 17 if the lens stands south-east of it and looks north-west.
3. A stone or a piece of ground in front of the hole looks like a grey plate in it: see `open` in `hollow`.
4. 53 and 54 on the same pixels: 26 m from the foot of the Great Pyramid, 38.6 m from the foot of the second one, same tilt (25.5 degrees), same lens (62). The line and the rings go into `over(x,s)`, which film.js draws in 1920 by 1080.

## Shots

Stills `stills/shot-NN-a.jpg` to `-c.jpg` (not in git), sheets `film/rough/giza-NN.jpg`. The producer has seen shot 5; the others have been seen by nobody but their maker, at small size and as stills. **No strip of twelve frames, no clip and no `--probe` has been made of any of them.**

| shot | set | new or reused | what I saw | changed because of it, and what is still wrong |
|---|---|---|---|---|
| 5 | giza match | new | a wall of bricks, holes like ink, a man nobody could find | seen from 8 km and 4.6 degrees from the west, so a strip of shade shows and the slope still fits; a bank of clean sand behind the man, who is drawn 1.3 times too large and walks at 2.1 m a second. `tri.py` cannot measure a pale pyramid; the fit is computed, off by 8 px at most |
| 31 | giza line | new | a boulder in front of the men; everything orange | the men come out of thinning dust instead of a dissolve. Far end of the line is a tight knot |
| 33 | giza child | new | belts coming through the cloth, stones like foam | no belts, split stones. Tunics are a little like trousers |
| 34 | giza north | new | boots in the air | hips lower, shadow closes in with the lens. The boot still stands about 2 cm high at the heel |
| 35 | giza blade | new | a leg before the blow; the blow in the shade | lens on his left. The piece that flies off is thin and dark, easy to miss |
| 36 | giza shout | new | the stopped hatchets were outside the picture | seen along the line instead of from behind |
| 37 | giza arm1 to 3 | as 36 | Belzoni ran with bare legs | trousers. He runs like a walker |
| 38a, 40a | giza hole | new | ground in front of the hole, a tunnel like a barrel, a lamp without a hand | all three repaired. Very dark on the right; 38 after 211.6 (inside) and the page in 40 belong to `tunnel` and `books` |
| 40c | giza companions | as 38 | rows of stones like teeth | stones thrown by chance. Hands of the near men are red in the shade |
| 47 | giza hello | new | the puff was white on white | blue sky. The Great Pyramid's lowest row is too clean |
| 48a, 48b | giza top, heads | new, as 47 | people too small, heads too low | lens of 3 degrees instead of 9; the people on the top stay in the picture behind the heads, so that they wave on "hello" |
| 50a, 50b | giza holeout, hats | as 38, new | dolls with waists, milk in the air | loose coats. Sun from behind left, not from the right: we look north-east in the afternoon. The donkey is plain |
| 51 | giza wrong | as 38 | a square slab round the hole, no rolling stone to see | lighter, stones over the edge. The slab's outline is still faintly there; the stone is small |

## Measured

Seconds a frame at film size (1,600 inside, 1,920 out), two drawings at once, one still each, the other builder working beside: 5: 1.3; 31: 2.0; 33: 1.6; 34: 1.6; 35: 1.3 (about 9 while the shutter is open, 11 frames); 36: 2.3; 37: 2.2; 38a: 2.8; 40a: 2.3; 40c: 3.4; 47: 1.0; 48a: .6; 48b: 1.8; 50a: 1.2; 50b: .9; 51: 1.9. Building a set: 1 to 16 s. All 16 loaded without an error in the last run. `framecheck.py`: only shot 5 was looked at (flat .49, because of the sky; range .49).

Jumps: not measured
Open: 19 rows not drawn, 5 shots without a row, 16 rows not yet seen in motion

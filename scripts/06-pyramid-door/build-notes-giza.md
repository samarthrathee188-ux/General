# Build notes: Giza out of doors (set `giza`)

The part of the film-builder for shots 5, 17 to 19, 23, 28, 30, 31, 33 to 38, 40, 47, 48, 50 to 62. The other parts are in `build-notes.md`.

## Next command

Test a workman close up: `dr.sh men "31" "168,170" 960` (see "How to draw one").

## How to draw one

`film/rows_giza.py` holds the shots, `sets/giza.js` finds the camera by its name in `giza_s1.js`, `giza_s2.js` ...
`python film/shots.py $VOICE $DATA 5 17` and then `render.js $DATA out --stills 18,20 --rw 960 --w 960 --sets scripts/06-pyramid-door/film/sets --threeDir studio/scene3d/node_modules/three`.

## Files (all in `film/sets/`)

- `giza_land.js`: the place in metres (second pyramid on 0,0; north +z, east -x, so east is on the left from the north side; Great Pyramid at -328, 344), `earth` (one material for stone and sand at three sizes, with the shadow of a cloud), `pyramid` (block by block), `land`, `sky`, `sun`, `kite`.
- `giza_heap.js`: the heap, one shape for every shot: hole at x 0, door at x -9.1.
- `giza_men.js`: workmen: `worker` (close), `plain` (middle), `crew` (many, baked), `blow`, `walk`, `sit`.
- `giza_s1.js`: shots 5, 17, 18, 19, 23, 28, 30.

## Shots

| shot | state | what I saw | changed because of it |
|---|---|---|---|
| 5 | pyramid, sand, sky, cloud shadow done; the man and the heap's lower half not | a wall of bricks; holes like ink; a horizon of stripes | 8 km away and 4.6 degrees from the west, so that a strip of the shaded side shows and the slope still fits; raking sun; blocks touch, tones differ; clouds cross |

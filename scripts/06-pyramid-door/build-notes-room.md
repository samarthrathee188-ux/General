# Notes: the great room and the old tunnel (shots 77 to 80, 83 to 89, 91 to 94, 97, 99, 100, 105 to 108; 41 to 44, 46, 142)

Rows: `film/rows_room.py`. Sets: `room_kit.js` (the room, plaster, both writings, coffin, lid, chain, candles), `room_wall.js` (87, 88, 89a), `room_names.js` (97, 99, 105, 106, 107, 108), `room_copy.js` (92, 93, 94), `room_empty.js` (77, 78, 79, 80), `room_coffin.js` (83, 84, 85, 86, 91, 100), `room_men.js` (a walk with footsteps; a man in shirt and trousers), `tunnel_old.js` (41 to 44, 46, 89b, 142).
West wall is x=0, south wall z=2.5. `room-line.png` is Belzoni's line, traced from the photograph of 2007 (`images/LICENCES.md`) and set square; the photograph itself must lie in the data folder as `belzoni-2007.jpg` (shot 108 reads `/data/belzoni-2007.jpg`).

## Next command
All 28 shots have one good version; three stills of each are in `stills/`. Next: the stranger's reading with the sound off, `python studio/silent.py scripts/06-pyramid-door/stills blind/`; then repair only what it names.
Small clips of a shot: `shots.py $VOICE $DATA 88`, copy `belzoni-2007.jpg` to `$DATA`, `render.js $DATA out.mp4 --from 525.0794 --to 534.5935 --rw 384 --w 384 --sets scripts/06-pyramid-door/film/sets --threeDir studio/scene3d/node_modules/three`, `python studio/jumps.py out.mp4 525.0794`.

## Shots
| shot | state | what I saw at small size, and the fault that stays |
|---|---|---|
| 41 | good | men on hands and knees under the block, grit runs from its corner on "hanging". Only the first man is well lit; they creep on their knees, not bent double |
| 42 | good | he sits with his back to us, the block drops, dust swallows the lamp |
| 43 | good | dust thins, the stone lies across two others, a pick, a sandal, and the dark under it. The iron head of the pick is hard to see |
| 44a, 44b | good | a back under the stone, breathing; pulled out, a bruise, a clean hand. He is stripped to the waist from shot 42 on, so that the bruise can be seen |
| 46, 89b | good | the wall of fallen stones; the light goes off it. The body of his lamp hides behind the fingers, only the flame shows |
| 142a, 142b | good | shirt over the head, thrown on a rock, he goes in, a workman after him; then the giant alone. The camera stands further back than in shot 7, or nobody could see the shirt come off |
| 87 | good | light goes over the writing from right to left, turban shadow comes up beside it. He holds the candles in his left hand (as in 84), so that the arm is in the picture |
| 88 | good | OPENED, his arm sinks, his face goes dark, MOHAMMED lit. The plates stand above the writing, not left of it: there is no room left of it |
| 89a | good | OTHMAN lit; he stands as at the end of 88 |
| 92 | good | writing goes black, comes back with a man and a board in front of it. The pen is small |
| 93 | good | the giant bends over the copyist and points. The page is seen from the side only |
| 94 | good | names go from wall to paper, folded, sealed. His charcoal fingertip is not there |
| 97 | good | red coffin, then the line. The light on the lid is a round glow, not a flame doubled in it |
| 99 | good | corner, two names, flame leans, the right wall goes dark. Letters small |
| 105 | good | lamp opens a wall of scribbles |
| 106a, 106b | good | Belzoni's line alone can be read; the Arabic is flecks |
| 107a, 107b | good | chain tight across bare plaster; corner with one name |
| 108 | good | our wall shrinks into the photograph, letters on letters. The camera has to move to the photographer's place, because he stood at an angle |
| 77 | good | comes out of the passage, three steps, stands; then the room opens up from left to right with its pointed roof. No workmen behind us |
| 78 | good | the room next door is left out: a white outline of a box stands where the coffin ought to be and goes out when his light reaches the empty wall |
| 79 | good | boot over the edge, kneels, palm on the red rim. His face is overlit by his own candles for a second |
| 80 | good | Petrie, the rod, the outline goes to the door, LESS THAN 1 INCH with a thumb beside the strip that does not go in. The door stands near the coffin, which it does not in the real room |
| 83 | good | lid half off with rubbish under it; the broken edge with his thumb on it |
| 84 | good | fingers from right to left, stop at a crack |
| 85 | good | his palm wipes the rim, his light goes over the rubbish and away. The bone is easy to see |
| 86 | good | the mark falls to dust under his finger |
| 91 | good | eyes go wide on "name", away, back. No charcoal smear by his nose |
| 100 | good | legs in the air, rubbish flies, the arm comes up with a bone |

## Measured (28 December 2026)
- Full size, picture 1,600 wide inside, second and later frames: 88 1.35 s, 100 1.5 s, 142a 1.6 to 1.8 s (over the limit of 1.5: three men in daylight). A wall without a man is far quicker: at 384 wide .06 s against .3 to .6. Building a set takes 7 to 15 s, once.
- `--probe` over all shots: nothing that is not planned. Repaired because of it: heads that turned in one frame (92, 93), hands that popped up inside the picture (44b, 85), the workman of 142 who appeared from nothing, a roll of the shoulders at the first pace of a crawl.
- `jumps.py` on small clips of every shot. What it still names is meant: plates that open (88), the fold and the seal of 94 (.4 s each, as the sound sheet wants; drawn with an open shutter), the block and its dust (42), the flash of the photograph (108), the shirt leaving his hands (142), eyes and a blink (91), flies, the rod and the thumb of 80.
- Weakest: 41 (only one of the three men can be made out) and 93 (the page is half hidden by the copyist).
- Not measured: full size stills held against `framecheck.py`, and nobody but me has looked at them.

## Second repairs, 1 January 2027 (`film/packs/repairs2.md`)

The cold reader misread these. Each has three new stills that I opened; all of them on one sheet: `film/rough/repairs-2.jpg`.

| shot | it was | it is now |
|---|---|---|
| 100 | one leg ended in a stump, the other folded the wrong way | only the legs: hips on the rim, knees bend the right way, two shins up, two brown shoes; he kicks |
| 142a | a lump of plaster | a thin linen shirt that ripples as it flies and lies on the rock |
| 142b | framed like shot 7 | camera low from the left and close; the body squeezes into the hole |

Seen in motion, as above: 100 0 marks, 142a 2 of 11 of 255 (the plate), 142b 0. `framecheck.py`: 142a and 142b ok.

### After the third blind reading
- 100: bone 1.4 times as large, paler, with a little light of its own; the sleeve is purple like his coat and reaches half way down the forearm (`long` in `crew.js`).

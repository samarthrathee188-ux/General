# Build notes, the books: every shot on paper

Script: e194e3e6b5fd. 28 December 2026. 29 shots, 203 seconds, in 39 rows of `film/rows_books.py`: 20, 21, 39, 45, 74, 81, 82, 101 to 104, 109 to 115, 122, 124 to 126, 136, 140, 141, 143, 145, 146, 149, and the page in 40 (221.95 to 226.0), which `rows_giza.py` leaves to this set.

**Every shot has one good version, stills of all of them are in `stills/`, seen at full size. Nothing is rendered for the film.**

## Next command

None for these shots before `film-critic` has read the stills. To look again at some of them:

`python scripts/06-pyramid-door/film/shots.py $VOICE $DATA 81 104a` and then `node studio/scene3d/film/render.js $DATA out --stills 484.05,647.4 --sets scripts/06-pyramid-door/film/sets --threeDir studio/scene3d/node_modules/three`

**Two lines of `film/titles.py` have to change (it belongs to another builder, so I left it):**
1. *An Arab then entered with a candle* runs from 701.94 to 709.00 without a stop, so it lies over the bright newspaper of the hold (705.90 to 707.10) and cannot be read there; the design wants no words on it. Split the line: end it at 705.90 with `cut=1`, and let it come back at 707.10 with `hold=1`, `words` all 0, `keep=2, keepat=0`.
2. WEST AFRICA, 1823 stays until 849.60; the board under the tree is gone at 848.97, and the plate then stands for .6 s on the table. End it at 848.97.

## The files

- `sets/books.js` sends a shot to its picture. `books_table.js`: 74, 109 to 115, 122, 124a, 149. `books_quarrel.js`: 136, 140, 141b, 143, 145a, 146. `books_pages.js`: the real pages (39, 40b, 126b, 126c). `books_bones.js`: 101 to 104. `books_men.js`: 20, 21, 124b, 125, 126a, 141a. `books_out.js`: 113b (newspaper), 136b (West Africa), 145b (the papers in the wind). `books_things.js`: the striped bag, the ink men, the drawing of the gap, the card of noon. `drawing.js`: 45, 81, 82.
- `books_kit.js`, for all of them: `table`, `lamp`, `candleOn`; `paperTex`, `pageTex` (print too soft to read), `paperMat` (paper that lets light through, and `mat.lit`, a light of ours that finds a line); `sheet` (a corner lifts); `tome` (a book that opens and shuts on its spine) and `leaf` (a page that turns and keeps its length); `strokes`, `scrawl` and `writer` (a pen that draws, a hand nobody can read, and a hand set by where its nib is); `bone`; `boardTex` (our lettering on a cover).
- Contacts are read from `hits.json` by name. The leaves of 112 and 115, the pushes of 136 and 149 and the six stones of 45 have only their first sound in that list; the others stand in `score.py`, and I took them from there by hand. **If the score moves, move these too:** `T` in `turning()`, `x` in `join()`, `x_` in `second()`, `T2+i*.15` in `drawing.js`.

## Shots

| shot | set | new or reused | seen at full size and in motion: what I saw | changed because of it |
|---|---|---|---|---|
| 20 | `books` sheet | new | The sum was as wide as the pyramid, but the camera cut it off while it was written | The camera goes up to the sum, then down to the line; the pyramid is drawn while he says "a plan" |
| 21 | `books` chair | new | In the dark, a chair nobody could see | A soft light from our side; the chair lands on 115.72, the sound of the fall; five hands stay in the air |
| 39, 40b | `books` date, foot, without | new, from `pages.md` 3 | The type is 3.5 mm high: unreadable at the distance of the design | Camera at .25 m instead of .5; the light falls so that our English stands on dark paper |
| 45 | `drawing` section | new | The four men stood on blank paper before the hole was there; the pen hopped from stone to stone | A stub of the tunnel is there from the start; the pen glides; six stones, one for each scratch in the sound, not nine |
| 74 | `books` sentence | new | The lit line was burnt out | Half the light |
| 81 | `drawing` grow | new | The coffin was a dot before it was down | The camera rises slowly until 484.0, then fast; coffin, pit and room never get smaller than a thumbnail (34 px of 1,920) |
| 82 | `drawing` pins | new | Fine | Cut lengthwise through the wall, not across: both pins belong to one side (sources) and both must be seen |
| 101, 104a | `books` tray | new | The wrist went through the bones; the card at 90 mm was too small to read | The hand comes from the right, higher; the card is 205 mm; OX is finished at 646.96, not at 646.7 |
| 102a | `books` linen | new | The knob of the bone came through the cloth | The bone is taken away when the first flap lies on it |
| 102b | `books` cabin | new | Two sleeves without an owner; the bone out of the light, at the upper edge | A red coat behind them; bone and hand under the lamp |
| 103 | `books` expert | new | The table was black, the glass hung in nothing | A real table; the window's bars and the rain lie on it |
| 104b | `books` above | new | Shot 85 now shows the coffin from much nearer, with the lid half off | The lid added. It is not the same picture as shot 85, only the same coffin |
| 109, 110 | `books` copysheet | new | The book landed out of the picture and in the dark | The camera is there when it lands |
| 111 | `books` names | new | The bone hung in the air beside the fist; the hat hid the bag | Bone, hand and sleeve hang on one frame; the camera draws back 23 cm on the way to the second name |
| 112, 115 | `books` turn | new, one function | The hand jumped when it let go of a leaf; the drawing of the slab looked like a cart; the sand was black | He lets go where the leaf really is; a doorway with angular stones; the sand is lit |
| 113, 114, 122, 124a | `books` sentence | new, one function | Fine | 113b is my own foot of a newspaper; when `cairo` has shot 10, give it the row 113b |
| 124b | `books` captain | new | The whites of the eyes shone under the cap | Lids lower |
| 125 | `books` back | new | Works at the first try | The writer's pen no longer jumps from the end of a line to the next |
| 126a | `books` finati | new, face `finati` | He was turned before the shot began; the captions stood on his mouth | He turns from 785.66 to 786.32; the camera is 16 cm lower |
| 126b, 126c | `books` title, first | new, from `pages.md` 1 | The I was blurred with the rest | The I is drawn once more, sharp, over the soft page; the camera drops on it in a third of a second |
| 136, 140, 141b, 143 | `books` two | new, one table | The slips lay inside the page; the drawn small man looked like a dead one; the name ran over the gold line | Slips lie on the curve of the page; he crawls; smaller letters. 136 begins nearer the small book (.60 m), or its title cannot be read, and is at the place of the design from 846.6 |
| 141a | `books` write | new, face `athanasi` | Works; his face looks down into the light | The words stand beside him |
| 145 | `books` saltpage, papers | new | The blank sheet was orange | Whiter paper; the camera looks lower |
| 146 | `books` alone | new | The flame stands at (1159, 586) of 1,920 by 1,080, where the flame of the gap stands at 33.0 | nothing |
| 149 | `books` join | new | Rings of shadow round the flame; a gap between the books | No shadow from that flame; the books touch on 951.12 |

## Measured

- **Seconds a frame**, inside 1,600, out 1,920, one drawing at a time, with the other builders' drawings beside it: see the table below.
- `--probe` over all rows: 64 marks. All are planned: the sheets that come out of the bag (145), the chair (115.58), string and bow under his hands (630.1, 630.4), the leaves inside the book that opens (687.42), the soft page over the sharp one (789.13), the knock (871.29), the nib that breaks (883.46), the flame (951.38).
- LOOK

# Build notes, the books: every shot on paper

Script: e194e3e6b5fd. 28 December 2026, second sitting 1 January 2027 (pack `film/packs/books2.md`). 29 shots, 203 seconds, in 39 rows of `film/rows_books.py`: 20, 21, 39, 45, 74, 81, 82, 101 to 104, 109 to 115, 122, 124 to 126, 136, 140, 141, 143, 145, 146, 149, and the page in 40 (221.95 to 226.0), which `rows_giza.py` leaves to this set.

**Every shot has one good version, stills of all of them are in `stills/`, seen at full size. Nothing is rendered for the film.**

## Next command

None for these shots before `film-critic` has read the stills. To look again at some of them:

`python scripts/06-pyramid-door/film/shots.py $VOICE $DATA 81 104a` and then `node studio/scene3d/film/render.js $DATA out --stills 484.05,647.4 --sets scripts/06-pyramid-door/film/sets --threeDir studio/scene3d/node_modules/three`

## Second sitting, 1 January 2027

**What can be read on a page is real now.** The words come from `pages.md` and `sources.md`, letter for letter; everything else on those pages is out of focus, because the repository does not have it.

| shot | page | what can be read |
|---|---|---|
| 112 to 114, 149 | Belzoni, *Narrative*, p. 417 | the five lines at the foot, "the levers, it was raised high enough" to "the entrance large enough", VOL. I., E E |
| 115 | the same, p. 416 and 417 | on 416 "of stone, which stared me in the face, and / said ne plus ultra, putting an end to all my" (N44), on 417 as above; the leaves that turn past are soft |
| 122 | the same, p. 328 (N94) | "would not do. We soon made the passage / wider, and entered the finest and most exten- / sive excavation in Nubia" |
| 124a | the same, p. 316 (N95) | "Irby and Mangles, Mr. Beechey, and myself ; / two servants, and Mahomed, a soldier sent to / us by Mr. Salt." |
| 126c | Finati, p. 205 | down to "Unlike all the other grottoes in Egypt"; the lines below are soft |
| 103 | Clift's note | "N. B. All the specimens have / a very pungent salt taste." (F13) |
| 9 to 13, 113b | the newspapers | nothing: the print is soft. We do not have a real newspaper of that winter |

**Not known:** at what height of the page the lines of 122 and 124a stand. We have the sentences, not a picture of those pages. Nobody can read that off the film, and it is not claimed.

**The gold sentence and the page (122, 124a, 149):** the page is whole. The words on the paper fade while the same words come up in gold, and come back after them. If the score moves, the times `hk` in `books_table.js` move with it (122: 762.95; 124a: 770.45 to 774.70; 149: 944.35 to 947.25).

**`film/titles.py` and `film/sets/type.js`, for the whole film:**
- "An Arab then entered with a candle" stops at 705.90 for the newspaper and comes back at 707.10; WEST AFRICA, 1823 ends at 848.97; "two old rusty pistols" ends at 738.70.
- RECONSTRUCTION and AS ... TELLS IT: a soft shade that grows out of the corner, in every shot, bolder small letters and a tight shadow. On drawings and on the snow of 12b the letters are dark instead. My first try, a dark patch behind the words, looked like a cloud of smoke in a pale sky.
- 56 "my pyramidical brains": 60 px, further left. 57: "magnoon" and "madman" are dark ink on the empty sky at the left, no hatchet reaches them, and one turns into the other in the same place. 28: above the heads, on a soft ground. 11 "a little vexed" and 140 "at Cairo": a soft ground. 132 and 133: moved off the shoulder and the cap. New option `ground=` (0 to 1).
- Left: the plates 1 MARCH and IN CAIRO are wider than their words.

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

| 41 | `tunnel`, `rows_room.py` | repaired | Only the first man could be seen | A rim of light on the second man |
| 93 | `room`, `rows_room.py` | repaired | The page was seen from the edge | The camera stands higher, one sees lines being written |
| 142 | `tunnel`, `rows_room.py` | repaired | The same picture, 1.36 s a frame instead of 1.68 | No blur pass: nothing in it was out of focus |

Changed in the second sitting, besides the table of pages: 20, 21 (the cuff no longer pops out of the sleeve), 102a (the hand lies on the cloth, not in it), 103 (Clift's real line), 126c.

## Seen in motion

Clips 384 wide of all 45 rows, each through `studio/jumps.py`; every block it marked was looked at as a pair of frames, every row as twelve frames. What is left is meant:

| row | marks | what they are |
|---|---|---|
| 20, 104a, 141a | 12, 18, 4 | a hand that writes fast, and its shadow |
| 102a, 102b, 110, 111, 103 | 8, 1, 14, 2, 4 | hands, cloth, string, the book that lands |
| 112, 115 | 20, 33 | leaves turned quickly |
| 21 | 1 | the chair falls |
| 126b, 126c | 2, 3 | the camera drops on the I |
| 136a, 140, 141b, 143, 145b, 146 | 3, 7, 1, 3, 2, 3 | books pushed, slips, papers in the wind, the book that shuts |
| 39, 40b, 45, 81, 82, 101, 124a, 125 | 1, 2, 3, 3, 2, 2, 1, 1 | lines of drawing, titles and plates that come |
| 41, 74, 93, 103a to 104b, 109, 113a to 114, 122, 124b, 126a, 136b, 136c, 142a, 142b, 145a, 149 | 0 to 3 | nothing |

Jumps: 0
Open: 0

## Measured

- Seconds a frame at film size (1,600 inside, 1,920 out): 142 1.36 (was 1.68). The other books rows: not measured again at film size.
- `--probe` over all rows (first sitting): 64 marks, all planned: the sheets that come out of the bag (145), the chair (115.58), string and bow (630.1, 630.4), the leaves inside the book that opens (687.42), the soft page over the sharp one (789.13), the knock (871.29), the nib that breaks (883.46), the flame (951.38).

## Rules used

| skill or rule | shot | what it changed |
|---|---|---|
| `film-build` | all | small still first, then the clip, then the full size; notes and a commit after each set |
| `animation-principles` | 21, 102a | the sleeve leads and the cuff follows; the hand stops where the cloth is |
| `object-reasoning` | 112, 115 | a leaf keeps its length when it turns; he lets go of it where it is |
| `director` (what does one read?) | 122, 124a, 149 | the eye goes to one sentence: gold on a page that is soft around it |
| `film-build` B5, B6 (words and facts first) | 103, 112 to 115, 122, 124a, 126c | the words of `pages.md`; where we have none, out of focus |
| `film-build` B3 (spend where the eye is) | 142 | no blur pass over a picture that is sharp everywhere: a fifth cheaper |
| `film-build` B9 (not a third try) | every corner | the patch behind the captions was given up for a shade that grows out of the corner |
| lesson 2 | 122, 149 | the page is no card: sand runs, the light moves, the words go over into gold |
| lesson 3 | 21, 102a | the whole arm moves, not a hand |

## Second repairs, 1 January 2027 (`film/packs/repairs2.md`)

The cold reader misread these. Each has three new stills that I opened; all of them on one sheet: `film/rough/repairs-2.jpg`.

| shot | it was | it is now |
|---|---|---|
| 110 | a book being checked | the thin sheet with the lit Arabic name beside a fat shut book, G. BELZONI 1820. It no longer opens here; 111 opens with the cut |
| 115 | an open book with sand on it | leaves run back three and four at a time (extra silent ones between the nine that sound), then the sand |
| 141 | dark slips of paper | Athanasi's own sheet, "the servant of Mr. Salt"; then the sheet of shot 96 ("chance had nothing to do with the discovery") comes down on it in a pale hand at 884.9. Plate BELZONI instead of a second quotation over the handwriting |
| 149 | a flame too small to matter | flame twice as large, it lights both pages; a slight push in |

Seen in motion, as above: 149 0 marks, 110 1 (the book enters the picture), 115 27 (leaves that turn fast), 141b 6 (the sheet comes down in a fifth of a second).

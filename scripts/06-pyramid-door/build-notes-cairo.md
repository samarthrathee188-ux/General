# Notes: the fair (1, 3), the rooms in Cairo, the sand, the river, the palm. 32 shots

Rows: `film/rows_cairo.py` (all of them; a row whose set file is missing is not drawn yet). Sets: `fair3.js`, `cairo_*.js`, `sand*.js`, `river*.js`.
Draw: `shots.py $VOICE $DATA 3`, then `render.js $DATA out --stills 9.3,10.9 --rw 480 --w 480 --sets scripts/06-pyramid-door/film/sets --threeDir studio/scene3d/node_modules/three`.

## Shots
| shot | state | what I saw at small size, and the fault that stays |
|---|---|---|
| 1 | good | he gets up from a chair that is too small, his feathers lift a rope with pennants on "be" (a rope instead of the tent roof: seen from the front nobody would see feathers bend against a flat cloth). He and the crowd are black against the canvas. Stands a little stiffly |
| 3 | good | two men hop from tubs on to his shoulders, a third falls into his arms, cut behind him, the thin one runs and climbs up. The giant looks away from us, so that his face is not seen (law 1). Seen whole and not cut off at the chin as designed: otherwise nobody sees two people on him. His shoe does not fall off. The armpit of the left man tears a little at 9.0. Shot 4 has neither tubs nor rope |
| 9 | good | his hands where they were in shot 8, a newspaper under them, smoothed outwards on "Europe"; a corner springs up. He sits opposite us, so the page is upside down for us. The cup stands half out of the picture |
| 10 | good | the finger goes under nine little statues, stops in the white of the last column, NOT MENTIONED, starts again. The page comes back after 144 (`cairo_day`, cam column) |
| 11 | good | the hand from the left shuts on the page, wrinkles run out from it. The crease through the whole page is weak in the sun squares |
| 12a | good | three taps on three names, then the hand waves them away |
| 13 | good | a linen bag falls on a name, tag with a pound sign turns up |
| 12b | good | a man in furs writes at a desk in the snow, a third of the picture high with his hat. He is seen from the side, not from behind, or nobody would see that he writes; no breath of steam |
| 14 | good | the paper sinks, turban, eyes, beard; his eyes go to the right on "Salt". The camera is 1.6 m away instead of 1.9. First face of the film in the light |
| 16 | good | purse down, lamp across, Salt dark, Belzoni lit and looking away. Table .7 m instead of .85 for the lamp, as far as Salt's arm reaches |
| 95 | good | a man with a hat talks at the door, Salt looks round, then back at the letter and turns it over with a finger |
| 96a | good | the pen waits, a drop falls, it writes. The nib is small |
| 96b | good | he pushes the lamp away from himself to the middle of the table, before the empty chair of the giant; BELZONI above the flame. New: the design has one camera that tilts |
| 29 | good | the giant bent under the lamp, the deputy with his beads; on "ploughed" a small field with an ox grows out of the air between the two men (an island of earth, not a window of light: it is more easily seen). Returns in 130 and 133 from the same camera |
| 130 | good | the same, then a tenth wider, and the small man stands in the gap in the light. Nobody puts a cup down in the picture |
| 131 | good | the giant bends to his ear, the small man turns and murmurs on. His face sculpted again (`FACE.athan` in `cairo_deputy.js`): rounder, no hard cheekbones; he convinces at this size |
| 132 | good | as the proof in `talk.js`, now in the deputy's room, the turban touches the lamp, the other two soft at the edges. Use this row and no longer `talk` |
| 133 | good | full figures; his eyebrow cannot be seen at phone size, the words "two servants" tell it. Belzoni nods |
| 134 | good | his face close, a name plate |
| 116 | good | people dig at the corner of a door at the foot of a slope 40 m high; on "sand" a sheet of it comes down and the door is gone. Seen from 17 m and not from 60, or nobody would see them. The rock at the sides is a plain dark shape. The plate covers some of the men |
| 117 | good | soldier, two captains, giant round the hole; it opens on "hole"; a captain measures it, then his own shoulders (this is hard to see); the giant leans over it |
| 118a | good | five men with candles over the edge of the sand, a sword, two pistols with string and without a lock. Dark clothes: lit only from the side |
| 119 | good | six faces, each his own (`FACE.boy` and so on in `sand_men.js`), all mouths open on "shouting". The ring of candles behind them cannot be seen. 10 s a frame because the shutter is open |
| 120 | good | he kneels, looks round, lies down, three waves, the heels are gone, the sand fills his tracks; shadows of men with blades on the wall |
| 121 | good | a man crawls with the light behind him, his hand hangs over the edge |
| 123 | good | the hole in the sun, slippers, We |
| 15 | good | a king's head on a sledge goes from the high bank down two beams on to a boat, eight men hold it back with ropes, BRITISH MUSEUM turns to us, the boat sinks, the ropes go slack. Held back and not pulled: so the men can stand on the land it leaves. The board is 1.2 m wide, or it cannot be read |
| 22 | good | 20,000 pounds with a bar of 900 pixels, LESS THAN 200 with one of 9; the other hand turns the flat purse over, a thread falls. The purse is dark while it hangs |
| 24 | good | Salt between the reeds with his watch, then the camera finds six men at a pale coffin with a rounded lid, half sunk in the sand. Three of the six stand behind it and are seen to the chest only |
| 25 | good | his hat goes along four men and then up into an empty sky beside the mast |
| 26 | good | opened, shut, words, turned over: empty, tapped on his thumb |
| 32 | good | the big hand lays a worn coin in a cracked palm; then his own palm with the sixpence beside it. He comes in from the right, so the camera slides right, not left |
| 118b | good | two coins and two round marks in the sand on a palm, a finger counts them. **For titles.py (not mine):** "two old rusty pistols" runs to 739.40, .7 s over this cut; it should end at 738.70 with `cut=1` |
| 127 | good | Finati at the rail, a slack sail, the low coast; the sea goes dark like granite at the end |
| 148 | good | the worn coin falls into a long thin palm, the sixpence on top of it, the hand shuts |

## The files
- `fair3.js`: 1 and 3. `fairman` (coat, breeches, stockings, shoes on bones), `giant`, `feathers` (they bend under a rope), `crowd`, `sail` (cloth with the sun and walkers behind it).
- `cairo_kit.js`: `hisArm` (`tip()` gives the wrist for which a finger lies on a point), `latticeSun` (a light that carries a picture of a lattice), `purse`, `lattice`, `wall`, `motes`. `cairo_day.js` 9 to 13 (`sheet`: the newspaper as a skin; the page with its nine statues and the white foot; 113b in `rows_books.py` may use it), `cairo_face.js` 14, `cairo_snow.js` 12b, `cairo_night.js` 16, 95, 96 (`salt`, `brassLamp`, `smallLetter`), `cairo_deputy.js` 29, 130 to 134 (`dragoman`, `deputy`, the room), `cairo_palm.js` 22, 32, 118b, 148 (`seat`: where a coin lies on a palm).
- `sand.js` sends a shot on: `sand_wide.js` 116, `sand_hole.js` 117, 120, 123, `sand_men.js` 118a, 119, 121. `sand_kit.js`: `dune` (height as a function of place and time), `pit`, `doorway`, `soldier` (Finati), `kneel`, `candles`.
- `river.js`: 15, 24 to 26, 127. `river_kit.js`: `water`, `boat`, `rope`, `palms`, `reeds`, `colossus`, `card`, `hat`.

## Traps
1. Shading in the corners (`ao`) draws dark bands over a slope more than twenty metres away: 116 has `ao:0`.
2. `cone()` has round ends: a short one with a large radius is a ball. A belt is a `tube` in a ring.
3. Facing -z a man's right is +x. Swapped, his legs cross when he lies down.
4. His face in front of light canvas: painted dark he looks like another man. He looks away instead.

# Design: He Found the Pyramid's Door. He Couldn't Fit

Script: e194e3e6b5fd
Designed so far: line 197 of 197

By `visual-director`, 28 December 2026. For `film-builder` and `sound-director`. The seven laws, the five key shots, the returning cameras and the account captions are in `production-prompt.md` and stand as they are; this sheet says what is in the picture. **All times are seconds of the film** (voice v7, `film/words.json`), good to about .15 s. "Tried" means that I have drawn it and looked at it; everything else is a plan.

- **Palette:** pale limestone and plaster #CDBFA0 to #C9B79A, 38 percent; shadow stone and granite #7C7566 to #4A4744, 30; black, 14; winter sky and water #B9C4C9, 10; cloth, skin and wood, 5; paper #E9DFC8, 3 (much more in the last third).
- **Accent:** the flame, #FFB45E at its edge, and nothing else in the film is that colour. The light it throws is paler, #FFCE9A, so that stone stays grey and skin stays skin: in the first rough stills everything was orange, and then nothing was. Two small guests: red granite #8E4A3A for the coffin, lacquer red #D81E28 for the bar on our name plates.
- **How the light changes:** full day while he digs; the day shrinks to a dot (349.8); one lamp at the slab; candles that somebody carries (418 to 614); a dozen candles and dust for the ox; one blue night in the sand; one candle on a table for the quarrel of the books; and in the last minute a candle that goes away from us.
- **What keeps returning:** a gap with a light on the other side. The slab, the straw slot, the hole in the sand, the tomb at Thebes, the empty place between two men, the white space at the end of a column, the empty name plate: each time somebody could be there, and each time we are told who is not. And a big hand, open.
- **What no other film would have:** light is credit. A face is lit when somebody has written the man down, the giant holds everybody else's light for fifteen minutes, and at the end he lies in the dark and is lit by a candle that belongs to a man whose name he never wrote.

## For the builder, before the shots

### 1. People: one skin, found once and carried by its bones

The rough stills had dolls because a person was forty separate pieces, and every joint was a seam. In `film/new/` a person is a **list of soft shapes that melt into one another, and one surface is worked out over all of them**. A finger that bends has no joint to show, a palm on stone goes flat, and cloth lies in one piece from shoulder to wrist.

- `clay.js`: the shapes, the melting, the search for the surface, skin that lets red light through at the edge of a shadow, paint that goes dark by itself in creases; and `bind` and `carry`, which move a surface that has been found by its bones.
- `palm.js`: the hand. Bones, pads, tendons, nails, the three lines of the palm, and poses that blend: `flat`, `rest`, `offer`, `grip`, `fist`.
- `face1818.js`: six skulls, thin lids that move by themselves, brows, beards and moustaches of single hairs, the turban.
- `folk1818.js`: cloth with folds that run along a pull or across a crush, bare arms, caps, hair, the candle and its flame, and how to set a head or a hand on a body.
- `slab6.js`, `gapA.js`, `argB.js`, `fairB.js`, `coinB.js`: the stills that count. (`argA.js`, `fairA.js`, `coinA.js` are the tries before; do not build from them.) `tri.py` lays the real pyramid's outline over a still and measures. `surface.js` has two new kinds, `granite` and `lime`. `t_hand.js`, `t_head.js`, `t_body.js`, `t_carry.js`: the tests and the stopwatch. `mk.py` and `st.sh` draw them from a copy of `studio/scene3d/`; the set names go into `MOD` in the copy's `film.js`.

**What a frame costs, measured** on 28 December 2026 on this machine, picture 1,600 wide inside, second and later frames. Four drawings at the same time cost the same per frame as one alone (tried with Argian: 1.36 to 1.41 s), so these are the numbers for the film.

The last two columns are added up from the parts in the next table.

| people in the picture | only drawing | every surface found again on every frame, at a medium distance | the same, close |
|---|---|---|---|
| one | **.90 s** | 2.4 s | 4.7 s |
| two | **1.02 s** | 4.0 s | 8.6 s |
| five | **1.50 s** | 9.1 s | 20 s |

| finding one surface | close | medium | whole figure |
|---|---|---|---|
| a hand | .48 s (cell 1.6 mm) | .24 s (2.4 mm) | .11 s (4 mm) |
| Belzoni's head | 1.48 s (1.8 mm) | .58 s (2.8 mm) | .22 s (5 mm) |
| a long robe | 1.33 s (5.5 mm) | .44 s (9 mm) | .18 s (14 mm) |
| turban 2.0 s, once; 7,000 hairs of beard .03 s; both pairs of lids .003 s | | | |

**So a surface may not be found again on every frame** where a body moves: with two people that is 4 s a frame against a limit of 1.5. **Find it once and carry it by its bones.** I tried that with the hand (`film/rough/hands-second-try.jpg`: upper row found again in each pose, lower row found once, half closed, and carried to the same five poses): it takes **.004 s instead of .48** and shows no seam. The knuckles of the full fist go a little square, so a fist gets its own surface. A whole robe, found once with the arms half raised and carried by nine bones to three other poses, takes .007 s and does not tear at the shoulder (`film/rough/robe-carried-first-try.jpg`: red found again, blue carried). **So a frame of the film should cost about .92 s with one person, 1.05 with two and 1.6 with five**: that is the drawing plus the carrying, worked out, not yet drawn as a film. Not tried: a man lying down, a man getting up. The stills cost, a frame: pyramid on the cut .54 s, coin 1.05, fair seated 1.41, fair dark 1.48, Argian close 1.62, `gapin` 1.66, `gap` 1.78 (2.13 while a light moves, because every shadow is then drawn again). The crowd in `fair` moves as whole shapes, so its getting up costs nothing more. The two gap pictures and Argian are over the limit of 1.5 s: draw the shadows of the resting lamp only once, and take the coat at 9 mm instead of 6.

**Rules for using them.** (a) Find a surface once for each pose family, in the middle of the movement, and carry it at most 45 degrees at a joint; past that, change to the next one on a cut or behind another object. Lids and hair move by themselves and cost .003 and .03 s. **Not solved: a mouth that talks.** Jaw and lips are part of the one skin, so either the head is found again (.6 s at medium) or it gets a jaw bone; try that first at 166 to 168 and 151. (b) Cell size follows the picture: a hand that fills the frame 1.4 mm, a face at medium 2 mm, a body at full size 6 to 8 mm, a man in a line 14 mm and never again after the first frame. (c) What is touched pushes back: give the coin, the stone, the floor to the hand as a carving shape (`cut`), so that flesh goes flat against it. (d) The bump of the skin hangs on the bone and not on the room, or it swims.

### 2. The six faces and the hand: what has to be made new

Drawn: `film/rough/six-heads-third-try.jpg`, in front, from the side and from behind. Six men with ordinary faces, told apart by age, beard, build, what is on the head, and what they do. The first two sheets made them different by pushing noses and jaws; that was wrong, and the numbers are pulled back towards life.

| who | how you know him from behind and at phone size | skull and face, as built (`FACE` in `face1818.js`) | what the builder still has to make |
|---|---|---|---|
| **Belzoni** | the widest shoulders, a pale turban .33 m wide, a beard that shows on both sides of the neck | broad, a long straight nose 1.09, lids that cover a third of the iris (.50), moustache turned out at the ends, beard to the chest | the beard in locks and not in single threads; the band on the turban; wide eyes for line 114 (lid .95); jaw and beard moving together at 166 |
| **Salt** | narrow, a white collar up to the ears, brown hair combed forward | fine-boned, fair, thin lips .72, about forty | the bald patch is gone: hair now grows from one map of the scalp (`scalp`); the collar with two points |
| **the deputy** | a wide triangle, the biggest turban (.37 m), a full grey beard | heavy, sixty, a clever tired face, lids half down (.50) | the sitting robe in one piece with the bench; a thumb and a string of beads |
| **Athanasi** | small, a red felt cap, black hair in the neck | young, round, quick eyes, a small moustache, corners of the mouth up | the left brow alone up 3 mm (168); the bare back of 163 and 175 with shoulder blades that slide |
| **Finati** | lean, a red turban, wound high | an older man, lean, a small bridge on the nose, crow's feet, grey stubble and moustache | the scar through one brow; the turn of 159 and 160 with eyes, head and shoulders one after another |
| **Argian** | very tall and thin: long forearms, collarbones, a cotton cap, always folded | about thirty, an ordinary good face, a beard of a few days, tired and thinking; all numbers between .92 and 1.06 | getting up on carried bones; the light climbing up him; a mouth that talks at 194 |
| **the hand** | Belzoni's: a scar at the base of the thumb, 1.17 times an ordinary hand; Argian's: thinner by 15 percent, long | one skin; five poses; nails, tendons, veins, the three lines of the palm, which now lie on the skin and no longer break off in a hole; the wrist bone is a rise and not a ball | the pinch for the straw (82) and for the pen (117); the scar; dirt under the nails; what is held pushes the flesh in (`cut`) |

Everybody else at the fair, at the heap and in the sand is grown the same way from other numbers, 5 to 14 mm coarse, and has no eyes in the light.

### 3. Eleven things that hold for every shot

**0. The law of this film: nobody is drawn as a type** (V16). It holds for every people and every small part: Argian, the deputy, the diggers, the children, the crew who shout at 742, the Italian, the English officer, the crowd at the fair. Proportions from life; calm eyes with the lids at rest; an ordinary nose and mouth. What is special about a man is in his body, his hands, his clothes and what he does, and **never in a feature made bigger**. In `FACE` no number for a nose, a mouth, a jaw or a cheek goes below .7 or above 1.2. Nobody is lit from below, unless the light really lies on the floor, and then not in close-up. The question before any face goes into the film: would his grandchildren hang this picture on the wall?

1. **Candlelight is #FFCE9A, not amber.** Flame core #FFE2B0 times 4, edge #FFB45E. One flame has one shadow light. Flicker: intensity times 1 +.05 sin(9t) +.03 sin(23t), position still, unless somebody carries it: a flame that shifts by itself makes every shadow be drawn again, .1 to .35 s a frame.
2. **Granite is not `rough`.** `kind:"rough"` makes it glitter like foil. It needs its own surface: roughness .22, clearcoat .3, flecks in the colour and none in the height.
3. **Limestone courses:** real rows of blocks (instanced, 5 to 15 percent apart in length, tone and tilt), never one flat side with lines on it.
4. **Contact:** `ao=.9` in every shot, `aoR` a third of the smallest thing that matters.
5. **Depth:** in every place something stands within a metre of the lens, black or soft.
6. **Three things live** in every shot, at three speeds. They are named in the tables.
7. **People of the background** have no eyes in the light (production prompt, 6). Turn them, hat them or stand the sun behind them. Never paint a face away.
8. **Hands:** thumbs on the right side (lesson 33). In `palm.js` `s=1` is a right hand. A hand always has an arm, and the arm a body, or the frame cuts it at the wrist's sleeve.
9. **Type** as in production prompt 8. `Type:` in a shot gives the words; they are copied from the script.
10. **RECONSTRUCTION** and the account caption are on in every shot with people unless the shot says otherwise.

**Added on 28 December, after the pages were seen.** The granite passage is dressed, not polished: Petrie, who measured it, found "none of it polished" {P11}, though Richardson had called it "polished as smooth as glass" {D1}. So a lamp gives it a soft sheen and never a mirrored flame; the two approved gap stills are the measure. The lid and the coffin stay polished. Every printed page that the film quotes has now been seen and may be drawn (`pages.md`); the slip in Q13, "do to with", stays on a drawn page and is put right in our own lettering.


**Added on 28 December, after the pages were seen.** The granite passage is dressed, not polished: Petrie, who measured it, found "none of it polished" {P11}, though Richardson had called it "polished as smooth as glass" {D1}. So a lamp gives it a soft sheen and never a mirrored flame; the two approved gap stills are the measure. The lid and the coffin stay polished. Every printed page that the film quotes has now been seen and may be drawn (`pages.md`); the slip in Q13, "do to with", stays on a drawn page and is put right in our own lettering.

# The giant, 0.0 to 46.2

## Shot 17 | line 21 | 9.1 s | Giza, the east side
Set: `giza`, cam=shade (new)
Says: "nearly out of money"
Reads: a big tired man weighs a thin purse in his hand, puts it away and sits down in the shade of one stone; then we go up and up a pyramid behind him, with a second pyramid beside it
Hits: the purse gives one single clink on "money" 88.8, his shoulders come down, and the thing he is up against does not stop: its point arrives only at 95.6
Job: how little he has, how big it is
Eye: the purse; his turban; then upwards, always upwards
Size: vast, in one move that begins close
Camera: fov 30 to 52, begins .7 m from the purse, 1.2 m high; from 90.0 it backs off 9 m and tilts up 58 degrees; the point comes in at 95.6, after "up"
Sound: one clink at 88.8; cloth and stone as he sits; wind that gets thinner as we climb
Light: winter sun from behind the pyramid's left shoulder: he sits in the shade of the block, the face above is in raking light
Air: haze that turns the top half paler; two kites far up, slow
Lens: ap 9 on the purse, 1 on the pyramid; ao=.8 aoR=.3
Still: he, from 91.1, because only our eye climbs
New: 88.8 the clink; 91.1 he is down; 92.3 THE SECOND PYRAMID; 94.5 THE GREAT PYRAMID, on the right; 95.6 the point
Type: THE SECOND PYRAMID at 92.3 and THE GREAT PYRAMID at 94.5, each standing beside its own pyramid

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the thin purse | HERO, "nearly out of money" | the linen of shot 13, .13 m, but flat: two coins make two small bumps, roughness .95 | the £ tag is gone, only its thread is left | shade light, blue from the sky | tossed 3 cm and caught, one clink; put away by 90.3 | weight, bump mapping |
| Belzoni | small beside one stone | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); 1.99 m beside a block 2.1 m high | dust to the knee | shade; a sun edge on the turban | sits in 1.1 s, shoulders fall .2 s later; head goes back at 95.0 | weight, rim light, follow-through |
| the second pyramid | he looks up at it, and it does not end | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95; smooth cap #D8CDB2 with a torn lower edge | streaks where blocks went down it | sun rakes across from behind left, every course throws a line of shadow | still, because it is the thing that is not to be moved; cloud shadow crosses at 12 m a second | procedural instancing, wide lens, volumetric fog, soft shadows |
| the Great Pyramid | "right next to the Great one"; on the right, nearer, flat and broken at the top | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95, 5 percent browner, no cap | the point is missing, a small platform is left | the same sun, its lit side | still, because it has to be told apart by shape | silhouette, parallax |


## Shot 18 | line 22 | 5.7 s | Giza, the stone beside him
Set: `giza`, cam=knock (new)
Says: "if it's even hollow"
Reads: a big man knocks on a huge stone with one knuckle and lays his ear against it, as if somebody might answer
Hits: he knocks on "hollow" 100.8, and the wall gives him nothing at all: he, who knows stone, cannot tell either
Job: nobody knows what is in there, in one gesture that everybody has made on a wall
Eye: the knuckle, then his closed eyes
Size: close
Camera: fov 24, 1.1 m high, 1.2 m away, along the stone, so that it fills the right half and goes out of focus into the distance; pushes 4 cm
Sound: one knock, dry and dead, 100.8; no echo; then the wind
Light: open shade: blue-grey from the sky, a hot line of sun on the upper edge of the block
Air: dust falls from under his knuckle
Lens: ap 11, focus on the knuckle, then on the ear; ao=.8 aoR=.03
Still: the stone, because it does not answer

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| his knuckle on the stone | HERO, "hollow" | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb; first finger bent; build, subsurface scattering: in `clay.js` | skin thick and pale on the knuckle | blue shade from above, warm bounce from the sand below | draws back 4 cm in .2 s, one knock, stays touching | subsurface scattering, anticipation, contact shadows |
| the block | "one of the wonders of the world" from 20 cm | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95: shells in it, 5 to 20 mm, tool marks 3 mm deep; build, displacement: the block's face is a grid moved by noise, 12 mm deep | a hollow at shoulder height where people have leaned for ages | sun on the top edge only | still, because it says nothing; a pinch of dust falls .4 s after the knock | bump mapping, displacement, contact shadows |
| his face | he listens | the head of shot 14, skin #C98F6B, roughness .5 | sweat has cut two clean lines through the dust | bounce from the sand | ear to the stone at 101.2, lids close, breath held 1 s | bounce light, ambient motion |


## Shot 19 | line 23 | 5.1 s | Giza, from the top of the second pyramid
Set: `giza`, cam=above (new)
Says: "never found one"
Reads: far below, a crowd of tiny men in long coats walks round the foot of a pyramid with notebooks, while its huge triangular shadow sweeps over them, and one by one they close the books and leave
Hits: on "found" 105.9 the last notebook shuts, and the shadow has gone right round: they gave it days and it gave them nothing
Job: many clever people, much time, no door
Eye: the shadow's point as it sweeps from left to right through the crowd
Size: vast
Camera: fov 44, from the cap, 136 m up, looking down the slope 48 degrees; turns 6 degrees with the shadow; a day and a half in 4 seconds
Sound: pages, many, small and dry, like birds; the last one shuts alone at 105.9
Light: one sun that runs: low left, high, low right; the shadow is the only big shape
Air: heat off the sand, pale #D9CDB0
Lens: ap 0; ao=.6 aoR=3
Still: the edge of the cap under us, because we are the pyramid here

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the pyramid's shadow | HERO: it is the clock, and it is what they cannot get past | shade #7C7566 on sand #C6B38A, grains 1 mm, roughness 1, edge soft over 1.5 m | it has done this for four thousand years | the running sun makes it | sweeps 110 degrees from 101.9 to 105.9, fast and then slower | light change, soft shadows, silhouette |
| the scholars | "a whole crowd of scholars": at least a dozen | long coats #2C2A2E to #4A3A30, hats; 1.7 m, 20 px high, each with a white notebook .2 m, roughness .95 | coat-tails sandy | sun from the side that is running, each with his own small shadow | twelve men in three groups go round in steps .5 s apart; books shut from 104.6 to 105.9, one after another | procedural instancing, silhouette, ambient motion |
| the slope under us | the height, and that we are looking from up there | casing blocks #D8CDB2, 1.2 m, roughness .5 | chips along the lower edge | rakes from every side in turn | still, because everything else runs | bump mapping, wide lens, parallax |


## Shot 23 | line 27 | 6.1 s | Giza, round the corner
Set: `giza`, cam=corner (new)
Says: "there's a door behind them"
Reads: the big man gets up off his stone, walks round the corner of the pyramid with his hand on it, and finds a hill of fallen stone lying against the next side
Hits: on "door" 125.9 the heap comes out from behind the corner, and he stops with his hand on the last good block: he has seen something that a whole crowd walked past
Job: his idea; and we see stones and no hint of a door
Eye: his hand on the wall, then the heap
Size: wide
Camera: fov 40, 1.5 m high, walks 6 m behind him and swings 25 degrees round the corner, lands at 125.9
Sound: his steps in gravel, his palm along the stone; a small stone rolls down the heap by itself at 126.3
Light: from shade into flat winter sun from the left as we pass the corner
Air: wind lifts sand along the foot, 30 cm high
Lens: ap 2, focus on him; ao=.8 aoR=.3
Still: the heap, except for the one stone

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the heap of fallen stone | HERO, "the stones that have come down" | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95 blocks .4 to 2.4 m, 900 of them, mortar and sand between, 13 m high in the middle; build, physics: a rolling path with three bounces | broken faces paler than the weathered ones | sun from the left, black gaps between the blocks | one stone of .2 m rolls 4 m down, 126.3 to 127.4 | reveal, procedural instancing, physics, contact shadows |
| Belzoni | he sees it | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried) | sand on the seat of his coat | steps out of shade at 124.6 | .95 m a second; stops at 125.8, the coat swings on .2 s; looks to the right at 127.2 | weight, follow-through, rim light |
| the corner of the pyramid | we do not see until he does | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95, edge worn round, blocks 1.1 m high; build, bevelled edges: noise on the edge, 4 cm | polished by hands at one height | bright on one side, blue shade on the other | slides out of the picture to the left in 1.2 s | parallax, reveal, bevelled edges |


## Shot 27 | line 33 | 6.9 s | outside Cairo, a road with a view
Set: `giza`, cam=lie (new)
Says: "off to look at a mountain"
Reads: a giant points at far hills and two important men look where he points; behind their backs a donkey goes by the other way, with his tent and his hatchets on it
Hits: on "grander" 150.2 the donkey with the tent crosses behind them, and neither of them turns round: the lie works
Job: a secret we are let in on
Eye: his long arm; from 149.6 the donkey, moving against the look of the two men
Size: wide
Camera: fov 36, 1.5 m high, 9 m away; still, so that the donkey is the only thing that crosses
Sound: a donkey's small quick hooves from 149.4, going away on the right; one of the men says "ah" without a word
Light: morning sun from the left; hills blue
Air: dust off the hooves
Lens: ap 2, focus on the three men, donkey a little soft; ao=.7 aoR=.3
Still: the arm: he does not dare to take it down before the donkey is gone
Type: nothing new; the account caption changes to AS BELZONI TELLS IT on the cut

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the donkey with the tent | HERO: the truth goes past | grey hair #8A8378, 1.15 m; a white canvas tent roll 1.6 m long, six short hatchets, roughness .95 | the tent patched, the pack saddle rubbed shiny | sun from the left | trots left to right at 1.6 m a second, 149.4 to 152.6; the roll bounces .15 s late | silhouette, follow-through, parallax |
| his long arm | "a mountain": the wrong one | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow, .82 m of arm, one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb at the end | the cuff too short | sun from the left on the hand | up on "mountain" 148.0, held, shakes 5 mm from tiredness at 151.5; at 152.2 his eyes go to the donkey and back | weight, silhouette |
| two men of Cairo | they believe it | robes #6A5A78 and #3E4A3C, silk sheen .5, large clean turbans, 1.65 m, seen from behind | never carried anything | sun from the left, silk edges bright | heads follow the arm, .15 s apart; one nods at 150.8 | sheen, follow-through |


## Shot 28 | line 34 | 4.8 s | Giza at dusk, alone with the tent
Set: `giza`, cam=alone; flash `fair` cam=stage (new) 155.4 to 156.4
Says: "the laughter of all the world"
Reads: a giant alone with a rolled tent before a dark wall of stone; for one second a wall of black heads shakes with laughter, facing us; then he is alone again
Hits: the laugh that was cut off at 17.3 is heard to its end here, on "laughter" 155.4, and his hand closes round the tent: he knows what being laughed at for a living is
Job: what he loses if there is no door
Eye: the hand; the shaking heads; the hand again
Size: medium
Camera: fov 28, 1.4 m high, 4 m away; still, both times his place in the frame is the same
Sound: the end of the laugh from shot 4, .9 s, loud, then none; wind
Light: last light from the right, blue in the shade; the flash is the glowing canvas
Air: dust; pipe smoke in the flash
Lens: ap 6, focus on him; ao=.8 aoR=.2
Still: he does, all through, because he is thinking of it
Type: "the laughter of all the world" in the serif, 154.9 to 157.4

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Belzoni with the tent under his arm | HERO: he is the one they would laugh at | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); the roll of canvas 1.6 m, his fist round the rope | knees grey, a rope end chewed | last sun from the right on one side of his face, the other side blue | hand closes at 155.6; chin sinks 2 cm at 156.6; loose turban end moves in the wind | rim light, weight, ambient motion |
| the laughing crowd, from the stage | "all the world" | twenty black heads and bonnets in front of a bright tent mouth, .25 m each, roughness 1 | the same hats as in shot 4 | from behind them, white | shake 3 cm at 5 to 7 a second, each differently | silhouette, procedural instancing, light change |
| the pyramid's foot | what he bets against | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95, blue in the shade | streaked by old falls | none, it is the dark behind him | still, because it can wait | volumetric fog, silhouette |


## Shot 30 | line 36 | 2.1 s | Giza, flat to the horizon
Set: `giza`, cam=bare (new)
Says: "It isn't"
Reads: the green field is gone; there is nothing but sand and bare rock to the horizon, and the words PERMISSION TO DIG turn white
Hits: on "isn't" 165.2 not one blade of green in the whole picture; on "dig" 166.0 the permission turns white: he has it
Job: a joke, told by a cut
Eye: where the field was: rock; then the words
Size: vast
Camera: fov 40, .6 m high, still
Sound: the lark is cut off; wind on rock
Light: noon, hard, from high left
Air: one thread of sand runs along the ground
Lens: ap 0; ao=.6 aoR=.4
Still: all of it, because nothing grows here
Type: PERMISSION TO DIG crosses the cut in the same place and turns from grey to white at 166.0

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the bare rock | HERO, "It isn't": nobody has ever ploughed here | rock #B7A888 in low steps, sand #C6B38A, grains 1 mm, roughness 1 between, roughness 1; build, displacement: ground grid moved by noise, 15 cm steps | wind has rounded every edge | noon sun, short black shadows | sand runs over it at .8 m a second | bump mapping, displacement, wide lens |
| the permission | "So he can dig" | the film's own type, 50 px | stays from the last shot | none, it is ours; grey to white | the change takes .2 s, on the word | light change |


## Shot 49 | line 60 | 2.8 s | his own pistol
Set: `giza`, cam=reply (new)
Says: "says hello back"
Reads: a giant looks at the sky, sighs, holds up a pistol without looking at it and fires it into the air
Hits: on "back" 277.9 his own puff of smoke goes up, over his own heap: now everybody knows where to come
Job: a man who has to be polite
Eye: his face, then the muzzle
Size: medium
Camera: fov 28, 1.2 m high, 2.4 m away, from low, sky behind him; still
Sound: a sigh through the nose at 276.6; a click; a small crack at 277.9, close, no tail
Light: sun from the right, sky #B9C4C9 behind
Air: his smoke goes past his face
Lens: ap 6, focus on his eyes; ao=.7 aoR=.05
Still: his face when the shot goes off: not a blink

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| his pistol | HERO, "gets out a pistol" | flintlock, walnut #4A2F1C roughness .4, barrel #3E3C3A metalness 1 roughness .35, .38 m, small in his hand | the brass cap at the butt is worn yellow | sun from the right along the barrel | up in .5 s to 276.9; kicks 4 cm at 277.9; sinks | metalness, anticipation, weight |
| his face | he would rather not | the head of shot 14, one brow 4 mm up | dust, an unhappy moustache | sun from the right, half of it bright | eyes go up to the other pyramid 276.1, then to the sky; shoulders fall with the sigh | key light, follow-through |
| the smoke | "hello back" | white #EDEAE2, 18 puffs, opens to .7 m | bitter: he closes one eye to it afterwards | lit from the right, pale blue on the left | leaves the muzzle at 6 m a second, slows, drifts left over his face by 278.4 | volumetric smoke, self-shadowing |


## Shot 52 | line 63 | 5.3 s | at the foot of the Great Pyramid
Set: `giza`, cam=nextdoor (new)
Says: "So he goes and looks at where it is"
Reads: the same man stands in front of the other pyramid like somebody in front of a neighbour's house, one hand flat on its stone, and looks up at its open door
Hits: on "door" 291.7 the entrance is there, up on the left, open and black for anybody to see
Job: the simplest idea in the film
Eye: his palm; up; the black opening
Size: wide
Camera: fov 46, .5 m high, 5 m away, looking up past him 30 degrees
Sound: only his footsteps, eleven of them, and his palm
Light: morning, sun from the left and above
Air: one kite, turning
Lens: ap 0; ao=.7 aoR=.4
Still: the pyramid, because it has had its answer in front for everybody all the time

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the entrance next door | HERO, "The Great Pyramid's got a door" | two pairs of great leaning blocks over a dark opening, #CDBFA0, 4 m wide in all, roughness .95 | people have been going in for ages: a worn path of stones leads up | sun from the left, the opening black | still, because it is just there; a swallow goes in at 292.2 | silhouette, contact shadows |
| Belzoni with his palm on the stone | "So he goes and looks" | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb on a block 1.2 m high; blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow | the scar turned to us | sun from the left on the back of the hand | walks in 290.2 to 292.8, palm first, then the eyes, .3 s later the head | weight, follow-through, contact shadows |
| the courses above him | how high it goes | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95, 5 percent browner, each course 1 m, every edge broken | climbed by hundreds of boots, worn in one line | raking, from the left | still, because they are the wall of the picture | wide lens, procedural instancing, bump mapping |


## Shot 53 | line 64 | 2.4 s | the Great Pyramid, from close under it
Set: `giza`, cam=plumb1 (new)
Says: "It isn't in the middle"
Reads: a thin line drops from the point of the pyramid to the ground, and the door stands plainly to the left of it
Hits: on "middle" 296.4 the line lands, and the door is beside it by three times its own width: everybody can see it now
Job: the click
Eye: the end of the line coming down; then the door to its left
Size: wide, from the ground
Camera: fov 62, .4 m high, 26 m from the foot, looking up 38 degrees: from here 24 feet is a tenth of the frame (P7, our sum); drawn back 6 m from 295.5 so that the point comes in
Sound: a string plucked once, very dry, when the line lands
Light: sun from the left
Air: clear
Lens: ap 0; ao=.6 aoR=.5
Still: the stone, because the line has to be the only thing that moves
Type: THE MIDDLE on the line at 296.4

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the line | HERO, "the middle" | ours: white, 3 px, with a small weight at the end | nobody, it is the film's own | none, it is flat and clear | falls from the point in .55 s, weight swings twice, 296.0 to 297.2 | ease out, follow-through |
| the door | to the left of it | black opening under leaning blocks, 1.1 m wide, limestone #CDBFA0 roughness .95 | worn sill | sun from the left | a thin ring of ours closes round it at 296.8, .35 s | light change, silhouette |
| the face | the whole width, both edges in the picture | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95, broken point | its two sides run up equally left and right | sun from the left, courses ruled in shade | still, because it is the ruler | wide lens, procedural instancing |


## Shot 54 | line 65 | 3.1 s | the second pyramid, from close under it
Set: `giza`, cam=plumb2: shot 53 again at the other pyramid, to the pixel
Says: "he's been digging in the middle"
Reads: the same line drops down his own pyramid, and lands exactly in his own hole; an arrow EAST points left, where the neighbour's door was
Hits: on "middle" 300.2 the line goes straight into the hole he dug: he has been neat, hard-working and wrong
Job: the mistake, laid over the answer
Eye: the arrow, to the left; the line; the hole
Size: vast
Camera: fov 62, .4 m high, the same distance and angle as shot 53, the same point in the same place; still
Sound: the same string, one tone lower, at 300.2
Light: sun from the left, as before
Air: clear
Lens: ap 0; ao=.6 aoR=.5
Still: everything, so that the two pictures can be laid over each other
Type: EAST with an arrow to the left at 298.6; THE MIDDLE stays on the line

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the line into his hole | HERO, "digging in the middle" | ours, white, 3 px, the same weight | the film's own | none, flat and clear | falls 299.5 to 300.2, goes into the black and is gone | ease out, silhouette |
| his hole and his heap | the wrong place, neatly dug | #8F846F hole .9 m, cleared stones stacked left and right, roughness 1 | a week and more of sixty men | sun from the left | still, because it is only being looked at; dust runs for .4 s when the weight arrives | contact shadows, bump mapping |
| the ghost of the other door | where it should be | a ring of ours, thin, 2 px, at the height and place of the door in shot 53 | nobody yet: an untouched part of the heap | none, flat and clear | comes in at 298.8, .35 s, fades at 300.6 | reveal, ease out |


## Shot 55 | line 66 | 6.8 s | along his own heap
Set: `giza`, cam=marks (new)
Says: "about thirty feet from the first place"
Reads: he looks along his heap: here is a patch of loose stones with his hole, then hard stones, and there, ABOUT 30 FEET to the left, another patch of the same loose stones
Hits: on "marks" 305.8 a few stones on the second patch slide by themselves, exactly as the first ones did
Job: the same sign, twice; the second one nobody has touched
Eye: his face, his look; along the heap to the left; the second patch
Size: wide
Camera: fov 34, 1.6 m high, his head turns first at 301.3, then the camera slides 9 m to the left along the heap, lands at 305.5
Sound: his breath; the slide of small stones, the same sound as at 186
Light: sun from the left, so the second patch is the brighter one
Air: a little dust from the slide
Lens: ap 2, focus on the heap; ao=.7 aoR=.2
Still: he stands and does not pace it out
Type: ABOUT 30 FEET at 303.2, along the ground between the two patches

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the second patch of loose stones | HERO, "the same marks, all over again" | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95 chips .1 to .4 m, paler, dry sand between, 4 m wide; build, physics: as in shot 34 | nobody yet; wind has blown sand into it | sun from the left | six stones slide .8 m, 305.8 to 306.5 | reveal, physics, particles |
| the hard stones between | loose, solid, loose | the same stones in white mortar, 9 m of them, roughness 1 | old rain has set them | sun from the left, no gaps | still, because they are set like cement | bump mapping, parallax |
| Belzoni's head and shoulder | he sees it | cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow | dust on one cheek | sun from the left on his eyes for the first time today | eyes at 301.2, head 301.3, shoulders 301.6; breath stops at 305.8 | follow-through, anticipation, rim light |


## Shot 56 | line 67 | 4.6 s | Giza, his face
Set: `giza`, cam=pleased (new)
Says: "my pyramidical brains"
Reads: a big bearded man, very close, tries not to look pleased with himself, and fails; beside him: "my pyramidical brains"
Hits: on "pyramidical" 310.3 one corner of the moustache goes up: his face has been heavy for five minutes and now it is not
Job: we like him
Eye: the corner of his mouth, then his eyes
Size: close
Camera: fov 24, 1.75 m high, 1.3 m away; pushes 5 cm
Sound: wind; one breath out through the nose at 309.0
Light: sun from the left, bounce of pale sand from below
Air: clean
Lens: ap 11, focus on the nearer eye; ao=.7 aoR=.03
Still: his body and the turban
Type: "my pyramidical brains" in the serif, right third, 310.1

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| his face | HERO, "Hope returned" | the head of shot 14, skin #C98F6B roughness .5, lids a little higher | dust in the brows, a clean line where a tear of sweat ran | sun from the left; sand light from below fills the eye sockets | lids lift 1 mm at 308.1; left corner of the mouth 3 mm up at 310.2; the brow follows at 310.6 | key light, bounce light, ease out |
| the moustache and beard | the smile is hidden in them | 7,000 hairs, .10 m, #1D1511, a few brown | sand in it | sun edge on the left side | the turned-up end rises .1 s after the lip | anisotropic reflections, follow-through |
| the heap behind | where he will dig | pale and soft, limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95 | two weeks of digging have opened it | sun from the left | still, because tomorrow is soon enough; warm air goes by at .3 m a second | depth of field, bounce light |


## Shot 57 | lines 68-70 | 11.7 s | the line of men, a whisper
Set: `giza`, cam=whisper (new)
Says: "There's a word going round, in a low voice"
Reads: along a line of digging men a whisper passes from mouth to ear towards us; the word magnoon turns into madman; then a very tall shadow falls on them and every head goes down
Hits: on "madman" 322.3 his shadow falls across the line and the whisper dies: they stop talking when he comes
Job: what they think of him, and that he knows
Eye: the head that tips; the next; the next, nearer; the word; the shadow
Size: medium
Camera: fov 20, 1.5 m high, down the line of backs, very flat; still; focus walks towards us with the whisper, 9 m to 2 m
Sound: hatchets, lazier than before; a whisper that is only breath; at 322.3 both stop
Light: sun from the left, low; his shadow comes in from the left along the ground
Air: dust, thin
Lens: ap 14, the focus is the whisper; ao=.8 aoR=.08
Still: everybody from 322.6 to 324.1
New: 316.9 the word starts far off; 319.4 it is near; 320.5 magnoon; 322.3 madman and the shadow
Type: magnoon, small, in the serif, 320.5; it turns into madman at 322.3, twice as large

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the whispering heads | HERO, "There's a word going round" | seven necks, ears and skullcaps, #7A4A30 and #A8704C, roughness .6; no eyes in the light, a hand before each mouth | sun-cracked necks, one ear with a thread in it | sun from the left on ears and cheekbones | each tips 12 degrees to the next, .35 s, then his shoulders shake once; .5 s from man to man | long lens, depth of field, silhouette, follow-through |
| his shadow | "he keeps hearing it" | the shape of a turban and two shoulders, 2.6 m long on sand #C6B38A, grains 1 mm, roughness 1 | everybody knows whose it is | it is the lack of light, sun from the left behind him | slides over four backs in .9 s from 321.9, stops at 322.8 | light change, soft shadows, silhouette |
| the hatchets | "glad to start again" | iron #4A4642, new handles, roughness .4 | the new ones are already dented | a flash each, sun from the left | go down all together at 322.7, much too busily | metalness, ambient motion |


## Shot 58 | line 71 | 5.5 s | an Italian and his bag
Set: `giza`, cam=bag (new)
Says: "even he's ready to go"
Reads: a traveller in dusty clothes, seen from behind, shuts his bag, puts on his hat and lifts the bag to leave, with the pyramids in front of him
Hits: on "go" 328.4 the bag leaves the ground: he is going to miss it by a day
Job: remember the hat and the bag, because they come back twice when it matters
Eye: the bag, low, middle
Size: medium
Camera: fov 30, .7 m high, 2.4 m away, behind him; still
Sound: two buckles, 327.5 and 327.9; a donkey shifts its feet
Light: afternoon sun from the right
Air: clear, dry
Lens: ap 7, focus on the bag; ao=.8 aoR=.06
Still: the pyramids, because he has seen them now

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the traveller's bag | HERO, "ready to go" | carpet bag, .48 m, faded red and green stripes #8A3E34 #5A6B4A, roughness 1, leather corners, brass clasp | a corner mended with string, one big white dust ring from standing about | sun from the right | clasped 327.9, lifted at 328.4 in .5 s; heavy: his shoulder drops 5 cm | bump mapping, weight, metalness |
| the traveller, from behind | "An Italian traveller": a hat and a bag, never a face | travelling cloak #6E5A44 with a cape, wide straw hat with a green ribbon, 1.68 m, roughness .95 | dust to the elbows, sunburnt neck | sun from the right, hat shades his neck | looks up once more at 326.2, shakes his head, hat on at 327.4 | silhouette, follow-through |


## Shot 59 | lines 72-73 | 9.6 s | one dark block in the heap
Set: `giza`, cam=granite (new)
Says: "they come down on granite"
Reads: under the pale rubble hands uncover one dark, hard, smooth block that slopes down into the hill; the traveller, who was leaving, puts his bag down again
Hits: on "granite" 331.3 a hatchet rings instead of thudding, and the stone under the sand is dark; on "night" 338.3 the bag is back on the ground
Job: this one is different; he stays, and so do we
Eye: the dark wet-looking patch in the pale sand; its slope; the bag
Size: close
Camera: fov 28, .9 m high, 1.3 m away; three cuts, 332.4 and 336.2: hand, slope from the side with the pyramid's middle behind it, then the bag as in shot 58
Sound: thud, thud, then a clear ring at 331.2; hands on stone; the bag at 338.3
Light: late sun, from the right, low: the granite shines, nothing else does
Air: sand poured off by hands
Lens: ap 9, focus on the block; ao=.8 aoR=.05
Still: the block, because it has not moved since the king
New: 331.2 the ring; 333.8 the slope and a line of ours pointing into the pyramid; 336.3 he speaks to the hat; 338.3 the bag goes down

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the granite block | HERO, "granite" | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`), 2.1 m of it uncovered, sloping 26 degrees | one bright scratch from the hatchet, the only mark on it | low sun from the right runs along it like water | sand runs off it, 331.4 to 332.2 | clearcoat, Fresnel, particles, contact shadows |
| four hands clearing it | everybody wants to touch it | one skin each, #7A4A30 and one very large #C98F6B with the scar, roughness .6; build, subsurface scattering: in `clay.js` | nails broken | low sun from the right, warm edges | sweep left and right, .4 s each; the big one arrives last and lies down flat on it at 332.0 | subsurface scattering, follow-through |
| the bag | "one more night" | the carpet bag, .48 m, roughness 1 | still tied for the road | sun from the right, long shadow | goes down at 338.2, sinks into itself in .4 s; the straw hat is pushed back | weight, contact shadows |


## Shot 60 | line 74 | 2.2 s | three blocks
Set: `giza`, cam=noon (new; returns at 123, 174, 182, 183): not yet noon
Says: "three blocks"
Reads: three dark blocks stand in the cleared sand, one lying across two: it looks like the frame of a door, and the men step back from it
Hits: on "blocks" 340.3 the last sand runs off the one on top, and the shape is there: a doorway, still full of rubble
Job: let everybody see it a moment before it is said
Eye: the dark shape, left of the middle
Size: medium
Camera: fov 34, 1.5 m high, 7 m away; still: this is the frame of shot 61
Sound: sand; then nobody says anything
Light: morning, sun from the **left**
Air: a little dust
Lens: ap 2, focus on the blocks; ao=.8 aoR=.1
Still: the men, because they have seen it as well
Type: 1 MARCH on the plate at 339.3

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the three blocks | HERO, "three blocks" | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`), two sloping sides and one across, opening 1.07 m wide and 1.22 m high, filled with pale rubble | cleaned with a sleeve | sun from the left, the top edge bright | the last sand slides off, .8 s | clearcoat, silhouette, contact shadows |
| the ring of men | they see what it looks like | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin; nine near ones from behind, 1.6 to 1.75 m | hatchets hang | sun from the left on their left sides | one steps back at 340.4, the next .2 s later | silhouette, follow-through |


## Shot 61 | line 75 | 4.4 s | noon, the door
Set: `giza`, cam=noon
Says: "there's the door"
Reads: at noon, under three dark blocks, the last stone is pulled away from a square black opening as high as a kneeling man, with a whole crowd looking into it and a giant beside it: 2 MARCH 1818, NOON
Hits: on "door" 344.4 the last stone rolls out and the square is black: the only exactly square thing that anybody here has dug up
Job: triumph, for everybody in the picture
Eye: the black square, left of the middle
Size: wide
Camera: fov 34, 1.5 m high, 7 m away: shot 60 to the pixel; a push of 40 cm from 344.4 to 345.8
Sound: the stone; half a second of nothing; then thirty people glad at once, no words
Light: noon: the sun stands high behind the pyramid, so short shadows fall **towards us**, and every head has a bright rim
Air: cool dust comes out of the door, slowly, along the ground
Lens: ap 1, everything sharp; ao=.8 aoR=.1
Still: the place where Belzoni stands, on the left: nobody else is near it and nobody touches him, because at line 174 he will be taken out of this picture and nothing else will change
Type: 2 MARCH 1818, NOON on the plate at 342.7

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the door | HERO, "the door" | a square of black 1.07 by 1.22 m in Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`) | nobody for a very long time: a tongue of old sand on the sill | noon sun on the sill only, black behind | the last stone .5 m rolls out 343.9 to 344.4; cool dust follows it for 1.5 s | reveal, chiaroscuro, contact shadows, weight |
| Belzoni | he is not looking at us; he is looking at a door | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); 1.99 m, both hands open | everything he owns is on him | rim from behind, bounce from the sand on his face | goes down on one knee at 344.8, .9 s, palm on the sill | weight, rim light, bounce light |
| the crowd of diggers | everybody is there | fourteen sculpted, thirty instanced, cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin, two children on a block; the straw hat with the bag at his feet, on the right | a morning's dust | rims from behind | heads go down to the opening .1 s apart from 344.4; arms go up at 344.9, not all | procedural instancing, silhouette, follow-through |
| a kneeling man beside the opening | the ruler: it is as high as he is on his knees | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin, 1.24 m kneeling | he pulled the last stone out | rim from behind | falls back on his heels with the stone in his arms, 344.4 | weight, contact shadows |


## Shot 62 | line 76 | 3.7 s | the sand beside the door, then the print of 1819
Set: `giza`, cam=sheet (new); then `print`, 348.3 to 349.5
Says: "no gunpowder at all"
Reads: a sheet of paper with £20,000 on it lies face down in the sand and people walk over it; then an old engraving of the pyramid with two dark holes in the middle ringed and a small door to the left ringed
Hits: on "gunpowder" 347.7 a bare foot steps on the £20,000 sheet and goes on; the old engraving shows it: the wrong holes, and the door
Job: he has beaten all of them, and it is on paper
Eye: the sheet; the foot; the two rings, first the middle, then the left
Size: close
Camera: fov 28, .5 m high, 1 m away; still; the print: flat, pushed in 3 percent, its point where the point was in shot 34
Sound: gladness, near and far; paper under a foot; two dry ticks for the two rings
Light: noon from behind, the paper lit through: the big figures can be read backwards from this side
Air: dust and legs
Lens: ap 7 on the sheet; print ap 0
Still: the print, except for our rings
Type: 10 FEBRUARY TO 2 MARCH on the plate at 346.7

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the £20,000 sheet, face down | HERO, "no gunpowder": what others would have spent | the sheet of shot 20, #E9DFC8, .3 m, roughness .85; the figures show through, mirror-wise | trodden, a corner torn | noon sun through it from behind | blows 20 cm at 346.2, lies; a foot goes over it at 347.7 and it stays down | forward scattering, bump mapping, contact shadows |
| feet and robes going by | nobody cares about it | bare feet and hems, cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin | dancing a little | rims from behind | six pass, .3 to .5 s each | silhouette, depth of field, ambient motion |
| the engraving of 1819 | proof: he did dig in the wrong place first {C11} | the print itself, from the clean scan in `images/LICENCES.md`, title and tomb cut off; about 1,310 px of it, shown 1,100 wide at most, paper tone kept, roughness .85 | two hundred years of brown at the edges | even, no light of ours on it | two rings of ours, 2 px, close round the holes (348.5) and the door (348.9), .3 s each | reveal, ease out |


## Shot 98 | line 123 | 6.5 s | the day of the door
Set: `giza` cam=noon 599.0 to 600.3, then `room` cam=wallname, nearer
Says: "the day of the door"
Reads: the crowd at noon around the black door, 2 MARCH 1818; then the same date on the wall in his own letters
Hits: on "door" 599.8 the noon picture and the date on the wall say the same day, and by his own book he was not in this room on that day
Job: a small thing to raise an eyebrow at
Eye: the plate with the date; then 2. Mar. 1818. in the same place in the frame
Size: close
Camera: noon to the pixel; then fov 20 on the date, 1.6 m high, 1.8 m away; still; the light leaves the date at 604.1
Sound: the noise of noon, cut like a radio; then the room
Light: noon; candle
Air: as in shots 61 and 97
Lens: ap 1, then 5; ao=.7 aoR=.04
Still: the date

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the date on the wall | HERO, "the day of the door" | 2. Mar. 1818. in black #1E1A17 on pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud, letters .17 m high, roughness .9 | flakes round the 8 | candle from the lower left, sinks at 604.1 | light sinks 40 percent in .8 s | light change, bump mapping |
| the noon crowd | the other place with that date | shot 61 as it was, one second | dusty and glad | rims from behind | arms up, as at 344.9, for 1.3 s | silhouette, procedural instancing |


## Shot 137 | line 174 | 6.7 s | noon, and one man missing
Set: `giza` cam=noon: shot 61 to the pixel, with one man taken out
Says: "Belzoni was in Cairo"
Reads: the crowd round the black door at noon, exactly as before, but the place on the left where the giant stood is empty: IN CAIRO
Hits: on "Cairo" 854.5 his place is empty: the hero is gone from his own great day, and everybody is just as glad
Job: if this is true, the best picture of the film was wrong
Eye: the door; then the hole in the crowd
Size: wide
Camera: shot 61's place; the push of 40 cm again, 853.5 to 854.9
Sound: noon as before **with one voice less**: the deep one
Light: noon, as before
Air: as before
Lens: as before
Still: the empty place: no outline, no ghost, only trodden sand with nobody's footprints in it
Type: IN CAIRO on the plate over the empty place, 854.5

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the empty place | HERO, "Belzoni was in Cairo" | sand #C6B38A, grains 1 mm, roughness 1 and air, .9 m wide, 2 m high, between two men | nobody has trodden there | noon sun, no shadow falls there | the men on both sides look down at the door through where he would be, .1 s apart, 851.1 | reveal, silhouette |
| the crowd | it does not miss him | as shot 61, frame for frame, cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin | a morning's dust on them | rims from behind | heads down, arms up, as at 344.4 to 345.4 | procedural instancing, rim light, follow-through |
| the door | the same door | black in Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`) | the sill has a tongue of sand | noon on the sill | cool dust for 1.5 s | contact shadows, chiaroscuro |


## Shot 144 | lines 182-183 | 9.2 s | noon, and one man who looked
Set: `giza` cam=noon: shot 137; then nearer, right side
Says: "can't settle"
Reads: noon again with the empty place on the left; then on the right of the same crowd the man with the straw hat and the striped bag at his feet, who is looking exactly at that empty place
Hits: on "stayed" 917.8 the striped bag is on the ground and not on his shoulder: he saw who stood there
Job: we do not know, and there was somebody who did
Eye: the empty place, left; then the hat and the bag, right
Size: wide, then medium at 913.9
Camera: shot 61's place, still, to 913.9; then fov 20 from the same place, turned 14 degrees to the right
Sound: noon, further off; on 912.5 it stops, and only one man's breath under a straw hat
Light: noon
Air: dust
Lens: ap 0; then 5, focus on the hat
New: 909.8 the empty place; 912.5 the sound stops; 913.9 the hat; 915.7 it turns; 917.8 the bag
Still: the empty place: we do not fill it

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the hat and the bag | HERO, "That Italian was ready to go, and then he stayed" | straw hat with a green ribbon, striped carpet bag, .48 m, cloak #6E5A44; from behind; roughness 1 | packed for two days now | noon rim from behind | the hat turns from the door to the empty place at 915.7, .5 s, and stays there; he pushes the bag 10 cm further back with his heel at 917.8 | silhouette, follow-through, reveal |
| the empty place | "Where Belzoni was standing at noon" | as shot 137, sand #C6B38A, grains 1 mm, roughness 1 | nobody has trodden there | noon sun from behind | still, because we cannot settle it; dust goes through it .4 m a second | silhouette, ambient motion |


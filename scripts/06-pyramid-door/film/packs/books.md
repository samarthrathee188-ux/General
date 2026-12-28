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

## Shot 20 | line 24 | 6.5 s | a room at night, one sheet of paper
Set: `books` dressing=plan, cam=sheet (new)
Says: "twenty thousand pounds, and explosions"
Reads: on a sheet under a lamp £20,000 is written very large; a hand draws a line from a barrel to the middle of a drawn pyramid, and dots it out as a blast
Hits: on "pounds" 111.3 the sum £20,000 stands there, as wide as the pyramid under it; on "explosions" 112.1 the line reaches the middle, and the nib spreads and makes a black star of ink there
Job: somebody means to blow it up, and has costed it; it is a plan and nothing has been lit
Eye: the sum, then the nib
Size: close
Camera: fov 28, .7 m above the table, tilted 40 degrees; goes along with the nib to the right, 12 cm
Sound: a steel-hard quill on paper; it spits at 112.1; men's voices behind a door
Light: one lamp, upper left, low; the rest of the room black
Air: lamp smoke
Lens: ap 8, focus on the nib; ao=.8 aoR=.02
Still: the paper, because the threat is only a drawing
Type: £20,000 is written on the sheet itself, 110.5 to 111.3, in our hand-drawn figures

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| £20,000 | HERO, "twenty thousand pounds" | iron ink #1A1512 on rag paper #E9DFC8, figures 60 mm high, roughness .4 while wet | written over once, for certainty | lamp from the upper left, wet strokes shine and go dull after 1.5 s | drawn in one go in .8 s, two lines under it | Fresnel, roughness variation, ease out |
| the drawn pyramid and barrel | "and explosions" | ruled lines #3A342C, .22 m wide, a small barrel with hoops at the left, paper roughness .85 | a cup has stood on one corner | the same lamp | the line runs 10 cm from the barrel from 111.6, arrives at 112.1; the blot grows to 14 mm in .4 s | reveal, bump mapping |
| the drawing hand | somebody: no face, no name | gloved cuff of grey silk #8E8A86, sheen .4, a hand half the size of his | a gold ring worn thin | lamp from the upper left | writes, lifts off at 112.5, leaves | sheen, contact shadows, follow-through |


## Shot 21 | line 25 | 3.3 s | the same table, one chair
Set: `books` dressing=plan, cam=chair (new)
Says: "who'd be in charge"
Reads: five men in fine sleeves all grab the same armchair at the head of a table and pull; it tips over and nobody has it
Hits: on "charge" 115.7 the chair goes over backwards out of five hands: nobody is in charge
Job: they are dangerous and they are ridiculous
Eye: the back of the chair
Size: medium
Camera: fov 32, 1.1 m high, 2.2 m away; still
Sound: five palms on wood, tap tap tap, .1 s apart, from 114.3; the chair falls at 115.8; a silence of embarrassment
Light: the lamp on the table behind the chair: dark sleeves with bright edges, no faces: the frame ends at their shoulders
Air: smoke of cigars, slow
Lens: ap 5, focus on the chair; ao=.9 aoR=.08; shutter=.5 from 115.4 to 115.9
Still: the table and the sheet, because the plan does not move forward either

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the armchair | HERO, "in charge" | gilt oak #6A4A24, 1.05 m, red leather #5A2A22, roughness .45, nails of brass; build, physics: turns about its back feet, 30 percent bounce | one arm already loose | lamp from behind, its carved edge glows | pulled left, right, left, 8 cm, from 114.4; falls back in .5 s, bounces 3 cm | physics, weight, metalness |
| five hands | five men who all want it | five different cuffs, five skins from #DDB295 to #A8704C, .19 m, roughness .5 | a ring, an ink stain, a glove, a bandaged thumb, long nails | edge light from behind | land .1 s apart; when the chair goes they all stay in the air for .6 s | silhouette, follow-through, hit stop |


## Shot 39 | line 48 | 4.4 s | the news sheet in the great folio
Set: `books` dressing=folio, cam=date and cam=foot (new)
Says: "Belzoni's opened the pyramid"
Reads: a very large, fine, nearly empty page with a date, 18 Février 1818; then one line in it lights up and beside it stands "has opened the second pyramid"
Hits: on "opened" 218.7 the line of French gets the light, word by word: on the page he has already won
Job: how good it looks on paper
Eye: the date, far right; then the lit line, left of the middle
Size: close
Camera: fov 26, .5 m above the sheet, 65 degrees down; still; hard cut at 217.9 from the date to the foot of the other column
Sound: a big sheet settles; nothing else
Light: one raking light from the left, white, a window: the paper has a skin
Air: clean
Lens: ap 6, focus on the lit line; ao=.5 aoR=.01
Still: the page, because it is so sure of itself
Type: "has opened the second pyramid" in the serif beside it, 218.7 to 220.2; caption off

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the lit line | HERO, "ouvert la seconde pyramide" | black type 4 mm high on heavy paper #EFE8D8, bitten 1/10 mm into it, roughness .8; set again from `pages.md` 3, line for line | rough edges, pale round spots, nobody has cut the corners | raking from the left; then a soft light of our own word by word | words brighten at 218.7, 218.9, 219.1, 219.4, .15 s each | light change, bump mapping |
| the great white margins | how grand it is | the sheet .70 by .52 m, print only in the middle half, roughness .8 | one thumb mark at the lower corner | from the left, a slow fall to grey on the right | the lower corner lifts 5 mm and lies down again, 1.5 s | bump mapping, soft shadows |
| 18 Février 1818. | the date of the news sheet | the same type, 4 mm, alone, far to the right | sharp, everything under it grey | from the left | still, because we have 1.3 s to read it; the light on it dims at 217.7 | light change, depth of field |


## Shot 45 | line 56 | 7.6 s | the break-in from the side, cut open
Set: `drawing`, cam=section (new)
Says: "only runs in for a hundred feet"
Reads: a line drawing of the pyramid's edge with a crooked tunnel running into it; small men hurry out of it; 100 FEET runs along it; it ends at a fall of stones and after that the paper is blank
Hits: on "hundred" 256.2 the measure runs along the tunnel, and on "across" 258.6 the stones close it: the tunnel stops and so does the drawing
Job: how far, and no farther
Eye: the front end of the measure, from right to left into the stone, and where it stops
Size: vast
Camera: fov 30, flat onto the paper; goes with the line, 1.4 of its frame widths in 4 s, slows at 258
Sound: hurried feet that get fainter as the men leave the drawing on the right; pen on paper; six stones, drawn, each with a scratch
Light: the paper under a north window, even; the ink is the dark
Air: none, it is a sheet of paper
Lens: ap 0; ao=.3
Still: the blank paper beyond the fall, because nobody knows
Type: 100 FEET, 256.2, along the tunnel

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the drawn tunnel | HERO, "a hundred feet" | brown ink #3A2A1C, line .5 to 1.2 mm, on paper #E9DFC8 roughness .85 | the hand hesitates where the walls are worst | even light, from the window on the left | draws itself from 254.6 to 258.0, two walls together | reveal, ease out, bump mapping |
| the drawn fall of stones | "the roof's come down across it" | nine blocks of hatching, 6 to 14 mm; build, physics: each drawn block drops 10 mm and turns 5 degrees | the pen has gone over them twice | the same window light from the left | fall in one after another, .12 s apart, 257.8 to 258.8 | physics |
| four small men | "gets everybody out" | ink figures 9 mm high, one much taller, roughness .85 | the tall one is last and counts them | the same light from the left | run out to the right, 252.7 to 254.4, one step every .25 s | silhouette, ambient motion |


## Shot 74 | line 92 | 3.7 s | his book, one sentence
Set: `books` cam=sentence (new; returns at 143, 145, 190)
Says: "That's all"
Reads: a big open book in the dark, the print too blurred to read, and in the whole of it one line is lit
Hits: on "book" 431.6 the light has shrunk to one line, and both pages round it have gone dark
Job: how much that is
Eye: the lit line, left page, a little above the middle
Size: close
Camera: fov 30, .9 m above the table, 60 degrees down; pulls back 15 cm in 3.7 s, so that the line gets shorter
Sound: a page lies down; nothing
Light: one candle outside the frame, left; it seems to narrow
Air: none
Lens: ap 5, focus on the line; ao=.6 aoR=.01
Still: the book

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the one lit sentence | HERO, "That's all" | one grey line of print 4 mm high and 110 mm long, unreadable here, on paper #E9DFC8 | nobody has underlined it | a line of light, 6 mm high, all else at 8 percent | the pool of light closes on it from 430.1 to 431.6 | light change, reveal, chiaroscuro |
| the book | "Belzoni's book" | book 1, G. Belzoni: quarto, .30 by .24 m open to .50, calf spine #5A3A26, paper #E9DFC8, roughness .85 | opened a hundred times at the pictures and never here: the page still lies stiff | candle from the left on the gutter and the edges | the right page lifts 6 mm and lies down, 1.8 s | bump mapping, contact shadows |


## Shot 81 | lines 101-102 | 9.8 s | the drawing that does not stop growing
Set: `drawing` cam=grow (new)
Says: "built the pyramid on top of it"
Reads: on a sheet of paper a hand draws a coffin in a pit; then beams over it, then a room, then row upon row of stones, until the coffin is a dot at the bottom of a whole pyramid
Hits: on "coffin" 484.0 the box goes down into the empty rock; on "top" the point of the pyramid closes over it, and it can never come out again
Job: the coffin was there first. The answer, and it is bigger than the question
Eye: the box, always in the middle, smaller and smaller
Size: vast, from close
Camera: fov 30, flat onto the sheet; backs off from .3 m to 4.5 m without a stop, 482.4 to 486.9, slows only on "top"
Sound: one pen; then ten; then a whole workshop of pens; they stop together when the last stone is drawn
Light: north window, even; the sheet a little brighter towards the end
Air: none, it is paper
Lens: ap 0; ao=.3
Still: the coffin, because it was here first and it stays
New: 477.4 the outline is a drawing on his sheet, over his shoulder; 480.9 he turns the page; 482.4 the pit; 484.0 the coffin; 484.6 the roof; 484.9 course on course; 486.2 the point

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the drawn pyramid | HERO, "the pyramid on top of it" | brown ink #3A2A1C, lines .4 to 1.4 mm, 124 courses, on paper #E9DFC8 roughness .85 | the hand is quick and sure, the corners overrun by 3 mm | window light from the left | courses run out from the middle both ways, .04 s apart, each a little faster | reveal, ease out, procedural instancing |
| the coffin in its pit | "It was here first" | the only colour on the sheet: a wash of red #8E4A3A, 40 mm wide, roughness .85 | sinks into the paper at one edge | window light from the left | slides down into the pit on 484.0, .4 s, and never moves again | weight, light change |
| his shoulder and the pen | it is what he works out; he was not there | grey waistcoat back #5A5852, roughness .95; steel pen | ink on the middle finger | window light from the left on his cuff | in the picture until 482.8, then we have backed away from him | parallax, depth of field |


## Shot 82 | line 103 | 6.9 s | the lid, drawn from the side
Set: `drawing` cam=pins (new)
Says: "two pins dropped out of it"
Reads: a drawn lid slides shut over a drawn coffin from the side, and two pins drop out of it, one after the other, into two holes: it cannot be slid back
Hits: on "dropped" 490.2 the first pin falls, .4 s later the second, and the lid that slid is locked: a hand tries it, and it does not move
Job: shut for good, and we understand the trick
Eye: the edge of the lid; the two pins
Size: close
Camera: fov 24, flat, cut open across the lid; still
Sound: stone sliding, long, 488.4 to 489.3; tock; tock; at 492.6 a push, and nothing
Light: window light, even
Air: none, it is paper
Lens: ap 0; ao=.3
Still: the coffin

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the two pins | HERO, "two pins" | drawn, solid ink #1A1512, 22 mm on the sheet, roughness .85; build, physics: free fall in the plane | made to fall once | window light, even, from the left | wait in the lid 1 s over nothing, then drop 14 mm at 490.2 and 490.6, .09 s each, a tiny bounce of 1 mm | physics, weight, anticipation |
| the lid | "the lid slid shut" | red wash #8E4A3A inside brown lines, undercut edge like a drawer, roughness .85 | ground to fit | the same light from the left | slides 90 mm to the left in .9 s, slowing, stops at 489.3; at 492.6 it is pushed: 1 mm, back | weight, ease out, hit stop |


## Shot 101 | line 127 | 6.8 s | a tray in full light
Set: `books` dressing=tray, cam=tray (new)
Says: "it's probably King Cephrenes"
Reads: a few broken bits of bone lie on a small velvet tray like jewels, with a card: KING CEPHRENES; then a pencil adds a question mark
Hits: on "probably" 623.9 the pencil comes into the picture and spoils the card with a question mark
Job: a guess in its Sunday clothes
Eye: the bones; the card; the pencil
Size: macro
Camera: fov 24, .5 m above, 55 degrees down; turns 6 degrees round the tray, slowly, as in a shop window
Sound: a card propped up; pencil: a hook and a dot
Light: full daylight from a window, left: white, clean
Air: none
Lens: ap 8, focus on the card; ao=.8 aoR=.02
Still: the bones, because they are being a king
Type: KING CEPHRENES on the card at 624.2 (ours, engraved capitals); "?" in pencil at 623.9 to 624.4, a little crooked

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the card with the question mark | HERO, "probably King Cephrenes" | white card 90 by 50 mm, gilt edge, metalness .8 on the gilt, roughness .5; pencil grey #5A5A5E | stood up against the largest piece | window light from the left | the pencil draws the hook in .3 s and the dot at 624.4 | metalness, anticipation, contact shadows |
| the bones | they are supposed to be him | seven pieces, 2 to 9 cm, #D9C9A2, spongy inside at the breaks, roughness .7 | brushed clean, one has a tooth mark | window light from the left | still, because they are on show; a crumb falls off one at 622.4, .2 s | bump mapping, soft shadows |
| the velvet tray | how seriously it is meant | crimson-brown velvet #4A2A28, sheen .8, .3 by .2 m, brass rim metalness 1 | the pile is rubbed where rings used to lie | window light from the left | a glint goes round the rim as we turn, 5 s | sheen, metalness |


## Shot 102 | lines 128-129 | 9.6 s | seven pieces on a journey
Set: `books` dressing=linen 626.9, then `river` dressing=cabin 632.3 (new)
Says: "he isn't so sure"
Reads: an officer wraps seven bits of bone in linen as if they were china and ties on a label, BRITISH MUSEUM; then in a rolling ship's cabin a man in shirtsleeves holds one bit to the lamp and looks sideways at the officer
Hits: on "sure" 635.2 the surgeon puts the king down among his instruments, next to a ham bone on a plate
Job: the first person who knows bones
Eye: the wrapping hands; the label; the piece at the lamp; the plate
Size: medium
Camera: fov 28, 1 m high, 1.2 m away; in the cabin the whole frame rolls 4 degrees and back in 5 s
Sound: linen; a knot; the ship: timber, and a cup that slides 6 cm and comes back
Light: window; then one swinging ship's lamp: all shadows go left and right
Air: pipe smoke in the cabin
Lens: ap 7, focus on the bone; ao=.8 aoR=.05
Still: the officer's cuffs: he waits, politely
New: 628.2 the wrapping; 631.0 the label; 632.3 the cabin; 634.0 the look; 635.2 the plate
Type: BRITISH MUSEUM on the label at 631.0; the account caption is off

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the piece of bone | HERO, "pieces of the king" | #D9C9A2, 9 cm, spongy at the break, roughness .7; build, subsurface scattering: warm emissive at the thin edge | dug up, brushed, wrapped, unwrapped | swinging lamp from above right, light glows through its thin edge | turned over by two fingers at 634.0, held to the ear and tapped at 634.6, put down at 635.2 | subsurface scattering, contact shadows |
| the officer's hands and cuffs | "takes home with him" | white gloves, red cuff #7A2C2A with brass buttons, metalness 1 on them, roughness .9 | one button newer than the rest | window from the left; lamp in the cabin | wraps one piece in .8 s; ties a bow at 630.6 | bump mapping, metalness, ease out |
| the surgeon's hand and plate | he knows bones: he has one for dinner | one skin #C98F6B, .19 m, sleeve rolled; a plate with a ham bone, white china roughness .15 | scars, a short thumbnail | swinging lamp from above right | the plate slides 4 cm with the roll, 5 s there and back | ambient motion, Fresnel, clearcoat |


## Shot 103 | lines 130-131 | 7.8 s | London, a neat table
Set: `books` dressing=london, cam=expert (new)
Says: "a very pungent salt taste"
Reads: a tidy man writes at a table beside a row of seven bits of bone, and "a very pungent salt taste" appears; there is a full glass of water at the edge; then nothing moves, and the glass is half empty
Hits: on "knew" 643.1 we see the glass: it was full
Job: we work out ourselves what he did
Eye: the pen; the words; the bones; the glass
Size: close
Camera: fov 30, .6 m above the table, 40 degrees down; still through both lines, and exactly the same after a cut at 642.2
Sound: steel pen, rain on glass; at 642.2 only the rain; a very small swallow, off, at 643.0
Light: a grey window, left; drops run in the light on the table
Air: none
Lens: ap 7, focus on the pen, then the glass; ao=.7 aoR=.03
Still: everything from 642.2 to 644.2, except the rain's shadows and the water in the glass, which is still rocking
Type: LONDON, small; "a very pungent salt taste" in the serif as he writes, 640.0 to 641.4

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the glass of water | HERO, "You do wonder how he knew" | glass, 110 mm, 1.5 mm wall, ior 1.5, roughness .02; water, first full, then half; build, caustics: one soft bright shape on the table that shrinks with the water | a lip print on the rim afterwards | window from the left through it: a bright shape on the table | full until 642.2; half after the cut, the surface rocks 2 mm and settles by 643.8 | refraction, caustics, reveal |
| the row of bones | "they all have" | seven pieces on numbered papers, #D9C9A2, roughness .7; after the cut they are darker at one end: **wet** | licked, though nobody says so | window from the left | still, because they have been through something; a wet shine dries on one, 1.5 s | wet surface sheen, contact shadows |
| the neat man's hand and pen | "who writes down" | one skin #DDB295, .17 m, black cuff, a steel pen .15 m, roughness .45 | a ring, very clean nails | window from the left | writes 638.3 to 641.4; gone after the cut, the pen lies straight | contact shadows, follow-through |


## Shot 104 | lines 132-133 | 9.8 s | the card, and the coffin
Set: `books` dressing=tray 644.2 to 648.1; `room` cam=above (shot 85)
Says: "It's an ox"
Reads: on the card KING CEPHRENES a pen draws a line through the king and OX stands under it; then the empty red coffin from above, and the light is carried off it
Hits: on "ox" 646.5 the name on the card is crossed out in one stroke and an ox stands there instead: nobody is laughing in the picture, so we do
Job: the joke; and then nobody knows where the king is
Eye: the card; the line; OX; then the dark in the coffin
Size: close
Camera: fov 24 as in shot 101, still; at 648.1 shot 85 from above, still
Sound: a pen, one stroke; one beat of nothing; then a room; steps going away
Light: full window; then candles that leave to the lower right from 650.5
Air: dust over the coffin
Lens: ap 8; ao=.8 aoR=.03
Still: the bones on their tray, because an ox can wait too
New: 646.4 the stroke; 646.5 OX; 648.1 the coffin; 650.5 the light goes; 653.0 dark
Type: the stroke through KING CEPHRENES at 646.3; OX under it at 646.5, same capitals, held to 648.1

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the card: OX | HERO, "It's an ox" | the card of shot 101, ink black #14110E and still wet, roughness .3 | written on for the third time | window from the left, the wet stroke shines | the stroke 646.25 to 646.5, straight through the question mark too; OX in .2 s | hit stop, Fresnel, reveal |
| the empty coffin | "where the king went" | red granite #8E4A3A, roughness .18, .69 m deep inside; swept clean now | the marks of a hand broom | candles, leaving to the lower right | the shadow of its edge climbs the inner wall, 650.5 to 653.0, until the box is full of dark | light change, contact shadows, chiaroscuro |


## Shot 109 | line 140 | 5.6 s | the copyist's sheet
Set: `books` cam=copysheet (new; stays into the next chapter)
Says: "the copy that Belzoni had made"
Reads: on a table by one candle a single sheet of paper with the Arabic writing on it, and a pen laid across it: that is all there is of it now
Hits: on "copy" 683.6 the candle comes closer, and this thin sheet is the only place in the world where the man still has his name
Job: a man who was saved by a copy
Eye: the fourth word of the first line, softly lit; the blotted end
Size: close
Camera: fov 28, .6 m above the table, 45 degrees down; still. It does not end: shot 110 begins in this picture
Sound: the same candle; paper lifts and lies down
Light: one candle, left, put nearer at 683.3 by a hand outside the picture
Air: a thread of smoke
Lens: ap 7, focus on the sheet; ao=.7 aoR=.02
Still: the pen, because the copy is finished

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the copyist's sheet | HERO, "the copy" | rag paper #E9DFC8, .30 by .2 m, roughness .85; N106 in brown ink, its two lines, from the same picture; word 3 of line 1 lit by us | folded once, a corner soft, a ring from a cup that just missed it | candle from the left; warm through the paper's edge | the free corner lifts 8 mm and lies down, every 2 s, in the candle's draught | forward scattering, light change, bump mapping |
| the reed pen | "had made": it was work | reed #A8834E, .18 m, black at the tip, roughness .5 | bitten at the end | candle from the left, a long shadow over the last line | still, because the work is done; its shadow swings 3 mm with the flame | contact shadows, ambient motion |


## Shot 110 | line 141 | 2.7 s | the same table: a book is opened beside the copy
Set: `books` cam=copysheet, no cut
Says: "save a man's name"
Reads: the sheet with the Arabic stays where it is, and beside it a big book is laid down and opened: G. BELZONI, 1820
Hits: on "name" 688.0 the book falls open, and its cover, with his own name on it, is as big as the whole sheet
Job: carry on, without a breath: no viewer may think that the film is over
Eye: the hand with the book; the cover; the open pages
Size: close
Camera: fov 28; from 686.1 slides 20 cm to the right without stopping, so that both lie in the frame; does not stop until shot 111
Sound: a heavy book on wood at 686.6; no pause before it
Light: the same candle, now between the two
Air: dust from the book
Lens: ap 7, focus on the cover; ao=.7 aoR=.02
Still: the copy

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Belzoni's book | HERO: he "can save a man's name", here is where | book 1, G. Belzoni: quarto, .30 by .24 m open to .50, calf spine #5A3A26, paper #E9DFC8, roughness .85; the cover in our lettering | corners bumped, a thumb-worn edge | candle from the left between the two | laid down 686.6, turned open 687.3 to 688.0; the pages fan .3 s late | weight, follow-through, contact shadows |
| the copy | the man he saved | the sheet of shot 109, roughness .85 | one corner soft, a cup's ring | candle from the right | its corner blows up 1 cm when the book lands, .4 s | follow-through, light change |


## Shot 111 | line 142 | 8.1 s | two names in the book, and their owners
Set: `books` cam=names (new)
Says: "is called Pieri"
Reads: on a blurred page one name lights up, PIERI, and beside it is the dusty arm with the bone; then THE CHEVALIER FREDIANI, and beside it the striped bag is put down
Hits: on "Pieri" 691.5 and on "Chevalier" 695.1 a name lights and the arm, then the bag, comes into the light beside it: so easy is it to give a man his name
Job: he can do it. Twice. In the same book
Eye: the first name, the arm; the second name, the bag
Size: medium
Camera: fov 30, over the open book, 45 degrees; slides 25 cm from the left page to the right page, lands on 695.1
Sound: a small bright tick of light on each name; the bag's buckle
Light: the candle; and each name brings its own small light, which falls on its owner
Air: dust
Lens: ap 6, focus on the names; ao=.7 aoR=.03
Still: all the other lines, blurred and grey, because everybody else is only print
Type: PIERI at 691.5; THE CHEVALIER FREDIANI at 695.1, in the serif, large, on the page's own dark

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the two names | HERO, a "man's name" is one line of type | serif 64 px, warm white #F4E9D2, over grey blurred print on paper roughness .85 | printed once and there for good | they light up, and light what is beside them | each .3 s, on its word | light change, reveal |
| the arm with the bone | "the clerk who found the bone" | the arm of shot 100: sleeve, one skin #A8704C, bone #D9C9A2, roughness .7; on the left, at the edge of the page | black to the elbow | the light of its name, from the right | comes up from below at 690.4, .3 s, waves the bone once at 691.8 | silhouette, rim light |
| the striped bag | "The Italian who came in behind" | the bag of shot 58, .48 m, roughness 1, the straw hat on it | grey with road dust | the light of its name, from the left | set down at 694.9, sinks into itself in .4 s | weight, contact shadows |


## Shot 112 | line 143 | 5.0 s | the pages turn
Set: `books` cam=turn (new)
Says: "you turn to the page about the slab"
Reads: a hand turns the pages of the big book, slowly, one, two, three, and stops at one page and lays it flat
Hits: on "slab" 698.5 the page comes to rest, and there is a small dark gap drawn between two lines of print, as if one could look under it
Job: here it comes
Eye: the turning leaf; the place where it stops
Size: close
Camera: fov 28, .55 m above the page; sinks 12 cm towards one line, lands at 701.1
Sound: the page turning of the first minute, slower, three times
Light: the candle, left; each leaf glows as it stands upright
Air: dust from the gutter
Lens: ap 9, focus on the line; ao=.6 aoR=.01
Still: the last page, from 698.6

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the turning page | HERO, "turn to the page about the slab" | paper #E9DFC8, .24 by .30 m, .12 mm, roughness .85, light goes through it; grey blurred print; build, physics: a sheet bent round a moving cone, no cloth solver | stiff: nobody opens it here | candle from the left behind the leaf: it glows amber-pale at mid-turn | three leaves, 1.0 s each from 696.9, curl first at the corner, land with a sigh | forward scattering, physics, ease out |
| the hand | "you" | an ordinary hand, one skin #B8886A, .18 m, no cuff, no ring: ours, the viewer's | a paper cut | candle from the left | lifts the corner, follows over, smooths the gutter with the side of the hand at 699.4 | contact shadows, follow-through |


## Shot 113 | line 144 and the hold | 5.2 s | one line in the dark
Set: `books` cam=sentence (shot 74); `cairo` cam=column 705.9 to 707.1 (shot 10)
Says: "then entered with a candle"
Reads: in the dark one printed sentence, each word lighting up as it is said: An Arab then entered with a candle; then for a second the newspaper of the beginning with its empty white place
Hits: on "Arab" 702.1 the two words get the light where a name should be; at 705.9 we see the newspaper's empty place again: the man who was left out has left a man out
Job: the film's charge, and the film does not say it
Eye: the words, one after the other; then the white space
Size: macro
Camera: fov 22, straight on to the line, .3 m; still; then shot 10 to the pixel, nobody's finger on it
Sound: nothing under the voice; in the hold, paper settling
Light: ours, on the words; then the lattice sun, one square of it lying on the white space
Air: none
Lens: ap 4; ao=.3
Still: all of it
Type: An Arab then entered with a candle, serif 74 px, in the middle of the frame; words light at 702.1, 703.8, 704.1, 704.5, 704.8; no caption under it (`nocap`)

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the sentence | HERO, "An Arab then entered with a candle" | our serif on black, before that a grey 25 percent; paper grain roughness .85 faintly under it | said once, and never again | each word its own light; "candle" flickers for .5 s, the others do not | .12 s a word, on its word | light change, reveal |
| the newspaper's empty place | what was done to him | bare paper #E6DDC8 at the foot of the last column, .11 by .07 m, with the crease of shot 11 across the corner, roughness .85; build, gobo: the lattice | his finger has greyed the lines above it | lattice sun from the upper right, one square on it | the square of light creeps 1 cm in 1.2 s; the page settles 1 mm | light change, gobo |


## Shot 114 | line 145 | 4.6 s | the first two words
Set: `books` cam=sentence
Says: "why there's no name"
Reads: the light goes back along the sentence and stays on two words, An Arab; beside them the dark slip on which names appear opens and stays empty
Hits: on "name" 709.0 the plate opens beside the sentence and there is nothing to put on it
Job: leave it open, honestly: it might not mean anything
Eye: the light sliding back to the left; the empty plate
Size: close
Camera: fov 22 to 24: goes back 2 cm; still
Sound: nothing; the candle
Light: ours, on two words
Air: none
Lens: ap 4; ao=.3
Still: the rest of the book
Type: An Arab; the empty plate, 420 px, at 709.0, closes at 710.8 (a test; if a stranger thinks a word is missing by mistake, take it out here and at 39.1, and keep the third)

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the two words | HERO, "there's no name" | serif 74 px, "then entered with a candle" beside them at 15 percent, paper roughness .85 | all that he was given | ours; the only light in the book | the light slides back from "candle" to "An Arab" from 707.2 to 708.2, slowing | light change, ease out |
| the empty plate | the place for a name | dark slip #14110E at 88 percent, red bar 7 px, Inter Display 900 at 50 px, white, a thin light edge, .35 of its usual brightness; 420 px wide | made for somebody | none, it is flat and dark | opens from the bar to the right in .45 s, closes in .3 s | reveal, anticipation |


## Shot 115 | line 146 | 7.4 s | the same table, the pages go back
Set: `books` cam=turn, no cut
Says: "turn back to an earlier page"
Reads: a hand turns the pages of the big book backwards, fast, then slower; they stop at a page with sand in its fold, and a few grains run out on to the table
Hits: on "earlier" 717.7 sand trickles out of the book: this page has been somewhere
Job: carry the last viewer who wants to leave into the next place
Eye: the leaves going from left to right; then the grains
Size: close
Camera: fov 28, .55 m above; still; at 717.7 sinks 15 cm to the fold and goes on into the picture of shot 116: the grains become the slope
Sound: leaves, quick, quick, slower; a hiss of sand, very fine, that goes on into the next shot
Light: the candle; behind it, from 717.5, the light on the page turns blue-grey
Air: grains
Lens: ap 10, focus on the fold; ao=.7 aoR=.01
Still: the table and the copy beside it, because this is no new chapter

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the sand in the fold | HERO, "an earlier page" | sand #C6B38A, grains 1 mm, roughness 1, a teaspoon of it along the gutter; build, physics: grains that slide on 34 degrees | carried home in the binding | candle from the left, each grain with a shadow | starts at 717.6, runs 9 cm down the fold and over the edge, slower and slower, .9 s | particles, physics, light change |
| the leaves | "the pages go back" | paper #E9DFC8, .12 mm, roughness .85; grey blurred print, one drawing of a slope and a door that cannot be made out | stiff: seldom opened | glow at mid-turn, candle behind | nine leaves from 713.0, .3 s each, then .5, then .8 | forward scattering, motion blur, ease out |


## Shot 122 | lines 154-155 | 6.3 s | the page with sand in it
Set: `books` cam=sentence; the page with the sand
Says: "We soon made the passage wider"
Reads: back on the table, the page with sand in its fold; in the dark one sentence lights up word by word: We soon made the passage wider, and entered
Hits: on "We" 763.2 the sentence begins with a word that does not say who
Job: the book tells it; we have just seen it
Eye: the first word; along to "entered"
Size: macro
Camera: fov 22, straight on the line, .3 m, as shot 113; still
Sound: grains fall from the book's edge, two or three; nothing else
Light: ours on the words; the candle low on the sand
Air: none
Lens: ap 4; ao=.4
Still: the page
Type: We soon made the passage wider, and entered, in the serif 66 px, a word at a time from 763.2 to 766.1 (`nocap`)

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the sentence | HERO, "and entered" | our serif on the dark page, paper roughness .85; word for word up to "entered" {N94} | written down some years later, at a desk | each word lights as it is said | .12 s a word | light change, reveal |
| the sand in the fold | where the page has been | sand #C6B38A, grains 1 mm, roughness 1, a thread of it | still running out | candle from the left | three grains fall, 761.9, 762.6, 765.0 | particles, contact shadows |


## Shot 124 | lines 157-158 | 9.6 s | an earlier page, a captain's letter
Set: `books` cam=sentence, then `books` dressing=captain 775.0 (new)
Says: "squeezed himself through the hole"
Reads: one line in the book, Mahomed, a soldier sent to us by Mr. Salt; then one of the men with the naval caps writes by a candle: "squeezed himself through the hole"
Hits: on "squeezed" 777.6 the captain's pen says what the big book does not: somebody else has written the soldier down
Job: a second witness, an honest one
Eye: the lit line; then the pen
Size: close
Camera: fov 22 on the line; cut at 775.0 to fov 30, 1.0 m high, 1.1 m from the captain, from the side; still
Sound: the page; then a pen on thin paper, crickets, a boat's rope
Light: candle by the captain, right; his cap keeps his eyes dark
Air: moths, two
Lens: ap 7, focus on the pen; ao=.8 aoR=.03
Still: the captain's back, because he is only telling what he saw
New: 770.7 the line; 775.0 the captain; 777.6 his words; 778.6 who and when
Type: Mahomed, a soldier sent to us by Mr. Salt, serif, 770.7; "squeezed himself through the hole" at 777.6 (it begins, on the page, after "the janissary"); small under it A NAVY CAPTAIN'S LETTER, 1817

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the captain's letter | HERO, "one of those captains writes" | thin paper #E4DCC6, .2 by .25 m, crossed grey lines, roughness .85; the words stand above it in our serif | folded small already, sand between the lines | candle from the right | pen writes 776.2 to 779.2; he blows sand off it at 779.4 | bump mapping, contact shadows, light change |
| the captain | one of the two caps | square, 1.74 m, blue coat over shirt #1C2C48, cap low, roughness .95 | peeling nose | candle from the right, eyes in the cap's shade | writes from the shoulder; stops, looks at the flame at 778.9 | silhouette, rim light |
| the lit line in the big book | "once, weeks earlier" | book 1, G. Belzoni: quarto, .30 by .24 m open to .50, calf spine #5A3A26, paper #E9DFC8, roughness .85, one line in our serif | the only place with his name | ours, on one line | brightens at 770.7, .3 s | light change |


## Shot 125 | line 159 | 5.7 s | London, a man who talks
Set: `books` dressing=dictation, cam=back (new)
Says: "somebody else writes it down"
Reads: from behind, an older man in a turban tells something with both hands, by a rainy window; opposite, another man writes as fast as he can, with a pile of copy-books beside him, and shakes out his hand
Hits: on "down" 784.7 the talking hands stop, the storyteller begins to turn round to us, and the writer goes on
Job: at last somebody writes down the one who went in first
Eye: the talking hands, black against the window; the pen
Size: medium
Camera: fov 30, 1.3 m high, behind him, 2 m; still
Sound: rain; a man's voice as a tune, no words; a pen that cannot keep up
Light: a grey window, #4A5560 to #9AA6AE; his hands are black shapes on it
Air: none
Lens: ap 6, focus on the hands, then on his ear; ao=.7 aoR=.05
Still: the room
Type: LONDON, small, at 779.9

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the talking hands | HERO, he "tells his whole life" | one skin #A8704C, .19 m, lean, older: veins; loose silk cuffs, sheen .5 | the ring finger is crooked | window behind them: black, with a grey edge | show a hole as wide as shoulders at 782.1, then go through it, one hand after the other, 782.8 | silhouette, sheen, follow-through |
| the writer | "somebody else writes" | a man of thirty, grey coat #4A4E54, 1.7 m, roughness .95, no eyes in the light | ink to the wrist | window from the right | 6 strokes a second; shakes out his wrist at 783.9 | ambient motion, rim light |
| the copy-books | how much there is | eleven thin blue books #3E4E5E, .2 by .16 m, roughness .8 | full, thumbed | window from the right | the top one slides 2 cm at 784.2 | contact shadows, procedural instancing |


## Shot 126 | line 160 | 4.8 s | his face, his book, his letter
Set: `books` dressing=dictation, cam=finati; page 205 at 788.9 (new)
Says: "in there, he's first"
Reads: the storyteller turns: a lean brown amused face under a turban, GIOVANNI FINATI; the front of his printed book; then a page where everything is blurred but one letter, I
Hits: on "Finati" 786.5 he gets light, a face and a name, and on "first" 789.4 a letter that is only his: I. All in four seconds
Job: the first time that the film gives somebody his due
Eye: his eyes; his name; the letter I
Size: close
Camera: fov 26, 1.45 m high, 1.3 m away; still; cuts at 787.2 and 788.9
Sound: the rain stops for him at 785.5; paper; one clear knock on "first"
Light: the window comes round his face as he turns: from an edge to three quarters in light
Air: none
Lens: ap 10, focus on the nearer eye; then 6 on the page
Still: his mouth: he smiles with the eyes
Type: GIOVANNI FINATI on the plate at 786.5; on his title page only the line with his name sharp {E18}; on page 205 only one I between two commas {E1}, 789.4

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Finati's face | HERO, "Giovanni Finati" | an older man's lean face, a straight nose with a small bridge, amused eyes with crow's feet, grey stubble and a short grey moustache, one brow cut by a scar {ours}; skin #A8704C, roughness .5; red turban #8E3B2E faded; build, subsurface scattering: in `clay.js` | forty years of sun: crow's feet | window from the right, three quarters | turns 784.7 to 785.5: eyes, .1 s, head, .1 s, shoulders; one lid comes down 1 mm at 786.8 | key light, light change, subsurface scattering, follow-through |
| the front of his book | "on the front of that book" | paper #E2D8C2, .2 by .12 m, roughness .85, set again from `pages.md` 1, line for line, all blurred but his name | a library's thumb mark | window from the left | comes to rest 787.2 to 787.5 | bump mapping, depth of field |
| the letter I | "he's first" | our serif as on page 205, 5 mm high on the paper, 240 px on the screen, paper roughness .85 | nobody noticed it for a long time | ours, on one letter | everything else blurs in .3 s, 789.1 to 789.4 | reveal, depth of field, hit stop |


## Shot 136 | lines 172-173 | 13.1 s | the table, two books
Set: `books` cam=two (new; the table for the whole quarrel); flash `africa` 847.8 to 849.0
Says: "he's got a book of his own"
Reads: a second, smaller book is put down next to the big one, GIOVANNI D'ATHANASI, LONDON, 1836; then for a second a board under a tree in blowing grass, WEST AFRICA, 1823; then the light goes away from the big book
Hits: on "answer" 849.3 the candle is moved off Belzoni's book, and it lies there in the dark: he cannot say anything any more
Job: two witnesses side by side, and one of them is dead
Eye: the small book landing; the board; the big book going dark
Size: medium
Camera: fov 30, .9 m above the table, 40 degrees down, square on: big book left, small book right, a hand's breadth between; still; flash fov 34, .5 m high in the grass, still
Sound: a small book on wood, 840.9; wind in dry grass; the candle's foot, 849.2
Light: one candle, between the two; at 849.1 it is moved to the right
Air: dust; seeds in the grass
Lens: ap 5, focus on the books; ao=.7 aoR=.03
Still: the big book
New: 840.9 the second book; 842.8 its title; 847.8 the board; 849.0 the table; 849.3 the light goes
Type: GIOVANNI D'ATHANASI, LONDON, 1836 on the book, 841.0; WEST AFRICA, 1823 on the plate, G. BELZONI on the board, 847.8

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Athanasi's book | HERO, "a book of his own" | book 2, G. d'Athanasi: octavo, .22 by .14 m, green cloth boards #3E4A3C, roughness .8, paper #E2D8C2, the title in our lettering | new-looking: few have read it | candle from the left | set down 840.9, pushed until it lies exactly straight, 841.6 | weight, contact shadows, bump mapping |
| Belzoni's book | "he can't answer" | book 1, G. Belzoni: quarto, .30 by .24 m open to .50, calf spine #5A3A26, paper #E9DFC8, roughness .85 | thumbed at the pictures | candle from the right until 849.1, then none | the light slides off it in .7 s; a page lies down by itself at 850.2 | light change, chiaroscuro |
| the board under the tree | "Belzoni's long dead" | grey wood, .5 m, letters burnt in, roughness 1; one great tree, dry grass #B09A5E 1 m high; build, gobo: leaves | split by the sun | high sun through leaves | grass waves 20 cm, 1.5 s; the board does not | ambient motion, gobo, silhouette |


## Shot 140 | line 177 | 6.7 s | the table, first knock
Set: `books` cam=two: shot 136
Says: "Belzoni's own book"
Reads: on the table between the two books lies a small picture of the crowd at noon with one empty place; a hand turns the big book to a page and knocks beside two words in it: "at Cairo"
Hits: on "Cairo" 871.3 the big book itself says "at Cairo": one knock for the small book
Job: the first of three things laid between them
Eye: the two words; the empty place in the little picture
Size: medium
Camera: shot 136's place; pushes 10 cm to the two words
Sound: a knuckle on wood, 871.4
Light: the candle, brought back to the big book for as long as this takes
Air: smoke
Lens: ap 6, focus on the words; ao=.7 aoR=.03
Still: the small book
Type: "at Cairo" in the serif on the big book, 871.3

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the two words in Belzoni's book | HERO, "in Cairo" | book 1, G. Belzoni: quarto, .30 by .24 m open to .50, calf spine #5A3A26, paper #E9DFC8, roughness .85; two words sharp in our serif, all else blurred | nobody noticed them | candle, brought near from the right | the light finds them at 871.2; the page is flattened with a thumb | light change, bump mapping |
| the little picture of noon | the empty place, now on the table as a proof | a card of .14 by .08 m, shot 137's frame, matt, roughness .8 | laid there by the same hand | candle from the right | put down at 869.4, .3 s; the knock at 871.4 makes it jump 1 mm | contact shadows, weight |


## Shot 141 | lines 178-179 | 11.5 s | the servant, and Salt's own words
Set: `books` dressing=athanasi, cam=write (new); then cam=two at 884.2
Says: "Salt himself had given it to Belzoni"
Reads: Athanasi writes so hard that the pen spits: "the servant of Mr. Salt"; then another paper is laid over his words and covers them: "chance had nothing to do with the discovery", BELZONI
Hits: on "Belzoni" 885.8 Salt's paper lies on top of Athanasi's: the man he fights for has already given it away
Job: one against him, and it is his own master
Eye: the angry pen; the words; the paper that covers them
Size: close
Camera: fov 28, .5 m high, 1 m away, from the front of the desk; at 884.2 shot 136's place, 20 percent nearer
Sound: a steel pen, hard; it digs; second knock at 885.9
Light: one lamp, right; then the candle
Air: none
Lens: ap 9, focus on the nib, then the papers; ao=.8 aoR=.03
Still: the small book, under the two papers
New: 876.6 he writes; 879.6 his words; 883.3 he underlines SALT and the nib breaks; 884.2 the table; 885.0 Salt's paper comes down; 885.9 the knock
Type: "the servant of Mr. Salt" in the serif, 879.8; covered at 885.2 by "chance had nothing to do with the discovery" with BELZONI under it at 885.8

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Salt's paper | HERO, he "had given it to Belzoni" | the words of shot 96 on a slip of dark paper #1E1A16 in our serif, .26 by .1 m, roughness .85 | folded once by Salt | candle from the left | slides over the other paper from the right, 884.9 to 885.4, and is patted flat | weight, reveal, contact shadows |
| Athanasi writing | "never forgave" | the head of shot 134, eighteen years older: grey at the temples, two deep lines at the mouth; steel pen, coat #3A3E46, roughness .95 | ink on his chin | lamp from the right | writes 2 words a second, jaw tight; the nib breaks at 883.4 | key light, anticipation, hit stop |


## Shot 143 | line 181 | 8.1 s | two stories, one gap
Set: `books` cam=two: shot 136
Says: "he tells it twice"
Reads: both books lie open, and on each there is the same little drawing of a gap with a man in front of it; one drawing slides over the other, and they fit exactly
Hits: on "twice" 908.1 the two drawings lie on one another line for line: either way one of the two books is hiding something
Job: the picture does not decide
Eye: the left drawing; the right one; the one that moves
Size: medium
Camera: shot 136's place, still
Sound: paper sliding, 907.0; it clicks into place at 908.2
Light: the candle, exactly in the middle
Air: smoke straight up
Lens: ap 5; ao=.7 aoR=.03
Still: both books

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the two drawings of a gap | HERO, "one story" | ink #3A2A1C on two slips, .12 by .08 m: a slab, a gap, a small man going in, a big man left outside; roughness .85 | drawn by the same hand: ours | candle from the middle, equal | appear at 902.0 on the big book, 903.6 on the small one; the right one slides 28 cm to the left from 907.0 to 908.1, fits | reveal, ease out, hit stop |
| the two books | the two who disagree | book 1, G. Belzoni: quarto, .30 by .24 m open to .50, calf spine #5A3A26, paper #E9DFC8, roughness .85; book 2, G. d'Athanasi: octavo, .22 by .14 m, green cloth boards #3E4A3C, roughness .8, paper #E2D8C2 | both opened as far as they go | candle between them | still, because neither gives way; both page edges lift 5 mm in the draught, 2 s | contact shadows, ambient motion |


## Shot 145 | lines 184-185 | 8.7 s | papers in the wind
Set: `books` dressing=saltpage 918.8; then `giza` cam=papers (new) 921.7
Says: "destroyed all his papers"
Reads: a printed page with one sharp line, "destroyed all his papers"; then loose written sheets blow away over dark sand, and the last one turns over and is blank
Hits: on "papers" 922.7 the wind takes the sheets out of the striped bag; at 926.0 the last sheet shows its other side, and there is nothing on it
Job: the only outside witness is gone, and somebody finds that funny
Eye: the line; the sheets, from left to right; the last one
Size: wide
Camera: page: fov 26, .5 m, 2.9 s; then fov 34, .4 m high, still; the last sheet comes to 1 m from us
Sound: a bag that falls open; paper, fifteen sheets, further and further; wind
Light: page: candle; outside: dusk, #1B2433, the sheets the only bright things
Air: wind, 5 m a second, sand along the ground
Lens: ap 5, focus on the last sheet; ao=.7 aoR=.1
Still: the open bag, on its side
Type: "destroyed all his papers" on Salt's page 205, set again from `pages.md` 2, a right-hand page, lines 2 to 4, without the hyphen in our lettering {S13}; 1822 on the plate at 919.3

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the loose papers | HERO, "all his papers" | fifteen sheets, #E9DFC8, .2 by .25 m, .1 mm, grey lines, roughness .85; the last one blank on the back; build, physics: each sheet a flat plate with a turning fall and a slide, no two alike | written close, a year of travelling | last light from the right through them | out of the bag from 921.8, .1 s apart, tumble and slide, 5 m a second; the last one stands on edge at 925.6, turns over 926.0, goes at 927.0 | physics, forward scattering, motion blur |
| the striped bag | we know it | carpet bag, .48 m, clasp open, metalness 1 on it | a long way since Giza | dusk from the right | falls on its side at 921.6, rocks once, .3 s | weight, contact shadows |
| Salt's printed page | he is told, and passes it on | paper #E2D8C2, .22 by .14 m, roughness .85, one line sharp | cut open with a knife | candle from the left | still, because it is print; the light narrows to one line in .4 s | light change, bump mapping |


## Shot 146 | line 186 | 4.7 s | one shut book
Set: `books` cam=alone (new): the flame in the place of the flame of shot 7
Says: "our only witness"
Reads: one small closed book by itself on a bare dark table, and one candle held beside it by somebody outside the picture
Hits: on "witness" 930.8 there is nothing else left on the table: that one shut book is all there is
Job: this is what the ending stands on, and we say so
Eye: the book; then the flame, right, a little low, where it will stay
Size: medium
Camera: fov 40, .5 m above the table, still; the flame at the same pixel as the flame of the gap
Sound: the candle; from 931.5 the breath of the first minute
Light: the one candle, right
Air: smoke straight up
Lens: ap 3, focus on the book; ao=.8 aoR=.03
Still: the book. The table goes dark at 932.2 and the flame stays

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Athanasi's shut book | HERO, "our only witness" | book 2, G. d'Athanasi: octavo, .22 by .14 m, green cloth boards #3E4A3C, roughness .8, paper #E2D8C2, shut | a slip of paper marks one page | candle from the right, a long shadow to the left | shut at 927.6, .3 s, dust from its edges; then nothing | contact shadows, weight, light change |
| the candle | "who had the candle" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall; no hand to be seen | two thirds burnt | it is the light | trembles 3 times a second; becomes the light in the gap at 932.2 without a jump | practical light, emissive bloom, ambient motion |


## Shot 149 | lines 190-191 | 9.1 s | two books that make one page
Set: `books` cam=sentence, then cam=join (new)
Says: "who was first"
Reads: the lit sentence An Arab then entered with a candle; then the other book is pushed against it until the two make one wide page, and at the join a flame shows
Hits: on "first" 951.3 a candle flame burns where the two books meet: each had half of him
Job: the two enemies, put together, know who he was
Eye: the sentence; the small book coming from the right; the join
Size: close
Camera: fov 24 on the line; from 946.9 backs off 30 cm while the small book comes in; still from 951.0
Sound: a book slides over wood, 949.3 to 951.0; they touch, softly; a flame catches
Light: ours on the sentence; then the flame in the join, from between the pages
Air: none
Lens: ap 6, focus on the join; ao=.7 aoR=.02
Still: the big book
New: 944.6 candle; 945.6 the whole sentence; 947.7 the other book; 949.3 third; 950.3 second; 951.3 first, the flame; 952.6 black
Type: An Arab then entered with a candle, serif, as shot 113

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the flame at the join | HERO, "who was first" | flame core #FFE2B0, edge #FFB45E, 24 mm, standing in the gutter between two pages of paper roughness .85 | lit by both | it is the light: both pages warm from the middle | catches at 951.3, .3 s, stands | practical light, reveal, emissive bloom |
| the small book | "the other one": Athanasi's | book 2, G. d'Athanasi: octavo, .22 by .14 m, green cloth boards #3E4A3C, roughness .8, paper #E2D8C2, open, one line of it grey and sharp but turned from us | pushed by nobody we see | from the join | comes 30 cm from the right in 1.7 s in three pushes: "third", "second", "first" | weight, contact shadows |
| the big book | one sentence | book 1, G. Belzoni: quarto, .30 by .24 m open to .50, calf spine #5A3A26, paper #E9DFC8, roughness .85 | a hand has opened it here twice now | ours, then the join | still, because it has said all that it will; its page lifts 5 mm towards the flame at 951.6 | light change, bump mapping |


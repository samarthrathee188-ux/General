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

## Shot 2 | line 2 | 5.4 s | the palm, at the fair
Set: `palm`, cam=palm (tried: `film/rough/coin-second-try.jpg`); the same camera comes back at 38, 39 and 189
Says: "for sixpence"
Reads: somebody lays one small silver coin, a sixpence with a king's head, in an enormous open hand, and the hand closes on it
Hits: on "sixpence" 5.8 the silver sixpence is there, no bigger on that palm than a button; on "carry" 6.8 the fingers shut and he is hired
Job: we must know the coin again when it comes back in Egypt
Eye: the coin, in the middle, the brightest spot
Size: macro, the palm is .20 m and fills two thirds of the height
Camera: fov 24, .47 m above and .33 m in front of the palm (tried: the coin is 74 px wide of 1080 high); pushes 4 cm in, lands on "sixpence"; for the last 1.6 s it pulls 1.4 m back and up while he bends to be climbed
Sound: a small silver tick on skin at 5.8; the crowd half as loud while the coin is there
Light: glowing canvas from the upper left, soft and big; bounce from the wooden stage below, #8A6A48
Air: dust, slow
Lens: ap 10, focus on the coin; ao=.8 aoR=.02
Still: the wrist and the arm, because the coin has to be found in half a second
Type: LONDON, 1803 until 6.4

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the silver sixpence | HERO, "for sixpence" | silver, 19 mm across, 1 mm thick, metalness 1, roughness .20, with **a small bright picture of its own to mirror**: a white card above left of the camera (tried: mirroring the dark tent it turned black, and without metal it turned grey), a man's head in low relief, no letters | worn: the high spots of the head are the smoothest | canvas glow runs over it as it tips | comes from the right, **below the caption**, in a woman's fingers, touches at 5.80, tips over in .2 s and lies flat; slides 3 mm as the palm cups | metalness, clearcoat, bump mapping, contact shadows |
| his right palm | "a very big hand"; it returns eleven times | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5; build, subsurface scattering: done in `clay.js`, light wraps red round the shadow edge | rope-hardened pads, a white scar 14 mm long at the base of the thumb: **his mark, so that we know this hand every time** | soft from the upper left, warm red in the shadow edge | gives 5 mm under the coin; fingers close from the little one to the first, .06 s apart, 6.7 to 7.2 | subsurface scattering, bump mapping, follow-through |
| her hand | somebody ordinary pays, and she is the ruler: half his size | one skin, .165 m, sleeve of striped cotton #8A6E78, roughness .9 | ink or fruit on one fingertip | canvas glow, from the upper left | comes in from the right at the height of his fingertips, below the caption, .5 s before the word; goes away in .6 s | depth of field, ease out |
| the stage boards | something under the hand | pine #7A5E40, .15 m wide, roughness .8 | hobnail dents, sawdust in the joints | glow from the left, his shadow across | still, because only the coin may move | bump mapping, contact shadows |


## Shot 4 | line 4 | 2.5 s | the fair, from the front
Set: `fair`, cam=dark (tried: `film/rough/five-men-third-try-dark.jpg`; with the real outline over it: `five-men-third-try-with-the-real-outline.jpg`)
Says: "calls it a pyramid"
Reads: the audience jumps to its feet in front of the pile of men, the tent wall lights up behind them, and all of them together, men, heads and hats, are one great black pyramid
Hits: on "pyramid" 16.0 the sun comes out behind the canvas and the crowd is on its feet: sixty people and five men become one black shape with a wide base, and there it stands
Job: the word becomes the thing, and its outline is the outline of the real one in the next shot
Eye: the thin man's head, x 960 y 190, then down both sides, hat by hat, like steps
Size: wide, low, dead centre
Camera: fov 32, .75 m high, 8 m away, looking at 1.49 m; does not move at all, so that the cut fits
Sound: the showman's stick on a board at 14.9; benches, sixty people getting up, 15.0 to 15.8; a big laugh that starts at 16.3 and is cut off in the middle at 17.3
Light: canvas goes from .7 to 1.0 of its colour, and the sun's disc comes up in it, in .35 s from 15.9; everything in front falls to black but for a thin edge on heads and hats
Air: smoke lit from behind, so that the edge is soft and not cut out
Lens: ap 1.6, focus on them; bloom .4 th 1.05
Still: all of them hold for 1.0 s, 16.3 to 17.3, because the shape has to be read; only two hats and one foot move

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the pyramid of men and hats | HERO, "a pyramid" | the pile, 3.0 m high, and the crowd on its slope: point at x 960, y 190, sides 1.243 down for 1 across, as the real one is from 1,650 m; roughness .95 | the same coats as in shot 3 | sun from behind only; an edge on every hat | the shape closes from the outside inwards, 15.0 to 15.8, .05 s from head to head, and stands | silhouette, rim light, light change, forward scattering |
| the crowd | it finishes the shape: five bodies alone are a tower | sixty heads, four rows a side; the inner ones stand (tops 1.7 m), the outer ones kneel on benches or sit; caps, top hats, bonnets, hair, ears, collars; .25 m each | they have paid sixpence too | none, black against the glow | each has a seat and a place on the slope in the code; goes up in .5 s with a small overshoot of 2 cm | procedural instancing, silhouette, anticipation, follow-through |
| the canvas | the light that makes the joke | sailcloth #E3D3AE, seams .6 m apart, roughness 1; three soft shadows of people outside | patched, rained on | the sun itself, a soft disc 1.2 m wide behind the thin man | brightens in .35 s | light change, volumetric light, emissive bloom |

**Measured on the still:** the edge of the dark shape is off the real pyramid's outline by .8 percent of the frame's width on average, 1.6 at the 90th percentile, 2.5 at worst (`film/new/tri.py`); 16 percent of the triangle is still light, mostly the two slits beside the giant's legs. The second try was off by 4.4, 9.6 and 18.1 percent.


## Shot 7 | lines 7-9 | 11.9 s | the granite passage, the gap
Set: `slab`, cam=gap (tried: `film/rough/gap-third-try.jpg`)
Says: "There isn't room for him"
Reads: a very big man lies on his front at a gap under a stone. His shoulders do not go in. Somebody with a candle is on the other side, and goes away with it
Hits: his shoulder meets the granite on "him" 29.5 and stops dead; then the light of a candle that is not his comes up behind him, and leaves
Job: the title, kept: too big for his own discovery, and somebody else has the light
Eye: his shoulder on the right edge of his back at 29.5; from 30.8 the flame, right of the middle, a little low
Size: close
Camera: fov 40, .50 m high, 1.75 m from the slab, looking at [.06,.36,0]; pushes 6 cm in 12 s, no more (tried)
Sound: cloth on stone, stop, one held breath from 28.7 to 30.6; nothing else until 32.1; then a second person's cloth going away under the stone, right out of hearing at 40.4
Light: his lamp behind left, turned down to a third; from 30.6 the candle beyond the slab is the key: it comes in low through the gap and draws his ear, his jaw and his fingers
Air: dust he has stirred floats in the slit of light, .02 m a second towards us
Lens: ap 3, focus on the edge of the slab; ao=.9 aoR=.10; rays from the flame k .5 r .25
Still: he does, after the stop: the biggest man in the film lies and waits
New: 29.5 the stop; 30.6 light in the gap; 32.3 it begins to go; 34.4 half; 39.1 the plate opens and stays empty; 40.5 dark
Type: the empty plate at 39.1 in the place of all name plates, 420 px wide, no words (a test, see tail)

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| his shoulders and arm | HERO, "There isn't room for him" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; the shoulder .56 m wide, the gap .36 m high | dust-grey across the back where the roof has rubbed him | black against the gap; candle edge along the sleeve and fingers | goes 9 cm in, .5 s, stops in one frame; the cloth and the turban's end run on for .2 s; one breath lifts his back 12 mm at 31.2 | weight, hit stop, follow-through, silhouette |
| the candle beyond | "somebody else goes in first, with a candle" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall, held in a thin hand we see to the wrist | burnt down a third, wax run down one side | it is the light | comes up 30.6 to 31.4 as if carried nearer; goes away from 32.3, sways 2 cm at each knee-step, a thread at 37, gone at 40.4 | practical light, emissive bloom, light change, chiaroscuro |
| his right hand | he reaches for it: what he cannot have | one skin, .23 m, #C98F6B, flat on the granite, roughness .5; build, subsurface scattering: in `clay.js` | the scar at the base of the thumb; nails broken by stone | candle from beyond: red light at the edges of the fingers | fingers spread 8 mm when the light starts to go, then lie down one after another | subsurface scattering, contact shadows, ambient motion |
| the slab's lower edge | it stops him | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`), chips 1 to 3 cm; build, bevelled edges: 4 mm | iron marks | candle from below runs along it: the brightest line in the picture after the flame | still, because it is the thing that does not give | bevelled edges, Fresnel, contact shadows |


## Shot 63 | line 77 | 7.8 s | the granite passage, looking back at the day
Set: `slab` cam=slope (new)
Says: "sloping down into the pyramid"
Reads: we go backwards down a long low stone passage; the bright door behind us shrinks to a dot; then men in the dark hand big stones from one to the next
Hits: on "jammed" 355.7 the camera turns and there is no passage any more, only stones to the roof, with men taking them out one by one
Job: the last daylight for four minutes, getting smaller
Eye: the bright square; the dot; then the hands with the stone
Size: wide
Camera: fov 50, .6 m high, slides down backwards 14 m in 5 s; at 355.5 turns round in .5 s
Sound: the joy of noon shuts behind us like a lid by 351; feet that slip; stone handed on, grunt by grunt
Light: the day, a square of #EDE8DA 1.07 by 1.22 m, runs in long soft streaks down the dressed walls; later two lamps
Air: stone dust in the light of the door
Lens: ap 2, focus on the far door; ao=.8 aoR=.1; rays from the door k .4 r .3
Still: the walls: nothing in them but the reflection of the door
Type: 100 FEET along the wall at 351.7

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the shrinking door | HERO, "a hundred feet long" | daylight in a square, from 60 percent of the frame down to 14 px | black heads come and go in it | it is the light | shrinks all the way, slower and slower, 350 to 355 | light change, volumetric light, silhouette |
| the dressed walls | the opposite of the break-in | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`) on all four sides, 1.07 m wide and 1.22 m high, sloping 26 degrees, dressed by hand and dull, a soft sheen only where the lamp grazes it {P11} | no one: "as if untouched" {D1} | the door runs along them in four long streaks | the streaks slide with us, 2.8 m a second, and grow thin by 355 | Fresnel, clearcoat, roughness variation |
| stones from hand to hand | "jammed with stones" | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95 blocks .3 to .5 m, pale, rough, wrong in here; three pairs of hands, tunics | forearms bloody at one knuckle | two lamps low, from below on their arms | one stone every 1.4 s, each hand-over .3 s with both pairs of hands on it | weight, follow-through, contact shadows |


## Shot 64 | line 78 | 3.1 s | the passage, cut open from the side
Set: `slab` cam=bent (new)
Says: "It's four feet high"
Reads: a giant walks bent double through a passage that is far too low; two upright lines measure it: 4 FEET, and beside him 6 FEET 6
Hits: on "six" 359.1 his back scrapes along the roof: the turban is pushed forward over his eyes
Job: the first time that the pyramid tells him his size
Eye: his back against the roof; the short line; the long line
Size: full
Camera: fov 30, from the side, the near wall taken away, .7 m high, 4 m off; goes along with him .5 m a second
Sound: cloth on granite, for the first time in this passage; his breath
Light: his own lamp, held low in front: his shadow fills the passage behind him
Air: dust
Lens: ap 2, focus on him; ao=.9 aoR=.1
Still: the two measures, because they have to be compared
Type: 4 FEET on the wall at 357.7; 6 FEET 6 beside him at 358.9

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the bent giant | HERO, "he's six foot six" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); folded into 1.22 m; clay oil lamp, .11 m long, brown #6A4630, roughness .7, one flame 20 mm tall | the back of the coat is polished by the roof | lamp in front of him: his front bright, his back an edge | four short steps, knees bent, palm on the wall; at 359.1 the roof stops him for .2 s | weight, rim light, follow-through |
| the roof | what he meets | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`) on all four sides, 1.07 m wide and 1.22 m high, sloping 26 degrees, dressed by hand and dull, a soft sheen only where the lamp grazes it {P11} | a grey smear of wool on it now | his lamp's streak runs ahead of him | still, because it does not make room | Fresnel, contact shadows |
| the two lines | 4 FEET and 6 FEET 6: we see the difference | ours, white, 3 px; 1.22 m and 1.99 m to the same scale; the long one bends at the roof | nobody, they are the film's | none, they stay flat and clear | grow from the floor, .35 s each | ease out |


## Shot 65 | lines 79-80 | 10.8 s | the end of the passage
Set: `slab` cam=face (new)
Says: "there's a slab"
Reads: the last stone is pulled away and there is a flat dark wall of granite from side to side; a lamp comes up to it and all it shows is the lamp
Hits: on "face" 367.2 the granite fills the whole picture, and the slab gives him back his own small light: there is nowhere further to look
Job: a dead end
Eye: the last stone; the reflection of the lamp in the middle of the slab
Size: medium, then close
Camera: fov 36, .7 m high, from 3 m to .8 m in 6 s, eased; still from 367.2
Sound: the last stone goes; a long breath out; nothing beyond: the sound has no room behind it
Light: his lamp, coming up behind us on the left; its double in the slab
Air: dust sinks and leaves the picture clean
Lens: ap 5, focus on the slab's face; ao=.9 aoR=.08
Still: the slab, because the line says "nothing beyond"
New: 361.2 stones go; 363.9 the last one; 365.2 the slab; 367.2 it fills the frame; 370.2 his breath mists it and the mist goes
Type: "stared me in the face" in the serif, 366.4 to 369.4

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the slab | HERO, "there's a slab" | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`), front dead flat, 1.07 m of it showing between the walls | not one mark on it | a lamp and a dim big shape reflected in it | still, because it was made for that; his breath fogs a patch .2 m wide at 370.2 and it shrinks in 1 s | Fresnel, clearcoat, roughness variation, contact shadows |
| the last stone | "They drag the stones out" | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95, .45 m | the men's hands have made it dark | lamp from the left | rolled away to the right, 363.9 to 364.8 | reveal, weight |
| his lamp in his hand | what we go by | clay oil lamp, .11 m long, brown #6A4630, roughness .7, one flame 20 mm tall; one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb | shaking a little: two days of this | it is the light | rises .3 m on "stared", stops .4 m from the stone | practical light, light change |


## Shot 66 | line 81 | 6.0 s | the foot of the slab
Set: `slab` cam=stones (new; returns at 113)
Says: "standing eight inches off the floor"
Reads: the lamp is put on the floor and there is a dark line under the slab; a very big hand goes in under it up to the wrist; three small stones are holding the whole thing up
Hits: on "inches" 373.9 his hand slides in under a wall that was the end of everything
Job: hope, one hand high; and three stones that somebody put there
Eye: the black line; the hand; the small stones, one after another
Size: close
Camera: fov 30, goes down with the lamp from .7 m to .12 m high by 372.4; then slides 25 cm to the right along the gap to the stones by 375.8
Sound: the lamp's foot on granite; his nails on the underside; a cool thread of air, just heard
Light: the lamp on the floor, left, 10 cm high: long light under the slab
Air: dust on the floor moves towards us: air comes out from under there
Lens: ap 9, focus on the hand, then the stones; ao=1 aoR=.04
Still: the slab and the stones, because they have to be known again at 113
Type: 8 INCHES in the gap at 373.9

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the gap | HERO, "eight inches off the floor" | black, .20 m high from wall to wall, edge of Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`) | the dust on the sill has never been stepped in | lamp from low left, a bright line along the edge | dust grains run out of it towards us, .05 m a second | contact shadows, chiaroscuro, particles |
| his hand | one hand high, and his hand is the measure | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb; build, subsurface scattering: in `clay.js` | the scar; granite dust | lamp from the left, a huge shadow of it goes in ahead | goes in flat to the wrist, 373.0 to 374.2, turns, feels the underside | subsurface scattering, contact shadows, weight |
| three small stones | "on some small stones" | granite chips .20 m high, rough #6A645E, roughness .9, one leaning on the next | placed: two of them wedged with a flake, nobody drops stones like that | lamp from the left, each with a clean shadow | still, because they carry the slab | bump mapping, contact shadows, silhouette |


## Shot 67 | lines 82-83 | 11.7 s | the straw
Set: `slab` cam=straw, then cam=cut (new)
Says: "takes a piece of barley straw"
Reads: a huge finger and thumb push a thin yellow straw into a tiny gap above the slab, and it goes in and in and in, 3 FEET of it; then from the side we see an empty slot above the slab and the slab slides up into it
Hits: on "three" 384.4 the straw is nearly all gone into the stone, and he has only a finger's breadth left to hold; on "up" 388.3 the wall is a door
Job: the one delicate thing he does, and it opens the pyramid
Eye: the straw where it goes in; then the slot
Size: macro, then full
Camera: fov 20, .30 m away, from the side, so that the straw goes across the picture; still; at 385.7 a cut to the wall opened from the side, fov 30, .9 m high
Sound: straw on stone, a tiny dry whisper that goes on longer than it should; it touches the end with a tick; at 388.3 a deep, slow slide
Light: the lamp held up in his left hand, warm, from below left; in the cut, the lamp shines into the slot
Air: two or three grains
Lens: ap 13, focus on the fingertips; ao=.8 aoR=.01
Still: his breath, from 381 to 384.7: the whole big man is still for a straw
New: 377.7 the gap; 380.7 the straw; 382.9 it keeps going; 384.4 3 FEET; 385.7 the cut; 388.3 up, and down again
Type: 3 FEET beside the straw at 384.4

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the straw | HERO, "a piece of barley straw" | barley #D9B45A, 3 mm thick, 1.05 m, two knots, roughness .5; the yellowest thing in the film | from somebody's bed or donkey: a bit of chaff on it | lamp from below left, a shine along it | in 1 m in four pushes, 381.8 to 384.6, each .5 s; between pushes the fingers go back along it and it never bends, jumps or goes through them | contact shadows, anticipation, reveal |
| finger and thumb | the largest hand and the lightest touch | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb in the pinch pose, drawn in twelve frames; build, subsurface scattering: in `clay.js` | a burn, the scar at the edge of the frame | lamp from below left, light red through the fingertips | slide back 25 cm, close, push; the little finger is held away | subsurface scattering, ease out, contact shadows |
| the slab cut open from the side | "that slab can go up" | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`), cut faces hatched in white by us, the slot above it 1.83 m high and empty, the straw standing in it | dust of ages lies in the slot | the lamp shines up into it from the left | slides up .9 m in .6 s from 387.6, stops, comes down in .4 s by 388.9, lands without a bounce | weight, reveal, chiaroscuro |


## Shot 68 | line 84 | 5.0 s | the stage, and back
Set: `slab` cam=face, flash `stage` 392.0 to 393.7 (new)
Says: "carry eleven people"
Reads: a giant in the dark under a stage light carries an iron frame with eleven people sitting and standing on it
Hits: on "eleven" 392.7 we count them at a glance: a tree of people, and he stands
Job: the strongest man there is, on the word, for a second and a half
Eye: the bright edges of eleven people, then the one under them
Size: wide
Camera: 389.1 to 392.0: his face near the slab, dark, looking at his own arm, medium, fov 28; then fov 34, .5 m high, from the front row, 7 m away, still
Sound: his sleeve; then a drum roll that breaks off
Light: a row of footlights, low, #FFDCA8, behind the front edge; the back is black
Air: candle smoke from the footlights
Lens: ap 1; ao=.8 aoR=.2
Still: the eleven, because they are afraid

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the frame with eleven people | HERO, "eleven people" | iron bars #3A3836, 40 mm, metalness .9; five rows, eleven bodies in clothes 1.5 to 1.75 m, two of them holding hands; roughness .95 | paint rubbed off where they sit | footlights from below in front: chins, knees, soles | sways 2 cm to the left and back, 1.2 s | silhouette, weight, rim light |
| the man under it | "he'd be the man for it" | bare arms, breeches, 1.99 m, face in the shadow of the frame, roughness .6 | leather straps dark with sweat | footlights on his calves and forearms | knees give 2 cm at 392.7 and lock | weight, chiaroscuro |


## Shot 69 | line 85 | 5.7 s | two men in the passage
Set: `slab` cam=wedged (new)
Says: "two men side by side can't even move"
Reads: two big men are stuck shoulder to shoulder in a narrow stone passage; one of them tries to lift an elbow and cannot
Hits: on "move" 398.7 the elbow comes up three fingers high, meets the granite and the other man's ribs, and goes down again
Job: from all the room in the world to none
Eye: the elbow, in the middle between two backs
Size: close
Camera: fov 38, .7 m high, right behind them, their backs fill the frame from wall to wall; still
Sound: cloth, cloth, a hip on granite; a mutter through closed teeth
Light: one lamp beyond them: they block it; light only in a thin line round their shoulders
Air: their breath in the line of light
Lens: ap 6, focus on the elbow; ao=1 aoR=.06
Still: the walls

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the elbow between two backs | HERO, "can't even move" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow on one side, a bare back #7A4A30 on the other, roughness .55; 1.07 m for 1.1 m of shoulders | sweat has made both dark | a line of lamplight over the shoulders from in front | up 5 cm from 397.9, stops at 398.6, down in .5 s; the other man's head turns away | weight, anticipation, rim light, contact shadows |
| the walls | why | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`) on all four sides, 1.07 m wide and 1.22 m high, sloping 26 degrees, dressed by hand and dull, a soft sheen only where the lamp grazes it {P11} | wet where they breathe on it | the streak of the lamp, broken by their bodies | still, because they have the last word; a drop of water runs 9 cm down in 2 s | Fresnel, contact shadows |


## Shot 70 | lines 86-87 | 6.2 s | the levers
Set: `slab` cam=levers (new; returns at 163 and 171)
Says: "They lift it a little"
Reads: from the side: four crouching men press two iron bars down, a stone slab goes up a hand, a small stone is pushed under; again; until there is a gap that a man could lie in
Hits: on "stone" 401.2 and again on "more" 402.8 the slab comes down on the new stone and stays higher than it was
Job: work: a little, a stone, a little more; and a place among them that is empty
Eye: the ends of the levers; the small stone; the gap, now knee high
Size: wide
Camera: fov 36, .35 m high, from the side, 3.2 m away, the near wall taken away; still
Sound: iron on granite; "hah" from four chests; a small stone tapped in, two taps; the same again, slower
Light: one lamp on the floor in front of the slab: shadows of the four stand huge on the far wall
Air: grit rains from the slab's edge at every lift, .5 s
Lens: ap 3, focus on the slab's edge; ao=1 aoR=.08
Still: the gap between the second man and the third, one man wide, .5 m: nobody steps into it (at 163 somebody stands there)

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the slab going up | HERO, "They lift it" | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`); the gap from .20 to .36 m, from one number in the code | grit falls from its upper edge for the first time | lamp from the left, its lower edge bright | up 9 cm in .4 s at 400.0 and 402.1, down 1 cm on to the stones | weight, hit stop, contact shadows |
| four men on two levers | "They" | Belzoni at the far left, his back the biggest; three workmen in cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin, arms #7A4A30; bars of iron 1.1 m, metalness .9, roughness .45 | cloth wound round the bars where the hands go | lamp from the front, edges behind | weight on at 399.9, .35 s before the slab moves; all four breathe out when it is down | weight, anticipation, silhouette, follow-through |
| the small stones | "push a stone in" | granite chips .1 to .16 m, roughness .9, into the grooves at the sides {N48} | knocked in with a heel of iron | lamp from the left | pushed in at 401.2 and 402.7, two taps, .15 s apart | contact shadows, weight |


## Shot 71 | lines 88-89 | 12.3 s | the gap again, dark
Set: `slab` cam=gap 406.0 to 409.1, then cam=levers: shot 7 and shot 70
Says: "There isn't room for Belzoni"
Reads: the very big man lies at the gap again and his shoulder stops against the stone; behind it is only black; the other men look at the floor, and "on account of his bulk" stands small beside them
Hits: on "Belzoni" 406.9 the same shoulder meets the same stone, dead; he comes back out and nobody in the picture laughs or moves
Job: the title, in full, and it hurts
Eye: the shoulder at the stone; then his bowed back among the still men
Size: close, then wide
Camera: shot 7 to the pixel; at 409.1 cut to shot 70's place, still
Sound: cloth, stop, breath held, as at 29.5; then only a lamp
Light: gap: his lamp only, and behind the slab nothing at all; then the lamp on the floor
Air: dust sinks
Lens: as in shots 7 and 70
Still: everybody, 409.5 to 417.9, except as in the table, because nobody knows where to look
New: 406.9 the stop; 409.1 from the side; 411.0 he sits back on his heels; 415.2 the words; 417.3 the small man on the right looks at the gap, and at himself
Type: "on account of his bulk" in the serif, small, 415.2 to 417.9; no name under it; the caption is off while it stands

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| his shoulder at the stone | HERO, "There isn't room" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow, .56 m against .36 m | the seam of the coat has gone | his lamp from behind left; no light beyond | in 9 cm, stops at 406.9; the turban's end goes on .2 s; from 409.8 he works himself back out, 1.4 s | weight, hit stop, follow-through, silhouette |
| the dark gap | nobody is in there yet | black, .36 m high | grit on the sill | none: that is the only difference from shot 7 | still, because there is nothing in it; one grain falls at 408.2 | chiaroscuro |
| the three others | they do not laugh | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin, eyes down, no faces in the light, roughness .95 | tired, hands black from the iron | lamp from the floor on hands and knees | one wipes a lever with his sleeve, 412.0 to 413.5, slower and slower | ambient motion, silhouette |


## Shot 72 | line 90 and the hold | 8.4 s | the levers, he goes under
Set: `slab` cam=levers
Says: "one of the workmen takes a candle"
Reads: a thin hand reaches in past the tired men and takes the candle; two bare soles go in under the slab; then the light moves away under the stone, and the men's shadows slide along the wall as it goes
Hits: on "candle" 419.7 the candle changes hands: Belzoni's fingers are the last to let go; on "under" 420.6 two soles go under the stone, and the light has left our side
Job: the most important man in the film goes past, and is two feet
Eye: the flame, all the way: from the big hand to the thin one, down, under, away
Size: medium
Camera: fov 28, .35 m high, shot 70's place but 1 m nearer; still, through all five seconds
Sound: cloth on stone, going away, right through the hold; one man breathing; nothing else
Light: the candle is now the only bright light; when it is under the slab, it shines out through the gap along the floor and up the far wall
Air: the flame's smoke stays behind for a second, where he was
Lens: ap 4, focus on the hand, then the gap; ao=1 aoR=.08; rays from the flame in the gap k .6 r .3
Still: the men; their shadows are not

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the candle | HERO, "a candle" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall, .19 m tall, new | first drops of wax | it is the light | taken at 419.55 with both hands on it for .2 s; the flame leans back when it is carried; on the floor and in at 420.4; goes away 2.6 m in the hold with a sway at each knee-step, **and is still moving at 426.7** | practical light, light change, emissive bloom, follow-through |
| the thin hand and the two soles | "one of the workmen": no face, no shoulder turned to us | one skin, #6A4632, .205 m, long fingers; soles #A8765A cracked at the heel, roughness .8; build, subsurface scattering: in `clay.js` | feet that have never had shoes on | flame close: red between the fingers; then soles lit from inside, dark edges | hand comes in with the palm open at 418.9, closes at 419.6; soles go in .35 s after the light, 420.6 to 421.5 | subsurface scattering, ease out, silhouette |
| four shadows on the wall | they show that the light is moving | soft black on Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`) on all four sides, 1.07 m wide and 1.22 m high, sloping 26 degrees, dressed by hand and dull, a soft sheen only where the lamp grazes it {P11}, up to 1.2 m high | men who are left behind | the candle, lower and further with each second | slide 1.1 m along the wall from 421.7 to 426.7, longer and paler, never stopping | soft shadows, light change, ambient motion |
| one man's ribs | he breathes: the film has not stopped | a bare back #7A4A30, 1.66 m, sweat, roughness .5 | he has been on the lever all day | an edge from the gap below | breath every 2.6 s, 14 mm; the last one is half as deep | ambient motion, rim light |


## Shot 73 | line 91 | 3.8 s | the gap, he comes back
Set: `slab` cam=stones, lower (new angle)
Says: "He comes back"
Reads: under the slab a light grows from far away, and a thin hand sets a candle down on the sill; Belzoni's big face bends down into the light to hear
Hits: on "fine" 428.7 the giant's eyes open a little in the light of the candle that has been where he has not
Job: he brings back two words and Belzoni writes them down, and nothing else about him
Eye: the growing light; the flame; Belzoni's eyes
Size: close
Camera: fov 34, .14 m high, .9 m from the gap; still
Sound: cloth on stone, coming nearer; a low voice without words, two syllables
Light: from under the slab, low, growing for 1.5 s; it lights Belzoni from below
Air: dust pushed ahead of him
Lens: ap 7, focus on the flame; ao=1 aoR=.05
Still: the slab

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the light under the slab | HERO, "He comes back" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall, a finger shorter | wax on the thin fingers | it is the light | grows from a point from 426.8, stands on the sill at 428.0, steadies in .4 s | practical light, light change, volumetric light |
| the thin hand | it is all that we get of him | one skin #6A4632, .205 m, roughness .55; build, subsurface scattering: in `clay.js` | a graze across the knuckles that was not there before | flame from 6 cm | puts the candle down at 428.0, stays round it; one finger lifts on "fine" 428.7 | subsurface scattering, contact shadows |
| Belzoni's eyes and beard | he has to be told | the head of shot 14, low down, turned sideways | dust, one clean line of sweat | from below: brow, nose and beard bright, forehead dark | comes into the light at 427.6; lids up 2 mm at 428.7 | light change, bounce light |


## Shot 75 | line 93 | 5.4 s | a candle, and then he is through
Set: `slab` cam=stones, then cam=gap at 437.0
Says: "before Belzoni can squeeze in"
Reads: a tall candle melts to half its height in half a second; the gap is a little higher now, and the giant pushes turban, one shoulder and the other shoulder through it and is gone
Hits: on "squeeze" 438.1 the shoulder that was stopped twice goes through, with a jerk, and his boots follow
Job: two hours, and he does get in: show it plainly
Eye: the flame coming down; then the shoulder
Size: close
Camera: fov 30, .14 m high, .9 m away; dissolve .5 s at 435.5 on the same frame; then shot 7's place
Sound: two hours of levers in half a second; then cloth, a seam that rips, boots
Light: the candle; then the same candle inside, beyond the slab, lighting the way for him
Air: grit falling off his back
Lens: ap 7; ao=1 aoR=.06
Still: the slab
Type: none

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Belzoni's shoulders | HERO, "squeeze in" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow, .56 m, turned slantwise into .47 m of gap | the torn seam opens at 438.2 | candle from beyond: a bright edge along the shoulder | turban 437.2, left shoulder 437.6, sticks .3 s, right shoulder 438.1 with a jerk, boots gone at 439.1 | weight, anticipation, follow-through, rim light |
| the candle that burns down | "a couple of hours" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall, .19 m, then .10 m with wax run over the sill | it has lit two hours of work | it is the light | melts in the dissolve, 435.5 to 436.0; the flame sinks with it and goes on burning | light change, practical light |
| the small stones | "more lifting" | granite, now .47 m in all, five where there were three, roughness .9 | knocked in crooked | candle from the left | two more are there when the .5 s dissolve is over | contact shadows, bump mapping |


## Shot 76 | line 94 | 7.5 s | the shaft, the white passage
Set: `slab` cam=shaft 439.3 to 441.3; `crystal` cam=wall (new)
Says: "The walls are covered in crystals"
Reads: a rope runs down into a black shaft; then a big shoulder and a handful of candles go along a wall that is white all over and glitters like frost
Hits: on "crystals" 442.4 the glitter runs along the wall beside the candles as he goes: the only lovely thing in there, and nobody made it
Job: one place where we look only because it shines
Eye: the rope into the dark; then the sparks that travel with the flames
Size: macro
Camera: shaft: fov 40, straight down, 2 s; wall: fov 22, lens 9 cm from the crystals, slides along 1.1 m in 5 s at the speed of the candles
Sound: rope over an edge, feet on a wall; then small dry crackles as his sleeve touches the salt
Light: four wax candles held in one fist, from the right, moving left; nothing else
Air: breath that shows in the light
Lens: ap 15, focus on the crystals, his shoulder soft behind; ao=.6 aoR=.01; bloom .4 th 1.2
Still: the dark on the left, where they are going
Type: "the skin of a white lamb" in the serif, 444.9 to 446.6

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the salt crystals | HERO, "covered in crystals" | salt #E9E6DC, needles and curls 4 to 30 mm, in tufts like wet wool, some like twisted cord {N52}; roughness .15, clearcoat .8, thin ones let light through; build, subsurface scattering: tips glow by a warm emissive that follows the candle | nobody has breathed here for ages; his sleeve breaks a few | candles from the right, blue-grey shadows #8C97A2 to the left | each spark lights for .1 to .3 s as the flames pass; two needles fall at 443.6 | subsurface scattering, clearcoat, procedural instancing, emissive bloom |
| four candles in his fist | "a few wax candles" {N53} | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall times four, 18 mm; one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb | wax over his knuckles | they are the light | pass from right to left behind the crystals at .22 m a second, sway 1 cm | practical light, light change, depth of field |
| the rope | "down a shaft on a rope" | hemp #8C7A58, 24 mm, roughness 1 | two men's weight has made it hum | his candles far below, 4 m down | jerks twice, turns slowly, 1 turn in 3 s | weight, chiaroscuro |


## Shot 90 | line 113 | 5.1 s | the small stones, again
Set: `slab` cam=stones: the last frame of shot 66 to the pixel
Says: "those small stones under the slab"
Reads: three small stones under a huge slab, two of them wedged with a flake
Hits: on "stones" 546.1 we look at three small stones that we took for his, and somebody put them there long before
Job: somebody's hands were here, and Belzoni noticed and never asked
Eye: the wedged flake
Size: macro
Camera: fov 30, .12 m high, as shot 66 at 375.8; still; over the five seconds the light sinks
Sound: voice and flame
Light: the lamp on the floor at the left, a little further away than then
Air: dust that moves towards us
Lens: ap 9, focus on the stones; ao=1 aoR=.04
Still: the stones: nothing is different, and that is the point

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the three small stones | HERO, "those small stones" | granite chips .20 m, rough #6A645E, roughness .9 | placed by somebody: a flake pushed in with a thumb | lamp from the left | still, because nobody has touched them since; the light on them sinks 20 percent in 4 s | contact shadows, bump mapping, light change |
| the edge of the slab | what they carry | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`) | two bright chips from his levers were not there yet | a line of lamplight | dust runs out under it, .05 m a second | Fresnel, particles |


## Shot 128 | line 162 | 2.7 s | the gap, nobody in front of it
Set: `slab` cam=gap: shot 7 to the pixel, without Belzoni
Says: "who had that candle"
Reads: the low gap under the stone slab again, empty now, and a candle's light on the far side of it, waiting
Hits: on "candle" 797.8 the light on the other side moves a little, as if it had heard
Job: the question of the film, asked again
Eye: the flame, right, a little low
Size: close
Camera: shot 7's place, still
Sound: the ship's water is gone; one breath
Light: the candle beyond; the lamp on our side is out
Air: a few grains in the slit of light
Lens: as shot 7
Still: the stone

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the candle beyond | HERO, "who had that candle" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall | burnt down a third, by somebody | it is the light | stands from 796.3; at 797.9 it is moved 3 cm to the right in .4 s | practical light, light change, volumetric light |
| the slab's edge | what lies between us and the answer | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`), chips along the edge | iron marks | candle from below: a bright line | still, because it has given all it will; three grains of dust fall from it at 797.2, .5 s | Fresnel, contact shadows |


## Shot 129 | line 163 | 3.9 s | the levers, one man more
Set: `slab` cam=levers: shot 70 to the pixel
Says: "we've left him out"
Reads: the men at the levers again, exactly as before, but in the gap between the second and the third there stands a small man, bare to the waist, with his back to us
Hits: on "left" 801.3 the empty place that we never noticed has a small man's back in it
Job: the film catches itself doing what Belzoni does
Eye: the small bare back, in the middle, where there was nothing
Size: wide
Camera: shot 70's place, still; a hard cut at 801.2 from the old picture (no man) to the new one (man): everything else to the pixel
Sound: "hah" from five chests, where there were four
Light: as shot 70
Air: grit
Lens: as shot 70
Still: the four, in the same frame of the same movement

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the small man's back | HERO, "we've left him out" | bare torso, one skin #BE8660, 1.60 m, shoulder blades, spine, ribs; felt cap #6A2E2A; rough cotton trousers; roughness .5; build, subsurface scattering: in `clay.js` | a scrape down one side | lamp from the front: an edge along his ribs | is there at 801.2; breathes, 12 mm; one shoulder up | reveal, silhouette, rim light, subsurface scattering |
| the four men | so that we know the picture | as shot 70, cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin and blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow | tired, hands black from the iron | lamp from the front | the lift of 402.1 again, frame for frame | weight, silhouette |


## Shot 135 | line 171 | 4.3 s | the levers, he turns round
Set: `slab` cam=levers: shot 129 to the pixel
Says: "the one who said"
Reads: in the picture with the levers the small bare-backed man turns round, and it is Athanasi: "on account of his bulk"
Hits: on "bulk" 836.5 Athanasi looks past us at the giant beside him, up, and down
Job: we have heard his voice before
Eye: his back, then his face
Size: wide
Camera: shot 70's place, still
Sound: cloth; the lamp
Light: the lamp on the floor comes on to his face as he turns
Air: grit
Lens: as shot 70
Still: the four others
Type: "on account of his bulk" in the serif, small, in the place of shot 71, 835.6

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Athanasi, turning | HERO, "the one who said" it | bare torso #BE8660, the head of shot 134, roughness .5 | scraped along the ribs | lamp from low in front | 834.6 to 835.4: head, .1 s, shoulders, .1 s, hips; eyes to Belzoni 836.4, up 836.6, down 836.9 | reveal, follow-through, key light |
| Belzoni's back | "his bulk" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow, .56 m across | grey from the roof | an edge from the lamp | shoulders sink 1 cm at 836.8: he has heard | weight, rim light |


## Shot 138 | line 175 | 8.5 s | past him, along the floor
Set: `slab` cam=gap: shot 7
Says: "scraped through"
Reads: the giant is stuck at the gap; past him along the floor comes a small bare-backed man, scrapes under the stone beside him and is through; a 2 stands over him; his shirt hangs on a lever
Hits: on "scraped" 862.4 the stone takes the skin off his back and lets him through: what stopped the big man costs the small man a graze
Job: second, he says, and here is his shirt to prove it
Eye: the big still shoulder; the small moving back; the soles; the shirt
Size: medium
Camera: shot 7's place, drawn back 25 cm so that there is room on the right for him; still
Sound: breath held; skin on granite, short, sharp; a hiss; at 864.7 his voice from inside, hollow, no words
Light: the lamp behind on the left; a candle beyond that is already in there
Air: dust
Lens: as shot 7
Still: Belzoni, the stop of 29.5
Type: 2, on the plate, over him, 859.0

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Athanasi's back | HERO, he "scraped through" | bare torso, one skin #BE8660, ribs and shoulder blades that slide under it, roughness .5; build, subsurface scattering: in `clay.js` | a red scrape 9 cm long from 862.5 on | candle from beyond along the spine | crawls in from the right 860.6, head turned sideways, one arm ahead; sticks at 862.3 for .25 s; through; soles gone at 863.6 | subsurface scattering, weight, anticipation, rim light |
| the shirt on the lever | "his own clothes" | white cotton #D8D2C4, thin, roughness .95; an iron bar | still warm: it hangs in the shape of his shoulders | lamp from the left, light through a sleeve | thrown on at 861.5, swings twice, .5 s each | follow-through, forward scattering |
| Belzoni at the gap | what cannot follow | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow, as shot 7 | grey across the back | an edge from the candle beyond | still, because he is stuck; his eyes follow the small feet, 863.0 to 863.6 | silhouette, rim light |


## Shot 139 | line 176 | 2.9 s | three pairs of soles
Set: `slab` cam=soles (new)
Says: "Belzoni third"
Reads: three men go under a slab one after another, seen as the soles of their feet: 1, 2, 3; the third pair is enormous and gets stuck for half a second
Hits: on "third" 867.3 the giant's boots stick, kick once and go: he comes last into his own pyramid
Job: the order, seen from behind
Eye: the soles, in the middle, three times in the same place
Size: close
Camera: fov 30, .12 m high, .8 m behind; still; two hard cuts at 866.7 and 867.2
Sound: three slides, light, light, heavy
Light: from beyond, low
Air: dust kicked towards us
Lens: ap 7, focus on the soles; ao=1 aoR=.05
Still: the slab
Type: 1, 2, 3 on the plate, one on each

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Belzoni's boots | HERO, "third" | brown leather #4A3424, .34 m, nailed soles, roughness .6 | one nail missing, worn at the outside | light from beyond between them | stick at 867.3 for .5 s, kick, go at 868.2 | weight, anticipation, contact shadows |
| the first two pairs | first and second | bare soles: #6A3E28 long, cracked at the heel; #BE8660 small, pink, one with a cut; roughness .7; build, subsurface scattering: in `clay.js` | never had shoes; has shoes at home | light from beyond, red at the edges | .45 s each, in and gone | silhouette, subsurface scattering |


## Shot 147 | lines 187-188 | 7.7 s | the gap, the picture of the first minute
Set: `slab` cam=gap: shot 128 to the pixel
Says: "who's holding that candle"
Reads: the light behind the low gap under the slab, the very picture of the beginning, with nobody in front of it; then three pairs of soles go by in a row and the first one stays
Hits: on "candle" 933.7 the light stands there and waits; on "first" 939.1 the second and third pairs of soles fade and the bare first pair is left
Job: the question, and the one thing that nobody disputes
Eye: the flame; at 936 the soles; the first pair
Size: close
Camera: shot 7's place, still; at 935.2 shot 139's place, still
Sound: the breath; cloth on stone once, light
Light: the candle beyond
Air: grains in the slit
Lens: as shots 7 and 139
Still: the slab

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the candle beyond | HERO, "who's holding that candle" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall | nearly burnt down | it is the light | trembles; at 934.4 it is lifted 2 cm, .3 s | practical light, light change |
| three pairs of soles | "second", "first" | as shot 139: #6A3E28 bare and long, #BE8660, brown boots .34 m; roughness .7 | cracked heels; a cut; nails | light from beyond, between the toes | side by side 935.4; the third and the second go dark 938.3 to 939.0, the first stays lit | light change, silhouette |


## Shot 150 | lines 192-193, and the hold before them | 10.2 s | the far side of the slab
Set: `slab` cam=far (tried: `film/rough/argian-second-try.jpg`, and the whole figure in `argian-second-try-whole-figure.jpg`)
Says: "He calls him Argian"
Reads: a long hand sets a candle on a stone floor, takes it up again, and its light climbs to the face of a tall, thin, tired man of about thirty, who sits on his heels under a roof too low for him and looks at something we cannot see: ARGIAN; then he gets up as far as the roof lets him, until his head is out of the picture; then a dried fish on a string
Hits: on "Argian" 954.8 the light of his own candle reaches his face, and the plate that stayed empty twice has a name on it: he is the last man in the film to be given a face
Job: gladness: there he is. The whole film was made to show this man
Eye: the hand; the flame, going up; his eyes; then the way he folds himself
Size: close, and he outgrows it
Camera: fov 32, .80 m high, 1.25 m from him; still from 952.6 to 957.8; he goes up out of the frame; the fish: fov 22, still, .9 s
Sound: a candle's foot on granite, 952.9; lifted, 954.0; a palm laid on stone, 956.9; his back finds the roof, 957.6; a string creaks
Light: his candle, in his left hand at the height of his chin, .3 m to the side: it models one half of the face and leaves the other to the dark. **Never from below: light from below makes a man look like a threat.** Behind him, on the floor, the line of Belzoni's lamp under the slab
Air: his breath bends the flame
Lens: ap 6, focus on his eyes; ao=.7 aoR=.05
Still: his face, from 954.8 to 956.6: he has seen something fine and is thinking about it, and he does not look at us
New: 952.6 the hand and the candle on the floor; 954.0 he lifts it; 954.8 his face and his name; 956.8 he gets up; 957.8 his head leaves; 961.2 the fish; 962.4 back
Type: ARGIAN on the plate, 954.8, in the place of the empty plate; the caption AS ATHANASI TELLS IT comes back at 954.1

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Argian's face | HERO, "Argian" | a man, not a type (V16): proportions from life, an ordinary nose and mouth, lids at rest over dark brown eyes, a beard of a few days; skin #6E4A35, roughness .5; a plain cotton cap #A79C86; build, subsurface scattering: in `clay.js` | dust on the brow and cheekbones, shadows under the eyes: he has pulled a lever for a day | candle from his left, level with his chin; a flame in each eye; the far side in the dark | the light climbs from his chest to his eyes 954.0 to 954.8; the eyes move from the flame to the room, 955.4, .2 s; one blink at 956.3 | key light, chiaroscuro, subsurface scattering, clearcoat |
| his hands | "gigantic height, but as thin": it is in the hands and the forearms, .31 m long | one skin #6A4632, .205 m, thin wrists with the bone showing; the right one flat on the wall, the left round the candle; build, subsurface scattering: in `clay.js` | wax on the thumb, dust in the lines, a healed cut | the flame just above the left one: fingertips and thumb red at the edges; the right one throws a shadow on the wall | left: sets down 952.9, takes up 954.0; right: laid on the wall at 956.9, and he pushes himself up by it | subsurface scattering, practical light, contact shadows, soft shadows |
| the way he folds himself | the roof is 1.22 m and he is 2 m tall | **one long shirt in one piece** from the shoulders to the floor, cotton #8C816C, roughness .95, sleeves to the elbow; collarbones in the neck of it; he sits on his heels, his head bent under the roof | mended at the shoulder, grey at the knees | candle from the left, the folds run down from the shoulder | up from 956.8: weight on the right hand, one knee, shoulders against the roof 957.6, head out of the frame 957.8 | weight, follow-through, silhouette, bump mapping |
| a stock-fish on its string | "That's a dried fish": nobody knows the word. A second, plain, and never in one picture with his face | split cod, dried grey-gold #A8987A, .75 m long, .12 m wide, fins like paper, roughness .7 | salt in its folds, a loop of string through the tail | daylight from the left | turns 15 degrees and back, 1.8 s, from 961.2 | bump mapping, ambient motion |


## Shot 151 | line 194 and the hold | 5.4 s | he talks; and one second and a half of the fair
Set: `slab` cam=tells (new); `fair` cam=behind 966.7 to 968.2 (shot 3)
Says: "all the rooms"
Reads: the tall man sits on his heels among three others by his candle and shows with long arms: this way, that way, and that way; then, without a word, the thin man of the fair on the giant's back, black against the canvas
Hits: on "rooms" 965.7 his whole arm goes out, and the shadow of it goes further than the light: he has seen something fine; the others lean in
Job: what he talks about is the place, and not himself. Then a thought that nobody says aloud
Eye: his hands; the arm; the back of the thin man, in the same place in the frame
Size: medium
Camera: fov 32, .5 m high, 2.2 m away; still; then shot 3's second camera, still
Sound: a light quick voice, no words; at 966.7 only a crowd, a long way off
Light: the candle, low; then the canvas
Air: smoke; pipe smoke
Lens: ap 4, focus on him; ao=.9 aoR=.08
Still: the giant and the thin man in the second picture: only feathers move
Type: none

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Argian's arms | HERO, "all the rooms" | one skin #6A4632, .87 m each, long and thin, the forearm swelling a little below the elbow, roughness .5 | a scrape along one forearm | candle from below, both hands bright | points left 963.7, back 964.5, right 965.0, the whole arm 965.7 in .4 s; his fingers show a pointed roof at 966.1 | follow-through, soft shadows, silhouette |
| the men who listen | what he does to them | backs of cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin and one big blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow | tired, awake now | an edge from the candle in front | lean in 6 cm at 965.8, one .15 s after the other | rim light, anticipation |
| the thin man of the fair | the second planted thing comes back | shot 3's back, black tailcoat #1E1B19, long legs over two men's shoulders, roughness .95 | the button is missing | canvas sun from behind | hangs on; one foot swings 3 degrees | silhouette, rim light |


## Shot 152 | lines 195-196 | 7.9 s | the opening picture, turned round
Set: `slab` cam=gapin (tried: `film/rough/gapin-third-try.jpg`)
Says: "One book's got the candle"
Reads: from the inside we look out through the low gap: a big bearded face lies sideways on the floor under the edge of the stone, lit by a candle in a thin hand near us, and looks at the flame; then the candle is lifted and carried away, and the face goes dark
Hits: on "naked" 974.5 the light leaves his face from the chin up: the giant, who was somebody all through the film, lies in the dark, and the other man goes on
Job: law 1, the other way round: he is lit by the man he did not name
Eye: the flame, left, large; his eyes, right, under the stone
Size: medium
Camera: fov 34, .16 m high, 1.55 m inside; still
Sound: the breath of the first minute, from the other side; cloth, bare feet: for the first time they go away from **us**
Light: the candle, #FFCE9A, .5 m from us, on the floor, left; from 972.9 lifted and carried back past us to the left
Air: dust in the candle's circle
Lens: ap 5, focus on his nearer eye; ao=.9 aoR=.06
Still: he: only his eyes and, once, his lids
Type: none; no plate, no caption

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Belzoni's face under the stone | HERO, he sees who has "the candle" | the head of shot 14, cheek on the granite, turban pushed up by the edge, beard fanned on the floor, both eyes on the flame; skin #C98F6B, a flame in each eye; build, subsurface scattering: in `clay.js` | everything he has done is on it: dust, salt, a graze | candle from the left and in front, low; the slab's edge puts a shadow over his brow | eyes follow the flame from 972.9: up, left; the light leaves chin 973.4, mouth, nose, and the eyes last at 975.4; a blink at 974.9 | light change, clearcoat, subsurface scattering, contact shadows |
| the candle and the thin hand | "the other one's got the name" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall, a stump of .08 m; one skin #6A4632; build, subsurface scattering: warm emissive round the flame | we know this hand | it is the light; red between the fingers | the hand closes round it 972.5, lifts 972.9, shields it, carries it out to the left by 975.6 | practical light, subsurface scattering, follow-through |
| the slab from inside | the same edge | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`); the levers' chips are on the other side: here the edge is whole | nobody has touched this side | candle from below along it | its shadow climbs down over his face as the light goes, 973.4 to 975.4 | light change, contact shadows |


## Shot 153 | line 197 | 5.8 s | down the passage
Set: `slab` cam=away (new)
Says: "nobody wrote down"
Reads: two bare feet and a small light go away down a long low dark passage, smaller and smaller, until the light is a point and goes out
Hits: on "down" 980.6 the light goes out, and we never got any nearer to him
Job: the end: somebody leaves with the light, and we stay
Eye: the light, exactly in the middle
Size: wide
Camera: fov 34, .16 m high, turned round from shot 152's place, still; we do not follow
Sound: bare feet, cloth, further and further; out of hearing before "wrote" 980.2; after the last word nothing
Light: the candle in front of him: it runs along the four dressed walls in long lines that draw together
Air: nothing
Lens: ap 0; ao=.8 aoR=.1; grain .05
Still: we are

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the light going away | HERO, what "nobody wrote down" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall, hidden by his legs, seen as a glow round them, then a point of 3 px | it was never his own for long | it is the light | 8 m in 4.4 s, bent, with a sway at each step; a point at 980.2, out at 980.6 | light change, practical light, emissive bloom |
| two bare feet and a bent back | "what the other men did": they called him | one skin, soles #8A5A44; tunic #B9AE98, folded under the roof, roughness .9 | the scrape of the slab | edge from his own light in front | steps .6 s each, heels first, slower at the end | silhouette, rim light, weight |
| the four walls | fine work, and nobody in it | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`) on all four sides, 1.07 m wide and 1.22 m high, sloping 26 degrees, dressed by hand and dull, a soft sheen only where the lamp grazes it {P11} | as if untouched by hand or foot {D1} | four long reflections of the flame | the lines draw together and go out from near to far, 976.1 to 980.6 | Fresnel, clearcoat, light change |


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

# The giant, 0.0 to 46.2

## Shot 1 | line 1 | 3.2 s | the fair, a packed booth
Set: `fair`, cam=crowd (tried: `film/rough/five-men-third-try-lit.jpg` has the place, the light and the crowd in its seats)
Says: "used to be one"
Reads: in a packed fairground tent an enormous man in a feathered cap gets up from a small chair, and goes on getting up until his feathers touch the canvas
Hits: the chair is far too small for him, the feathers bend against the roof on "be" 2.2, and a row of heads in front tips back
Job: he is the biggest thing anybody here has seen, and we find it out with them
Eye: the white feathers, middle of the frame, rising
Size: full, from the second row
Camera: fov 32, .75 m high, 8 m from him, the place of shot 4; still for .4 s, then tilts up 9 degrees half a second behind him and is late on purpose
Sound: a chair creaking under a big weight; a crowd without words; one coin in a tin; the creak stops when he is up
Light: the sun, outside, behind the canvas, a little left of him: the whole wall glows. No light on his face
Air: dust and pipe smoke, thin, in the glow; .05 m a second to the right
Lens: ap 3, focus on him; the heads in front soft; ao=.9 aoR=.2
Still: the tent pole on the right, because it is the ruler he is measured against
Type: LONDON, 1803 on the plate at 3.4, so that it falls into shot 2

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the giant | HERO, "he used to be one" | 1.99 m; belted robe of worn plum velvet #4A2C3A, sheen .5; cap #7A2C2A with three white ostrich feathers .30 m long; roughness .9 | elbows rubbed pale; a costume that many shows have sweated in | sun from behind through canvas: a bright edge all round, his front dark | gathers forward .3 s, rises in 1.7 s with hands on his knees, feathers bend .15 s after his head stops | silhouette, rim light, sheen, anticipation, follow-through |
| the chair | the ruler: a chair everybody knows | turned ash wood #6B4A2E, seat .43 m high, roughness .6; build, physics: one damped swing about its back feet | one rung replaced with a paler stick | glow from behind, its legs draw thin black lines | rocks back 4 degrees and settles in .5 s when he leaves it | silhouette, contact shadows, physics |
| the crowd in its seats | we sit among them; they tell us how high to look | black felt, straw and wool, roughness 1, each .25 m; sixty of them, no two the same: they sit now, and in shot 4 they stand up | bonnet ribbons creased, a hat with a dent | none: black against the canvas | tip back one after another, .1 s apart, from 1.4 | silhouette, depth of field, procedural instancing |
| the canvas | "a booth": the light of the place | sailcloth #E3D3AE, .6 m strips with a double seam, roughness 1, 14 by 8 m | patched twice, brown tide line of old rain | sun through it; shadows of two people walking outside | breathes 3 cm in and out over 4 s | ambient motion, volumetric light, forward scattering |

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

## Shot 3 | line 3 | 6.3 s | the fair, the climb
Set: `fair`, cam=climb, then cam=behind (new)
Says: "two people on his shoulders"
Reads: a huge man is loaded with people: two sit on his shoulders, one lies in his arms, and a long thin man takes a run, jumps on to his back and climbs to the very top, a leg over a shoulder of each of the two {T2}
Hits: each man lands on his own word, and the giant sinks two centimetres each time and comes up again: his knees take the weight and nothing else shows it
Job: we count them with the voice, and we remember the thin back
Eye: 9.6 the left shoulder, 10.9 the arms, 12.0 the running man from behind the lens, 13.0 his long legs, one over a shoulder of each sitting man
Size: medium for the first two landings, then full from behind
Camera: medium, fov 30, 1.5 m high, 3 m away, from his front left, his face cut off by the upper edge; at 11.6 a cut behind them: fov 34, 1.1 m high, 4 m away, follows the runner .5 m
Sound: a boot on a thigh at 9.4, a slap on a shoulder at 9.6, a grunt of cloth at 10.9; four running steps from 11.9; two slaps of thin hands on two shoulders at 13.0
Light: the canvas behind them; from behind them the light comes from our own side, a lantern on the tent pole #FFCE9A, weak, on their backs
Air: sawdust kicked up by the runner, falls in .6 s
Lens: ap 4, focus on whoever lands; ao=.9 aoR=.15; shutter=.5 from 12.0 to 12.9
Still: his feet, because they never step: that is his strength

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the thin man's back | HERO, "a tall skeleton of a man"; he comes back without a word at 966.7 | 1.88 m, shoulders .34 m wide; a black tailcoat #1E1B19 too short in the arms, roughness .95 | shiny at the elbows, one button gone at the back | lantern from our right: the shoulder blades show through the cloth | crouches .2 s, runs 3 m in .8 s, jumps at 12.7, is on at 13.0, swings his legs over the two men's shoulders by 14.0, coat-tails arrive .2 s late; his hips end at 2.05 m, his head at 2.9 | silhouette, anticipation, motion blur, follow-through |
| the two on his shoulders | "two people on his shoulders" | two men, 1.62 m, blue and brown coats #2E3A44, #5A4632, roughness .95; boots .28 m | mud on one pair of boots, the other pair Sunday clean | edge from the canvas, faces turned to each other and dark | swung up in .7 s each, landings 9.35 and 9.65; boots swing against his chest and stop in .5 s | weight, follow-through, silhouette |
| the one in his arms | "one in his arms" | a small fat man, 1.55 m, waistcoat #6E5A34, roughness .9; build, physics: the shoe falls 1.1 m in .47 s and bounces once | shirt-tail out, laughing | an edge of canvas light, from behind | swept up from 10.4, held at 10.9, one shoe drops at 11.3 | physics, weight |
| the giant's knees | they take the weight: the whole cost of the trick | white breeches #D8CFBC, roughness .9, calves .44 m round | knees grey from kneeling | from the left | 2 cm down in .15 s and back in .35 s at each landing | weight, anticipation, contact shadows |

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

## Shot 5 | line 5 | 4.3 s | Giza, 1818
Set: `giza`, cam=match (new)
Says: "the way into a real one"
Reads: a real pyramid, in the same place and shape as the pile of men, and at its foot one very small man walking up to a heap of fallen stone
Hits: on the cut 17.3 the men have turned to stone, and he, who filled a tent, is a dot; on "into" 20.0 the dot goes in among the stones of the pyramid and is gone
Job: from the biggest man in the room to the smallest thing in the picture, in one cut
Eye: the point of the pyramid where his head was, then down to the one thing that moves
Size: vast
Camera: **a long lens**, fov 8, 1.7 m high, 1,650 m away; still for .6 s, then sinks in 2 percent; the point at x 960 y 190, the sides 1.243 down for 1 across, as in shot 4. From 420 m with fov 32 the base is too wide and the cut does not fit (blocked out: `film/rough/pyramid-on-the-cut-first-try.jpg`; stone, sand and sky are not finished there)
Sound: dead stop at 17.3; .3 s of nothing; then wind over sand and, far away, one kite
Light: one winter sun, high, from the left and a little behind us; sky #B9C4C9 as bright as the canvas was
Air: thin haze #C9CCC4, so the point is paler than the foot; a thread of dust at the foot
Lens: ap 0; ao=.6 aoR=8
Still: the pyramid, because nothing has ever moved it
Type: GIZA, EGYPT. 1818 on the plate at 17.7

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the second pyramid | HERO, "a real one" | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95; smooth cap #D8CDB2 on the top quarter with a torn lower edge | four thousand years: edges eaten, a dark band of fallen stone along the foot | sun from the left: left face bright, right edge drops to #7C7566 | still, because the joke is that it does not move; two cloud shadows cross it at 12 m a second | procedural instancing, bump mapping, soft shadows, volumetric fog |
| Belzoni, a dot | "he": the ruler | 1.99 m, 10 px high; dark coat, pale turban, roughness .95 | walks as he walks everywhere, long and slow | sun from the left; his shadow is longer than he is | walks 5 m to the right, .95 m a second, and is behind a block at 20.2 | silhouette, contact shadows |
| the heap | what hides the way in | blocks .6 to 2.4 m, #B7A888, roughness .95, 900 instanced; build, displacement: each block has its corners pushed in by up to 6 cm | broken from the face above them, so the breaks are paler | hard shadows between them | a little dust slides off one, .5 s, where he goes in | procedural instancing, displacement, contact shadows |

## Shot 6 | line 6 | 7.1 s | the granite passage, the slab
Set: `slab`, cam=gap (tried)
Says: "a slab of granite across the passage"
Reads: in a low stone corridor a very big man and others lever up a slab until there is a gap at the floor, knee high
Hits: he leans aside on "slab" 22.5 and the slab is there from wall to wall; two heaves from 25.1 and the gap is .20 m, then .36 m, enough for a man on his stomach
Job: show the only way on, and how low it is, before we say who does not fit
Eye: the black line at the foot of the slab, right of the middle, growing
Size: medium
Camera: fov 40, .50 m high, 1.75 m from the slab, a little to the right; still, drops 6 cm with him as he crouches (tried)
Sound: a dull knock when he leans on stone; iron on granite twice, a stone tapped in after each; grit
Light: his own lamp on the floor behind him on the left, weak; it edges his coat and shows the slab; beyond the gap, black
Air: stone dust from each heave, hangs 1.5 s in the lamplight
Lens: ap 2, focus on the edge of the slab; ao=.9 aoR=.10
Still: the walls and roof, because the room must feel solid when the slab moves

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the slab | HERO, "a slab of granite" | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`); 1.83 by 1.52 m, .38 m thick, front dressed flat, lower edge broken by iron; build, bevelled edges: rounded box, 4 mm | bright chips 1 to 3 cm along the lower edge: the only fresh marks in the passage | lamp from low left, so its flat front shines like a dark mirror and the edge catches a line | up .16 m in two heaves, 25.1 to 27.5; each .35 s up, a 1 cm drop on to the stones, still | weight, Fresnel, bevelled edges, contact shadows |
| Belzoni's back | "he": he fills the corridor | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried) | sand in every fold, a tear at the shoulder seam | lamp behind him: an edge down the left of his coat | leans aside in .7 s on "slab"; shoulders load .2 s before each heave | rim light, silhouette, anticipation, follow-through |
| two levers and a fist on each | "they lever it up" | iron bars #3A3836, 30 mm, 1.1 m long, metalness .9, roughness .45; two hands in one skin #7A4A30 | polished where they are held | lamp glints along them | bend 4 mm, go down .3 m in .35 s | metalness, weight, anisotropic reflections |
| three small stones | they hold the slab; they come back in 81 and 113 | granite chips, .10 to .16 m, roughness .8, in the grooves at both sides; build, physics: they settle 5 mm as the slab comes down on them | fresh faces | in the slab's shadow | pushed in .15 m in .4 s after each heave | contact shadows, physics |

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

## Shot 8 | line 10 | 5.6 s | outside the gap, his hands
Set: `slab`, cam=hands (new), matched to shot 9
Says: "the giant's name that got left out"
Reads: two enormous dusty hands lie on a man's knees, and turn over, and there is nothing in them
Hits: on "left" 44.8 the two empty hands open; the next picture has the same hands on a newspaper
Job: turn the pity round: it had been done to him first
Eye: the two palms, middle, side by side
Size: close
Camera: fov 30, 1.0 m high, .9 m in front of his knees, looking down 35 degrees; still
Sound: his breath out; the far cloth is gone; on 46.17 the first page turns, before the picture
Light: his lamp only, on the floor to the left; the far light is out
Air: dust settling through the lamp, .05 m a second down
Lens: ap 8, focus on the hands; ao=.8 aoR=.03
Still: his knees and the wall, because the hands must speak

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| two empty hands | HERO, "the giant's name that got left out" | one skin each, .23 m, #C98F6B, palms #D9A98A, roughness .5; build, subsurface scattering: in `clay.js` | granite dust in the lines, a split nail, the scar | lamp from low left: every line of the palm has a shadow | rest until 44.3; turn over in .8 s, the right .12 s before the left; fingers uncurl last | subsurface scattering, bump mapping, follow-through |
| his knees | "the giant": cloth we saw in the gap | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow over wide cotton trousers #6E6656, roughness .95 | worn thin at the knees, grey with dust | lamp from the left | rise 3 mm with his breath every 3 s | contact shadows, ambient motion |
| the wall behind him | where he is | Aswan granite #4A4744, roughness .5, no clearcoat, 3 mm flecks of pink and black (`kind` granite, not `rough`) | smooth where no man has touched it | a long soft streak of the lamp | the streak trembles with the flame, 2 to 4 times a second | Fresnel, roughness variation |

# Other people's names, 46.4 to 87.1

## Shot 9 | line 11 | 3.5 s | Cairo room, the newspaper
Set: `cairo` dressing=day, cam=paper (new)
Says: "the newspapers have come from Europe"
Reads: the same two enormous hands press a big newspaper flat on a sunny table and hold down its corners
Hits: on the cut 46.4 the two empty hands of the last picture have a newspaper under them, and the sheet is not strong enough to lie flat against them
Job: a new place and a new year in one breath, by the hands we know
Eye: the hands, where they were in shot 8, to the pixel
Size: close
Camera: fov 30, 1.0 m above the table, .5 m back, looking down 50 degrees: his own view; still for 1 s, then drifts down 6 cm towards the first drawing
Sound: a page turns at 46.17 and is smoothed at 47.6; a street behind a lattice, no words
Light: winter sun through the lattice from the upper right: small squares of light, 30 mm, on the paper
Air: motes in the sunbeams, .03 m a second
Lens: ap 6, focus on the paper; ao=.7 aoR=.02
Still: the table, because the paper has to look thin on it
Type: CAIRO, WINTER 1817 TO 1818 on the plate at 46.8

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the newspaper | HERO, "the newspapers have come from Europe" | rag paper #DCD2BA, .60 by .44 m open, roughness .85; four columns of grey lines that cannot be read, nine small line drawings of statues; build, gobo: a real lattice in front of the sun light | folded in eight for months in a post bag: the folds stand 6 mm proud and are dirty | sun squares through the lattice from the upper right | springs back 2 cm at the corners when he lets go, .4 s | bump mapping, gobo, contact shadows |
| his two hands | the match from shot 8 | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb, washed now, a pale line where a ring of dust was; build, subsurface scattering: in `clay.js` | nails cut short, one split | sun from the upper right, red at the edges of the fingers | press outwards from the middle, 46.4 to 47.8 | subsurface scattering, ease out |
| a coffee cup | Cairo, morning, small beside his hand | white china #D8D4C8, 60 mm high, roughness .15, clearcoat .6; coffee #1E120B | a brown ring on the table from the last one | a hard spot on its rim from the lattice | the coffee trembles .4 s when his fist comes down | clearcoat, Fresnel, contact shadows |

## Shot 10 | lines 12-13 | 8.9 s | the newspaper itself, his finger
Set: `cairo` dressing=day, cam=column (returns after 144)
Says: "somebody else's name on it"
Reads: a huge finger slides along under the line below each drawing of a statue, one after another, reaches the empty white foot of the last column, stops, and starts again from the top
Hits: on "name" 54.2 the finger pushes harder and leaves a dent; at 57.0 it arrives in the white space where a name would be, and there is nothing under it
Job: a man looks for himself and is not there
Eye: the fingertip, always; at 57.0 the white space
Size: macro, a column is a third of the frame wide
Camera: fov 22, .35 m above the page; goes exactly as fast as the finger, .09 m a second, and stops when it stops
Sound: dry skin on paper, line by line; it stops at 57.0
Light: lattice squares slide over the page from the upper right, one of them comes to rest on the white space at 57.6
Air: motes, few
Lens: ap 9, focus on the fingertip; ao=.7 aoR=.01
Still: the page, because only the search may move
Type: BELZONI. NOT MENTIONED, 57.0, in our lettering beside the page, on the dark of the table

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the fingertip | HERO, it looks for his name | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb; the first finger 24 mm wide on lines of print 3 mm high | ink comes off on it: greyer at every column | sun from the upper right | along line one 50.0 to 51.2, two, three quicker; stop at 57.0, .6 s of nothing, back to the top in .5 s | bump mapping, ease out, anticipation |
| nine drawings of statues | "everything that he's found in Egypt" | line engravings, 40 mm high, ink #3A342C on #DCD2BA, roughness .9; under each one grey line; build, gobo: the lattice | printed a little crooked | each brightens as a lattice square crosses it | the light square crosses one every 1.1 s | gobo, roughness variation |
| the white space | the empty place at the end of the column; it comes back at 706 | bare paper #E6DDC8, .11 by .07 m, a crease through one corner | nobody has been there | gets the light square at 57.6 | light comes to rest in .5 s | light change, reveal |

## Shot 11 | line 14 | 2.8 s | the newspaper, held
Set: `cairo` dressing=day, cam=crease (new)
Says: "a little vexed"
Reads: a big hand slowly closes on a newspaper, and the page wrinkles into the fist, while the words beside it say "a little vexed"
Hits: on "vexed" 60.4 a crease runs right through the page, and it stays there for the rest of the film
Job: the words are polite and the hand is not
Eye: the knuckles, left of the middle; the words stand on the right
Size: close
Camera: fov 26, table height, .5 m away; pushes 3 cm, very slowly
Sound: paper gathering, small, close
Light: sun low from the right now, along the page, so every wrinkle throws a shadow
Air: two or three motes
Lens: ap 12, focus on the knuckles; ao=.8 aoR=.02
Still: everything but the hand, because the line is a man holding himself in
Type: "a little vexed" in the serif at 60.2, right third

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| his closing hand | HERO, "vexed" | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb; tendons rise 2 mm; build, subsurface scattering: in `clay.js` | ink on the first finger | sun from the right, the far side dark and warm | fingers draw in 35 mm from 59.2 to 60.9, slowing; then only a pulse at the wrist, 1.1 s apart | bump mapping, subsurface scattering, weight |
| the page | what he does to it | rag paper #DCD2BA, .1 mm, roughness .85; build, physics: ridges as a height map that grows from the fist, 1 to 9 mm | the crease stays: it is there after 144 as well | low sun from the right along every ridge | wrinkles run 4 cm ahead of the fingers, .1 s late | physics, contact shadows |

## Shot 12 | line 15 | 5.6 s | Siberia, one second and a half of it
Set: `cairo` cam=column, then the flash `snow` 65.6 to 67.2
Says: "the governor of Siberia"
Reads: the finger taps on names in the newspaper; then a stiff little man in huge furs sits at a desk in the middle of a white plain and writes, as if that were normal
Hits: on "Siberia" 65.8 the warm page is gone and there is a desk in the snow with nothing round it: that is how much those people had to do with it
Job: his joke, seen exactly as he says it
Eye: the finger; then the black shape in the middle of the white
Size: vast
Camera: page as in shot 10 until 65.6; then fov 28, 1.2 m high, 40 m away, dead still, he is a tenth of the frame high
Sound: three taps on paper at 61.7, 62.4, 63.0; on the cut wind, and a pen scratching far too near
Light: page: lattice sun. Snow: a flat white sky, no sun, the light comes from the ground too
Air: thin blown snow, 3 m a second to the right, in one low sheet
Lens: ap 2; ao=.5 aoR=.5
Still: the furs, because he takes himself seriously
Type: "the governor of Siberia" in the serif, dark on the snow, 65.2 to 67.2

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the man in furs, from behind | HERO, "the governor of Siberia" | bearskin #2A211B with 40 mm hairs in clumps, hat .35 m high, roughness 1 | snow on his shoulders, 2 cm: he has been here for hours | white from all sides, a soft dark under the desk | dips the pen once, 66.0 to 66.5; steam of one breath at 66.6 | silhouette, anisotropic reflections, ambient motion |
| the desk | an office where there is none | mahogany #4A2A1C, 1.4 m, roughness .35, clearcoat .4; one green blotter | snow drifted 20 cm up one leg | flat white from above | still, because somebody seriously put it there; the edge of a paper flaps 4 times a second | clearcoat, contact shadows |
| the plain | nothing to do with it | snow #E4E8EC, wind ripples 3 cm high, roughness .9 | no footprints: how did he get there? | sky from all sides | drift runs over the ripples, 3 m a second | particles, bump mapping |

## Shot 13 | line 16 | 2.3 s | the purse on the names
Set: `cairo` dressing=day, cam=column
Says: "sent him the money"
Reads: a closed cloth purse with a pound sign, £, on its paper tag drops on to the names in the newspaper and covers them
Hits: on "money" 68.5 the purse lands on the names, and they cannot be read any more: money has taken their place
Job: they paid, so they are in the paper
Eye: the purse, middle
Size: macro
Camera: fov 22, .35 m above the page; jumps 4 mm when the purse lands, and is still
Sound: a soft heavy drop with metal inside, exactly at 68.5
Light: lattice sun from the upper right; the purse has a short shadow
Air: a puff of paper dust
Lens: ap 9, focus where it lands; ao=.8 aoR=.03
Still: the hand that let it go stays out of the picture, because nobody owns up to it

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the purse with £ on its tag | HERO, "the money"; the £ is the only writing | plain linen #A89878, drawn shut with cord, .13 m, roughness .95; tag of card #E9DFC8; build, physics: squash and one settle | dark at the neck from many hands; no sum, because nobody says one | sun from the upper right, folds deep | falls .25 m in .22 s, flattens 15 percent, the coins inside shift .1 s later, the tag turns face up at 68.9 | weight, physics, follow-through, bump mapping |
| the names | what it covers | grey print on #DCD2BA, 3 mm high, roughness .85 | rubbed by his finger | in the purse's shadow at the end | still, because they are only covered, not gone; one drawing's corner shows and lifts 2 mm | contact shadows |

## Shot 14 | line 17 | 4.9 s | Cairo room, his face
Set: `cairo` dressing=day, cam=face (new)
Says: "called Giovanni Belzoni"
Reads: a newspaper comes down and behind it is a huge bearded man in a great pale turban with tired, heavy eyes, who looks at us and then past us
Hits: on "Belzoni" 70.6 the first face of the film is in the light: before this he was a back, two hands and a shadow
Job: now somebody has written him down, so now we may see him
Eye: his eyes, upper middle; at 72.6 where he looks, to the right
Size: medium
Camera: fov 26, 1.45 m high, 1.9 m away; still, then follows his look 3 degrees to the right on "Salt"
Sound: paper lowered; the street
Light: lattice sun from the upper right crosses his turban first (69.9), his eyes at 70.3, his beard at 70.6: the light has him before the paper has gone
Air: motes in the beam
Lens: ap 9, focus on the nearer eye; ao=.7 aoR=.04
Still: his body, because lids and one brow do the acting
Type: GIOVANNI BELZONI on the plate at 70.6

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Belzoni's face | HERO, "Giovanni Belzoni" | sculpted head (tried): heavy lids that cover a third of the iris, long straight nose, thin moustache turned out at the ends, beard of 7,000 hairs .10 m long, skin #C98F6B; build, subsurface scattering: in `clay.js` | sun lines at the eyes, a peeling nose | lattice sun from the upper right, squares 40 mm on his cheek; bounce from the paper from below | the lids come up from 69.7, eyes to us at 70.3, one blink at 71.4, eyes to the right at 72.6, head .1 s after them | subsurface scattering, anisotropic reflections, key light, bounce light |
| the newspaper's edge | it uncovers him | rag paper #DCD2BA, .1 mm, the new crease through it | crumpled at one side | sun through it from behind: it glows | sinks .4 m from 69.6 to 70.5, slowing | reveal, forward scattering |
| his turban | how we know him in black | cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried), a striped band #7A2C2A and #D8CFBC, 5 cm wide | the roll above the brow is grey from sweat | sun from the right, creases dark | its loose end swings 2 cm after his head turns | bump mapping, follow-through, silhouette |
| the lattice behind him | Cairo and not London | turned cedar lattice #4B3220, 12 mm beads, 30 mm holes, roughness .7, out of focus; build, gobo: real beads | one bead missing | bright behind, so his turban has an edge | squares of light creep 1 cm a second | gobo, depth of field |

## Shot 15 | line 18 | 4.9 s | the Nile, a statue goes on board
Set: `river`, cam=plank (new)
Says: "What he digs up belongs to Egypt"
Reads: a great stone head on ropes is dragged up a plank from the bank on to a boat, and its label says BRITISH MUSEUM; the men who pull stand on the land it is leaving
Hits: on "Egypt" 75.9 the statue is on the bank among the men who pull; on "Museum" 78.1 it is on the boat, the bank is empty, and the men are looking at where it was
Job: say nothing about whose it is, and let everybody see it leave
Eye: the stone face, going from left to right
Size: wide
Camera: fov 34, 1.6 m high, 14 m away; goes along with it to the right 3 m in 4 s, slow, because it is heavy
Sound: rope creaks tight, one after another; wood groans at 77.0; water slaps at 77.9
Light: low sun off the water from the right: warm on the stone face, blue shade on the men
Air: river haze, low, #B9C4C9
Lens: ap 3, focus on the statue; ao=.7 aoR=.4
Still: the other bank, far, because we measure by it

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the great stone statue | HERO, "what he digs up" | granite #6E625A, 2.4 m high, a calm broken face, roughness .6, polished cheek .3 | sand still in one ear; a rope burn, fresh, on the shoulder | sun from the right on its cheek | 2.2 m in 3.6 s in three pulls; tilts 4 degrees going over the rail; the boat goes down 12 cm under it at 77.6 | weight, follow-through, contact shadows, bump mapping |
| the label BRITISH MUSEUM | where he thinks it is going: his hand, no question mark | card #E9DFC8 on cord, .22 by .12 m, black capitals by hand | one corner bent | turns into the sun at 77.9 | swings and turns to us, .6 s, once | follow-through, bump mapping |
| eight men on the ropes | Egypt: it leaves them | cotton tunics #B9AE98, tied at the hips, skullcaps, bare forearms #7A4A30, roughness .95 | palms and hems grey with mud | in the shade of the bank, an edge of sun | lean back 25 degrees, step, step; at 78.3 the ropes go slack and they straighten one by one | silhouette, weight, procedural instancing |
| the boat | it takes it away | a river boat, 14 m, planks #6B5236, one furled white sail #D8D2C4, roughness .8 | a patched side, a wet line that shows how deep it lay before | light from the water runs along the planks | sinks a hand's breadth, rolls 2 degrees, settles in 2 s | weight, planar reflections, wet surface sheen |

## Shot 16 | lines 19-20 | 7.8 s | Cairo room at night, one lamp between two men
Set: `cairo` dressing=night, cam=credit (new); returns, reversed, at 120
Says: "always had the credit"
Reads: at a table at night a thin gentleman puts down a purse, then pushes the only lamp across to a giant, and now he himself is in the dark; the giant folds his arms and looks away
Hits: on "credit" 83.5 the lamp has gone across the table, and the light with it: Salt is dark, Belzoni is lit, and he will not even look at it
Job: money and light on one table, and who gets which
Eye: 81.2 the purse, left; from 82.4 the lamp, from left to right; 84.9 the two profiles
Size: medium
Camera: fov 30, table height plus .3 m, 3 m away, square on; does not move, because the light does
Sound: the purse set down at 81.2; the lamp's foot scrapes over wood from 82.5 and stops at 83.5; then a dog, far away
Light: one oil lamp: with it on the left Salt has the light, on the right Belzoni has it. Nothing else but a cold line of night from the window behind them
Air: lamp smoke, a thin thread, bends when the lamp moves
Lens: ap 4, focus on the lamp; ao=.9 aoR=.06
Still: the two men in 84.4 to 87.1: they look two ways, only the flame moves
Type: HENRY SALT, BRITISH CONSUL on the plate at 79.6

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the lamp | HERO, "the credit" is light, and he gives it away | brass lamp #A8803E, .24 m, metalness 1, roughness .35, flame behind a clear glass | wax and thumb marks on the foot | it is the light | gathers .15 s, .85 m across the table from 82.5 to 83.5, slows as it lands; flame leans back and overshoots once | practical light, light change, metalness, weight |
| Salt | "he's only the one who's paying" | 1.72 m, narrow, blue coat #2E3E58, high white collar, pale fine face #DDB295 | ink on his cuff; squares the edge of a paper before he speaks | lamp full on his face until 82.6, then only a cold rim | puts the purse down with two fingers at 81.2; from 83.5 his hand stays open where the lamp stood | key light, rim light, silhouette |
| Belzoni | "always had the credit", and will not hear it | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow, folded arms .7 m wide, cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried) | sits on a chair too low for him | dark; lamp from the left on him from 83.0 | looks away to the right at 83.9, .1 s eyes, then head | light change, silhouette, follow-through |
| the purse | the money, now his | the linen purse of shot 13, .13 m, roughness .95 | the same cord, the same tag, face down | half in light, half in shade | settles in .3 s and stays between them | contact shadows, weight |

# The shade of a stone, 87.1 to 127.4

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

## Shot 22 | line 26 | 4.5 s | his own table, two sums
Set: `cairo` dressing=night, cam=sums (new)
Says: "less than two hundred of his own"
Reads: a big palm with a flat purse; above it £20,000 in a long strip, below it LESS THAN £200, very short
Hits: on "hundred" 118.3 the second sum, £200, arrives, and it is a stub beside a whole line; the purse on his palm lies as flat as an envelope
Job: how far apart the two are, without a word about it
Eye: the long sum, then the short one, then the purse
Size: close
Camera: fov 26, .8 m from the hand, 30 degrees down; still; the last .8 s sinks 3 cm with the hand
Sound: one clink; it does not echo
Light: one lamp, left
Air: smoke thread
Lens: ap 9, focus on the purse; ao=.8 aoR=.03
Still: the sums, because they have to be compared
Type: £20,000 (900 px wide) already there; LESS THAN £200 (260 px) under it at 117.9

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the flat purse, less than £200 | HERO, "everything" | the linen purse, .13 m, two coins in it, roughness .95 | threadbare where the coins used to sit | lamp from the left, no swell in it anywhere | he turns it upside down at 119.8: one thread falls out, .5 s | bump mapping, weight |
| his palm | "of his own" | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb; build, subsurface scattering: in `clay.js` | the scar, clean now | lamp from the left, warm at the edge | sinks 3 cm on "everything" 120.1 | subsurface scattering, contact shadows |
| the two sums, £20,000 and £200 | the lengths tell it | the film's own type, white, 92 px and the same size | nobody: they are ours and lie on the dark table | none, they stay flat and clear | the second one slides in from the left, .35 s | ease out, colour grading |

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

# A little private business, 127.6 to 167.2

## Shot 24 | lines 28-29 | 7.7 s | the Nile, a bank far from Giza
Set: `river`, cam=bank (new)
Says: "waiting for his boat"
Reads: a neat gentleman stands on an empty river bank looking at his watch, and behind him six men lean on a long pale stone coffin that does not move
Hits: on "coffin" 134.3 six men push together and the coffin does not give a finger's breadth: without his giant he is stuck here
Job: somebody is missing, and we see what he is missed for
Eye: Salt; at 133.8 the coffin
Size: wide
Camera: fov 34, .8 m high through the reeds, 12 m away; from 132.7 slides 5 m to the left off Salt and finds the coffin on 134.3
Sound: slow water, reeds; a watch case snaps at 129.1; six breaths and a groan at 134.0
Light: low sun behind us on the left, a long bank shadow; the river pale
Air: gnats over the water in the sun, forty of them
Lens: ap 4, focus on Salt then the coffin; ao=.7 aoR=.3
Still: the coffin, because that is the point of it
Type: UP THE NILE on the plate at 130.6

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the great coffin | HERO, "a great big coffin" | pale limestone #CFC6B2, 2.7 by 1.2 by 1.1 m, one long lid, roughness .9; pale and out in the open: **the red one at Giza must never look like it** | rope grooves, a chipped corner, sand in the carved line along the edge | sun rakes along its side | still, because it is too heavy for six; sand trickles from under it for .6 s when they push | weight, bump mapping, contact shadows |
| Salt | "he's supposed to be somewhere else": he is the one who waits | blue coat #2E3E58, high collar, hat #C8BFA8, 1.72 m, roughness .95 | his boots are too good for a bank | sun from the left, a thin clean shadow | watch out at 127.9, shut at 129.1; looks up the river, then the other way | silhouette, key light, follow-through |
| six men | "to shift" | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin; backs and forearms #7A4A30 | shoulders grey with stone dust | backs in the sun | bend at 133.3, push for .9 s, let go one after another | weight, silhouette, anticipation |
| the reeds | the Nile, and we are hiding with somebody | green-grey #7E8560, 2 m, blades 2 cm, roughness .8 | bent by a boat that has gone | sun through them, yellow edges | sway 12 cm, each at its own speed, 3 to 5 s | parallax, forward scattering, procedural instancing |

## Shot 25 | line 30 | 3.3 s | the landing place
Set: `river`, cam=landing (new)
Says: "Belzoni isn't on it"
Reads: a boat has come in; a gentleman looks at each man on it, and then looks up, into the empty air where a much taller man's face should be
Hits: on "isn't" 137.1 his eyes go up to 1.95 m, and the place where a giant would stand on the boat is empty: only sail and sky
Job: the size of the man, shown by his not being there (lesson 26)
Eye: Salt's hat turning, then the empty sky above the last man
Size: medium
Camera: fov 28, over his shoulder, 1.65 m high; tilts up 14 degrees with his look
Sound: a bump of wood on wood at 135.9; feet on a plank; then only water at 137.1
Light: low sun from the left; the furled sail bright
Air: river haze
Lens: ap 7, focus on the crew, then on nothing, .3 s of looking for it
Still: the crew after 137.1: nobody wants to be the one to say it

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the empty place on the boat | HERO, "Belzoni isn't on it" | sky #B9C4C9 and a pale sail #D8D2C4 above the last man, .5 m wide, roughness 1 | a coil of rope lies where he would stand | open, bright, nothing in it | the sail breathes 4 cm; a bird crosses at 137.6 | reveal, depth of field, ambient motion |
| the crew | he counts them | four men, 1.6 to 1.7 m, tunics #B9AE98, one basket, roughness .95 | tired, wet to the knee | sun from the left | each one looks down when the hat turns to him, .25 s apart | silhouette, follow-through |
| Salt's hat and collar | we look with him | felt #C8BFA8 and white linen, roughness .9 | a sweat line in the band | sun on the brim from the left | turns man by man, 135.9 to 136.9, then goes up | parallax, depth of field |

## Shot 26 | lines 31-32 | 7.3 s | Salt's hands, a letter
Set: `river`, cam=letter (new)
Says: "a little private business"
Reads: a man is handed a tiny folded letter; the words "a little private business" stand over it; he turns it round to look for more, and the back is empty
Hits: on "doesn't" 143.5 he turns the letter over, and there is nothing: his servant has gone and he is not to be told why
Job: a door shut politely in the boss's face
Eye: the letter; the words above it; the blank back
Size: close
Camera: fov 24, .8 m high, .6 m away, over the letter; still; pushes 2 cm on the blank side
Sound: paper unfolds one fold and is folded again; water
Light: low sun from the left through the paper: we see that the inside has only a few short lines, and we cannot read them
Air: one gnat
Lens: ap 11, focus on the letter; ao=.7 aoR=.02
Still: the water behind, soft, because there is no answer out there
Type: "a little private business" in the serif, over the letter, 141.6 to 143.2

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the folded letter | HERO, "There's a letter" | rag paper #E9DFC8, 90 by 60 mm folded, a blob of brown wax, roughness .85; nothing on it that looks like writing | sweaty from somebody's turban, one corner soft | sun through it from the left: it glows | opened one fold 139.2, shut 140.4, turned over 143.5 in .4 s, tapped once on his thumb 144.8 | forward scattering, bump mapping, reveal |
| Salt's fingers | he squares its edges, even now | one skin, .18 m, #DDB295, nails clean, roughness .45; blue cuff; build, subsurface scattering: in `clay.js` | ink on the second finger | sun from the left, red between the fingers | square the edges at 142.4; stop at 144.4 | subsurface scattering, follow-through |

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

## Shot 29 | line 35 | 7.5 s | the deputy's room, one lamp
Set: `cairo` dressing=deputy, cam=deputy (new; returns at 164 to the pixel)
Says: "Is any of that land ploughed"
Reads: a giant stands bent under a lamp before a bored, seated official and asks for something, PERMISSION TO DIG in grey between them; the official thinks of one green field with an ox
Hits: on "ploughed" 164.0 the beads stop, and in the dark between the two men a green field appears: the only thing that could cost him his pyramid is wheat
Job: a powerful man's one worry; and an empty place, a man wide, that nobody notices yet
Eye: Belzoni's bent neck; the beads; the green
Size: medium
Camera: fov 34, 1.2 m high, level, 4.2 m away; does not move: it has to fit again at 164
Sound: beads, click, click, one a second; stop at 164.0; a lark for half a second
Light: one hanging lamp, 1.8 m up, between them and a little back: it lights the deputy's hands and lap, the top of Belzoni's turban, and the empty floor in the middle
Air: a thread of incense from the left, straight up, bends when the beads stop
Lens: ap 3, focus on the deputy; ao=.9 aoR=.1
Still: Belzoni, because he has to wait
Type: PERMISSION TO DIG in grey #8E8A80 under the deputy at 160.0

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the deputy | HERO, "only got one worry" | wide triangle of robes, wool #4A3A5A over cotton #D9D2C2, turban .33 m, grey beard; a broad, tired, clever face #B57E5A, lids half down | never gets up; the bench has taken his shape | lamp from above right: lids and nose bright, eyes in shade until 163.6 | one bead a second with the thumb; at 162.3 the eyes come up; at 164.0 the thumb stops | key light, chiaroscuro, bump mapping, follow-through |
| Belzoni, bent under the lamp | he asks | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); the lamp is 9 cm above it | he has brushed his coat | lamp on the crown of the turban, face half dark | bends 4 cm lower on "permission"; breath | weight, silhouette, rim light |
| the green field | "ploughed": what the other sees | a window of light 1.1 m wide in the dark gap: wheat #6E9A3E, one brown ox, a furrow; the greenest thing in the film, roughness 1 | one furrow, freshly turned | its own noon sun | opens from a point in .5 s at 163.9, wheat waves, the ox flicks an ear at 164.5, gone on the cut | reveal, ambient motion, colour grading |
| the empty floor between them | a man's width, .9 m: he comes at 811 | rug of dull red and blue #4E3038, pile 1 cm, roughness 1 | worn in the very middle, where somebody stands every day | the lamp's bright ring lies on it | still, because the place must be seen and not understood; one moth goes through it at 161.5 | soft shadows, chiaroscuro |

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

# Sixpence, 167.4 to 227.9

## Shot 31 | line 37 | 5.3 s | the north side, a line of men
Set: `giza`, cam=line (new)
Says: "sixty men, or eighty"
Reads: early in the morning a long line of men swings hatchets at a hill of broken stone, and the line runs out of the picture at both ends
Hits: out of the empty rock of the last picture the men appear where it was bare, on "February" 168.5; on "sixty" and on "eighty" the number changes and the line is still longer than the frame
Job: the work begins; too many to count
Eye: the nearest hatchet, coming down on the third of the frame
Size: wide
Camera: fov 30, .9 m high, along the line, so that eight men are large and the rest shrink into dust; slides 1.5 m to the right
Sound: hatchets on stone, never two together; no voices
Light: sun just up, from the **left**, 12 degrees high: long shadows, blue; every blade flashes once in each swing
Air: dust from each blow, lit from behind, gold-white, drifts right
Lens: ap 5, focus on the third man; ao=.8 aoR=.2
Still: the pyramid above them, out of the top of the frame
Type: 10 FEBRUARY 1818 at 167.8 on the plate; 60 MEN at 169.2; OR 80 at 170.2

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the line of men | HERO, "sixty men, or eighty" | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin; eight sculpted, the rest one instanced shape 14 mm coarse, 1.6 to 1.75 m; skullcaps #D8CFBC | each patched in another place | low sun from the left, edge on every back | each his own beat between 1.5 and 2.1 s a blow; one stops to spit in his hands at 170.6 | procedural instancing, silhouette, rim light, ambient motion |
| the hatchets | the tool and the sound | iron #4A4642, blade .16 m, edge metalness .9 roughness .3; ash handle .45 m | edges dented already | a flash each, sun from the left | up slowly .8 s, down in .18 s, sticks .1 s | metalness, anticipation, weight |
| the heap | what they attack | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95 blocks and hard mortar | pale scars where they have hit | raking, from the left | chips fly 1 m, dust hangs 2 s | particles, volumetric light, contact shadows |

## Shot 32 | lines 38-39 | 6.4 s | the palm, at Giza
Set: `palm`, cam=palm: shot 2 again, the same lens, the same size, light from the same side
Says: "a piastre a day, which is sixpence"
Reads: a huge hand lays one small worn coin in a labourer's cracked palm, 1 PIASTRE, A DAY'S WORK; then a silver sixpence lies in the huge palm next to it, SIXPENCE, ONE RIDE
Hits: on "piastre" 173.8 the coin leaves the big hand and lands in a smaller, harder one; on "ride" 177.8 the sixpence is beside it, and the two coins are worth the same: a day of this for one ride on his shoulders
Job: then he was paid; now he pays, and it is the same money
Eye: the coin; then the other coin
Size: macro
Camera: fov 24, .62 m above, 55 degrees down: shot 2 to the pixel; at 176.6 slides 12 cm to the left so that both palms are in
Sound: a duller, lighter tick than in the fair, 173.8; hatchets behind; at 177.8 the silver tick of the fair
Light: morning sun from the upper left, as the canvas was
Air: stone dust
Lens: ap 10, focus on the coins; ao=.8 aoR=.02
Still: both palms from 177.8, so that the two can be compared
Type: 1 PIASTRE at 173.8 and A DAY'S WORK at 175.2; then SIXPENCE and ONE RIDE at 177.8

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the small worn piastre | HERO, "a piastre a day" | thin base-silver coin, 22 mm, .6 mm thick, #8E8474, metalness .9, roughness .5, a line of worn writing that cannot be read, no head | thin as a leaf, bent a little: a thousand hands | sun from the upper left, grey shine, no sparkle | put down at 173.8, rocks once, .2 s | metalness, bump mapping, contact shadows |
| the labourer's palm | a day's work | one skin, .185 m, #7A4A30, palm #A8765A, roughness .7; build, surface imperfections: calluses as shapes in `palm.js`, dirt in the paint | four yellow calluses, lines black with dust, a split first finger bound with thread | sun from the left deep in every line | sinks 2 mm; the thumb covers the coin at 176.0 and uncovers it on "fair" | bump mapping, surface imperfections |
| the silver sixpence in his palm | "that was one ride" | silver, 19 mm, metalness 1, roughness .20, mirroring a white card above left, a man's head worn smooth, no letters | as at the fair | the same light, and here it does sparkle | comes in with his hand at 176.9, still from 177.5 | metalness, clearcoat |
| his right hand | the scar says that it is the hand of shot 2 | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb, sunburnt, dust in the lines; build, subsurface scattering: in `clay.js` | fifteen years older than at the fair: veins, a broken nail | sun from the upper left | gives, .5 s; comes back open, .7 s | subsurface scattering, ease out |

## Shot 33 | line 40 | 4.2 s | the foot of the heap, at a child's height
Set: `giza`, cam=child (new)
Says: "The boys and girls"
Reads: small children carry baskets of earth on their heads past us, one after another, barefoot, not looking up; 3 PENCE A DAY
Hits: on "threepence" 181.9 the smallest one, a girl, comes by last, the basket wider than her shoulders, and the camera stays when she has gone
Job: say it, and do not comment
Eye: bare feet, then the basket, then the last small back
Size: medium
Camera: fov 28, .8 m high, 2.2 m away; still, all through, and .6 s longer than is comfortable
Sound: bare feet on grit, a basket creaking; no music, no hatchets near
Light: sun from the left, already higher; dust makes it milky
Air: earth trickles from the baskets
Lens: ap 7, focus on the path; ao=.8 aoR=.1
Still: we do, because looking away would be easier
Type: 3 PENCE A DAY on the plate at 181.9

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the last child | HERO, "threepence" | 1.12 m, a man's tunic cut short #A89C84, roughness .95; bare feet | the hem let down twice | sun from the left on one side of her, face in the basket's shade | trots with quick short steps, .32 s each; one hand up to the rim; gone at 182.8 | silhouette, weight, ambient motion |
| the baskets | "who carry the earth away" | plaited palm #9A7E4E, .42 m, earth #8A7552 heaped, roughness 1 | rims mended with rag | sun from the left, earth glows at the edge | a little sand falls at each step, .3 s in the air | particles, follow-through, bump mapping |
| four others | they are many | the same, 1.15 to 1.35 m, no two tunics alike | clean, mended | half shade, the sun behind the dust | pass at uneven gaps, .7 to 1.1 s | procedural instancing, parallax |

## Shot 34 | line 41 | 5.7 s | the north side, flat
Set: `giza`, cam=north (new)
Says: "right in the middle, the fallen stones are looser"
Reads: a whole pyramid seen straight on; we go down its middle line to one spot in the heap at its foot, where a boot makes the stones slide: THE MIDDLE
Hits: on "looser" 186.2 a boot comes down and the stones run away under it, only there: that must be it
Job: we have to believe in the middle as he does, because it is wrong
Eye: the point, then down to the boot
Size: vast
Camera: fov 38, starts 300 m away with the point at the top of the frame, and comes in and down the middle line in one eased move; ends 3 m from the boot, .5 m high, at 186.0
Sound: wind; then stones running, small, dry, .8 s
Light: sun from the left, morning
Air: haze above, dust below
Lens: ap 0 to 7; ao=.7 aoR=.5
Still: the pyramid's sides, equal on both sides of us, because the picture has to say "middle"
Type: THE MIDDLE on the plate at 184.7, on that spot

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the loose stones in the middle | HERO, "looser" | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95 chips .1 to .4 m, dry sand between, paler than the rest; build, physics: each stone slides and stops by friction, staggered .05 s | nobody has stood here before | sun from the left | forty of them slide 1.2 m in .8 s, the last one alone | physics, procedural instancing, particles |
| his boot | he tries it | brown leather #4A3424, .34 m, roughness .7 | cracked over the toes, white with dust | sun from the left | comes down at 186.0, slips 6 cm, holds | weight, contact shadows |
| the north face | the middle line runs down it | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95; smooth cap still on | the highest point of the heap is exactly under the top | sun from the left, courses ruled in shadow | still, because we are the ones who move | camera push, volumetric fog, procedural instancing |

## Shot 35 | line 42 | 5.7 s | a hatchet on the heap
Set: `giza`, cam=blade (new)
Says: "nearly every hatchet's been broken"
Reads: a hatchet strikes the hard rubble and its blade snaps; a man looks at the stump in his hand and drops it on a pile of thirty others
Hits: on "broken" 193.6 the blade snaps off and spins away; the pile of stumps beside the boot tells the week
Job: a week of it, in one blow
Eye: the blade, the flying piece, the pile
Size: macro, then close
Camera: fov 24, .4 m high, .7 m away; kicks 5 mm at the blow, then tilts 20 degrees down to the pile
Sound: hard, bright, wrong: iron that breaks, 193.6; then the stump falls among iron at 194.4
Light: high sun, left; hot spots on the broken edge
Air: a puff of white mortar dust
Lens: ap 10, focus on the blade; shutter=.5 from 193.5 to 193.9
Still: the rubble, because it has set like cement: not a grain comes off

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the breaking hatchet | HERO, "broken" | iron #4A4642, blade .16 m, break bright and grainy, metalness .9, roughness .5; ash handle; build, physics: a thrown piece with spin and one bounce | the edge already bent in two places | sun from the left | up at 192.9, down 193.45, snaps 193.6, the piece spins off to the right, 6 turns a second | metalness, physics, motion blur, hit stop |
| the pile of stumps | "nearly every hatchet" | thirty broken hatchets, .1 to .2 m blades, no two broken alike | a week of them, the oldest already rusty #6A3E28 | sun from the left, tangled shadows | the new one lands and two slide, .4 s | procedural instancing, contact shadows |
| the hard rubble | "set like cement" | stones in white mortar #CFC6B2, roughness 1 | only scratches on it, 4 mm deep | raking sun from the left | still, because it does not give | bump mapping |

## Shot 36 | line 43 | 3.4 s | the heap, everybody stops
Set: `giza`, cam=shout (new)
Says: "shouting that he's found the entrance"
Reads: one kneeling man throws both arms up over a crack in the stones, and along the whole line every hatchet stops in the air
Hits: on "entrance" 197.0 every hatchet on the line is stopped in the air: only the kneeling man moves
Job: hope, for everybody at once
Eye: the man on his knees; the raised hatchets lead to him
Size: wide
Camera: fov 34, 1.2 m high, quick push of 1.5 m from 195.6 to 196.4, then dead still
Sound: a shout, no word, 195.5; the hatchets die out in half a second; silence on "entrance"
Light: afternoon sun, high left
Air: dust hangs, nobody makes new dust
Lens: ap 3, focus on the kneeling man; ao=.8 aoR=.15
Still: twenty men in mid-swing, because one word stopped them

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the kneeling man | HERO, "somebody starts shouting" | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin, 1.68 m, his back to us, arms #7A4A30 | knees and forehead white with dust: he had his face against the stone | sun from the left, one arm bright | face to the crack at 194.8, arms up at 195.4, .3 s, beats the stone with a palm | silhouette, anticipation, hit stop |
| the stopped line | "the entrance": what a word can do | the men of shot 31, instanced, hatchets at every height, roughness .95 | sweat dark between the shoulders | edge light from the left | each one stops within .4 s; then heads turn, .1 s apart | procedural instancing, silhouette, hit stop |
| the crack | small and black | 9 cm wide between two blocks, no light in it, stones roughness .95 | grit has been scraped out of it | none reaches in | still, because it is only a crack, and we go into it next | contact shadows, chiaroscuro |

## Shot 37 | line 44 | 5.4 s | the crack between two stones
Set: `giza`, cam=arm (new)
Says: "the stick goes in for six feet"
Reads: a workman pushes his whole arm into a hole in the rock, up to the shoulder; then a stick as long as he is, until only his fist is outside
Hits: on "six" 202.4 the stick is gone, all of it, and his knuckles stop at the stone: there is a long dark in there
Job: how deep, told by things that disappear
Eye: the hole; what goes into it
Size: close
Camera: fov 26, .7 m high, 1 m away, from the side, so that the length goes across the picture; two quick cuts at 199.6 and 201.2
Sound: cloth on stone; the stick scrapes and scrapes and does not knock against anything
Light: sun from the left, hard; the hole black
Air: cool dust comes out of the hole and drifts up: there is air in there
Lens: ap 7, focus on the edge of the hole; ao=.9 aoR=.05
Still: the stones; behind, soft and small, a very tall man is running towards us over the blocks

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the workman's stick | HERO, "the stick goes in for six feet" | peeled palm rib #A8905E, 1.83 m, 25 mm, roughness .8 | a hand-dark patch in the middle | sun from the left along it until the dark takes it | goes in at .9 m a second from 201.2, slows, stops at 202.6 with the fist on the stone | silhouette, weight, contact shadows |
| his arm | "his arm into it": the workman's, not Belzoni's {Q4} | one skin, #7A4A30, .72 m, sleeve pushed up, roughness .6; build, subsurface scattering: in `clay.js` | scars on the forearm, a thread round the wrist | sun from the left | in to the shoulder by 199.7, cheek against the rock, feels about, .4 s | subsurface scattering, bump mapping, contact shadows |
| Belzoni, far and running | he is not there yet | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried), 40 px high | he has dropped a hatchet | sun from the left | jumps from block to block, 2.2 m a second, larger in each cut | depth of field, silhouette, parallax |

## Shot 38 | lines 45-47 | 12.4 s | the hole, by evening
Set: `giza` then `tunnel`, cam=hole (new; returns at 49, 57, 61, 112)
Says: "Somebody's broken in"
Reads: a stone is rolled away from a black hole; a man lifts a lamp to it, and it is not a doorway at all but a ragged hole hacked in by force, with tool marks running inward
Hits: on "broken" 209.2 the lamp shows the edge, all of it smashed from outside; his hand, which came to feel a door, takes itself away
Job: hope up to 207.3, and then the stomach drops
Eye: the black; then the ragged edge as the lamp goes round it
Size: medium, then in
Camera: fov 34, 1.0 m high, 2.6 m away; at 211.6 it goes in after the lamp, 1.8 m in 3.5 s, and stops where the lamp stops
Sound: the stone rolls, long, 203.7 to 204.9; quiet; his thumb finds an edge, a small scrape, at 208.8; inside, our own breath
Light: evening sun, orange-pink, from the **right**, low; it does not go into the hole; then his lamp, held inside
Air: dust from the rolled stone, 1.5 s; inside, none moves
Lens: ap 6, focus on the edge; ao=.9 aoR=.08
Still: his face stays out of the lamp, because no one has written this hole down yet
New: 204.7 it is open; 207.8 the lamp comes; 209.2 the marks; 211.6 in; 215.1 the lamp shows only more broken stone

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the hacked edge of the hole | HERO, "Somebody's broken in" | broken limestone #8F846F, hole .9 m wide and nowhere round, pick marks 8 to 20 cm, 3 cm deep, all pointing inward; roughness 1; build, displacement: a ring of points moved by noise, marks cut with cones in `clay.js` | the only tool marks in the film that go the wrong way | lamp from inside the edge: every mark has a black side | lamp light goes round it once, 207.9 to 209.6 | displacement, light change, bump mapping |
| his hand with the lamp | he reads the wall with his palm | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb; clay oil lamp, .11 m long, brown #6A4630, roughness .7, one flame 20 mm tall; build, subsurface scattering: in `clay.js` | a burn on the thumb | the flame, warm, close | palm on the edge 206.0, thumb into a mark at 208.8, hand drawn back at 210.0, .5 s | practical light, subsurface scattering, weight |
| the loose stone | it hid this | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95, .7 m, one side black with age; build, physics: rolls on its corners | packed with old rubble | evening sun from the right | rolls 1.2 m, rocks, still at 204.9 | physics, weight, contact shadows |
| the dark inside | "trying to get to the middle" | more broken stone, 1 m wide, roof held by blocks, roughness 1 | rubble pushed to the sides by somebody's back | the lamp reaches 3 m | a thread of grit falls at 213.4 | volumetric light, chiaroscuro |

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

## Shot 40 | lines 49-50 | 7.6 s | the hole, and who sits behind it
Set: `giza` cam=hole 220.3 to 221.9; `books` cam=foot to 226.0; `giza` cam=companions (new)
Says: "without companions"
Reads: a dirty hole; the fine page again with the words "without companions"; then the hole by evening, and behind it a whole hillside of tired men sitting with hatchets across their knees
Hits: on "companions" 226.0 we draw back from the one lit hole and find them all sitting there
Job: the first time that a page leaves men out, and it is our hero whom it helps
Eye: the hole; the two lit words; the men, more and more of them
Size: vast
Camera: hole as in shot 38, 1.6 s; page 4.1 s; then fov 30, 1.4 m high, backs off 14 m and rises 2 m from 226.0 to 227.9 and is still moving at the cut
Sound: grit falls out of the hole at 221.0; page silence; then forty men breathing out, a cough, a water skin
Light: evening from the right, red-gold on every shoulder; the lamp burns in the hole
Air: the day's dust lies in layers
Lens: ap 2, focus on the nearest men; ao=.7 aoR=.2
Still: the men, because they are finished for today
Type: "without powerful protection, without companions, without subscriptions" in the serif, small, 224.0; the two middle words lit at 225.7

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the men sitting on the heap | HERO, "companions" | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin; ten sculpted, seventy instanced, no eyes in the light; hatchet handles across the knees | dust to the eyebrows, a bandaged foot, two who lean back to back | low sun from the right, each has a bright side | one drinks and hands the skin on, 226.6; one rubs his neck; chests rise, each in his own time | procedural instancing, rim light, ambient motion, reveal |
| the hole | "He's opened a hole" | broken limestone #8F846F, .9 m, roughness 1 | a rag on a stick marks it | lamp inside, weak and warm | grit runs out of it for .7 s at 221.0 | practical light, contact shadows |
| the two lit words | "sans compagnons" | type 4 mm on paper #EFE8D8, roughness .8 | the same page, one line higher | our soft light on two words only | brighten in .15 s at 225.7 | light change |

# The hole, 228.1 to 263.7

## Shot 41 | line 51 | 6.4 s | the break-in, inside
Set: `tunnel`, cam=in (new)
Says: "only hanging on by their corners"
Reads: three men with one lamp creep bent double through a hacked tunnel under a roof of huge loose blocks, one of them held up by nothing but a corner
Hits: on "hanging" 232.2 a thread of grit starts to run from one block, and it does not stop
Job: put the danger over their heads and leave it there
Eye: the lamp; then the thread of grit; then the corner it comes from
Size: medium
Camera: fov 38, .6 m high, backs away in front of them 1.2 m; from 231.5 tilts up 25 degrees to the block and stops
Sound: breath, knees on rubble; from 232.2 grit, very fine, like sand in a glass
Light: one lamp, held low in front: every block above has a black shadow that moves with it
Air: dust they stir, warm in the lamp
Lens: ap 5, focus on the block; ao=1 aoR=.12
Still: the block, because that is the threat

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the hanging block | HERO, "hanging on by their corners" | limestone #8F846F, 1.83 by 1.2 by .6 m, roughness 1; one corner of .15 m rests on its neighbour; build, physics: grit as a stream of points falling 1.1 m | a fresh pale crack runs into that corner | lamp from below: its underside bright, a black gap all round it | grit runs from the corner, 2 mm thick, from 232.2; at 233.3 the block sinks 4 mm | physics, particles, contact shadows, weight |
| the men | they go in under it | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin; two workmen and behind them the bent cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried) | backs rubbed grey by the roof | lamp in the first man's hand, edges only | creep .3 m a second; the first ducks under the block without looking up | silhouette, rim light, weight |
| the lamp | the only light in there | clay oil lamp, .11 m long, brown #6A4630, roughness .7, one flame 20 mm tall | black at the spout | it is the light | sways 3 cm at every knee-step, all shadows with it | practical light, volumetric light |

## Shot 42 | line 52 | 2.7 s | the same block, from where the digger sits
Set: `tunnel`, cam=fall (new)
Says: "one of them comes down"
Reads: a man sits digging under the great block; the block drops, and dust swallows the lamp
Hits: on "down" 235.6 the block falls where the man was sitting, and the light goes
Job: the only danger to a life in this pyramid
Eye: the man's back; the block; nothing
Size: wide, as wide as a tunnel allows
Camera: fov 44, .5 m high, 3.4 m away; still; at 236.05 one jolt of 8 mm that dies in .3 s
Sound: the grit stops at 235.2, which is worse; then one low short blow at 236.05; the ears close
Light: the lamp stands on the floor beside him; dust goes over it: gold, brown, black in .5 s
Air: dust bursts out sideways from under the block, 4 m a second, then hangs
Lens: ap 3; shutter=.5 from 235.6 to 236.1; ao=1 aoR=.12
Still: the walls, because we have to see that only one stone fell

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the falling block | HERO, "comes down" | the block of shot 41, 1.83 m, roughness 1; build, physics: y = 4.9 t t, stopped dead by two stones | the cracked corner is left behind on its neighbour | lit from below until it covers the lamp | lets go at 235.6, falls .9 m in .43 s, straight, no turning, lands and does not bounce | physics, weight, motion blur, hit stop |
| the digging man | he sits right underneath | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin, 1.66 m, back to us, a short pick | sweat between the shoulders | lamp at his left knee | one more stroke at 235.1; his head begins to come up at 235.5 | silhouette, anticipation |
| the dust | it hides the answer | limestone dust #B7A888, 26 soft puffs | ground fine by the blow | lit by the lamp for .3 s, then dark | fills the frame by 236.6, still turning at the cut | volumetric smoke, self-shadowing, light change |

## Shot 43 | line 53 | 7.2 s | dust, and the stone in it
Set: `tunnel`, cam=dust (new)
Says: "there was a man sitting right underneath it"
Reads: dust thins round a fallen stone as long as a bed; a pick and one sandal lie at its edge where a man was sitting, and nobody is to be seen
Hits: on "digging" 240.6 the lamp comes back through the dust and shows the pick under the edge of the stone, with no hand on it. We do not know
Job: three seconds of a held breath that hold two answers
Eye: the pick, in the middle, low
Size: medium
Camera: fov 34, .45 m high, 2 m away; creeps in 20 cm from 241.4 to 244.4
Sound: under the voice only dust settling; in the hold, one small stone rolls and stops at 243.2; then, 244.1, somebody breathes in
Light: the fallen lamp, lying on its side, burning low; another lamp comes from behind us at 242.8
Air: dust thins from .9 to .3 over six seconds, sinking .1 m a second
Lens: ap 4, focus on the pick; ao=1 aoR=.1
Still: the stone, because it is lying there

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the pick and the empty place | HERO, "there was a man" | iron #4A4642 roughness .5, handle .5 m of ash; a palm sandal .27 m | the handle is still damp from the hand | the lying lamp from the left, a long shadow towards us | the handle rocks once and lies still, 238.4 | contact shadows, bump mapping, hit stop |
| the fallen stone | "six feet long": a bed | 1.83 by 1.2 m, #8F846F, roughness 1, fresh white bruises on its edges | the crack now runs right through its corner | dim, brown, comes out of the dust from left to right | dust runs off its top edge in two threads for 3 s | weight, bump mapping, particles |
| the dust | it keeps the secret | 26 puffs #B7A888, thinning | drifting towards the entrance, because air moves there | the second lamp from behind us makes a beam in it | sinks .1 m a second, drifts .05 left | volumetric smoke, volumetric light, self-shadowing |

## Shot 44 | lines 54-55 | 7.8 s | under the stone
Set: `tunnel`, cam=lid (new)
Says: "It's landed on two other stones"
Reads: the great stone lies like a lid across two others, and in the box under it a man sits bent, unhurt; hands pull him out, and somebody looks at his back: one bruise
Hits: on "other" 245.5 the light goes in under the stone and there is a back in there, breathing; on "bruise" 250.6 a hand comes away from his shirt with no blood on it
Job: he lives, and by what: a hand's breadth
Eye: the dark slot under the stone; the back in it; the clean hand
Size: close, then medium at 249.5
Camera: fov 28, .4 m high, moves 60 cm to the right so that the slot opens to our eye at 245.5; cut at 249.5 to fov 30, 1 m high
Sound: his breath, quick, inside a small space; then six hands on cloth, gravel; a laugh that is mostly air at 251.4
Light: the second lamp, held low by one of them, from the right, into the slot
Air: the last of the dust
Lens: ap 7, focus on his back; ao=1 aoR=.06
Still: the stone, because it could come down the rest of the way

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the man under the stone | HERO, he is alive: back, neck, no face | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin, grey all over; the roof of his box is 4 cm above his skullcap | dust in his ears, one bare foot | lamp from the right along his spine | breath, 1.1 s each; feels the stone over his head with a flat hand at 248.2; is drawn out backwards 249.6 to 250.4 | ambient motion, weight, bump mapping |
| two stones and the lid | "one on each side of him" | #8F846F, .8 m high, roughness 1, the long block across them | edges crushed white where it landed | lamp from the right, the slot black behind him | still, because if they gave way he would be dead | contact shadows, weight |
| the clean hand | "a bruise on his back": and nothing worse | a workman's hand, one skin #7A4A30, .185 m, roughness .6; build, subsurface scattering: in `clay.js` | dusty, dry: no blood on it | lamp full on the palm | laid on his back at 250.3, taken away and looked at, 250.9, .5 s | subsurface scattering, reveal |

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

## Shot 46 | line 57 | 3.9 s | the fall of stone, from inside
Set: `tunnel`, cam=end (new)
Says: "You can't tell, from here"
Reads: a lamp is drawn back from a wall of fallen stones at the end of a tunnel, and it goes dark
Hits: on "here" 262.6 the lamp's light slides off the fallen stones, and what is behind them stays there
Job: a question left lying in the dark, for eight minutes
Eye: a black gap between two fallen stones, too small for a hand
Size: medium
Camera: fov 34, .7 m high, backs away with the lamp 1.4 m from 260.5
Sound: steps going backwards; a pebble
Light: his lamp, warm, drawn back to the right
Air: dust quite still
Lens: ap 5, focus on the gap; ao=1 aoR=.1
Still: the fall, because it has lain like this for centuries

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the fallen stones | HERO, "Did they ever get in" | #8F846F, .3 to 1.2 m, roughness 1, wedged | old: dust thick on top, edges no longer white | lamp from the right, going | shadows close over it from left to right, 260.5 to 262.8 | light change, contact shadows, chiaroscuro |
| the lamp and his sleeve | he leaves it | clay oil lamp, .11 m long, brown #6A4630, roughness .7, one flame 20 mm tall; blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow | oil nearly out | it is the light | away 1.4 m in 2.2 s, flame leans back | practical light, follow-through |

# Hello, 263.9 to 283.7

## Shot 47 | line 58 | 5.7 s | Giza, hard daylight
Set: `giza`, cam=hello (new)
Says: "somebody fires a pistol"
Reads: a man is quietly packing up at the foot of his pyramid; on the very top of the other, bigger pyramid behind him there is a tiny white puff of smoke
Hits: on "somebody" 267.7 the puff; on "pistol" 268.7 the crack arrives, and he freezes with his back to it: he has been seen
Job: his secret is over, politely
Eye: him; then the white puff, upper left
Size: vast
Camera: fov 36, 1.4 m high; still; he is 15 percent of the frame high, low right; the top of the Great Pyramid stands in the upper left third over his left shoulder
Sound: he hums without a tune; the puff is silent; one second later a small dry crack with a long soft tail
Light: afternoon sun, high from the right
Air: clear; the smoke drifts right
Lens: ap 0, because both must be sharp; ao=.6 aoR=.5
Still: everything on "somebody", so that a puff of 14 pixels is the only thing that happens

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the puff of smoke | HERO, "fires a pistol" | white powder smoke #EDEAE2, 14 px, grows to 60 | thrown out by a pistol that nobody can see | full sun from the right, a pale blue shaded side | out in .15 s at 267.7, opens and drifts for 3 s | volumetric smoke, self-shadowing, ease out |
| Belzoni packing | "ready to give it up, quietly" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); he rolls up a rope | he has a bruise of dust on his forehead | sun from the right | winds rope, one turn a second; stops dead at 268.7; eyes left, head stays | silhouette, hit stop, ambient motion |
| the Great Pyramid | "next door" | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95, flat broken top | a platform where the point was | sun from the right, left side in shade | still, because it only holds the stage | long lens, volumetric fog |

## Shot 48 | line 59 | 6.8 s | the top of the Great Pyramid, a long way off
Set: `giza`, cam=top (new)
Says: "that's how you say hello from up there"
Reads: a few tiny people in hats on top of a pyramid jump and wave handkerchiefs; far below, one after another, workmen straighten up and look
Hits: on "hello" 274.4 the people on top all wave at once, and every head on the heap is turned the wrong way for a man with a secret
Job: how friendly it is, and how bad
Eye: the waving white dots; then the row of turned heads
Size: vast
Camera: fov 9, from the foot of his heap, the air shakes a little; hard cut at 272.6 to the row of heads, fov 26, 1.5 m high, medium
Sound: far voices, thin, like birds; a second crack, late
Light: sun from the right
Air: the long lens presses pale air between us and them
Lens: ap 0, then ap 6 on the heads
Still: the stone edge under them

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the people on the top | HERO, "people on top of the Great Pyramid" | four figures 1.7 m, 34 px high, hats, coats #2C2A2E and #7A5A3E, white handkerchiefs .4 m, roughness .95 | hot, out of breath, very pleased | sun from the right | one jumps at 270.2; handkerchiefs from 273.7, three swings a second | long lens, silhouette, ambient motion |
| the workmen's heads | "They've spotted his men" | nine skullcaps and necks from behind, 1.65 m, roughness .95 | dust and sweat | sun from the right on one ear each | come up one after another, .15 s apart, from 272.7; one lifts his hatchet and waves back | procedural instancing, follow-through |
| warm air | the distance | haze #C9CCC4 between us and them, density .0014 | heated by the stone all day | sun through it from the right | drifts .5 m a second to the right | volumetric fog, parallax |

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

## Shot 50 | line 61 | 4.9 s | the hole, from inside, looking out
Set: `giza`, cam=hole reversed (new: cam=holeout)
Says: "Down they come"
Reads: from inside a dark hole we see one fine hat after another bend down and look in at us; then nobody, only a dozen hats going off towards a city
Hits: on "Cairo" 281.4 all the hats are walking away to tell it: his hole is the talk of the town
Job: a secret dies of friendliness
Eye: the bright mouth of the hole, middle
Size: medium
Camera: fov 40, inside the hole .5 m from its edge, .5 m high; still; hard cut at 281.0 to fov 24, the same height, outside, the backs of the hats small
Sound: polite noises without words, one per hat; then many boots, further and further away
Light: daylight outside, #EDE8DA, much too bright for us; inside, only its edge on the broken stone
Air: a dust beam where they block and open the light
Lens: ap 5, focus on the hats; ao=.9 aoR=.08
Still: the hole, and we in it, embarrassed

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the visitors' hats | HERO, "every European in Cairo" | a top hat, a straw one with a green veil, a naval cap, a red cap, a bonnet; felt, straw, silk, .25 to .35 m, roughness .5 to 1 | each badly suited to the desert in its own way | black against the sky, edges lit from behind | bend in and out, .5 s each, from 279.0, one pushes the next aside | silhouette, ease out, procedural instancing |
| the ragged edge | "what he's up to" | broken limestone #8F846F, roughness 1 | now polished in one place by leaning hands | daylight from outside on the edge only | still, because it is what they came to see | contact shadows, chiaroscuro |
| a dozen backs, going | "in Cairo knows" | coats, umbrellas, one donkey, 60 px high, roughness .95 | in high spirits | sun from the right, long shadows to the left | 1.3 m a second, arms telling it already; far minarets, thin, in haze | long lens, volumetric fog, ambient motion |

# Next door, 283.9 to 349.5

## Shot 51 | line 62 | 6.3 s | the heap, everybody gone
Set: `giza`, cam=wrong (new)
Says: "he knows it"
Reads: a big man stands alone with his back to a heap of stones; behind him one stone rolls off it by itself, and he does not turn round
Hits: on "marked" 288.6 a stone lets go and rolls down behind him: the heap has told him all it had to tell, and it was nothing
Job: quiet. He was wrong, and it is his to know
Eye: his face, dark against a bright sky; the stone behind
Size: medium
Camera: fov 26, 1.7 m high, 3 m away; pushes 20 cm in 6 s, lands on "break-in"
Sound: the hatchets stop half a second before the picture; wind; the stone, 288.6 to 289.4
Light: sky behind him, sun gone behind thin cloud: soft, grey, no shadow
Air: dust has settled
Lens: ap 9, focus on him; ao=.8 aoR=.1
Still: he does, because there is nobody left to act for

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Belzoni alone | HERO, "Belzoni's been wrong" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); the head of shot 14 | the shoulders have come down 2 cm since the shot before | grey sky from above and behind, a thin edge | looks at his own palm at 285.1, closes it at 285.9 | weight, rim light, ambient motion |
| the rolling stone | "Those loose stones" | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95, .25 m, roughness 1; build, physics: a path with three bounces that lose 70 percent | the men had loosened it | the same grey light from above | rocks at 288.2, goes at 288.6, 5 m in 1.6 s, three bounces, lies still | physics, depth of field |
| the hole | the wrong place | #8F846F, .9 m, roughness 1, black, soft behind him | trampled by visitors | no light in it | still, because it is finished; a scrap of paper turns in front of it at .4 m a second | depth of field, silhouette |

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

# Nothing beyond this, 349.7 to 433.7

**The two books, for this chapter and everything after 686.** Belzoni's is a big book, Athanasi's a small one. Whenever a book speaks we see which.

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

# Two or three paces, 433.9 to 501.4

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

## Shot 77 | line 95 and the hold | 5.8 s | the great room, dark
Set: `room` cam=enter (new)
Says: "takes two or three steps, and stands still"
Reads: from behind, a man with candles comes out of a passage into a black space, takes three steps, and stops; slowly we begin to see how big it is
Hits: on "still" 449.8 he stops, and his candlelight goes on without him, and takes a second and a half to find a wall
Job: we feel the size before we see it
Eye: the flames; then the far wall that comes out of the dark
Size: medium, then wide without a cut
Camera: fov 34, 1.5 m high, 1.6 m behind him; stops when he stops; from 451.1 drifts back 1 m
Sound: three steps on grit, each with a longer answer from the room; then no step, and the room is still answering
Light: four candles in front of him: he is black with a bright edge; the room gets light only as our eyes open: ex 1.0 to 1.6 from 451.1 to 452.6
Air: old dust, quite still until his steps
Lens: ap 3, focus on him; ao=.8 aoR=.15
Still: he, from 449.9
New: none needed under nine seconds

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Belzoni's back | HERO, "stands still" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow, the seam torn; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); three workmen behind us, only shoulders | salt on one sleeve | edge from his own candles in front | steps at 448.3, 448.9, 449.2; stands at 449.8; only the breath | silhouette, rim light, weight |
| the room coming out of the dark | "he's in a room" | pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud; 14.1 by 5 m, 7.2 m to the ridge {N56}, a pointed roof of leaning stones, unpainted {N115} | floor stones pulled up along one side {N82} | candles, falling off; far wall at 5 percent | the light on it swells and shrinks 3 times a second; it is found from left to right, 451.1 to 452.6 | light change, reveal, soft shadows |
| his shadow | how high | black on the slope of the roof, 6 m tall | nobody has thrown one here for ages | candles from below | sways 20 cm when he stops, .8 s | soft shadows, silhouette |

## Shot 78 | lines 96-97 | 6.9 s | two rooms, one frame
Set: `room` cam=west, box=next 454.6 to 456.6 as a flash, then our room
Says: "there's nothing there"
Reads: a stone room with a dark stone box standing at the far end; then the same view in his room, by candlelight, and at the far end there is only floor
Hits: on "nothing" 457.5 his candlelight reaches the end wall, and the place where the box should stand is empty
Job: same picture, one thing gone
Eye: the far end, both times the same spot, a little left of the middle
Size: wide
Camera: fov 38, 1.6 m high, looking west down the room, 11 m from the end wall; still, both rooms to the pixel
Sound: his breath; at 457.5 one of the men says a word that we cannot hear
Light: flash: a cold blue-grey light, as memory; ours: candles, warm, creeping along the floor
Air: dust in his light
Lens: ap 1; ao=.8 aoR=.2
Still: the end of the room, because there is nothing there
Type: none; the caption stays

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the empty end of the room | HERO, "nothing there" | pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud; floor slabs of granite and limestone, joints 1 cm, roughness .8 | swept by nobody | candles from our side, the light edge crawls along the floor | light runs 9 m from 456.8 to 457.5, reaches the wall, stays | light change, reveal, soft shadows |
| the box next door | "where the king's coffin ought to be" | dark stone #3C3634, 2.3 by 1 by 1 m, no lid, one corner broken, standing **on** the floor, roughness .4 | chipped by visitors | cold, from above left | still, because it is a memory; dust in the light drifts .05 m a second | silhouette, colour grading |
| his arm with the candles | he looks | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall times four | wax to the wrist | his own flames | up .4 m at 456.7, in .6 s | practical light, weight |

## Shot 79 | line 98 | 6.5 s | the coffin in the floor
Set: `room` cam=floor (new)
Says: "It's in the floor"
Reads: he walks to the far end, sinks down with his candles, and a red stone edge shines out of the ground: a coffin let into the floor, level with it
Hits: on "floor" 463.4 a red edge lights up out of grey stone, and he had nearly stepped on it
Job: found, where nobody looks
Eye: his boots; then the red line in front of them
Size: medium, low
Camera: fov 40, .18 m high, on the floor at the coffin's far corner, looking back at him; still; he comes to us
Sound: seven steps; the last one stops half-way; wax drips on granite
Light: his candles, coming down: the light slides over the floor towards us and catches the edge
Air: dust along the floor
Lens: ap 7, focus on the red edge; ao=.9 aoR=.06
Still: the coffin

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the red edge | HERO, "It's in the floor" | red granite #8E4A3A with black and pink grains 4 to 8 mm, polished, roughness .18; 2.44 by 1.07 m inside a frame of granite blocks {N113}, top exactly level with the floor {N55} | dust of ages lies on it, except where his palm goes | candles from in front, a red line of light that runs round three sides | the light runs along it from 463.2 to 464.6 | Fresnel, clearcoat, reveal, light change |
| his boots and the candles coming down | he nearly walks into it | brown boots .34 m; beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall | salt and dust | his own flames from above | one boot hangs over the edge at 462.0, .5 s, and is put down behind it; he kneels 462.6 to 463.4 | anticipation, weight, practical light |
| his palm | he touches before he looks | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb; build, subsurface scattering: in `clay.js` | the scar | candle from the side | lies down on the red stone at 464.8 and wipes it: a dark clean track | contact shadows, subsurface scattering |

## Shot 80 | lines 99-100 | 11.4 s | the same room, another man
Set: `room` cam=west, light=lamp; then `drawing` cam=door 473.1 (new)
Says: "The coffin's too wide"
Reads: a man with a thin measuring rod and a cold white lamp measures the red coffin; then its outline lifts out of the floor, floats to the doorway of the room and does not go in: LESS THAN 1 INCH
Hits: on "wide" 473.9 the outline of the coffin touches the stone of the doorway with a click and stops, too wide by the thickness of a thumb
Job: a puzzle that you can check with your own thumb
Eye: the rod; the outline; the overlap
Size: wide, then close
Camera: fov 38, shot 78's place to 472.4; goes with the outline 3 m to the doorway; from 474.8 fov 18, .3 m from the overlap
Sound: a brass rod set down twice; a drawn line hums; a click at 473.9
Light: a white lamp #E8EEF2, steady: another century
Air: clean
Lens: ap 1, then 8; ao=.7 aoR=.1
Still: Petrie, a back and a rod, because only the outline has to move
New: 466.8 FLINDERS PETRIE; 470.4 the rod; 471.0 the outline rises; 472.0 it goes; 473.9 it stops; 475.7 LESS THAN 1 INCH
Type: FLINDERS PETRIE, 1880 TO 1882 on the plate at 466.9; LESS THAN 1 INCH at 475.7; the account caption is off

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the outline of the coffin | HERO, "too wide" | ours: white lines 3 px, 42.0 inches wide, never tipped {P1} | nobody, it is a drawing | none, flat and clear, it lies over the real stone | up out of the floor .9 s, 3 m in 1.4 s, stops at 473.9, trembles 2 px | reveal, weight, hit stop |
| the doorway | "and then the passage" | pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud, sides of granite, 41.3 inches between them {P1}; build, bevelled edges: 3 mm | rubbed by those who came through bent | lamp from the right | still, because it has been this wide since it was built | contact shadows, bevelled edges |
| the measuring rod and the man | "somebody comes in here with a measuring rod" | brass-tipped lath 1.5 m, #B9A070, roughness .4; a man in shirt and braces from behind | the lath's marks rubbed by his thumb | white lamp from the right | laid along the coffin at 470.4, .5 s, a note, then across the doorway | metalness, silhouette |
| the overlap | "by an inch, if that" | the gap between white line and stone, 18 mm, seen as large as a hand; granite roughness .3 | a thumb is held beside it | lamp from the right | the thumb comes in at 475.4, .4 s | contact shadows, camera push |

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

## Shot 83 | lines 104-105 | 7.3 s | the red lid, by candle
Set: `room` cam=lid (new)
Says: "worked it up and down"
Reads: back in the candlelight the great red lid lies pushed half aside over the open coffin, and one of its polished edges is worn and splintered where somebody has forced it
Hits: on "off" 495.0 the lid lies crooked, half off, whole: what was locked for ever has been open for a long time
Job: somebody was here, and he worked hard
Eye: the slanting red lid; the splintered edge; his hand leaving it
Size: full, then macro at 496.8
Camera: fov 34, 1.1 m high, 2.6 m away; cut to fov 22, .35 m from the edge, slides 40 cm along it with his thumb
Sound: the room again; his thumb finds splinters; at 500.4 a small dry break
Light: his candles, from the left, on the polish; the inside of the coffin black
Air: dust
Lens: ap 5, then 12; ao=.9 aoR=.06
Still: the lid, because nobody alive could move it alone
Type: the account caption is back on

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the red lid | HERO, "half off" | red granite #8E4A3A, 2.5 by 1.1 by .2 m, whole, polished, roughness .18, two empty pin holes | pushed .5 m to one side, resting on the coffin's edge | candles from the left, a flame doubled in it | still, because it weighs more than all of them; the flame in it trembles 3 times a second | Fresnel, clearcoat, contact shadows |
| the worn edge | "up and down, and up and down" | the same granite bruised white, chips 5 to 40 mm, roughness .9; build, displacement: notches cut with cones; build, surface imperfections: white bruise by a mask | a lever has worked here, hundreds of times | candle from close left, raking | his thumb goes along it, 497.9 to 500.2, stops in the deepest notch | bump mapping, displacement, surface imperfections |
| his hand | he reads it | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb, wax on the knuckles; build, subsurface scattering: in `clay.js` | the scar | candle from the left | leaves the edge at 500.6 and goes towards the wall | subsurface scattering, follow-through |

# The wall, 501.6 to 557.2

## Shot 84 | line 106 | 6.3 s | along the plaster
Set: `room` cam=plaster (new)
Says: "he wants some writing"
Reads: a big hand slides along a bare old wall by candlelight, reading it like a blind man, and finds nothing
Hits: on "writing" 504.7 the fingertips stop at a line, and it is only a crack in the plaster
Job: he looks for words, and we begin to look too
Eye: the fingertips, going from right to left
Size: close
Camera: fov 28, 1.5 m high, .8 m off the wall; goes along with the hand, .3 m a second
Sound: dry skin on plaster; crumbs fall; it stops at 504.7 and goes on
Light: candles in his other hand, just behind the fingers: every crumb has a shadow
Air: crumbs, falling
Lens: ap 9, focus on the fingertips; ao=.7 aoR=.02
Still: the wall

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| his fingertips | HERO, "he wants some writing" | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb; build, subsurface scattering: in `clay.js` | grey with plaster | candles from the right, close behind | 1.6 m along the wall, 501.8 to 507.2, stop .5 s at 504.7 | subsurface scattering, contact shadows, anticipation |
| the plaster | what he has to read | pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud | hairline cracks, a wasp's nest of mud, no picture, no sign | raking candle from the right | crumbs of 2 mm fall where he touches, .7 s to the floor | bump mapping, soft shadows, particles |

## Shot 85 | line 107 | 5.6 s | into the coffin
Set: `room` cam=above (new; returns at 126, 133)
Says: "There's rubbish in it"
Reads: from above, a red stone coffin half open; nothing is carved on it; inside lies earth and rubble, and the big man's light passes over that and goes away
Hits: on "stop" 511.8 the light leaves the rubbish before we have seen what is in it
Job: he misses it, and we nearly see that he does
Eye: the bare red edge; the earth inside; the dark that comes over it
Size: medium
Camera: fov 34, 2.1 m high, straight down; still
Sound: his step; a crumb of earth rolls; the step goes on
Light: his candles, from the upper left, crossing: in at 507.9, over the inside at 510.5, gone at 512.4
Air: dust above the coffin
Lens: ap 4, focus on the rim; ao=.9 aoR=.08
Still: what lies in there, because it has time

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the rubbish in the coffin | HERO, "There's rubbish in it" | brown earth #6A5640, stones 2 to 9 cm, roughness 1; among them one pale curved thing, 7 cm, half covered: **a bone, and we do not say so** | thrown in by those who came before | candles from the upper left for 1.4 s, then none | light passes over it 510.4 to 511.8; one crumb rolls 5 cm | light change, contact shadows, bump mapping |
| the bare rim | "not a single sign on the coffin" | red granite #8E4A3A polished, roughness .18 | not one scratch of writing | a red line of light round it | his palm wipes 30 cm of it, 508.6 to 509.6: nothing under the dust | Fresnel, reveal, contact shadows |

## Shot 86 | line 108 | 5.2 s | the charcoal marks
Set: `room` cam=marks (new)
Says: "they turn to dust"
Reads: there are black scrawls on a wall; a big finger touches one, and it falls off the wall as dust
Hits: on "dust" 517.7 the mark under his finger is gone: he has rubbed out somebody by touching him
Job: how easily a sign is lost
Eye: the finger; the mark coming down
Size: macro
Camera: fov 20, .4 m from the wall; still
Sound: a breath; soot falls, nearly nothing
Light: candle from below left
Air: black dust, sinking through the light
Lens: ap 12, focus on the mark; ao=.5 aoR=.01
Still: the marks he has not touched

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the charcoal mark | HERO, "in charcoal": loops and strokes, no letters | soot #1A1714, .2 mm thick, lying loose on the plaster, roughness 1; low on the wall, crowded, thin-lined: **nothing like the writing of shot 87**; build, physics: grains let go outward from the finger, with drag | somebody bored, or proud | candle from below left | stays till 516.3; breaks into 900 grains that slide and fall .5 m in .6 s, 517.2 to 517.9 | particles, physics, hit stop |
| his fingertip | "when he touches them" | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb, black on the tip from now on; build, subsurface scattering: in `clay.js` | the black stays on it through the next three shots | candle from below left, red at the edge | touches at 516.3, .1 s, springs back at 517.3 | subsurface scattering, anticipation |

## Shot 87 | line 109 and the hold | 6.4 s | the west wall
Set: `room` cam=arabic (new); KEY 3
Says: "there's something in Arabic"
Reads: a man lifts his candles at the end of a room, and the light crawls along the wall from right to left over a block of Arabic writing; then his big shadow comes up beside it and stops
Hits: on "Arabic" 521.1 the light has found all of the writing; at 523.4 his shadow stops beside it, and somebody has been here before him
Job: he came to be first, and there is writing on the wall
Eye: the edge of the light, going left; then the shadow
Size: medium
Camera: fov 34, 1.55 m high, 3 m from the wall, a little to his right; still, through the hold
Sound: two steps, his sleeve; from 522.0 only the flame
Light: four candles in his right hand, raised on "west" 519.4: a pool with a soft edge, 1.6 m wide
Air: quite still
Lens: ap 2, focus on the wall; ao=.6 aoR=.03
Still: the writing, because it has waited

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the Arabic writing | HERO, "something in Arabic" | the drawing that Belzoni printed, `film/sets/wall-arabic.png` {N106}, exactly as it is, in its two long lines, 1.6 m wide and .42 m high; no letter typed, none made neater; an uneven edge, dark brown-black #2A2320, no material named, roughness .95 | worn; the last word at the left of the last line so blotted that it can hardly be seen {N78} | the pool of light goes over it from right to left | light 519.6 to 521.1; the letters never move | light change, reveal, bump mapping |
| his shadow | "he's not first" before anybody says it | turban, shoulder and arm, 2.2 m tall on pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud, soft edge | we know it by now | made by his own candles | comes in from the right at 522.8, stops 10 cm beside the last letters at 523.4, breathes | soft shadows, silhouette, follow-through |
| his arm with the candles | his own light shows it to him | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall times four | soot on one fingertip | his own flames, from above | up .5 m from 519.3 to 520.2; a drop of wax falls at 524.2 | practical light, weight |

## Shot 88 | lines 110-111 | 9.5 s | the same wall, and what it says
Set: `room` cam=arabic, 12 percent nearer
Says: "already been opened"
Reads: beside the Arabic writing the word OPENED appears; the big man's arm with the candles sinks, his face goes dark and the writing stays lit; then one word of it glows, and beside it: MOHAMMED, STONE-CUTTER
Hits: on "opened" 527.7 his arm sinks by a hand's breadth: his own face falls into shadow and the writing keeps the light. That is what the word costs him
Job: the floor goes, and almost nothing moves
Eye: the word; the sinking light on his face; the one glowing name
Size: close
Camera: fov 30, 1.5 m high, 2.6 m away, his profile now in the right third; still
Sound: the voice and a flame, nothing else until 557.2
Light: his candles: until 527.7 on both, after it only on the wall; then a light of ours, 6 percent, on one word
Air: smoke from the candles crosses his face
Lens: ap 5, focus on the wall, his profile a little soft; ao=.6 aoR=.03
Still: everything after 528.6, but the flame and his breath
New: 527.7 OPENED; 528.4 his face is dark; 532.5 MOHAMMED, STONE-CUTTER and the fourth word of the first line lit
Type: OPENED on the plate, left of the writing, 527.7; MOHAMMED, STONE-CUTTER at 532.5, never on the wall itself

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the writing | HERO, "already been opened" | N106 as in shot 87; at 532.4 word 3 of line 1, Mohammed, the one above the bar, and at 532.9 word 5, the stone-cutter, are lifted by our light (their places in pixels: `sources.md`, "The Arabic of N106, to draw from"); the second Mohammed is the king and stays dark | worn, unchanged | candles from the lower right; then our light on two words only | the two words brighten in .35 s and stay 12 percent brighter | light change, bump mapping |
| his arm and candles | his arm sinks: that is the blow | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall times four | wax to the wrist | his own flames | from 527.8 down 11 cm in 1.1 s, slowing; stops; the flames straighten .2 s after | weight, light change, follow-through |
| his face in profile | what goes dark | the head of shot 14; beard edge | plaster dust on the nose | lit from below until 527.8, by 528.6 only a line along brow and nose | lids half, then still; one swallow at 530.4 | rim light, chiaroscuro |

## Shot 89 | line 112 | 8.9 s | the second name, the rough hole
Set: `room` cam=arabic, same as shot 88; `tunnel` cam=end 541.7 to 543.5
Says: "a man called Othman was there as well"
Reads: a second word of the writing glows, and under the first name stands OTHMAN, and smaller AND A SULTAN; then the rough old break-in with its fall of stones
Hits: on "Othman" 539.3 another man has been in this room, by name: three people now, and the wall has kept two of their names
Job: they did get in; how, the wall does not say
Eye: the glowing word; the names; then the black gap in the fallen stones
Size: medium
Camera: as shot 87 (12 percent wider again); still; hard cut at 541.7 to the place of shot 46
Sound: voice and flame; the hole has its own silence
Light: candles low; our light on word 1 of line 2 from 539.2; the hole: a last trace of evening
Air: still
Lens: ap 2; ao=.7 aoR=.05
Still: he, as at the end of shot 88
Type: OTHMAN under MOHAMMED, STONE-CUTTER at 539.3; AND A SULTAN, small, at 540.1, all at rest by 540.5

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the name Othman in the writing | HERO, "a man called Othman" | N106, line 2, word 1; the king's words beside it stay dark; the wall is pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud | worn like the rest | our light, 12 percent more on one word | brightens in .35 s at 539.2 | light change, reveal |
| the fall of stones in the old tunnel | "Whether they'd cut that hole" | #8F846F, .3 to 1.2 m, roughness 1: shot 46 to the pixel, without a lamp | dust thick on every ledge | evening from behind us on the nearest stone | still, because it does not say; grit falls once at 542.4, .5 s | contact shadows, chiaroscuro |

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

## Shot 91 | lines 114-115 | 8.6 s | his face, reading
Set: `room` cam=reading (new)
Says: "another man's name on it"
Reads: a big bearded face, very close, lit by candles from one side, reads something, and his heavy eyes are wide open for the first time; then he looks away and looks back
Hits: on "name" 551.5 his eyes open further than we have ever seen them, and they do not close to slits again
Job: he has lost the thing that he came for, and nobody has taken it
Eye: his eyes
Size: close
Camera: fov 22, 1.7 m high, .95 m away; pushes 6 cm in 8.6 s
Sound: voice and flame; at 555.4 he breathes in
Light: his candles, low right, from where the wall is: the light of the writing on his face
Air: candle smoke
Lens: ap 13, focus on the nearer eye; ao=.6 aoR=.02
Still: all of him but the eyes and lids

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| his eyes | HERO, he reads "another man's name" | sculpted lids over a wet ball, iris #6A4A2C, a flame in each, clearcoat 1 | red from two days of dust | candles from below right | read from right to left in four small jumps, 548.8 to 550.4; lids up 2.4 mm at 551.5; away to the left 552.9; back at 554.3, and the light with them | clearcoat, key light, ease out |
| his face and beard | what the news does | the head of shot 14, forehead creased 1 mm; build, subsurface scattering: in `clay.js` | dust; a black smear of charcoal by the nose, from his own finger | his candles from the right, at the height of his chest: the writing's light on his face | the crease between the brows comes at 550.9 and stays; mouth opens 1.5 mm at 555.0 | bounce light, subsurface scattering, weight |

# His own pen, 557.5 to 614.1

## Shot 92 | line 116 | 5.0 s | the writing goes dark, and comes back
Set: `room` cam=arabic, close on the block of writing
Says: "kept quiet about it"
Reads: the candles are carried off and the writing on the wall sinks into darkness; then the light comes back, and a young man with paper and pen is sitting in front of it
Hits: on "quiet" 558.1 the writing is gone: so easy would it be; on "sorry" 560.5 it is back, and now there is a pen beside it
Job: he could hide it, and he does not
Eye: the last letters to go dark; the pen when the light returns
Size: medium
Camera: fov 34, shot 87's place, 1.55 m high; still
Sound: two steps away; a long half second; two steps back, a stool
Light: his candles go off to the right; 1.2 s at 3 percent; they come back at 560.4
Air: smoke left hanging where they were
Lens: ap 2, focus on the wall; ao=.6 aoR=.03
Still: the wall

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the writing | HERO, "quiet about it" | N106 as in shot 87, brown-black #2A2320 on pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud | worn, silent | candles from the right, going, gone, coming back | sinks to 3 percent from 557.7 to 558.6, returns 560.2 to 560.8 | light change, reveal, chiaroscuro |
| the copyist | he has fetched somebody | a thin young man from behind, brown cloak #6A5640, small white turban, 1.66 m, on a folding stool; a reed pen; roughness .95 | ink on his thumb, a pen behind his ear | candles from the right, the paper on his knee bright | is there when the light is there; dips the pen at 561.3, .4 s | reveal, silhouette, rim light |

## Shot 93 | line 117 | 7.7 s | the copyist and the giant
Set: `room` cam=copy (new)
Says: "stands there, and watches him"
Reads: a small man copies the writing off the wall with a pen, and an enormous man bends over him so far that his beard nearly lies on the page, and points
Hits: on "watches" 569.0 the pen stops, a huge finger points at one letter on the wall, and the pen goes back and does it again
Job: he does not trust his own pen with it. Funny, and it does him credit
Eye: the pen; the beard; the finger; the pen
Size: full
Camera: fov 30, .9 m high, 2.4 m away; still
Sound: a reed pen; a big man breathing close to somebody's ear; the pen stops and starts
Light: two candles on the floor beside the paper: both faces from below, the giant's shadow over the whole wall
Air: smoke
Lens: ap 4, focus on the paper; ao=.8 aoR=.06
Still: the giant, bent, until the finger

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the pen on the paper | HERO, "to copy it down" | reed pen .18 m; paper .3 m; the same letters as on the wall, half of them there already, wet ink roughness .3 | three spoilt sheets on the floor | candles from the left and below | writes from right to left, 4 letters a second, stops 568.8, starts at 569.6 | contact shadows, roughness variation, Fresnel |
| the bent giant | "stands there, and watches him" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); beard .10 m from the page | he has been there all day: one hand on the small of his back | two candles from below left | comes down 6 cm more at 568.2; finger out at 568.9, .4 s | weight, silhouette, follow-through |
| the copyist's shoulders | what it is like to be watched | brown cloak #6A5640, roughness .95 | pulled up to the ears | edge from the candles | go up 2 cm at 567.8, sink at 569.7 with a breath | ambient motion, rim light |

## Shot 94 | line 118 | 4.3 s | from the wall to the letter
Set: `room` then `books` cam=report (new)
Says: "very first report to London"
Reads: the glowing names MOHAMMED, STONE-CUTTER, OTHMAN leave the wall, settle on a sheet of paper, and the sheet is folded over them and sealed: FIRST REPORT TO LONDON, 1818
Hits: on "report" 573.0 the paper folds over the names, and they are safe: they are the last thing lit
Job: he saves another man's name
Eye: the names, all the way
Size: close
Camera: fov 28; the names stay in the same place in the frame while the wall behind them becomes paper, 570.7 to 571.4; still
Sound: paper folded twice; wax; a seal pressed at 573.6
Light: one candle from the left, the same for both places, so that the change is not a cut
Air: none
Lens: ap 7, focus on the names; ao=.7 aoR=.02
Still: the names
Type: MOHAMMED, STONE-CUTTER. OTHMAN, AND A SULTAN, same letters, same size, from the wall to the sheet; then FIRST REPORT TO LONDON, 1818 on the outside of the letter at 573.2

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the sheet with the names | HERO, "the stone-cutter goes into Belzoni's very first report" | rag paper #E9DFC8, .32 by .2 m, roughness .85; the names in our type, warm light in them | written close to the edge, other lines grey | candle from the left | folds from the right at 572.7, .5 s, and from the left at 573.1; a light shows through the paper for .4 s and goes | forward scattering, light change, ease out |
| his hands and the seal | he does it himself | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb, both; brown wax, a brass seal 20 mm, metalness 1 | charcoal still on the fingertip | candle from the left | press at 573.6 with the weight of his shoulder, .3 s | weight, metalness, contact shadows |

## Shot 95 | line 119 | 4.5 s | Salt, and a voice at the door
Set: `cairo` dressing=night, cam=credit seen from Salt's side (new angle)
Says: "other people have told Salt"
Reads: a gentleman at a table with a small folded letter looks up at somebody who has just spoken in the doorway, then slowly back at the letter
Hits: on "business" 577.5 the letter that said nothing says everything now, and it is under his hand
Job: he knows. Will he be angry?
Eye: his face; the letter
Size: medium
Camera: fov 30, 1.2 m high, 2.2 m away; pushes 8 cm to the letter from 576.6
Sound: a voice without words at the door; it goes on a little too long; then only the lamp
Light: the lamp of shot 16, on **his** side; the door open behind him, blue night, somebody's outline in it
Air: lamp smoke
Lens: ap 6, focus on his eyes; ao=.8 aoR=.04
Still: his hand on the letter
Type: "a little private business", small, in the serif over the letter, 577.0; caption AS SALT TELLS IT

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the folded letter | HERO, "that private business" | the letter of shot 26, 90 by 60 mm, the wax gone; roughness .85 | carried down the Nile in a breast pocket | lamp from the left | he turns it to its blank side again at 577.6, with one finger | contact shadows, bump mapping |
| Salt's face | he understands | narrow, fine-boned, fair skin #DDB295, thin lips, high forehead, brown hair combed forward {ours}; collar white, roughness .45; build, subsurface scattering: in `clay.js` | tired, ink on the cuff | lamp from the left, cold blue rim from the door | eyes up 575.2, down 576.7; one corner of the mouth, 1 mm, nobody could swear to it | key light, rim light, subsurface scattering |
| the somebody at the door | "other people" | a hat and an outline, 1.7 m, roughness 1 | out of breath | blue night behind him | hands talk, 2 moves a second, stop at 576.6 | silhouette, depth of field |

## Shot 96 | line 120 | 9.7 s | Salt's pen
Set: `cairo` dressing=night, cam=pen, then cam=credit (shot 16 from the front)
Says: "He gives it all to Belzoni"
Reads: Salt's pen waits over the paper; his words appear, "chance had nothing to do with the discovery"; then he turns the lamp away from himself so that it lights one name: BELZONI
Hits: on "Belzoni" 587.3 the lamp turns, Salt's own face goes dark, and the name stands in the light: he could have kept it
Job: credit given, in private, by a man who was lied to
Eye: the waiting pen; the words; the lamp; the name
Size: close
Camera: fov 28, .5 m above the table, 40 degrees down; still; from 586.5 tilts up 10 degrees with the lamp
Sound: a drop of ink falls from the waiting pen at 581.4; writing; the lamp's foot turns on wood, 586.9
Light: the lamp of shot 16
Air: lamp smoke
Lens: ap 8, focus on the nib, then the name; ao=.8 aoR=.02
Still: the pen, from 580.2 to 582.2: the longest two seconds of Belzoni's life, and he does not know of them
New: 581.3 the pen waits, a drop falls; 582.2 it writes; 583.6 the words; 587.3 the lamp and the name
Type: "chance had nothing to do with the discovery" in the serif as it is said, 583.6 to 585.8, on dark, never on the page; BELZONI under it at 587.3

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the lamp | HERO, he gives it "all" away: the light of shot 16 again, and this time it stays | the brass lamp, .24 m, metalness 1, roughness .35 | his thumb marks | it is the light | turned and pushed .3 m from 586.6 to 587.3; the flame leans and rights itself | practical light, light change, metalness, weight |
| Salt's pen and hand | "could easily have called the pyramid his own" | goose quill .22 m; one skin #DDB295, .18 m; blue cuff | ink on the second finger | lamp from the left | hangs 3 mm over the paper, trembles 1 mm; a drop falls at 581.4 and makes a blot of 5 mm; writes from 582.2 | anticipation, contact shadows, Fresnel |
| Salt, behind his hand | he goes into the dark himself | blue coat #2E3E58, face soft, roughness .95 | leaning back now | lamp until 586.8, then a cold rim | leans back 6 cm at 587.6, one breath out | light change, rim light, weight |

## Shot 97 | lines 121-122 | 10.3 s | another wall of the same room
Set: `room` cam=wallname (new; returns at 135, 139), from the coffin
Says: "there's already a line of his own"
Reads: a candle moves away from the red coffin to another wall and finds one line of big black letters in a thin frame: Scoperta da G. Belzoni. 2. Mar. 1818.
Hits: on "already" 592.8 the light reaches the line and it is there, finished: while others were giving him credit he had put his name on the wall
Job: we grin, and we cannot be quite angry
Eye: the coffin's red edge; the travelling light; the line, from its first letter to its date
Size: medium
Camera: fov 34, 1.6 m high; slides off the coffin 3 m to the left from 590.6 to 592.6; then still, square on, 3.4 m from the wall: the place from which the photograph of 2007 can be laid over it
Sound: steps, only his; none after 593
Light: one candle, held by nobody we see; it goes along the line with the voice, 594.7 to 598.6
Air: dust
Lens: ap 2, focus on the letters; ao=.6 aoR=.03
Still: the letters: nobody says with what they were written, so nobody writes
New: 592.8 the line; 594.7 the light goes along it; 594.9 the English under the picture
Type: on the wall Scoperta da G. Belzoni. 2. Mar. 1818.; under the picture DISCOVERED BY G. BELZONI, 2 MARCH 1818 on the plate at 594.9; the caption is off

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| his line on the wall | HERO, "a line of his own" | traced from the photograph {G3 G10}: black #1E1A17, upright, no serifs, narrow G like an S, z with a tail, a stop after G, Belzoni, 2, Mar, 1818, a wide gap before 1818, letters grow to the right; one thin hand-drawn frame; roughness .9 | the wall flakes along the lower edge of the frame, and the plaster goes on without a word to the right | candle from the lower left | light goes over it from left to right, 594.7 to 598.4 | reveal, light change, bump mapping |
| the red coffin | "Back by the coffin" | red granite #8E4A3A, roughness .18, the lid half off | as in shot 83 | candle from the right, then dark | slides out of the frame, 590.8 to 591.9 | Fresnel, parallax |
| the sloping ceiling | it is this room and no other | pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud, leaning in over the line | a flake hangs | the candle's last light | still, because it is the roof; the light on it swells and shrinks 3 times a second | soft shadows, ambient motion |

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

## Shot 99 | lines 124-125 | 8.6 s | the corner between two walls
Set: `room` cam=corner (new; returns at 138)
Says: "Only one of those names is going to stay there"
Reads: one candle stands in the corner of a stone room between two walls: on the left one framed line in Italian, on the right a block of Arabic; the flame leans, as if somebody had opened a door
Hits: on "stay" 612.1 the flame leans over to the right and the Arabic loses its light for a moment, and we have been told who will win
Job: two names, two walls, one light
Eye: the flame in the middle; left; right; the flame
Size: wide
Camera: fov 46, 1.4 m high, 4.2 m from the corner, dead still; the corner's edge is the middle line of the picture
Sound: a flame; at 612.1 a breath of air from somewhere; the flame rights itself
Light: one candle on the floor, half a metre from the corner: both walls equal until 612.1
Air: a thread of smoke, straight up, then bent
Lens: ap 0; ao=.7 aoR=.1
Still: both walls, because one of them is going to change
Type: none

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the candle in the corner | HERO: one light for "two walls" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall, on a flat stone | left there by somebody | it is the light | stands from 605.5; leans 35 degrees to the right 612.1 to 612.7; comes back in .5 s, a little smaller | practical light, light change, anticipation |
| his line, left | "each one names a man who opened this pyramid" | Scoperta da G. Belzoni. 2. Mar. 1818. in its frame, black on pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud | the wall flakes under it | candle from the lower right | our light lifts it 5 percent at 606.6 | light change, bump mapping |
| the Arabic, right | "each one names a man" | N106 as in shot 87, #2A2320 on pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud | worn, last word blotted | candle from the lower left; dims at 612.1 | our light lifts it 5 percent at 607.1; at 612.1 a shadow goes over it for .6 s | light change, soft shadows |

# The king, 614.3 to 654.0

## Shot 100 | line 126 | 5.7 s | the coffin, a clerk in it
Set: `room` cam=rummage (new), a dozen candles
Says: "finds a bone"
Reads: a young man is head down in a red stone coffin with his legs in the air, rubbish flies out, and then an arm comes up and holds a bone
Hits: on "bone" 619.2 the arm comes up out of the rubbish with a bone in its fist, like somebody who has caught a fish
Job: the comedy starts, on the frame of the cut
Eye: the legs; the flying rubbish; the bone
Size: full
Camera: fov 34, .5 m high, 2.4 m from the coffin's end; still
Sound: earth and stones on granite, quick; a muffled song without words; it stops at 618.9; "ha"
Light: **a dozen candles** stuck along the coffin's edge with their own wax: the brightest this room ever gets. There is no daylight in here
Air: a cloud of brown dust, lit from inside
Lens: ap 3, focus on the coffin's edge; ao=.8 aoR=.08; rays from the middle candle k .3 r .3
Still: a very tall man at the back, arms folded, only his coat in the picture
Type: A CLERK FROM CAIRO on the plate at 616.1

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the arm with the bone | HERO, "finds a bone" | rolled-up shirt sleeve #D8CFBC, one skin #A8704C, .18 m hand; bone #D9C9A2, .16 m, broken at one end, roughness .7 | black to the elbow | candles from all along the edge, warm from below | shoots up at 619.05 in .2 s, stays, turns the bone once | silhouette, anticipation, contact shadows |
| the clerk's back and legs | "has a rummage" | striped waistcoat #5A4A6A, breeches, shoes with worn soles, 1.68 m, roughness .95 | a good pair of trousers, ruined | candles, bright edges | legs kick for balance, twice a second, 616.8 to 618.6 | silhouette, ambient motion |
| flying rubbish | "a rummage" | earth and stones, 60 pieces of 1 to 6 cm, #6A5640, roughness 1; build, physics: thrown pieces, y = v t - 4.9 t t, one bounce | thrown over his shoulder without looking | candles from below | arcs of 1 to 1.6 m, .7 s in the air, every .3 s from 616.9 to 618.7 | physics, particles, volumetric light |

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

# Two walls, 654.2 to 685.9

## Shot 105 | line 134 | 7.3 s | the same room, fifteen years later
Set: `room` cam=scrawls (new)
Says: "names scrawled all over them"
Reads: a stranger's lamp slides along a dark wall and finds scribbled names, dozens and dozens, one over the other, none of them readable
Hits: on "scrawled" 659.5 the lamp opens a whole wall of names, where there were two in the last picture
Job: everybody wants to have been here
Eye: the edge of the lamplight, moving left
Size: medium
Camera: fov 36, 1.5 m high, 2.6 m from the wall; goes with the lamp 3 m to the left
Sound: another man's shoes; a lamp with a handle that squeaks
Light: a whale-oil lamp, #F4E6B8, greener and steadier than Belzoni's candles: another man, another year
Air: smoke of torches, long cold
Lens: ap 3, focus on the wall; ao=.6 aoR=.03
Still: the names
Type: MARCH 1833 on the plate at 656.4

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the scrawled names | HERO, "names scrawled all over them" | soot, chalk and knife: loops and strokes that make no letter, 3 to 20 cm high, a hundred and more, on pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud | many hands, some with a tall ladder | lamp from the right, scratches throw short shadows | they come out of the dark at 1 m a second, 658.6 to 661.2 | reveal, light change, bump mapping |
| the traveller's lamp and sleeve | "a traveller goes in" | tin lamp #7A766C, metalness .8, roughness .5; a check sleeve #5A5A4A | soot on the handle, a strap repaired | it is the light | swings 4 cm at each step, stops at 661.1 | practical light, metalness, follow-through |

## Shot 106 | lines 135-136 | 7.2 s | one line, and then a grey place
Set: `room` cam=wallname, then cam=arabic (shot 87)
Says: "he can't read any more"
Reads: the lamp passes over all the scribbles and stops at Belzoni's framed line; then it goes to the other wall, where the Arabic was, and there are only stains that do not make letters any more
Hits: on "read" 667.1 the lamp goes closer and closer, and there is only an unreadable place on the wall: the stone-cutter has gone, and nobody was there when he went
Job: he won, and nobody fought
Eye: Belzoni's name; then the grey stains
Size: close
Camera: shot 97's place to 665.6, then shot 87's place, a push of 30 cm with the lamp
Sound: shoes; a hum of being pleased; then the lamp's squeak, twice, as he tilts it
Light: the traveller's lamp
Air: still
Lens: ap 3; ao=.6 aoR=.03
Still: the walls, because nobody knows what happened to one of them
Type: "Belzoni" on the wall is the only word one can read, 664.0

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the unreadable place | HERO, "he can't read any more" | N106 broken up into 70 percent paler flecks #A3947C on pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud: the lines still go from right to left, no letter is whole; no smear, no scratch, no wet: **we do not suggest a cause** | nobody says what happened | lamp from the right, closer and closer | the light goes over it twice, 665.8 to 668.0, and stays on the middle | light change, reveal, bump mapping |
| Belzoni's line | "Only one's of any interest" | black #1E1A17, frame and all, as in shot 97, roughness .9; scribbles crowd up to it and stop | people have written round it, not over it | lamp from the right | still, because it stayed; the lamp's edge trembles 2 times a second over it | light change, parallax |

## Shot 107 | lines 137-138 | 7.3 s | the west wall, bare
Set: `room` cam=arabic 668.7, then cam=corner (shot 99)
Says: "it isn't there"
Reads: two men pull a measuring chain tight across a pale bare wall; then the corner of the room again, one framed name on the left, and on the right only plaster
Hits: on "isn't" 671.8 the chain snaps straight across the wall where the writing was, and there is only wall; the corner of the two names has one left
Job: loss, without a villain
Eye: the chain; the empty plaster behind it; then the right-hand wall
Size: wide
Camera: shot 87's place to the pixel, still; at 673.1 shot 99's place to the pixel, still
Sound: a chain, link by link, then tight; 673.1 nothing; one drop of dust
Light: two plain lanterns, white, from both sides; then one candle, where it stood in shot 99
Air: dust in the lanterns
Lens: ap 1; ao=.7 aoR=.05
Still: all of the second picture, because it is an empty one; only the flame lives
Type: 1837 on the plate at 668.8

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the bare wall | HERO, "it isn't there" | pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud, the same cracks as in shot 87 so that one can check; no pale rectangle, no cleaned place | only itself | lanterns from both sides, flat; then the candle | still, because there is nothing on it; dust drifts through the light, .04 m a second | light change, soft shadows |
| the chain | "somebody surveys the room" | iron links 20 cm, brass tags, metalness 1, roughness .45; build, physics: a hanging curve that straightens and rings | rusty at one end | lanterns from both sides, glints | lifted slack at 670.4, tight at 671.8, hums .6 s | metalness, physics, follow-through |
| his line, left | what is left of the two | as in shot 99, on pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud | touched by nobody since | candle from the lower right | the flame's light on it breathes 3 times a second | light change, ambient motion |

## Shot 108 | line 139 | 4.3 s | the line, and the photograph
Set: `room` cam=wallname, then `photo` (new)
Says: "in a photograph from two thousand and seven"
Reads: the framed line on the wall gets smaller, a white edge closes round it and it turns into a real photograph of the same wall: PHOTOGRAPH, 2007
Hits: on "photograph" 677.6 our drawing is suddenly a real photograph, and it is the same line: it was never made up
Job: the strongest proof in the film
Eye: the G of Belzoni, which does not move while everything round it becomes real
Size: medium
Camera: shot 97's place; the picture shrinks to 1,100 px wide between 676.6 and 677.5; still
Sound: a shutter, one, dry, at 677.6
Light: candle until 677.5; then the flash of the photograph itself
Air: none
Lens: ap 0; the photograph has no grain or vignette of ours
Still: the photograph: it stands on a dark ground with its white edge and does not zoom
Type: PHOTOGRAPH, 2007 on the plate at 678.4; RECONSTRUCTION goes off at 677.6

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the photograph | HERO, "a photograph" | the picture of 4 April 2007 {G3}, 667 by 500 px, shown at 1,100 at most, white edge 14 px; matt, roughness .8 | somebody stood there with a flash | its own light, none of ours | replaces our wall at 677.6 in .12 s, letters on letters within 4 px; its lower corner casts a shadow that settles in .4 s | reveal, hit stop, contact shadows |
| our wall | what it was until then | pale plaster over limestone #C9B79A, roughness .92, hairline cracks, patches 2 mm proud and the line as in shot 97 | drawn by us | candle from the lower left | shrinks in .9 s, slowing to nothing | camera push, ease out |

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

# The page about the slab, 686.1 to 711.7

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

# The hole in the sand, 712.0 to 796.1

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

## Shot 116 | line 147 | 6.9 s | Abu Simbel, last light
Set: `sand` cam=slope (new)
Says: "to get into a temple under the sand"
Reads: a cliff at dusk with a huge slope of pale sand poured down it; four men dig at its foot, and out of the sand looks the top corner of a stone doorway; the sand runs back faster than they dig
Hits: on "sand" 725.4 a whole apron of sand slides down and fills an hour's work
Job: how hopeless; a hole, not a monument
Eye: the running sand; the small dark corner of stone
Size: vast
Camera: fov 40, 2 m high, 60 m away; still for 3 s, then creeps 2 m nearer
Sound: sand, always: it began in the book; spades, short and quick; the river far down
Light: last sun just gone, behind the cliff on the right; sky #1B2433 over a rim of dull orange; the sand paler than the sky
Air: sand blown off the ridge, a thin veil
Lens: ap 0; ao=.7 aoR=.5
Still: the cliff. **No giant heads anywhere:** everybody would think of the famous front
Type: ABU SIMBEL, FAR UP THE NILE. SUMMER 1817 on the plate at 719.8, four seconds

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the slope of sand | HERO, "under the sand" | sand #C6B38A, grains 1 mm, roughness 1 gone blue #6D6250, 34 degrees, 40 m high, ripples 4 cm; build, displacement: a height grid with tongues that move down it | spade marks that are already softening | sky from above, a warm edge on the ridge | runs in tongues .3 m a second everywhere the men have dug; the big slide 725.2 to 726.0 | displacement, particles, soft shadows |
| the corner of the door | "to get into a temple" | sandstone #8E7458, a lintel with a cut moulding, 1.1 m of it showing, roughness .9 | rounded by wind and sand | sky light, black beneath | the sand under it sinks 20 cm in 3 s and comes back | silhouette, contact shadows |
| the four and the crew | "Belzoni's been digging" | the very big one in shirt and turban, three others, nine of a crew behind them; 40 px | three weeks of this | rim from the orange rim of the sky | throw sand back between their legs, each his own rhythm of 1.1 to 1.6 s | silhouette, procedural instancing, ambient motion |

## Shot 117 | line 148 | 6.9 s | at the hole, dusk
Set: `sand` cam=four (new); returns as `sandhole` at 152, 156
Says: "nearly big enough for a man"
Reads: a soldier in a turban seen from behind, two men with naval caps and the giant kneel round a hole in the sand under a lintel; it is as wide as a pair of shoulders, or not quite
Hits: on "hole" 730.7 the last sand falls inwards and it is black and open, and on "man" one of the naval men holds his hands apart to measure it, then his own shoulders: no
Job: a second small gap, and the big man looks at it as we have learned to look
Eye: 726.8 the soldier's back at the left edge; 728.0 the two caps; the hole
Size: medium
Camera: fov 34, .7 m high, 3 m from the hole; still; three cuts of light, no cuts of camera
Sound: sand running inwards now: another sound, with a room behind it
Light: the last of the sky, from behind us; the hole gets darker all the time
Air: warm air comes out of the hole and moves the sand grains on its lip
Lens: ap 4, focus on the hole; ao=.9 aoR=.08
Still: the soldier: he is at the edge of the picture and nobody tells us to watch him

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the hole in the sand | HERO, "there's a hole" | black, .42 m wide, .30 m high, under sandstone, lips of sand #C6B38A, grains 1 mm, roughness 1 | nobody yet | sky light on the lower lip only | opens from .1 to .3 m between 729.9 and 730.8; sand runs in over the lip all the time | reveal, particles, chiaroscuro |
| the two captains | "two captains of the Navy" | shirtsleeves #D8D2C4, naval caps #1C2C48 with a peak, one long, one square, 1.7 m, roughness .95 | sunburnt necks, rolled sleeves | sky from behind us | wipe their foreheads one after the other at 728.0 and 728.6 | silhouette, follow-through |
| the soldier, from behind | "He's got a soldier with him" | a rich waistcoat of striped silk #7A3E3A and #C9A86A under a loose shirt, sheen .5; a red turban; lean, .38 m across the shoulders | the only one who is not sweating | sky from behind us, silk catches it | sits on his heels, moves a stalk of grass between his fingers, 1 turn in 2 s | sheen, silhouette, ambient motion |
| Belzoni | too big, again | cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried), shirt, back .56 m across | sand to the shoulders | sky from behind us | leans over the hole at 731.0, his shoulders cover it completely; leans back | weight, silhouette |

## Shot 118 | lines 149-150 | 8.3 s | the crew comes up the sand
Set: `sand` cam=up; then `palm` cam=palm, night (shot 32)
Says: "two old rusty pistols"
Reads: before dawn a line of men with candles, swords and two old pistols climbs a sand hill towards us; then an open palm with two worn coins and two empty dents beside them: 2 PIASTRES A DAY, WE EARNED 4
Hits: on "half" 739.7 there are two coins and two places where coins should be: they have a case
Job: it could be funny; and they are right
Eye: the candles; the blades; the pistols; the palm
Size: wide, then macro
Camera: fov 36, .5 m high at the top of the slope, looking down 12 degrees; still; at 738.7 shot 32's camera to the pixel
Sound: many feet in sand, iron against iron; no voices yet
Light: candles in hands, held up to see the way, warm on one side of each face; night sky #1B2433
Air: sand from their feet
Lens: ap 3, then 10; ao=.8 aoR=.1
Still: the palm
Type: "two old rusty pistols" in the serif at 737.0; then 2 PIASTRES A DAY at 739.6 and WE EARNED 4 at 740.7

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| two piastres and two empty places | HERO, "half of what they've earned" | thin base-silver coin, 22 mm, .6 mm thick, #8E8474, metalness .9, roughness .5, a line of worn writing that cannot be read, no head twice; beside them two round dents in the sand on the palm, the same size | the coins rubbed thin | candle from the upper left, as in shot 32 | the thumb touches coin, coin, dent, dent: 739.7, 740.0, 740.4, 740.7 | metalness, contact shadows, hit stop |
| the pistols | "two old rusty pistols" | flintlocks, rust #6A3E28, metalness .5, roughness .8, one without a lock, bound with string | would not go off, and everybody knows | candle in the other hand | come up into the light at 737.3, .4 s, one is pushed back into a belt | roughness variation, silhouette |
| the swords | "with swords" | curved blades .8 m, metalness 1, roughness .35, notched | used for cutting reeds | candles from below | the first one comes over the edge at 736.0 | metalness, anisotropic reflections, reveal |
| the crew | "the crew of their boat" | eight men, turbans, gowns, beards, 1.65 to 1.8 m; six sculpted | tired, unpaid | candles from the side, eyes in shade | climb, sliding back half of every step, .8 s each | silhouette, weight, procedural instancing |

## Shot 119 | line 151 | 2.1 s | the shouting
Set: `sand` cam=shout (new)
Says: "all shouting"
Reads: a crowd of men with candles and blades all shout at once with open mouths, arms in the air
Hits: on "shouting" 742.6 every mouth is open; the picture is full to its edges, for the first time in the film
Job: the loudest place in the film, so that something can be done quietly in the next. They are right about the money, and they look it: angry, not savage
Eye: everywhere: that is the idea
Size: close
Camera: fov 30, in the middle of them, 1.5 m high, pushed 6 cm to the left by a shoulder at 742.8
Sound: the loudest moment of the film: voices without words, iron; at 743.6 it drops away as if a door had shut
Light: six candles held up at the height of the shoulder, moving: each face has a bright side and a dark side; none is lit from under the chin
Air: spit and sand in the candlelight
Lens: ap 5; shutter=.5; ao=.7 aoR=.08
Still: at the right edge, behind them, a ring of candles in the sand with a dark hole in it, and nobody looking

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the shouting faces | HERO, "all shouting" | six sculpted heads, six men, no types (V16): a boy of eighteen, a father, an old helmsman, a man who is ashamed to shout; proportions from life, jaws open .5 to .8, brows down 3 mm, one clean-shaven; #7A4A30 to #B57E5A; none held longer than half a second; build, subsurface scattering: in `clay.js` | sleepless and unpaid | candles from one side, at the height of the shoulder | jaws at 3 to 5 a second, each his own; arms throw up .3 s | motion blur, key light, subsurface scattering |
| hands and blades | one shout looks like another; hands do not | fists, palms, two fingers held up for two coins, one curved blade, metalness 1, roughness .4 | rope burns | candles from below, blade flashes twice | 2 to 4 moves a second, never together | metalness, silhouette, motion blur |

## Shot 120 | line 152 and the hold | 9.0 s | the hole, at the edge of the light
Set: `sand` cam=sandhole (new; returns at 156)
Says: "without a word said"
Reads: while shadows of quarrelling men wave over the sand, one lean man lies down by a hole, slips into it, and his heels are the last thing to go in; sand runs over his tracks
Hits: on "in" 749.6 the heels are gone, and not one of the shadows has turned round
Job: he goes first and nobody sees it but us
Eye: the lying man, in the middle; the heels; then the sand closing his marks
Size: medium
Camera: fov 30, .5 m high, 3.4 m from the hole; still through the whole hold
Sound: the shouting is behind a door now; cloth on sand, going away (the film's returning sound); then only sand
Light: a ring of nine candles stuck in the sand round the hole; the quarrel throws its shadows over us from the left
Air: warm air from the hole bends the nearest flames outwards, and when he is in it, it stops
Lens: ap 4, focus on the hole; ao=.9 aoR=.06
Still: the hole and the ring; in the hold only sand, flames and shadows move
New: 743.9 he looks at the quarrel, then at the hole; 745.3 he lays his turban's end over his shoulder; 746.7 he lies down; 749.4 in; 749.9 the heels; 750.6 the hold

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the soldier, from behind | HERO, "one of the slenderest of the party" | silk waistcoat #7A3E3A and #C9A86A, sheen .5; lean, .38 m across; soles pale | he has taken his slippers off and put them side by side | candles from all round, low: silk edges | kneels, lies down 746.7 to 747.5, one arm in, a wriggle of 3 waves from shoulder to hip, hips 749.2, heels 749.9 | weight, follow-through, silhouette, sheen |
| the sand over his tracks | "without a word said" | sand #C6B38A, grains 1 mm, roughness 1; build, displacement: grooves in the height grid that relax | it does this to everybody | candles, long shadows in each groove | fills the marks of his knees and elbows in 2 s, 750.2 to 752.3 | particles, displacement, soft shadows |
| the shadows of the quarrel | they do not see it | arms and blades, 3 m tall, on the slope, soft | men who are right about the money | candles behind the quarrel, on the left | wave 2 to 3 times a second, slower and slower until 752 | silhouette, soft shadows, ambient motion |

## Shot 121 | line 153 | 8.3 s | inside, black
Set: `sand` cam=dark (new)
Says: "He's got no light"
Reads: a man crawls through nearly total darkness with sand up to his elbows, a little light only behind his feet, feeling ahead with one hand; "perhaps, for a thousand years"
Hits: on "first" 756.4 the hand feels ahead and there is no more sand: it hangs in nothing, and nobody has been there
Job: what it is to be first: hot, blind and alone
Eye: the hand, which one can just see
Size: close
Camera: fov 34, .2 m high, in front of him, backs away as he comes, .1 m a second
Sound: one man's breath in a small space; from 756.6 the breath has a big room round it
Light: candle-light from outside, a finger wide, behind his feet; his edge only; nothing of the temple is seen
Air: hot and wet: the light behind him swims
Lens: ap 6, focus on the hand; ex 1.6; ao=.8 aoR=.05
Still: the dark
Type: "perhaps, for a thousand years" in the serif, 758.1 to 760.0; no caption under it

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the feeling hand | HERO, "He's got no light" | one skin #A8704C, .19 m, lean, sweat: roughness .3 | sand stuck to it | a thread of light from behind on three fingertips | pats, slides 12 cm, pats; at 756.4 finds nothing, stops .6 s, opens | rim light, chiaroscuro, anticipation, wet surface sheen |
| his head and shoulder | "the first one in there" | red turban, silk, face not seen; lean, roughness .95 | sweat runs off the chin | an edge from behind | comes on .1 m a second; stops at 756.4; a drop falls at 754.9 | silhouette, rim light, weight |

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

## Shot 123 | line 156 | 3.0 s | the hole at dawn
Set: `sand` cam=sandhole, dawn: shot 120 to the pixel
Says: "Nobody goes first"
Reads: the same hole in the sand at sunrise, candles burnt out, no tracks at all, and over it one word: We
Hits: on "We" 767.2 the word stands over the hole into which we saw one man go; on "first" 768.5 the only proof is a pair of slippers
Job: the anger of the film, in one word
Eye: the word; the hole; the slippers
Size: full
Camera: shot 120's place to the pixel, still
Sound: a morning bird; sand
Light: first sun, pink-grey, from the right; the candles are stumps
Air: clear, cool
Lens: ap 4; ao=.9 aoR=.06
Still: everything, except the sand and the light
Type: We, serif 220 px, 767.2, in the dark of the hole's upper half; it stays to 770.2

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the hole | HERO, nobody goes "first" | black, .42 by .30 m under sandstone, sand #C6B38A, grains 1 mm, roughness 1 smooth all round it | not a mark to be seen | dawn from the right on the lower lip | one tongue of sand runs in, 767.8 to 768.6 | contact shadows, light change |
| a pair of slippers | he was here | yellow leather #B08A3E, 26 cm, side by side, half filled with sand, roughness .6 | worn at the heel by one man | dawn from the right, long shadows | sand runs into the left one, .1 m a second, from 768.3 | reveal, contact shadows, particles |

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

## Shot 127 | line 161 | 5.8 s | a ship with no wind
Set: `river` dressing=sea, cam=rail (new)
Says: "he was on his way to Palestine"
Reads: the man with the red turban leans on the rail of a sailing ship on a flat sea off a low coast, and looks away from us; the sails hang empty: MARCH 1818
Hits: on "Palestine" 794.7 he looks at that coast and not at us, and the sail does not fill: when the slab went up he was here, waiting for wind
Job: show him out: he has not got the candle
Eye: his back; the slack sail; the coast
Size: wide
Camera: fov 38, 1.5 m high, 5 m away; rises and sinks 6 cm with the swell, 6 s
Sound: rope, a block that knocks once; water, nearly none
Light: white noon haze; no shadow to speak of
Air: haze that takes the horizon away
Lens: ap 1; ao=.6 aoR=.15
Still: the ship. The quietest frame of this chapter, because it becomes the granite of the next
Type: MARCH 1818 on the plate at 791.0

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Finati at the rail, from behind | HERO, "he isn't the man with the candle" | silk #7A3E3A, red turban, lean, .38 m across, roughness .9 | years younger than in shot 126: a straight back | haze from all sides | turns his head to the coast at 794.4, .5 s; taps the rail with one finger, once a second | silhouette, ambient motion, sheen |
| the slack sail | no wind | canvas #D8D2C4, 6 by 5 m, patched, roughness 1 | yellow where the ropes run | haze through it | swells 10 cm at 792.8 and falls back | forward scattering, follow-through |
| the sea | flat as granite | #6E8F8C to #9FB0AE, roughness .08, swell .1 m | a feather floats on it | sky in it | goes dark and hard towards 796.3: the reflection of the ship's rail becomes the edge of the slab in the same place | ocean spectrum, Fresnel, planar reflections |

# The third man in the room, 796.3 to 932.2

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

## Shot 130 | lines 164-165 | 11.1 s | the deputy's room again
Set: `cairo` dressing=deputy, cam=deputy: shot 29 to the pixel; at 811.1 the same angle, a tenth wider
Says: "it all went through him"
Reads: the scene with the giant and the bored official and PERMISSION TO DIG again; then the frame is a little wider, and in the gap between them stands a small man with a bright, pleased face: THE CONSUL'S INTERPRETER
Hits: on "him" 813.0 the empty floor between the two men has somebody on it: the interpreter, in the full light of the lamp, and he looks at us
Job: a scene that we know, this time with the man it left out
Eye: the deputy and Belzoni; then the face in the middle
Size: medium
Camera: shot 29's place; at 811.1 cut, fov 34 to 37.4, same axis; still
Sound: beads, one a second, as in shot 29; on the cut there are three men breathing, and a cup is put down
Light: the hanging lamp: its bright ring on the floor was his place all the time
Air: the thread of incense goes round him now
Lens: ap 3, focus on the middle; ao=.9 aoR=.1
Still: Belzoni and the deputy, in the poses of shot 29
New: 804.6 PERMISSION TO DIG; 810.5 the caption turns over; 811.1 the cut; 813.0 his look
Type: PERMISSION TO DIG as before; caption AS BELZONI TELLS IT to 810.4, then AS THE INTERPRETER TELLS IT; THE CONSUL'S INTERPRETER on the plate at 811.4

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the interpreter | HERO, "Salt's interpreter" | small, slight, 1.60 m; a young, round, quick face #BE8660, one brow always 3 mm higher, a small black moustache; red felt cap, short blue jacket #2F4A5E with braid, metalness .6 on the braid; roughness .5; build, subsurface scattering: in `clay.js` | he polishes his shoes himself | the lamp from above, full on his face, the only one so far lit from the front | looks from one mouth to the other, .8 s each; at 813.0 at us, .5 s; back | reveal, key light, bump mapping, subsurface scattering |
| the deputy | as we knew him | as shot 29, roughness .9 | the bench has taken his shape | lamp from above right | one bead every 1 s | ambient motion |
| Belzoni, bent | as we knew him: up to his chest stands the other | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried) | he has brushed his coat | lamp on the turban | breath, as shot 29 | silhouette |

## Shot 131 | line 166 | 3.2 s | the interpreter's ear
Set: `cairo` dressing=deputy, cam=ear (new)
Says: "he talks to the deputy"
Reads: the giant bends down to a small man's ear and murmurs; the small man turns his head to the fat one and murmurs in turn
Hits: on "deputy" 816.1 his face turns from the giant to the official, and it is the only way from one to the other
Job: how it works
Eye: the small man's face, turning
Size: close
Camera: fov 24, 1.45 m high, 2.2 m away; still
Sound: a deep voice without words; a light one, without words, a little shorter
Light: the lamp from above; it is brightest on the middle one
Air: incense
Lens: ap 8, focus on the interpreter; ao=.8 aoR=.04
Still: the deputy's profile, soft, on the right

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the interpreter's face | HERO, he "talks to the deputy" | the head of shot 130, roughness .5 | listens with his eyebrows | lamp from above | eyes left 814.2, head .1 s later; nods; to the right 815.6 to 815.9; lips move from 816.0 | follow-through, key light |
| Belzoni's beard and turban | "Belzoni talks to him" | cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); beard; bends down .35 m | sweat on the temple | lamp from above, dark under the brow | comes down 814.0, .5 s; jaw moves, beard with it .1 s later | weight, follow-through |

## Shot 132 | line 167 | 4.8 s | Belzoni introduces himself
Set: `cairo` dressing=deputy, cam=friends (new)
Says: "most intimate friends"
Reads: the giant draws himself up with a hand on his heart and his chin in the air, and by his mouth stands "most intimate friends"
Hits: on "friends" 820.8 he has grown to his full height, his turban pushes the lamp, and he closes his eyes with satisfaction
Job: how he sees himself
Eye: his face; the hand; the swinging lamp
Size: medium
Camera: fov 28, 1.2 m high, from below, 2.4 m away; still
Sound: a hand on wool; the lamp's chain
Light: the lamp, now swinging behind his head
Air: incense
Lens: ap 6, focus on his face; ao=.8 aoR=.06
Still: the other two at the edges
Type: "most intimate friends" in the serif by his mouth, 820.1

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Belzoni drawn up | HERO, "most intimate friends" | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); the head of shot 14; one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5, the scar at the base of the thumb on his chest | a coat that he has brushed for this | lamp from behind and above, face from the whitewashed wall | hand to the heart 818.2, chin up 819.4, lids down 820.9; the turban meets the lamp at 820.8 | weight, bounce light, ease out |
| the lamp | the ceiling is too low for so much friendship | brass and glass, .3 m, metalness 1, roughness .35 | soot on the glass | it is the light | swings 6 cm, 1.4 s there and back, every shadow in the room with it | practical light, follow-through, soft shadows |

## Shot 133 | lines 168-169 | 8.2 s | the interpreter translates
Set: `cairo` dressing=deputy, cam=wide3: shot 130's wider frame
Says: "two servants"
Reads: the small man turns to the official, bows a little, one eyebrow up, and by his mouth stands "two servants"; the official nods to the giant, and the giant nods back, very pleased
Hits: on "servants" 825.5 his left brow goes up by the width of a finger; at 827.0 Belzoni nods back to a man who has just been told that he is a servant
Job: the best joke of the last act, played straight, and nobody plays it for laughs
Eye: the interpreter's face, his brow; the deputy's nod; Belzoni's nod, and then we stay on Belzoni
Size: full
Camera: fov 37.4, 1.2 m high, level, still, from the first word to 830.2
Sound: a small voice without words; beads; **no sound comments on it**; after 827 only beads
Light: the lamp, still swinging a little from shot 132, comes to rest at 826
Air: incense
Lens: ap 3, focus on the interpreter, from 826.6 on Belzoni; ao=.9 aoR=.1
Still: everything after Belzoni's nod, but the beads: 827.6 to 830.2
Type: "two servants" in the serif by his mouth, 825.2 to 827.0

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the interpreter | HERO, he "tells the deputy" | as shot 130; small, neat, roughness .5 | enjoys it and lets nobody see | lamp from above, full | turns 822.4 to 822.9; bows with the head only, 9 degrees, 824.6; brow up 3 mm at 825.5, down at 826.3 | key light, anticipation, follow-through |
| Belzoni's nod | he has no idea | cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried); the head of shot 14 | very pleased | lamp from the left | deputy nods at 826.4; Belzoni at 826.9, slowly, twice, 1.1 s; a small smile stays in his beard until the cut | weight, ease out |
| the deputy's beads | it goes on as if nothing had been said | amber beads #8A5A28, 12 mm, clearcoat .8, roughness .2 | smooth from one thumb | lamp: a spark in each | one every 1 s, all through | ambient motion, clearcoat |

## Shot 134 | line 170 | 2.9 s | Athanasi
Set: `cairo` dressing=deputy, cam=athanasi (new)
Says: "called Athanasi"
Reads: the small man's bright face, close, exactly as pleased with himself as Belzoni was, and his name: GIOVANNI D'ATHANASI
Hits: on "Athanasi" 831.4 he gets the same plate as everybody else, with a name on it
Job: written down
Eye: his eyes; the plate
Size: close
Camera: fov 24, 1.5 m high, 1.1 m away: the size and place of Belzoni's face in shot 14
Sound: beads stop at 831.2
Light: the lamp, a little lower, straight on him
Air: incense
Lens: ap 11, focus on the nearer eye; ao=.7 aoR=.03
Still: his smile
Type: GIOVANNI D'ATHANASI on the plate at 831.4; the caption changes with it to AS ATHANASI TELLS IT

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| Athanasi's face | HERO, "Athanasi" | short round skull, an open face, quick eyes #5A4426, a small moustache, the corners of the mouth up; skin #BE8660, roughness .5; build, subsurface scattering: in `clay.js` | not a line in it yet | lamp from the front and above | looks at us 830.6, brow up again 831.5, chin 4 mm forward | key light, subsurface scattering, clearcoat |
| the room behind | Cairo | whitewash #D8CFBC, turned cedar lattice #4B3220, 12 mm beads, 30 mm holes, roughness .7, soft | smoke-brown near the lamp | lamp from in front | still, because he has the stage; the lamp's ring on the wall trembles 3 times a second | depth of field, ambient motion |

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

## Shot 142 | line 180 | 14.3 s | a king's tomb at Thebes
Set: `tunnel` dressing=thebes, cam=gap2 (new): framed like shot 7
Says: "nearly the same story about another place"
Reads: a small hole in a rock wall by daylight, A KING'S TOMB, 1817; a small man takes off his shirt and slides in, a workman after him; the giant stands outside and waits; then the same again without the small man, and it is the giant who goes in
Hits: on "undresses" 896.0 off comes the shirt again, thrown over a rock exactly as it was thrown over the lever; on "himself" 900.3 we see the other version, and the giant is alone at the hole
Job: we have seen this before, and that is the charge
Eye: the hole, where the gap was; the shirt; the giant's boots
Size: wide
Camera: fov 40, .5 m high, 1.75 m from the hole, shot 7's place in another rock; still; cut at 898.7 to the same frame, other people
Sound: flies; cloth; the same scrape as 862.4; third knock at 900.6, from the table
Light: hot daylight from the right on pale rock; the hole black
Air: heat, flies, two
Lens: ap 3, focus on the hole; ao=.9 aoR=.1
Still: the rock
New: 887.4 the place, early and large; 891.8 the hole; 896.0 the shirt; 897.2 in; 897.9 the workman's back; 898.7 the other version; 900.3 Belzoni goes in
Type: A KING'S TOMB, 1817 on the plate at 887.4, seven seconds

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the hole in the rock | HERO, "The way in's too small" | pale limestone #D6C6A2, hole .5 m wide, .38 m high, in the same place in the frame as the gap, roughness 1 | chipped wider on one side | sun from the right on its rim | bits crumble at 897.0 and 900.2, .3 s | silhouette, contact shadows, particles |
| the shirt | "so he undresses": the clothes again | white cotton #D8D2C4, roughness .95 | the same shirt, the same tear at the neck | sun through it from the right | off over the head 895.6 to 896.3, thrown, hangs on a rock, swings twice as in shot 138 | follow-through, forward scattering |
| Belzoni, outside and then in | both stories | blue-black wool coat #26344F, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #C6BAA2, .33 m wide, nine soft rolls with creases along them, roughness .92 (tried) | leans on the rock, chews a stalk; then goes in with a grunt | sun from the right | waits from 888; from 898.7 he is alone, down on his chest, in by 900.4 | weight, silhouette |
| the workman | "with a workman": he has no name here either | cotton tunic #B9AE98 tied at the hips, roughness .95, washed thin, back only, 1.7 m | carries the candle | sun from the right | in at 898.0, soles last | silhouette |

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

# The candle, 932.4 to 981.9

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

## Shot 148 | line 189 | 2.8 s | two coins
Set: `palm` cam=palm: shot 2
Says: "one of the men on sixpence a day"
Reads: the worn coin of the digger and the silver sixpence of the fair lie in one palm, one over the other: SIXPENCE
Hits: on "sixpence" 941.2 the silver coin is laid on the worn one, and they are the same thing: his day, and a ride on the giant
Job: all that we know about his place in the world
Eye: the two coins
Size: macro
Camera: shot 2's place to the pixel, still
Sound: the two ticks, dull and bright, .15 s apart
Light: half the canvas of the fair, half the sun of Giza: soft from the upper left
Air: dust
Lens: ap 10; ao=.8 aoR=.02
Still: the palm: it is the thin man's: long fingers, #6A3E28
Type: SIXPENCE on the plate at 941.2

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the silver sixpence on the worn piastre | HERO, "sixpence a day" | silver, 19 mm, metalness 1, roughness .20, mirroring a white card above left, a man's head worn smooth, no letters; thin base-silver coin, 22 mm, .6 mm thick, #8E8474, metalness .9, roughness .5, a line of worn writing that cannot be read, no head | both rubbed by thousands | soft from the upper left, one shines, one does not | the piastre lies there; the sixpence comes down on it at 941.2, tips once, .2 s | metalness, contact shadows, hit stop |
| a long thin palm | "one of the men" | one skin #6A3E28, palm #9A6A50, .205 m, long fingers, roughness .65; build, subsurface scattering: in `clay.js` | rope and hatchet: calluses at the root of each finger, clean wax on the thumb | soft from the upper left | closes over both at 942.2, .5 s | subsurface scattering, bump mapping |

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

# After the shots

## The hardest still, to be drawn first

It was `gap`, shot 7, and it is drawn: `film/rough/gap-third-try.jpg` beside the first `gap.jpg`. **The next one to draw is shot 72**, the hold of five seconds with the thin hand on the candle, two soles and four sliding shadows, because it carries the longest silence of the film and nothing of it has been seen in movement.

## The stills I drew, and what is still wrong with each

All in `film/rough/`, 1280 wide, beside the producer's `gap.jpg`, `gapin.jpg` and `five-men.jpg` and my own first tries. I have looked at each of them large and at 320 pixels; nobody else has, and I do not count my own eye as proof.

| still | what it does already | what is still wrong | the one change that would help most |
|---|---|---|---|
| `gap-third-try.jpg`, shots 6 and 7 | at 320 px: a big man in a turban, his shoulders under a stone, a candle in another hand on the far side | the light on the right-hand wall is still brighter than the flame; his own hand is half hidden in the cuff; the lamp shows his cheek, and he may have no face before line 17 | right-hand wall: its colour down to .3, and his lamp to 1.2 from 28.7 on |
| `gapin-third-try.jpg`, shot 152 | he lies there and looks at somebody else's light; the only one that passes `framecheck.py` on every number | the candle's hand is burnt out at the wrist; the floor looks like concrete | the hand 6 cm further from the flame |
| `argian-second-try.jpg`, `argian-second-try-whole-figure.jpg`, shot 150 | a tired man of about thirty with a good face, a candle and a roof too low for him; at 320 px the face, the flame and the hand on the wall are all there. The first try is withdrawn: it was a caricature | the hand with the candle is a dark shape; sleeve ends are ragged; the cloth is a little like felt; the walls are flat and dark; not yet the moment when the light climbs up him | a second, weaker glow from the wax into his fingers |
| `five-men-third-try-lit.jpg`, `five-men-third-try-dark.jpg`, shots 3 and 4 | seated: a giant with four men on him. Dark: one black pyramid, .8 percent off the real one's outline | two slits of light beside the giant's legs; some of the inner crowd are pillars with a head on; the carried man is stiff | two people close to the stage with their arms up, in front of the slits |
| `pyramid-on-the-cut-first-try.jpg`, shot 5 | the same outline on the same pixels | a blockout: stripes in the sand, a cap like paper, no shadow side | the light further round to the left |
| `coin-second-try.jpg`, shot 2 | a big open hand, a bright silver coin with a head on it, the giver's hand clear of the caption | the floor of boards is only brown; the giver's sleeve is out of the frame | sawdust and hobnail marks on the boards |
| `six-heads-third-try.jpg` | six ordinary men, told apart from any side | the busts have no arms and stand like chess pieces; turbans with single dark threads | the turban's creases half as deep |
| `hands-second-try.jpg`, `robe-carried-first-try.jpg` | what is found once and carried looks like what is found again | the carried fist has square knuckles; the robe is a plain test shape | a surface of its own for the fist |

## What has to be made new, in this order

1. **`carry` for the two hard bodies**: Belzoni going down on his chest and into the gap (shot 7) and Argian getting up (shot 150). A standing robe with moving arms works already. If cloth tears or shrinks here, say so before anything else is built.
2. **The hand**: pinch, scar, and flesh that gives way to what it holds; then the strip of twelve frames of the coin (shot 2).
3. **The six faces**, by V16 and the table above; blink, brow, jaw.
4. **`slab`**: both sides, one number for the gap, `gap`, `gapin`, `levers`, `stones`, `far`, `away`.
5. **Type**: 30 px captions, serif, the empty plate, `nocap`.
6. **`giza`** with limestone in real courses, two pyramids, heap, `noon`; then the line of men as one instanced shape.
7. **`room`** with the two walls (the Arabic from the picture `wall-arabic.png`), then **`books`**, then **`cairo`**.
8. **`fair`**, **`tunnel`** (and Thebes in it), **`sand`**, **`drawing`**, **`river`**, and last the flashes.

## What I would drop first, in this order

Shot 136's second in West Africa; the flash of the laughing crowd in shot 28 (keep the end of the laugh as a sound); the eleven people in shot 68; the desk in the snow in shot 12; the ship's cabin in shot 102 (the surgeon's hand and the plate can lie on the officer's table); the room next door in shot 78 becomes the same room with a box in it; the copyist in shot 92 comes in on a cut. Never shots 2 to 8, 16, 32, 61, 70 to 74, 87 to 89, 120, 129 to 133, 137, 147 to 153.

## The empty plate, a test

Three times the same plate opens in the same place: 39.1 (empty), 709.0 (empty), 954.8 (ARGIAN). It must look meant: a finished dark slip with a thin light edge, 420 px, that closes again by itself. If one stranger says that a word is missing by mistake, take the first two away and keep the third.

## What I changed from the production prompt, and why

1. **People are not repaired, they are made another way.** The build list wanted one mesh for the hand and a new `folk.js` on top of `cast.js`. The seams come from `cast.js` itself, so nothing is left of it but the idea of the joints.
2. **Candlelight is paler than the flame** (#FFCE9A against #FFB45E). Amber light made stone, skin and cloth one colour, and then the flame was nothing special any more. The accent is stricter now, not looser.
3. **The audience finishes the pyramid.** The thin man sits at the very top, a leg over a shoulder of each of the two {T2}, and on "calls it" the crowd in front gets to its feet along the slope. Five bodies alone are a tower. The camera stands 8 m away instead of 6.2, and the real pyramid is seen from 1,650 m through a long lens, or the two outlines do not fit.
4. **23, the scholars:** seen from the top, with the pyramid's own shadow running over them like the hand of a clock. A crowd that walks about says "crowd"; the shadow says how long they looked.
5. **Argian lifts his candle.** He sets it on the floor as ordered (952.9), and then takes it up again, so that the light climbs to his face on his name. Lit from the floor he looked like a threat. He sits on his heels under the roof in one long shirt, and gets up from there.
6. **25, who is in charge:** the chair falls over and nobody has it. Five fingers on a chair are a gesture.
7. **33 and 34:** the lie is a donkey that goes the other way with his tent; the laugh of the fair, which was cut off at 17.3, is heard to its end here.
8. **105, 113, 128, 131:** each has one thing to find: a splintered edge, a flake somebody pushed in, a ham bone beside the king, a glass that is half empty.
9. **109 to 112, the Arabic is the drawing of the handwriting that Belzoni printed,** seen by eye on 28 December: two long lines, Mohammed above a bar and Ahmed under it, Othman at the start of the second line. The typed letters we had before were wrong in four words {N106 N107}. We light Mohammed, the stone-cutter and Othman, and never the second Mohammed, who is the king.
10. **156 and 188:** a pair of slippers beside the hole, three pairs of soles under the slab: proof of a man where no name is.
11. **About 185 set-ups are written as 153 shots**; a shot with cuts inside it says at which second they fall.

## What must not be in any picture

- Gold, treasure, cobwebs, mummies, torches with flames a metre high, giant stone heads at Abu Simbel.
- A cause for the Arabic going: no smear, no scratch, no wet, no hand.
- Belzoni writing on the wall. Somebody lighting a fuse. A Frenchman or an Italian with a face.
- Letters that look like Arabic and are none. The scrawls of 1833 are loops and strokes that make no letter in any alphabet.
- A hand without an arm, unless the frame cuts it; two right hands on one man (lesson 33).

## Rules used

| skill or rule | shot | what it changed |
|---|---|---|
| object-reasoning, "trace the visible chain from torso through every moving part" | all people; 2, 7, 150 | The figures were forty separate pieces that met at seams. Now a person is one skin, and a hand has bones inside it |
| blender-pbr-materials, "avoid the same roughness everywhere; wear where hands reach" | 6, 63, 79 | Three different granites in the rough stills were one glittering surface. Now polished passage .22, chipped edge .9, red coffin .18, and only the chipped edge has relief |
| blender-lighting-lookdev, "check eyes, hairline, skin and shadow softness against the background" | 14, 91, 150, 152 | The candle was amber and turned skin, stone and cloth into one colour. It throws #FFCE9A now, the flame alone is amber, and every eye has the flame in it |
| animation-principles, "anticipation and follow-through sell physical motion" | 3, 7, 21, 37, 152 | Every stop runs on for .2 s in cloth and turban; the giant sinks 2 cm at each man who lands on him, and that is the only sign of strength |
| shot-composition, "exactly one primary focal point" | 16, 78, 107 | The camera does not move when the light does. In the lamp shot only the lamp travels, and the eye goes with it |
| director, "the brightest spot moves there first" | 14, 16, 88, 96, 150 | Light arrives on a face half a second before the name, and leaves a man when he gives credit away |
| V8 | 2, 15, 118, 151 | Each thing lands on its own word: coin on "sixpence", statue off the land on "Museum", two pistols on "pistols", the arm on "rooms" |
| V13 | 2, 20, 22, 32, 148 | Money says which money: a silver sixpence with a head, a worn piastre with writing and no head, pounds only as figures on paper, one long sum over one short one |
| V14 | 16, 57, 88, 96 | "Credit" is a lamp that changes sides. "Madman" stops a line of men talking. "Opened" makes a man's arm sink |
| V15 | 19, 21, 54, 103 | Four lines that would have been a wide view or a card have something to find: a shadow that runs over the scholars, a chair that falls over, a line that drops into the wrong hole, a glass that is half empty |
| V16 | 119, 126, 130, 150, all people | Argian's first face was a type: wide eyes, heavy lips, a tuft on a long chin. Now every number of his face lies between .92 and 1.06, and his height is in his forearms, his collarbones and the way he folds himself. The other five were pulled back towards life as well |
| V5 | 42, 43, 72 | In the three tense places one thing is in the middle, and there are no words on the screen |
| lesson 13 | 32, 37, 51, 142 | The arm and the stick are the workman's, the coin leaves Belzoni's hand, and the man with the bag is only a hat and a bag |
| lesson 24 | 3, 7, 12, 58, 66 | Five small true things of the first third come back and do work at the end: the thin back, the empty plate, the sixpence, the striped bag, the small stones |
| lesson 26 | 25, 64 | How big he is: Salt looks up into the empty air where his face should be |
| lesson 31 | 2, 20, 32, 148 | as V13: no gold in the film at all |
| lesson 32 | 16, 27, 88 | as V14: something changes for somebody each time |
| lesson 33 | 2, 32, 119, 148 | Every hand has an owner we can name, by a scar, a skin and a sleeve |
| lesson 19 | 7 | The opening shows the gap and the light and stops there. It does not show Argian, his face or his name |

# Design: He Found the Pyramid's Door. He Couldn't Fit

Script: e194e3e6b5fd
Designed so far: line 10 of 197

By `visual-director`, 28 December 2026. For `film-builder` and `sound-director`. The seven laws, the five key shots, the returning cameras and the account captions are in `production-prompt.md` and stand as they are; this sheet says what is in the picture. **All times are seconds of the film** (voice v7, `film/words.json`), good to about .15 s. "Tried" means that I have drawn it and looked at it; everything else is a plan.

- **Palette:** pale limestone and plaster #CDBFA0 to #C9B79A, 38 percent; shadow stone and granite #7C7566 to #4A4744, 30; black, 14; winter sky and water #B9C4C9, 10; cloth, skin and wood, 5; paper #E9DFC8, 3 (much more in the last third).
- **Accent:** the flame, #FFB45E at its edge, and nothing else in the film is that colour. The light it throws is paler, #FFCE9A, so that stone stays grey and skin stays skin: in the first rough stills everything was orange, and then nothing was. Two small guests: red granite #8E4A3A for the coffin, lacquer red #D81E28 for the bar on our name plates.
- **How the light changes:** full day while he digs; the day shrinks to a dot (349.8); one lamp at the slab; candles that somebody carries (418 to 614); a dozen candles and dust for the ox; one blue night in the sand; one candle on a table for the quarrel of the books; and in the last minute a candle that goes away from us.
- **What keeps returning:** a gap with a light on the other side. The slab, the straw slot, the hole in the sand, the tomb at Thebes, the empty place between two men, the white space at the end of a column, the empty name plate: each time somebody could be there, and each time we are told who is not. And a big hand, open.
- **What no other film would have:** light is credit. A face is lit when somebody has written the man down, the giant holds everybody else's light for fifteen minutes, and at the end he lies in the dark and is lit by a candle that belongs to a man whose name he never wrote.

## For the builder, before the shots

### 1. People: one skin, found again on every frame

The rough stills had dolls because a person was forty separate pieces, and every joint was a seam. In `film/new/` a person is a **list of soft shapes that melt into one another, and the surface is worked out again for each frame**. A finger that bends has no joint to show, a palm on stone goes flat, and cloth lies in one piece from shoulder to wrist.

- `clay.js`: the shapes, the melting, the search for the surface, skin that lets red light through at the edge of a shadow, and paint that goes dark by itself in creases.
- `palm.js`: the hand. Bones, pads, tendons, nails, the three lines of the palm, and poses that blend: `flat`, `rest`, `offer`, `grip`, `fist`.
- `face1818.js`: six skulls, lids that really cover a ball, brows and beards of single hairs, turbans.
- `folk1818.js`: bodies in cloth, grown on seventeen joints.

COSTTABLE

**Rules for using them.** (a) Work out a surface again only while it moves: `skinOf` once for a hand that rests. (b) Cell size follows the picture: a hand that fills the frame 1.4 mm, a face at medium 2 mm, a body at full size 6 to 8 mm, a man in a line 14 mm and never again after the first frame. (c) What is touched pushes back: give the coin, the stone, the floor to the hand as a carving shape (`cut`), so that flesh goes flat against it. (d) The bump of the skin hangs on the bone and not on the room, or it swims.

### 2. The six faces and the hand: what has to be made new

FACETABLE

### 3. Ten things that hold for every shot

1. **Candlelight is #FFCE9A, not amber.** Flame core #FFE2B0 times 4, edge #FFB45E. One flame has one shadow light. Flicker: intensity times 1 +.05 sin(9t) +.03 sin(23t), position 2 mm.
2. **Granite is not `rough`.** `kind:"rough"` makes it glitter like foil. It needs its own surface: roughness .22, clearcoat .3, flecks in the colour and none in the height.
3. **Limestone courses:** real rows of blocks (instanced, 5 to 15 percent apart in length, tone and tilt), never one flat side with lines on it.
4. **Contact:** `ao=.9` in every shot, `aoR` a third of the smallest thing that matters.
5. **Depth:** in every place something stands within a metre of the lens, black or soft.
6. **Three things live** in every shot, at three speeds. They are named in the tables.
7. **People of the background** have no eyes in the light (production prompt, 6). Turn them, hat them or stand the sun behind them. Never paint a face away.
8. **Hands:** thumbs on the right side (lesson 33). In `palm.js` `s=1` is a right hand. A hand always has an arm, and the arm a body, or the frame cuts it at the wrist's sleeve.
9. **Type** as in production prompt 8. `Type:` in a shot gives the words; they are copied from the script.
10. **RECONSTRUCTION** and the account caption are on in every shot with people unless the shot says otherwise.

# The giant, 0.0 to 46.2

## Shot 1 | line 1 | 3.2 s | the fair, a packed booth
Set: `fair`, cam=crowd (tried: blocking and the light)
Says: "used to be one"
Reads: in a packed fairground tent an enormous man in a feathered cap gets up from a small chair, and goes on getting up until his feathers touch the canvas
Hits: the chair is far too small for him, the feathers bend against the roof on "be" 2.2, and a row of heads in front tips back
Job: he is the biggest thing anybody here has seen, and we find it out with them
Eye: the white feathers, middle of the frame, rising
Size: full, from the second row
Camera: fov 32, .95 m high, 6.2 m from him; still for .4 s, then tilts up 9 degrees half a second behind him and is late on purpose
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
| nine heads and bonnets | we sit among them; they tell us how high to look | black felt, straw and wool, roughness 1, each .25 m; no two the same | bonnet ribbons creased, a hat with a dent | none: black against the canvas | tip back one after another, .1 s apart, from 1.4 | silhouette, depth of field, procedural instancing |
| the canvas | "a booth": the light of the place | sailcloth #E3D3AE, .6 m strips with a double seam, roughness 1, 14 by 8 m | patched twice, brown tide line of old rain | sun through it; shadows of two people walking outside | breathes 3 cm in and out over 4 s | ambient motion, volumetric light, forward scattering |

## Shot 2 | line 2 | 5.4 s | the palm, at the fair
Set: `palm`, cam=palm (tried); the same camera comes back at 38, 39 and 189
Says: "for sixpence"
Reads: somebody lays one small silver coin, a sixpence with a king's head, in an enormous open hand, and the hand closes on it
Hits: on "sixpence" 5.8 the silver sixpence is there, no bigger on that palm than a button; on "carry" 6.8 the fingers shut and he is hired
Job: we must know the coin again when it comes back in Egypt
Eye: the coin, in the middle, the brightest spot
Size: macro, the palm is .20 m and fills two thirds of the height
Camera: fov 24, .62 m above the palm looking down 55 degrees; pushes 4 cm in, lands on "sixpence"; for the last 1.6 s it pulls 1.4 m back and up while he bends to be climbed
Sound: a small silver tick on skin at 5.8; the crowd half as loud while the coin is there
Light: glowing canvas from the upper left, soft and big; bounce from the wooden stage below, #8A6A48
Air: dust, slow
Lens: ap 10, focus on the coin; ao=.8 aoR=.02
Still: the wrist and the arm, because the coin has to be found in half a second
Type: LONDON, 1803 until 6.4

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the silver sixpence | HERO, "for sixpence" | silver, 19 mm across, 1 mm thick, metalness 1, roughness .28, a man's head in low relief, no letters | worn: the high spots of the head are the smoothest | canvas glow runs over it as it tips | comes from the right in a woman's fingers, touches at 5.80, tips over in .2 s and lies flat; slides 3 mm as the palm cups | metalness, clearcoat, bump mapping, contact shadows |
| his right palm | "a very big hand"; it returns eleven times | one skin, .23 m from wrist to fingertip, #C98F6B, palm #D9A98A, roughness .5; build, subsurface scattering: done in `clay.js`, light wraps red round the shadow edge | rope-hardened pads, a white scar 14 mm long at the base of the thumb: **his mark, so that we know this hand every time** | soft from the upper left, warm red in the shadow edge | gives 5 mm under the coin; fingers close from the little one to the first, .06 s apart, 6.7 to 7.2 | subsurface scattering, bump mapping, follow-through |
| her hand | somebody ordinary pays, and she is the ruler: half his size | one skin, .165 m, sleeve of striped cotton #8A6E78, roughness .9 | ink or fruit on one fingertip | canvas glow, from the upper left | arrives .5 s before the word, goes away in .6 s | depth of field, ease out |
| the stage boards | something under the hand | pine #7A5E40, .15 m wide, roughness .8 | hobnail dents, sawdust in the joints | glow from the left, his shadow across | still, because only the coin may move | bump mapping, contact shadows |

## Shot 3 | line 3 | 6.3 s | the fair, the climb
Set: `fair`, cam=climb, then cam=behind (new)
Says: "two people on his shoulders"
Reads: a huge man is loaded with people: two sit on his shoulders, one lies in his arms, and a long thin man takes a run and jumps on to his back
Hits: each man lands on his own word, and the giant sinks two centimetres each time and comes up again: his knees take the weight and nothing else shows it
Job: we count them with the voice, and we remember the thin back
Eye: 9.6 the left shoulder, 10.9 the arms, 12.0 the running man from behind the lens, 13.0 the ten thin fingers
Size: medium for the first two landings, then full from behind
Camera: medium, fov 30, 1.5 m high, 3 m away, from his front left, his face cut off by the upper edge; at 11.6 a cut behind them: fov 34, 1.1 m high, 4 m away, follows the runner .5 m
Sound: a boot on a thigh at 9.4, a slap on a shoulder at 9.6, a grunt of cloth at 10.9; four running steps from 11.9; hands locking at 13.0
Light: the canvas behind them; from behind them the light comes from our own side, a lantern on the tent pole #FFCE9A, weak, on their backs
Air: sawdust kicked up by the runner, falls in .6 s
Lens: ap 4, focus on whoever lands; ao=.9 aoR=.15; shutter=.5 from 12.0 to 12.9
Still: his feet, because they never step: that is his strength

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the thin man's back | HERO, "a tall skeleton of a man"; he comes back without a word at 966.7 | 1.88 m, shoulders .34 m wide; a black tailcoat #1E1B19 too short in the arms, roughness .95 | shiny at the elbows, one button gone at the back | lantern from our right: the shoulder blades show through the cloth | crouches .2 s, runs 3 m in .8 s, jumps at 12.7, long legs lock at 13.0, coat-tails arrive .2 s late | silhouette, anticipation, motion blur, follow-through |
| the two on his shoulders | "two people on his shoulders" | two men, 1.62 m, blue and brown coats #2E3A44, #5A4632, roughness .95; boots .28 m | mud on one pair of boots, the other pair Sunday clean | edge from the canvas, faces turned to each other and dark | swung up in .7 s each, landings 9.35 and 9.65; boots swing against his chest and stop in .5 s | weight, follow-through, silhouette |
| the one in his arms | "one in his arms" | a small fat man, 1.55 m, waistcoat #6E5A34, roughness .9; build, physics: the shoe falls 1.1 m in .47 s and bounces once | shirt-tail out, laughing | an edge of canvas light, from behind | swept up from 10.4, held at 10.9, one shoe drops at 11.3 | physics, weight |
| the giant's knees | they take the weight: the whole cost of the trick | white breeches #D8CFBC, roughness .9, calves .44 m round | knees grey from kneeling | from the left | 2 cm down in .15 s and back in .35 s at each landing | weight, anticipation, contact shadows |

## Shot 4 | line 4 | 2.5 s | the fair, from the front
Set: `fair`, cam=dark (tried)
Says: "calls it a pyramid"
Reads: five men piled on top of one another turn into one black triangle with a bright edge
Hits: on "pyramid" 16.0 the sun comes out behind the canvas and five people become one black shape: the men are gone and a pyramid stands there
Job: the word becomes the thing, and the point of the triangle is ready for the cut
Eye: the thin man's head, x 960 y 190, then down both sides
Size: wide, low, dead centre
Camera: fov 32, .75 m high, 6.2 m away; does not move at all, so that the cut fits
Sound: the showman's stick on a board at 14.9; a big laugh that starts at 16.3 and is cut off in the middle at 17.3
Light: canvas goes from .8 to 1.7 of its colour in .35 s from 15.9; everything in front falls to black but for a rim of light 6 px wide
Air: smoke lit from behind, so that the edge is soft and not cut out
Lens: ap 1, focus on them; bloom .3 th 1.1
Still: all five hold their breath for 1.2 s, because the shape has to be read; only the feathers and one foot move

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the five men | HERO, "a pyramid" | bodies in cloth, 2.9 m high together, base 1.6 m, roughness .95 | the same coats as in shot 3 | sun from behind only; **an edge round every body**, or they become a hill | breathing 4 mm; one boot swings 3 degrees over 1.1 s | silhouette, rim light, light change, forward scattering |
| the crowd | finishes the lower corners of the triangle: five bodies alone are a tower | twenty-six black heads and hats, .25 m, rising to the middle by 14 cm a head | bonnets, one child on a neck | none, black against the glow | the outer ones lean in 5 cm in .5 s on "calls" | procedural instancing, silhouette, parallax |
| the canvas | the light that makes the joke | sailcloth #E3D3AE, seams .6 m apart, roughness 1 | patched twice, rained on | the sun itself, a soft disc 1.2 m wide behind the thin man | brightens in .35 s | light change, volumetric light, emissive bloom |

## Shot 5 | line 5 | 4.3 s | Giza, 1818
Set: `giza`, cam=match (new)
Says: "the way into a real one"
Reads: a real pyramid, in the same place and shape as the pile of men, and at its foot one very small man walking up to a heap of fallen stone
Hits: on the cut 17.3 the men have turned to stone, and he, who filled a tent, is a dot; on "into" 20.0 the dot goes in among the stones of the pyramid and is gone
Job: from the biggest man in the room to the smallest thing in the picture, in one cut
Eye: the point of the pyramid where his head was, then down to the one thing that moves
Size: vast
Camera: fov 32, 1.7 m high, 420 m away; still for .6 s, then sinks in 2 percent; the point at x 960 y 190, the sides at 53 degrees, as in shot 4
Sound: dead stop at 17.3; .3 s of nothing; then wind over sand and, far away, one kite
Light: one winter sun, high, from the left and a little behind us; sky #B9C4C9 as bright as the canvas was
Air: thin haze #C9CCC4, density .0014, so the point is paler than the foot; a thread of dust at the foot
Lens: ap 0; ao=.6 aoR=8
Still: the pyramid, because nothing has ever moved it
Type: GIZA, EGYPT. 1818 on the plate at 17.7

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the second pyramid | HERO, "a real one" | limestone #CDBFA0, courses about .6 m high, every block its own tone within 8 percent, roughness .95; smooth cap #D8CDB2 on the top quarter with a torn lower edge | four thousand years: edges eaten, a dark band of fallen stone along the foot | sun from the left: left face bright, right edge drops to #7C7566 | still, because the joke is that it does not move; two cloud shadows cross it at 12 m a second | procedural instancing, bump mapping, soft shadows, volumetric fog |
| Belzoni, a dot | "he": the ruler | 1.99 m, 9 px high; dark coat, pale turban, roughness .95 | walks as he walks everywhere, long and slow | sun from the left; his shadow is longer than he is | walks 5 m to the right, .95 m a second, and is behind a block at 20.2 | silhouette, contact shadows |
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
| the slab | HERO, "a slab of granite" | Aswan granite #4A4744, roughness .22, clearcoat .3, 3 mm flecks of pink and black (`kind` granite, not `rough`); 1.83 by 1.52 m, .38 m thick, front dressed flat, lower edge broken by iron; build, bevelled edges: rounded box, 4 mm | bright chips 1 to 3 cm along the lower edge: the only fresh marks in the passage | lamp from low left, so its flat front shines like a dark mirror and the edge catches a line | up .16 m in two heaves, 25.1 to 27.5; each .35 s up, a 1 cm drop on to the stones, still | weight, Fresnel, bevelled edges, contact shadows |
| Belzoni's back | "he": he fills the corridor | black-brown wool coat #221F1E, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; cotton #CFC4AE, .34 m wide, nine soft rolls, roughness .92 | sand in every fold, a tear at the shoulder seam | lamp behind him: an edge down the left of his coat | leans aside in .7 s on "slab"; shoulders load .2 s before each heave | rim light, silhouette, anticipation, follow-through |
| two levers and a fist on each | "they lever it up" | iron bars #3A3836, 30 mm, 1.1 m long, metalness .9, roughness .45; two hands in one skin #7A4A30 | polished where they are held | lamp glints along them | bend 4 mm, go down .3 m in .35 s | metalness, weight, anisotropic reflections |
| three small stones | they hold the slab; they come back in 81 and 113 | granite chips, .10 to .16 m, roughness .8, in the grooves at both sides; build, physics: they settle 5 mm as the slab comes down on them | fresh faces | in the slab's shadow | pushed in .15 m in .4 s after each heave | contact shadows, physics |

## Shot 7 | lines 7-9 | 11.9 s | the granite passage, the gap
Set: `slab`, cam=gap (tried, drawn twice)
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
| his shoulders and arm | HERO, "There isn't room for him" | black-brown wool coat #221F1E, roughness .95, weave 1 mm, folds that run from the armpit and the elbow; the shoulder .56 m wide, the gap .36 m high | dust-grey across the back where the roof has rubbed him | black against the gap; candle edge along the sleeve and fingers | goes 9 cm in, .5 s, stops in one frame; the cloth and the turban's end run on for .2 s; one breath lifts his back 12 mm at 31.2 | weight, hit stop, follow-through, silhouette |
| the candle beyond | "somebody else goes in first, with a candle" | beeswax #E6D3A8, 22 mm thick, roughness .5; flame core #FFE2B0, edge #FFB45E, 24 mm tall, held in a thin hand we see to the wrist | burnt down a third, wax run down one side | it is the light | comes up 30.6 to 31.4 as if carried nearer; goes away from 32.3, sways 2 cm at each knee-step, a thread at 37, gone at 40.4 | practical light, emissive bloom, light change, chiaroscuro |
| his right hand | he reaches for it: what he cannot have | one skin, .23 m, #C98F6B, flat on the granite, roughness .5; build, subsurface scattering: in `clay.js` | the scar at the base of the thumb; nails broken by stone | candle from beyond: red light at the edges of the fingers | fingers spread 8 mm when the light starts to go, then lie down one after another | subsurface scattering, contact shadows, ambient motion |
| the slab's lower edge | it stops him | Aswan granite #4A4744, roughness .22, clearcoat .3, 3 mm flecks of pink and black (`kind` granite, not `rough`), chips 1 to 3 cm; build, bevelled edges: 4 mm | iron marks | candle from below runs along it: the brightest line in the picture after the flame | still, because it is the thing that does not give | bevelled edges, Fresnel, contact shadows |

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
| his knees | "the giant": cloth we saw in the gap | black-brown wool coat #221F1E, roughness .95, weave 1 mm, folds that run from the armpit and the elbow over wide cotton trousers #6E6656, roughness .95 | worn thin at the knees, grey with dust | lamp from the left | rise 3 mm with his breath every 3 s | contact shadows, ambient motion |
| the wall behind him | where he is | Aswan granite #4A4744, roughness .22, clearcoat .3, 3 mm flecks of pink and black (`kind` granite, not `rough`) | smooth where no man has touched it | a long soft streak of the lamp | the streak trembles with the flame, 2 to 4 times a second | Fresnel, roughness variation |


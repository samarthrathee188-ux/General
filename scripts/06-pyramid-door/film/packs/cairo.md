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


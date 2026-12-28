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


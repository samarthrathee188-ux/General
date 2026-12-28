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


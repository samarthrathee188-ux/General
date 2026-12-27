# Design: SALTED, the London street, 899.14 to 910.95 s

A test on one beat (`@ street city=london`, lines 342 to 344 of `scripts/02-diamond-hoax/film/salted.film.txt`). Not a film. Everything drawn here is a RECONSTRUCTION; the only facts are in D2.3.

- **Palette:** coal-fog black #0B1016 and fog grey #2A2A28, 65 percent; wet stone and brick #2A1F18, 22 percent; gaslight #FFB468, 9 percent; navy cloth #1C2C48 and Arnold's brown #6A4E30, 4 percent.
- **Accent:** gold #F2BE5C, on the coins in shot 2 and nowhere else. No red in this beat: the hat band is #1A1512, and the red awnings go to #24324A.
- **How the light changes:** the lamp shows them to him (1), shines on the money (2), is covered by a hand (3), and stays behind with him while they walk off into other people's light (4). I had only this beat, so the light plan for a whole film is not here.
- **What keeps returning:** one sailor's right hand. It takes the money palm up, swears palm out, and hangs shut as he walks away.
- **What no other film would have:** an oath of secrecy shown as a palm that puts out the street lamp.

## For the builder, before the shots

**When each word is said**, read off the finished narration by a speech recogniser, good to about a tenth of a second:

| word | s | word | s |
|---|---|---|---|
| two | 900.76 | swear | 905.70 |
| sailors | 901.42 to 901.86 | oath | 906.24 |
| pays | 902.74 | secrecy | 906.70 to 907.34 |
| five hundred | 903.26 | sends | 908.00 |
| each | 904.00 to 904.76 | one / another | 908.92 / 909.94 |

**Cuts:** 902.64, 905.07, 907.77. The second falls inside line 343. Take it from `s.line.caps[1][0]` and work `u` out again for each half, or the camera will jump. `snaps.py` will list that cut; that is expected.

**Five repairs that serve all four shots**
1. **The man who pays must be Arnold.** `street()` casts `["sailor","sailor2","jeweller"]` and puts a hat on the jeweller. Two seconds later the same man stands behind the counter as the jeweller. Make it `"arnold"`, with his own brown coat, hat and moustache.
2. **Say what people are made of.** Nobody in `cast.js` has a `kind`, so `dress()` gives skin, coats and hats the texture of rough stone. That is why the faces look like plaster. After `person()`: skin `kind:"skin"`; coat, vest, trousers and hat `kind:"cloth"`; hair `kind:"hair"`.
3. **Give the brick its texture back.** In London the facades carry an `emissiveMap` multiplied by 0. It lights nothing, and it makes `dress()` skip the walls. Remove it and set `kind:"rough"`.
4. **Put most windows to bed.** London `lit` .55 becomes .20, so the lamps and shops are the only lights.
5. **It has rained, and stopped.** `wet({y:.022,at:[0,-4],size:[9.4,26],rough:.30,puddles:.45,k:1})`, and call `flow(t)`. The road is cambered 2 cm, so at y 0 the wet would be under the stones. No rain in the air.

Positions are metres in the set. Lamps stand at x 4.95, z 2, -6, -14 on the right and x -4.95, z 6, -2, -10 on the left, flame at 3.39 m. I drew the blocking in a scratch copy of the set, so every camera, position and word time below has been seen working. **Not drawn yet, so check these by eye:** repairs 2 and 3; the lamp at z 2 turned down in shot 1; the far stack's own material, the tar and the finer weave in shot 2; the dark windows in shot 3; the painted windows, their light at 45 (I drew 26), the third sign and its swing in shot 4.

## Shot 1 | line 342 | 3.5 s | London street, night
Job: he finds two strangers, so for the first second we see only him, and then he uncovers them
Eye: the brown back walks away from us and leaves the eye on the two sailors, right of centre
Size: wide, sailors about a third of the frame high
Camera: fov 31 to 28, .62 m high; from [.25,.62,4.6] to [.45,.70,3.4], looking from [1.9,1.4,-5] to [2.25,1.25,-5]; lands on "sailors"
Sound: his boots on wet stone, six steps, getting further off; the last at 902.1; a low murmur of the city; one drip from an awning at 900.3
Light: the street lamp at z -6 is the key, #FFB468, over the sailors: SpotLight 22, angle .55, from [4.9,3.35,-5.8] to [3.4,.9,-5.7], with shadow; the nearer lamp at z 2 down to 4, so he starts dark and walks into their light; in the test his coat was the brightest cloth in the frame
Air: coal fog, density .062, amber within two metres of each lamp and blue-black between them, drifting left at .2 m a second
Lens: ap 3, focus 8.6 m; ao=.8 aoR=.35; ex 1.25; rays from the lamp k .2 r .2
Still: the walls and the left third, because that is where LONDON is written for these three seconds

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the two sailors | HERO, "two American sailors" | navy wool reefer coats #1C2C48 and #22344E, roughness .95; flat caps; one bearded, one not, so the pair never looks copied | weeks at sea: cap peaks worn shiny, roughness .35 | the lamp above and behind them on the right; it edges caps and shoulders and throws their shadows towards us | heads down at first; the bearded one looks up at 900.80 to 901.25, the other .15 s later; at [3.55,-4.7] turned 3.49 rad and [2.75,-5.35] turned 3.94 rad, facing him | silhouette, rim light, contact shadows, follow-through |
| Arnold's back | "he"; he leads the eye there and then gets out of the way | brown wool #6A4E30, roughness .95; felt hat #4E3A26 with a black band | the coat has sagged at the pockets; hem dark with wet for the lowest .1 m | dark at the start, then edged by the sailors' lamp from the right | walks 5.1 m in 3.0 s, from [1.75,1.2] to [1.35,-3.9], slowing over the last .5 s; settles into a stand with `blend()`; the bearded man is clear from 900.3, and the second comes out from behind him between 900.75 and 901.10, on "two" (drawn) | reveal, parallax, ease out |
| two sea bags | they tell us "sailor", just ashore, and give the men something of known size | white canvas #8E8672, roughness .95, .76 m tall, .31 m thick, neck tied with cord | grey at the bottom from being put down on decks and quays | lamp from the right; the brightest cloth in the frame | still, because they are heavy and have just been put down; at [3.95,-4.35] and [2.35,-5.75], leaning .1 rad | bump mapping, contact shadows |
| the road | it is London, and it has just rained | stone setts .19 m long, colour x .6 where wet, roughness .30 | worn hollow by wheels, so water lies in two long tracks | the lamp stretched down it towards us | the picture in the puddles trembles all through; his boots break it every .5 s | planar reflections, wet surface sheen, Fresnel |
| the dome | "London" in half a second, without a flag or a clock tower | flat dark stone #1C1E20, roughness 1 | soot, so no detail at all | none; it is darker than the sky glow behind it | still, because it is 52 m away and only a shape | silhouette, volumetric fog |

Hide the lamp at z -14 on the right: in the test it grew out of the second sailor's cap. Leave out: the shop signs and lit shop windows. Letters steal the eye, and they are saved for shot 4. Two passers-by at most, on the far left pavement, beyond z -8.

## Shot 2 | line 343, first half | 2.4 s | London street, night, two hands
Job: the money crosses, twice, and it is heavy
Eye: the gold in the nearer palm, just left of centre
Size: macro, the frame is 22 cm high
Camera: fov 20, 33 cm above the hands and 60 cm back; pushes 5 cm and lands on "each"
Sound: a short stack of coins put down at 903.30, and again, a little lower, at 904.10; the street falls to half as loud
Light: gas lamp from the upper right, SpotLight 4.5, angle .35, with shadow; one tiny warm light behind the near stack for the glint; moon down to .1
Air: none that we can see at this distance; the wet road behind is out of focus and dark
Lens: ap 5, maxBlur 13, focus on the near stack; ao=.9 aoR=.02; bloom .3; vig .7; ex 1.25
Still: the sleeves, because the two landings must be the only quick things

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| near stack of 25 coins | HERO, "five hundred dollars" | gold, metalness 1, colour #F2BE5C, roughness .30; coins 34 mm across, 2.1 mm thick at 2.4 mm steps, so 60 mm high; own envMap at .35, because the night sky at .10 turns gold black | carried in a pocket: no two quite in line, up to 1 mm out and 1.5 degrees off flat; rims rubbed bright, faces dull | the glint light, #FFD9A0 at .02 to .045 and no more, where the lid mirrors it into the lens | lands at 903.30; the top three coins slide 4 mm, .08 s late | metalness, image-based lighting, procedural instancing, follow-through, contact shadows |
| far stack | "each" | the same gold in its own material, envMap .12, because in the test its lid went white like silver | the same pocket | lamp only, and a little out of focus | lands at 904.10 | depth of field, metalness |
| the two palms | the hand we will see again; it was empty in the old shot | `hand60` with `sleeve` from `clasp.js`; skin #6E5040, roughness .55; darker than you expect, or skin and gold become one colour | rope work: tar in the finger joints, #2A1C14, and dull nails, roughness .6 | lamp from the upper right; the stack's shadow falls across the palm towards the wrist | each sinks 18 mm in .12 s under the weight and comes back 6 mm by .45 s; the fingers close from .14 to .34 in .4 s | weight, bump mapping, soft shadows |
| Arnold's right hand | he pays, and quickly, like a man dealing cards | cleaner skin #A87E5E, roughness .55; brown cuff and .02 m of shirt | nails kept short; ink on the first finger | lamp from the right, so its shadow reaches the palm before it does | in from the upper right at 902.85, lets go at 903.30, out by 903.66; back at 903.74, lets go at 904.10, gone by 904.50 | anticipation, ease out |
| navy sleeves | they say whose hands these are | wool #1C2C48, roughness .95; `cloth` weave is 4 mm a thread and looks like chain mail here: add a kind with f 16 and a third of the height | cuff edges frayed | lamp along the top edge only | still, because the elbows are braced against the weight | sheen, bump mapping |

How to turn the hands: screen right is [.80,0,-.60], towards the lens is [.60,0,.80], centre O is [3.3,1.02,1.2]. A palm facing up with fingers F and up U is the basis X = -U, Y = -F, Z = X x Y. In those screen axes (right, up, near): near wrist [-.155,0,.03], far wrist [-.055,.012,-.115], near coins [-.068,.020,.028], far coins [.032,.032,-.115], glint [-.13,.255,-.37], camera [.02,.33,.60], look [-.045,.022,-.03].

Coins are a choice, not a fact: D2.3 says $500 each and does not say in what form. Twenty-five $20 pieces make $500 and weigh about .84 kg, which is why the palms sink ([33.4 g and 34 mm a coin](https://www.pcgs.com/coinfacts/coin/1870-20/8957)). Do not write a name, face or date on them.

## Shot 3 | line 343, second half | 2.7 s | London street, night, under the lamp
Job: the oath and the secret are one gesture: he raises his hand and the light goes out
Eye: the lamp first, alone; then the palm that covers it, in the same place, a little right of centre
Size: medium, but the hand is half the frame high
Camera: fov 25 to 24, 1.31 m high, looking up at the hand from .95 m; pushes 6 cm; lands on "secrecy"
Sound: cloth at 905.40; at 905.88 the city stops and only the hiss of the gas is left; nothing at all on "secrecy"
Light: the lamp at z -6 is the key and stands exactly behind the palm; nothing lights the palm from the front; the lamps on our side of the street down to 2
Air: warm fog round the lamp, but thin: the halo sprites go from .5 to .12
Lens: ap 6, focus 1.0 m, on the palm; ao=.6; ex 1.15; bloom .4; rays from the lamp k .06 r .2 and never above .1: at .3 they drowned the hand in the test
Still: his shoulders and the houses, because a man who is watching does not move

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the raised right hand | HERO, "swear", and then "secrecy" | `hand60` on the bearded sailor's right hand, turned -1.45 rad so the palm faces us, thumb to our right; skin #B98F6C, roughness .60, which the backlight turns almost black | the same tar-stained hand that took the coins | lamp from behind only: two blades of light between the fingers and a thin warm edge | gathers .1 s at the hip, rises from 905.36, covers the lamp at 905.88 and stays; fingers spread .16, trembling 2 mm | silhouette, chiaroscuro, anticipation, ease out |
| the street lamp | the only light, so we feel it go | flame colour #FFC27A x 2.6, .30 m wide, iron frame with roughness .5 | one pane sooty on the lee side | it is the light, seen from below on the right | flickers 5 percent; from 905.70 to 905.90 the frame darkens as it is covered | practical light, light change, emissive bloom |
| Arnold's head, from behind | he makes them do it, and he is afraid of being seen | felt hat #4E3A26, roughness .92, `kind:"cloth"`, or the brim sparkles; neck in shadow, no fill | brim bent where he holds it | lamp from the right: one edge of the brim and the line of his cheek | still until "secrecy"; then he looks over his shoulder, -.10 to -.50 rad, 906.72 to 907.12; no further, or we see a doll's face | rim light, depth of field |
| the second sailor's hand | there were two of them | the same hand at 2.1 m, skin #B98F6C, roughness .60 | thinner, sleeve too long | lamp from behind | rises .14 s after the first, from 905.50, low between the hat and the first hand | follow-through, depth of field |
| the brick house behind | it makes the lamp bright by being dark | soot-brown brick #3E342C, roughness .9 | eighty winters of coal smoke | falls off within two metres of the lamp | still, because the hand is everything; the two big windows on the right must be dark, they were the second brightest thing in the test | bump mapping, volumetric fog |

Where things are, with H the point [2.60,-3.30] under the hand, "far" pointing from H to the lamp, "right" the screen's right, and the last number height or feet: hand joint [right -.020, far 0, 1.655 m]; bearded sailor's feet [.50, .26]; second sailor's feet [.12, 1.35] and hand [-.21, 1.15, 1.74 m]; Arnold's feet [-.35, -.06], turned .45 off facing them; camera [-.03, -.95, 1.31 m] to [-.03, -.89, 1.33 m]; look [-.07, 0, 1.715 m].

## Shot 4 | line 344 | 3.2 s | London street, night, the row of shops
Job: they go and he does not; the risk walks away from him into other people's light
Eye: the two navy backs, a little right of centre, then the row of signs beyond them
Size: wide
Camera: fov 34, .50 m high; draws back .4 m from [.1,.50,3.8] to [.05,.60,4.2], looking at [1.5,1.58,-6]; ends on "another"
Sound: two pairs of boots, out of step, going away; the step that lands in the window's light is a little louder, at 909.10 and 910.05; a shop bell at 910.80, which carries over the cut into the jeweller's
Light: the shop windows on the right, warm, low, across the pavement; the lamps near Arnold down to 3, so he is a shape
Air: the same coal fog, thinner, density .045, so that the third sign can just be guessed
Lens: ap 2.5, focus 10 m; ao=.8 aoR=.35; ex 1.3
Still: Arnold, because he never goes into a shop himself; that is what he paid for

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the two sailors, together | HERO, "he sends them out" | navy wool #1C2C48, roughness .95, sheen .4 so window light catches the shoulder | sea bags gone, right hands shut in fists | crossing one window's light, from the right, first the bearded one and then the other | 1.5 m a second: the first from [2.5,-4.6], in the light at 909.10 on "one"; the second from [1.35,-3.2], in it at 910.05 on "another" | silhouette, sheen, light change |
| the shop windows | "jeweller"; today they are flat orange cards | build: interior mapping, painted: gas jet at the top, hot at #FFD9A0, falling to #7A4A20 at the sill; two shelves with 20 small dark stands and cards; a blind a third of the way down; glass roughness .1 | a thumb-smeared pane, dust on the lower shelf | they are the light: a SpotLight of 45 behind each, thrown out across the pavement, target 4.8 m into the road | the gas jet flickers 4 percent, each at its own speed | interior mapping, practical light, planar reflections |
| the hanging signs | "one jeweller after another": the same word three times, smaller each time | black boards 1.45 m by .46 m, roughness .5, the word JEWELLER in worn gilt #D8B070; no shop names, we have none | three different painters: serif, block, italic; one hangs 3 degrees off level | lamp from the left in front; the gilt glows at .12 so that it can be read | the nearest swings 1 degree, once every 2.4 s | parallax, volumetric fog, roughness variation |
| Arnold, from behind | the man who stays outside | brown wool #6A4E30, roughness .95, almost black here | coat pockets flat now, where the coins were | a thin edge from the lamp on his left | still, because he is waiting; his head follows them, -.5 to .35 rad over 1.4 s | rim light, silhouette |
| the wet road | the shops' light reaches us before we reach them | the setts of shot 1, roughness .30 | the same two wheel tracks | three bars of window light laid down it, towards us | the bars break for .3 s as the boots cross them, at 909.10 and 910.05 | planar reflections, wet surface sheen |

Signs hang at x 5.75, 2.75 m up, at z -5.45, -11.7 and -19.0. The window lights stand at [7.05,1.9,-6.6] and [7.05,1.9,-13.0].

Both men are at one counter when the next beat opens, so they leave together. I tried them on opposite pavements first. It was a tidy picture and it broke the story.

## What has to be made
Small, and in this order: the five repairs; the coins; the money hands (`sleeve` and `hand60`, as in `clasp.js`); real hands on the two sailors; the sea bags; three signs; the painted shop windows; a finer cloth weave. The only new technique is the painted window.

**Refused:** Big Ben and a fog horn; a handshake; hands on a Bible (no source says so); three men in a row facing each other, which is what we have now; a map of London with pins.

**Cost, measured on the scratch version at 1920 wide:** 1.6 to 1.95 s a frame against 1.3 to 1.4 for the old set, almost all of it the reflecting road. About 9 minutes for these 283 frames with one process. Leave `shutter` off.

**Draw first:** shot 3 at **906.40 s**. If the hand does not read as a hand at 320 pixels wide, or if the lamp is not between its fingers, stop and fix that before anything else. Then 904.90, then 909.10.

## Rules used

rule or skill | shot | what it changed
---|---|---
Rulebook V8, show the noun while it is said | 1, 3 | the sailors are in the shot that names them, and the hand goes up on "swear"; today it goes up on "another", four seconds late
Rulebook V10, do not say it twice | 3 | the picture adds the light going out, which the line does not say
Rulebook V1 and V2, movement leads the eye | 1 | Arnold's walk carries the eye to the sailors and then uncovers them
Rulebook V3, the eye stays where it was | 2, 3, 4 | the sailors stand where the palm was; into shots 2 and 3 the eye has to move about a seventh of the frame, so nothing happens there for the first .6 s and .8 s
Rulebook V6 and V9, one accent, nothing without a word | 1, 2 | no red, no lit signs until shot 4; gold only on the coins
Rulebook section 3, question 6, what touches it | 2 | palms that sink, and a shadow under every stack
object-reasoning, identity before decoration | 1 | sea bags, the thing that says sailor from behind
object-reasoning, trace the chain from body to part | 2, 3 | every hand has a cuff and a sleeve and comes from somewhere
blender-pbr-materials, metal and coating | 2 | metalness 1 on coins and nothing else; skin darkened until gold stands apart
blender-lighting-lookdev, slide the light until the reflection falls where you want | 2 | the glint sits on the mirror line between lens and lid
animation-principles, weight, anticipation, stagger | 2, 3 | the 18 mm dip, the late coins, the second hand .14 s behind the first
shot-composition, one focal point, one camera move | all | wide, macro, medium, wide, and one slow move in each
director, the light moves with the story | 3, 4 | the lamp is covered, then left behind
craft library, "a look away is worth more than a gesture" | 3 | Arnold's glance on "secrecy"
craft library, "no shot may be a card" | 4 | windows with something in them

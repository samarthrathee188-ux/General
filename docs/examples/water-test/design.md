# Design: Mariana Trench, the TNT over the side, 121.68 to 131.75 s

A test on one line of the finished film (`throw` in `scripts/04-mariana-trench/film/milk.film.txt`). Built in `studio/scene3d/film/blast.js` on the new sea in `water.js`. Everything drawn is a RECONSTRUCTION; the fact is W3: lit blocks of TNT, thrown overboard, echo timed with stopwatches. How big the blocks were is not in our sources, so nothing on screen says.

- **Palette:** deep sea blue #03253B and its crests #0E7C80, 55 percent; sky #1B4F92 to #C9DCE4, 30; haze-grey steel #8C9AA3, 10; white water, 5.
- **Accent:** fire #FFB45A, on the match and the fuse and nowhere else.
- **How the light changes:** one hard sun from the left all through; the fuse is the only second light; the blast puts out the horizon.
- **What keeps returning:** the empty sea, before and after.
- **What no other film would have:** they are frightened of an echo. The bang is only the question.

**What a real one does** ([sequence](https://en.wikipedia.org/wiki/Underwater_explosion), read as summaries): the surface goes white and domes, a hollow column breaks through it and tears into jets, it all falls back, and mist runs outward along the sea. **How studios build white water:** in layers that behave differently, sea, foam, spray, mist ([Weta](https://www.wetafx.co.nz/assets/Uploads/PDFs/2023-Pahi-A-unified-water-pipeline-and-toolset.pdf), summary). **The block:** olive board, metal ends, yellow letters ([Army manual](https://operatormanuals.tpub.com/TM-9-1375-213-12/TM-9-1375-213-120034.htm)).

## Shot 1 | line 53, "can't reach that far" | 2.4 s | open sea, noon
Job: the sea is too big for the ship's machine
Eye: the man's back, then out past him to the horizon
Size: wide
Camera: fov 40 to 38, 2.05 m high, behind the rail; pushes .7 m
Sound: wind and water, the walking bass
Light: sun from the left, 30 degrees up, hard; sky fills the shadows blue
Air: haze that swallows the horizon at 2 km
Lens: ap .6, focus 4 m; ao=.8 aoR=.25
Still: the ship, because the sea is the thing that moves

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the sea | HERO, "that far" | water, deep #03253B, crests #0E7C80; big waves 1.5 m high in a 10 m/s wind | nobody; wind has combed it one way | sky mirrored at flat angles, sun through the crests from the left | four bands of waves, 311 m down to 3 cm, each at its own speed, 0.1 to 20 s | ocean spectrum, Fresnel, whitecaps |
| the thrower | "they" | blue work shirt #8390A0, roughness .95, white cap | shirt faded at the shoulders by washing | sun on the left shoulder, blue shade on the right | shifts his weight every 4 s, looks up from the block at 1.1 s | sheen, contact shadows |
| the block | what he is about to throw | olive board #50543A, .178 m long, tin ends roughness .36 | scuffed corners from the crate | sun from the left, so its long side is dark | carried in the hand, 1 cm up and down | bump mapping, metalness |

## Shot 2 | line 53, "lighting blocks of TNT" | 2.4 s | open sea, at the rail
Job: it catches, and it cannot be put out
Eye: the end of the fuse
Size: macro
Camera: fov 34 to 32, .30 m above the hands; pushes 5 cm
Sound: a match at .12 s; the hiss starts at .78 s, on "lighting"
Light: sun from the left; the fuse, #FFB65C, on the fingers
Air: a thread of smoke, bending down the wind
Lens: ap 5, focus on the fuse; the sea soft behind; ao=.7 aoR=.03
Still: the left hand, because he has done this for two days

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the fuse end | HERO, "lighting" | black cord 5 mm thick, a core brighter than white | burnt back as we watch | it is the light | sparks live .16 to .32 s, 90 at once, and fall | spark streaks, practical light, emissive bloom |
| the block | "TNT" | olive board #50543A, roughness .58, tin ends; build: scuffs and a worn yellow stencil painted into the label | handled, scratched, one corner dark | sun along the top, side in shade so the letters read twice | breathes 2 mm | PBR materials, surface imperfections |
| the match hand | brings the fire, then leaves | skin #C39A7A, roughness .52, wood stick 5 cm | chapped knuckles | flame from in front | in over .6 s, holds, gone by 1.75 s | anticipation, ease out |
| smoke | the fuse is alive | soft white, 7 cm across at the top | the wind | sun from the left | rises 17 cm in a second, curls twice | volumetric smoke |

## Shot 3 | line 53, "throwing them over the side" | 2.1 s | open sea, behind the thrower
Job: it leaves his hand on the word, and we wait for it
Eye: the spark, up, over, and down to the water
Size: medium
Camera: fov 42 to 39, 1.95 m high; tips down after it
Sound: a whoosh on "throwing"; the hiss thins with distance; a small hard splash at 1.6 s
Light: as shot 1
Air: a short arc of smoke that the wind takes
Lens: focus pulls from 2.6 m to 10 m; ap 1.2
Still: the rail, because it is the edge of safety

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the block in flight | HERO, "throwing" | as shot 2, .178 m | lit, and scorched at the fuse end | its own fuse, and the sun from the left | leaves at .16 s, 3.6 m/s up, falls as things fall, lands at 1.60 s; turns 1.4 times a second | weight, spark streaks, ease out |
| the thrower | the arm we follow | blue shirt #8390A0, roughness .95 | faded, as in shot 1 | sun from the left | winds back .45 s, throws, then leans on the rail to look | anticipation, follow-through |
| the entry | a promise | white water 1.5 m high, drops 7 mm | nobody yet | sun from the left | up in .2 s, down by .9 s | whitewater layers, whitecaps |

## Shot 4 | line 53, "the seconds until the echo" | 3.2 s | open sea, from the water
Job: we wait half a second too long, and then the sea stands up
Eye: the last ripple; then the column
Size: vast
Camera: fov 44, 1.55 m above the waves and 16 m away; tilts up with the water; shakes for .6 s
Sound: the bass stops; nothing for .4 s; the thud comes through the hull first, then the roar, then rain
Light: we have crossed to the other side, so the sun is on the right and a little behind us: the column is white on the right and pale blue on the left
Air: mist that stays after the water has gone
Lens: ap 0, everything sharp; ex .90
Still: the ship, because it is the ruler we measure the column with

| object | why | made of | used by | light on it | moves | words |
|---|---|---|---|---|---|---|
| the column | HERO, the question they are asking the sea floor | water in five layers: 150 jets, a white body, 15,000 single drops of 7 to 33 mm, mist, a surge along the sea | nobody could; it lasts four seconds | sun from the right; shadow pale blue, never grey | dome at .03 s, through it at .05, 11 m at 1.3 s, falling by 1.5, down by 3 | whitewater layers, self-shadowing, motion blur |
| the sea round it | it must be the same water | foam in rings and lace, blown water #338F94, foam roughness 1 | the blast has beaten it | shadow of the column lies on it to the left | white at once, a ring outward at 3 m/s, foam 5.5 m across after 2 s | whitecaps, ocean spectrum |
| the ship | the ruler | haze grey #8C9AA3, roughness .95, black below the waterline; build: plates, welds and rust runs painted into the hull | years of salt | sun from the right along the plates | still, because it weighs a thousand tons and has no reason to hurry | patina |
| four men | they knew | blue shirts, 1.75 m tall | hands over their ears | sun from the right | duck and rock back .1 s after the bang | silhouette, follow-through |

Draw first: shot 4 at 129.8 s.

## Rules used

rule or skill | shot | what it changed
---|---|---
Rulebook V8, show the noun while it is said | 2, 3 | in the finished film the block flies on "sounder" and bursts on "lighting"; now each lands on its own word
Rulebook section 2, the order that works | all | the sea first, then the column, then the ship, then light
Rulebook question 3, how big, next to what | 4 | the camera leaves the ship, so the men can be the ruler
object-reasoning, how it is built | 4 | a burst is five kinds of water, not one kind of ball
blender-pbr-materials | 2 | tin, board and skin each with their own roughness
animation-principles, anticipation | 4 | half a second of nothing before the bang

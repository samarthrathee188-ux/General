# Production prompt: He Found the Pyramid's Door. He Couldn't Fit

Script: `e194e3e6b5fd` (judged SHIP; 16:21 with the real voice). **The script is final. No spoken line, `[hold]` or on-screen word may change.** Section 4, on writing the script, is left out for that reason.

For `visual-director`, `sound-director` and `film-builder`. Read `script.md` first, with its `>` notes. This document does not repeat them. It says what each picture has to do to the viewer, on which word, where the traps are, and in what order to work.

- **Line numbers** here are the spoken lines, 1 to 197: `python studio/storygate.py 06-pyramid-door --lines`. `review.md` counts the lines of the file: its 258 is our 107, 268 is 112, 354 is 146, 385 is 160.
- **Times** come from the finished recording (v7, `timing.json`). A time after a word, like *candle* 0:34.4, is when the voice starts that word, read off by a speech recogniser and good to about .15 s. All of them are in `words.json` beside that `timing.json`. If the voice is recorded again, take them again.
- `{N49}` is a row in `sources.md`. No id, no fact. Scenery is ours and is labelled RECONSTRUCTION.

**What the owner asked for, and it outranks every other wish here:** animation without errors or glitches, where picture, word and sound match and hit the first time. We have failed at exactly that before: the voice said five hundred dollars and we saw gold coins; an oath of secrecy was a man lifting his hand in front of a lamp.

---

## 0. Seven laws for every shot

**1. Light is credit.** This is the idea that holds the pictures together, and no other film on this shelf has it. *You are only first if somebody writes you down*, so in this film a face gets light only when somebody has written the man down. Before that he is a back, a hand, a shape against something bright. When credit passes from one man to another, the light passes, and it moves a beat before the words. At the end the giant is lit by somebody else's candle.

**2. The word and the thing arrive together.** What a line names is on the screen from .1 s before its word to .3 s after it, and it is the brightest or the only moving thing at that moment. Where the voice marks lean on a word (`*word*`), something changes on it, for good.

**3. Pictures that return are the same picture.** Twelve frames come back (section 7.3), and the film argues with them: the second time, one thing is different, and that thing is the point. So the same camera, the same light and the same poses, to the pixel, except for the one change.

**4. Always say whose account it is.** Top right, under RECONSTRUCTION. The table is in section 8. The script wants that word to be *readable*, and at 19 px in our first two films it is not on a phone: 30 px for both lines, at 85% white.

**5. The empty name plate.** Names arrive on our usual plate: a red bar, then the words. In line 9, on *name* 0:39.1, the plate opens for the man with the candle and **stays empty** for a second. It does so once more in line 145. In line 192 the same plate, in the same place, says ARGIAN. It has to look meant, never like a caption that failed to load: draw the plate as a finished dark slip with a thin light edge, 420 px wide, and let it close as the far light goes out. It is a test. If one stranger says that a word is missing by mistake, take the first two away and keep the third.

**6. No fades to black between chapters.** `film.js` dips to black at every chapter change unless the beat says `in=0`. **Write `in=0` on all of them, the first one too:** the script joins its chapters by hard cuts and matches (section 7.4), and frame 0 is a full picture. No frame is empty and black except the last.

**7. On the north side, east is on the left.** We stand in the north and look south, at the second pyramid and at the Great one. So the door is to the **left** of the middle, the arrow EAST points **left**, morning light comes from the left and evening light from the right. The print of 1819 agrees: its first holes are in the middle and the true door to the left of them {C11}. One picture the other way round and the best trick in the film is false.

---

## 1. The film in three lines

- **Promised:** a man finds the door of a pyramid that nobody could open, and he is too big to go through it.
- **Felt:** delight, then the sting of being left out, then the discomfort of seeing him do it to somebody else, and at the end gladness, because a name turns up after all.
- **Said to a friend:** "He used to carry people round a fair for sixpence and call it a pyramid. Then he opened a real one and couldn't fit. A workman on sixpence a day went in first, and his book doesn't say who."

---

## 2. Title and thumbnail

From the picked lead, Lead 1 in `leads.md`. `package-architect` makes the final ones; these are here so that the film shoots its own thumbnail.

1. **He Found the Pyramid's Door. He Couldn't Fit** (44 letters). The working title. The film keeps it at 0:29.1 and pays it in full at 6:46.4.
2. **He Opened a Pyramid in 1818. Someone Thinner Went In First** (58). Puts the other man in the title and takes out what one stranger heard as a joke about weight.
3. **He Opened a Pyramid. Another Man's Name Was on the Wall** (55). From Lead 3. Never "signed": nobody says who wrote it {N60}.

**Do not go near:** orange stone, blue scanning light, arrows, an open mouth. The shelf is full of them. Ours is grey limestone, a dark back, one warm gap.

| | Subject | Colour | Words on it | At 190 px |
|---|---|---|---|---|
| **A, first choice** | From key shot 2. From behind, his shoulders fill a stone passage. Under the hanging slab, low on the right, a candle burns on the far side | Stone `#4A4744`, his coat almost black, the gap `#FFB45E`: one warm shape, about 4% of the picture | GIZA, 1818 | A huge dark back, and a slit of light he cannot reach |
| **B** | From key shot 5. Seen from inside: the giant's face, low in the gap, lit by a candle in a thin hand near the lens | Black, amber skin | GIZA, 1818 | A big face under a stone, and a thin hand that is not his |
| **C** | The two-walls corner (124). His framed line on the left wall, the Arabic on the right, his shadow falling across both | Pale plaster `#C9B79A`, black letters | ALREADY OPENED | Two writings, one shadow |

---

## 3. Spine

Pay the title by the middle, then carry on with the question it leaves: so who did go in?

| Time | Chapter | What happens | Opened | Closed | The viewer feels | Ids |
|---|---|---|---|---|---|---|
| 0:00 | The giant | A fair, a heap of men, a pyramid, a gap. Somebody else goes in | who, why | the title's promise | delight, then a jolt | T1 T2 N41 N48 N49 N50 |
| 0:46 | Other people's names | His finds are in the papers under other men's names | | | the sting of being left out | N1 N2 N3 F2 N83 S4 S5 |
| 1:27 | The shade of a stone | £20,000 and gunpowder against less than £200 | blast | | small, then amused | N4 to N9 N19 N12 N13 |
| 2:07 | A little private business | He slips away from his boss and gets a permit | boss | | in on a secret | S1 S3 N10 N16 N17 N18 |
| 2:47 | Sixpence | A week of hatchets, a shout, and only an old break-in | door, robbers | | hope, then a dropped stomach | Q3 N20 N21 N22 Q4 to Q6 N27 C3 C6 |
| 3:48 | The hole | A stone comes down on a man. He lives | alive | alive | fear | N27 to N30 |
| 4:23 | Hello | A pistol shot, and all Cairo knows | | | laughter | N31 N32 N33 |
| 4:43 | Next door | The other pyramid shows him where to look. Noon, 2 March: the door | | door, blast | a click, then triumph | N34 to N36 P7 N38 N40 N41 |
| 5:49 | Nothing beyond this | The slab, the straw, no room for him. **Five seconds of quiet** | slab | | unfairness, held breath | N42 to N49 F1 T3 T5 A8 A12 |
| 7:13 | Two or three paces | The empty room, the coffin that could not have come in | king, coffin | slab, coffin | wonder, a puzzle solved | N50 to N57 P1 to P5 A10 |
| 8:21 | The wall | **The big turn, 8:47.7:** somebody opened it long before him | | robbers | the floor goes | N58 to N60 N79 V4 Q11 Q18 |
| 9:17 | His own pen | He writes the other man down, and Salt writes him down | names | boss | respect, then a grin | N61 N80 Q11 S3 Q13 F9 V1 G3 G8 |
| 10:14 | The king | The king is an ox | | king | comedy | N65 Q10 F11 to F14 |
| 10:54 | Two walls | The older name goes. His stays | | names | loss | J1 to J3 V1 to V3 G3 N61 |
| 11:26 | The page about the slab | "An Arab then entered with a candle" | | why | recognition, not comfortable | N49 N61 N65 N76 Q12 |
| 11:51 | The hole in the sand | It has happened before, and the book says "we" | before | before | glee, then anger in one word | N94 N95 E1 E4 E5 E11 E12 E18 K1 K5 to K8 E10 |
| 13:16 | The third man in the room | There was an interpreter all the time. Can we trust him? | trust | trust | a laugh with an edge, then doubt | A1 A4 to A9 A14 A17 to A23 N71 N102 M4 S13 |
| 15:32 | The candle | His name was Argian. Or it was only what they called him | | who | gladness, and a small sharp surprise | N49 A6 A7 A9 T2 |

- **Midpoint reversal:** 6:46.4 to 7:11.6. Until now he has beaten everybody. Now a man without a name goes ahead of him, and the film changes from *will he get in?* to *who gets written down?*
- **The planted object is a sixpence.** The price of a ride (0:05.8), a digger's day (2:55.2), and all that we know about the first man's place in the world (15:41.2). The second planted thing is the tall thin man on his back (0:12.0): he comes back without a word at 16:06.7 to 16:08.2.
- **The largest silence** is five seconds, 7:01.7 to 7:06.7.

---
## 5. World

**The look: a pale country and one warm flame.** Film one was orange desert and film two was black water. This one is grey-white limestone under a winter sky, and inside it a single candle. Our rivals paint Egypt orange, so ours is not. Amber `#FFB45E` is for a real flame and nothing else, so that the eye runs to it. Red granite `#8E4A3A` belongs to the coffin alone, until the ox. Lacquer red `#D81E28` is only on our name plates.

**How the light tells the story:** full day while he digs, less and less of it in the passage, candles only from 6:14.7 to 10:14.1, comic brightness for the ox, one night in the sand, lamplight for the witnesses, and at the end a candle that leaves.

What each place must achieve. Objects, lights and lenses are `visual-director`'s.

| Place | Lines | Must do | Light you can point at | Colours | Near / middle / far | Moves by itself |
|---|---|---|---|---|---|---|
| **The fair,** a booth, 1803 {T1 T2} | 1 to 4, after 194 | Warm, packed, cheap. He is the biggest thing in it | Sun through canvas, **behind** him | Canvas `#E3D3AE`, dark wood, white feathers | Heads and bonnets, black, out of focus / the giant / glowing canvas with the shadows of people outside | Canvas breathing, a feather, heads turning |
| **Giza, outside** | 5, 21 to 23, 27, 36 to 47, 58 to 76, 123, 174, 182, 183 | The size of the thing. He is always a small man at a big wall | One sun. North side: left in the morning, right in the evening. At noon, high behind the pyramid, so short shadows fall **towards us** | Limestone `#CDBFA0`, shade `#7C7566`, sky `#B9C4C9`, sand `#C6B38A` | A fallen block with a chisel mark / men on the heap / the face going up out of frame | Dust off the hatchets, robes, a kite far up |
| **The break-in** {N26 to N28} | 46, 47, 49 to 57, 112 | Violence, long ago. Rough, wrong, held up by luck | Evening light behind us; inside, one lamp | Broken stone `#8F846F`, lamp | Hacked edge / men bent double / black | Grit trickling, the lamp |
| **The granite passage and the slab** {N42 to N48 C11} | 6 to 9, 77 to 92, 113, 162, 163, 171, 175, 187, 192 to 197 | Beautiful work, and no room. The opposite of the break-in | Day behind us as a dot, then his lamp, then the candle beyond | Dark granite `#4A4744`, polished "as smooth as glass" {D1}, so the flame runs along the walls | His back / the slab / a slit of light | Flame, breath, dust in the slit |
| **The shaft and the white passage** {N51 N52} | 94 | The one beautiful thing in there | Wax candles in his fist | Salt white `#E9E6DC`, blue-grey shadow | Crystals close to the lens / his shoulder / dark | Glitter that travels with the flame |
| **The room** {N53 to N58} 46 by 16 feet, 23 feet 6 high | 95 to 98, 104 to 117, 121 to 127, 134 to 138 | Large, plain, already used | Candles, held. The ceiling stays dark | Pale plaster `#C9B79A`, sunk red granite | Floor stones pulled up {N82} / coffin / the west wall | Flames, wax, his shadow on the ceiling |
| **Cairo rooms** | 11 to 17, 19, 24 to 26, 35, 119, 120, 164 to 169 | Not London. Whitewash, a low bench round the wall, a wooden lattice | Day: the lattice throws small squares. Night: one lamp | Whitewash `#D8CFBC`, lattice `#4B3220`, one blue cushion | Lamp or shoulder / the men / the lattice | Lattice light sliding, a flame, a string of beads |
| **The Nile and boats** | 18, 28 to 32, 161 | Wide, slow, far from Giza | Low sun on the water | Water `#6E8F8C`, mud `#8B7355`, one white sail | Reeds or rail / boat / the other bank | Water, sail, reeds |
| **The hole in the sand** {N100 K5 to K8} | 147 to 156 | Only a slope, a cliff and a hole that leaks sand. No giant heads | Last light; then candles stuck in the sand; then dawn | Night sand `#6D6250`, sky `#1B2433` | Candles / men / the top corner of a stone door | Sand running back into the hole, always |
| **The table of books** | 48, 50, 140 to 146, 154, 155, 157, 172, 177 to 181, 185, 186, 188, 190, 191 | Where the last third is fought out. Two books, side by side, like two men | One candle, moved by a hand we do not see | Paper `#E9DFC8`, dark wood | A pen / the page / darkness | The flame, a page that will not lie flat |
| **London** | 130 to 132, 158 to 160, 178 | Three small rooms: only hands, a table, a window with rain | A grey window | Slate blue `#4A5560` | Object / hands / window | Rain on the glass |

**Flashes** (15, 84, 96, 173, 180) last one to five seconds. Each is **one object, one colour, in the middle**: a desk in the snow with a man in furs from behind; an iron frame with eleven people; a stone box standing on a floor; a board under a tree; a hole in a rock. Give each that one thing and no more work.

**A trap in the script's own note at 126.** It says "daylight", and that room is deep inside a pyramid and has none. Read it as *brightness*: a dozen candles stuck along the coffin's edge and dust in the air, so that the comedy starts. The real daylight begins with the tray of bones.

**Rulers.** The passage is 1.22 m high and 1.07 m wide {N42}. The slab is 1.83 m by 1.52 m and .38 m thick {N45 N47}. **The gap under it is .20 m when he finds it {N45}, .36 m for the workman, .47 m for him,** and never more. Belzoni is 1.99 m {T3}. Keep these numbers in one place in the code, and take every drawing of that gap from it.

---

## 6. People

**What our figures cannot do yet, seen in the first two films:** men in coats look like wooden dolls, two men have one head, fingers close up are sausages with seams. This film has robes, which hide the joints and help, and many hands, which do not. So the hands come first in the build (section 11).

**The rule of faces** follows from law 1. Faces with working eyes: **Belzoni, Salt, the deputy, Athanasi, Finati, Argian.** Nobody else, except the crew at 151, whom the script wants to see shouting: mouths and beards lit from below, no one man held. At the fair the canvas behind him keeps the giant's face dark until line 17 gives him one.

| Who | You know him in black by | Clothes, from the sources | One habit | Eyes and brows | Walk | Face from |
|---|---|---|---|---|---|---|
| **Giovanni Belzoni** | Height, and a head slightly small for the shoulders. In Egypt a huge pale turban and a beard to the chest | The portrait in `pages.md`, 6: dark coat, pale shirt. "Turkish dress", "a long beard" {F1}. At the fair "Oriental dress" and white feathers {T3}; nobody says whether he had the beard then, so keep his chin dark | Puts his whole palm on a stone before he looks at it. Ducks, even where he need not | Heavy, half-closed lids, as in the portrait. They do not open wide until the wall (110). One brow lifts 4 mm when he is vexed | Long and slow, .95 m a second | 1:09 |
| **Henry Salt** | Narrow, upright, a high collar | European gentleman's coat, dark blue. Our choice | Squares the edges of whatever paper is in front of him | Quick to the paper, slow to the man | Hardly walks | 1:19 |
| **The deputy** | A wide seated triangle | Robes, a large turban | Turns a string of beads | Bored, until the word *ploughed* | Never gets up | 2:37 |
| **Giovanni d'Athanasi** | Small and slight {A21}: up to Belzoni's chest | Greek, a short jacket, a felt cap. Our choice. Bare to the waist at the slab {A8 A9} | Looks at one man's mouth, then at the other's | One brow always a little up. Pleased with himself | Quick, short steps | 13:30 |
| **Giovanni Finati** | Lean, a turban, always a little apart from the others | A silk waistcoat {K14}; "rich Turkish dress" {E16} | Waits, and then does it | Amused | Not at all: he lies down | 13:05 |
| **Argian** | A long thin line with elbows, folded into a passage that is too low | A short cotton tunic. Our choice | Shields the flame with his palm, so that his fingers glow | Calm. He looks at the room, not at us | Unfolds | 15:54 |
| **The workmen,** and four who are near us | Skullcaps, cotton tunics tied at the hips, hatchets | Nothing in the sources. Plain, clean, mended | Each swings in his own time | None: backs, necks, forearms | Loaded and unloaded | never |
| **The children** | Half his height, a basket on the head | the same | Do not look up | None | A short trot | never |
| **Everybody else** (French scholars, a crew with swords, two captains, a clerk, an officer, a surgeon, an expert, a copyist, a traveller, men with a chain) | Hats, sleeves and what they hold | Period | One each | None | | never. The Italian is a hat and a bag |

**Dignity.** The workman is not a mystery and not a joke. When we meet him he is a tall man at work, with a candle, who has seen something fine. Nobody's size is funny once we are inside the pyramid.

**No two heads alike.** Change the skull, the nose and the beard, and not only the colour. Belzoni's height has to be seen in every shot he shares: put a man of ordinary height, 1.65 m, next to him.

---
## 7. Shots

About 185 set-ups, one every five seconds, quicker where the voice mark says `urgent`, slower where it says `close`. Neighbouring shots differ in size by two steps. **The five key shots get a third of the building time.** Draw stills of them before anything else is finished. I have blocked out keys 1, 2 and 5 with the figures that we already have, to be sure that they can be framed: `film/rough/gap.js` and `fair.js`, with a still of each. Where a number below says *tried*, it comes from there.

### 7.1 The five key shots

**KEY 1. Five men make a pyramid. Lines 1 to 5, 0:00.2 to 0:21.6.**
- *Promise:* a joke about a fairground becomes the biggest thing in Egypt, in one cut.
- *First idea, refused:* a strongman flexing. **Ours:** a man who gets up from a chair and does not stop getting up.
- *Frame 0:* already a full picture. We sit in the second row, .95 m high, black heads and bonnets along the lowest fifth. He sits on a small chair and is as tall as the showman who stands beside him. Canvas glows behind him.
- *Action.* 0:00.2 he starts to rise; *be* 0:02.2 he is up, and the feathers bend against the canvas; the heads in front tip back one after another. Plate LONDON, 1803 on 0:03.4. **Cut 0:05.4 to his palm,** as large as a plate on the screen. An ordinary hand lays one small silver coin in it on *sixpence* 0:05.8: a king's head on it, no letters. The palm closes on *carry* 0:06.8. Then he loads up: two men land on *shoulders* 0:09.6, one is swept up on *arms* 0:10.9, and on *skeleton* 0:12.0 a very thin man runs in from behind the lens and jumps; he is on by *hanging* 0:13.0. At each landing the giant sinks 2 cm and comes back, and the feathers follow .15 s late.
- *Camera:* on the jump it is behind them, so that the thin man is only a back. On *showman* 0:15.0 it cuts to the front, low and dead centre, and holds.
- *Light, and it solves three problems.* On *pyramid* 0:16.0 the sun comes out behind the canvas and all five turn into **one black shape with a bright edge.** So nobody sees the giant's face (law 1) or the thin man's, and everybody sees a triangle. The black heads of the crowd, rising towards the middle, finish its lower corners, because five bodies alone are a tower and not a triangle. *Tried:* camera 6.2 m away, .75 m high, lens 32 degrees; the two sit with their hips at 1.6 m, the thin man's head at 2.75 m. Before the light changes it reads at once as men on a man. Keep an edge of light round every body: in pure black it becomes a hill.
- *The cut,* 0:17.3 exactly: point of the triangle at x 960, y 190, sides falling at 53 degrees to y 860. The pyramid stands in the same lines, the pale sky has the brightness of the canvas, and the fair's sound is cut off in the middle of a laugh. GIZA, EGYPT. 1818 on 0:17.7. At its foot a dot walks, .9% of the frame high, with a shadow. It goes in among the fallen stones on *into* 0:20.0.
- *Check:* muted, a stranger says "some men piled up like a pyramid", then "a real pyramid". The two triangles, laid over each other, differ by less than 3% of the frame.
- *If the bodies will not sit right:* show only the contacts (boots swinging against a chest, an arm under two knees, ten thin fingers locked under a chin) and let the black shape do the rest.

**KEY 2. The gap under the slab. Lines 6 to 10, 0:21.6 to 0:46.2, and again at lines 86 to 92 with the five seconds of quiet.** This set carries the title, the thumbnail and the ending. It is also our example of a complete shot; the measurements are a proposal, the promise is not.

```
Lines 6-9 | 0:21.6 to 0:40.6 | the granite passage, camera `gap`
Says:  "There isn't room for him"
Reads: a very big man is lying on his front at a low gap under a stone slab. He cannot get through, and somebody with a candle is on the other side
Hits:  the light on the far side goes away, and he has to stay where he is
Eye:   the flame, on the right, a little below the middle
Frame: tried and working. We are low: .50 m up, 1.75 m from the slab, a little to the right,
       lens 40 degrees. He lies along the left wall: his back is the lower left half of the
       picture, his turban stands against the slab, his right arm reaches under it. The slit
       is open to the right of him, and the flame stands .45 m beyond the stone
Light: his own lamp on the floor behind him on the left, weak, so that it only edges his coat and shows the slab. Then the candle beyond the slab: the one warm thing in the picture
```
- *Action.* *slab* 0:22.5 he leans aside, and it is there from wall to wall. *lever* 0:25.1 two heaves, and the gap goes from .20 to .36 m, grit falling in the lamplight; the last stops on *crawl* 0:27.5. 0:28.7 he goes down on his chest and works one shoulder in. **The back of the shoulder meets the granite and stops** on *him* 0:29.5. It must be a stop that we feel: everything loose goes on for .2 s, the turban's end, the dust. Hold 0:30.6 to 0:32.1: only now does light come up in the slit, beyond him, and his shoulders are black against it. He breathes once. *somebody* 0:32.3 the light begins to move off; by *candle* 0:34.4 it is half. Line 9: it shrinks to a thread; the empty plate on *name* 0:39.1; then the slit is black.
- *Line 10* has no note in the script. He has backed out and sits against the wall, and we see no higher than his chest: two very large, empty hands on his knees. On *left* 0:44.8 they turn over. **Cut 0:46.4: the same hands, the same size, in the same place on the screen, flat on a newspaper in daylight.**
- *The second time, lines 86 to 92, camera `levers`:* from the side now, close to the floor, four backs, two levers, small stones. Leave **a gap between the second and the third man, the width of one man.** In line 163 somebody stands in it. Line 88 goes back to `gap`: the very same stop on *Belzoni* 6:46.9, only that the slit is **dark**. Nobody is in there yet. Line 89, from the side: nobody laughs, nobody moves; the words "on account of his bulk" on 6:55.2, small. *candle* 6:59.7 a hand reaches in past them and takes it. *under* 7:00.6 two soles go under the stone.
- **The hold, 7:01.7 to 7:06.7.** Five seconds, the longest in the film, and when it was eight, two of three test viewers thought that the film had frozen. So three things live from the first frame to the last: the light moves off under the slab and is **still moving when the voice comes back**; the shadows of the four men slide round the wall because it moves; one man breathes, and we see his ribs. Nothing else.
- *Found while trying:* from higher than .6 m the edge of the slab hides the flame. The stones that hold it up belong in the grooves at the two sides (p.417 of the book behind {N48}: "in the grooves on each side"), not in the opening, or they block it. The granite needs a surface of its own: our `rough` makes it glitter like foil. And the light from beyond must not spill on the wall beside us brighter than the flame.
- *Check:* show 0:31.1 to somebody for one second. They say that he is stuck, or too big, and that somebody is on the other side.

**KEY 3. The wall. Lines 109 to 115, 8:38.7 to 9:17.2. The biggest turn of the film, and almost nothing moves.**
- *Promise:* he has come all this way to be first, and there is writing on the wall.
- *First idea, refused:* he gasps, music. **Ours:** the light reads the wall before he does, from right to left, and then it drops.
- *Action.* He lifts his candles on *west* 8:39.4. The light creeps along the plaster **from the right to the left,** the way the writing runs, and the last letters on the left are blotted {N78}; it has found all of it on *Arabic* 8:41.1. **Hold 8:42.6 to 8:45.1:** his shadow comes up beside the writing and stops. Line 110: OPENED, beside the wall and never on it, on 8:47.7, **and his arm sinks.** The candles go down by a hand's breadth, his own face falls into shadow, and the writing keeps its light. That is what the word costs him. Line 111: MOHAMMED, STONE-CUTTER, on our plate, on 8:52.5 and not before. Line 112: OTHMAN on 8:59.3, the same letters under it; AND A SULTAN, small, .8 s later, and it has stopped moving before the rough hole comes on *hole* 9:01.9 (`review.md`, note 2). Line 113: the small stones under the slab, one second, framed as in 81. **Line 114: only his face,** reading, near and still, the eyes open wider than we have seen them. Line 115: he looks back at the wall; the light goes with his eyes.
- *Sound:* none at all under the voice, from 8:42.0 to 9:17.2, but the flame.
- *The letters.* The Arabic was printed in Belzoni's book, and the line can be read in the text we use (gap G1). Draw exactly that, worn and uneven, in a dark tone that names no material: nobody says what it was written with. **Never invent letters that look like Arabic.** Many viewers can read it.
- *Check:* a stranger says "he found writing that somebody left before him, and he isn't happy". Somebody who reads Arabic finds *Mohammed* and *Othman* in it.

**KEY 4. The third man in the room. Lines 162 to 171, 13:16.3 to 13:57.4.**
- *Promise:* the film catches itself doing what Belzoni does. Then the best joke of the last act.
- *First idea, refused:* a new man walks in and is introduced. **Ours:** a scene that the viewer has already seen, this time with the man it left out.
- *Action.* Line 162: the slit of light, as in key 2. Line 163: `levers` again, and in the gap we left there is a man, small, bare to the waist, his back to us, on *left* 13:21.3. Line 164: **the deputy's room exactly as in line 35,** frame for frame, for three full seconds, with its caption and PERMISSION TO DIG, so that everybody recognises it. *But* 13:30.5: the caption turns over to AS THE INTERPRETER TELLS IT. *interpreter* 13:31.1: a cut to the same angle, a tenth wider, the lamp in the same place, and **a man in the gap with the light full on his face.** THE CONSUL'S INTERPRETER under him. On *him* 13:33.0 he looks at us, once.
- Line 166, two looks: Belzoni bends to him, he turns to the deputy. Line 167: Belzoni, hand on his heart, chin up; "most intimate friends" by his mouth on 13:40.3. Line 168: the interpreter turns, bows with the head only; **his left brow goes up**; "two servants" by his mouth on 13:45.5. The deputy nods at Belzoni. *Belzoni nods back, very pleased.* Hold it through line 169. Nobody plays it for laughs, and no sound comments on it.
- Line 170: his face, close, as pleased as Belzoni's. GIOVANNI D'ATHANASI on 13:51.4, on the same plate as the others. Line 171: `levers`, and the man in the gap turns round in it on *bulk* 13:56.5.
- *What it needs:* three faces that act, and a scene in line 35 staged so that the empty place is noticed but not understood. Build both on the same day.
- *Check:* muted, a stranger says "the man in the middle is translating, and he said something else".

**KEY 5. Argian. Lines 191 to 197, 15:46.9 to the end.**
- *Promise:* for sixteen minutes we have been on Belzoni's side of the stone. Now we are on the other.
- *Action.* Line 191: the two books are pushed together until they make one spread; on *first* 15:51.3 a candle flame shows at the join. **Cut to black and a hand, 15:52.6 to 15:54.1:** a long thin hand sets a candle on the granite floor. Behind it a man begins to get up. Line 192: **the light reaches his face on his name,** 15:54.8, and the plate that stayed empty twice says ARGIAN. Line 193: he goes on getting up. The passage is only 1.22 m high here as well, so he can never stand. **He unfolds:** elbow, elbow, shoulders, a back that finds the roof; the camera lies on the floor, so that his head leaves the frame at the top on *height* 15:57.8. *dried* 16:01.5: the stock-fish on its string, a second, plain, not funny. Line 194: he crouches by the men, talks and points three ways, back the way he came; on *rooms* 16:05.7 his whole arm. We see what the others do: they lean in.
- **Hold 16:06.7 to 16:08.2:** the fair, and the thin man on the giant's back, black against the canvas. No words, no caption, no sound but a crowd a long way off.
- Line 195: **the opening picture turned round.** We look out through the gap from inside. Low down in it is the giant's face, close to the floor, turned sideways, and it is lit by the candle in front of us. He looks at the flame. The plate is gone. *Tried, and it is the strongest frame of the three:* camera .16 m up, 1.55 m inside, lens 34 degrees, the candle large on the left, his face in the right half under the edge of the stone. It asks for the best face we can build, because it stands still. Line 196: the light leaves his face, from the chin up, as the candle is lifted and carried away from him. Line 197: down the long passage two feet and a small light, going. The flame is a point on *wrote* 16:20.2 and gone with *down* 16:20.6. Black, and nothing after it.
- *Sound:* cloth on stone and bare feet, going away. It is out of hearing before *wrote*. Nothing answers.
- *Check:* beside 0:31.1, the last picture is recognisably the same gap. A stranger says "now we see him from the other side", and that the big man is watching somebody else leave.

### 7.2 Four more that carry the film

| | Lines | What it must do | How it lands |
|---|---|---|---|
| **The stone** | 51 to 55 | The only danger to a life at the pyramid | Before it falls, hang on **one** block, held by one corner; a pinch of grit runs from it on *hanging* 3:52.2. It goes on *down* 3:55.6, .45 s for the fall, straight and heavy, no tumbling. Dust fills the frame. Its length is told by the empty place where a man was sitting. **Hold 4:01.4 to 4:04.4:** the dust thins, the lamp comes back through it. We do not know. On *other* 4:05.5 we see the block lying across two others, like a lid across two boxes, and a back that is not flattened. On *bruise* 4:10.6 a hand comes away from his shirt, clean |
| **Noon, the door** | 74 to 76 | Triumph. The last daylight for over four minutes | 1 MARCH and three blocks; 2 MARCH 1818, NOON and, on *door* 5:44.4, the square black hole under them, with every man in the picture looking into it. It is 1.2 m high: put a kneeling man beside it. Belzoni stands on the left, and **his place must be one that can be empty,** because line 174 takes him out and changes nothing else. On *gunpowder* 5:47.7 the sheet with £20,000 lies face down in the sand. Then the print of 1819 for the last second |
| **"An Arab"** | 143 to 145 | The film's charge against the man we like, and the film does not say it | The pages turn slowly and stop on *slab* 11:38.5. The line stands alone in our lettering, and each word lights as it is said: *Arab* 11:42.1, *entered* 11:44.1, *candle* 11:44.8. Hold 11:45.9 to 11:47.1: the newspaper, the end of the column, the empty place. Line 145: back to the line, and the light slides to its first two words and stays. The plate opens beside them and stays empty |
| **The heels, and "We"** | 151 to 156 | A man goes in and nobody notices, and then a book does not notice either | Everybody shouts, arms, blades, open mouths over candles, on *shouting* 12:22.6. The camera does not look at them. It stays on the hole at the edge of the light. He lies down on *lies* 12:26.7; heels last, on *in* 12:29.6; sand runs over his tracks. On *We* 12:47.2 the same hole at dawn, tracks smooth, and the one word over it |

### 7.3 Twelve pictures that come back

Build each once, with its own camera name. The second time, change **only** what stands in the last column.

| Camera | First | Again | What is different |
|---|---|---|---|
| `gap` | 6 to 9 | 88, 162, 175, 187 | 88 the slit is dark. 162, 187 nobody in front of it, only the slit and the light. 175 Athanasi goes past him along the floor |
| `gapin` | 195 | | `gap` seen from the other side |
| `levers` | 86 to 90 | 163, 171 | 163 one man more. 171 he turns round |
| `deputy` | 35 | 164 to 169 | One man more |
| `noon` | 75 | 123, 174, 182, 183 | 174 and 182 Belzoni's place is empty; 183 the Italian looks on, his bag at his feet |
| `corner` | 124, 125 | 138 | The right-hand wall is bare |
| `wallname` | 121, 122 | 135, 139 | Other names scrawled round it, then none, then the photograph |
| `hole` | 46, 47 | 49, 57, 61, 112 | Evening; inside; visitors; one second |
| `stones` | 81 | 113 | Nothing. That is the point |
| `palm` | 2 | 38, 39, 189 | 2 into his hand. 38 **out of his hand** into another's. 189 both coins |
| `column` | 12, 13 | after 144 | Nobody's finger on it |
| `sandhole` | 147 | 152, 156 | Dusk, night, dawn |

### 7.4 How the chapters join

No black. A hard cut unless this table says otherwise.

| Into | At | The join |
|---|---|---|
| Other people's names | 0:46.4 | Two hands to the same two hands. Page turn |
| The shade of a stone | 1:27.4 | The newspaper folds shut; the fold becomes the edge of a stone |
| A little private business | 2:07.6 | He looks right, out of the frame; Salt looks right, up an empty river |
| Sixpence | 2:47.4 | Bare rock, held; in the same frame, a .4 s dissolve, the line of men |
| The hole | 3:48.1 | Into the black of the hole |
| Hello | 4:23.9 | From that dark to hard daylight |
| Next door | 4:44.0 | Same place. The sound goes first, half a second before the picture |
| Nothing beyond this | 5:49.7 | The black square of the door fills the frame, and we turn: a bright square behind us, getting smaller |
| Two or three paces | 7:14.0 | The lit sentence on the page becomes the tall candle, in the same place |
| The wall | 8:21.6 | No cut. He walks from the lid to the wall |
| His own pen | 9:17.5 | His candle to the copyist's candle |
| The king | 10:14.3 | Dark corner to a dozen candles and a cloud of dust |
| Two walls | 10:54.2 | OX, and then the same room, dark and empty |
| **The page about the slab** | 11:26.2 | **No cut and no silence.** The copyist's sheet stays where it is; a book is opened beside it. Every viewer took the bare wall for the end of the film, so nothing here may feel like an ending |
| The hole in the sand | 11:52.0 | Same table, same book. The hard cut comes at 11:59.4 |
| The third man in the room | 13:16.3 | A calm sea to a dark stone, on the quietest frame of both |
| The candle | 15:32.4 | The candle by the shut book to the light in the gap, in the same place |

### 7.5 Chapter by chapter

What each stretch must achieve, and what would go wrong. The things to be seen are in the script's notes; what a stranger must be able to read off the lines with money, numbers, papers and big words is in the work order for `visual-director`.

**The giant, 0:00 to 0:46.2.** Keys 1 and 2.

**Other people's names, 0:46 to 1:27.1.** *Not:* a man reading a paper. *Ours:* a finger looking for a name.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 11, 12 | Close, from above, his own view. The camera goes only as fast as the finger | Page flattened, fingertip under one printed line, the next, the next. On *found* 0:50.8 the small statue above it catches the light | The print must be plainly unreadable, never nearly readable |
| 13 | The same, drifting to the last column | The finger stops at the end 0:57.0, waits .6 s, goes back up to the first line | The column ends in white space. That empty place comes back after line 144: compose it now |
| 14 | Macro | His hand tightens, and the paper wrinkles towards it. The words say "a little"; the hand does not | On *vexed* 1:00.4 a crease runs through the page and stays there |
| 15 | Vast, one second | Snow, a desk, a man in furs from behind, dipping his pen, on *Siberia* 1:05.8 | He is a joke, so he takes himself seriously. Back to the finger |
| 16 | Close | The purse drops on the names on *money* 1:08.6; its string and tag settle late | It covers the names. That is the sentence |
| 17 | Medium, the first face of the film | The top edge of the paper comes down; lids, then eyes, then a look past us, on *Belzoni* 1:10.6 | The lattice light moves onto his face half a second before the paper has left it |
| 18 | Wide, moving with the statue; it is heavy, so the camera is slow | Ropes tighten one after the other, the plank bends, the boat sinks a hand's breadth. The label turns to us on *British* 1:17.9 | On *Egypt* 1:15.9 the statue is still on the bank, among the men who pull it. On *Museum* it is off the land. Nobody says a word about that |
| 19 | Medium, one take across a table | *paying* 1:21.2: Salt sets down the plain purse. *credit* 1:23.5: **he pushes the lamp across to Belzoni,** and his hand stays open there. Salt is in the dark now and Belzoni is in the light, arms folded, looking away | Credit is light (law 1), and somebody visibly gives it up. An open hand alone would be the oath in front of the lamp again |
| 20 | Wide, hold | Nothing but the flame. Two men look two ways | Exit: he reaches for the newspaper |

**The shade of a stone, 1:27 to 2:07.4.** *Not:* a wide of the pyramids with a title. *Ours:* a man who sits down because he is broke, and the camera that needs five seconds to find the top.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 21 | Close on the purse in his hand, one clink, put away. Then vast: from his turban up the whole face; the point arrives after *up* 1:35.3, never before | He sits, his shoulders come down; then only the camera | Seen from the east, so the Great Pyramid is on the **right** and nearer. The second one keeps its smooth cap, the Great one has a flat, broken top. Without that nobody can tell them apart in line 63 |
| 22 | Close | He knocks on the stone beside him, once, on *hollow* 1:40.8 | The stone says nothing. Do not add an echo |
| 23 | Wide, from high up: a whole crowd made small | They look up, walk round, and shut their notebooks one after another, the last on *found* 1:45.9 | At least a dozen, all moving off differently |
| 24 | Close, one sheet, one lamp | £20,000 written large on *twenty* 1:50.5. A hand draws the line from the barrel; it reaches the middle on *explosions* 1:52.1 | The threat is a drawing. No fire, no spark |
| 25 | Close, then up along five arms | Five fingers land on one chair back, .1 s apart | Comic and quick |
| 26 | Close, his palm | The purse lies flat; LESS THAN £200 under the other sum on *hundred* 1:58.3 | The two sums differ in **length**: a whole line against a stub |
| 27 | Wide, walking with him | He gets up, goes round the corner; the heap comes into view on *door* 2:05.9 | We see stones and no hint of a door. Exit: his look to the right |

**A little private business, 2:07 to 2:47.2.** *Not:* a man packing. *Ours:* a boss who counts heads on a boat.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 28, 29 | Wide, low on the bank. On *coffin* 2:14.3 the camera slides off Salt and finds it, long and pale, six men round it | Reeds, water; the men lean, and it does not move | Two different coffins in this film. This one is pale and lies in the open; the red one is in the floor. Never the same shape |
| 30 | Medium, over Salt's shoulder | The boat touches the bank on *back* 2:15.9. Salt's head goes from man to man, and then up, to where a giant's face would be | He looks at the empty air. Exit on *isn't* 2:17.0 |
| 31, 32 | Close | The letter comes out folded; our four words over it on *little* 2:21.6. He turns it over on *doesn't* 2:23.5: nothing | Nobody has this letter {S3}. Nothing on it that looks like handwriting |
| 33 | Wide, one take | Two men of Cairo follow his long arm towards the wrong hills. **Behind their backs the tent goes past, the other way,** on *grander* 2:30.2 | A secret has to cost something: here we see the lie work. The caption changes on the cut |
| 34 | Medium, close | He stops, the tent under his arm, alone, small against the pale wall of the pyramid. One second of the fair's crowd, black, shaking with laughter, on *laughter* 2:35.4 | They paid to look at him once. If that second confuses anybody, cut it and keep him |
| 35 | `deputy`, medium, level. Belzoni bent under the lamp, the deputy seated, **a man's width of dark between them** | PERMISSION TO DIG in grey on *permission* 2:40.0. On *ploughed* 2:44.0 the deputy's beads stop, and one green field with an ox stands in the dark gap | Grey, because it is only asked for. The field is the greenest thing in the film |
| 36 | Vast, flat | The green is gone: rock and sand to the horizon on *isn't* 2:45.2. The three words cross the cut and turn white on *dig* 2:46.0 | Hold the empty ground until the men are there |

**Sixpence, 2:47 to 3:47.9.** *Not:* a montage of digging. *Ours:* what a day of it costs, in one coin.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 37 | Wide, along the line, through dust | Hatchets, never two together. 60 MEN on 2:49.2, OR 80 on 2:50.2 | Early light from the **left**. The line runs out of frame at both ends, so that nobody can count it |
| 38, 39 | Macro, `palm` | The very big hand lays the small worn coin in a cracked palm on *piastre* 2:53.8. *ride* 2:57.8: the silver sixpence beside it | Everything about this frame is line 2 again: same size, light, place. Then he was paid, and now he pays |
| 40 | Medium, low, the height of a child | Baskets, bare feet, dust. None looks up. 3 PENCE A DAY on 3:01.9 | No music, no comment. The camera stays while they leave |
| 41 | Vast, flat, the whole north side | The camera comes down the middle of the face to one spot; a boot, and a few stones slide on *looser* 3:06.2 | THE MIDDLE. The viewer has to believe this |
| 42 | Macro | The blade snaps, a man looks at the stump, the pile by his boot | |
| 43, 44 | Quick cuts of 1.5 s. A man on his knees, face to the stone; every hatchet stops on *entrance* 3:17.0. Then the hole, close | An arm to the shoulder on *arm* 3:19.7; the stick on *stick* 3:20.7, gone but for a fist on *six* 3:22.4 | **The arm and the stick are the workman's** {Q4}. Belzoni is still running towards us |
| 45, 46, 47 | Close. The light turns orange from the **right**. The stone comes out; the camera goes in on *in* 3:29.5 | He puts a palm to the edge, and his thumb finds a chisel mark | On *broken* 3:29.2 the lamp shows the tool marks, all pointing inward. Not a doorway |
| 48 | Table. Two pictures: the date, then the line on *opened* 3:38.7 | See section 8, the worked example | |
| 49 | `hole`, one second and a half | Grit falls out of it | The cut is the joke |
| 50 | The page, then wide: hole, heap, and men sitting along it as far as we can see | "without companions" on 3:46.0; the camera draws back from the one lit hole and finds them all | They only sit there. Hold until 3:47.9 |

**The hole, 3:48 to 4:23.7.** Section 7.2 has the stone. Line 56: the tunnel cut open from the side; 100 FEET runs along it on *hundred* 4:16.2; it stops at the fall. Line 57: inside, the lamp is drawn back, and the fall of stone goes dark on *here* 4:22.6. *Trap:* beyond the fall there is nothing, not even a dotted line.

**Hello, 4:23 to 4:43.7.** The fastest and lightest twenty seconds, straight after fear.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 58 | Vast. He is packing up, small, and does not look round | A white puff on the very top on *somebody* 4:27.7; **the sound a good second later,** on *pistol* 4:28.7 | The late sound tells the distance. The Great Pyramid is behind his left shoulder when he faces his own |
| 59 | Long lens on the top | Three or four dots wave; then his own men look up, one after another | |
| 60 | Medium | He looks at them, sighs, finds the pistol, points it at the sky, looks away; puff on *back* 4:37.9 | He would rather not |
| 61 | Close, from inside the hole, looking out | One hat after another bends in and looks at us. Then daylight, nobody, and a dozen hats going to the city on *Cairo* 4:41.4 | Different hats. The hole is the one who is embarrassed |

**Next door, 4:43 to 5:49.5.** *Not:* a diagram with arrows. *Ours:* he walks next door and looks at somebody else's front door.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 62 | Medium, his back to his own heap | He does not move; a stone rolls off the heap by itself | The sound has already gone |
| 63 | Medium, then wide | Footsteps, his palm on the Great Pyramid, his head going up | |
| 64 | **Stand close to the foot, camera low, a wide lens,** and draw back until the point of the pyramid comes in | A thin line falls from the point to the ground and lands on *middle* 4:56.4; the entrance stands plainly to the left of it | *Trap, our sum:* the entrance is some 24 feet off the middle {P7}. In a flat view of the whole side that is about 3% of the width, and nobody would see it. From the foot it is plain |
| 65 | The same frame at the second pyramid, so that the two can be laid over each other | The line falls; his heap and his hole stand exactly on it on *middle* 5:00.2. EAST and its arrow on 4:58.6 | To the **left** in both (law 7) |
| 66 | Wide, sliding along the heap | His head turns first, then the camera: loose stones, solid stones, loose stones. ABOUT 30 FEET on 5:03.2 | He does not pace it {N36}. It is about as wide as a house |
| 67 | Close, his face | One corner of the mouth. The words on *pyramidical* 5:10.3 | The first time that we see him pleased |
| 68 to 70 | Long lens down the line of backs | The word goes from ear to ear towards us: heads tip, one, the next. magnoon on 5:20.5, small. On *madman* 5:22.3 the word changes, he comes into the frame, and every head goes down | A big word with a cost: they stop talking when he comes. Leave his face out |
| 71 to 73 | Medium. A dusty back, a hat, a packed bag. Close: one dark block under sand on *granite* 5:31.3 | The bag is lifted on *go* 5:28.8 and put down on *night* 5:38.3 | The bag is him. It has to be recognised twice in the last third |
| 74 to 76 | Section 7.2 | | |

**Nothing beyond this, 5:49 to 7:13.7.** *Not:* a dark corridor with cobwebs. *Ours:* polished, shining, exact, and made to keep him out.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 77 | Looking **back** up the slope: daylight as a square, then a dot; 100 FEET along the wall. Turn on *jammed* 5:55.7 | Stones handed back from man to man | 26 degrees {N42}: everything loose wants to slide down |
| 78 | Side view, the wall opened | He comes in bent double; his back touches the roof on *six* 5:59.1 | 4 FEET and 6 FEET 6, one upright line each, side by side. The difference is what we should see |
| 79, 80 | Moving in, until flat granite fills the frame on *face* 6:07.2 | The last stone rolls away; his lamp comes up, and the stone gives him back his own light | "Nothing beyond" 6:10.2: the picture has no depth left at all |
| 81 | The lamp goes to the floor on *down* 6:12.4, camera with it | A dark line, one hand high; his hand goes in; 8 INCHES on 6:13.9; the small stones on 6:15.6 | First lift of hope. Show the stones long enough to know them again in line 113 |
| 82, 83 | Macro on the straw. Then the slab from the side, cut open | One yellow line between two huge fingers. It goes in, and in, and in; 3 FEET on *three* 6:24.4. On *up* 6:28.3 the slab slides into the empty slot, and down again | It is the only delicate thing he does. The straw may not bend, jump or pass through his fingers: twelve frames |
| 84, 85 | One flash of the stage: eleven people on an iron frame, black against footlights, on *eleven* 6:32.7. Then two men, stuck side by side, on *move* 6:38.7 | One of them tries to lift an elbow | From all the room in the world to none |
| 86 to 92 | Key 2 | | 91: the light comes back low. 92: the sentence alone, lit, and both pages dark |

**Two or three paces, 7:13 to 8:21.4.** *Not:* treasure. *Ours:* an empty room, and a box that could not have come in.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 93 | Close. A tall candle, a .5 s dissolve, half a candle. The gap, .47 m | His turban first, then a shoulder, and he is through on *squeeze* 7:18.1 | "Couldn't fit" was true of a moment. Show him getting in, plainly |
| 94 | Macro, then moving sideways past crystals | Glitter runs along the wall as the candles go by; "the skin of a white lamb" on 7:25.5 | First one second of a rope going down into the dark. Then the one place where we look only because it is beautiful |
| 95, hold | His back, medium; then he stops and the room is dark round him | Two steps, a third, still on *still* 7:30.0. Hold 7:31.1 to 7:32.6: the candles' light is only now reaching the far wall | We hear the size of the room before we see it |
| 96, 97 | Wide. One flash of the room next door, with its box, on *next* 7:36.0. Then this one | He lifts the candles; their light runs along the floor to the far end and finds nothing on *nothing* 7:37.5 | Same camera in both rooms, or the comparison fails |
| 98 | Low, along the floor | He walks, the candles sink, a red edge shines on *floor* 7:43.4 | Exactly level with the floor {N55}. No raised rim |
| 99 to 101 | The caption goes. Another man, another light, a rod. The coffin rises as a **drawn outline** and travels to the doorway | It stops against the stone on *wide* 7:53.9. Close: the overlap, a thumb wide, LESS THAN 1 INCH | In the room first; from line 101 on it is the page in his hand, seen over his shoulder {P1}: he works it out, he was not there. Do not turn the box on its side, and do not say that it could be (section 13) |
| 102 | The drawing, one take, drawing itself | *coffin* 8:04.0 the outline sinks into a pit; roof beams close; then course on course to the point on *top* 8:06.1 | The camera backs away all the time, because it does not stop getting bigger. **The best drawing in the film** |
| 103 | The lid from the side, still drawn | It slides; two pins drop on *dropped* 8:10.2, one after the other | We have to hear both |
| 104, 105 | Stone again, his candles, the caption | *off* 8:15.0: the red lid, whole, pushed half aside. Then the worn edge where somebody worked it | Exit: his hand goes from the lid to the wall |

**The wall, 8:21 to 9:17.2.** Key 3. Line 106: his hand along the plaster, near. Line 107: the bare edge of the coffin first; the inside only on *rubbish* 8:30.5; his light leaves it before we have seen enough (`review.md`, note 1; the clerk comes back to it in 126). Line 108: charcoal marks fall as dust on *dust* 8:37.7. *Trap:* those marks and the Arabic are two different things on two different places, and must not look alike {N59 N60}.

**His own pen, 9:17 to 10:14.1.** The second weakest stretch: five papers in a minute. So each paper is an act.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 116 | Close on the writing | He takes the candles away on *quiet* 9:18.1, and the name sinks into the dark. On *sorry* 9:20.5 the light comes back, **and with it the copyist is sitting there** with his pen | He could, and he does not. Nobody has to say it |
| 117 | Medium. The copyist, small, at the wall; the giant behind him, bent, his nose nearly on the page | The pen stops; the giant points; the pen goes on, on *watches* 9:29.0 | |
| 118 | Close | The lit names leave the wall for the sheet on *stone-cutter* 9:30.5; it is folded; they are the last thing lit; FIRST REPORT TO LONDON, 1818 | A name saved. Same letters, same size, all the way |
| 119 | Medium. Salt, the folded letter of line 31 before him, a voice at the door | He looks up, then at the letter; the four words again, small | He knows. Will he be angry? |
| 120 | Close, his pen | He could keep it: the pen waits on *his own* 9:41.3. Then the words, as they are said; and **on *Belzoni* 9:47.3 he turns the lamp away from himself, onto that name** | Line 19 again, and this time it stays |
| 121, 122 | Medium, moving off the coffin to `wallname` | The candle finds the frame, and the line is already there on *already* 9:52.8 | We never see him write it. Exactly the wall in the photograph (section 8) |
| 123 | `noon`, one second. Then the room | The same date on both | |
| 124, 125 | `corner`, wide, still | One flame between two walls. On *stay* 10:12.1 it leans, as if somebody had opened a door | His line left, the Arabic right. Both must be readable as **two** |

**The king, 10:14 to 10:54.0.** The funniest forty seconds, played straight.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 126 | Low, at the coffin's edge | A back, and rubbish flying. An arm comes up with something on *bone* 10:19.2 | See the trap in section 5: no daylight in here |
| 127 | Macro: a tray, a card | KING CEPHRENES on 10:24.6; then a pencil adds the question mark on its own. The tray is full of light | The pencil comes when he says *probably*, .3 s before the name if it reads better |
| 128, 129 | Close. Seven pieces laid in linen as if they were porcelain. Then a wooden cabin that rolls: the surgeon turns one over | He looks at the piece, at the officer, at the piece, on *sure* 10:35.2 | Hands, cuffs, the backs of heads |
| 130, 131 | Close. A neat man, a row of pieces, a pen, **a full glass of water at the edge.** The words on 10:40.2 | Line 131: nothing moves. **The glass is half empty** | We never see how he knows. The glass is ours: a prop, not a claim |
| 132 | The card | A line goes through the king on *ox* 10:46.5, and OX stands under it. Hold until 10:48.1 | |
| 133 | From above, the empty coffin | The light is carried off, and the box keeps its dark | The comedy ends inside this shot |

**Two walls, 10:54 to 11:25.9.** Loss, without a villain.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 134 | Dark; one new lamp, a different colour from Belzoni's candles | It slides over scrawls, dozens of them, on *scrawled* 10:59.5 | Scrawls are loops and strokes. Not one real name may be readable: we know none |
| 135, 136 | `wallname`, then right | The lamp stops at Belzoni's line, then goes on to the Arabic, and there it searches | Marks with no letters. Do not show or suggest a cause |
| 137, 138 | Close: pale, bare plaster; a chain is pulled straight across it on *isn't* 11:11.8. Then `corner` | Nothing moves but dust in the lamp | It cannot look like a cleaned rectangle. It is only a wall |
| 139 | `wallname` drawn, shrinking until it is as large as the photograph will be; on *photograph* 11:17.6 a white edge closes round it, and it **is** the photograph | Our drawing turns into it | The strongest proof in the film. It has to fit to a few pixels. Size: section 8 |
| 140 | Close, the copyist's sheet | The pen lies on it. Its last letters are the blotted ones | Exit: it does not leave the table |

**The page about the slab, 11:26 to 11:51.7.** Section 7.2. Line 142 before it: names light up **with their owners beside them,** Pieri with a dusty arm and a bone, the Chevalier with a bag being put down, each on his own word (11:31.5, 11:35.7). The viewer has to feel how easy it is.

**The hole in the sand, 11:51 to 13:16.1.** One viewer in three left here, before the line that leads in was mended. So the table does not change until 11:59.4, and from there something happens in every line.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 146 | The book, pages going back, fast and then slow | They stop at a page with sand in the fold; a few grains run out on *earlier* 11:57.7 | The sand leads us to the next picture |
| 147 | Vast, last light: a cliff, a slope, the corner of a door | Sand runs down into the hole, faster than hands can take it away | The place name stays up for four seconds. **No giant heads:** every viewer would think of the famous front |
| 148 | Medium, each man on his own word: *soldier* 12:06.8 from behind, *captains* 12:08.0, and others digging, up to their elbows | The hole darkens as we look. It is as wide as shoulders | The soldier is at the edge of the picture and we are not told to watch him |
| 149 | Wide, uphill. Candles and blades coming | A blade on *swords* 12:16.0, two sad pistols on *pistols* 12:17.5 | Alarm that could still be funny |
| 150 | Macro, a palm | Two worn coins on *half* 12:19.7, and two empty places beside them | Light it like line 38. They have a case |
| 151, 152 | Section 7.2 | | |
| 153 | Black. A little light behind his feet, sand to his elbows | Breath; his hand feels ahead; "perhaps, for a thousand years" on 12:38.1 | Not one thing of the temple is seen. He had no light {E4} |
| 154, 155 | The page with sand in it | The line as it is said, up to *entered* 12:46.1 | |
| 156 | `sandhole` at dawn | *We* 12:47.2 | |
| 157, 158 | An earlier page, one line. Then a captain, from the side, by a candle, writing | The words on *squeezed* 12:57.6 | Let the captain's sentence begin with "the janissary": he gives no name either (`factcheck.md`) |
| 159, 160 | An older man from behind, his hands talking; a second man writing, shaking out his wrist. On *down* 13:04.7 the talker begins to turn; **his face is there at 13:05.5,** then the front of his book | GIOVANNI FINATI on 13:06.5 (`review.md`, note 3); the lonely **I** on *first* 13:09.4 | He gets light, a face, a name and a letter within four seconds. It is the first time that the film gives somebody his due |
| 161 | Wide, a becalmed ship, a flat coast | A slack sail. He leans on the rail and looks away from us | He is shown out. Nobody may still think that he has the candle |

**The third man in the room, 13:16 to 15:32.2.** Key 4, then the case. **Lines 174 to 186 are the weakest minute of the film,** in every version. It is an argument, so it is staged as one: two books on a table, and three things laid between them, one knock each. Every shot begins with **whose** book speaks.

| Lines | Size and camera, and why | What moves first, what follows | Change, trap, exit |
|---|---|---|---|
| 172 | The table. The second book is put down beside the first on *own* 14:00.9 | The flame bends | Same size, same light. Two equal witnesses |
| 173 | One second: a board under a tree, dry grass, on *Africa* 14:08.0. Then Belzoni's book, and the candle moved away from it on *answer* 14:09.3 | Grass | |
| 174 | `noon`, sounds and all, and on *Cairo* 14:14.6 his place is empty: IN CAIRO | Everybody else moves as they did in line 75 | An empty place in a full crowd. No outline of him, no ghost |
| 175 | `gap` | His shoulders, the same stop; and past him, on the floor, a small bare back goes under on *scraped* 14:22.4: 2. His shirt hangs on a lever | |
| 176 | Three soles, three bodies: 1, 2, 3 | The third gets stuck for half a second on *third* 14:27.3 | |
| 177 | The table, first knock | Two words sharp in Belzoni's own book: "at Cairo" | For Athanasi |
| 178, 179 | Athanasi writing, hard. "the servant of Mr. Salt" on 14:39.8. Then Salt's words are laid over it and cover it, on *Belzoni* 14:45.8 | Second knock | Against him. The two papers have to be seen to touch |
| 180 | A hole in a rock at Thebes, framed like `gap` | He undresses, a workman's back, in they go; Belzoni waits outside. Third knock | A KING'S TOMB, 1817, early and large, or the viewer thinks we are still at the pyramid |
| 181 | The two books, the same small gap drawn on both | *twice* 15:08.1: the second drawing slides over the first, and they fit | Either way. The picture does not decide |
| 182 | `noon`, the empty place | | We do not fill it |
| 183 to 185 | The hat and the bag, at noon. Then Salt's page, "destroyed all his papers" on 15:21.7. Loose sheets go off in the wind | The last sheet turns over: blank | The one man who could have told us |
| 186 | One shut book, one candle, the hand outside the frame | | Exit: the flame stays where it is and becomes the light in the gap |

**The candle, 15:32 to the end.** Key 5. Lines 188 to 190 come before it: the slit of light; the two coins in one palm on *sixpence* 15:41.2; Belzoni's sentence, lit once more, on *one sentence* 15:45.6.

---
## 8. Documents and graphics

**Every word on the screen is already written:** `grep -n "TO READ" scripts/06-pyramid-door/script.md`. Copy it from there and never retype it. Nothing else in a picture may be readable, no sign, book or paper. These rules are about how it looks.

- **Two voices of type,** both of them ours and never a copy of a page. *The film speaks* (places, dates, names, figures): Inter Display 900, white, on the plate with the red bar, as in both films. *Somebody else speaks* (everything in quotation marks, and *magnoon*, *madman*, *We* and the line about the Arab): a book serif, warm white `#F4E9D2`, no plate. A viewer learns within two minutes what the serif means.
- **Where.** Above y 830, because captions live below it; never top right. On a dark, still part of the picture. Not smaller than 46 px, quotations 58.
- **When.** It starts on its word and has arrived .35 s later. It stays 1.2 s and .3 s for each word, and nothing else in the frame moves while a number is being read. It leaves with the shot. No typing letter by letter, no bouncing.
- **Never the same words twice.** Where the words on screen are the very words being spoken (14, 80, 144, 155, the quotation in 31, 34, 67, 153, 158 and 184), the caption steps aside for that stretch (`nocap`).
- **Labels in the world** (the tag on the purse, BRITISH MUSEUM, the cards) are on the thing itself, turn with it and are in its light.

**Whose account, under RECONSTRUCTION.** Changes on the cut, except at 165, where the change is the shot.

| Lines | Caption |
|---|---|
| 1 to 27 | none |
| 28 to 32 | AS SALT TELLS IT |
| 33 to 47, 51 to 98 | AS BELZONI TELLS IT (off for the flash in 84, for the quotation in 89 and for the print in 76) |
| 48 to 50, 99 to 103 | none: somebody else is telling it |
| 104 to 118 | AS BELZONI TELLS IT |
| 119, 120 | AS SALT TELLS IT |
| 121 to 125 | none |
| 126, 127 | AS BELZONI TELLS IT |
| 128 to 163 | none. The sand has three witnesses |
| 164 | AS BELZONI TELLS IT |
| 165 to 169 | AS THE INTERPRETER TELLS IT |
| 170, 171, 174 to 176, 180 | AS ATHANASI TELLS IT. **Never before 13:51.4:** the eye may not have a name before the ear |
| 172, 173, 177 to 179, 181 to 191 | none |
| 192 to 194 | AS ATHANASI TELLS IT. He is our only witness for the name {A6}, and the film should say so even here |
| after 194 to the end | none |

**Real things on the screen,** at least one in each third. Each needs its line in `scripts/06-pyramid-door/images/LICENCES.md` **on the day it is put in**; that folder does not exist yet.

| Line | What | How |
|---|---|---|
| 76 | The print of 1819 {C11}, lower half | See the trap below |
| 139 | The photograph of 2007 {G3} | Only 667 by 500 pixels. Show it as a photograph with a white edge, 1,100 px wide at most, and not full screen, or it is mud |
| 160 | Finati's title page and page 205 {E18 E1} | Set again from `pages.md`, 1, line for line, in a book serif. Blurred but for one line, and then one letter |
| 48, 50 | The news sheet as the folio reprints it {C3 C6} | Set again from `pages.md`, 3: a huge, nearly empty sheet |
| 184 | Salt's page 205 {S13} | Set again from `pages.md`, 2: a right-hand page, lines 2 to 4 |

All other pages, Belzoni's own above all, have **not been seen.** Grey blurred lines with one sharp line in our serif, no page number, no running head.

**Trap, the print of 1819.** The scan is 2,059 by 3,000 pixels, and the holes on it are four pixels wide. In one second nobody finds them. So cut to it from our own flat picture of the north side with hole and door, the point and the sides in the same place on the screen; then two thin rings of ours close round the holes and the door. Cut off the engraved words and the tomb above.

**Worked example of a document shot: line 48, 3:35.9 to 3:40.3. An example of quality, not a pattern to repeat.**
> Hard cut from the black hole to white. The sheet is enormous and almost empty, and we are close to it: print fills a fifth of the frame, white margin the rest, one raking light from the left so that the paper has a skin. First picture, 1.3 s: *18 Février 1818.* alone, sharp, far to the right; the column under it is grey. On *Belzoni's* 3:38.0 a cut to the foot of the other column; five lines, one of them sharp, and in that line *ouvert la seconde pyramide* gets the light word by word, ending on *pyramid* 3:39.4. Beside it in our own type, "has opened the second pyramid". Nothing moves for .5 s. Cut to the hole. *Why it works:* the page is so grand and so clean, and the next picture is a dirty hole.

---

## 9. Sound

The craft is `sound-director`'s. This is what the film needs from it.

**The returning sound is a body going through a gap: cloth on stone, going away.** Under the slab in the first minute (0:32.1), in the five seconds (7:01.7 to 7:06.7), into the sand (12:29.6), Athanasi (14:22.4). At the end we are on the other side for the first time, and it goes away from **us** (16:12.3). Quiet, unglamorous, and the story itself.

**The page turning** of 0:46.4 comes back twice, slower, at 11:36.9 and 11:52.0.

| Lines | The room, and what we should feel | Where everything stops |
|---|---|---|
| 1 to 10 | A packed booth: coins, a chair, canvas; laughter without words. Then stone: one man's breath, close | 0:17.3, dead on the cut. 0:28.7 to 0:35.4 no music |
| 11 to 36 | Cairo through a lattice, paper; the Nile; one lamp. Light and dry | A breath before *credit* |
| 37 to 50 | Hatchets, never quite together: the sound of the days | *entrance* 3:17.0: all at once |
| 51 to 57 | Grit. Then the one great stone sound of the film, low and short | 3:56.8 until 4:09.1: dust settling, and nothing under the voice |
| 58 to 61 | Two small pops, far apart. The lightest place | |
| 62 to 76 | Footsteps, whispers along a line; at noon, noise, all of it glad | 4:44.0, the hatchets just end |
| 77 to 92 | The day closing behind us. Levers, small stones tapped in | 7:01.7 to 7:06.7, but for cloth and one man breathing |
| 93 to 105 | A rope; a hall that answers feet; two pins | 7:31.1 to 7:32.6 |
| 106 to 125 | A hand on plaster; one pen | 8:42.0 to 9:17.2: the voice and a flame |
| 126 to 140 | A rolling ship, china; then an empty room | After *ox*, one beat |
| 141 to 145 | Paper | 11:41.9 to 11:47.1 |
| 146 to 161 | Open air at night, sand; **the loudest moment of the film, the shouting at 12:22.6** | It drops away in half a second at 12:23.6, as if a door had shut |
| 162 to 186 | One lamp, two voices murmuring in turn; noon again **with one voice less**; three knocks on a table | *answer* 14:09.3 |
| 187 to 197 | The breath of the first minute. Cloth, bare feet, further and further | 15:52.6 to 15:54.1; 16:06.7 to 16:08.2; and after the last word, silence |

- **Loudest: the shouting, not the falling stone.** The stone comes at 24% of the film. If it is the peak, everything after it feels smaller (lesson 9). It may feel bigger than it measures: it is low, and it comes out of quiet. The biggest turn, 8:47.7, is nearly silent.
- **Music:** little and late, and never at the slab, at the wall, on "An Arab", or in the last minute.
- **Crowds have no words.** Fair, shout, noon and quarrel need people without speech, and we have never made that. Build it first, and if it sounds like a machine, use feet, cloth, wood and iron and leave the voices out.
- **Not once:** a comic sound at the slab or on "servants", a desert flute, a heartbeat, a whoosh.

---

## 10. Attention map

Something the viewer did not expect, at least every 40 seconds.

0:16.0 men become a pyramid. 0:29.5 he does not fit. 0:39.1 an empty name plate. 1:05.8 Siberia. 1:23.5 a lamp given away. 1:52.1 gunpowder, on paper. 2:17.0 nobody that tall on the boat. 2:46.0 from one green field to bare rock. 2:57.8 sixpence again. 3:17.0 the shout. 3:29.5 not a door. 3:41.0 he has opened a hole. 3:55.6 the stone. 4:28.7 a pistol says hello. 4:56.4 not in the middle. 5:22.3 madman. 5:38.3 the bag goes down. 5:44.4 the door. 6:10.2 a wall behind the door. 6:24.7 a straw that keeps going. 6:46.9 no room for him. 7:01.7 to 7:06.7 five seconds of nothing. 7:25.7 a glittering wall. 7:37.5 nothing there. 7:53.9 an inch too wide. 8:06.1 the pyramid on top of the coffin. 8:15.0 the lid. 8:47.7 already opened. 9:18.1 he takes the light away, and brings it back. 9:47.3 the boss gives it to him. 9:52.8 he had written on the wall already. 10:19.2 a bone. 10:46.5 an ox. 11:11.8 the name is gone. 11:17.6 a real photograph. 11:42.1 "An Arab". 11:59.4 out into the open, at dusk. 12:17.5 two rusty pistols. 12:29.6 two heels. 12:47.2 "We". 13:09.4 the letter I. 13:31.1 a man in the gap. 13:45.5 two servants. 14:14.6 an empty place at noon. 14:27.3 third. 14:45.8 his own master has given it away. 14:56.0 the same man undresses again. 15:08.1 two stories that fit each other. 15:22.7 the papers fly. 15:54.8 Argian. 16:06.7 to 16:08.2 the thin man of the fair. 16:08.2 the giant from the other side. 16:14.5 "naked".

**Longest stretch without one:** 33 seconds, 3:55.6 to 4:28.7.

**Where viewers were lost:** 11:59.4 (one of three left, before the line was mended), and 14:29.0 to 15:32.2 (it sags in every version). If a chapter has to have more care than its share, it is these two.

---
## 11. Build list

All code in `studio/scene3d/film/`; the film's own files in `scripts/06-pyramid-door/film/`. **What we have:** the renderer with its lens, contact shadows, light shafts and blur (`stage.js`), sky, sun and ground (`desert.js`, `LIGHT`), figures with planted feet and reaching hands (`cast.js`), eyes, lids, brows and mouths that act (`face.js`), a room builder with lamps (`rooms.js`), a table with sheets of paper (`desk.js`), a gentle sea (`sea.js`), a snow light, surfaces (`surface.js`), type (`type.js`). **What we do not have:** a pyramid, a robe, a turban, a bare back, a crowd, a man who crawls (lying still works, tried), a page that turns, a coin you could name.

| # | Build | Where | Serves | If time runs short |
|---|---|---|---|---|
| 1 | **Hands with one skin.** Now each finger is three capsules with visible seams. One mesh a hand that bends, palm and back, in two sizes. Coin, straw, candle, pen, page | extend `hands.js` | about 25 shots | Not cut. Fallback: soft joints, a hand never larger than half the frame's height, seen from the back |
| 2 | **People of 1818.** Robe and tunic as one cloth that follows the hips, turbans, skullcaps, beards on differing skulls, a bare torso; body builds (giant, slight, thin); **lie down, crawl, squeeze under, crouch and unfold**; the six faces | new `folk.js`, on `cast.js` and `face.js` | everything | Not cut. Faces for Salt and the deputy may be simpler |
| 3 | **The slab** (blocked out in `film/rough/gap.js`), both sides, with the gap as one number; levers, small stones, straw slot; `gap`, `gapin`, `levers`, `stones`; the slope with its dot of day; the crystals; the slab cut open | new `slab.js` | 0:21.6, 77 to 94, the last minute | Not cut |
| 4 | **Type:** RECONSTRUCTION and the account captions at 30 px (`ACCT` takes them already), serif for quotations, names on the plate, the empty plate, `nocap` by line | extend `type.js` | everything | Not cut. The empty plate is a test |
| 5 | **Giza:** two pyramids whose courses can be seen from the foot, one with a smooth cap; the heap with its three zones; the hole; the door; `noon`; lights for morning, noon and evening; a line of far men as one instanced mesh, each with his own beat | new `giza.js`, sky and ground from `desert.js` | 5, 21 to 76, 174, 182 | The French crowd (23) may be eight men and their shadows |
| 6 | **The room:** plaster, sloping roof, torn floor, sunk coffin and lid; the Arabic; his line; scrawls; bare wall; `corner`, `wallname` | new `room.js` | 95 to 138 | The room next door (96) is this one with another box |
| 7 | **The table of books:** blurred print made by a function, one sharp line, words that light on their word, a page that turns, two books that become one | new `books.js` on `desk.js` | 48, 50, 140 to 191 | Pages may be turned out of focus |
| 8 | **Cairo rooms:** one room dressed four ways | new `cairo.js`; take the builder idea and the lamps from `rooms.js`, not its panelled walls | 11 to 26, 35, 119, 120, 164 to 169 | Two dressings, day and lamp |
| 9 | **The fair** (`film/rough/fair.js`): canvas with sun behind it, a crowd of black heads, the climb | new `fair.js` | 1 to 4, 34, after 194 | The fallback in key 1 |
| 10 | **The break-in,** the stone that falls, and the same rock for Thebes | new `tunnel.js` | 46 to 57, 112, 180 | |
| 11 | **The sand** at dusk, night and dawn, and the black inside | new `sand.js` | 147 to 156 | Six of the crew and their shadows, not fifteen |
| 12 | **The drawing that draws itself:** tunnel from the side, box and doorway, pit, roof, pyramid, lid and pins. One hand, one ink | new `drawing.js` | 56, 99 to 103 | Lid and pins can go into stone, as in 104 |
| 13 | **River and boats:** a bank, one boat, a wooden rail and cabin | new `river.js`, water from `sea.js` | 18, 29, 30, 129, 161 | 129 and 161 share one rail |
| 14 | **London tables and the flashes** | `books.js` and small pieces | 15, 84, 130, 158, 159, 173, 178 | 173, then 84, then 15, each to a still, dark shape |
| 15 | `06-pyramid-door.film.txt` split into these sets, with `in=0` on every chapter; names in `MOD` (`film.js`); `score.py` | film folder | all | Not cut |

**Order of work.** 1 to 4 first, rough. Then **three stills, before anything else exists:** 0:31.1 (the gap), 15:55.2 (Argian's face), 0:16.5 (five men). Then one strip of twelve frames: the coin into the palm, 0:05.4 to 0:06.4. If those four do their job at 320 pixels wide, the film can be made. If one does not, say so then.

**Cost.** 23,600 frames at 24 a second. At about 1 s a frame in each of four processes that is about 100 minutes of drawing. Hold every shot under 1.5 s a frame and all shots above it to 40 s of film together. What will be slow here: a line of men (one instanced mesh, never sixty figures), candles that cast shadows (**one** shadow light a set; the others light without), dust in many layers, and a crowd against bright canvas. `film.js` keeps three sets alive at once: a flash of one second also has to be built and thrown away, so keep the flashes light. Only one job renders at a time on this machine.

---

## 12. Checks

Yes or no. All yes before the owner sees it.

1. The script is still `e194e3e6b5fd`, and the words in the captions are its words.
2. Each of the 197 lines has a picture in which a stranger, with the sound off, finds the thing the line names. `Misses: 0`, `Dull: 0`.
3. *Money:* at the fair a silver coin; at Giza a worn coin with no head on it; £ only as figures on paper. No gold, no heaps.
4. The title is kept by 0:30.6: a stranger who stops there says that he does not fit.
5. The gap is .20, .36 and .47 m, from one number in the code, and never above a man's knee.
6. On the north side the door is to the left of the middle in 41, 65, 66, 75 and 76, and EAST points left.
7. Nobody but the six has a face with eyes in the light, the crew at 151 excepted. Argian is the last to get his, on 15:54.8.
8. These five names stand on the screen only once the voice has said them: Mohammed, Othman, Finati, Athanasi, Argian. RECONSTRUCTION can be read on a phone.
9. The account caption is right on every line of the table in section 8.
10. `noon` in 174 is `noon` in 75 with one man missing: laid over each other, nothing else differs. The same for `deputy` in 35 and 164, and `gap` in 7 and 88.
11. No empty black frame between 0:00.2 and the last word.
12. In 7:01.7 to 7:06.7 no two frames a second apart are the same, and the light is still moving at the end.
13. A reader of Arabic has seen the wall and found nothing invented.
14. Belzoni's line on the wall has the letters, stops and frame of the photograph, and lies on it within a few pixels at 139.
15. Every hand that gives, takes, holds or points has been looked at in twelve frames.
16. `--probe` and `snaps.py` leave nothing unexplained; the planned cuts inside shots are listed.
17. No page in a picture has a page number, a running head or a second readable line, unless `pages.md` has seen it.
18. The loudest moment lies between 12:13.2 and 12:23.6; range 5 LU or more; -14 LUFS, peak at or under -1 dB.
19. A stranger, shown one still of each place in section 5, says what kind of place it is, and never "Mars", "a film set" or "a game".
20. Every picture we did not make has its line in `images/LICENCES.md`; RECONSTRUCTION is on every scene with people.

---

## 13. Gaps to research

Most important first. `story-researcher` closes them; until then the last column holds.

| | What is missing | Until then |
|---|---|---|
| **G1** | **The Arabic on the wall, letter by letter.** I found it today in the very text we cite for N: Gutenberg's edition, p.421, prints it in Arabic type (`https://www.gutenberg.org/cache/epub/77277/pg77277-images.html`, after "the annexed inscription in Arabic"). *Mohammed* and *Othman* stand in it. A note on p.422 says that its last word is misspelt in the copy. It has no row in `sources.md`: it needs one, checked against the page picture if possible, and somebody who reads Arabic | Draw no letters in the final shot. Marks for the rough stills |
| **G2** | Four measurements on pp.415 to 420 of the same text that have no row: the three blocks were "two on each side, and one on the top"; beyond the slab the passage is "not higher or wider than the first" and 22 feet 7 inches long; the white passage is 5 feet 11 high; the coffin is 8 feet long, 3 feet 6 wide and 2 feet 3 deep inside, "surrounded by large blocks of granite" | Build to these numbers, and say none of them |
| **G3** | A larger copy of the photograph of 2007, and its exact terms. "Copyrighted free use" stands on the page {G3} and nobody has checked it | Keep it small on the screen |
| **G4** | A sharper scan of the 1819 print (archive.org's largest is 2,059 by 3,000), and the library's terms | Rings of ours, as in section 8 |
| **G5** | What he looked like in 1803: the full-length engraving by Van Assen, 1804, named in `sources.md` under "Pictures to ask for" | Chin and face dark at the fair |
| **G6** | Whether the coffin could have gone in on its side. Petrie gives the width only {P2}. On its side it would pass a straight stretch, but by our own sum it could not get round the bend {P10}; no source says either. A viewer will ask | The drawing never tips it, and the film says it as his claim |
| **G7** | The printed pages of A5, A6, A8, F13, K7, K8, P1, Q13 and V1. The servers are closed to us | Our lettering only |

---
## 14. Work orders

Ready to send as they are.

### Order for `visual-director`

**Goal.** Design every shot of `06-pyramid-door` so that somebody with the sound off can say what each line says, and would stop scrolling to see the next one. It matters because the owner's first wish for this film is that picture and word hit the first time, and because gold coins under "five hundred dollars" cost us that once.

**Read, and look for:**
- `scripts/06-pyramid-door/script.md`: every `>` note is binding, "TO READ" to the letter. The first two notes are laws.
- `production-prompt.md`: section 0 (the seven laws), 5 and 6 (what each place and person must achieve), 7 (what each shot must do, on which word), 8 (type, captions, real papers).
- `pages.md`: which pages may be drawn, and exactly how they look.
- `review.md`, "For the production prompt": three notes, already worked in at 107, 112 and 160.
- `sources.md`: only for what you show as a fact. N42 to N57 are the measurements inside; D1 and D5 the only colours and shine.
- `film/rough/`: three stills of what I tried, so that you start from a frame that works.
- The two finished films, for what our figures look like. Then `studio/scene3d/film/` for what exists.
- Word times: section 7 has the important ones. `timing.json` has every line and every caption.

**Decided, not yours to change:** the words; the holds; the seven laws; the five key shots' promise, order of events and last frame; the twelve pictures that return; the numbers of the gap; which faces are seen and when; the account captions; that nothing on the wall is invented; the third column of the table below.

**Yours:** every object, material, light, lens, camera height and distance; how many set-ups a line gets; the pictures of the lines that have no note of their own (7, 10, 20, 22, 46, 47, 52, 55, 57, 59, 72, 79, 85, 88, 97, 102, 105, 108, 111, 115, 117, 122, 125, 131, 133, 155, 169, 185, 188), where section 7 only proposes; better pictures than mine anywhere outside the five key shots, if a stranger reads them faster.

**The lines that carry weight.** £ money, # number, D document, ! big word. The third column is what somebody today must be able to say, with the sound off.

| Line | | What the picture must let a stranger say |
|---|---|---|
| 1, 4 | ! | He is enormous. Those men are a pyramid |
| 2, 39 | £ | Somebody pays him one small silver coin for a ride. At 39: SIXPENCE, ONE RIDE |
| 7, 88 | ! | He does not fit, and it stops him |
| 9 | ! | Somebody left, and no name came |
| 12, 13 | D ! | A big man looks for himself in a newspaper, line by line, and is not there |
| 14 | ! | He is hurt, and says that he is not |
| 16 | £ | It is about money: a closed purse with a £ on its tag, on top of the names. No sum |
| 17 | ! | So this is he. GIOVANNI BELZONI |
| 18 | D ! | A huge old statue leaves the land of the men who pull it. It is going to the BRITISH MUSEUM |
| 19 | £ ! | One man pays. The same man gives the light to the other, who will not look |
| 21, 26 | £ | He is nearly broke: a flat purse. Then: £20,000 against LESS THAN £200 |
| 22 | ! | Nobody knows what is inside, and he cannot tell either |
| 24 | £ ! | Somebody plans to blow a pyramid up, and it costs £20,000. A plan, not a deed |
| 25 | ! | They all want to be the boss |
| 28, 30 | ! | A man waits for somebody who does not come |
| 31, 32 | D | A letter that explains nothing |
| 33 | ! | He is lying to them, and they believe him |
| 34 | ! | If he fails, he is a joke for ever |
| 35, 36 | D ! | He asks a powerful man for something. The powerful man thinks of a field. There is no field: PERMISSION TO DIG |
| 37 | # | 10 FEBRUARY 1818, a line of men too long to count |
| 38 | £ # | A day's work for one small worn coin, in a labourer's hand |
| 40 | £ # | Children do this too, for half |
| 41 | # | The stones are loose in one spot: THE MIDDLE |
| 43 | ! | Somebody has found something, and everybody stops |
| 44 | # | It goes in a very long way: a man's whole arm, then a stick as long as he is |
| 46, 47 | ! | Not a door. Somebody smashed a way in, long ago |
| 48, 49 | D # | A fine printed page says he has opened the pyramid. He has opened a hole |
| 50 | D ! | "without companions", and they are all sitting there |
| 53, 54 | # ! | A stone as long as a bed has come down where a man was. It rests on two others. He is alive |
| 56 | # | 100 FEET, and then blocked |
| 58 to 60 | ! | They wave with pistols. He has been seen |
| 64, 65 | # ! | The door next door is not in the middle, and he dug in the middle. EAST |
| 66 | # | The same loose stones again, ABOUT 30 FEET away |
| 69, 70 | ! | They whisper a word about him: madman. It stops when he comes |
| 72 to 74 | # | One dark block, then three. It looks like a doorway |
| 75 | # ! | 2 MARCH 1818, NOON: the door, and everybody sees it |
| 76 | £ # D | Three weeks, no gunpowder: the £20,000 paper is in the sand. The old print shows the wrong hole and the right door |
| 77, 78 | # | A long way down, and too low: 4 FEET, 6 FEET 6 |
| 80 | D ! | The end. A wall |
| 81 | # | It hangs 8 INCHES up, on small stones. Somebody put them there |
| 82, 83 | # | There is more than 3 FEET of room above it, so it can go up |
| 84, 85 | # | He could carry eleven people, and in here two men cannot move |
| 89 | D | "on account of his bulk". And it is not funny |
| 90 | ! | Another man goes instead |
| 92 | D | One sentence, and nothing else on two pages |
| 97 | ! | An empty room |
| 99, 100 | # | Somebody measures. The box is wider than the way in, by LESS THAN 1 INCH |
| 102 | ! | First the box, then the pyramid on top of it |
| 103, 104 | ! | It was locked for ever. It has been forced |
| 109 to 112 | D ! | There is writing from before him. OPENED. MOHAMMED, STONE-CUTTER. OTHMAN |
| 114 | ! | He has lost something, and nobody has taken it |
| 116, 117 | D ! | He could hide it. He has it copied, and watches every letter |
| 118 | D | Those names go to London in his own report |
| 120 | D ! | The boss could have kept it, and gives it to BELZONI |
| 121 to 123 | D # | He has put his own name on a wall, with the day of the door |
| 125, 137 | ! | Two names. Then one of the walls is bare |
| 127 | D # | Bones in a tray, and a guess on a card: KING CEPHRENES? |
| 130, 131 | D ! | An expert writes that they taste of salt. How does he know? |
| 132 | ! | The king is crossed out: OX |
| 139 | D # | A real photograph: his name is there. 2007 |
| 140 | D | The other name is only on this sheet now |
| 142 | D | Those two have names in the book |
| 144, 145 | D ! | "An Arab". That is all he gets |
| 149 | ! | Armed men are coming, though two of the guns would not frighten anybody |
| 150 | £ # | They were owed four coins and have two: 2 PIASTRES A DAY, WE EARNED 4 |
| 152 | ! | One man slips in while the others quarrel, and nobody sees |
| 155, 156 | D ! | The book says "We". But we saw one man |
| 160 | D ! | This man has his name on a book, and "I" in it |
| 167, 168 | ! | He says friends. The other one says servants. He has no idea |
| 172, 173 | D # ! | There is a second book. The first man is dead and cannot answer it |
| 174, 176 | # ! | He was not even there. He was third |
| 177 to 181 | D ! | One thing for him, one against him, and the last fits both |
| 184, 185 | D ! | The only other proof blows away |
| 189 | £ | The two coins, one over the other: SIXPENCE |
| 191, 192 | # D ! | Third, second, first. He has a face, and a name: ARGIAN |
| 193 | # | Tall and thin as that fish |
| 195, 196 | ! | The giant is looking on, and the light goes away from him |

**One example of the quality we want.** Key 2 in section 7.1. What makes it good: one light on the far side of a stone tells us that somebody is there, that he is not Belzoni, and that Belzoni cannot follow, and the words then only have to confirm it.

**Done means:** `shotcheck.py` and `storygate.py 06-pyramid-door --step design` pass, all 197 lines have a shot, and you have drawn and looked at stills of the three hardest: `gap`, Argian's face, the five men. Say which you have seen working and which not.

**Worth:** about 185 set-ups in eleven places and five flashes. A third of your care on the five key shots, a fifth on 7.2. No shot planned above 1.5 s a frame without a reason, and never more than 40 s of film above it.

**If it runs over, drop in this order:** the flash of the fair in 34; the board in 173; the eleven people in 84; Siberia; the French crowd to eight men; the room next door to a change of box. Never the five key shots, the coins, or the wall.

### Order for `sound-director`

**Goal.** Make somebody who is not looking know where they are, how big it is and who has just left, so that the five quiet seconds under the slab hold them instead of losing them.

**Read, and look for:** `script.md`, for the sounds in the `>` notes, the voice marks and nine holds; `production-prompt.md`, section 9 (what is asked), 10 (where the surprises fall), 7.1 and 7.2 (contacts, to the tenth of a second); `design.md`, for what is finally seen; `timing.json`; `scripts/04-mariana-trench/film/score.py`, for how we write one, and lesson 9 for what was wrong with it.

**Decided:** the returning sound is a body going through a gap, cloth on stone, going away. The loudest moment is the shouting at 12:22.6. One man breathes through the whole hold 7:01.7 to 7:06.7. Nothing under the voice from 8:42.0 to 9:17.2. The one great stone sound at 3:55.6. The feet are out of hearing before the last word, and after it there is nothing.

**Yours:** whether there is music at all and where; every sound's making; the levels; the rooms; what stands in for a crowd if a crowd cannot be made.

**An example of the quality:** *line 58, "somebody" 4:27.7: a white puff, no sound. A good second later, on "pistol" 4:28.7, a small dry crack with a long, soft tail from three sides. Why: the silence in between is four hundred metres of desert, and nobody has to say how far it is* (the distance is our estimate from the map; scenery, not a claim).

**Done means:** `sound.md` passes the gate; `score.py` runs on v7; `synth.py` lists no line with the bed nearer than 10 dB and no swelling pause; range 5 LU or more; the loudest second of the film is in line 151. Then say what a person should listen to first, since you cannot.

**Worth:** the crowd without words and the cloth on stone get half of the time. About five effects in ten seconds at most.

**If it runs over, drop:** music before anything else; then the London rain; then the ship's cabin. Never the breath.

### Order for `film-builder`

**Goal.** Build the film from `design.md` and `sound.md` so that nothing in it jumps, floats, passes through something else or arrives late on its word. The owner will watch for exactly that, and wants it right the first time.

**Read, and look for:** `production-prompt.md`, section 11 (what to build, on which file, in which order), 7.3 (cameras that must return to the pixel), 7.4 (joins; `in=0` on every chapter), 0.7 (east is left); `design.md`; `sound.md`; `script.md`; `studio/scene3d/film/film.js` for `MOD`, the fades and the look words; `cast.js` and `face.js`, which you will extend; the build notes of the London test, for the faults that stills did not show.

**Decided:** words, order, times of the voice, the seven laws, the numbers of the gap, the on-screen words, the account captions, what returns.

**Yours:** how it is made; the names of sets and cameras beyond the twelve; how a crowd, a robe and a crawling man are done; the order of work after the first four stills.

**An example of the quality:** *the workman takes the candle (6:59.2): his hand comes in with the palm open, the light on it grows as it nears the flame; the fingers close on the wax before the other hand lets go, .2 s with both on it; the flame leans back when it is carried, and every shadow on the wall moves with it.* Twelve frames show a man taking a candle, and not a candle changing owner.

**Done means, the first time you are called:** three stills of every shot, named for `silent.py`; the three hard stills and the coin strip looked at first; a strip for each of these: the climb (3), the coin (2 and 38), the purse (16), the lamp pushed over (19), the stone (52), the straw (82), the candle taken (90), two soles going under (90), the lid (103), the pen (117), heels in the sand (152), the bow and the nod (168), Athanasi scraping past (175), Argian unfolding (192, 193). **The second time:** the film, with `Jumps: 0` and `Open: 0`.

**Worth:** 23,600 frames, about 100 minutes of drawing with four processes. Never two render jobs at once. Hands and people first: they are half the risk.

**If it runs over, stop and report before you build, and propose the cuts in section 11, last column, from the bottom up.** Never a shot that says "about right" where the word names a thing.

---

## Rules used

| skill or rule | where | what it changed |
|---|---|---|
| director, "one bright spot; when the story moves to a new thing, the brightest spot moves there first" | section 0, law 1; line 19, *credit* | Light was a mood for each place. Now it is the film's argument: a face is lit once somebody has written it down, and Salt gives Belzoni the lamp |
| director, "cover the words: can a stranger say what happened?" | key 1, 0:16.0 | Five lit men from the front showed two faces that we may not show, and no triangle. The sun behind the canvas makes them one black shape, which is a pyramid |
| director, "it arrives just after the action, never before it" | lines 21 and 193 | The camera used to find the top of the pyramid while he was still sitting down. Now it gets there after "looks up", and Argian leaves the frame on *height* |
| lesson 31 | lines 2, 16, 24, 26, 38, 150 | Money was "a coin" or "a purse". Now each says which: silver with a head, worn without one, £ on paper and nowhere else, and two empty places where two coins are owed |
| lesson 32 | lines 19, 33, 35, 116 | The script's open hand on *credit* was a gesture. Something changes for somebody now: the light changes sides, the watchers look the wrong way, a grey word turns white, a name goes dark and comes back |
| lesson 13 | lines 38, 44, 163, and the rule of faces | Belzoni might have ended up with the stick in his hand. The arm and the stick are the workman's (Q4), the coin leaves Belzoni's hand, and the interpreter gets an empty place in 35 and 86 before he may stand in it |
| rule 7 | line 64, 4:56.4 | "The door is not in the middle" was to be a flat drawing. I worked it out: 3% of the width, which nobody sees. Now we stand at the foot of the wall and look up |
| rule 10 | 4:01.4 to 4:04.4 and 7:01.7 to 7:06.7 | In both silences the picture now holds two answers: a lid of stone that may have a man under it, a light that may or may not come back |
| rule 14 | keys 2 and 5, section 11 | The set of the slab was one of eleven. It carries the title, the longest silence and the last minute, so it is built third and drawn first |
| rule 15 | line 126, and 192 to 194 | I could have let two things pass: the note asks for daylight where there is none, and the name rests on one hostile witness. One is mended in section 5; for the other the caption goes up |

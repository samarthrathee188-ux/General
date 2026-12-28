# Sound: He Found the Pyramid's Door. He Couldn't Fit

Script: e194e3e6b5fd

By `sound-director`, 28 December 2026, for `film-builder`. Everything here is already built: `film/score.py` makes the whole sound from the recording v7 in two to four minutes, with the sounds of `film/new/snd.py`, on `studio/scene3d/film/synth.py`. Nothing was downloaded or bought, and no sound file is in the repository. **Nobody has listened to it yet.** What stands here about loudness, length and pitch is measured or computed; what it is *like* is for the owner's ears.

**How to read it.** "When" is a line of `storygate.py --lines` and a word, or a word and the seconds after it. Levels are dB against the narrator's voice, for the loudest twentieth of a second, as it ends up in the mix. The exact times are in `film/hits.json`.

## For the film-builder, first

1. **One list of contacts for picture and sound: `film/hits.json`.** It holds every moment at which something touches something (*42 the block lands*), and every run of them (each hatchet blow, each drag of the man under the slab, each bead, each step), to the thousandth of a second. `score.py` writes it. **Take your keys from there and not from the times in `design.md`:** then picture and sound cannot drift apart. If a picture has to move, change that offset in `score.py`, run it again, and both have moved.
2. **Fourteen words begin later than `words.json` says.** The recogniser puts its mark in the closed lips before a hard sound. I measured the voice itself: *down* (52) .26 s later, *ploughed* (35) .18, *Pieri* (142) and *business* (119) .16, *dropped* (103) .15, *companions* (50) .14, *pounds* and *explosions* (24) and *Argian* (192) .12, *opened* (110) .11, *bulk* (171) and *granite* (72) .10, *papers* (184) and *crystals* (94) .08. `hits.json` has them right.
3. **The falling stone moves by .3 s.** `design.md` lets it go at 235.6 and land at 236.05: that is in the middle of the word *down*, which is only spoken from 235.82 to about 236.4. Now it lets go at 235.92 and lands at 236.35, still .43 s for .9 m. The word is out, and then the blow.
4. **The last leaf lands on *slab*.** Three leaves of one second each from 696.9 end at 699.9 and miss the word by more than a second. The leaves overlap now: 696.75, 697.25, 697.69; the third comes down on 698.49.
5. **Breath and ribs.** In the five seconds (after line 90) the man at the levers breathes out at + .18, in at + 1.62, out at + 2.70, in at + 4.02, the last one half as deep. His ribs follow this and not an even 2.6 s. The light under the slab sways at each of the ten drags in `hits.json`.
6. **The twelve steps of the last shot** are .555 s apart from 973.3, not .6: the light is a point when they stop.
7. **Belzoni must be seen to shout at noon** (line 75, `noon`), with his whole chest, a beat after the others. His low voice is the one that is missing in line 174.
8. **No picture may ask for a voice that is not here.** If a mouth moves near the lens anywhere but in lines 166 and 168, tell me: I have no single voice that I would put close to a listener.

9. **To make it again:** `python scripts/06-pyramid-door/film/score.py $DATA/timing.json $DATA/vo.wav mix.wav`, then `bash studio/scene3d/film/master.sh mix.wav master.wav`. Two to four minutes and 5 GB of memory: not beside a render that fills the machine. If the voice is recorded again, take new `words.json` first, and look at the fourteen words of point 2 again (`LATE` in `score.py`).

## The arc

Loudness 0 to 10, against the other chapters. The last column is measured: the sounds alone, without the voice, dB against it (the usual level, and the loudest .4 s).

| Chapter, lines | | How full, what plays | The room | Measured |
|---|---|---|---|---|
| 1 The giant, 1 to 10 | 5, then 1 | A full tent, a laugh; cut dead; then one man's cloth and breath | Canvas; open desert; granite corridor | -26; -7 at 0:17.0 |
| 2 Other people's names, 11 to 20 | 3 | A finger on paper in a room with a street outside; one lamp | Behind a lattice, dry | -24; -12 at 0:46.7 |
| 3 The shade of a stone, 21 to 27 | 3 | Wind that gets thinner; one knock; a chair falls | Open; a room at night | -27; -14 at 1:52.1 |
| 4 A little private business, 28 to 36 | 2 | Slow water; beads; the end of the laugh | A river bank; one lamp | -24; -13 at 2:35.7 |
| 5 Sixpence, 37 to 50 | 4 | Hatchets, the sound of the days; they stop at once | Open, stone on both sides | -30; -12 at 3:47.1 |
| 6 The hole, 51 to 57 | 7, then 1 | Grit; the one great stone; dust | Rubble: no echo at all | -26; -4 at 3:56.5 |
| 7 Hello, 58 to 61 | 3 | Two small cracks far away and one near; wide air | Open, with an answer from three sides | -25; -12 at 4:37.9 |
| 8 Next door, 62 to 76 | 1, rising to 7 | One man's steps; a string; a whisper; a pulse; the shout at noon | Open | -29; -2 at 5:45.4 |
| 9 Nothing beyond this, 77 to 92 | 4, down to 1 | Stones handed on; levers; then cloth and one breath | Granite corridor; at the slab it has no room behind it | -32; -10 at 6:42.3 |
| 10 Two or three paces, 93 to 105 | 3 | Three paces and a hall that answers; pens; two pins | The great room, five seconds of echo | -32; -14 at 7:29.1 |
| 11 The wall, 106 to 115 | 1 | A hand on plaster; then a flame | The great room goes away | -30; -21 at 8:39.6 |
| 12 His own pen, 116 to 125 | 2 | A reed pen, a seal, a drop of ink | The great room; Salt's table | -32; -13 at 10:00.3 |
| 13 The king, 126 to 133 | 3 | Rubbish flying; china; a ship; rain; one stroke | Changes four times, on the cut | -31; -13 at 10:46.3 |
| 14 Two walls, 134 to 140 | 2 | Other shoes, a squeaking lamp, a chain, a shutter | The great room, emptier each time | -32; -15 at 11:17.6 |
| 15 The page about the slab, 141 to 145 | 1 | A book, three leaves, two ticks, and no third | A table | -34; -11 at 11:38.1 |
| 16 The hole in the sand, 146 to 161 | **10, line 151** | Sand, spades, many feet, the shouting; then a door shuts, and one breath | Open sand; a small hole; a temple | -25; +7 at 12:23.4 |
| 17 The third man in the room, 162 to 186 | 4 | Beads; noon with a voice missing; three knocks | Every room again | -25; -11 at 14:28.5 |
| 18 The candle, 187 to 197 | 2, to 0 | A breath, two coins, a candle set down, bare feet going away | The other side of the slab | -36; -14 at 15:41.3 |

**The biggest turn, the wall, a line for each beat:**

- *Arabic* (109): 1. The two last steps are over, and the hall's air goes out under them.
- The hold after 109, 2.5 s: 1. A flame. His shadow stops, and so does he.
- *opened* (110): 0. The voice and a flame. His arm sinks, and there is no sound for that.
- *A stone-cutter* and *Mohammed* (111): 0. The flame.
- *Othman* and the old hole (112): 0. The hole has no sound of its own; the flame goes on over it.
- *those small stones* (113): 0.
- His face (114, 115): 0. No breath in at *here before him*, though `design.md` has one: for these 32 seconds the order asks for a flame and nothing else, and it is right. The next sound is his boot, in line 116.

**The line up to the 10.** Sand (717.6) becomes spades, spades become many feet, the feet come nearer for eight seconds, iron joins them on *swords*, two coins tick, two do not. Then the mouths open. No sound before it stands above his voice for as long as .4 s.

## The returning sound

**A body goes through a gap: cloth on stone, going away.** One maker, `crawl`: a drag, a knee, a drag, a knee, each one quieter, duller and with more of the corridor in it.

| Where | Who, and in what | What is different |
|---|---|---|
| 7, 8 (*him*, *somebody*) | First a shoulder in wool that **stops**. Then linen that goes away, twelve drags | Planted: the stop is his, the going is the other man's |
| 88 | The same shoulder, the same sound, the same stop | Nobody is on the other side yet |
| 90 and the hold | Linen, ten drags, made with nearly the numbers of line 8, only nearer | It fills five seconds, and is still going when the voice comes back |
| 91 | Three drags, nearer | The only time that anybody comes back |
| 93 | Wool, stuck, a seam, boots | Now he goes through, and it sounds like work |
| 152 | Linen on sand, four waves | A soldier, and a door has shut on everybody who could have seen it |
| 175, 176, 180 | Skin; then linen, linen, wool; then the same skin at Thebes | Who comes first, second and third, for the ear |
| 187 | One stroke | He is in there |
| **196, 197** | Linen and bare feet, twelve steps | **Completed: for the first time it goes away from us, and we stay behind with the giant** |

Three small things come back with it: the **sixpence** (2, 39, 189), the **page** (11, 143), and the **breath** of the first minute (30.6, line 187, and from the other side in 195).

**Music, as little as the story allows: a little over one minute of sixteen.** What it knows and the viewer does not: *somebody is missing in the middle.* Two low strings, D and A, stand under the deputy's lamp in line 35, and the note between them is not there. In line 165 the interpreter stands in the gap, and the note comes in, F. In the quarrel of the two books the fifth is empty again and sinks a tone at each knock. Besides that there is one plucked string, which belongs to the film's own drawings (64, 65, 67), and one pulse (73 to 75). None at the slab, at the wall, on "An Arab", or after line 181.

## Silences

| when | what stops | how long | what the viewer hears instead | why there |
|---|---|---|---|---|
| The cut into line 5 | The tent, in the middle of a laugh, within 4 ms | .3 s with nothing at all | The narrator, alone in the open | A joke turns into the biggest thing in Egypt |
| 43, *entrance* | Every hatchet within half a second, then the wind | 1.6 s | The last word, and the lowest air of the film (-45) | All of them hold their breath, so we do too |
| **The hold after 90** | Everything but two things | **5.0 s, the longest** | Linen on stone going away and one man breathing, to the last tenth of a second | The film's one question: who is that? It is never empty: on a loudspeaker without bass (under 300 Hz) no stretch under -45 dBFS is longer than .1 s |
| The hold after 109, to the end of 115 | The hall, his feet, his sleeve, his breath | 2.5 s alone, then 31 s under the voice | One flame | The biggest turn. He has nothing to say, and we do not say it for him |
| 197, before *wrote* | Feet, linen, corridor, and then the floor under them | To the end | The last two words, and nothing after them | It goes out of hearing just as the voice says that nobody wrote it down |

Smaller stops, each with its cause in the picture: the finger at the empty column (13), the grit before the stone falls (52), the hatchets half a second before line 62, *madman* (70), a quarter of a second before noon (75), *nothing* (97), the beat after *ox* (132), "An Arab" (144), the beads on *Athanasi* (170), the empty place at noon (182).

**Everywhere else there is air.** Under the whole film lies one floor at -45. I had left sixteen places without any, one of them more than four seconds long, and found them only by measuring: a pause with nothing in it is not quiet, it is a hole. The floor is gone in two places only, the cut to Giza and the end.

## Cues

#### 1. The giant

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| film's first frame, until the cut to Giza | a packed booth | thirteen people who mutter and shift, canvas moving; half as loud while the coin is on the screen | `crowd mutter`, `wind`, room `tent`, -19 | there is something to hear in the first half second (S10) |
| 1, .2 s before its start | he gets up, and goes on getting up | a chair that creaks under him for 1.75 s and then has nothing left to carry | `creak` 360 Hz, 14 to 40 slips a second, -11 | his weight, before his face |
| 2, *sixpence* | the sixpence on his palm | one small bright tick, and a smaller one when the coin tips over | `coin silver`: 5.9, 8.7, 11.9 kHz, dead in 25 ms, dry, -9 | the ear must know it again at *ride* and at *sixpence* in line 189 |
| 3, *on* and 3, *shoulders* | two men land on his shoulders | two soft blows, left and right | `thud` 130 and 150 Hz | each man has his own word and his own side |
| 3, *tall* + .2 | the thin man runs in | four quick steps on boards, then two slaps of thin hands 3, *hanging* | `step plank`, `thud` 210 Hz with skin | we hear that he is light. He is the same man as the bare feet of the last line |
| 4, *The* and 4, *showman* | the showman, and the crowd on its feet | one stick on a board; then benches, boots and coats for .7 s, from left to right | `wood knock`, twelve times `wood`, `step plank` and `cloth`, -14 | sixty people make the foot of the pyramid, and we hear them get up |
| 4, *pyramid* + .3 | the tent laughs | eighteen people, each at his own speed; under the word it is small, after the word it is big | `crowd laugh`, -3 at the cut | the pyramid is a joke for one second |
| 5, its start | the men are a real pyramid | the laugh is cut in the middle of a breath; .3 s of nothing, then wind | `hush` in 4 ms | silence 1 of the table above |
| 6, *slab* + .1 | he leans on the wall | one dull knock in a stone corridor | `thud` 95 Hz, room `passage` | from here on the air is granite: narrow, higher than a room's |
| 6, *They* and 6, *room* + .1 | two heaves | iron finds the edge, granite grinds, drops one centimetre; a small stone is tapped in | `heave`, `tap2`, -9 | the machine of lines 86 and 87, heard once before we need it |
| 7, *him* | his shoulder meets the slab | wool over stone, and a stop in one frame. After it nothing, not even air | `SHOULDER`: `cloth` cut off at .755 s, `thud` 105 Hz | the title of the film is a sound that stops. Line 88 uses the very same sound |
| 7, the hold | light under the stone | one long breath out, one in | `BREATH`: `breath`, longer throat | the breath of the first minute: again at 187, and turned round at 195 |
| 8, *somebody* | somebody else goes in | linen on stone, a knee, linen, a knee, for eight seconds, each one further; gone when the light is | `crawl` twelve drags, .16 to .97 away, -15 | **the film's sound, planted** |
| 11, .2 s before its start | his empty hands, then the newspaper | a page turns .2 s before the picture does | `paper turn`, -10 | it returns, slower, in line 143 |

#### 2. Other people's names

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 11 to 17 | Cairo behind a lattice | people without words, a hoof, a pan, all further away than the paper | `street`, -23 | the world goes on without him |
| 12, *Everything* | his finger under the lines | dry skin on paper, six times, quicker and quicker | `paper smooth`, -19 | we hear him look |
| 13, *mention* | the white space at the end | the finger stops, and the street stops with it, until line 14 | `hush` | nothing is what he finds, so nothing is what we hear |
| 14, *that* | the page in his fist | 1.7 s of paper giving way | `paper crush`, -13 | "a little" vexed |
| 15, *people*, 15, *in*, 15, *he* | three taps | a finger end on paper | `thud` 240 Hz | he counts them off |
| 15, *Siberia* | a desk in the snow | the room is gone: thin wind, and a pen far too near | `wind`, `pen` hard, -13 | one second of the wrong place, by ear as well |
| 16, *money* | the purse on the names | something soft and heavy with metal in it | `purse`, 115 Hz and four small coins, -7 | the word *money* lies on it |
| 18, *digs*, 18, *to* + .2, 18, *thinks* | three pulls on the ropes | rope that sticks and slips; wood groans; water slaps when the boat goes down 18, *British* | `creak`, `wood`, `water` | the weight of what is leaving |
| 19, *Belzoni's* + .4 | Salt pushes the lamp over | its foot scrapes for .9 s and stops a tenth of a second **before** the word; it stands on *credit* | `scrape`, then `wood put`, -10 | the breath before *credit* that the order asks for |

#### 3. The shade of a stone

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 21 to 23 | the pyramid has no end | the wind loses its low part while we climb, and stays thin | two `wind`s, one fades into the other | height without a note of music |
| 21, *money* | his purse | one clink | `purse(1)`, -11 | that is all of it |
| 22, *hollow* | he knocks on the pyramid | one dry knock with no echo, and the wind draws back for a second | `stone` .13 m, -7 | he asked, and it says nothing |
| 23, *found* | the last notebook shuts | small and alone, after five far ones | `paper drop`, -11 | the whole crowd of scholars has finished |
| 24, *pounds* + .2 and *explosions* | the line runs to the middle of the drawn pyramid | a quill that hurries, and spits | `scrape`, `grains`, -9 | the only explosion in the film is ink |
| 25, *charge* | the chair goes over | wood falls and bounces once; the voices behind the door stop dead | `wood fall`, -7; `mutter` behind `door` | nobody is in charge, and we hear it as embarrassment |
| 27, *behind* + .2 | a stone comes down the heap by itself | seven knocks, quicker and quicker, then still | `rolling` .2 m, -11 | something back there is loose. He heard it too |

#### 4. A little private business

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 28 to 32 | the wrong end of the Nile | slow water, a lap every two seconds | `water`, -21 | Salt has time, that is his trouble |
| 28, *else* + .1 | he shuts his watch | one bright snap | two metal tones, -11 | |
| 29, *great* + .2 | six men push the coffin | chests let go one after another, and no stone moves | `hah`, five of them | the missing stone sound is the point: his giant is not there |
| 30, *back* | the boat | wood bumps wood, three steps on a plank, and then only water | `wood bump`, `step plank` | we wait for the heavy step, and it does not come |
| 33, *out* | the donkey with the tent | 22 small quick hooves, from left to right and away | `stone` .05 m, panned | the lie works behind their backs |
| 34, *laughter* | "the laughter of all the world" | the laugh of the tent goes on from the very sample at which it was cut off in line 5, .95 s, then none | the same `LAUGH`, -10 | he knows that sound from work |
| 35 | the deputy's lamp | beads, one a second. Under them two low strings a fifth apart, hardly there, and the note between them is missing | `beads`; `strings` D2 and A2, -23 | in line 165 the missing note comes in, with the missing man |
| 35, *ploughed* | *ploughed* | the beads stop; half a second of a lark | `hush`, `bird lark` | a field, by ear |
| 36, its start | bare rock | the lark is cut off; wind | `wind`, -21 | |

#### 5. Sixpence

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 37, *February* | the men | seven hatchets, each at his own speed between 1.5 and 2.1 s, never two within .09 s | `dig`, -16, later -24 | the sound of the days; it can only stop once |
| 38, *piastre* | the worn coin | the same movement as in the tent, more than an octave lower | `coin worn`: 2.5, 3.9, 5.6 kHz, -9 | a day's work |
| 39, *ride* | the sixpence beside it | the bright tick of the tent, the same sound | `coin silver`, -10 | *one ride*. The ear does the sum |
| 40 | the children | the hatchets are gone. Bare feet, .32 s a step, and one basket | `step bare`, `creak` | the only place in the chapter without iron. Nobody tells us what to feel |
| 41, *looser* | the stones run | small stones sliding, the last one alone | `slide` seed 271, -10 | the same sound, note for note, 120 seconds later, over the right place |
| 42, *broken* | the blade breaks | hard, bright, wrong; .8 s later it falls among the others | `iron snap`, -6; `iron blade` | |
| 43, *starts* + .2 | somebody shouts | one man, far off, one open vowel | `person shout`, room `giza` | the only single voice in the film, and it is far off |
| 43, *he's* + .1 to 44, its start | *entrance* | every hatchet dies within half a second, then the wind goes too: 1.6 s | `hush` | silence 2 of the table |
| 44, *and* + .2 | the stick | it scrapes, slower and slower, and never knocks against anything | `scrape`, dead room | a long dark, told by a knock that does not come |
| 45, *evening* | the stone rolls out | half a metre of stone, four heavy knocks | `grind`, `rolling` .6 m, -10 | |
| 49, *hole* | the hole | grit runs out | `grains`, -13 | what he has opened |
| 50, *companions* + .1 | the men have sat down | nine breaths out, from left to right, none together | `breath` | "without companions" |

#### 6. The hole

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 51 | they go in | knees on rubble, dead air | `crawl` heavy, room `rubble` | a hole swallows sound; the granite passage gives it back |
| 51, *hanging* | a thread of grit from one block | very fine, even, for three seconds | `sand`, -19 | it is the block that speaks |
| 52, *comes* | nothing has moved | **the grit stops** | `hush` | worse than any noise. The viewer looks up before the digger does |
| 52, the *d* of *down* + .1 | the block lets go | nothing at all | | |
| 52, the *d* of *down* + .53 | it lands | low, short, dead: 20 dB down after a quarter of a second; a few small stones after it | `fall`: 80 to 46 Hz, a body of 200 to 630 Hz so that a telephone has it too, +2.6 | the one great stone sound of the film. The word is over when it lands |
| 53, and the hold after it | dust; the pick with no hand on it | dust only, sinking | `sand`, -19 to -24 | nothing under the voice until line 54 |
| 53, the hold + 1.3 | one small stone | rolls, stops | `rolling` .07 m, -13 | is anybody there? |
| 53, the hold + 2.7 | dust | somebody breathes in, short | `breath` in, -13 | yes. A quarter of a second before the voice says it |
| 55, *pull* | they pull him out | heavy cloth over grit | `cloth`, -13 | |
| 55, *back* + .1 | he laughs | four puffs of air without a voice | `breath` .13 s | relief, and nobody has to act it |
| 56, *roofs* | six drawn stones | six short scratches of a pen, .15 s apart | `scrape` | the drawing closes as the roof did |

#### 7. Hello

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 58 | he packs | wind, and a rope wound four times | `wind`, `cloth` thin, -20 | nobody knows about him yet |
| 58, *somebody* | the puff on the Great Pyramid | nothing; the wind draws back and the rope stops | `hush` to .3 | the second in between is the distance (our estimate; scenery, not a claim) |
| 58, *pistol* | *pistol* | a small dry crack, and then the desert answers from three sides, after .4, .9 and 1.3 s | `pistol` far, -9 | |
| 60, .3 s before its start | they wave | the same again, later and further | `pistol` far, -15 | late sound is far sound |
| 60, *back* | his own shot | close, hard, no tail | `pistol` near, -4 | his is here |
| 61, *Cairo* + .1 | the hats go to Cairo | fourteen steps by many feet, each further | `step grit` | by tonight everybody knows |
| 61, *to* + .7 | half a second before the picture | the hatchets just end | `dig` and `wind` end | the next chapter begins in the ear |

#### 8. Next door

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 62, *marked* | a stone rolls behind him | six knocks and still | `rolling` .25 m, -11 | the heap has no more to say |
| 63, *Great* | he goes to look | eleven steps, alone, and his palm on the wall | `step grit`, -15 | after all those men, one |
| 64, *middle* | the line lands beside the door | one gut string, plucked once, very dry | `string` D3, -8 | the film draws a line, and the line has a sound |
| 65, *middle* | the line goes into his hole | the same string, one tone lower | `string` C3 | wrong place, wrong note. Nobody has to say so |
| 66, *marks* | the second patch of stones | the stone slide of line 41, the same sound | `slide` seed 271 | "the same marks" |
| 67, *pyramidical* | the corner of his mouth | the string again, a fifth above where it fell | `string` G3, -13 | for the first time it plays for him |
| 68, *word* to 68, *hearing* | the word runs along the line | breath only, four times nearer, with no voice in it | `whisper` | a whisper has no words here, and *Magnoon* itself is spoken over nothing |
| 70, *madman* | *madman*, his shadow | whisper and hatchets stop; .4 s later all of them hack away, much too busily | `hush`, `dig` twelve men | |
| 72, *day*, 72, *come* + .1, *granite* | the hatchet | thud, thud, and then it rings | `iron thud`, `iron ring`: 2.9 and 4.6 kHz, -5 | one word that you can hear |
| 73, *big* + .2 to 75, *at* + .1 | two more days | a low plucked string every .58 s, no tune; from line 74 a second one between the beats | `pizz` D2, A2, -19 to -16 | `urgent` is a pulse (S9). It is the only pulse of the film |
| 75, *noon* + .3 to 75, *door* | the last stone | half a metre of stone rolls out, and the pulse is not there any more | `grind`, `rolling`, -9 | |
| 75, *door* + .3, until the crowd | everybody looks in | nothing, for .28 s | `hush` | the breath before a crowd shouts |
| after 75 | thirty people are glad | thirty voices on open vowels, and one big low one: Belzoni | `crowd glad`, `deep_voice`, -1.5 | the brightest place. **We must notice the low voice here, because in line 174 it is missing** |
| *gunpowder*, 76, *all*, 76, *all* + .4 | the sheet; two rings on the print | a bare foot on paper; two dry ticks | `paper crush`, `tick` | |

#### 9. Nothing beyond this

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 77 | the day becomes a dot | the gladness of noon behind a lid, gone in two seconds | the same crowd under 700 Hz, room `door` | we leave it, it does not stop |
| 78, *six* | his back finds the roof | wool on granite, half a second | `cloth` heavy, -10 | four feet high |
| 79, *and* | the last stone goes | it rolls away, and he breathes out for a long time | `rolling`, `breath` | |
| 80 | the slab | **the corridor has no room behind it any more**: its air stops | from `granite` to `quiet`, -35 | "nothing beyond" |
| 81, *all* to 81, *inches* | his hand goes under | the foot of the lamp, his sleeve, his nails on the underside | `scrape`, `cloth` | |
| 81, *off* + .4 | the gap | a thread of cool air, only just there | noise from 700 to 2,600 Hz, -33 | something is open behind it. The voice has said so already |
| 82, *pushes* | the straw | four pushes of a thin dry whisper, and then a tick | `scrape` 3.8 to 11 kHz | it goes on longer than it should |
| 83, *slab* + .2 and 84, .2 s before its start | the slab in the drawing | granite slides up for .6 s, comes down once | `grind`, `stone` 1.6 m | how a wall sounds when it is a door |
| 84, *stage* + .2 | a stage in London | a drum roll that breaks off on *eleven* | `thud` 17 a second | |
| 85, *even* | an elbow | it meets granite | `thud`, -11 | "can't even move" |
| 86, *lift* and 86, *and* + .1 | the levers | the heave of line 6, near now, four chests; two taps after each | `heave`, -7, `tap2` | |
| 88, *Belzoni* | his shoulder, again | the sound of line 7 | `SHOULDER`, -8 | the title for the second time. Then two seconds of nothing |
| 89 | nobody laughs | a flame, and he works himself back out | `flame`, `cloth` | **no sound comments on it** |
| 90, *under* | two soles go under the stone | linen on stone, a knee, going away | `crawl` ten drags of .635 s, the same maker and nearly the same numbers as in line 8, only nearer, -8.5 | the film's sound, on this side for the last time |
| 90, the hold | nobody at the levers moves | the drags go on, further, duller, more corridor in them, two thirds of the way out when the voice comes back; one man breathes out, in, out, in | `breath` at + .2, + 1.6, + 2.7 and + 4.0 s, -16.5 to -18; the air of the corridor above 320 Hz, -31 | silence 3 of the table. It must never sound as if the player had stopped |
| 91, *comes* | the light comes back | three drags that come **nearer**, a candle set down | `crawl` backwards, `stone` | the only time that somebody comes back |
| 92, *that's* | his book | a page lies down | `paper settle`, -14 | that is all |

#### 10. Two or three paces

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 93, *of* | the candle burns down | two hours of levers in half a second, six blows | `iron set` | |
| 93, *Belzoni* to 94, .3 s before its start | he goes through | heavy wool, stuck; a jerk, a seam rips; boots | `cloth`, `grains`, `thud`, -9 | what it costs him to get where the other man just went |
| 94, *crystals* | the salt | dry crackles that thicken and thin out as the candles pass | `grains` 3 to 11 kHz | the only lovely sound in the pyramid |
| 95, *takes* to 95, *stands* | the great room | three paces and his feet together; **the room answers each one, for almost five seconds** | `step grit`, room `chamber`, -10 to -7 | we hear how big it is before we see it |
| 95, the hold | he stands still | one breath, and the room is still answering | `breath` in `chamber`, `flame` | |
| 97 | nothing | on *nothing* the air of the room is gone, until line 98 | air ends | |
| 98, *walks* + .1 | he walks to the end | seven steps; the last one stops half-way | `step stone` | he has nearly trodden on it |
| 99, *measures* and *wide* | Petrie's rod; the drawn coffin | brass set down twice; stone touches stone with a click | `modal`, `stone` .09 m, -8 | a drawing that fits or does not fit, by ear |
| 101, its start to 102, *top* + .1 | the drawing grows | one pen, four, fourteen, and they stop together with the last stone | `pen`, -19 to -14 | the only place where the film gets quicker without a voice that is `urgent` |
| 103, *When*, *dropped*, + .4 | the lid | granite slides for .9 s; two pins, one after the other | `grind`; two short stone tones with a thud under them, -6 and -7 | "we hear both" |
| 103, *stuck* | somebody tries it | a short push, and nothing | `grind` .14 s | locked |
| 105, *gave* | the lid is half off | a splinter breaks | `modal`, -12 | |

#### 11. The wall

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 106, *Now* + .2 | his hand on the plaster | dry skin, crumbs; it stops at a crack and goes on | `cloth skin`, -19 | he is reading with his fingers |
| 107, *stop* + .1 | he does not stop for the coffin | two steps, further off | `step stone` | the king is in there, and the sound walks past |
| 108, *turn* | the mark turns to dust | almost nothing falls | `grains`, -20 | |
| 109, *Then* + .1 | the west end | two steps, a sleeve. The air of the great room goes away under them | `hall` fades out | everything that is not needed leaves before the word *Arabic* |
| 109, the hold | his shadow stops beside the writing | one flame | `flame`, -25 | silence 4 begins |
| 110 to 115 | OPENED. MOHAMMED. OTHMAN. His face | the voice and a flame | `flame`, -29 | nothing else, no note, no breath, for 32 seconds |

#### 12. His own pen

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 116, *have* | the writing goes dark | two steps away, 1.7 s of an empty room, two steps back, a stool | `step stone`, `wood put` | he could have kept quiet. We hear him think about it |
| 117, *trust* | the copyist | a reed pen on one side, a big man's breath on the other; the pen stops, and does it again 117, *him* + .2 | `pen` soft, `breath` | he watches him |
| 118, *first* + .1 to 118, *to* + .2 | the report | one fold, the other fold, the seal | `paper fold`, `thud` | the names are safe |
| 119, *By* | somebody at the door | a voice of which one hears the tune only | `mutter` behind `door`, under 420 Hz | gossip has no words |
| 120, *own* + .1 | Salt's pen waits | one drop of ink | `thud` 520 Hz, 50 ms | |
| 120, *Belzoni* | the lamp turns | the lamp of line 19, the same foot on the same wood | `scrape`, `wood put` seed 62 | credit changes sides for the second time |
| 121, *Belzoni* + .2 | another wall | six steps, only his | `step stone` | |
| *door* in 123 | noon for a second | the crowd of line 75, cut in and out like a radio | the same `noon`, -12 | the date on the wall and the day of the door |
| 125, *stay* | the flame leans | a breath of air from nowhere | noise 200 to 1,600 Hz | |

#### 13. The king

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 126, *Cairo* + .4 | rubbish flies out of the coffin | earth and small stones on granite, seven throws | `grains`, `stone` .07 m | after the wall the film may breathe out |
| *bone* | the arm comes up | one breath: ha | `hah` | |
| 127, *probably* + .1 and 127, *King* + .2 | the question mark | a hook and a dot | `scrape`, `tick` | spoiled in half a second |
| 129, *his* to 129, *sure* + .1 | the ship's surgeon | timber, a cup that slides; he taps the king, and puts him down on a plate | `ship`, `modal` china, -10 | a king does not sound like that |
| 131, *do* | "how he knew" | the rain, and a glass put down on wood | china tone, 180 Hz | the glass was full |
| 132, *it's* | the king is crossed out | one stroke, then nothing at all until line 133: 1.5 s | `scrape`, -8, `hush` | the beat after *ox* |
| 133, *in* | the coffin fills with shadow | seven steps that go away in the great room | `step stone`, .05 to .75 away | nobody can say where he went |

#### 14. Two walls

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 134, *the* | fifteen years later | other shoes, lighter; a lamp with a handle that squeaks | `step stone`, `creak` 1.65 kHz | another man, before we see his sleeve |
| 136, *cutters* | the stone-cutter's place | the squeak twice, as he tilts the lamp, and no answer | `creak` | he cannot read it |
| 137, *Four* + .1, *isn't* | the surveyors | a chain, link by link; it snaps straight and hums | `chain`, -11 | on the word that says it is gone |
| 138 | one name left | almost nothing, 2.9 s | `hush` to .15 | |
| 139, *photograph* | the photograph | one dry shutter | `shutter`, -8 | the first modern sound of the film |

#### 15. The page about the slab

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 141, *Belzoni* + .2 | Belzoni's book | a heavy book on wood, with no pause before it | `wood put`, `thud` 78 Hz, -7 | every viewer took the bare wall for the end. It is not |
| *Pieri*, *Chevalier* | their names light up | the same small bright tick for each | `tick` 2.6 kHz | so easy is it to name a man. In line 160 Finati gets the same tick |
| 143, .2 s before its start, 143, *turn*, 143, *the* + .1 | the pages turn | the page of line 11, slower, three leaves; the last one comes down on *slab* | `paper turn` 1.15 s, -16 to -10 | |
| 144 | "An Arab" | nothing under the voice. No tick for him | `hush` | the ear is waiting for the tick by now |
| 144, the hold | the empty place in the newspaper | paper settles | `paper settle`, -14 | |

#### 16. The hole in the sand

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 146, *page* + .1 | the pages go back | nine leaves, quick, then slower | `paper turn` | |
| 146, *an* | sand in the book | very fine sand, and it does not stop at the cut: it is the slope at Abu Simbel | `sand`, -18 rising 3 dB | the hard cut is made by the picture alone |
| 147, *summer* + .1 | three weeks of digging | spades, seven men, each his own speed | `dig sand`, -18 | the hatchets of line 37 in another material |
| 147, *under* + .2 | the slope slides | a second of heavy sand over all of it | `sand`, -11 | |
| 148, *evening* | there is a hole | the sand runs **inwards** now, and there is a room behind it | the same `sand` in `sandroom` | |
| 149, *it's* + .1 to 151 | the crew come up | feet in sand, one at first, then many, nearer and nearer; iron from *swords* on | `step sandy`, `iron blade` | the line up to the 10 is drawn here, over eight seconds |
| 150, *half* to 150, *earned* | two coins and two empty places | tick, tick, and twice only a thumb on skin | `coin worn`, `thud` | what they are owed is what we do not hear |
| *shouting* | every mouth is open | 34 people on open vowels, blades, feet. Under his words 8 dB and more below him; when the word is over, nothing holds it back | `crowd shout`, +8.4 | **the 10** |
| 152 - .03 | the picture turns to the hole | a door shuts on it | the same crowd under 480 Hz, -20, gone by *goes in* | nobody sees him, so nobody may hear him either |
| 152, *lies* to 152, *in* | he lies down and goes in | cloth, then cloth and sand together, four waves, each further | `cloth`, `sand` | **the film's sound for the third time**, in sand |
| 152, the hold | his tracks fill up | sand, less and less | `sand`, -17 to -22 | |
| 153 | inside | one man's breath, close, in no room at all; when his hand finds nothing, the same breath has a temple round it | `breath` in `rubble`, then in `sandroom` | we hear that he is first |
| 154, *Belzoni's* + .5, 154, *page* + .4, 155, *wider* + .5 | the page with sand | three grains | `tick` 4 to 5 kHz | |
| 156, *first* + .8 | "Nobody goes first" | a bird, once, after the words | `bird dawn` | nobody contradicts the book, only the morning |
| 159, *years* + .1 | he tells his life | rain, a tune of a voice, a pen that cannot keep up; at 160, its start the rain stops for him | `rain`, `mutter`, `pen` | |
| *Finati*, *first* | his name, his letter | the tick of the names, twice | `tick` 2.6 kHz | somebody has written him down |
| 161, *that* | no wind | a block knocks once | `wood knock`, `ship` | he is on the way to Palestine |

#### 17. The third man in the room

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 162, *know* | the light under the stone | one breath in, and it is not Belzoni's: shorter, on the other side | `breath`, tract 1.0, .15 away | |
| 163, *we've* | one man more at the levers | the heave of line 86 again, and one more chest | the same `heave` seed, `hah` | the same sound with something added. The new chest comes after the eye has found him (S5b) |
| 164, *back* + .2 | the deputy's room again | the same beads, from the first one on; the two low strings with the hole between them | `beads` seed 141, D2 and A2 | |
| *him* | the interpreter looks at us | the missing note comes in, F | `strings` F2, -25 | one man more, one note more. Nobody has to notice it |
| 166, *Belzoni* + .1 and 166, *to* + .1 | he hears one and tells the other | a deep tune, and a light one that is a third shorter | `mutter` under 420 and 700 Hz | he has left something out |
| 167, *friends* | Belzoni at his full height | his turban makes the lamp's chain ring | `chain`, -15 | |
| 168 and 169 | "two servants" | **beads, one a second, and nothing else** | `beads`; the strings have gone before the word *two* | no sound comments on it. The beads keep a straight face |
| 170, *called* + .1 | *Athanasi* | the beads stop | end of `beads` | |
| 172, *own* | his own book | a small book on the same table, higher and lighter than Belzoni's | `wood put`, -10 | |
| 174 | noon | the crowd of line 75, the same sound, **and the low voice is not in it** | `noon(belzoni=False)` | in his account Belzoni was in Cairo, and in this shot we hear his account |
| *scraped* | Athanasi goes through | skin on granite, .4 s; a hiss; he is gone | `cloth skin`, -8, `breath` | the film's sound again, and what it costs a small man |
| 176, *makes* to 176, *third* + .9 | one, two, three | linen, linen, and then wool that sticks and kicks | `cloth` .15, .25 and 1.0 heavy | the order of the three, without a number |
| 177, *Cairo*, 179, *Belzoni* + .1, 180, *himself* + .3 | the evidence | **one knuckle on the table for each thing that is laid down** | `wood knock`, -6, -6, -7 | the chapter sags in the reading (`production-prompt.md`, 10): three knocks give it three steps |
| 177 to 181 | between the knocks | the two low strings, still without their middle; after each knock a tone lower | D and A, C and G, B flat and F, -25 | what we stand on goes down. It ends when the two drawings fit 181, *twice* |
| 180, *so* and 180, *first* + .1 | Thebes | his shirt, his skin on the stone: the same sounds as at the slab | the same `SKIN` | one story, twice |
| 182, *settle* | the empty place at noon | the noise stops dead; 1.4 s later one man breathes under a straw hat | `hush`, `breath` nose | only one man looked |
| 184, *and* + .1 | he throws it all away | a bag falls open; fifteen sheets of paper, each further | `thud`, `paper`, `wind` | |
| 186, *leaves* | one book is left | it is shut | `wood put`, -9 | |

#### 18. The candle

| when | seen or said | sound | made of | why |
|---|---|---|---|---|
| 187 - .9 | the gap, the light | the breath of the first minute | `BREATH`, -15 | we are back, and the ear knows it first |
| 187, *candle* + .7 | somebody moves in there | cloth on stone, once | `cloth`, -15 | |
| *sixpence* | two coins | the dull tick, and .15 s later the bright one | `coin worn`, `coin silver`, -9 and -8 | a day of his, a ride on the giant |
| 191, *third*, 191, *was* + .1, 191, *and* + .1 | the small book is pushed over | three pushes: third, second, first; they touch; a flame catches | `scrape`, `thud`, noise .35 s | |
| 191, the hold + .3 | the other side of the stone | a candle is set down on granite. We have never been here | `stone` .05 m, -8 | after half a second of nothing |
| 191, the hold + 1.4 | he lifts his own light | wax leaves stone, a sleeve | `stone` .03 m, `cloth`, -17 | the last sound before his name |
| *Argian* | his face, his name | nothing | | no tick this time. He gets a light instead |
| 193, *man* to 193, *gigantic* + .2 | he unfolds | a palm on the wall, one long pull of linen, and his back finds the roof, softly | `thud`, `cloth`, -13 to -15 | the same roof as in line 78: the giant scraped along it, he touches it |
| 194, the hold | the thin man of the fair | the tent of the first minute, a long way off | the same crowd in `tent`, .55 away | |
| 195, *book's* | the giant's face in the gap | his breath, from **our** side | the `breath` of line 7, .22 away, on the right | the picture is turned round, so the sound is too |
| 196, *says* + .3 to *wrote* | bare feet, a small light | feet and linen go away down the corridor, twelve steps | `step bare` and `cloth`, from .04 to .98 away, -13 to -34 | **the film's sound, completed: for the first time somebody goes away from us** |
| before *wrote* | the light is a point | it is out of hearing | `hush` | silence 5. Nobody wrote it down, and nothing answers |

## Left out

1. **A heartbeat, a drone or a low note under the slab.** Everybody would put one there. It would tell the viewer to be afraid; one man's breath lets him wonder.
2. **A blow on *opened*** (110), or a chord. It is the biggest turn of the film, and it gets a flame.
3. **A desert flute, a call to prayer, a "mystery" shimmer on the Arabic.** They say "Egypt" and nothing about this story.
4. **A comic pluck or a slide on "two servants"** (168), on "on account of his bulk" (89) and on the ox (132). The beads go on, and that is the joke.
5. **Every single voice near the lens:** the hum at the rope (47), "ah" on the road (27), the mutter in the corridor (69), the clerk's song (100), the pleased hum (106), the two syllables under *very fine* (73), Athanasi from inside (138), **and Argian when he talks** (151). A voice made by a computer gives itself away when it is alone and close. In a crowd, behind a door or without any tone in it, it does not have to be a voice. So Argian talks with his sleeves, and nobody has to believe a voice that we made up for him.
6. **The dog (16), the flies (142), the river far below Abu Simbel (116), a drop of wax at the wall (87), a swallow (103).** The first three say nothing that the picture does not. The wax would break the 32 seconds. The swallow is now a glass that is put down.
7. **The knock on *first*** (126, Finati). Three knocks on the table belong to the evidence in lines 177 to 180; a fourth, earlier, would spoil the count. He gets the bright tick of the names.
8. **Whooshes, and any sound on an ordinary cut.**

## The voice, and its sharp s

The mixer itself makes it worse: `finish` lifts 2.6 to 7.5 kHz so that the words are clear, and the s rises with it. Measured on v7, everything above 4.2 kHz against the voice's own level:

| Where | In the recording | After the mixer, untreated | In this mix |
|---|---|---|---|
| 8:17.2, "Somebody had stood" (105) | +2.3 dB | +3.5 dB | **-2.0 dB** |
| 11:52.3, "it isn't" (146) | +2.2 dB | +3.3 dB | **-2.8 dB** |
| 5:29.8, "That's" (72) | +1.6 dB | +2.8 dB | **-2.6 dB** |
| 1:52.2, "explosions" (24), the sharpest of all | | +3.8 dB | **-2.4 dB** |
| The loudest hundredth of the film | | +1.5 dB | **-2.5 dB** |

`ready()` in `snd.py` does it before the mix: whatever lies above 4.2 kHz is held at 3 dB under the voice for as long as it sticks out, and for no longer. It is at work in 7.4% of the time and takes 8.6 dB at the most. Everything below 4.2 kHz is untouched. The recogniser still understands him: see "The words, heard in the finished mix" below. Whether the s is still too sharp, or already too soft, only an ear can say: it is one number, `cap=-3.0`, in `score.py`.

**He leans in.** The recording is level to within .8 dB from line to line. In the mix the 51 `close` lines are 2.8 dB softer. That, and not louder effects, is what gives the film its range.

## The three hardest sounds, tried first

`film/new/t_snd.py <folder> --heard` makes them and prints this.

| | What I measured | What had to be mended to get there |
|---|---|---|
| **The crowd without a word** (742.6) | 34 throats, each with its own length, pitch (185 to 355 Hz) and speed; 3.2 s of it, and used without a loop. The recogniser that checks our narrator writes down **nothing** for it. Its loudness is most like itself again after 1.28 s, and then only .38 (a loop would be near 1). The middle of the sound is at 1,059 Hz; 98% of it lies between 500 and 4,000 Hz, so a telephone loses nothing | The first one had its middle at 712 Hz: too dark for people who shout. And the glad crowd slid from vowel to vowel, and the recogniser wrote "Way to go, way to go". Now a mouth stays on one open vowel, and who is glad holds one long cry. It still guesses at the glad crowd (*Oh*, sure .50), and it guesses at **plain wind** too (*Thanks for watching!*, sure .39). Our narrator gets .69 to .86. So below about .5 it hears nothing, it makes something up |
| **Cloth on stone, going away** (the hold after 90) | Ten drags. Against the first, on a telephone: 0, -2, -3, -6, -6, -7, -10, -10, -12, -15 dB. Its middle falls from about 2,900 to 2,350 Hz: further is duller, too | The first one went 0, -7, 0, -5: he crawled back and forth. And the loudest thing in it was a knee at 110 to 150 Hz, which no telephone plays |
| **The stone** (236.35) | From a tenth to full in under 10 ms; 20 dB down after 250 ms; 65% of it lies between 30 and 120 Hz and 18% between 200 and 900 Hz. Without its bass it loses 5.6 dB | The first one lost 11.8 dB there: on a telephone the only danger to a life in the film would have been a tap |

## Measured

The whole film on v7, `score.py`, then `master.sh`. There is no picture yet, so `filmcheck.py` has not run.

| | Measured | Wanted |
|---|---|---|
| Loudness, true peak | -14.0 LUFS, -1.5 dB | -14; at or under -1 |
| Range | **5.1 LU** (Mariana 3.9; this voice alone 3.1) | 5 or more |
| The loudest second | **12:22.6 to 12:23.6**, line 151, at 76% of the film | line 151 |
| The five loudest sounds, without the voice, dB against it (.4 s) | the shouting 12:23.2, **+7.6**; noon 5:45.2, -2.0; the stone 3:56.3, -3.5; the laugh of the tent 0:16.8, -6.8; the levers 6:42.2, -10.0 | one 10, and nothing within 6 dB of it: the next is 9.6 below |
| Bed under the voice | -22.8 dB on average | -10 or lower |
| Words with a sound nearer than 6 dB, in the band of speech | **0 of 2,925**; nearer than 10 dB: 30 | none |
| The words, heard in the finished mix | the recogniser of `voicecheck.py`, on the 40 lines where a sound comes nearest: **39 word for word**. The other is 71, where it misses the first *An*, and it misses that in the bare recording too | all |
| Lines that `synth.py` lists as nearer than 10 dB | one: **151** (-6.9). The line ends .16 s later in `timing.json` than his voice does, and the shouting opens in that .16 s. Under his words it is 8 dB and more below him | none |
| Pauses that `synth.py` lists as louder than the end of the line before | twelve, and each is a contact or a change that belongs there: 4 the laugh, 20 the newspaper folds, 70 the hatchets hurry, 75 noon, 109 the flame, 144 the newspaper settles, 146 the sand, 156 the bird, 176 the kick, 186 the breath, 187 the cloth, 194 the tent. No room and no music is among them | none |
| The five seconds | half a second at a time: -32, -34, -39, -37, -35, -37, -35, -42, -37, -39 dBFS, the same with everything under 300 Hz taken away | never under -45 for longer than half a second |
| First sound | the chair, at .05 s | within .5 s |
| Contacts | 316, and 21 runs, in `film/hits.json` | |

`studio/filmcheck.py`, asked about the sound only, has nothing to say against it.

## What only ears can judge

1. **Do the thirty-four people sound like people?** (742.6) I can show that they have no word in them, that no two are alike and that nothing repeats. Whether it is a crowd or a machine is the first thing that somebody has to listen for. If it is a machine: in `score.py`, line of `Y = np.tanh`, set the factor of the voices from .5 to .2, and let feet and iron carry it, as the order says.
2. **Is the breath under the slab a man, or wind?** The five seconds stand or fall with it.
3. **Noon in line 174:** does anybody notice the missing low voice? Nobody has to. But if somebody says "that was the same sound again" as a fault, it has to change.
4. Whether 2.8 dB softer is an intimate voice or a man one cannot hear on a bus.
5. **The gap after *shouting* is .56 s long, and it is all the room that the loudest moment of the film has.** It is enough for the numbers. If the shouting feels chopped off, half a second more between lines 151 and 152 is what helps, and that is a change to the timing of the recording, not to the sound.

## Rules used

| skill or rule | where | what it changed |
|---|---|---|
| film-sound, "write the silences first" | "Silences", five rows | The first list had a sound for each of the 153 shots. With the silences written first, fourteen of those sounds are gone; the section "Left out" names them |
| director, "drop the music just before the payoff; the biggest moment is the loudest" | lines 73 to 75, *door* | The `urgent` lines end on the door, and a pulse under them would have run into the shout. It stops before the last stone rolls, and a quarter of a second is empty |
| S1 | all 2,925 words | The pages turned at full weight over "the page about the slab". They are 5 dB down, and a guard in `score.py` checks each word and steps back where a sound comes nearer than 8 dB: it had to in 8 words |
| S3 | line 151, against 52 and 75 | The gladness at noon had come within 3.4 dB of the 10. It is 6 dB lower now, and the 10 stands more than 9 dB above every other sound |
| S4 | "Silences", the end of `score.py` | My first silences were nothing at all, and sixteen more places had no air by mistake. Now each silence keeps the floor at -45, except the two where the world is cut off |
| S5 | 8, 90, 152, 175, 197 | The sound of the gap was a different rustle in each shot of `design.md`. It has one maker now, and the shoulder of 7 and 88 is one and the same sound |
| S5b | line 81, after *inches* | I had the thread of air through the gap from the first word of the line, and it would have answered him. It begins after the voice has said that the slab is not all the way down |
| S8 | rows of "The arc", "The room" | One echo lay over all the effects of the Mariana film. Here each sound is put into the room of its own shot, and at the slab the corridor loses its echo |
| S9 | 89, 109 to 115, 73 to 75 | My first plan had the room of the chapter under every line. In the closest ones it goes, and a flame or the bare floor is left; the only pulse of the film stands under `urgent` |
| S10 | the voice, 51 `close` lines | The range was 3.1 LU in the recording and would have stayed there; it is 5.1 now |
| lesson 9 | line 52 at 3:56 | The stone could have been the peak at 24% of the film. It is kept 11 dB below the shouting at 76%, and is short instead of big |
| lesson 16 | line 52, "down"; `film/hits.json` | Picture and sound each had their own typed times. Both read one list now, and *down* and 13 other words are corrected against the voice |
| lesson 19 | lines 6 to 9 | The opening gives us the gap, the cloth and the breath. It has no shouting in it, and the laugh is of another kind and 14 dB lower than the 10 |
| lesson 20 | `undo` in `score.py`, "hold=1.6" | In my first mix the street, the wind and the water still rose after lines 13, 15, 27 and 30. The mixer's ducking is undone sample by sample now, and a room keeps its level through a pause |
| lesson 40 | the hold after 90 | An earlier mix had cloth and breath, and on a loudspeaker without bass .6 s of it fell under -45 dBFS. The air of the corridor now reaches above 320 Hz, and the drags are 1.5 dB nearer |

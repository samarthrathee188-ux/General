# The visual rulebook: how to decide what is on the screen

For the `visual-director` agent, written 27 December 2026. Evidence: **A** experiments or very large samples, **B** one smaller study or our own measurement, **C** what professionals agree on.
Words and what our tools do with them: `studio/visual_words.json`. House rules from the owner's notes: the last tables of `docs/craft-library.md`; they win over this file.

## 1. Never describe the style. Describe the thing.

"Cinematic", "realistic", "stunning", "8k" tell a builder nothing, and engine names (Unreal, Octane) do nothing in code: they are spells for picture generators. The owner's four reference videos all make one point: the same street
goes from toy to film when somebody names, **one at a time**, what each thing needs. So every object gets its own line: what it is made of, who has used it, what light falls on it, what moves it, and why.

## 2. The order that works

Each step only shows once the one before it is right. All four videos follow it (B), and so do the professional guides (C).

**shape → surface → contact with the ground → key light → lights inside the scene → reflections → air → lens and grade.** Then motion: **gather → act → hold → let go → what trails behind.**

## 3. Nine questions for every object that matters

1. **Why is it in the frame?** Name the word in the script it belongs to. No word, no object, unless it tells us where or when we are.
2. **What makes it itself?** The one feature you would draw on a napkin. Would its black outline be known?
3. **How big, next to what?** Put something of known size beside it.
4. **What is it made of?** One material a part, with real values.
5. **Who has used it, and where did they touch it?** One mark that tells its story. Wear sits where hands, feet and weather reach.
6. **What touches it?** It needs a dark line where it meets the ground, the hand, the table.
7. **What light falls on it, from where?** Which lamp, which side, warm or cool. If you cannot point at the source, the light is wrong.
8. **What does it do?** What pushes it, how heavy it is, what arrives late. If it is still: say why.
9. **What is it doing to the eye?** Hero, helper or background. **One hero a shot.** Helpers are darker, softer, slower or less coloured.

## 4. Where people look

| # | Rule | Evidence | So |
|---|---|---|---|
| V1 | **Motion decides where the eye goes, more than anything else in the picture** | A for eye position ([Mital and others, 2011](https://homepages.inf.ed.ac.uk/rhill2/pubs/Mital_(2011)_Clustering_of_gaze_during_dynamic_scene_viewing.pdf), read as an abstract) | The hero moves first, or alone. Anything else that moves fast is a leak |
| V2 | **A well-made shot moves everybody's eyes together, whether or not they follow the story** | B ([Loschky and others, 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4659561), summary) | You can lead a lost viewer. You can also lead them to the wrong corner |
| V3 | **Eyes rest near the middle and come back to it after a cut** | B (same field) | Put the next shot's hero where the last one's was, or give half a second to find it |
| V4 | **A sound exactly on a visible event makes it stand out** | B ([2023](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10798022/), summary) | Every hero action has one sound on its frame |
| V5 | **In suspense people see only the middle** | B (`long-form-script-research.md`) | Tense shot: one thing, centre, nothing at the edges, no side labels |
| V6 | **Different and alone is noticed** | C | One accent colour a shot, under 5 percent of the frame, on the hero |
| V7 | **People look at faces, and then where the faces look** | C | If somebody is in the shot, their eyes point at the hero |

## 5. Picture and words

| # | Rule | Evidence | So |
|---|---|---|---|
| V8 | **Show the noun while it is being said** | A for learning (`long-form-script-research.md`, 6), C for watching | The thing named is on screen within half a second of its word, never after the line |
| V9 | **Leave out what the line does not need** | A for learning (same) | A lovely object with no word is a leak |
| V10 | **Do not say it twice** | C | The picture adds what the words leave out: he says "he pays them", we see a hand that hesitates |
| V11 | **The turn has its own picture** | C | On a `[turn]` something in the frame changes for good: the light, the size of the shot, who is in it |
| V13 | **Show what the word means to somebody watching today,** not what may have been true then | The owner, 27 Dec 2026: he says "five hundred dollars" and we showed gold coins | Dollars look like dollars, or the sum stands on screen. If the old thing looks different, let a label, a price, or a second object say what it is. A picture that needs the design sheet to be understood is wrong |
| V14 | **A big word needs a cost we can see.** Oath, secrecy, fear, credit, luck are not gestures | The owner, same day: the oath was "simply a man raising his hand in front of a light bulb" | Ask what the word does to somebody, and show that: what they lose if they break it, what they now have to hide, who is shut out, what they can never take back. If a stranger would only say "a man raises his hand", start again |
| V15 | **Every shot must be able to answer: why would a thumb stop here?** | The owner's first priority: pictures that hit the first time | A change, a danger, a size, a secret or a face that decides. If it has none, join it to the next shot or cut it |
| V16 | **Nobody is drawn as a type.** | The producer's own rule, 28 Dec 2026: the first try of Argian, the man a whole film is made for, came near a caricature | Proportions from life, calm eyes with the lids at rest, an ordinary mouth, for every people and every small part. What is special about a man shows in his body, his hands and what he does, never in a feature made bigger. Ask: would his grandchildren hang this picture on the wall? |
| V12 | **Quiet voice, close picture; fast voice, more cuts** | C | Read the voice marks: `close` = near and still, `urgent` = cuts of 1.5 to 3 s, `heavy` = hold, `[hold]` = the picture tells it alone |

## 6. Motion, in numbers

A thing arrives in .4 to .9 s and slows as it lands. It gathers for .1 to .4 s first. Loose parts follow .08 to .2 s later. Heavy things take longer and never overshoot; light ones overshoot once. A camera move lasts the whole shot and lands on a word. Three
layers at once: the hero acts, one helper answers, two or three background things live quietly at different speeds. No more than a third of the frame busy. **Something new every 4 s inside a shot, a new shot about every 5 s, faster in a chase.** Neighbouring shots differ in size by two steps. (C, and our own films, B)

## 7. Light and colour

One key that you can point at. A rim on every person in the dark. Shadows filled with the colour of what they face, never with grey. Warm on cool or cool on warm. Ground colour 70 to 90 percent of the frame, hero most of the rest, accent under 5. The
light changes with the story, not with the shot. One grade a chapter. (C)

## 8. What gives cheap 3D away

Look for these in every still, worst first. The first four can be measured: `python studio/framecheck.py`.

1. **Big areas of nothing:** flat wall, flat sky, flat floor.
2. **No range:** everything middling, no real dark, no real light.
3. **No difference between places:** hero as bright as the wall behind.
4. **Smooth as plastic:** one colour, one shine, no grain.
5. Things that float: no dark line where they touch. 6. Light from nowhere. 7. Razor edges with no bevel. 8. Everything sharp from near to far. 9. Copies in a row, all the same. 10. People like dolls, or two people with the same head and the same body: no eyes, no weight, hands that hold nothing. 11. Only the camera moves.
12. Glow and particles with no reason to be there.

**Measured on the owner's own videos (B):** in four out of four, from the toy version to the finished one, flat area fell (from .44-.74 of the frame to .11-.60), the range from dark to light grew, the difference between areas grew, and fine texture grew. `framecheck.py` uses
those numbers as a warning light. A foggy, quiet or black shot can fail them and be right: then say why.

## 9. How to work

1. Read the words and the voice marks. Write each shot's one job and where the eye goes. 2. Ask the nine questions of each object. 3. Pick words from `visual_words.json`; if a word is `build`, say what has to be written; if it is `prompt`, do not use it for code. 4. **Draw one still of the hardest shot first.**
5. Look at it, run `framecheck.py`, name the three worst things from section 8. 6. Change **one** thing, look again, keep the better one. 7. If a fault survives two tries, find out how professionals build that thing and build it their way. 8. Check motion from three stills: start, middle, end. 9. Never grade your own work last: hand the stills to somebody who has not seen the plan.

## 10. What the first test taught us (London street, 27 December 2026)

The old beat was three men standing in a road for twelve seconds. The new one is four shots: found, paid, sworn, sent. Before, after and the sheet: `docs/examples/visual-director-test/`. Built in `studio/scene3d/film/london.js`.
**The largest gain came from what is shown, not from how it is drawn:** the money, the raised hand and the shop signs were all in the narration and none were in the picture. Look for that first.
**People had no material.** `cast.js` never said what skin and cloth were, so every figure was dressed as rough stone. Fixed for all later films. Use `felt` for hats and anything lit from behind, `wool` for cloth at arm's length: a deep weave sparkles there.
**Night needs more light than you think.** The first build failed `framecheck.py` on every frame and looked muddy small. After brightening, only the money shot passes on every number; the walk-off misses by a little, the fog of the first shot and the covered lamp by more. The covered lamp is meant to be dark; the first shot could still be better.

## 11. What the water test taught us (TNT over the side, 27 December 2026)

The old blast was 420 white balls that grew as they flew. Sheet, blind judge's notes, before and after: `docs/examples/water-test/`. Built in `water.js` and `blast.js`.
**Find out what the real thing does, in order, before drawing it.** A blast at sea whitens, domes, breaks into jets, hangs, falls in ropes, and leaves mist. Each stage is a different kind of water with its own size, drag and life.
**One material, many behaviours.** Rising water is threads, water hanging at the top is loose drops, falling water strings out again. When every piece had one look, it was feathers, then snow, then dust.
**White things need a sunny side.** Work out how much lies between each piece and the sun. The shaded side of water is pale blue, never grey.
**Light it from the side.** From behind, white water is a grey shape on a bright sky.
**Give it a ruler.** Four men on a ship made the same blast twice as big.
**Thin bright things go in front of the lens blur** (`front:`), or they turn into centipedes.
**The blind judge found what the maker could not see:** powder where there should be water, no sunny side, wires tied to nothing. Always ask one before the final render.
**`framecheck.py` passes the white balls too.** It finds flat, empty, toy-like frames. It cannot tell water from cotton wool. Never quote it as proof that something looks real.

## 12. What nobody has proven

That any of this raises watch time on YouTube. The eye-tracking work shows where people look, not whether they stay. The learning research is about lessons. Our own retention graph will decide, once a film has enough views to have one.

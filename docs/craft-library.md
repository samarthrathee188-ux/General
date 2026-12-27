# Craft library

What good films do with motion, light, texture, graphics and sound, written so it can be turned into
instructions. Read by the `prompt-director` agent. Each entry says where it comes from:

- **[read]** we read the transcript or measured the file
- **[frames]** we looked at still frames of it
- **[AI]** vidIQ's model described the video to us; not checked by eye

House rules live in `varnish-craft.md`. If the two disagree, that file wins.

## The four clips the owner sent (December 2026) [frames]

**1. A miniature railway, "coded shorts".** A complete toy world in one frame: station, water tower,
timber, forest, smoke. Then the camera pulls back and shows the scene is a set, with its own camera rig.
- Fill the frame: near, middle and far each hold something. The eye always has a second thing to find.
- One saturated hero (a teal engine) in a muted, warm world.
- Something always moves on its own: smoke, a flag, a figure.
- Captions of one to three words, with the key word in colour.

**2. The reindeer, "directed" against "one prompt".** The same idea shown cheap, then made well. It names
its three laws on screen:
- **Timing.** A body gathers before it leaps, lands on an eased curve, and loose parts (the bells) keep
  swinging. Linear motion looks like a robot.
- **Light.** One warm source on the subject, the rest in shadow, so you know where to look.
- **Sound.** A hit on every move, and a beat of silence before the jump.

**3. One tower in four tools.** Same scene, same camera, slow push-in. What makes it rich in all four:
- Cloud and birds pass **between** the camera and the tower.
- Lit windows against a cooler world: warm on cool, never warm on warm.
- Roofs repeat with small differences in height, colour and angle.

**4. One fantasy scene from three models.** The strongest versions share:
- A foreground that slides past quickly (flowers, a fence) while mountains barely move.
- Light you can see in the air.
- A full change of palette when the story turns, from gold to violet, in one move.

## fern [read] [AI]

- Opens inside a moment, leaves it before it resolves, goes back to the start. [read]
- Points at the picture: "this man", "down here". The image must exist before the line. [read]
- Pictures look like evidence: surveillance frames, scan lines, maps, cards. Red is the one accent. [frames]
- Three viewpoints on one clock; a reversal halfway that changes what the first half meant. [read]

## Lume [read] [frames]

- Script notes are in `growth-playbook.md`.
- Thumbnails: one subject, one colour doing the work, zero to four words. The best documented change was a
  busy slot machine replaced by one glowing red figure, an arrow and four words.
- We have not studied its motion or sound yet.

## MagnatesMedia, James Jani [read] [frames]

- A real face, cut out, on one strong colour. The brand's name behind the head.
- Trouble is signposted at the end of each section.

## Texture and finish

- Nothing is one flat colour: wood has grain and wear at the edges, plaster has stains, cloth has folds.
- Edges are rounded so they catch light.
- Every object touches the ground with a soft dark contact shadow.
- Fine grain, light bloom on real light sources only, shallow focus on close shots, deep focus on wide.
- Glass, brass and varnish give small moving highlights. Use one per shot.

## Faces and bodies

- Eyes lead, then the head, then the body, about a tenth of a second apart.
- A look away is worth more than a gesture. A held breath is a body rising and stopping.
- Every figure has a walk and a silhouette you can tell apart in black.
- Brows and eyelids carry the feeling. Mouths can stay simple.

## Shots

- SALTED: a new camera setup about every five seconds. Vary it: quick in a chase, long when a number lands.
- Change the size of the shot by at least two steps between neighbours: wide to close, not wide to medium.
- Move the camera for a reason: closer for feeling, wider for scale, across to reveal.
- Cut on movement or on a sound. Match a shape from one shot to the next when a chapter turns.
- Never more than two scenes in a row at a table.

## Attention

- Something the viewer did not expect every 20 to 40 seconds: a new place, a document, a number, a silence.
- One open thread at all times. Close one only after the next is open.
- A real document or photograph at least once in each chapter. It proves the reconstruction.
- The largest silence comes just before the largest reveal.

## The owner's notes on the first cut of the Mariana film (25 December 2026), and what answered them

These are standing rules now. Check every film against them **before** the full render.

| The note | What was wrong | The rule, and where it lives |
|---|---|---|
| "Removal of stillness from scenes where it is too plain" | The milk was one pale card for 15 seconds; the fish sat like a stone; quotations stood on black | **No shot may be a card.** Something in the world moves in every shot: rolling silt (`murk.js`), drifting silt and stones (`haze`, `litter` in `deep.js`), an animal that looks about (`flatfish.alive`), a lamp that swings. Quotations stand over a moving sea (`@ quote bg=sea`, `dusk`, `murk`). Measure it: draw the film small at 2 fps and list the stillest shots |
| "Better texture throughout" | Every surface was one flat colour | `surface.js` dresses every set by itself: cloth, skin, metal, hull, sand, wood. Set `userData:{kind:"..."}` on a material to choose. Water is `ocean()` in `sea.js` |
| "When they shake hands it is a very unrealistic motion" | Two loose hands, clasped and still, with nobody attached | **A gesture belongs to a whole body.** Turn, offer, meet, move, settle. Hands meet at waist height with the elbow at the side. See `shake` and `grip` in `ball.js` |
| "Better tie together of the whole story" | The last minutes added new things and never gathered the old ones | **The ending collects what the film planted**, in one sentence with a picture for each, then answers with the one thing nobody disputes, then asks the opening's question again |
| "Removal of the watch next in the end" | An empty frame waiting for a video | No "watch next" box. End on the story's own picture and the question for the comments |

## The owner's notes on thumbnails (25 December 2026)

**The method since 27 December 2026 is `docs/packaging-rulebook.md`.** The owner's guide of that day asks for three words at most and never the title again, so the place's name moved from the picture into the title. The rest below stands.

> "It should be enough that the title is not even needed to make someone click." And then: "Please move on from single liners like they weren't alone and what did he see."

- **Show the place, name the place, name the event.** The subject's name is the largest thing on the picture; under it, what happened ("The first dive", a year, a number). No teasing sentences.
- **It looks like a photograph.** Path trace one still in Blender (`scripts/04-mariana-trench/thumbnails/real/sea.py`): minutes, not hours, and free.
- **The title can be a thing in the scene**, lit by the scene's own light. That alone made ours look unlike every video beside it.
- Use the real object. Rivals invent submarines and monsters; the real Trieste is stranger than any of them.
- One bright subject, a dark world, one warm colour for the event line. Judge it at 168 px beside the live search results.
- A cartoon eye reads as a frog; one real eye, cropped by the frame, reads as a threat.
- The picture must be something the film shows. A realistic thumbnail on an animated film is a risk: watch the first 30 seconds of retention.

# Where we are

Update this file whenever something important changes, and push. Newest state only; history is in git.

**Updated:** 25 December 2026

**Now:** film two, `scripts/04-mariana-trench/`, **second cut**. The owner watched the first cut on 25 December and asked for four changes: no still scenes, real texture (the sea above all),
a believable handshake, a story that ties together, and no "watch next" at the end. All are built (what and how: the last table in `docs/craft-library.md`). The full render of the second cut is
running or done; then check, assemble, and send **everything** again: phone copy, laptop parts, three thumbnails, captions, `film/UPLOAD.md`. **Do not upload the first cut.**

**Film one, SALTED:** live since 24 December (`SCG-EwoxuCE`). The owner's early numbers show viewers leaving in the first minutes (the figures stay out of this public file).
Too few views to prove anything, but its second minute stops the story to introduce two men nobody clicked for. **No film of ours does that again.**

| Step | State |
|---|---|
| Sources | Good. Still unopened: the fish paper's own page |
| Structure | Changed from the production prompt: the film **is** the dive. The depth gauge never stops, and backstory arrives in short pieces on the way down |
| Faces with eyes and brows, the ball inside and out, sea floor, fish | Built: `studio/scene3d/film/face.js`, `ball.js`, `floor.js`, `deep.js` |
| Demo of the opening | **Approved by the owner on 25 December 2026:** the animation style and the audio stay as they are |
| Full script | **Third draft, 11 min 44 s with the real voice** (1,780 words, 152 wpm overall). `film/milk.film.txt`, readable copy `SCRIPT.md`. With the owner to read |
| Length and title | Decided 25 December 2026 from data: 12 to 17 minutes for one story, never "Explained in 8 minutes". Evidence in `docs/growth-playbook.md`. Title A: "Mariana Trench: What the First Two Men Saw at the Bottom". Title B for the A/B test: "Mariana Trench Mystery: The Fish That Shouldn't Be There" |
| Thumbnails | Five made. First choice `thumb-3-eyes-and-face.jpg` |
| Channel description | New text in `docs/channel-description.md`; the owner pastes it into Studio |
| Full build | **All 68 beats drawn and looked at.** New modules in `studio/scene3d/film/`: `hands.js`, `clasp.js`, `sea.js` (deck, radio room, the climbing voice), `props.js` (tank, elephant, Sputnik, chart, quote, dial, end card), `yard.js`, `modern.js` (moon, robot, Cameron, snailfish, sea-floor animals), `rooms60.js` (White House, hotel) |
| Score | `film/score.py`, every beat timed; mastered at -14.1 LUFS, peak -1.5 dBFS |
| Render | Done, checked and delivered. 1 h 17 min of drawing for 11:48 with four processes (0.56-1.17 s a frame), then 14 min to join |

**To rebuild it from nothing:** `tools/setup-studio.sh`, then the commands in `CLAUDE.md`: voice, `score.py`, `master.sh`, probe and `snaps.py`, copy the **whole** `studio/scene3d/film/` folder
(the page needs its HTML as well as its `.js`), `render_all.sh`, `assemble.sh`.

**Next for us:** read SALTED's retention with vidIQ once YouTube has data (`docs/toolbox.md`, Connectors).

**`main` holds everything since 25 December 2026,** at the owner's request. Work on `ccr-daaf9999-1k5x5z` if the session gives that branch, and at every milestone
bring `main` up to it with a plain fast-forward: `git push origin HEAD:main`. Never force it.

**Never edit `studio/scene3d/film/` while a render runs from it.** Copy the folder and render from the copy.

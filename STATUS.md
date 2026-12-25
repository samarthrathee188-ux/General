# Where we are

Update this file whenever something important changes, and push. Newest state only; history is in git.

**Updated:** 25 December 2026

**Now:** film two, `scripts/04-mariana-trench/`. The owner approved the title, thumbnail and opening on 25 December, and asked for a **small demo first**, so they
can decide whether to change direction, then the full script and film, and a few better thumbnails.

**Film one, SALTED:** live since 24 December (`SCG-EwoxuCE`). The owner's early numbers show viewers leaving in the first minutes (the figures stay out of this public file).
Too few views to prove anything, but its second minute stops the story to introduce two men nobody clicked for. **No film of ours does that again.**

| Step | State |
|---|---|
| Sources | Good. Still unopened: the fish paper's own page |
| Structure | Changed from the production prompt: the film **is** the dive. The depth gauge never stops, and backstory arrives in short pieces on the way down |
| Faces with eyes and brows, the ball inside and out, sea floor, fish | Built: `studio/scene3d/film/face.js`, `ball.js`, `floor.js`, `deep.js` |
| Demo of the opening | **Delivered 25 December 2026.** 62 seconds, 1080p, with voice, score and captions. Waiting for the owner's verdict |
| Full script | Second draft done: `film/milk.film.txt`, readable copy `SCRIPT.md`. About 8 min 50 s, 59 sources, tests in `studio/tests/test_milk_film.py` |
| Thumbnails | Five made. First choice `thumb-3-eyes-and-face.jpg` |
| Channel description | New text in `docs/channel-description.md`; the owner pastes it into Studio |
| Full build | Waits for the owner's word on the demo |

**Sets the script still needs:** `yard`, `tank`, `deck`, `snow`, `radio`, `scale`, `voice`, `rise`, `paperwork`, `quote` for this film, `house60`, `dent`, `cameron`, `jamieson`, `cukes`,
`hotel60`, `endcard`; in `floor.js` the modes `lift` and `split` and the shots `star` and `milk`; in `ball.js` the shots `hiss`, `leak`, `ping`, `release`, `phone`, `photo`, `bars`, `mirror`, `clasp`, `bangface`.
Better hands come first for anything close up.

**Next for us:** read SALTED's retention with vidIQ once YouTube has data (`docs/toolbox.md`, Connectors).

**The main branch holds only a README.** All work is on `ccr-daaf9999-1k5x5z`; the owner has been asked whether to copy it to main.

**Never edit `studio/scene3d/film/` while a render runs from it.** Copy the folder and render from the copy.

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
| Demo of the opening | **Approved by the owner on 25 December 2026:** the animation style and the audio stay as they are |
| Full script | **Third draft, 11 min 44 s with the real voice** (1,780 words, 152 wpm overall). `film/milk.film.txt`, readable copy `SCRIPT.md`. With the owner to read |
| Length and title | Decided 25 December 2026 from data: 12 to 17 minutes for one story, never "Explained in 8 minutes". Evidence in `docs/growth-playbook.md`. Title A: "Mariana Trench: What the First Two Men Saw at the Bottom". Title B for the A/B test: "Mariana Trench Mystery: The Fish That Shouldn't Be There" |
| Thumbnails | Five made. First choice `thumb-3-eyes-and-face.jpg` |
| Channel description | New text in `docs/channel-description.md`; the owner pastes it into Studio |
| Full build | Starts when the owner says go on the script |

**Sets the script still needs:** `yard`, `tank`, `deck`, `sputnik`, `snow`, `radio`, `scale`, `voice`, `rise`, `paperwork`, `quote` for this film, `house60`, `gaugewrong`, `cradle`, `dent`, `cameron`, `jamieson`, `cukes`,
`hotel60`, `endcard`; in `floor.js` the modes `lift` and `split` and the shots `star` and `milk`; in `ball.js` the shots `hiss`, `leak`, `ping`, `release`, `phone`, `photo`, `bars`, `mirror`, `clasp`, `bangface`.
Better hands come first for anything close up.

**Next for us:** read SALTED's retention with vidIQ once YouTube has data (`docs/toolbox.md`, Connectors).

**`main` holds everything since 25 December 2026,** at the owner's request. Work on `ccr-daaf9999-1k5x5z` if the session gives that branch, and at every milestone
bring `main` up to it with a plain fast-forward: `git push origin HEAD:main`. Never force it.

**Never edit `studio/scene3d/film/` while a render runs from it.** Copy the folder and render from the copy.

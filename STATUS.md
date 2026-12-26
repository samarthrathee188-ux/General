# Where we are

Update this file whenever something important changes, and push. Newest state only; history is in git.

**Updated:** 27 December 2026

**Now:** film two, `scripts/04-mariana-trench/`, **second cut, 12:06, finished, checked and sent to the owner on 25 December 2026** with everything the upload needs: phone copy, laptop parts, three thumbnails, captions,
`film/UPLOAD.md`. The owner's four notes on the first cut (no still scenes, real texture, a believable handshake, a story that ties together, no "watch next") are answered; what and how is the last table
in `docs/craft-library.md`. **Do not upload the first cut (11:48).** Next: the owner watches it and uploads it.

**The script room is built (27 December 2026).** Say `/varnish-script`, or "next film". Agents in `.claude/agents/` run in order: `topic-scout`, `story-researcher`, `story-architect`, `script-writer`, `fact-checker`, three `cold-viewer`s, `script-judge`, `prompt-director`. `studio/storygate.py` stops any step whose file does not show the rules at work (`docs/rulebook.md`, and the skills named in each agent). A rehearsal is in `docs/examples/script-room-rehearsal/`. The rules of the relay are in
`.claude/skills/varnish-script/SKILL.md`, the script format in `format.md` beside it. `studio/scriptcheck.py` measures every script; `studio/scene3d/film/delivery.py` makes the narrator obey voice marks (stress, pauses, tones).
**Film three is being written by the script room: `scripts/05-pompeii/`, "Pompeii: Everyone Ran. One Man Sailed In".** The owner was asleep and had said to go straight through, so the scout's pick was taken; the other four topics are in `research/topics/2026-12-26.md` if the owner prefers one.
**To resume, in any session:** run `python studio/storygate.py 05-pompeii`. It prints the first step that is not finished and who does it. Then follow `.claude/skills/varnish-script/SKILL.md` from there. Finished steps stay finished; never start again. If a step's file exists but the gate stops it, send the gate's lines to that agent.
**The big question of this film, opened on 27 December:** Philippe Mudry argues that the rescue fleet never left the harbour ([2020](https://riviste.unime.it/index.php/classicavox/it/article/view/4111)), and wrote a second article on the admiral's death ([2022](https://riviste.unime.it/index.php/classicavox/it/article/view/4152)). Both open now. If `sources.md` still lists X1 as a LEAD, the researcher was cut off: finish that first, then let the architect decide whether it changes the plan.
**Still wanted from the laptop:** the study run stopped after one video (`python studio/transcripts.py research`, run again until it says it is done). It improves the evidence and blocks nothing.

**Film one, SALTED:** live since 24 December (`SCG-EwoxuCE`). The owner's early numbers show viewers leaving in the first minutes (the figures stay out of this public file).
Too few views to prove anything, but its second minute stops the story to introduce two men nobody clicked for. **No film of ours does that again.**

| Step | State |
|---|---|
| Sources | Good. Still unopened: the fish paper's own page |
| Structure | Changed from the production prompt: the film **is** the dive. The depth gauge never stops, and backstory arrives in short pieces on the way down |
| Faces with eyes and brows, the ball inside and out, sea floor, fish | Built: `studio/scene3d/film/face.js`, `ball.js`, `floor.js`, `deep.js` |
| Demo of the opening | **Approved by the owner on 25 December 2026:** the animation style and the audio stay as they are |
| Full script | Fourth draft, with the new ending. `film/milk.film.txt`, readable copy `SCRIPT.md` |
| Length and title | Decided 25 December 2026 from data: 12 to 17 minutes for one story, never "Explained in 8 minutes". Evidence in `docs/growth-playbook.md`. Title A: "Mariana Trench: What the First Two Men Saw at the Bottom". Title B for the A/B test: "Mariana Trench Mystery: The Fish That Shouldn't Be There" |
| Thumbnails | **Fourth set**, realistic, path traced in Blender: `dive-1-trench.jpg` (first choice), `dive-2-trieste.jpg`, `dive-3-floor.jpg`. The owner rejected the older ones, and every one-line teaser. How and why: `thumbnails/README.md` |
| Channel description | New text in `docs/channel-description.md`; the owner pastes it into Studio |
| Full build | **All 68 beats drawn and looked at.** New modules in `studio/scene3d/film/`: `hands.js`, `clasp.js`, `sea.js` (deck, radio room, the climbing voice), `props.js` (tank, elephant, Sputnik, chart, quote, dial, end card), `yard.js`, `modern.js` (moon, robot, Cameron, snailfish, sea-floor animals), `rooms60.js` (White House, hotel) |
| Score | `film/score.py`, every beat timed; -14.1 LUFS, peak -1.2 dBFS on the finished film |
| Render | Second cut: about 1 h 30 min of drawing for 12:06 with four processes (0.87-1.38 s a frame; the surface texture costs the extra). Four shots were redrawn after looking at the pieces and put back with `splice.sh` |

**To rebuild it from nothing:** `tools/setup-studio.sh`, then the commands in `CLAUDE.md`: voice, `score.py`, `master.sh`, probe and `snaps.py`, copy the **whole** `studio/scene3d/film/` folder
(the page needs its HTML as well as its `.js`), `render_all.sh`, `assemble.sh`.

**Next for us:** read SALTED's retention with vidIQ once YouTube has data (`docs/toolbox.md`, Connectors).

**`main` holds everything since 25 December 2026,** at the owner's request. Work on `ccr-daaf9999-1k5x5z` if the session gives that branch, and at every milestone
bring `main` up to it with a plain fast-forward: `git push origin HEAD:main`. Never force it.

**Never edit `studio/scene3d/film/` while a render runs from it.** Copy the folder and render from the copy.

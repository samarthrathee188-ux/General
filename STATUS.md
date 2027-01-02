# Where we are

Update this file whenever something important changes, and push. Newest state only; history is in git.

**Updated:** 2 January 2027

**The field is wider (the owner, 2 January 2027):** explainers, how things work and true "what if", with question titles, reverse-engineered from last month's winners. Measured and written up in `docs/studies/question-explainers.md`; new tool `ytscout/month.py`.
**vidIQ is built into the loop (2 January 2027):** skill `varnish-vidiq`, test results `docs/studies/vidiq.md`, first page `research/vidiq/caisson-leads.md`. About 210 credits a film. Not tried yet: its thumbnail maker and film watcher, which wait for the owner's yes; no helper has read a vidIQ page in a real run yet.
**New in the toolbox:** `explainer-video`, 133 worked three.js examples, cutaways and exploded views above all; tested, and fetched by `tools/setup-studio.sh`.
**Film four is the Bronze Age collapse, `scripts/08-bronze-age/` (the owner's pick, 2 January 2027).** The owner's plan comes from vidIQ's AI coach: three suspects, 38 to 45 minutes. Read `owner-brief.md` there first: what stays, and eleven things in it that are wrong or unproved. **The owner's opening and instructions are in: `owner-opening.md`** (word for word). They asked us to write the whole script and go straight on to the film. Keep the voice, the order and the five chapters; change only what is false, and say what. **Now:** step 2, facts. Then leads (the coach's first title is nearly that of a film of last month), plan, script, fact-check, viewers, judge, then script and narration to the owner before anything is drawn. Titanic and Chernobyl are next best (`research/vidiq/2027-01-02-topic.md`); the Brooklyn Bridge is parked, facts and leads finished. **Rule from the owner: long films that small channels won with in the last month, and high search with low competition on vidIQ, before any research.**

**Film four, `scripts/07-brooklyn-bridge/`, starts again as the whole bridge (the owner, 2 January 2027).** A signed script about one worker was rejected: our films promise a place and then follow a man. **New standing rule: the place or the event is the main character, and the viewer is taken there** (`docs/studies/place-films.md`, rulebook rules 9 and 23, lesson 1, and the agents' files). The old version is in `v1-john-myers/`; its best scenes become one chapter.
**The leading feeling is awe, with dread inside the chapters (the owner, 2 January 2027).** vidIQ was consulted on how to write it: its script tool has no answer to an idea, but three breakout place films were read through it (15 credits): `docs/studies/place-scripts.md`. **Warning there: a 2.4M film has told the same list of events in the same order; ours needs its own shape (the climb, from the river bed up).** **The owner chose the climb (2 January 2027): it is settled, the architect plans it and does not choose again.**
**Step 2, facts for the whole bridge, is done** (seven levels, river bed to today; today from city and NTSB records, rows M). **Step 3, leads, is done:** the fire under the river won with three strangers and now carries the whole climb; working title "How Does the Brooklyn Bridge Stand on Wood That Burned?" **Now:** step 4, the plan. Then script, fact-check, NEW viewers, NEW judge. **The owner wants the script and the narration audio together before anything is drawn.** vidIQ: 66 credits are approved for three test thumbnails; anything more, ask. Page pictures at archive.org open; `sources.md` says how.

**An idea for film five, not started:** the burned library of Herculaneum, read by machine; from the owner's vidIQ blueprint, `research/vidiq/2027-01-02-blueprint-film-five.md`. It waits for the owner's word and for what viewers do with film four.

**Every helper now has its own model, effort and memory limit (1 January 2027),** tested where it mattered: `docs/helper-settings.md`. Two helpers at once, three at most, and a new chat for each film.

**Film two, the Mariana Trench, is live** (`Pd-xqSzNDd8`, "Mariana Trench: What the First Two Men Saw at the Bottom", second cut, 12:06; the owner said so on 27 December 2026). **It is finished. Its faults are lessons, not repairs**
(`research/lessons.json`): nobody changes it, the depth counter included. Still to come: what its viewers did (`channel-analyst`, once there are 100 of them).

**The script room is built (27 December 2026).** Say `/varnish-script`, or "next film". Agents in `.claude/agents/` run in order: `topic-scout`, `story-researcher`, `story-architect`, `script-writer`, `fact-checker`, three `cold-viewer`s, `script-judge`, `prompt-director`. `studio/storygate.py` stops any step whose file does not show the rules at work (`docs/rulebook.md`, and the skills named in each agent). A rehearsal is in `docs/examples/script-room-rehearsal/`. The rules of the relay are in
`.claude/skills/varnish-script/SKILL.md`, the script format in `format.md` beside it. `studio/scriptcheck.py` measures every script; `studio/scene3d/film/delivery.py` makes the narrator obey voice marks (stress, pauses, tones).
**The whole flow is tied together (27 December 2026).** Say "next film", or `/varnish-film`: seventeen steps, fourteen agents, one gate (`python studio/storygate.py <slug>`), four decisions for the owner (topic, the finished film, title and picture, upload). Four roles were missing and are built: `sound-director`, `film-builder`, `film-critic`, `channel-analyst`. `package-architect` now also finds the five ways in (`leads.md`) before the story is planned.
**It learns through `research/lessons.json`** (`studio/lessons.py`): every agent must show at least one of our own lessons at work or the gate stops it. One film makes a TEST, two that agree make a RULE, the owner's word is a RULE at once, what keeps failing is dropped. It learns only when somebody runs it.
**What has been tried:** see `docs/examples/loop-test/`. **Not yet:** the whole loop on a real film. The first film will find faults in it.
**TOI studied (27 December 2026):** `docs/studies/toi.md`. Eight principles went to the agents as lessons 21 to 28, all still tests. Learn from it, never copy it.
**Film three, `06-pyramid-door`, is finished and with the owner (1 January 2027, 21:30 UTC): fourth cut `1fe8919c8342`, 15:57, with captions and three thumbnails. Three screenings, every one said FIX; the repairs after the third were checked by the producer, not by a new critic. Next: the owner watches it and picks a title and thumbnail (`package.md`), then `package-architect` writes `film/UPLOAD.md`, then the owner uploads. Left open on purpose: still shots at 7:46-9:02, the dark page four times at 11:42-12:52.**
- **Signed, do not reopen:** facts, script `e194e3e6b5fd`, narration, design (153 shots), sound. Settled by blind viewers: 16 minutes, and the temple scene after the pyramid is open.
- **Pictures:** all 153 shots drawn. Read blind twice: 73 misses, 53 shots redrawn, then 5 real faults, all repaired (`stills.md`, `stills-2.md`). The near misses stay: the voice makes them clear.
- **Drawn:** 25 parts of 40 seconds, 2 to 3 s a frame, four at a time; they and the film are in the scratch folder of this session only. On a new machine: `film/shots.py` with the voice, then `render_all.sh` with `EXTRA="--sets scripts/06-pyramid-door/film/sets"`. The voice: `studio/tableread.py` (times must equal `film/timing-v7.json`); the sound: `film/score.py`; the photograph: `images/LICENCES.md`.
- **Next:** the cold screening (`screening.md`), repairs by `splice.sh`, then to the owner with three packages (`package.md`: the face with the candle, or NO DOOR? on a real 1851 photograph), then `film/UPLOAD.md`.
- **The owner's first priority:** no glitches, and picture, word and sound that match, the first time. They are on a phone. Open: nobody who reads Arabic has looked at the wall.

**The picture agent is built (27 December 2026):** `visual-director` designs what the viewer sees, object by object, on the words and voice marks of a finished script, and judges the stills. Its method is `docs/visual-rulebook.md`, its words `studio/visual_words.json`, its checkers `studio/shotcheck.py` and `studio/framecheck.py`.
The renderer gained contact shadows, light shafts, motion blur and wet floors for it (top of `studio/scene3d/film/stage.js`, `wet.js`); all are off unless a shot asks. Tested on three lines of film one, designed by the agent and built (`studio/scene3d/film/london.js`), before and after in `docs/examples/visual-director-test/`. It has done 12 seconds, not a whole film. Every figure now has real skin and cloth (`cast.js`). **Settled:** `prompt-director` says what each minute must do to the viewer and writes the work orders; `visual-director` decides every object, light and lens.
**Real water (27 December 2026):** `studio/scene3d/film/water.js` draws an open sea from its wave spectrum, a sky, and water thrown up by anything from a stone to a charge. The owner asked for a small example, so the TNT line of the Mariana film was drawn again in four shots (`blast.js`, set `tnt`), with each action on its own word; `docs/examples/water-test/`. **It is not in the finished film.** To put it in: make that line its own beat (`@ tnt`), apply `score-retimed.patch`, render 121.68 to 131.75 s and splice. About 2.0 to 2.6 s a frame with four processes, twice the usual.
**The owner decided on 27 December 2026 that the new TNT shot stays out of the finished Mariana film.**
**The title and thumbnail agent is built (27 December 2026):** `package-architect`, method in `docs/packaging-rulebook.md` (each rule with its evidence), checker `studio/thumbcheck.py` (gets the real shelf, finds outliers, measures, hides ours in a feed). First job done: three new packages for the Mariana film in `scripts/04-mariana-trench/package.md`, pictures `thumbnails/pack-1-crack.jpg`, `pack-2-real.jpg`, `pack-3-ball.jpg`. Best first: the crack, the ball, the faces. They replace the `dive-*` set, which came last with the first strangers. The owner has not chosen yet.
**Parked, not a film:** `scripts/05-pompeii/`. It was started by mistake as a test of the script room and stopped by the owner. It holds a finished fact bank, a plan and a draft whose fact-check is not finished (29 lines open). Leave it alone unless the owner asks for it.
**What is ready:** topic scout, researcher, architect, writer, fact-checker, gatekeeper, rulebook, the directed voice, the listener and the table read, each used at least once on real material. **Not yet used:** the three blind viewers in their final form, the judge with its new three-way verdict, and `prompt-director` working from a finished script.
**Still wanted from the laptop:** the study run stopped after one video (`python studio/transcripts.py research`, run again until it says it is done). It improves the evidence and blocks nothing.

**Film one, SALTED:** live since 24 December (`SCG-EwoxuCE`). The owner's early numbers show viewers leaving in the first minutes (the figures stay out of this public file).
Too few views to prove anything, but its second minute stops the story to introduce two men nobody clicked for. So we do not do it again; it is lesson 8, still a guess until enough viewers show it.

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

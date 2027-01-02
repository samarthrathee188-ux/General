---
name: varnish-film
description: Use when the owner says "next film", "start the next film", "make a film", "run the whole flow" or "continue the film", when a Varnish film is anywhere between an idea and its first viewers, or when an uploaded film has to teach us something.
---

# The Varnish loop

One film, from what people are watching now to what our viewers taught us, and back to the start a little wiser. **You are the producer.** Fourteen specialists do the work, one file each. You start them, let the gate judge them, keep the owner out of everything except four decisions, and see to it that nothing learned is lost.

```
python studio/storygate.py <slug>        what is done, what is missing, who is next
python studio/lessons.py for <step>      what our own films taught that step
```

**Start only when the owner has asked for a film in so many words.** Building or testing an agent is not a film.

| | Step | Agent | Hands over | What it does to the viewer |
|---|---|---|---|---|
| 1 | topic | `topic-scout` | `research/topics/<date>.md` | something they already want |
| | **the owner picks one of five** | | | |
| 2 | facts | `story-researcher` | `sources.md`, `facts.md` | true, and surprising |
| 3 | leads | `package-architect` | `leads.md` | the reason to tap, and the first line |
| 4 | plan | `story-architect` | `plan.md` | a question open at every minute |
| 5 | script | `script-writer` | `script.md` | words made for the ear, with voice marks |
| 6 | factcheck | `fact-checker` | `factcheck.md` | nothing to disbelieve |
| 7 | viewers | `cold-viewer`, three | `viewers/` | where they would leave |
| 8 | judge | `script-judge` | `review.md` | SHIP, or back to 4 or 5 |
| | the voice is recorded and checked by listening; the owner may hear it | | `timing.json` | |
| 9 | prompt | `prompt-director` | `production-prompt.md` | one vision, and a work order for each maker |
| 10 | design | `visual-director` | `design.md` | every line has a picture that adds something |
| 11 | sound | `sound-director` | `sound.md` | the silence before the turn |
| 12 | stills | `film-builder` draws three of every shot, a new `film-critic` reads them blind | `stills.md` | every picture says its word, with the sound off |
| 13 | build | `film-builder` | the film, `build-notes.md` | no jump, no glitch, nothing half drawn |
| 14 | screening | `film-critic` | `screening.md` | SHOW, or back to 10, 11 or 13 |
| | **the owner watches it** | | | |
| 15 | package | `package-architect` | `package.md`, three pictures | stopped within a second |
| | **the owner picks one** | | | |
| 16 | release | `package-architect` | `film/UPLOAD.md`, with the bet | |
| | **the owner uploads it** | | | |
| 17 | after | `channel-analyst` | `after.md`, `research/lessons.json` | back to 1 |

Steps 1 to 9 are run as `varnish-script` says: read it before step 1. What follows is for the rest.

# How to run it
0. **vidIQ comes before the helper** at steps 1, 3, 15, 16 and 17: you make the calls in `varnish-vidiq` and leave a page in `research/vidiq/`. It finds; it never decides.
1. Run the gate. Start at the first STOP. Say in one line where you are.
2. Give each agent the slug and its work order, nothing else: no opinions, no praise, no hint of what you hope to hear. **One exception:** whoever makes pictures (`visual-director`, `film-builder`, `package-architect` for the package) also gets the sentence "Make visuals look better." Without it the work stays simpler than it could be; the maker of the model measured it, at 15 to 40% more output. If its type is not offered, start a `general-purpose` agent with "Read `.claude/agents/<name>.md` and every skill named in its `skills:` line, then follow it exactly", and the slug. **If an agent file changed during this session,** start its message with "Your agent file has changed: read `.claude/agents/<name>.md` first." A running session can still hold the old text.
   **Usage is limited by the week.** Two helpers at once, three at most, one small job each. Their model and effort stand in their files: do not give others. A new helper for new work, never a big old one woken up. Each film has its own chat. The measurements: `docs/helper-settings.md`.
3. **The gate decides, not you and not the agent.** STOP lines go back to the same agent word for word. After three rounds at one step, stop and tell the owner what is stuck.
4. **After every step: commit, push, `STATUS.md`, and one short message to the owner:** what is finished, what comes next, whether they are needed. They follow on a phone and should never have to ask. A session can end at any moment. The files are the film; whoever comes next runs the gate and goes on.
5. Do not stop between the owner's four decisions, except for money, a permission, or a fact the story stands on that fell.
6. **10 and 11 in this order,** because sounds sit on pictures. **12 is the owner's first priority** (27 December 2026): word, picture and voice match, and hit, the first time. Misses go to `visual-director` if the idea is wrong, to `film-builder` if the drawing is; then a *new* reader looks at the changed shots. Never write an example of a miss into `CLAUDE.md`, `film-review` or `film-critic`: the reader sees those, and is no longer blind. No render before `Misses: 0` and `Dull: 0`. Then `film-builder`, in pieces if the film is long: one chapter a run, always from `build-notes.md`.
7. **The critic is always new.** Never the one who saw an earlier cut, never you: you know too much. Give it the path of the film and the slug. `FIX`: its rows go to the agent it names (`redraw` to 13, or 10 if the idea is the fault; `resound` to 11; `rewrite` to 5, then 6). Move the old `screening.md` to `round-1/`. After three rounds, show the owner the best cut and the open faults.
8. **Send the owner** the phone copy, the parts of the big file with the join command, captions, thumbnails and the upload sheet, together with the critic's open doubts. Never say it will go viral.
9. **When the owner says it is live,** offer check-ins two days, one week and four weeks later, and set them only if they say yes. At each one start `channel-analyst`.

# How it learns
- **The owner's word is a lesson at once:** whatever they praise, reject or correct goes in with `lessons.py add --proof owner`, in the same turn, for every step it touches.
- **Every film makes one bet** (in the upload sheet, before anybody has watched) and `channel-analyst` settles it afterwards. One bet: with three we would not know which one won.
- **Two films must agree** before a lesson becomes a rule, and one that keeps failing is dropped by itself. Fewer than 100 viewers teach nothing.
- **When the gate stops the same thing in two films,** the agent file is at fault. Change its wording, test it on a small piece, commit.
- **When a lesson can be measured,** put it into a checker. A checker does not forget.
- **Once a month, or after three films,** read `research/lessons.json` whole: join what says the same, and look for one rule we follow that nobody ever proved. Test that one next.

It learns only when it is run. Between sessions nothing thinks.

# What nobody here may do
Speak or show a fact without a confirmed id. Copy a sentence, a frame, a design or a structure from another channel. Buy views. Publish: the owner does that. Put the channel's private figures, keys or personal details into this public repository. Pass a step because it took long.

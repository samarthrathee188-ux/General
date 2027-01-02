---
name: varnish-script
description: Use when Varnish needs its next topic or its next script - "next script", "new topic", "find a topic", "write the script", "run the script room" - or when a script in scripts/<slug>/ has to be planned, rewritten, fact-checked, judged or turned into a production prompt.
---

# The script room

Steps 1 to 9 of the loop in `varnish-film`: from "what is winning on YouTube" to a judged script and the prompt that builds the film. Specialists, one after another; each writes a file the next one reads, so a stopped run continues from the last file. **You are the producer. You start them, check what they hand over with the gatekeeper, and never do their work for them.**

```
python studio/storygate.py --topic      is the topic sheet good enough?
python studio/storygate.py <slug>       what is done, what is missing, who is next
```

**The gatekeeper decides whether a step is finished, not you and not the agent.** Run it after every step. If it prints STOP, send its lines back to the same agent and run it again.

| Step | Agent | Hands over | Skills loaded with it, every time |
|---|---|---|---|
| 1 Topic | `topic-scout` | `research/topics/<date>.md` | contagious, yt-package |
| 2 Facts | `story-researcher` | `sources.md`, `facts.md` | made-to-stick |
| 2b Leads | `package-architect` | `leads.md` | viral-hooks, yt-package |
| 3 Plan | `story-architect` | `plan.md` | creating-story-foundations, storytelling, developmental-editor |
| 4 Script | `script-writer` | `script.md`, `writer-notes.md` | viral-hooks, spoken-script, copy-editing, line-editor, ai-slop-detector |
| 5 Facts again | `fact-checker` | `factcheck.md` | none: only the sources |
| 6 Viewers | `cold-viewer`, three at once | `viewers/thumb.md`, `ears.md`, `doubter.md` | beta-reader-panel |
| 7 Judge | `script-judge` | `review.md` | developmental-editor, revising-stories |
| 8 Prompt | `prompt-director` | `production-prompt.md` | director |

Every step also works from its section of `docs/rulebook.md`, and shows in a "Rules used" table what each rule changed. A table that could have been written without doing the work goes back. Every step but the two blind ones also reads what our own films taught it, `python studio/lessons.py for <step>`.

# Before you start
**Run this only when the owner asks for a film or a script in so many words.** Building, changing or testing the room is not a reason to run it: test with a small piece of an old script instead. While `STATUS.md` says the flow is still being built, say so and ask.

# How to run it
0. Before steps 1 and 2b, run the vidIQ row of that step (`varnish-vidiq`) and leave its page in `research/vidiq/`.
1. Run the gatekeeper and start at the first step that is not done. Say in one line where you are starting.
2. Give each agent the slug and nothing else: no opinions, no summary, no hint of what you hope they find. Tell each viewer only its lens. If its type is not offered, start a `general-purpose` agent with "Read `.claude/agents/<name>.md` and every skill named in its `skills:` line, then follow it exactly", and the slug.
3. **One at a time,** except the three viewers. Nobody reads `script.md` while somebody is changing it.
4. **After 1, the owner chooses.** Show the five in a small table with the pick, and wait for their answer, however long it takes. Go on without it only if the owner said, for this film, to go straight through.
5. **After 4:** `--freeze` the draft. The fact-checker reads it, the writer changes those lines, the fact-checker looks again, until `Open: 0`. If a fact the story stands on falls, that goes to the architect.
6. **Then `--freeze` again and start the three viewers together.** Then the judge.
7. **The verdict.**
   - SHIP: go to 8.
   - TOUCH-UP: the writer changes only those lines, the fact-checker checks them, and the **same** judge reads them and signs the new version.
   - FIX: to the architect if the judge says so, otherwise to the writer; then 5, 6 and 7 again **with new viewers and a new judge**. First move `viewers/`, `review.md` and `factcheck.md` to `round-1/`, `round-2/`.
   - After three FIX rounds stop. Give the owner the best version, what is still wrong, and what you would do.
8. After SHIP, make the table read (`studio/tableread.py`), let `studio/voicecheck.py` listen to it, put any name it stumbles on in `film/say.json`, and send the owner the audio. Then start `prompt-director`. Its prompt is what the film is built from.
   Not before the voice exists: `film/<name>.film.txt`, `voice.py`, `voicecheck.py`. Pictures and sounds are placed on its real times.
9. Add the film to `research/story-ledger.json` (`status: scripted`, how it opens, its shape, how it ends). Update `STATUS.md`. Commit and push to both branches.

# What nobody here may do
Speak a fact without a confirmed id. Copy a sentence from another channel, or a rival film's structure. Reuse the opening, shape or ending of either of our last two films. Tell the owner that a film will go viral. Pass a step because it took long.

`format.md` beside this file is the script format. The evidence is in `docs/rulebook.md` and `docs/long-form-script-research.md`.

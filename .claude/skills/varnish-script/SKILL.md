---
name: varnish-script
description: Use when Varnish needs its next film idea or its next script - "next script", "new topic", "find a topic", "write the script", "what should film three be" - or when a script in scripts/<slug>/ has to be planned, rewritten or judged before production.
---

# The script room

Five specialists, one after another. Each writes a file that the next one reads, so a stopped run continues from the last file. **You are the producer: you start them, check what they hand over, and never do their work for them.** The judge must never be the writer.

| Step | Agent | Hands over | Go on only if |
|---|---|---|---|
| 1 Topic | `topic-scout` | `research/topics/<date>.md` | five scored stories, none in the ledger; the owner has picked one |
| 2 Facts | `story-researcher` | `scripts/<slug>/sources.md`, `facts.md` | 30 or more facts, the best ten opened and confirmed, one big idea |
| 3 Plan | `story-architect` | `scripts/<slug>/plan.md` | turns, questions, fact spending and voice map are all filled in |
| 4 Script | `script-writer` | `scripts/<slug>/script.md` | `python studio/scriptcheck.py scripts/<slug>/script.md` exits 0 |
| 5 Judge | `script-judge` | `scripts/<slug>/review.md` | the verdict is SHIP |

**How to run it**
1. Look at which files already exist and start at the first missing one. Tell the owner in one line where you are starting.
2. Start each agent with the slug, the paths it must read, and nothing else: no opinions, no summary of an earlier step. For the judge, do not mention what the plan intended.
3. If an agent type is not available, start a `general-purpose` agent with: "Read `.claude/agents/<name>.md` and follow it exactly", then the slug.
4. One at a time: start the judge only after the writer has replied, never while `script.md` is still changing. FIX goes back to `script-writer` with `review.md`. When the judge blames the plan, `story-architect` goes first, then the writer. Every round gets a new judge: nobody can read the same story cold twice. Move the old `review.md` to `review-1.md` before a new one is written. After three rounds stop, and show the owner the best version and what is still wrong.
5. **One stop: the topic.** Show the five in a small table with your pick, and wait. If the owner already named a topic or said to go straight through, do not stop.
6. After SHIP: add the film to `research/story-ledger.json` (`status: scripted`, and how it opens, its shape and how it ends), update `STATUS.md`, commit, push. Then `prompt-director` turns the script into the production prompt.

**What no step may do:** speak a fact without a confirmed id; copy another channel's sentences or a rival film's structure; reuse the opening, shape or ending of either of our last two films; promise the owner that a film will go viral. `format.md` beside this file is the script format. The evidence is in `docs/long-form-script-research.md`.

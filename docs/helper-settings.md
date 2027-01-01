# Which model, how much effort, how much memory

Measured on 1 January 2027, because the weekly limit ran out in three days. The settings themselves stand at the top of each file in `.claude/agents/` (`model`, `effort`, `autoCompactWindow`).

| Helper | Model | Effort | Memory | Why |
|---|---|---|---|---|
| `cold-viewer` | Sonnet | medium | 100k | Tested: got lost in the same stretch as Opus and came back at the same line, for about 40% of the usage |
| `fact-checker` | Opus | high | 200k | Tested, below |
| `story-researcher`, `story-architect`, `script-writer`, `script-judge` | Opus | high | 200k | Facts and story decide whether anybody stays. Not tested lower |
| `film-builder`, `film-critic`, `package-architect` | Opus | high | 200k | The picture is the owner's first priority, the package decides the click. Not tested lower |
| `visual-director` | Opus | high | 300k | Writes the longest file of a film. Not tested lower |
| `topic-scout`, `prompt-director`, `sound-director`, `channel-analyst` | Opus | medium | 200k | A clear recipe, and a tool or the gate measures the result. Medium is the model's own default. Not tested |
| `showrunner` | Opus | medium | 300k | Starts others and reads the gate. Not tested |

## The test
The first draft of film three has faults that we know, from its real fact-check. One run each on spoken lines 80 to 180, so this is a hint, not a proof. Usage is weighted by API prices; how the plan's limit counts is not public.

| | Usage | Known faults found in the spoken lines, of 19 | Reported open |
|---|---|---|---|
| Sonnet, high | 1.37 | 12 | 51, many of them trifles |
| Opus, medium | 0.98 | 8 | 21 |

- Both found every line that was flatly wrong. **Only Opus saw that the ending gave a reason no source gives.**
- **Sonnet was dearer here**, although its price is half: it wrote three times as much.
- Opus at medium missed eleven known overstatements. So the fact-checker stays on Opus at high.

## Rules for the producer
1. Two helpers at once, three at most. One small job each, with a short pack that holds all it needs.
2. A new helper for new work. Waking a big one reads its whole past again.
3. No helper waits more than four minutes in one command: after five, its conversation is charged again in full.
4. Do not give `model` or `effort` when starting a helper; the file decides. Change the file only after a test like the one above.
5. One film, one chat. The next film starts in a new one and reads `STATUS.md`.

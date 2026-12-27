# script.md, the format every step shares

`studio/scriptcheck.py` reads it, the voice performs it, and the production prompt is written from it.

```
# Working title
== Chapter name                                  a chapter; never read aloud
[open bag | where did the stones come from?]     a question the viewer now holds. The first word is its name
[turn - | the expert says they are real]         fortune turns: + for the person we follow, - against them
[turn -! | the ground itself was planted]        the ! marks the one big turn, in the second half
[close bag]                                      its answer has just been said
[hold 2.5]                                       silence, in seconds, picture only
The men find a ruby on top of an ant hill. {C2.3}
[tone=heavy gap=.9] Ants don't dig *down* | from the outside. {C2.4}
> a note for the builder: what must be on screen here
```

Marks for turns and questions stand on their own line, just after the words that cause them. One spoken sentence a line. The source ids come last, in braces.

**Voice marks.** Fenrir really does these; nothing else changes him (capitals, dots and exclamation marks do almost nothing).

| Mark | What the listener hears | Use it for |
|---|---|---|
| `*word*` | longer, higher, a little louder | the one word that carries the meaning; at most one a line, and not every line |
| `\|` or `\|.6\|` | a wait inside the sentence, .25 s or as written | just before the word they are waiting for |
| `gap=.9` | silence after the line; .4 is normal | letting something land. After a big one, 1 to 2 |
| `tone=close` | quieter, lower, slower | a private thought, a secret, being alone with someone |
| `tone=urgent` | quicker, higher, livelier | things are happening now |
| `tone=heavy` | slow and low | the line that lands. About one every three minutes |
| `end=up` | the last word hangs | a line that is not finished, before a turn |
| `end=down` | the last word closes | a door shutting |
| `rate=.95` | a pace of its own | long lists of facts: 1.05. A hard idea: .92 |

The whole film runs at 800 to 950 letters a minute, pauses included, which is about 170 words of ordinary length. `scriptcheck.py` counts it. The owner found slower narration dull, so a slow line is paid for by quicker ones.

A question left open is allowed at the end if its line says `unanswered`: `[open eyes | what did he see? unanswered]`.

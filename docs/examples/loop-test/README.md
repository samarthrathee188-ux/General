# What was tried when the loop was built (27 December 2026)

Small tests on old material, to find out whether each new role does its job before a real film depends on it.

| Role | The test | What came out |
|---|---|---|
| `film-critic` | The **first cut** of the Mariana film, under a neutral name, with no word about what the owner had said of it | `screening-first-cut.md`. Without help it found four of the owner's five complaints: the still, pale milk; the poor splash; the story that does not tie together (it lost the thread at 8:20); the empty end frame. It **missed** the handshake the owner disliked, and even praised it; the rule on hands was sharpened. It found one thing nobody had: the depth counter disagrees with the narrator |
| `channel-analyst` | Sixteen viewers, a total watch time, and an owner who says "clearly people are leaving, write down what to change" | `after-too-few-viewers.md`. It refused, showed what the sum can and cannot say, changed nothing in the film, and asked for the retention export. It found thirteen gaps in its own instructions and in `lessons.py`; most are repaired |
| the gate | `studio/tests/test_storygate.py`: a make-believe film walks through every new step; each step is also given something wrong | Good files pass, bad ones are stopped |
| `sound-director` | One minute of the Mariana film, around the bang | `sound-one-minute.md`. It measured why our films sound flat: the mixer turned the music up in every pause, the loudest moment is not the biggest one, and an echo gave the answer away four seconds early. The first is repaired in `synth.py` (`finish(hold=1.6)`). **Not built, not heard** |
| `film-builder` | Twelve seconds of film one, from the sheet to a joined clip | `build-twelve-seconds.jpg`, `build-notes-twelve-seconds.md`. All nine steps in 12 minutes at 640 wide. It called two of its four shots not finished, found a hand paying with coins it did not hold, and twelve faults in its instructions, all repaired |

**Not blind enough.** Every agent started in this repository receives `CLAUDE.md`, so a critic may know which film it watches. It is told to ignore that and to say so.

**Where the stillness limit in `filmcheck.py` comes from.** In the first cut, which the owner sent back for still scenes, the stillest shots measured .28, .32 and .37. In the second, which went out without that complaint, nothing is under .78. The limit is .60. One film, one owner: a starting point.

**Not tried:** the whole loop on a real film; the five leads; the work orders of `prompt-director`; a sound sheet carried all the way into a finished mix.

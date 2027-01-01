# Pack: finish Giza (1 January 2027, 12:20 UTC)

The builder before you was stopped by a limit. **Every Giza row now exists** in `film/rows_giza.py`, and the sets are written: `giza_s2.js`, `giza_s4.js`, `giza_s5.js`, `giza_s6.js`, `giza_s7.js`, helpers `giza_kit.js`, `giza_land.js`, `giza_men.js`. What is missing is looking. `build-notes-giza.md` is from 28 December: its "Next command" is out of date, its commands and traps still hold.

1. Draw three stills (`shot-NN-a/b/c.jpg`, 960 wide, in `stills/`) of 17, 18, 19, 23, 27, 28, 30, 49, 52 to 62, 98, 137, 144. First one sheet of them all small, to find what does not load or is wrong; repair; then the good ones.
2. Hold each against its own part of the design: `grep -n "^.*Shot 54\b" design.md` or similar, `sed -n` for that part only. **Do not read the whole design, nor `giza2.md` whole.** One good version each. A stranger must read the spoken words in the picture with the sound off.
3. Movement: a clip 384 wide of every Giza shot that moves, all of `rows_giza.py`, then `python studio/jumps.py`. Repair what jumps.
4. Sheets `film/rough/giza-1.jpg` and so on. Update `build-notes-giza.md`: next command, one row for each shot, `Jumps: N`, `Open: N`, honest.

Others work on the books at the same time. Shared and not yours: `crew.js`, `levering.js`, `titles.py`. At most three drawing processes at once.

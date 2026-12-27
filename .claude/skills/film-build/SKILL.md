---
name: film-build
description: Use when building, rendering, repairing or delivering a Varnish 3D film from its design and sound sheets - drawing sets, running voice, probe, stills, render, splice, assemble - or when a render is slow, jumps, stops or has to be continued by another session.
---

# Building the film

Time is lost in three ways: drawing before the picture is right, finding a fault after the full render, and losing work when a session stops. This order prevents all three.

| | Step | Done when |
|---|---|---|
| 1 | **Voice** (`voice.py`), then `studio/voicecheck.py` | Every line heard correctly; `timing.json` exists. Nothing is timed before this. A script without voice marks goes back to the writer; do not add them yourself |
| 2 | **Hardest shot first.** Draw the one still the design is least sure of | It does its job at 320 pixels wide. If it cannot be done, say so now, not at the end |
| 3 | **Rough whole film.** Every shot with its set, camera and hero, `render.js --stills`, one frame at the start, middle and end of each | You can follow the story with the sound off. **Every `cam=` is a name its set knows:** an unknown one draws another shot and says nothing. You may change camera names, never words |
| 4 | **Finish set by set:** textures, light, air, small life (`docs/visual-rulebook.md`, section 8) | `studio/framecheck.py` passes, or one sentence says why not, and you have held each still against its row in the design. The producer then has `visual-director` judge them |
| 5 | **Movement.** `--probe` and `snaps.py`; a strip of every gesture, splash and hand **before** the render: `render.js --stills` at twelve times, tiled with ffmpeg | No jump left unexplained, and every hand really holds what it holds. **Stop here:** three stills of every shot go to somebody who has read nothing (`studio/silent.py`, `film-critic`). Nothing is rendered until they read every picture as its words |
| 6 | **Score** from the sound sheet, `master.sh` | `synth.py` lists no line with the bed nearer than 10 dB and no swelling pause; each cue stands above the voice for at least a tenth of a second, in a band where the voice has little; loudness on target |
| 7 | **Full render** from a **copy** of the whole `studio/scene3d/film/` folder **with `studio/scene3d/kit.js` one level above it**, as here: `render_all.sh`, four processes, resumable. For a small test `PIECE=3 EXTRA="--w 640" render_all.sh ...`, always into a new folder | All pieces there. Look at each as it lands |
| 8 | **Repair** only the bad shots, `splice.sh` | Both seams compared; the probe run again after the last change to any set |
| 9 | **Join** (`assemble.sh`), then `studio/filmcheck.py --timing --sheets` | Every LOOK line repaired, or explained in one sentence |

Before anything: the project's Python environment, and `export NODE_PATH=$(npm root -g)`. `render.js` prints NOT FOUND for a missing file: stop there.

## Rules
- B1 **Save as you go.** Commit after steps 1, 3, 4, 6 and 8. Write in `build-notes.md` what is done and the exact next command. Another session must be able to go on from that file alone.
- B2 **Reuse before you build.** A new set costs hours. List what exists first (`docs/craft-library.md`, the files in `studio/scene3d/film/`).
- B3 **Spend where the eye is.** The five key shots get half the time. A shot of two seconds gets one good object.
- B4 **Measure the speed on ten frames** of the slowest shot before you promise a time. About one second a frame per process is normal here, water twice that.
- B5 **Never change words, order or facts.** If a line cannot be shown, send it back with one sentence.
- B6 **The script beats the design, the design beats your taste, a fact beats all three.**
- B7 No MP4, audio or model goes into git. Every picture used gets its licence line the moment it is used.
- B8 Render long things in the background and look at the first piece within minutes.
- B9 A fault repaired twice in the same way and still there needs another method, not a third try.

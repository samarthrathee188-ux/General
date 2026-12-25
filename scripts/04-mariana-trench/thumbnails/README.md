# Thumbnails, Mariana Trench

**Third set, 25 December 2026.** The owner rejected the second set: "It looked back" and "It cracked" mean nothing until the film has been watched. The rule now:
**a stranger must know the subject and feel the question from the picture alone, with no title.** The name of the place is the largest thing on it, and the picture looks like a photograph of a real dive.

| File | Words | Why it is true |
|---|---|---|
| **`real-1-alone.jpg`** (first choice) | MARIANA TRENCH / THEY WEREN'T ALONE | Piccard: "his two round eyes on top of his head spied us" (P4). The Navy's account: they "could see living and moving objects" (T8). The eye is drawn from very close; Piccard's fish was about a foot long |
| `real-2-window.jpg` (A/B test) | MARIANA TRENCH / WHAT DID HE SEE? | One main window (B4), one man who says he saw it (P4 B12). It is also the film's first shot |
| `real-3-crack.jpg` (A/B test) | MARIANA TRENCH / THE WINDOW BROKE | A secondary window, in the flooded entrance tunnel, cracked (W7 B10). It was not the one they looked through, and the film says so |

## How they are made

`real/sea.py` builds and path traces each scene in Blender Cycles on the CPU, free: `pip install bpy scipy`, then in `real/`
`python sea.py alone out.png --w 1600 --spp 72 --ev 0.7` (also `window`, `crack`), then `node lay.js alone out.png real-1-alone.jpg` puts the words on. `sea.py` holds the parts to use again: `rock`, `floor`, `wall`,
`stones`, `snow`, `water` (light you can see in the water), `trieste`, `eye`, `port` (a bolted window), `steel`. Test at `--w 640 --spp 24` (about 30 s).
Cycles is far too slow for a film here, but it is the right tool for one picture.

Keep words away from the bottom right corner: YouTube's length badge covers it.

The older sets (`thumb-1` to `thumb-5`, `shot.js`, `th.html`) are kept only as a record. Do not use them.

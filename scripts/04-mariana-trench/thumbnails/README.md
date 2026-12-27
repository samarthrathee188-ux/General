# Thumbnails, Mariana Trench

**Newest: the `pack-*` set, 27 December 2026.** What each is betting on, its title and what strangers said: `../package.md`. Licences: `LICENCES.md`. To make them again, from this folder:

```bash
cd real && python sea.py crack ../pack/crack.png --w 1600 --spp 44 --ev 0.6 && python sea.py ball ../pack/ring.png --w 1600 --spp 40 --ev 0.55 --empty   # about 2 minutes each
cd ../pack && python photo.py <Bathyscaphe_Trieste_Piccard-Walsh.jpg, 1110x1801, from Commons> real.png && python inball.py <the same photo> ring.png ball.png
for k in crack real ball; do node ../../../../studio/packaging/lay.js $k.json; done
```

Everything below is the older `dive-*` set, kept as a record.

**Fourth set, 25 December 2026.** The owner rejected two kinds of words: ones that mean nothing before the film is watched ("It looked back", "It cracked"), and teasing one-liners
("They weren't alone", "What did he see?"). The rule now: **show the place, name the place, name the event.** The hook is the event itself, and the picture does the rest.

| File | Picture | Words |
|---|---|---|
| **`dive-1-trench.jpg`** (first choice) | The Trieste going down between the walls, lamps on | MARIANA TRENCH / THE FIRST DIVE / 1960, 35,800 FEET DOWN |
| `dive-2-trieste.jpg` (A/B test) | The craft from below, close, the little lit ball under it | MARIANA TRENCH / THE FIRST DIVE |
| `dive-3-floor.jpg` (A/B test) | The craft arriving, seen past one huge eye on the sea floor | MARIANA TRENCH / THE FIRST DIVE / 1960, 35,800 FEET DOWN |

**Why each word is true.** "deeper than any man has gone before" (T17): the first dive to the bottom of the trench by people. 35,800 feet is NOAA's corrected depth (N1). The eye: "his two round eyes on top of his head
spied us" (P4); it is drawn from very close, and Piccard's fish was about a foot long.

**What sets them apart from the videos beside them** (the owner's screenshots, 25 December 2026): those show invented submarines, squid and monsters. Ours is the real craft, and the title is a solid thing
standing in the water, lit by the same lamps. No layout was copied.

## How they are made

`real/sea.py` builds and path traces each scene in Blender Cycles on the CPU, free. `pip install bpy scipy`, then in `real/`:

```bash
python sea.py first out.png --w 1600 --spp 56 --ev 0.5 --font anton.ttf      # also hero, floor; test with --w 640 --spp 20 (about 25 s)
node lay.js out.png dive-1-trench.jpg w=118 y=312                            # hero: mid=1 x=600 y=604 w=92 small=   floor: x=560 y=470 w=104
```

`anton.ttf` is `@fontsource/anton` (SIL Open Font License) converted from woff2 with fonttools. `sea.py` holds the parts to use again: `rock`, `floor`, `wall`, `stones`, `snow`, `water` (light you can see),
`title` (words as solid objects), `trieste`, `eye`, `port` (a bolted window), `steel`. Cycles is far too slow for a film here, but it is the right tool for one picture.

Keep words away from the bottom right corner: YouTube's length badge covers it.

The older sets (`thumb-1` to `thumb-5`, `shot.js`, `th.html`) are kept only as a record. Do not use them.

# Thumbnails for SALTED

| File | Use |
|---|---|
| `thumb-1-tiffany-teal.jpg` | The main one |
| `thumb-2-tiffany-red.jpg` | A/B test, second option |
| `thumb-3-planted.jpg` | A/B test, third option |

To rebuild, in one work folder:

1. Copy `images/29-tiffany-portrait-...jpg` in as `port.jpg`, then `python cut.py <folder>`.
2. Render `scene.json` as `timing.json` with `studio/scene3d/film/render.js` (`--stills 2,6,10 --rw 1920 --w 1920`), then `python gemcut.py <folder> <stills>`. The 10 s still is `red.jpg`.
3. Unpack the npm packages `@fontsource/anton` 5.3.1 and `@fontsource/archivo-black` 5.3.1 (both SIL Open Font License 1.1) into `fonts/`.
4. Copy `th.html` and `shot.js` in, then `node shot.js e d c`.

The portrait is only descreened, brightened and cut out. Nothing in the face is redrawn.

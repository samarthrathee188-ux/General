# Thumbnails, Mariana Trench

Judged at 190 px beside eight real Mariana Trench videos with 2.4M to 7.6M views (25 December 2026).

| File | Use | Why it is true |
|---|---|---|
| **`thumb-3-eyes-and-face.jpg`** | **First choice** | "his two round eyes on top of his head spied us" (P4). A reconstruction of what Piccard described |
| `thumb-4-it-cracked.jpg` | A/B test, second | The bang (W4 W7 B10). About six miles: sources give 30,800 and 32,400 feet. It shows no cracked cabin window, because that one never cracked |
| `thumb-5-only-one-saw-it.jpg` | A/B test, third | "Piccard spotted a flatfish... Walsh could see little" (B12) |
| `thumb-1-it-looked-back.jpg`, `thumb-2-7-miles-down.jpg` | The first pair, kept | |

Rebuild: render `scene-faces.json` as `timing.json` with `studio/scene3d/film/render.js --stills 6,10,14 --rw 1920 --w 1920`, save the stills as `src-two-men.jpg`, `src-face.jpg`
and `src-eyes.jpg`, then `node shot.js 3 4 5`. `scene.json` makes the first pair. Keep words away from the bottom right corner: YouTube's length badge covers it.

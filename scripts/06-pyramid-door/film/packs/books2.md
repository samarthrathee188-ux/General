# Pack: last checks of the books, and repairs (1 January 2027)

Shots 104 to 115, 122, 124a and the others in `film/rows_books.py` are drawn. Do not redesign them. Write in `build-notes-books.md` only.

1. **112 and 113, close on the book:** the page shows nonsense text. It must carry the real words of the page named in `pages.md` and `sources.md` (the slab is on p. 417 of Belzoni's *Narrative*). Copy them from there; if the words are not in the repository, say so and keep that area out of focus. Never invent a line. Check every other readable page in the book shots the same way: what can be read must be real.
2. **Movement:** a clip 384 wide of every books shot that moves, then `python studio/jumps.py`. Repair what jumps.
3. **41** (`rows_room.py`, set of the tunnel): only the first man is well lit; give the second man a rim of light. **93:** the page is seen from the side; let the camera see the lines of writing. **142** costs more than 1.5 s a frame: make it cheaper without changing what one sees.
4. Three new stills, 960 wide, in `stills/` for every shot you changed, and one tiled sheet in `film/rough/books-last.jpg`.

Design of a shot: `grep -n "^## .*112" design.md`, then `sed -n` for that part only. How to draw: `film/packs/slab2.md`, its part on commands. `crew.js` and `levering.js` are shared: do not edit them, two other builders are working.
Done when every books shot is in the notes as seen in motion, with `Open: 0` and `Jumps: 0`, or the honest number.

5. **`film/titles.py` is yours now.** Three repairs, described in `build-notes-books.md` under "Two lines of film/titles.py" and in `build-notes-cairo.md` at 118b ("two old rusty pistols" has to end at 738.70 with `cut=1`).
6. Then the same movement check, clips and `jumps.py`, for the rows of `rows_cairo.py`; write the result into `build-notes-cairo.md` with `Jumps: N` and `Open: N`. Its builder is gone, so its sets are yours too.
At most one or two drawing processes at once.

# Varnish Motion-Graphics Pipeline Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Give `studio/film.py` a `gfx` beat type that renders designer-grade animated graphics from the script, so a Varnish film holds attention the way James Jani's do, with no per-video design work and no per-video cost.

**Architecture:** A graphic is its own full-frame beat, not an overlay. `studio/film/graphics.py` exposes one renderer interface with two interchangeable backends; which backend ships is decided by a measured benchmark in Task 1. Rendered graphics are cached by a hash of their directive, so a script edit re-renders only what changed. `build.py` treats a `gfx` part exactly as it already treats a card part.

**Tech Stack:** Python 3, Pillow, ffmpeg (libass), pytest. Node 22 + Remotion 4.0.550 **only if Task 1 says so**.

**Spec:** `docs/superpowers/specs/2026-12-16-motion-graphics-pipeline-design.md`

## Global Constraints

- Render output stays **1920x1080, 30 fps, CRF 20** — the existing `FilmSpec` defaults. Graphics must match exactly or the concat demuxer fails.
- Master loudness stays **-14.0 LUFS** (`FilmSpec.loudness`).
- Palette is fixed: ink `#0B0A0A`, text `#FFFFFF`, muted `#9B8C87`, lacquer `#D81E28` (`cards.CardStyle`). **Lacquer is reserved for the payoff value only.**
- Typeface is **Inter**, SIL OFL 1.1. Vendor the OFL text beside the font files.
- Existing `[img:]`, `[card:]`, `[title:]` and `##` behaviour must not change. **Video one ships on that path, so backward compatibility is load-bearing.**
- House motion rules, enforced in code: one entrance per element; 80 ms stagger; count-up eases out over 1.2 s; nothing moves during a hold.
- Narration is per-beat, so a graphic beat **precedes** the beat that discusses it. No forced alignment, no author-supplied time offsets.
- Remotion's free licence covers organisations up to three employees. Do not introduce a paid dependency.

## Review Focus

Five things the spec implies, that a reasonable person would expect to work, and that no task's happy path exercises. Each has a test pinned to its owning task.

1. **A `gfx` directive with an unknown component name** — e.g. `[gfx: piechart | ...]`. Should fail in `check` with the beat number and the valid names, never at render time. (Task 2)
2. **A `ledger` whose rows do not sum to its stated total.** The one graphic that carries the film's central claim must refuse to display arithmetic that is wrong, or it will eventually publish a false figure. (Task 4)
3. **A graphic rendered at a size that does not match `FilmSpec`.** Concat with `-c copy` fails cryptically on a resolution mismatch; it must fail loudly at render with the expected and actual dimensions. (Task 7)
4. **A `doc` highlight rectangle outside the 0..1 range, or with zero width or height.** Silently renders an invisible or full-frame highlight. (Task 6)
5. **A music bed shorter than the film.** Must loop seamlessly rather than leaving the last minutes silent. (Task 8)

---

### Task 1: Benchmark the renderer and decide the backend

Settles the one unmeasured number in the spec before any component is built.

**Files:**
- Create: `studio/bench_graphics.py`
- Create: `docs/graphics-benchmark.md`

**Interfaces:**
- Produces: a documented decision, `BACKEND = "remotion" | "pillow"`, consumed by Task 3.

- [ ] **Step 1: Write a reference graphic in both backends** — the same five-second `stat` card (a figure counting 0 → 127, a label, Varnish palette) at 1920x1080, 30 fps: once as a Remotion composition, once as a Pillow frame loop piped to ffmpeg.

- [ ] **Step 2: Measure both**

Run: `python studio/bench_graphics.py --seconds 5 --repeat 3`
Record wall-clock seconds per second of output for each, on 4 cores, plus peak RSS.

- [ ] **Step 3: Apply the go/no-go from the spec**

| Measured | Decision |
|---|---|
| Remotion under ~2x realtime | `BACKEND = "remotion"` |
| Remotion at or over ~2x realtime | `BACKEND = "pillow"` |

- [ ] **Step 4: Write `docs/graphics-benchmark.md`** with both numbers, the machine, the date, and the decision. State it as measured, per `CLAUDE.md`.

- [ ] **Step 5: Commit**

```bash
git add studio/bench_graphics.py docs/graphics-benchmark.md
git commit -m "benchmark graphics renderers and pick a backend"
```

---

### Task 2: The `gfx` directive

**Files:**
- Modify: `studio/studio/film/script.py`
- Test: `studio/tests/test_film.py`

**Interfaces:**
- Produces: `Beat.kind == "gfx"`; `Beat.component -> str` (the word before the first `|`); `Beat.lines` unchanged (the remaining `|`-separated parts); `GFX_COMPONENTS: frozenset[str]`.

- [ ] **Step 1: Write the failing tests**

```python
def test_gfx_directive_parses_component_and_args():
    s = parse("[gfx: stat | value=127 | label=PER CARAT]\nNarration.")
    assert s.beats[0].kind == "gfx"
    assert s.beats[0].component == "stat"
    assert s.beats[0].lines == ["value=127", "label=PER CARAT"]

def test_unknown_gfx_component_is_a_check_problem():
    s = parse("[gfx: piechart | value=1]\nWords.")
    problems = check(s, Path("."))
    assert any("piechart" in p and "beat 0" in p for p in problems)

def test_existing_directives_are_unchanged():
    s = parse("[card: A | B]\nWords.\n[title: T | sub]\nMore.")
    assert [b.kind for b in s.beats] == ["card", "title"]
```

- [ ] **Step 2: Run them and watch them fail**

Run: `python -m pytest studio/tests/test_film.py -k gfx -v`
Expected: FAIL — `gfx` is not in `DIRECTIVE`.

- [ ] **Step 3: Add `gfx` to `DIRECTIVE` and add the `component` property**

Extend the regex alternation to `(img|card|title|gfx)`. `component` returns the text before the first `|`, lowercased and stripped. Extend `check()` so an unknown component is reported as `beat {i}: unknown graphic '{name}'; expected one of {sorted(GFX_COMPONENTS)}`. `GFX_COMPONENTS` is `{"stat", "ledger", "bars", "quote", "doc"}`.

- [ ] **Step 4: Run the whole suite**

Run: `python -m pytest clipkit/tests studio/tests ytscout/tests -q`
Expected: PASS, 56 tests.

- [ ] **Step 5: Commit**

```bash
git add studio/studio/film/script.py studio/tests/test_film.py
git commit -m "parse the gfx directive and validate component names"
```

---

### Task 3: The renderer interface and `stat`

**Files:**
- Create: `studio/studio/film/graphics.py`
- Test: `studio/tests/test_graphics.py`

**Interfaces:**
- Consumes: `Beat.component`, `Beat.lines` (Task 2); `BACKEND` (Task 1); `cards.CardStyle`.
- Produces:
  - `parse_args(lines: list[str]) -> dict[str, str]` — splits `key=value` parts.
  - `GraphicSpec` dataclass: `component: str`, `args: dict[str, str]`, `seconds: float`, `width: int`, `height: int`, `fps: int`.
  - `GraphicSpec.validate() -> None` — raises `GraphicError` on bad args; every component adds its own rules to it, and `render_graphic` calls it first.
  - `render_graphic(spec: GraphicSpec, out: Path, style: CardStyle | None = None) -> Path` — writes a silent MP4 of exactly `spec.seconds`.
  - `GraphicError(ValueError)`.

- [ ] **Step 1: Write the failing tests**

```python
def test_parse_args_splits_key_values():
    assert parse_args(["value=127", "label=PER CARAT"]) == {"value": "127", "label": "PER CARAT"}

def test_stat_renders_an_mp4_of_the_right_length_and_size(tmp_path):
    spec = GraphicSpec("stat", {"value": "127", "unit": "$", "label": "PER CARAT"}, seconds=4.0)
    out = render_graphic(spec, tmp_path / "s.mp4")
    assert out.exists()
    assert abs(probe_seconds(out) - 4.0) < 0.07      # within two frames
    assert probe_size(out) == (1920, 1080)

def test_stat_requires_a_numeric_value():
    with pytest.raises(GraphicError, match="value"):
        GraphicSpec("stat", {"label": "NO NUMBER"}, seconds=4.0).validate()
```

- [ ] **Step 2: Run them and watch them fail**

Run: `python -m pytest studio/tests/test_graphics.py -v`
Expected: FAIL — module not found.

- [ ] **Step 3: Implement `graphics.py` and the `stat` component**

`render_graphic` dispatches on `spec.component` and delegates frame production to the backend chosen in Task 1. `stat` draws one hero figure that counts from 0 to `value` easing out over 1.2 s, then holds; `unit` sits beside it at roughly half the figure's size in muted (lacquer is the payoff and nothing else); `label` sits beneath in muted caps. Nothing moves after the count lands.

- [ ] **Step 4: Run the tests**

Run: `python -m pytest studio/tests/test_graphics.py -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add studio/studio/film/graphics.py studio/tests/test_graphics.py
git commit -m "add the graphics renderer interface and the stat component"
```

---

### Task 4: `ledger` — the component the film turns on

Rows stack, a rule is drawn, the total lands in lacquer.

**Files:**
- Modify: `studio/studio/film/graphics.py`
- Test: `studio/tests/test_graphics.py`

**Interfaces:**
- Produces: component `"ledger"`, args `rows` (semicolon-separated `LABEL=NUMBER`), `total`, `unit`, `label`.

- [ ] **Step 1: Write the failing tests**

```python
def test_ledger_renders(tmp_path):
    spec = GraphicSpec("ledger", {
        "rows": "REVENUE=127;UNIT COST=-86;ROYALTIES=-3;OTHER=-48",
        "total": "-10", "unit": "$", "label": "PER CARAT, 2025"}, seconds=8.0)
    out = render_graphic(spec, tmp_path / "l.mp4")
    assert abs(probe_seconds(out) - 8.0) < 0.07

def test_ledger_refuses_rows_that_do_not_sum_to_the_total():
    spec = GraphicSpec("ledger", {"rows": "A=10;B=5", "total": "20"}, seconds=6.0)
    with pytest.raises(GraphicError, match="15"):
        spec.validate()
```

- [ ] **Step 2: Run them and watch them fail**

Run: `python -m pytest studio/tests/test_graphics.py -k ledger -v`
Expected: FAIL.

- [ ] **Step 3: Implement `ledger`**

Rows enter staggered 80 ms apart, one entrance each. A rule draws left to right. The total lands last, in lacquer, and is the only lacquer element. `validate()` sums the rows and raises `GraphicError` naming the computed sum when it differs from `total` by more than 0.01 — this is the guard that stops the film's central claim being published wrong.

- [ ] **Step 4: Run the tests**

Run: `python -m pytest studio/tests/test_graphics.py -v`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add studio/studio/film/graphics.py studio/tests/test_graphics.py
git commit -m "add the ledger component with a sum guard"
```

---

### Task 5: `bars` and `quote`

**Files:**
- Modify: `studio/studio/film/graphics.py`
- Test: `studio/tests/test_graphics.py`

**Interfaces:**
- Produces: `"bars"` (args `series` as `LABEL=NUMBER;...`, `unit`, `label`); `"quote"` (args `text`, `source`).

- [ ] **Step 1: Write the failing tests**

```python
def test_bars_renders_two_series(tmp_path):
    spec = GraphicSpec("bars", {"series": "2024=24.7;2025=21.7", "unit": "Mct",
                                "label": "PRODUCTION"}, seconds=6.0)
    assert render_graphic(spec, tmp_path / "b.mp4").exists()

def test_bars_rejects_more_than_five_series():
    with pytest.raises(GraphicError, match="five"):
        GraphicSpec("bars", {"series": "a=1;b=2;c=3;d=4;e=5;f=6"}, seconds=6.0).validate()

def test_quote_renders_with_a_source_line(tmp_path):
    spec = GraphicSpec("quote", {"text": "DE BEERS BUILDS CONSUMER DEMAND",
                                 "source": "De Beers, Our History"}, seconds=6.0)
    assert render_graphic(spec, tmp_path / "q.mp4").exists()
```

- [ ] **Step 2: Run them and watch them fail**

Run: `python -m pytest studio/tests/test_graphics.py -k "bars or quote" -v`
Expected: FAIL.

- [ ] **Step 3: Implement both**

`bars` grows each bar from zero, staggered 80 ms, scaled to the largest value; the largest bar is lacquer, the rest muted. `quote` draws the mark, sets the text at the largest size that fits two thirds of the frame width, and brings the source line in last in muted caps.

- [ ] **Step 4: Run the tests** — Run: `python -m pytest studio/tests/test_graphics.py -v` — Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add studio/studio/film/graphics.py studio/tests/test_graphics.py
git commit -m "add the bars and quote components"
```

---

### Task 6: `doc` and the `pick-rect` helper

**Files:**
- Modify: `studio/studio/film/graphics.py`
- Modify: `studio/film.py`
- Test: `studio/tests/test_graphics.py`

**Interfaces:**
- Produces: component `"doc"` (args `src`, `highlight` as `x,y,w,h` normalised, `label`); CLI `python studio/film.py pick-rect <image>` printing a ready `[gfx: doc | ...]` line.

- [ ] **Step 1: Write the failing tests**

```python
def test_doc_renders_with_a_highlight(tmp_path, a_document_image):
    spec = GraphicSpec("doc", {"src": str(a_document_image),
                               "highlight": "0.41,0.62,0.30,0.05"}, seconds=6.0)
    assert render_graphic(spec, tmp_path / "d.mp4").exists()

@pytest.mark.parametrize("rect", ["1.2,0.1,0.2,0.1", "0.1,0.1,0,0.1", "0.1,0.1,0.2,-0.3"])
def test_doc_rejects_a_bad_highlight_rect(rect):
    with pytest.raises(GraphicError, match="highlight"):
        GraphicSpec("doc", {"src": "x.jpg", "highlight": rect}, seconds=6.0).validate()
```

- [ ] **Step 2: Run them and watch them fail**

Run: `python -m pytest studio/tests/test_graphics.py -k doc -v`
Expected: FAIL.

- [ ] **Step 3: Implement `doc` and `pick-rect`**

`doc` holds the page with a slow push-in, dims everything outside the rect to about 35% once, then sweeps a lacquer underline across the rect left to right. `validate()` requires four numbers, each 0..1, with width and height both above 0.005. `pick-rect` opens the image, takes a click-drag, and prints the directive with the rect already normalised — without it, measuring rects by hand is the per-video design work anti-goal one forbids.

- [ ] **Step 4: Run the tests** — Run: `python -m pytest studio/tests/test_graphics.py -v` — Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add studio/studio/film/graphics.py studio/film.py studio/tests/test_graphics.py
git commit -m "add the doc component and the pick-rect helper"
```

---

### Task 7: Wire `gfx` into the build, with caching

**Files:**
- Modify: `studio/studio/film/build.py`
- Test: `studio/tests/test_film.py`

**Interfaces:**
- Consumes: `render_graphic`, `GraphicSpec` (Tasks 3-6).
- Produces: `graphic_seconds(beat, track, spec) -> float`; `render_beat` handling `kind == "gfx"`; cache at `work/gfx_<sha1-of-directive>.mp4`.

- [ ] **Step 1: Write the failing tests**

```python
def test_gfx_beat_renders_a_part(tmp_path):
    # a one-beat gfx script builds a part of the expected length
def test_gfx_part_is_reused_when_the_directive_is_unchanged(tmp_path):
    # second build does not rewrite the cached file (mtime unchanged)
def test_gfx_part_with_wrong_dimensions_fails_loudly(monkeypatch, tmp_path):
    with pytest.raises(BuildError, match="1920x1080"):
        ...
```

- [ ] **Step 2: Run them and watch them fail** — Run: `python -m pytest studio/tests/test_film.py -k gfx -v` — Expected: FAIL.

- [ ] **Step 3: Implement**

In `render_beat`, a `gfx` beat builds a `GraphicSpec` from `beat.component` and `beat.lines`, with `seconds = beat_duration(track, spec)` so a graphic under narration runs exactly as long as its narration, and `spec.card_hold` when silent. Cache on a SHA-1 of the raw directive plus width, height and fps. After render, probe the part and raise `BuildError` naming expected and actual dimensions on a mismatch — a silent mismatch breaks `concat -c copy` cryptically much later.

- [ ] **Step 4: Run the whole suite** — Run: `python -m pytest clipkit/tests studio/tests ytscout/tests -q` — Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add studio/studio/film/build.py studio/tests/test_film.py
git commit -m "render and cache gfx beats in the build"
```

---

### Task 8: The music bed, ducked, with loudness re-measured

**Files:**
- Create: `studio/studio/film/music.py`
- Modify: `studio/studio/film/build.py`
- Create: `docs/music-library.md`
- Test: `studio/tests/test_music.py`

**Interfaces:**
- Produces: `bed(narration: Path, track: Path, out: Path, spec: FilmSpec, duck_db: float = 12.0, fade_ms: int = 400) -> Path`; `FilmSpec.music: Path | None = None`.

- [ ] **Step 1: Write the failing tests**

```python
def test_bed_loops_a_short_track_to_fill_the_film(tmp_path):
    # a 10s bed under 30s of narration yields 30s of output, no silence after 10s
def test_bed_output_is_minus_14_lufs(tmp_path):
    assert abs(measure_lufs(out) - (-14.0)) < 1.0
def test_no_music_leaves_the_audio_untouched(tmp_path):
    # FilmSpec.music is None -> bed() is not called, byte-identical to before
```

- [ ] **Step 2: Run them and watch them fail** — Run: `python -m pytest studio/tests/test_music.py -v` — Expected: FAIL.

- [ ] **Step 3: Implement `bed()`**

ffmpeg `sidechaincompress` keyed on the narration, `duck_db` of gain reduction with `fade_ms` attack and release, the bed looped with `aloop` to at least the narration's length then trimmed. `loudnorm` runs **after** the mix, not before — the measured -14.4 LUFS was over bare narration and does not survive a sidechain unchanged.

- [ ] **Step 4: Add the graphic-entrance transients**

`transient(kind: str, out: Path) -> Path` synthesises a short tick or swell with ffmpeg's own sources rather than licensing a pack, and `bed()` mixes one at the start of each `gfx` part at about -24 dB under the bed. Test: a film with graphics is measurably louder at those offsets than one without, and the master still lands at -14 LUFS. Keep them quiet enough to feel rather than hear — a documentary that whooshes reads as cheap.

- [ ] **Step 5: Re-measure and record** — build video one's script with and without a bed, measure both, and write the numbers into `CLAUDE.md` under "Measured, not estimated", replacing the bare-narration figure.

- [ ] **Step 6: Write `docs/music-library.md`** — the CC0 beds chosen, each with source URL, licence and date, in the same form as `images/LICENCES.md`.

- [ ] **Step 7: Commit**

```bash
git add studio/studio/film/music.py studio/studio/film/build.py studio/tests/test_music.py docs/music-library.md CLAUDE.md
git commit -m "add a ducked music bed and re-measure master loudness"
```

---

### Task 9: Prove it end to end on video one

**Files:**
- Create: `scripts/01-de-beers/script.gfx.film.md`
- Modify: `docs/varnish-checklist.md`, `docs/gen_checklist.py`

**Interfaces:**
- Consumes: everything above.

- [ ] **Step 1: Write the graphics variant of video one's script** — the same narration, with `[card:]` replaced by `[gfx:]` at the five places that carry figures: the per-carat ledger, the $127 stat, the production/sales bars, the "builds consumer demand" quote, and slide 39 as a `doc`.

- [ ] **Step 2: Check it** — Run: `python studio/film.py check scripts/01-de-beers/script.gfx.film.md` — Expected: only missing-image problems, no graphic problems.

- [ ] **Step 3: Build it and time the build** — Run with `--voice`, record wall-clock and compare against the Task 1 projection. If it exceeds it by more than half, stop and report rather than absorbing it.

- [ ] **Step 4: Watch it** — confirm no graphic moves while a number is read, lacquer appears only on payoffs, and the ledger total lands last.

- [ ] **Step 5: Update the checklist** — add the graphics step to phase 7, regenerate the HTML. **`gen_checklist.py` must not be published over the live artifact**, which holds real progress; patch it instead.

- [ ] **Step 6: Commit**

```bash
git add scripts/01-de-beers/script.gfx.film.md docs/varnish-checklist.md docs/gen_checklist.py
git commit -m "prove the graphics pipeline end to end on video one"
```

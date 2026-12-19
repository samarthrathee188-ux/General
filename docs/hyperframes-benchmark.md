# HyperFrames renderer benchmark

Measured 2026-12-19. Same method as `graphics-benchmark.md`: the same `stat`
card, wall-clock seconds per second of 1080p30 output, three repeats, peak RSS
summed over the process tree sampled every 50 ms. Question: can HyperFrames be
the renderer for a 20-30 minute film at a cost payable every week, and can it
make visuals the Pillow renderer cannot?

**Machine:** the same class of Linux VM as the earlier benchmark: 4 cores, no
GPU, 15 GB RAM, Linux 6.18 (Firecracker). **Windows (the owner's machine) was
not measured.**

**Software:** hyperframes 0.10.50 (`npx`), Node 22.23.5, system Google Chrome
(`/usr/bin/google-chrome`), ffmpeg 6.1.1, GSAP 3.x and three.js from npm,
vendored locally. Software GL only (SwiftShader): nothing here used a GPU,
a paid key or a login. Default render settings (`quality looks`, workers auto).

**Workload 1 (comparable):** the `stat` card: 0 to 127 easing out over 1.2 s
then holding, `$` unit, `PER CARAT`, Varnish palette, Inter, 1920x1080 30 fps.
**Workload 2 (long-form rate):** the same card held for 60 s.
**Workload 3 (hero):** a 15 s three.js (WebGL) sequence: a diamond that
assembles from ~48 flying facets, a moving camera with parallax, lit and
shadowed 3D bars building on a reflective floor, a counter, a grading report
that flips into view, drifting sparkles. Figures in it are placeholders and
labelled `ILLUSTRATIVE` in frame; this is a renderer test, not a fact claim.

## Results, wall-clock seconds per second of output

| Workload | Run 1 | Run 2 | Run 3 | Peak RSS |
|---|---|---|---|---|
| Pillow + ffmpeg, stat 5 s (earlier benchmark) | 0.33 | 0.31 | 0.38 | ~620 MB |
| Remotion, stat 5 s (earlier benchmark) | 3.47 | 3.45 | 3.44 | ~2,780 MB |
| **HyperFrames, stat 5 s** | 1.61 | 1.68 | 1.78 | ~2,890 MB |
| **HyperFrames, stat 60 s** | 0.42 | | | ~1,870 MB |
| **HyperFrames, WebGL hero 15 s** | 6.64 (one run) | | | ~1,960 MB |

Fixed start-up is about 6 s (setup 1.6-3.8 s plus browser launch). From the
5 s and 60 s runs the marginal rate for a flat DOM/CSS card is
(25.3 - 8.4) / 55 = **~0.31 s/s**, level with Pillow's 0.30 s/s. The WebGL
hero costs **6.6 s/s** with no marginal split (one run, fixed cost ~6 s is
under 6% of it).

## Extrapolation to 25 minutes (1,500 s of output)

- All flat DOM/CSS cards, 0.31 s/s: ~8 minutes.
- All 3D WebGL like the hero, 6.6 s/s: **~2.8 hours**.
- Plausible mix, 15% hero (3.75 min of film), 85% flat: 0.15*6.6+0.85*0.31 =
  1.25 s/s, ~31 minutes.
- Peak memory stays near 2-3 GB; nothing here scales with length.
Not measured: a 25-minute render end to end, per-scene parallelism, video or
image heavy scenes (extraction cost), a Docker render.

## Output format

`ffprobe` on every MP4: **h264, yuv420p, 1920x1080, 30/1 fps, tv range,
timebase 1/15360, exact frame counts (150, 1800, 450).** That is the same
pix_fmt and timebase as Pillow+ffmpeg output; unlike Remotion it is not
`yuvj420p`. It should stream-copy into `concat -c copy` with the existing
parts. **I did not run the concat**, so that last step is unverified.

## Cloud render

`hyperframes cloud render` exists (`standard|high|draft`, `1080p|4k`, 4k billed
at 1.5x, default poll cap 60 minutes) and `--dry-run` works unauthenticated.
The README says a new HyperFrames Studio web account gets up to 20,000 credits
once, and Pro is $25/month with 25,000 credits/month. **I found no credits-per-
minute figure for cloud render**, the docs site is blocked from this machine,
and the CLI needs sign-in to quote one. So a 25-minute film's credit cost, and
whether a free account covers one a week, is **unknown**. A one-off 20,000
credits is not a weekly allowance by its own wording. Do not plan around cloud.

## Visual verdict

Demo: `/tmp/claude-0/s/475399372586/scratchpad/hf/out/hero15.mp4` (6 MB).
Frames were inspected via contact sheets. What it does that Pillow cannot: real
3D depth, a moving perspective camera, lighting with shadows and reflection,
a physical flip of a document, assembly motion with 48 independent bodies.

Honest judgement: **it does not clear the bar of fern, James Jani or
ColdFusion.** It is clearly better than typographic cards, and the camera and
assembly read as "film". But the diamond is flat-shaded, low-poly and matte
(no refraction or caustics, so it does not look like a diamond), the bars are
plain boxes, the document is a texture on a plane, the composition has dead
dark space and one-colour lighting, and the pacing is mine, one pass, no
polish. Those channels win on art direction, stock/archive footage, photo
composites and editing rhythm, not on 3D primitives. HyperFrames supplies the
engine; it does not supply the art.

## Decision

Rule applied: under ~2x realtime is acceptable; the earlier benchmark rejected
2.7-3.5x. Flat HyperFrames cards pass (0.31 s/s marginal). WebGL fails
(6.6 s/s, ~2.8 h for a full film).

**Adopt for hero sequences only.** Keep the Pillow renderer for the bulk
of cards. Use HyperFrames for roughly 2-4 minutes of 3D/camera scenes per film
(~15-30 min render each film at 15% share), where its motion is the thing the
owner's complaint is about. Do not adopt it as the single renderer for a
25-minute film at current WebGL cost on this machine; a GPU would change this
and was not tested.

## Caveats

- One machine, one day, software GL. The hero rate was one run; the stat repeats
  differ by ~10%.
- The compatibility with the existing concat was checked by ffprobe, not run.
- Chrome fell back to slower screenshot capture ("BeginFrame did not run");
  `chrome-headless-shell` might be faster and was not tried.
- GSAP and three.js come from the jsdelivr CDN in HyperFrames' templates and
  blocks; that host is blocked here, so both were vendored locally. Catalog
  blocks install (`hyperframes add`) but would need the same patching.
- `hyperframes check` flagged `requestAnimationFrame` in the hero
  composition, from the vendored three.js bundle; rendering was deterministic
  in practice for the frames inspected, but I did not run the diff test.
- Skills were not installed (`--skip-skills`) to keep out of the repo and home
  dirs; the docs were read via the CLI instead.
- The hero's numbers are placeholders; nothing here is sourced data.

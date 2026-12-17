# Graphics renderer benchmark

Measured 2026-12-16. Settles the one unmeasured number in the motion-graphics
spec. Reproduce: `cd studio/bench_remotion && npm install`, then
`python studio/bench_graphics.py --seconds 5 --repeat 3`.

**Note (Task 3):** the Remotion harness (`studio/bench_remotion/`) was removed once the
decision was made, so the `npm install` reproduce command above no longer works as
written. `studio/bench_graphics.py` retains the Pillow path.

**Machine:** a Linux VM, 4 cores (`nproc`), no GPU, Linux 6.18 (Firecracker).
**Windows (the owner's machine) was not measured**, and the script is Linux-only
(`/proc`, Linux font and Chromium paths).

**Software:** Node 22.23.5, Remotion 4.0.550 with `--concurrency 4` and system Chromium 1243, Pillow +
ffmpeg libx264 CRF 20.

**Workload (identical for both):** a `stat` card, 1920x1080, 30 fps. Figure counts
0 to 127 easing out over 1.2 s then holds; `$` unit; `PER CARAT` label; Varnish
palette, Inter. Both are asked for h264, CRF 20, yuv420p (Remotion via
`--crf 20 --pixel-format yuv420p --codec h264`). Every output was checked with
ffprobe (codec, pix_fmt, size, fps, frame count) and a frame was inspected by eye.

**Format finding:** even with `--pixel-format yuv420p`, Remotion's MP4 came out as
`yuvj420p` (full-range) with timebase 1/90000; Pillow+ffmpeg gives `yuv420p`,
timebase 1/15360. Remotion also renders JPEG intermediate frames by default.
The `yuvj420p` vs `yuv420p` mismatch is expected to make Remotion's output
incompatible with `concat -c copy` against the existing parts without a
re-encode; this was not tested (no concat was run). The timebase difference is
a secondary, unverified difference, not known to break anything on its own. The
benchmark's format check flags the pix_fmt mismatch as BAD FORMAT.

## Results (5 s clip, 3 repeats), wall-clock seconds per second of output

| Backend | Run 1 | Run 2 | Run 3 | Peak RSS (process tree) |
|---|---|---|---|---|
| Pillow + ffmpeg | 0.33 | 0.31 | 0.38 | ~620 MB |
| Remotion (CRF 20 flags) | 3.47 | 3.45 | 3.44 | ~2,780 MB |

Remotion's figure includes fixed start-up (bundling, browser launch). One
20 s run to separate it: Pillow 0.30 s/s; Remotion 2.86 s/s whole-run, about
2.66 s/s marginal ((57.29 - 17.42) / 15 s). Fixed cost is about 4 s.
Even the marginal rate is over 2x.

## Decision

Rule: Remotion under ~2x realtime means Remotion; at or over means Pillow.
Remotion measured 2.7 to 3.5x. **`BACKEND = "pillow"`.** The Node and Chromium
toolchain is dropped from the plan.

## Caveats

- Pillow draws a bare card with no blur, shadows, gradients or images; Remotion
  gets CSS compositing for free. Real components cost more per frame in Pillow
  than this card. A 0.3 s/s margin against Remotion's 2.7 s/s is large, but
  expect the Pillow figure to rise.
- Layout differs slightly (the Pillow figure is larger), so Pillow draws more
  pixels, not fewer. This does not favour Pillow.
- Inter is installed system-wide on this machine; both backends used it.
- One machine, one card, one day. Peak RSS is summed over the process tree,
  sampled every 50 ms.

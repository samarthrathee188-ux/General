# Graphics renderer benchmark

Measured 2026-12-16. Settles the one unmeasured number in the motion-graphics
spec. Reproduce: `cd studio/bench_remotion && npm install`, then
`python studio/bench_graphics.py --seconds 5 --repeat 3`.

**Machine:** 4 cores (`nproc`), no GPU, Linux 6.18 (Firecracker VM), Node 22.23.5,
Remotion 4.0.550 with `--concurrency 4` and system Chromium 1243, Pillow +
ffmpeg libx264 CRF 20.

**Workload (identical for both):** a `stat` card, 1920x1080, 30 fps. Figure counts
0 to 127 easing out over 1.2 s then holds; `$` unit; `PER CARAT` label; Varnish
palette, Inter. Every output was checked with ffprobe: 1920x1080, 30/1,
exactly the expected frame count, and a frame was inspected by eye.

## Results (5 s clip, 3 repeats), wall-clock seconds per second of output

| Backend | Run 1 | Run 2 | Run 3 | Peak RSS (process tree) |
|---|---|---|---|---|
| Pillow + ffmpeg | 0.36 | 0.35 | 0.38 | ~620 MB |
| Remotion | 3.48 | 3.51 | 3.48 | ~2,770 MB |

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

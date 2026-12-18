#!/usr/bin/env python3
"""Benchmark two renderers on the same reference `stat` card.

Workload: 1920x1080, 30 fps, count 0 -> 127 easing out over 1.2 s, then hold;
`$` unit, `PER CARAT` label; Varnish palette. Encoded libx264 CRF 20, yuv420p.

  python studio/bench_graphics.py --seconds 5 --repeat 3

Reports wall-clock seconds per second of output, and peak RSS summed over the
whole process tree (sampled every 50 ms), for each backend.
Remotion setup: cd studio/bench_remotion && npm install
"""
from __future__ import annotations

import argparse, json, os, shutil, subprocess, sys, tempfile, threading, time
from pathlib import Path

W, H, FPS = 1920, 1080, 30
INK, TEXT, MUTED, LACQUER = "#0B0A0A", "#FFFFFF", "#9B8C87", "#D81E28"
HERE = Path(__file__).resolve().parent
REMOTION_DIR = HERE / "bench_remotion"
CHROME_CANDIDATES = [
    os.environ.get("CHROME_BIN", ""),
    "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome",
]
FONT_BIG = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FONT_MID = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_LABEL = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"


def ease_out_cubic(t: float) -> float:
    return 1 - (1 - t) ** 3


def figure_at(frame: int) -> int:
    return round(127 * ease_out_cubic(min(frame / 36, 1.0)))  # 1.2 s * 30 fps


# ---------------------------------------------------------------- pillow ---
def render_pillow(out: str, seconds: float) -> None:
    from PIL import Image, ImageDraw, ImageFont
    big = ImageFont.truetype(FONT_BIG, 420)
    mid = ImageFont.truetype(FONT_MID, 190)
    lab = ImageFont.truetype(FONT_LABEL, 64)
    frames = int(round(seconds * FPS))
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
         "-crf", "20", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(frames):
        img = Image.new("RGB", (W, H), INK)
        d = ImageDraw.Draw(img)
        n = str(figure_at(f))
        nw = d.textlength(n, font=big)
        uw = d.textlength("$", font=mid)
        x0 = (W - (nw + 24 + uw)) / 2
        d.text((x0, 300), n, font=big, fill=LACQUER)
        d.text((x0 + nw + 24, 330), "$", font=mid, fill=TEXT)
        label = "  ".join("PER CARAT")  # crude tracking
        d.text(((W - d.textlength(label, font=lab)) / 2, 740), label, font=lab, fill=MUTED)
        ff.stdin.write(img.tobytes())
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")


# -------------------------------------------------------------- remotion ---
def remotion_cmd(out: str, seconds: float) -> list[str]:
    chrome = next((c for c in CHROME_CANDIDATES if c and Path(c).exists()), None)
    cmd = ["npx", "remotion", "render", "src/index.jsx", "Stat", out,
           "--concurrency", str(os.cpu_count() or 4),
           "--crf", "20", "--pixel-format", "yuv420p", "--codec", "h264", "--frames", f"0-{int(round(seconds * FPS)) - 1}"]
    if chrome:
        cmd += ["--browser-executable", chrome]
    return cmd


# ------------------------------------------------------------- measuring ---
def tree_rss_kb(root: int) -> int:
    kids: dict[int, list[int]] = {}
    rss: dict[int, int] = {}
    for p in Path("/proc").iterdir():
        if not p.name.isdigit():
            continue
        try:
            st = (p / "stat").read_text()
            ppid = int(st.rsplit(")", 1)[1].split()[1])
            kids.setdefault(ppid, []).append(int(p.name))
            for line in (p / "status").read_text().splitlines():
                if line.startswith("VmRSS:"):
                    rss[int(p.name)] = int(line.split()[1])
        except (OSError, IndexError, ValueError):
            pass
    total, stack = 0, [root]
    while stack:
        pid = stack.pop()
        total += rss.get(pid, 0)
        stack.extend(kids.get(pid, []))
    return total


def measure(cmd: list[str], cwd: Path | None = None) -> tuple[float, float]:
    peak = 0
    stop = False
    t0 = time.perf_counter()
    proc = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)

    def sample():
        nonlocal peak
        while not stop:
            peak = max(peak, tree_rss_kb(proc.pid))
            time.sleep(0.05)
    th = threading.Thread(target=sample, daemon=True)
    th.start()
    err = proc.stderr.read()
    rc = proc.wait()
    wall = time.perf_counter() - t0
    stop = True
    th.join()
    if rc != 0:
        raise SystemExit(f"render failed (rc={rc}):\n{err[-2000:]}")
    return wall, peak / 1024


def probe(path: str) -> dict:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
         "-show_entries", "stream=codec_name,profile,pix_fmt,width,height,r_frame_rate,time_base,nb_read_frames,duration",
         "-of", "json", path], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)["streams"][0]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seconds", type=float, default=5)
    ap.add_argument("--repeat", type=int, default=3)
    ap.add_argument("--keep", help="directory to keep the last output of each backend")
    ap.add_argument("--_render", choices=["pillow"], help=argparse.SUPPRESS)
    ap.add_argument("--_out", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a._render:
        return render_pillow(a._out, a.seconds)

    tmp = Path(tempfile.mkdtemp(prefix="gfxbench-"))
    results: dict[str, list] = {"pillow": [], "remotion": []}
    have_remotion = (REMOTION_DIR / "node_modules").exists()
    if not have_remotion:
        print("remotion: SKIPPED, run `npm install` in studio/bench_remotion", file=sys.stderr)
    for i in range(a.repeat):
        for name in ("pillow", "remotion"):
            if name == "remotion" and not have_remotion:
                continue
            out = str(tmp / f"{name}-{i}.mp4")
            if name == "pillow":
                wall, rss = measure([sys.executable, __file__, "--seconds", str(a.seconds),
                                     "--_render", "pillow", "--_out", out])
            else:
                wall, rss = measure(remotion_cmd(out, a.seconds), cwd=REMOTION_DIR)
            info = probe(out)
            # what concat -c copy needs to match: codec, pix_fmt, size, fps, timebase
            ok = (info["width"], info["height"]) == (W, H) and info["r_frame_rate"] == f"{FPS}/1" \
                and info["codec_name"] == "h264" and info["pix_fmt"] == "yuv420p" \
                and int(info["nb_read_frames"]) == int(round(a.seconds * FPS))
            results[name].append({"wall_s": wall, "s_per_s": wall / a.seconds, "peak_rss_mb": rss,
                                  "probe": info, "format_ok": ok})
            print(f"{name:9s} run {i + 1}: {wall:6.2f}s wall = {wall / a.seconds:5.2f}x realtime, "
                  f"peak RSS {rss:6.0f} MB, {info['width']}x{info['height']} {info['r_frame_rate']} "
                  f"{info['nb_read_frames']} frames "
                  f"{info['codec_name']}/{info['profile']}/{info['pix_fmt']} tb {info['time_base']} "
                  f"{'OK' if ok else 'BAD FORMAT'}")
    for name, rs in results.items():
        if rs:
            v = sorted(r["s_per_s"] for r in rs)
            print(f"{name}: s/s min {v[0]:.2f} median {v[len(v) // 2]:.2f} max {v[-1]:.2f}")
    if a.keep:
        Path(a.keep).mkdir(parents=True, exist_ok=True)
        for name in results:
            src = tmp / f"{name}-{a.repeat - 1}.mp4"
            if src.exists():
                shutil.copy(src, Path(a.keep) / f"{name}.mp4")
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Turn one still into a moving camera shot: 2.5D parallax from a depth map.

Measured on this container (4 cores, no GPU, 1920x1290 source):
  depth estimation   0.45-0.60 s per image, once
  frame generation   20 ms per 1080p frame = 0.6 s per second of video

For comparison, on the same machine: Blender Cycles at 1080p/48 samples is
21.9 s per frame, and WebGL through headless Chrome is about 0.22 s per frame.
This is roughly a thousand times faster than Blender and ten times faster than
WebGL, and unlike either it needs no 3D scene - only a picture.

  python studio/parallax.py shot IMG.jpg OUT.mp4 --seconds 6 --path arc
  python studio/parallax.py depth IMG.jpg DEPTH.png

The output is 1920x1080, 30 fps, h264, yuv420p - the format contract the film
assembler requires - so it drops straight into a script as [clip: OUT.mp4].
"""
from __future__ import annotations
import argparse, subprocess, sys, tempfile, time
from pathlib import Path

import numpy as np
from PIL import Image

W_OUT, H_OUT, FPS = 1920, 1080, 30
MODEL = "depth-anything/Depth-Anything-V2-Small-hf"
PATHS = ("dolly", "crane", "arc", "push")


class ParallaxError(Exception):
    """Something about the inputs or the environment stops the shot."""


def _cv2():
    try:
        import cv2
        return cv2
    except ImportError:
        raise ParallaxError(
            "opencv is not installed; pip install opencv-python-headless") from None


def estimate_depth(img: Image.Image) -> Image.Image:
    """Near is bright. Runs on CPU; the model is cached after the first call."""
    try:
        from transformers import pipeline
    except ImportError:
        raise ParallaxError(
            "transformers is not installed; pip install transformers torch") from None
    pipe = pipeline("depth-estimation", model=MODEL, device="cpu")
    return pipe(img.convert("RGB"))["depth"]


def _ease(u: float) -> float:
    """Smoothstep. The craft rules forbid a move that starts at full speed."""
    return u * u * (3.0 - 2.0 * u)


def _offsets(path: str, e: float, strength: float, w: int, h: int):
    k = (e - 0.5) * 2.0 * strength
    if path == "dolly":
        return k * w, 0.0
    if path == "crane":
        return 0.0, k * h * 0.6
    if path == "arc":
        return k * w * 0.7, k * h * 0.3
    if path == "push":
        return 0.0, 0.0
    raise ParallaxError(f"unknown path {path!r}; use one of {', '.join(PATHS)}")


def render(
    image: Path, out: Path, *, depth: Path | None = None, seconds: float = 5.0,
    path: str = "dolly", strength: float = 0.035, zoom: float = 0.06,
    crop: tuple[float, float, float, float] | None = None, fps: int = FPS,
) -> dict:
    cv2 = _cv2()
    if path not in PATHS:
        raise ParallaxError(f"unknown path {path!r}; use one of {', '.join(PATHS)}")
    if seconds <= 0:
        raise ParallaxError(f"seconds must be positive, got {seconds}")
    if not 0.0 <= strength <= 0.25:
        raise ParallaxError(
            f"strength {strength} is outside 0..0.25; beyond about 0.05 the "
            f"holes behind foreground edges become visible")
    if not image.is_file():
        raise ParallaxError(f"image not found - {image}")

    im = Image.open(image).convert("RGB")
    if crop:
        x, y, cw, ch = crop
        if not all(0.0 <= v <= 1.0 for v in crop) or cw <= 0 or ch <= 0:
            raise ParallaxError("crop is x,y,w,h as fractions 0..1, w and h above 0")
        if x + cw > 1.0 + 1e-6 or y + ch > 1.0 + 1e-6:
            raise ParallaxError(f"crop {crop} runs past the edge of the image")
        im = im.crop((int(x * im.width), int(y * im.height),
                      int((x + cw) * im.width), int((y + ch) * im.height)))
    # Work no smaller than the output, or the push magnifies a soft frame.
    if im.width < W_OUT:
        im = im.resize((W_OUT, round(W_OUT * im.height / im.width)), Image.LANCZOS)

    t0 = time.time()
    dmap = Image.open(depth).convert("L") if depth else estimate_depth(im)
    depth_s = time.time() - t0
    if dmap.size != im.size:
        dmap = dmap.resize(im.size, Image.BILINEAR)

    rgb = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)
    d = np.asarray(dmap, dtype=np.float32) / 255.0
    d = cv2.GaussianBlur(d, (0, 0), 3.0)          # hard depth edges tear
    span = float(d.max() - d.min())
    if span < 1e-3:
        raise ParallaxError(
            "the depth map is flat, so there is nothing to move against; this "
            "picture needs a straight push, not parallax (--path push)")
    d = (d - d.min()) / span

    h, w = d.shape
    gx, gy = np.meshgrid(np.arange(w, dtype=np.float32),
                         np.arange(h, dtype=np.float32))
    n = max(2, int(round(seconds * fps)))

    tmp = Path(tempfile.mkdtemp(prefix="parallax-"))
    raw = tmp / "frames.raw"
    t1 = time.time()
    with raw.open("wb") as fh:
        for i in range(n):
            e = _ease(i / (n - 1))
            ox, oy = _offsets(path, e, strength, w, h)
            s = 1.0 + zoom * e
            mx = (gx - w / 2.0) / s + w / 2.0 + ox * d
            my = (gy - h / 2.0) / s + h / 2.0 + oy * d
            f = cv2.remap(rgb, mx, my, cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_REPLICATE)
            th = int(w * H_OUT / W_OUT)
            if th <= h:
                top = (h - th) // 2
                f = f[top:top + th, :]
            else:
                tw = int(h * W_OUT / H_OUT)
                left = (w - tw) // 2
                f = f[:, left:left + tw]
            fh.write(cv2.resize(f, (W_OUT, H_OUT),
                                interpolation=cv2.INTER_LANCZOS4).tobytes())
    frames_s = time.time() - t1

    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y",
           "-f", "rawvideo", "-pix_fmt", "bgr24",
           "-s", f"{W_OUT}x{H_OUT}", "-r", str(fps), "-i", str(raw),
           "-an", "-c:v", "libx264", "-crf", "20", "-preset", "medium",
           "-pix_fmt", "yuv420p", str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    raw.unlink(missing_ok=True)
    tmp.rmdir()
    if r.returncode != 0:
        raise ParallaxError(f"ffmpeg failed encoding the shot:\n{r.stderr.strip()}")

    return {"frames": n, "seconds": n / fps, "depth_s": depth_s,
            "frames_s": frames_s, "rate": frames_s / (n / fps)}


def _crop(text: str | None):
    if not text:
        return None
    parts = text.split(",")
    if len(parts) != 4:
        raise ParallaxError(f"crop takes four numbers x,y,w,h - got {text!r}")
    try:
        return tuple(float(p) for p in parts)  # type: ignore[return-value]
    except ValueError:
        raise ParallaxError(f"crop takes four numbers x,y,w,h - got {text!r}") from None


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("shot", help="render a moving shot from one still")
    s.add_argument("image", type=Path)
    s.add_argument("out", type=Path)
    s.add_argument("--depth", type=Path, help="a depth map, if one is already made")
    s.add_argument("--seconds", type=float, default=5.0)
    s.add_argument("--path", default="dolly", choices=PATHS)
    s.add_argument("--strength", type=float, default=0.035)
    s.add_argument("--zoom", type=float, default=0.06)
    s.add_argument("--crop", help="x,y,w,h as fractions, to cut a mount or border away")

    d = sub.add_parser("depth", help="write the depth map, to reuse or to check")
    d.add_argument("image", type=Path)
    d.add_argument("out", type=Path)

    a = ap.parse_args(argv)
    try:
        if a.cmd == "depth":
            if not a.image.is_file():
                raise ParallaxError(f"image not found - {a.image}")
            t = time.time()
            estimate_depth(Image.open(a.image)).save(a.out)
            print(f"depth written to {a.out} in {time.time() - t:.2f}s")
            return 0
        r = render(a.image, a.out, depth=a.depth, seconds=a.seconds, path=a.path,
                   strength=a.strength, zoom=a.zoom, crop=_crop(a.crop))
        print(f"{a.out}  {r['seconds']:.1f}s, {r['frames']} frames")
        print(f"  depth {r['depth_s']:.2f}s, frames {r['frames_s']:.2f}s "
              f"= {r['rate']:.2f} s per second of video")
        return 0
    except ParallaxError as e:
        print(f"parallax: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

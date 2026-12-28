"""jumps.py <clip.mp4> [second of the film at which it starts]   Finds what `--probe` cannot see: a jump in the picture itself.

The probe follows objects; a coat, a hand or a face that is one carried skin (rig.js) moves inside its object, and so does a shadow. This looks at the
finished frames in small blocks: a block that changes far more between two frames than just before and just after is a jump, a pop-in, or a cut.
A cut changes the whole picture and is named as one. Every line is a place to look at in single frames."""
import subprocess, sys

W, H, B = 320, 180, 20


def frames(clip):
    import numpy as np
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(clip), "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, H, W).astype("float32")


def jumps(a, k=3.0, least=5.0, foot=146):
    """a: frames, rows, columns. Returns [(frame, blocks that jump, share of the picture, row, column of the worst, how much)]. Below `foot` stand the captions."""
    import numpy as np
    a = a[:, :foot // B * B]; d = np.abs(np.diff(a, axis=0)); n, h, w = d.shape
    m = d.reshape(n, h // B, B, w // B, B).mean((2, 4)); out = []
    for i in range(1, n - 1):
        near = np.maximum(m[i - 1], m[i + 1]); hit = (m[i] > least) & (m[i] > k * near + 1)
        if hit.any():
            r, c = np.unravel_index(np.argmax(np.where(hit, m[i], 0)), hit.shape)
            out.append((i + 1, int(hit.sum()), float(hit.mean()), int(r), int(c), float(m[i][r, c])))
    return out


if __name__ == "__main__":
    t0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    rows = jumps(frames(sys.argv[1]))
    for f, n, share, r, c, v in rows:
        where = f"{['left', 'middle', 'right'][min(2, c * 3 * B // W)]}, {['top', 'middle', 'low'][min(2, r * 3 * B // H)]}"
        print(f"{t0 + f / 24:8.2f}s  " + ("a cut" if share > .6 else f"{n} of {146 // B * (W // B)} blocks jump by {v:.0f} of 255, worst {where}"))
    print(len([q for q in rows if q[2] <= .6]), "jumps,", len([q for q in rows if q[2] > .6]), "cuts")

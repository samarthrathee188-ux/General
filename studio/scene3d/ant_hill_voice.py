"""Narration and newspaper insert for the ant hill scene.

python ant_hill_voice.py <kokoro.onnx> <voices.bin> <outDir>

Writes vo.wav, timing.json (when each line starts and ends; the picture and the
sound both read it) and clip.png. Voice: Kokoro-82M, am_fenrir, Apache-2.0.
Pace comes from the pauses between lines, never from stretching the words.
"""
import json, sys
from pathlib import Path

RATE = 24000
LEAD = 1.3
SPEED = 0.88
# (key, line, silence after it in seconds). Facts: sources.md C1.2, C1.7.
LINES = [
    ("king", "Clarence King is studying an ant hill.", .40),
    ("nov", "It is November, eighteen seventy-two, and he has a problem.", .35),
    ("gems", "The ground around him is scattered with diamonds and rubies.", .30),
    ("paid", "Investors in San Francisco have already paid for it.", .75),
    ("hole", "Then he sees a hole in the side of the mound.", .35),
    ("side", "It runs in sideways, through the crust.", .40),
    ("noant", "No ant made this.", .45),
    ("stick", "Somebody pushed a stick in here.", .80),
    ("follow", "He follows it to the end.", .70),
    ("ruby", "And there, in the dirt, is a ruby.", 2.6),
]
PAGE = Path(__file__).resolve().parents[2] / "scripts/02-diamond-hoax/images/05-sun-1872-12-17-lent-story.jpg"
CROP = (1140, 2120, 2300, 2520)


def main(model, voices, out):
    import numpy as np, soundfile as sf
    from kokoro_onnx import Kokoro
    from PIL import Image
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    k, t = Kokoro(model, voices), LEAD
    audio, timing = [np.zeros(int(LEAD * RATE), np.float32)], {}
    for key, line, gap in LINES:
        a, rate = k.create(line, voice="am_fenrir", speed=SPEED, lang="en-us")
        assert rate == RATE, rate
        e = np.where(np.abs(a) > .01)[0]
        a = a[max(0, e[0] - 480): e[-1] + 1440].astype(np.float32)
        timing[key] = [round(t, 3), round(t + len(a) / RATE, 3)]
        audio += [a, np.zeros(int(gap * RATE), np.float32)]
        t += len(a) / RATE + gap
    x = np.concatenate(audio)
    timing["dur"] = round(len(x) / RATE, 2)
    sf.write(str(out / "vo.wav"), x, RATE)
    (out / "timing.json").write_text(json.dumps(timing, indent=1))
    Image.open(PAGE).convert("RGB").crop(CROP).save(out / "clip.png")
    print(timing)


if __name__ == "__main__":
    main(*sys.argv[1:4])

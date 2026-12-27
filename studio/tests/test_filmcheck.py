import subprocess, sys
from pathlib import Path
import numpy as np, pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import filmcheck as F   # noqa: E402

LOUD = {"lufs": -14.0, "range": 7.0, "peak": -1.2}


def film(still=False, cut=True):
    r = np.random.default_rng(1); a = r.uniform(20, 90, (F.H, F.W)); b = r.uniform(120, 230, (F.H, F.W)); out = []
    for i in range(24): out.append(np.roll(a, i, 1))
    for i in range(24): out.append((b if cut else a) if still else np.roll(b, i, 1))
    return np.array(out, np.float32)


def quiet(n=120):
    db = np.full(n, -20.0); db[90:100] = -60; db[80:90] = -10; return db


def test_it_finds_the_cut_and_the_shot_that_stands_still():
    m = F.measure(film(still=True), quiet(), LOUD); assert m["still"] == [(6.0, 12.0)] and any("stands still" in s for s in F.judge(m))


def test_a_flat_mix_with_its_climax_at_the_start_is_reported():
    db = quiet(); db[2:5] = 0; s = " ".join(F.judge(F.measure(film(), db, {**LOUD, "range": 3.9}))); assert "nearly the same" in s and "loudest moment" in s


def test_pauses_that_are_never_quiet_are_reported():
    t = {"dur": 12, "beats": [{"lines": [{"text": "one two three", "a": .2, "b": 4}, {"text": "four five", "a": 6, "b": 8}]}]}
    m = F.measure(film(), np.full(120, -20.0), LOUD, t); assert len(m["rests"]) == 1 and any("never really stops" in s for s in F.judge(m))
    db = np.full(120, -20.0); db[40:60] = -55; assert not any("never really stops" in s for s in F.judge(F.measure(film(), db, LOUD, t)))


def test_on_a_real_file(tmp_path):
    f = tmp_path / "f.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=gray:s=320x180:d=4:r=24", "-f", "lavfi", "-i", "testsrc=s=320x180:d=4:r=24", "-f", "lavfi", "-i", "sine=f=300:d=8", "-filter_complex", "[0][1]concat=n=2[v]", "-map", "[v]", "-map", "2:a", "-pix_fmt", "yuv420p", str(f)], check=True)
    assert F.main([str(f), "--sheets", str(tmp_path / "p"), "--every", "1"]) == 1 and list((tmp_path / "p").glob("page-*.jpg"))
    m = F.measure(F.picture(f), *F.sound(f)); assert any(a == 0 for a, _ in m["still"]) and -60 < m["lufs"] < 0 and len(F.name(f)) == 12

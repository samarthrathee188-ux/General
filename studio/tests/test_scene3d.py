"""The ant hill scene: sourced words, safe voice, and a real silence before the ruby."""
import importlib.util, json, subprocess, sys
from pathlib import Path

import pytest

S = Path(__file__).resolve().parents[1] / "scene3d"
spec = importlib.util.spec_from_file_location("ant_hill_voice", S / "ant_hill_voice.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)


def test_narration_never_says_he_knelt():
    # No source says so. See docs/reverse-engineering.md.
    text = " ".join(l for _, l, _ in V.LINES).lower()
    assert "kneel" not in text and "knelt" not in text


def test_reconstruction_is_labelled_on_every_3d_shot():
    html = (S / "ant-hill.html").read_text()
    assert '"RECONSTRUCTION"' in html
    # four desert/mound shots call the label; the newspaper is real and does not
    assert html.count("recon(") == 4
    paper = html[html.index("else if(t<CUT.hole)"):html.index("else if(t<CUT.macro)")]
    assert "recon(" not in paper


def test_sound_goes_quiet_before_the_ruby_and_never_clips(tmp_path):
    np = pytest.importorskip("numpy"); sf = pytest.importorskip("soundfile")
    t, timing = V.LEAD, {}
    for key, line, gap in V.LINES:
        d = len(line) / 17; timing[key] = [t, t + d]; t += d + gap
    timing["dur"] = t
    voice = np.zeros(int(t * V.RATE), "float32")
    for key, _, _ in V.LINES:
        a, b = (int(x * V.RATE) for x in timing[key])
        voice[a:b] = .2 * np.sin(np.arange(b - a) * 2 * np.pi * 150 / V.RATE)
    sf.write(str(tmp_path / "vo.wav"), voice, V.RATE)
    (tmp_path / "t.json").write_text(json.dumps(timing))
    r = subprocess.run([sys.executable, str(S / "ant_hill_sound.py"), "t.json", "vo.wav", "o.wav"], cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    x, sr = sf.read(str(tmp_path / "o.wav"))
    rms = lambda a, b: float(np.sqrt((x[int(a * sr):int(b * sr)] ** 2).mean()))
    ruby = timing["ruby"][0]
    assert np.abs(x).max() <= .98
    assert rms(ruby - .2, ruby - .02) < rms(ruby - 1.4, ruby - .6) / 4
    assert rms(ruby + .95, ruby + 1.45) > rms(ruby - .2, ruby - .02) * 8

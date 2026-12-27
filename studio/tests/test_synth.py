

def test_with_hold_the_music_stays_down_in_the_pauses_and_a_hit_does_not(tmp_path, capsys):
    import json, sys
    from pathlib import Path
    import numpy as np, soundfile as sf
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scene3d" / "film"))
    import synth
    r = synth.SR // 2; t = np.arange(8 * r) / r; vo = .2 * np.sin(2 * np.pi * 300 * t) * ((t < 2) | ((t > 3) & (t < 5))); sf.write(tmp_path / "vo.wav", vo.astype(np.float32), r)
    (tmp_path / "t.json").write_text(json.dumps({"dur": 8, "beats": [{"lines": [{"text": "a", "a": 0, "b": 2}, {"text": "b", "a": 3, "b": 5}]}]})); lev = {}
    for hold in (0, 1.6):
        m = synth.Mix(tmp_path / "t.json", tmp_path / "vo.wav"); q = np.arange(m.N) / synth.SR; m.mus += (.1 * np.sin(2 * np.pi * 110 * q))[:, None].astype(np.float32)
        out = m.finish(tmp_path / "o.wav", hold=hold); at = lambda a, b: 20 * np.log10(np.sqrt((out[int(a * synth.SR):int(b * synth.SR)] ** 2).mean()))
        lev[hold] = (at(2.4, 2.7), at(7.2, 7.6))                 # the short pause; the end, long after he has stopped
        assert ("after line: 1" in capsys.readouterr().out) == (hold == 0)
    assert lev[0][0] - lev[1.6][0] > 6 and abs(lev[0][1] - lev[1.6][1]) < 1
    hit = []
    for hold in (0, 1.6):
        m = synth.Mix(tmp_path / "t.json", tmp_path / "vo.wav"); q = np.arange(m.N) / synth.SR; m.fx += (.1 * np.sin(2 * np.pi * 110 * q))[:, None].astype(np.float32)
        out = m.finish(tmp_path / "o.wav", hold=hold); hit.append(out[int(2.4 * synth.SR):int(2.7 * synth.SR)].std())
    assert abs(hit[0] / hit[1] - 1) < .02

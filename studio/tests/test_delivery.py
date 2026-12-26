"""The marks that direct the voice. The model itself is not in the repository, so its part is tested where it exists."""
import json, os, sys
from pathlib import Path
import pytest
FILM = Path(__file__).resolve().parents[1] / "scene3d" / "film"
sys.path.insert(0, str(FILM))
import delivery as D   # noqa: E402


def test_marks_split_the_line_and_never_reach_the_captions():
    t = "It was *not*, | a real mine |.8| at all."
    assert D.segments(t) == [("It was", False, 0.0), ("not,", True, .25), ("a real mine", False, .8), ("at all.", False, 0.0)]
    assert D.plain(t) == "It was not, a real mine at all."


def test_a_plain_line_is_left_alone():
    assert not D.marked("Nobody checked.", {"gap": ".4", "cam": "w"}) and not D.marked("Nobody checked.", {"tone": "plain"})
    assert D.marked("Nobody *checked*.", {}) and D.marked("Nobody checked.", {"end": "up"})


@pytest.mark.parametrize("bad", ["a *lost star", "| too early"])
def test_a_broken_mark_is_refused(bad):
    with pytest.raises(D.DeliveryError):
        D.segments(bad)


def test_film_script_keeps_the_words_clean():
    import voice
    b = voice.parse('== One\n@ room\n[cam=w gap=.4 tone=heavy] Nobody had *checked*. {B1}\n[cam=w] And so it began. {B2}\n')
    a, c = b[0]["lines"]
    assert (a["text"], a["said"], a["tone"], a["src_ids"]) == ("Nobody had checked.", "Nobody had *checked*.", "heavy", ["B1"])
    assert c["text"] == c["said"]


KOKORO = os.environ.get("KOKORO_DIR")
@pytest.mark.skipif(not KOKORO, reason="set KOKORO_DIR to the folder with kokoro-v1.0.onnx and voices-v1.0.bin")
def test_the_voice_obeys():
    import numpy as np, onnxruntime as ort
    from kokoro_onnx import Kokoro
    m = str(Path(KOKORO, "kokoro-v1.0.onnx")); k = Kokoro.from_session(ort.InferenceSession(m, providers=["CPUExecutionProvider"]), str(Path(KOKORO, "voices-v1.0.bin")))
    say = lambda t, **a: D.perform(k, m, t, a, "am_fenrir", .9, {})
    flat, _ = say("Nobody had checked the one thing."); heavy, _ = say("Nobody had checked the one thing.", tone="heavy")
    held, times = say("Nobody had checked |.6| the one thing.")
    assert len(heavy) > 1.15 * len(flat)
    assert abs(len(held) - len(flat) - .6 * D.RATE) < 100
    assert np.abs(held).max() <= 1 and all(b > a for (_, a), (_, b) in zip(times, times[1:]))

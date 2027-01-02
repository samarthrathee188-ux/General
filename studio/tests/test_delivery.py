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


class Tok:
    """espeak's habit, in small: it runs little words together and says a lone "a" as "ay"."""
    vocab = {c: i for i, c in enumerate(" abcdefghijklmnopqrstuvwxyz.,'")}
    def phonemize(self, t, lang):
        t = t.lower().strip()
        if t.endswith(" a") or t == "a":
            t = t[:-1] + "ay"
        return t.replace("in the", "inthe")


class K:
    tokenizer = Tok()


def test_a_mark_never_changes_how_the_small_words_are_said():
    c, hard, waits = D.sounds(K, "it is a *ruby* | in the dirt.", {})
    s = "".join(c)
    assert s == "it is a ruby inthe dirt." and "ay" not in s
    assert "".join(x for x, h in zip(c, hard) if h) == "ruby" and [s[k:] for k in waits] == [" inthe dirt."]


def test_short_lines_are_said_together_but_never_across_a_chapter():
    L = [("Short one.", {})] * 4 + [("A line that is quite a lot longer than the others, so that it fills the breath.", {})] * 6
    g = D.bundles(L, {0, 2})
    assert g[0] == [0, 1] and sorted(sum(g, [])) == list(range(10)) and all(sum(len(L[i][0]) for i in b) < 400 for b in g)


@pytest.mark.parametrize("n", range(1, 40))
def test_no_line_is_ever_lost_in_bundling(n):
    L = [("He looks at the mountain and it looks back at him.", {})] * n
    assert sum(D.bundles(L, {0, n // 2}), []) == list(range(n))


def test_the_listener_knows_numbers_and_finds_lost_words():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import voicecheck as W
    assert W.compare("In eighteen seventy-two, he had ten thousand dollars.", "In 1872 he had $10,000.")[1] == []
    assert W.compare("He never got there.", "He got there.")[1] == ["never (not heard)"]
    assert W.compare("The mountain's in the harbour.", "The mountains in the harbor")[1] == []


def test_a_name_can_be_given_its_exact_sounds():
    assert D.phonemes(K, "the ship of pliny.", {"pliny": "/plinny/"}) == "the ship of plinny."
    assert D.phonemes(K, "the plinyans sailed.", {"pliny": "/plinny/"}) == "the plinyans sailed."     # a name inside a longer name is another word
    assert D.phonemes(K, "the ship of piccard.", {"piccard": "peecar", "pliny": "/x/"}) == "the ship of peecar."


def test_a_script_becomes_something_the_voice_can_speak():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import tableread as R, voice
    t = "# Title\n== One\n> a table\n[hold 1.5]\n[gap=.5 tone=close] He *knew*. {A1 A2}\n[turn - | it falls]\nNobody spoke. {A3}\n[open x | why?]\n"
    b = voice.parse(R.to_film(t)); L = b[0]["lines"]
    assert [l["text"] for l in L] == ["", "He knew.", "Nobody spoke."] and L[0]["hold"] == 1.5 and L[1]["tone"] == "close" and L[1]["src_ids"] == ["A1", "A2"]

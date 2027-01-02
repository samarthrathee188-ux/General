import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import readcopy


def test_only_the_spoken_words_are_left():
    raw = "# T\n\n== One\n[gap=1.1] He feels *fine*. {S65}\n[hold 2]\n> A picture.\n[turn - | he dies]\nIn the half hour, | three *more*. {S75 S76}\n"
    assert readcopy.plain(raw) == "# T\n\n## One\n\nHe feels fine.\n\n*(silence)*\n\nIn the half hour, three more.\n"

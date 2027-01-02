import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import month as M


def test_opener_reads_the_first_words():
    assert M.opener("What If Earth Stopped?") == "what if"
    assert M.opener("“Why Planes Can't Fly Higher”") == "why"
    assert M.opener("However It Ends") == "other"
    assert M.opener("Whatever Happened") == "other"


def test_a_hit_is_measured_against_its_neighbours():
    v = [("Plain", 100)] * 12 + [("Why this", 500)] + [("Plain", 100)] * 12
    r = M.against_neighbours(v)
    assert ("why", 5.0) in r and all(x == 1 for k, x in r if k == "other")
    assert M.against_neighbours(v[:5]) == []

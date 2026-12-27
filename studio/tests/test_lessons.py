import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import lessons as L   # noqa: E402


def one(proof="measured", film="a"):
    rows = []; L.add(rows, ["sound"], "Keep the loudest moment for the last third of the film.", "it came at the start and the rest felt small", proof, film, "2026-01-01"); return rows


def test_one_film_is_a_test_and_two_that_agree_make_a_rule():
    rows = one(); assert L.state(rows[0]) == "TEST"
    L.again(rows, 1, "a", True, "same film again"); assert L.state(rows[0]) == "TEST"          # the same film cannot vote twice
    L.again(rows, 1, "b", True, "held there too"); assert L.state(rows[0]) == "RULE"
    L.again(rows, 1, "c", False, "did not hold"); assert L.state(rows[0]) == "TEST"


def test_a_lesson_that_keeps_failing_is_dropped_even_the_owners():
    for proof in ("measured", "owner"):
        rows = one(proof); L.again(rows, 1, "b", False, "no"); assert L.state(rows[0]) != "DROPPED"
        L.again(rows, 1, "c", False, "no"); assert L.state(rows[0]) == "DROPPED" and L.for_step("sound", rows) == []


def test_a_guess_never_becomes_a_rule_by_itself():
    rows = one("guess"); assert rows[0]["seen"] == []                     # where it came from is not proof
    L.again(rows, 1, "b", True, "again"); L.again(rows, 1, "c", True, "again"); assert L.state(rows[0]) == "TEST"
    L.again(rows, 1, "c", True, "measured there", proof="measured"); assert L.state(rows[0]) == "RULE"
    with pytest.raises(SystemExit): L.again(rows, 1, "d", True, "x", proof="viewers", viewers=500)


def test_the_owner_speaks_and_it_is_a_rule_and_comes_first():
    rows = one(); L.add(rows, ["sound"], "Never use a laugh track in any film we make.", "the owner said so after the first cut", "owner", "a", "2026-01-01")
    assert [L.state(r) for r in L.for_step("sound", rows)] == ["RULE", "TEST"]


@pytest.mark.parametrize("says,because", [("Short.", "because it was too long for them"), ("Make the first minute faster than this one was.", "it had 312 views in a day"), ("Make the first minute faster than this one was.", "bad")])
def test_vague_or_private_lessons_are_refused(says, because):
    with pytest.raises(SystemExit):
        L.add([], ["script"], says, because, "measured", "a")


def test_private_figures_in_every_shape_and_harmless_ones():
    for t in ("16 people watched for 36 minutes", "2:15 on average", "12% of the film", "1,204 views", "they watched 4 minutes"): assert L.PRIVATE.search(t), t
    for t in ("Fewer than 100 views teach nothing", "under 100 viewers", "a range of 3.9 LU at 6 percent", "two men in 1960"): assert not L.PRIVATE.search(t), t


def test_sixteen_viewers_teach_nothing():
    with pytest.raises(SystemExit): L.add([], ["script"], "Start the film with somebody doing something risky.", "people left when nobody did anything", "viewers", "a", viewers=16)
    lo, hi = L.sure(45, 16); assert hi - lo > 40
    lo, hi = L.sure(45, 1000); assert hi - lo < 7 and lo < 45 < hi


def test_the_real_file_is_clean():
    assert L.main(["check"]) == 0

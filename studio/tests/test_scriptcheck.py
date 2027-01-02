import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import scriptcheck as C   # noqa: E402

SRC = "| Id | Where | What |\n|---|---|---|\n| B1 | page | yes |\n| B2 | page, **LEAD** | maybe |\n"
GOOD = """# A film
== One
[open bag | where did it come from?]
He goes to the bank with a bag of stones, and he expects them to laugh at him. {B1}
[tone=close gap=.9] But | nobody *laughs*. {B1}
[turn + | they believe him]
[close bag]
"""


def run(tmp_path, text, src=SRC):
    p = tmp_path / "script.md"; p.write_text(text, encoding="utf-8")
    if src:
        (tmp_path / "sources.md").write_text(src, encoding="utf-8")
    return {x["check"]: x for x in C.check(p)}


def test_marks_are_read_and_never_counted_as_words(tmp_path):
    f = C.parse(GOOD)
    assert [l["text"] for l in f["lines"]][1] == "But nobody laughs."
    assert f["turns"][0]["dir"] == "+" and f["opens"]["bag"][1] == "where did it come from?" and "bag" in f["closes"]
    assert f["lines"][1]["how"] == {"tone": "close", "gap": ".9"}


@pytest.mark.parametrize("bad", ["[turn up | no sign]", "[open]", "A *lost star.", "[tone=sad] Hello there."])
def test_a_mark_it_cannot_read_stops_the_check(bad):
    with pytest.raises(C.CheckError):
        C.parse("== One\n" + bad)


def test_unsourced_numbers_quotes_and_leads_fail(tmp_path):
    r = run(tmp_path, GOOD + 'It cost forty dollars.\n"I was sure," he says.\nHe leaves. {B2}\nHe returns. {Z9}\n')["sources"]
    assert r["result"] == "FAIL" and len(r["lines"]) == 4
    assert run(tmp_path, GOOD)["sources"]["result"] == "ok"


def test_a_half_read_row_is_pointed_at_but_does_not_fail(tmp_path):
    r = run(tmp_path, GOOD, SRC.replace("| B1 | page | yes |", "| B1 | page | ninety-three tests on `OCR-UNCERTAIN` acres |"))["sources"]
    assert r["result"] == "ok" and "could not be read" in r["lines"][0]


def test_two_minutes_without_a_turn_fail(tmp_path):
    dull = "\n".join("He walks along the river and looks at the water for a while." for _ in range(40))
    r = run(tmp_path, GOOD + dull)
    assert r["turns of fortune"]["result"] == "FAIL" and "nothing turns from" in r["turns of fortune"]["lines"][0]
    assert r["voice"]["result"] == "FAIL"


def test_three_falls_in_a_row_fail(tmp_path):
    assert run(tmp_path, GOOD + "[turn - | a]\nNo.\n[turn - | b]\nNo.\n[turn - | c]\nNo.\n")["up and down"]["result"] == "FAIL"


def test_a_question_nobody_answers_is_found_unless_it_says_so(tmp_path):
    r = run(tmp_path, GOOD.replace("[close bag]", ""))["questions kept"]
    assert "never answered" in r["lines"][0]
    assert not run(tmp_path, GOOD.replace("[close bag]", "").replace("come from?", "come from? unanswered"))["questions kept"]["lines"]


@pytest.mark.parametrize("line", ["It was not just a mine, it was a dream.", "Little did he know.", "A testament to greed.", "The bank — closed."])
def test_machine_tells_are_caught(tmp_path, line):
    assert run(tmp_path, GOOD + line)["machine tells"]["result"] == "FAIL"


def test_the_words_of_a_quotation_are_his_not_ours(tmp_path):
    assert run(tmp_path, GOOD + '"It was a pivotal, crucial day," he says. {B1}')["machine tells"]["result"] == "ok"


def test_copying_a_study_film_is_caught(tmp_path):
    t = C.corpus()[0]["_text"].split()
    assert run(tmp_path, GOOD + " ".join(t[100:115]))["not copied"]["result"] == "FAIL"


def test_our_first_two_films_show_the_fault_this_was_built_for():
    root = C.ROOT / "scripts"
    for p in (root / "02-diamond-hoax/film/salted.film.txt", root / "04-mariana-trench/film/milk.film.txt"):
        r = {x["check"]: x for x in C.check(p)}
        assert r["turning words"]["result"] == "FAIL" and r["not copied"]["result"] == "ok"


def test_a_blind_reader_gets_one_minute_at_a_time():
    import scriptcheck as C
    text = "Title\n\n--- minute 1 ---\n4: One.\n      (picture: a yard)\n\n--- minute 2 ---\n9: Two."
    assert C.one_minute(text, 1) == "Title\n\n--- minute 1 ---\n4: One.\n      (picture: a yard)"
    assert C.one_minute(text, 2) == "--- minute 2 ---\n9: Two." and C.one_minute(text, 3) == "The film is over."


def test_the_length_is_twenty_minutes_at_most_unless_the_owner_asked_for_more(tmp_path):
    p = tmp_path / "script.md"
    assert C.wanted_length(p)[:2] == (8, 20)
    (tmp_path / "plan.md").write_text("# Plan\n\nLength set by the owner: 30 to 36 minutes (2 January 2027)\n", encoding="utf-8")
    assert C.wanted_length(p)[:2] == (30, 36)

import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import storygate as G   # noqa: E402

ROW = "| {0} | {1} | the opening stood on a date and now it stands on the man with the bag, take {1} |"


def table(step, rules=("rule 5", "rule 6", "rule 9"), drop=None):
    names = [s for s in G.STEPS[step][2] if s != drop] + list(rules)
    return "## Rules used\n| skill or rule | where | what it changed |\n|---|---|---|\n" + "\n".join(ROW.format(n, f"0:{i:02d}") for i, n in enumerate(names, 10))


@pytest.mark.parametrize("step", [s for s in G.STEPS if G.STEPS[s][2]])
def test_a_step_passes_only_with_every_skill_and_three_rules(step):
    assert G.receipts(table(step), step) == []
    assert any("skill not used" in b for b in G.receipts(table(step, drop=G.STEPS[step][2][0]), step))
    assert any("rules of docs/rulebook.md" in b for b in G.receipts(table(step, rules=("rule 5",)), step))


def test_an_empty_boast_is_not_a_receipt():
    t = "## Rules used\n| a | b | c |\n|---|---|---|\n| made-to-stick | everywhere | made it better |\n"
    bad = " ".join(G.receipts(t, "facts"))
    assert "say what it changed" in bad and "say where" in bad


def test_the_same_sentence_twice_is_not_two_receipts():
    t = table("facts").replace("take 0:11", "take 0:10")
    assert any("sentence of its own" in b for b in G.receipts(t, "facts"))


def film(d, line="He goes to the bank with a bag of stones."):
    (d / "script.md").write_text("# T\n== One\n" + "\n".join([line] + [f"This is line number {i} of the film." for i in range(40)]), encoding="utf-8")


def test_a_verdict_counts_only_for_the_script_it_was_given_on(tmp_path):
    film(tmp_path); me = G.sha(tmp_path / "script.md")
    heads = "\n## The minute most people leave\n## Must fix\n## Keep\n"
    (tmp_path / "review.md").write_text(f"Script: {me}\n**Verdict:** SHIP{heads}" + table("judge"), encoding="utf-8")
    assert G.judge(tmp_path) == []
    film(tmp_path, "He goes home.")
    assert any("another version" in b for b in G.judge(tmp_path))


def test_touch_up_is_not_ship(tmp_path):
    film(tmp_path); (tmp_path / "review.md").write_text(f"Script: {G.sha(tmp_path / 'script.md')}\n**Verdict:** TOUCH-UP\n", encoding="utf-8")
    assert any("TOUCH-UP" in b for b in G.judge(tmp_path))


def test_viewers_survive_a_touch_up_and_not_a_rewrite(tmp_path):
    film(tmp_path); me = G.sha(tmp_path / "script.md"); (tmp_path / "drafts").mkdir(); (tmp_path / "drafts" / f"{me}.md").write_bytes((tmp_path / "script.md").read_bytes())
    (tmp_path / "viewers").mkdir()
    log = "## Log\n| m | a | b |\n|---|---|---|\n" + "| 1 | x | y |\n" * 6
    for l in G.LENSES:
        (tmp_path / "viewers" / f"{l}.md").write_text(f"Script: {me}\nLeft: never\n{log}", encoding="utf-8")
    assert G.viewers(tmp_path) == []
    film(tmp_path, "He walks to the bank with a bag of stones."); assert G.viewers(tmp_path) == []
    (tmp_path / "script.md").write_text("# T\n== One\n" + "\n".join(f"Another film, line {i}." for i in range(40)), encoding="utf-8")
    assert any("new cold read" in b for b in G.viewers(tmp_path))


def test_open_facts_stop_the_film(tmp_path):
    film(tmp_path); me = G.sha(tmp_path / "script.md"); rows = "## Lines\n| l | w |\n|---|---|\n" + "| 1 | x |\n" * 10 + "## Against us\nnone\n"
    (tmp_path / "factcheck.md").write_text(f"Script: {me}\nOpen: 2\n{rows}", encoding="utf-8")
    assert any("2 lines are still" in b for b in G.factcheck(tmp_path))
    (tmp_path / "factcheck.md").write_text(f"Script: {me}\nOpen: 0\n{rows}", encoding="utf-8")
    assert G.factcheck(tmp_path) == []


def test_every_agent_names_the_skills_the_gate_asks_for():
    for step, (who, _, skills) in G.STEPS.items():
        t = (G.ROOT / ".claude/agents" / f"{who.split(',')[0]}.md").read_text(encoding="utf-8")
        for s in skills:
            assert (G.ROOT / ".claude/skills" / s / "SKILL.md").is_file(), s
            assert t.count(s) >= 2, (who, s)          # in the skills: line, and in the words that say to open it


def test_a_blind_reader_is_told_nothing():
    import scriptcheck as C
    p = G.ROOT / "scripts"
    text = "# T\n== The trick\n[open bag | who planted it?]\nHe finds a *ruby*. {B1}\n[turn -! | it was planted]\n> a hole in the hill\n[hold 2]\n"
    f = Path(__file__).with_name("_tmp_read.md"); f.write_text(text, encoding="utf-8")
    try:
        out = C.reading_copy(f)
    finally:
        f.unlink()
    assert "He finds a ruby." in out and "a hole in the hill" in out and "nobody speaks for 2" in out
    assert "planted" not in out and "{B1}" not in out and "turn" not in out and "The trick" not in out

import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import storygate as G   # noqa: E402

ROW = "| {0} | {1} | the opening stood on a date and now it stands on the man with the bag, take {1} |"


def table(step, rules=None, drop=None, lesson=True):
    rules = rules or (("rule 5", "rule 6", "rule 9") if step in G.RULEBOOK else ("S1", "S2", "S3"))
    names = [s for s in G.STEPS[step][2] if s != drop] + list(rules) + [f"lesson {x['id']}" for x in G.L.for_step(step)[:1] if lesson]
    return "## Rules used\n| skill or rule | where | what it changed |\n|---|---|---|\n" + "\n".join(ROW.format(n, f"0:{i:02d}") for i, n in enumerate(names, 10))


@pytest.mark.parametrize("step", [s for s in G.STEPS if G.STEPS[s][2]])
def test_a_step_passes_only_with_every_skill_and_three_rules(step):
    assert G.receipts(table(step), step) == []
    assert any("skill not used" in b for b in G.receipts(table(step, drop=G.STEPS[step][2][0]), step))
    assert any("shown at work" in b for b in G.receipts(table(step, rules=("rule 5",) if step in G.RULEBOOK else ("S1",)), step))
    if G.L.for_step(step):
        assert any("no lesson from our own films" in b for b in G.receipts(table(step, lesson=False), step))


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
        assert (G.ROOT / ".claude/agents" / f"{who.split(',')[0]}.md").is_file(), who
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


def test_every_step_has_a_check_and_every_agent_reads_its_lessons():
    assert list(G.STEPS) == G.L.STEPS                    # the lessons know the same steps, in the same order
    for step, (who, _, skills) in G.STEPS.items():
        assert callable(getattr(G, step))
        if skills and step != "viewers":                 # viewers must stay blind
            assert f"lessons.py for {step}" in (G.ROOT / ".claude/agents" / f"{who.split(',')[0]}.md").read_text(encoding="utf-8"), who


def test_a_verdict_on_the_film_counts_only_for_that_film(tmp_path):
    log = "## First watching\n## Log\n| a | b | c | d |\n|---|---|---|---|\n" + "| 0:00 | x | y | 1 |\n" * 9
    say = lambda name, v: f"Film: {name}\n{log}\nVerdict: {v}\n## Must fix\n## Keep\n## Not checked\n" + table("screening", rules=("R1", "R2", "R4"))
    (tmp_path / "build-notes.md").write_text("Film: aaaaaaaaaaaa\n", encoding="utf-8"); f = tmp_path / "screening.md"
    f.write_text(say("aaaaaaaaaaaa", "SHOW"), encoding="utf-8"); assert G.screening(tmp_path) == []
    f.write_text(say("aaaaaaaaaaaa", "FIX"), encoding="utf-8"); assert any("says FIX" in b for b in G.screening(tmp_path))
    f.write_text(say("bbbbbbbbbbbb", "SHOW"), encoding="utf-8"); assert any("another film" in b for b in G.screening(tmp_path))


def test_the_upload_sheet_needs_the_disclosure_and_a_bet(tmp_path):
    (tmp_path / "film").mkdir(); f = tmp_path / "film/UPLOAD.md"
    good = "## Title\n## Thumbnail\n## Settings\n- AI use: **Yes**\n- Made for kids: **No**\n## Description\nCHAPTERS\nSOURCES\n## The bet\nHalf a minute in, 60% are still there, on 2027-01-20. If missed, the first lines change.\n"
    f.write_text(good, encoding="utf-8"); assert G.release(tmp_path) == []
    f.write_text(good.replace("**Yes**", "No"), encoding="utf-8"); assert any("not disclosed" in b for b in G.release(tmp_path))
    f.write_text(good.replace("60%", "most"), encoding="utf-8"); assert any("the bet" in b for b in G.release(tmp_path))


def test_private_figures_never_reach_the_public_file(tmp_path):
    f = tmp_path / "after.md"; f.write_text("We had 1,204 views.", encoding="utf-8"); assert any("private figure" in b for b in G.after(tmp_path))


def test_a_line_without_a_picture_is_noticed(tmp_path):
    film(tmp_path); shot = "## Shot 1 | lines 1-3 | 4 s | a street, night\nJob: x\n| object | why |\n|---|---|\n| lamp | HERO |\n"
    (tmp_path / "design.md").write_text(f"Script: {G.sha(tmp_path / 'script.md')}\n{shot}", encoding="utf-8")
    assert any("have no picture, from line 4 on" in b for b in G.design(tmp_path))


def rows(n, cells):
    return "\n".join("| " + " | ".join(c.format(i=i) for c in cells) + " |" for i in range(1, n + 1)) + "\n"


def sheet(head, cols, n, cells):
    return f"## {head}\n| " + " | ".join(cols) + " |\n|" + "---|" * len(cols) + "\n" + rows(n, cells) + "\n"


def test_a_film_that_does_everything_walks_through_every_new_gate(tmp_path):
    d = tmp_path; film(d); me = G.sha(d / "script.md"); mark = f"Script: {me}\n"; name = "abcdefabcdef"
    (d / "sources.md").write_text("\n".join(f"| B{i} | a fact somebody opened and read | page {i} | https://example.org/{i} |" for i in range(1, 9)), encoding="utf-8")
    ids = G.C.source_ids(d)[0]; assert "B3" in ids

    cols = ["lead", "title", "picture", "first line", "question", "answered by", "ids"]
    good = "## The shelf\ntwenty films\n" + sheet("Leads", cols, 5, ["Lead {i}", "t{i}", "a man at a door", "He opens it.", "what is inside", "the end", "B{i}"]) + "\nPick: Lead 3\n## Crossed out\n" + table("leads", rules=("P1", "P5", "P9"))
    (d / "leads.md").write_text(good, encoding="utf-8"); assert G.leads(d) == [] and G.picked(d) == "3"
    (d / "leads.md").write_text(good.replace("B4 |", "B99 |"), encoding="utf-8"); assert any("not in sources.md" in b for b in G.leads(d))
    (d / "leads.md").write_text(good, encoding="utf-8")

    n = len(G.C.parse((d / "script.md").read_text(encoding="utf-8"))["lines"])
    head = "| object | why | made of | used by | light on it | moves | words |\n|---|---|---|---|---|---|---|\n"
    shot = (f"## Shot 1 | lines 1-{n} | 5 s | a street, night\nSays: \"a bag of stones\"\nReads: a man lets a heavy bag drop on the ground\nHits: the bag bursts and everybody sees what was inside\nJob: we see the bag\nEye: the bag\nSize: close\nCamera: fov 28, 1.1 m high, pushes .4 m\nSound: rain\nLight: one lamp on the right\nAir: thin fog\nLens: focus on the hand\nStill: the wall\n\n" + head
            + "| bag | HERO | leather, roughness .7 | worn at the corners | lamp from the right | falls in .5 s | bump mapping |\n| lamp | light | iron, metalness 1 | rusted by rain | its own flame, inside | swings, 2 s | contact shadows |\n")
    (d / "design.md").write_text(mark + shot + "\n" + table("design", rules=("V1", "V3", "V8")), encoding="utf-8"); assert G.design(d) == []

    snd = mark + "## The arc\n## The returning sound\n" + sheet("Silences", ["when", "what"], 3, ["line {i}", "the rain stops"]) + sheet("Cues", ["when", "sound"], 12, ["line {i}", "a coin"]) + "## Left out\n" + table("sound")
    (d / "sound.md").write_text(snd, encoding="utf-8"); assert G.sound(d) == []

    still = mark + sheet("Blind reading", ["picture", "I see"], 1, ["{i}", "a bag falls"]) + sheet("Opened", ["shot", "match"], 1, ["{i}", "yes"]) + "Misses: 0\nDull: 0\n" + table("stills", rules=("R1", "R2", "R4"))
    (d / "stills.md").write_text(still, encoding="utf-8"); assert G.stills(d) == []
    (d / "stills.md").write_text(still.replace("Misses: 0", "Misses: 1"), encoding="utf-8"); assert any("did not read as their words" in b for b in G.stills(d))

    notes = mark + f"Film: {name}\n## Next command\nnone\n" + sheet("Shots", ["shot", "seen"], 1, ["{i}", "yes"]) + "## Measured\nJumps: 0\nOpen: 0\n" + table("build", rules=("B1", "B2", "B3"))
    (d / "build-notes.md").write_text(notes, encoding="utf-8"); assert G.build(d) == []
    (d / "build-notes.md").write_text(notes.replace("Open: 0", "Open: 2"), encoding="utf-8"); assert any("not right yet" in b for b in G.build(d))

    (d / "thumbnails").mkdir(); (d / "thumbnails/LICENCES.md").write_text("ours")
    for i in (1, 2, 3): (d / f"thumbnails/p{i}.jpg").write_bytes(b"x")
    pack = "## The shelf\n" + "".join(f"### {i}. One\n`thumbnails/p{i}.jpg`\n" for i in (1, 2, 3)) + "## What strangers said\nthey tapped\n" + table("package", rules=("P1", "P5", "P9"))
    (d / "package.md").write_text(pack, encoding="utf-8"); assert G.package(d) == []
    (d / "thumbnails/p3.jpg").unlink(); assert any("three are needed" in b for b in G.package(d))

    late = "".join(f"## {h}\n" for h in ("What we bet", "What happened", "How sure", "Other reasons it could be", "What we change next time", "Lessons written")) + "It is too early to say.\n"
    (d / "after.md").write_text(late + table("after", rules=("A1", "A2", "A3")), encoding="utf-8"); assert G.after(d) == []

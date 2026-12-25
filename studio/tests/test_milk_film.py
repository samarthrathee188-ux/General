"""The Mariana Trench film: every line sourced, quotations exact, and nothing said that the research rules out."""
import importlib.util, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
V4 = ROOT / "scripts" / "04-mariana-trench"
spec = importlib.util.spec_from_file_location("film_voice", ROOT / "studio" / "scene3d" / "film" / "voice.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
BEATS = V.parse((V4 / "film" / "milk.film.txt").read_text(encoding="utf-8"))
LINES = [l for b in BEATS for l in b["lines"] if l["text"]]
SPOKEN = " ".join(l["text"] for l in LINES)
SOURCES = (V4 / "sources.md").read_text(encoding="utf-8")
ROWS = dict(re.findall(r"^\|\s*\**([A-Z]\d+)\**\s*\|(.*)$", SOURCES, re.M))


def test_every_source_id_exists_and_no_lead_is_spoken():
    used = {i for l in LINES for i in l["src_ids"]}
    assert len(used) > 50 and used <= set(ROWS)
    assert not [i for i in used if i.startswith("L")]


def test_only_plain_connecting_lines_have_no_source():
    bare = [l["text"] for l in LINES if not l["src_ids"]]
    assert len(bare) <= 6 and not [t for t in bare if re.search(r"\d|\"|hundred|thousand|twenty|fifty|sixty", t)], bare


def test_quotations_match_the_sources():
    plain = lambda s: re.sub(r"[^a-z ]", "", s.lower().replace("...", " ").replace("-", " ")).split()
    book = " ".join(plain(SOURCES))
    for l in LINES:
        for q in re.findall(r'"([^"]+)"', l["text"]):
            assert " ".join(plain(q)) in book, q


def test_what_the_research_rules_out_is_never_said():
    low = SPOKEN.lower()
    for bad in ("contradict", "lied", "hid the", "covered up", "no eyes", "monster of the", "oceangate", "abyss"):
        assert bad not in low, bad
    i = low.index("it was a window")
    assert "wasn't the one that they'd been looking through" in low[i:i + 120]


def test_the_gauge_never_jumps_back_up_during_the_dive():
    # From the hatch to the bottom. The opening is a flash forward and the last part goes back to the sea floor.
    names = ["The hatch", "How deep is it", "Thirty-one thousand feet", "What broke", "The floor"]
    d = [(float(b["d0"]), float(b["d1"])) for b in BEATS if b["chapter"] in names and "d0" in b]
    assert d[0][0] == 0 and d[-1][1] == 35800
    assert all(a <= b for a, b in d) and all(x[1] <= y[0] for x, y in zip(d, d[1:]))


def test_captions_are_short():
    for l in LINES:
        c = V.chunks(l["text"]); assert " ".join(c).split() == l["text"].split() and max(map(len, c)) <= 44


def test_every_set_in_the_script_has_a_module_that_draws_it():
    """`@ snow` was in the script with nothing to draw it, and only a render found out."""
    film = (ROOT / "studio/scene3d/film/film.js").read_text(encoding="utf-8")
    known = dict(re.findall(r'(\w+):"(\w+)"', film.split("const MOD={", 1)[1].split("}", 1)[0]))
    for b in BEATS:
        assert b["set"] in known, b["set"]
        assert (ROOT / f"studio/scene3d/film/{known[b['set']]}.js").exists()


def test_a_blink_is_not_reported_as_a_jump():
    import importlib.util
    spec = importlib.util.spec_from_file_location("snaps", ROOT / "studio/scene3d/film/snaps.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    blink = [["vanishes", 10.0, 0, 4, "ball", "two", ""], ["appears", 10.12, 0, 4, "ball", "two", ""]]
    gone = [["vanishes", 20.0, 0, 5, "ball", "two", ""]]
    assert m.pops(blink) == []
    assert [r[0] for r in m.pops(blink + gone)] == [20.0]

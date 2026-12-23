"""SALTED: every figure sourced, no forbidden claims, captions that read, and sound that follows the edit."""
import importlib.util, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
V2 = ROOT / "scripts" / "02-diamond-hoax"
FILM = ROOT / "studio" / "scene3d" / "film"
spec = importlib.util.spec_from_file_location("salted_voice", V2 / "film" / "voice.py")
V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
BEATS = V.parse((V2 / "film" / "salted.film.txt").read_text(encoding="utf-8"))
LINES = [l for b in BEATS for l in b["lines"] if l["text"]]
SPOKEN = " ".join(l["text"] for l in LINES)
SOURCES = (V2 / "sources.md").read_text(encoding="utf-8")
NUMBER = re.compile(r"\d|hundred|thousand|million|eighteen|twenty|thirty|forty|fifty", re.I)


def test_every_source_tag_exists():
    known = set(re.findall(r"^\|\s*\**([A-Z]\d+(?:\.\d+)?)", SOURCES, re.M)) | set(re.findall(r"^\*\*(N\d+)\b", SOURCES, re.M))
    m = SOURCES[SOURCES.index("## M. Could not"):SOURCES.index("## N. ")]
    known |= {"M" + n for n in re.findall(r"^(\d+)\. \*\*", m, re.M)}
    used = {i for l in LINES for i in l["src_ids"]}
    assert len(used) > 80
    assert used - known == set()


def test_every_spoken_figure_has_a_source():
    bare = [l["text"] for l in LINES if NUMBER.search(l["text"]) and not l["src_ids"]]
    # One names the year of our own reading, one repeats the $8,000 already sourced at E20.
    assert len(bare) == 2 and any("went back to the newspapers" in b for b in bare) and any("Tiffany's man said" in b for b in bare)


def test_claims_ruled_out_by_the_research_are_not_spoken():
    low = SPOKEN.lower()
    for bad in ("knelt", "kneel", "cousin", "108", "hundred and eight carat"):
        assert bad not in low, bad


def test_never_advises_or_forecasts():
    assert not re.search(r"\b(you should (buy|sell|hold)|invest in|will (rise|fall|go up|go down))\b", SPOKEN, re.I)


def test_the_two_valuations_are_never_called_the_same_stones():
    i = SPOKEN.index("Barlow's house")
    assert "another parcel" in SPOKEN[i - 80:i + 80]
    assert "two parcels, with two prices" in SPOKEN


def test_captions_are_short_and_never_orphan_a_word():
    for l in LINES:
        c = V.chunks(l["text"])
        assert " ".join(c).split() == l["text"].split()
        assert max(map(len, c)) <= 44
        for x in c:
            assert len(x.split()) > 1 or x[-1] in ".?!", (l["text"], c)


def test_every_shot_has_a_set_to_film_it():
    js = (FILM / "film.js").read_text()
    mod = js[js.index("const MOD={"):]; mod = mod[:mod.index("}")]
    for s in {b["set"] for b in BEATS}:
        assert re.search(rf"\b{s}:", mod), s
    assert "RECONSTRUCTION" in (FILM / "type.js").read_text()


def test_sound_follows_the_script_not_the_clock():
    # Any beat used by the score must exist, or an edit to the script would silently move the music.
    py = (FILM / "score.py").read_text(encoding="utf-8")
    sec = py[py.index("SEC = ["):py.index("for x in SEC")]
    assert max(map(int, re.findall(r"\b[sLE]\((\d+)", sec))) < len(BEATS)
    for beat, line in re.findall(r"\b[LE]\((\d+), (\d+)\)", sec):
        assert int(line) < len(BEATS[int(beat)]["lines"]), (beat, line)


def test_the_sentences_run_like_ferns_not_like_a_trailer():
    # Six fern films: 13-24% of sentences are six words or fewer, 23-46% are fifteen or more.
    # The first draft of this script was 46% and 5%, and read as one long list of punches.
    n = [len(x.split()) for x in re.split(r"(?<=[.!?])\s+", SPOKEN)]
    assert .10 <= sum(x <= 6 for x in n) / len(n) <= .24
    assert .23 <= sum(x >= 15 for x in n) / len(n) <= .50


def test_snap_report_keeps_heads_and_drops_smoke():
    spec = importlib.util.spec_from_file_location("snaps", ROOT / "studio/scene3d/film/snaps.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    marks = [["snap", 102.958, .185, 11, "parlour", "lent", "Group"], ["snap", 102.958, .214, 11, "parlour", "lent", "Mesh"],
             ["snap", 224.4, .3, 23, "campfire", "wide", "Sprite"], ["appears", 316.7, 0, 32, "money", "stack", "Mesh"]]
    assert m.snaps(marks) == [(102.958, 11, "parlour", "lent", 2, .214)]
    assert m.pops(marks) == []
    assert m.pops([["vanishes", 529.292, 0, 58, "board", "lent", "Mesh"]]) == [(529.292, 58, "board", "lent", "vanishes", 1)]


def test_speaking_fades_in_and_out_instead_of_switching():
    # A yes/no switch here made heads turn in a single frame: 33 parts at 1:43 and 1:45.
    rooms = (ROOT / "studio/scene3d/film/rooms.js").read_text()
    assert "s.lu<1?1:0" not in rooms and "ease(l.a-.35,l.a+.35,t)" in rooms


def test_a_lamp_is_shown_or_hidden_for_a_whole_shot():
    # Judged frame by frame, its glass popped into the edge of the picture at 8:49.
    rooms = (ROOT / "studio/scene3d/film/rooms.js").read_text()
    assert "[0,.25,.5,.75,1].some(" in rooms

import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import framecheck as F, shotcheck as S   # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
AGENT = (ROOT / ".claude/agents/visual-director.md").read_text(encoding="utf-8")
SHOT = AGENT[AGENT.index("## Shot 3"):AGENT.index("```\nFor words marked")]


def test_the_example_in_the_agent_passes_its_own_checker():
    assert S.check(SHOT) == []


@pytest.mark.parametrize("old,new,say", [
    ("coal fog, yellow", "moody atmospheric fog, yellow", "tells a builder nothing"),
    ("HERO, ", "", "0 heroes"), ("planar reflections, wet", "Unreal Engine 5, wet", "does nothing in our code"),
    ("roughness .85, .19 m long", "old and soft", "needs a value"), ("in .5 s, on \"five\"", "nicely", "how it moves"),
    ("planar reflections, wet", "sparkle dust, wet", "not in the dictionary"), ("bump mapping", "parallax occlusion", "has to be written"),
    ("Camera: fov 28, 1.1 m high; pushes .4 m over the shot and lands on \"each\"", "Camera: slow push", "needs numbers")])
def test_vague_or_impossible_instructions_are_caught(old, new, say):
    assert old in SHOT
    assert any(say in b for b in S.check(SHOT.replace(old, new)))


def test_two_shots_of_one_size_in_one_place_jump():
    assert any("will jump" in b for b in S.check(SHOT + "\n" + SHOT.replace("Shot 3", "Shot 4")))


def test_the_rules_table_after_the_last_shot_is_not_an_object():
    sheet = SHOT + "\n## Rules used\n\n| rule | shot | what it changed |\n|---|---|---|\n| V8 | 3 | a hand |\n"
    assert S.check(sheet) == [] and len(S.parse(sheet)[0]["objects"]) == len(S.parse(SHOT)[0]["objects"])


def test_every_word_says_what_it_does_and_whether_we_can():
    assert len(S.WORDS) >= 60 and {w["state"] for w in S.WORDS} == {"ready", "build", "blender", "prompt"}
    assert all(w["shows"] and w["use"] and w["how"] for w in S.WORDS) and len(S.BY) >= len(S.WORDS)


def test_the_renderer_has_the_switches_the_dictionary_promises():
    st = (ROOT / "studio/scene3d/film/stage.js").read_text(encoding="utf-8"); fi = (ROOT / "studio/scene3d/film/film.js").read_text(encoding="utf-8")
    assert "o.ao>0" in st and "o.rays?.k>0" in st and "sub(scene,cam,k,first)" in st and '"shutter"' in fi and (ROOT / "studio/scene3d/film/wet.js").is_file()


def test_the_water_the_dictionary_promises_exists():
    w = (ROOT / "studio/scene3d/film/water.js").read_text(encoding="utf-8")
    assert all(f"export function {f}(" in w for f in ("heaven", "openSea", "burst")) and "if(o.front)" in (ROOT / "studio/scene3d/film/stage.js").read_text(encoding="utf-8")
    assert {"ocean spectrum", "whitewater layers", "spark streaks"} <= {x["word"] for x in S.WORDS}
    assert S.check((ROOT / "docs/examples/water-test/design.md").read_text(encoding="utf-8")) == []


def test_a_toy_frame_and_a_film_frame_are_told_apart():
    np = pytest.importorskip("numpy"); r = np.random.default_rng(1)
    toy = np.full((360, 640, 3), .5); toy[200:] = .6
    y, x = np.mgrid[0:360, 0:640]; base = .05 + .9 * np.exp(-((x - 260) ** 2 + (y - 170) ** 2) / 26000); film = np.clip(base[..., None] * [1, .8, .6] + r.normal(0, .03, (360, 640, 3)), 0, 1)
    assert set(F.faults(F.measure(toy))) >= {"flat", "range", "contrast", "texture"} and F.faults(F.measure(film)) == []
    assert F.alive(toy, toy) == 0 and F.alive(film, np.roll(film, 40, 1)) > .1

import json, sys
from pathlib import Path
import pytest
np = pytest.importorskip("numpy"); Image = pytest.importorskip("PIL.Image")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import thumbcheck as T   # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def pic(p, col=(10, 30, 60), spot=None, text=None):
    a = np.zeros((720, 1280, 3), "uint8") + np.array(col, "uint8"); y, x = np.mgrid[0:720, 0:1280]
    if spot: a[np.hypot(x - 380, y - 360) < 300] = spot
    if text: x0, y0, w, h = (int(v * 1280) for v in text); a[y0:y0 + h, x0:x0 + w][:, np.abs(np.arange(w) - w / 2) < w * .36] = 255
    Image.fromarray(a).save(p, quality=95); return p


def test_a_clear_picture_with_a_number_passes(tmp_path):
    b = [.60, .20, .30, .12]; m = T.measure(pic(tmp_path / "a.jpg", spot=(255, 190, 90), text=b), [b])
    assert T.judge(m, "How Two Men Survived the Mariana Trench", ["35,800 FEET"], .8) == []


@pytest.mark.parametrize("say,box,title,want", [
    ("THE FIRST DIVE EVER TO THE BOTTOM", [.6, .2, .3, .12], "A film", "words on the picture"), ("TWO MEN", [.6, .2, .3, .03], "A film", "px high"), ("TWO MEN", [.72, .44, .2, .1], "A film", "length badge"),
    ("TWO MEN", [.6, .2, .4, .12], "A film", "touch the edge"), ("MARIANA TRENCH", [.6, .2, .3, .12], "The Mariana Trench", "one of them is wasted"), ("TWO MEN", [.6, .2, .3, .12], "The Most Shocking Dive", "says nothing"),
    ("TWO MEN", [.6, .2, .3, .12], "x" * 70, "cuts near 60")])
def test_each_common_mistake_is_named(tmp_path, say, box, title, want):
    m = T.measure(pic(tmp_path / "a.jpg", spot=(255, 190, 90), text=box), [box]); assert any(want in b for b in T.judge(m, title, [say], .8))


def test_a_flat_or_black_picture_is_caught(tmp_path):
    assert any("grey field" in b for b in T.judge(T.measure(pic(tmp_path / "a.jpg", col=(60, 60, 60)))))
    assert any("pure black" in b for b in T.judge(T.measure(pic(tmp_path / "b.jpg", col=(0, 0, 0), spot=(255, 200, 90)))))


def test_a_warm_picture_stands_out_on_a_blue_shelf_and_the_feed_hides_ours(tmp_path):
    d = tmp_path / "shelf"; d.mkdir(); S = [pic(d / f"s{i:02d}.jpg", col=(6 + i, 24 + 2 * i, 60 + 3 * i), spot=(30, 80, 140 + i)) for i in range(14)]
    warm, blue = pic(tmp_path / "warm.jpg", col=(30, 14, 4), spot=(255, 170, 60)), pic(tmp_path / "blue.jpg", col=(12, 34, 78), spot=(30, 80, 147))
    assert T.unlike(warm, S) > .9 > .6 > T.unlike(blue, S)
    at = {T.feed((warm, "ours"), [(p, p.stem) for p in S], tmp_path / "f.png", seed=k) for k in range(12)}; assert len(at) > 3 and (tmp_path / "f.png").is_file()


def test_the_agent_and_its_rulebook_agree():
    a = (ROOT / ".claude/agents/package-architect.md").read_text(encoding="utf-8"); b = (ROOT / "docs/packaging-rulebook.md").read_text(encoding="utf-8")
    assert "docs/packaging-rulebook.md" in a and "thumbcheck.py" in b and "Nobody outside YouTube" in b
    for k in a.split("skills: [")[1].split("]")[0].split(","): assert (ROOT / ".claude/skills" / k.strip() / "SKILL.md").is_file()
    assert (ROOT / "studio/fonts/anton.woff2").is_file() and (ROOT / "studio/packaging/lay.js").is_file()

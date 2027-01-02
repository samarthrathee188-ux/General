"""A new session must be able to rebuild everything from the repository alone."""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SK = ROOT / ".claude" / "skills"


def test_every_skill_is_loadable_and_licensed():
    ours = {"varnish-film", "varnish-script", "director", "film-sound", "film-build", "film-review", "varnish-vidiq"}
    for d in (p for p in SK.iterdir() if p.is_dir()):
        head = (d / "SKILL.md").read_text(encoding="utf-8").split("---")[1]
        assert re.search(rf"^name:\s*{re.escape(d.name)}\s*$", head, re.M), d.name
        assert d.name in ours or "MIT License" in (d / "LICENSE").read_text(encoding="utf-8"), d.name
        assert f"`{d.name}`" in (ROOT / "docs" / "toolbox.md").read_text(encoding="utf-8"), d.name


def test_both_installers_fetch_the_same_things():
    sh, ps = ((ROOT / "tools" / f"setup-studio.{x}").read_text(encoding="utf-8") for x in ("sh", "ps1"))
    hashes = set(re.findall(r"\b[0-9a-f]{64}\b", sh))
    assert len(hashes) == 2 and hashes == set(re.findall(r"\b[0-9a-f]{64}\b", ps))
    for t in (sh, ps):
        assert "requirements-studio.txt" in t and "model-files-v1.0" in t and "playwright install chromium" in t
    assert json.loads((ROOT / "studio/scene3d/package.json").read_text())["dependencies"]["three"] == "0.170.0"


def test_a_new_session_is_pointed_at_the_status_and_the_toolbox():
    c = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    assert c.index("STATUS.md") < c.index("## Where things stand") and "docs/toolbox.md" in c
    assert (ROOT / "STATUS.md").exists()

"""Every helper says which model, how much effort and how much memory it gets; see docs/helper-settings.md."""
from pathlib import Path
import re
import pytest

AGENTS = sorted((Path(__file__).resolve().parents[2] / ".claude/agents").glob("*.md"))


@pytest.mark.parametrize("path", AGENTS, ids=lambda p: p.stem)
def test_settings_are_set(path):
    head = path.read_text(encoding="utf-8").split("\n---\n", 1)[0]
    get = lambda k: re.findall(rf"(?m)^{k}: (\S+)$", head)
    assert get("model") in (["opus"], ["sonnet"])
    assert get("effort") in (["medium"], ["high"])
    window = get("autoCompactWindow")
    assert len(window) == 1 and 100_000 <= int(window[0]) <= 300_000

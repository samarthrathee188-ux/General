"""Tests for the transcript fetcher.

None of these touch the network. What is tested is the part that actually
broke on a real machine: pip puts yt-dlp.exe in a per-user Scripts directory
that Windows leaves off PATH, so invoking it by name fails with a message
that wrongly says it is not installed.
"""
from __future__ import annotations
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import transcripts as T  # noqa: E402


@pytest.fixture(autouse=True)
def _forget_resolution():
    T._YTDLP = None
    yield
    T._YTDLP = None


def _fake_run(ok_for):
    """A subprocess.run that only succeeds for one command shape."""
    seen = []

    def run(cmd, **kw):
        seen.append(list(cmd))
        head = list(cmd)[: len(ok_for)]
        if head == ok_for:
            return subprocess.CompletedProcess(cmd, 0, "2026.12.12\n", "")
        raise FileNotFoundError(cmd[0])

    run.seen = seen            # type: ignore[attr-defined]
    return run


def test_module_invocation_is_preferred(monkeypatch):
    """Running it as a module works whatever PATH says, so try that first."""
    run = _fake_run([sys.executable, "-m", "yt_dlp"])
    monkeypatch.setattr(subprocess, "run", run)
    assert T._ytdlp_cmd() == [sys.executable, "-m", "yt_dlp"]
    assert run.seen[0][:3] == [sys.executable, "-m", "yt_dlp"]


def test_the_executable_still_works_when_the_module_is_not_importable(monkeypatch):
    run = _fake_run(["yt-dlp"])
    monkeypatch.setattr(subprocess, "run", run)
    assert T._ytdlp_cmd() == ["yt-dlp"]


def test_a_path_only_install_is_still_found(monkeypatch):
    """The real Windows case: the module import fails but the exe is there."""
    def run(cmd, **kw):
        if list(cmd)[:3] == [sys.executable, "-m", "yt_dlp"]:
            return subprocess.CompletedProcess(cmd, 1, "", "No module named yt_dlp")
        return subprocess.CompletedProcess(cmd, 0, "2026.12.12\n", "")
    monkeypatch.setattr(subprocess, "run", run)
    assert T._ytdlp_cmd() == ["yt-dlp"]


def test_a_genuinely_missing_yt_dlp_names_the_interpreter_to_install_into(monkeypatch):
    """The old message said 'pip install -U yt-dlp', which on a machine with
    several Pythons installs it somewhere this script cannot see."""
    def run(cmd, **kw):
        raise FileNotFoundError(cmd[0])
    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(T.TranscriptError) as e:
        T._ytdlp_cmd()
    assert sys.executable in str(e.value)
    assert "-m pip install -U yt-dlp" in str(e.value)


def test_the_resolution_is_remembered(monkeypatch):
    run = _fake_run([sys.executable, "-m", "yt_dlp"])
    monkeypatch.setattr(subprocess, "run", run)
    T._ytdlp_cmd(); T._ytdlp_cmd(); T._ytdlp_cmd()
    assert len(run.seen) == 1, "resolved once, not on every call"


def test_a_timeout_is_reported_not_swallowed(monkeypatch):
    T._YTDLP = ["yt-dlp"]
    def run(cmd, **kw):
        raise subprocess.TimeoutExpired(cmd, 300)
    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(T.TranscriptError) as e:
        T._ytdlp(["--version"])
    assert "timed out" in str(e.value)


def test_top_videos_drops_shorts_and_ranks_by_views(monkeypatch):
    T._YTDLP = ["yt-dlp"]
    payload = {"entries": [
        {"id": "a", "title": "long quiet", "view_count": 10, "duration": 1200},
        {"id": "b", "title": "a short", "view_count": 9_000_000, "duration": 45},
        {"id": "c", "title": "long loud", "view_count": 500, "duration": 1500},
    ]}
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw:
                        subprocess.CompletedProcess(cmd, 0, json.dumps(payload), ""))
    rows = T.top_videos("@Someone", 5)
    assert [r["id"] for r in rows] == ["c", "a"], rows


def test_a_channel_lookup_failure_names_the_channel(monkeypatch):
    T._YTDLP = ["yt-dlp"]
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw:
                        subprocess.CompletedProcess(cmd, 1, "", "ERROR: no such channel"))
    with pytest.raises(T.TranscriptError) as e:
        T.top_videos("@Nobody", 3)
    assert "@Nobody" in str(e.value)


def test_an_existing_transcript_is_not_refetched(tmp_path, monkeypatch):
    monkeypatch.setattr(T, "OUT", tmp_path)
    (tmp_path / "abc.json").write_text("{}")
    called = []
    monkeypatch.setattr(T, "_ytdlp", lambda *a, **k: called.append(a))
    assert T.fetch("abc") is None
    assert called == []


def test_the_default_channel_list_is_handles_not_names():
    """A name can resolve to a copycat channel; a handle cannot."""
    assert T.CHANNELS
    assert all(h.startswith("@") for h in T.CHANNELS), T.CHANNELS
    assert len(set(T.CHANNELS)) == len(T.CHANNELS)


# ---------------------------------------------------- the rate-limit fixes ---

def test_only_real_english_tracks_are_requested():
    """'en.*' also matches every machine translation YouTube offers - en-ar,
    en-bg, en-zh-Hans - so one video became a dozen requests and a whole run
    was rate-limited within a minute. That is what this guards."""
    assert ".*" not in T.SUB_LANGS
    for lang in T.SUB_LANGS.split(","):
        assert lang.startswith("en"), lang
        assert lang.count("-") <= 1, f"{lang} looks like a translation pair"


def test_a_429_is_retried_with_a_growing_wait(monkeypatch):
    calls, naps = [], []
    def run(cmd, **kw):
        calls.append(cmd)
        code = 1 if len(calls) < 3 else 0
        err = "ERROR: HTTP Error 429: Too Many Requests" if code else ""
        return subprocess.CompletedProcess(cmd, code, "", err)
    monkeypatch.setattr(subprocess, "run", run)
    monkeypatch.setattr(T.time, "sleep", lambda s: naps.append(s))
    T._YTDLP = ["yt-dlp"]
    r = T._ytdlp(["--version"])
    assert r.returncode == 0
    assert len(calls) == 3, "gave up instead of waiting the limit out"
    assert naps[1] > naps[0], f"the wait must grow: {naps}"


def test_retries_are_bounded_so_a_run_cannot_hang_forever(monkeypatch):
    """Bounded, and then it stops rather than waiting forever. Without
    cookies it raises with advice; the bound is what is tested here."""
    calls, naps = [], []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw: (
        calls.append(cmd),
        subprocess.CompletedProcess(cmd, 1, "", "HTTP Error 429: Too Many Requests"))[1])
    monkeypatch.setattr(T.time, "sleep", lambda s: naps.append(s))
    T._YTDLP = ["yt-dlp"]
    T.COOKIES_FROM = "chrome"          # so it returns instead of advising
    r = T._ytdlp(["--version"], retries=2)
    assert r.returncode == 1
    assert len(calls) == 3        # the first try plus two retries
    assert len(naps) == 2


def test_an_ordinary_failure_is_not_retried(monkeypatch):
    """Only a 429 means 'slow down'. Retrying a 404 just wastes a minute."""
    calls, naps = [], []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw: (
        calls.append(cmd),
        subprocess.CompletedProcess(cmd, 1, "", "ERROR: HTTP Error 404: Not Found"))[1])
    monkeypatch.setattr(T.time, "sleep", lambda s: naps.append(s))
    T._YTDLP = ["yt-dlp"]
    T._ytdlp(["--version"])
    assert len(calls) == 1 and naps == []


def test_every_run_is_paced(monkeypatch):
    """yt-dlp is told to space its own requests, whatever else happens."""
    seen = []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw: (
        seen.append(list(cmd)), subprocess.CompletedProcess(cmd, 0, "", ""))[1])
    T._YTDLP = ["yt-dlp"]
    T._ytdlp(["--version"])
    assert "--sleep-requests" in seen[0]


# --------------------------------------------------------- browser cookies ---

@pytest.fixture(autouse=True)
def _forget_cookies():
    T.COOKIES_FROM = None
    yield
    T.COOKIES_FROM = None


def test_cookies_are_passed_to_yt_dlp_when_asked_for(monkeypatch):
    seen = []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw: (
        seen.append(list(cmd)), subprocess.CompletedProcess(cmd, 0, "", ""))[1])
    T._YTDLP = ["yt-dlp"]
    T.COOKIES_FROM = "chrome"
    T._ytdlp(["--version"])
    assert "--cookies-from-browser" in seen[0]
    assert seen[0][seen[0].index("--cookies-from-browser") + 1] == "chrome"


def test_no_cookies_are_sent_unless_asked(monkeypatch):
    """Sending someone's account cookies is not a default."""
    seen = []
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw: (
        seen.append(list(cmd)), subprocess.CompletedProcess(cmd, 0, "", ""))[1])
    T._YTDLP = ["yt-dlp"]
    T._ytdlp(["--version"])
    assert "--cookies-from-browser" not in seen[0]


def test_the_module_default_really_is_no_cookies():
    """The test above resets COOKIES_FROM in a fixture, which would hide a
    module that shipped with a browser set. Reload a pristine copy and look
    at what it actually declares."""
    import importlib
    fresh = importlib.reload(importlib.import_module("transcripts"))
    try:
        assert fresh.COOKIES_FROM is None, (
            f"the module ships with cookies set to {fresh.COOKIES_FROM!r}; "
            f"reading someone's browser profile must be asked for, never assumed")
    finally:
        importlib.reload(fresh)


def test_exhausted_retries_without_cookies_say_what_to_do(monkeypatch):
    """Four waits totalling six minutes and still limited is not something to
    report as a bare failure: waiting longer genuinely will not clear it."""
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw:
                        subprocess.CompletedProcess(cmd, 1, "", "HTTP Error 429"))
    monkeypatch.setattr(T.time, "sleep", lambda s: None)
    T._YTDLP = ["yt-dlp"]
    with pytest.raises(T.TranscriptError) as e:
        T._ytdlp(["--version"], retries=2)
    msg = str(e.value)
    assert "--cookies-from-browser" in msg
    assert "your own machine" in msg


def test_exhausted_retries_with_cookies_do_not_repeat_the_advice(monkeypatch):
    """Advising cookies to someone already using them is noise."""
    monkeypatch.setattr(subprocess, "run", lambda cmd, **kw:
                        subprocess.CompletedProcess(cmd, 1, "", "HTTP Error 429"))
    monkeypatch.setattr(T.time, "sleep", lambda s: None)
    T._YTDLP = ["yt-dlp"]
    T.COOKIES_FROM = "firefox"
    r = T._ytdlp(["--version"], retries=1)
    assert r.returncode == 1          # returned, not raised


# ---------------------------------------------------- the study list ---

def _listing(monkeypatch, rows):
    seen = []
    def run(args, **kw):
        seen.append(args)
        return subprocess.CompletedProcess(args, 0, json.dumps({"entries": rows}), "")
    monkeypatch.setattr(T, "_ytdlp", run)
    return seen


def test_the_weakest_leaves_out_new_uploads_shorts_and_unknown_counts(monkeypatch):
    new = [{"id": f"new{i}", "duration": 900, "view_count": 1} for i in range(T.NEWEST_SKIPPED)]
    old = [{"id": "hit", "duration": 900, "view_count": 9_000_000}, {"id": "short", "duration": 40, "view_count": 2},
           {"id": "unknown", "duration": 900, "view_count": None}, {"id": "weak", "duration": 900, "view_count": 50_000}]
    seen = _listing(monkeypatch, new + old)
    assert [v["id"] for v in T.top_videos("@x", 2, weakest=True)] == ["weak", "hit"]
    assert "160" in seen[0]
    assert T.top_videos("@x", 1)[0]["id"] == "hit"          # the default is unchanged


def test_the_shipped_study_list_reads_and_has_no_repeats():
    teach, weak = T.read_study(T.STUDY)
    ids = [v for v, _ in teach]
    assert len(ids) == len(set(ids)) >= 20 and len(weak) >= 5


def test_a_bad_study_line_is_named(tmp_path):
    p = tmp_path / "list.txt"; p.write_text("teach | tooshort | x\n")
    with pytest.raises(T.TranscriptError, match="line 1"):
        T.read_study(p)


def _study(monkeypatch, tmp_path, fetch):
    lst = tmp_path / "list.txt"
    lst.write_text("".join(f"teach | aaaaaaaaaa{i} | video {i}\n" for i in range(6)))
    monkeypatch.setattr(T, "PRIVATE", tmp_path / "private"); monkeypatch.setattr(T, "fetch", fetch)
    return T.main(["research", "--list", str(lst), "--pause", "0"])


def test_research_packs_one_file_and_survives_a_failure(monkeypatch, tmp_path, capsys):
    def fetch(v, *, out_dir, force=False):
        if v.endswith("2"):
            raise T.TranscriptError("private video")
        out_dir.mkdir(parents=True, exist_ok=True); p = out_dir / f"{v}.json"
        p.write_text(json.dumps({"id": v, "has_captions": True, "segments": []})); return p
    assert _study(monkeypatch, tmp_path, fetch) == 0
    rows = [json.loads(x) for x in (tmp_path / "private" / T.PACK).read_text().splitlines()]
    assert len(rows) == 5 and all(r["kind"] == "teach" for r in rows)
    assert "SEND THIS FILE" in capsys.readouterr().out


def test_research_stops_when_youtube_refuses(monkeypatch, tmp_path):
    calls = []
    def fetch(v, **kw):
        calls.append(v); raise T.TranscriptError("Sign in to confirm")
    assert _study(monkeypatch, tmp_path, fetch) == 1
    assert len(calls) == 4


def test_study_files_never_reach_the_public_repository():
    ignored = (T.ROOT / ".gitignore").read_text()
    assert "research/private/" in ignored


def test_a_browser_that_hides_its_cookies_does_not_stop_the_run(monkeypatch, capsys):
    """Chrome on Windows, 26 December 2026: every video failed with a DPAPI error."""
    seen = []
    def run(cmd, **kw):
        seen.append(list(cmd))
        if "--cookies-from-browser" in cmd:
            return subprocess.CompletedProcess(cmd, 1, "", "ERROR: Failed to decrypt with DPAPI. See ...")
        return subprocess.CompletedProcess(cmd, 0, "ok", "")
    T._YTDLP = ["yt-dlp"]
    monkeypatch.setattr(subprocess, "run", run); monkeypatch.setattr(T, "COOKIES_FROM", "chrome")
    assert T._ytdlp(["x"]).stdout == "ok"
    assert T._ytdlp(["y"]).stdout == "ok"
    assert len(seen) == 3 and T.COOKIES_FROM is None         # asked the browser once, not for every video
    assert "carrying on" in capsys.readouterr().out


def test_research_stops_at_once_when_asked_to_slow_down(monkeypatch, tmp_path, capsys):
    calls = []
    def fetch(v, *, out_dir, force=False):
        calls.append(v)
        if len(calls) == 3:
            raise T.RateLimited("later")
        out_dir.mkdir(parents=True, exist_ok=True); p = out_dir / f"{v}.json"
        p.write_text(json.dumps({"id": v, "has_captions": True, "segments": []})); return p
    assert _study(monkeypatch, tmp_path, fetch) == 0
    out = capsys.readouterr().out
    assert len(calls) == 3 and "run the same command again" in out and "2 packed" in out


def test_nothing_fetched_never_says_send(monkeypatch, tmp_path, capsys):
    def fetch(v, **kw):
        raise T.TranscriptError("no")
    assert _study(monkeypatch, tmp_path, fetch) == 1
    assert "SEND THIS FILE" not in capsys.readouterr().out

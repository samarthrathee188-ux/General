#!/usr/bin/env python3
"""Pull competitor transcripts, so scripts are written against evidence.

YouTube refuses transcript requests from datacentre addresses, so this runs on
a home connection, not in the cloud session. It uses yt-dlp, writes one JSON
file per video into research/transcripts/, and never overwrites a file it has
already fetched.

    pip install -U yt-dlp
    python studio/transcripts.py channels                 # the default list
    python studio/transcripts.py channels --per 6         # more per channel
    python studio/transcripts.py one <video-url-or-id>
    python studio/transcripts.py report                   # what is on disk
    python studio/transcripts.py research                 # the study list, packed into one file

`research` reads research/script-study.txt and writes to research/private/,
which git ignores: those are other people's full transcripts and this
repository is public. Send the one packed file instead.

Each file holds the video's id, title, channel, view count, duration, upload
date, and the transcript as timed segments. That is enough to measure where a
hook lands, how long a curiosity gap is held, and how fast the words go.
"""
from __future__ import annotations
import argparse, json, random, re, subprocess, sys, tempfile, time
from datetime import datetime
from itertools import zip_longest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "research" / "transcripts"
STUDY = ROOT / "research" / "script-study.txt"
PRIVATE = ROOT / "research" / "private"
PACK = "varnish-study.txt"
NEWEST_SKIPPED = 12     # a new upload has few views because it is new, not weak

# The channels the films are measured against. Handles, not names, so the
# lookup cannot drift onto a copycat channel with a similar title.
CHANNELS = [
    "@MagnatesMedia", "@fern-tv", "@Jamesjani", "@ColdFusion",
    "@BusinessCasual", "@LogicallyAnswered", "@TheInfographicsShow",
    "@newmoneyyoutube", "@ModernMBA", "@HowMoneyWorks",
]

# Only real English tracks. "en.*" also matches every machine translation
# YouTube offers - en-ar, en-bg, en-zh-Hans and dozens more - so one video
# became a dozen requests and the whole run was rate-limited within a minute.
SUB_LANGS = "en,en-US,en-GB,en-orig"
RETRIES = 4
BACKOFF = 20.0          # seconds before the first retry, doubling after

# Set by --cookies-from-browser. Signed-out requests from a home connection
# get rate limited within a few dozen calls and stay limited for hours, which
# no amount of backoff fixes. Sending the browser's own YouTube cookies makes
# the requests ordinary signed-in ones and the limit mostly goes away.
COOKIES_FROM: str | None = None


class TranscriptError(Exception):
    """Something stopped a fetch that the caller should see, not swallow."""


class RateLimited(TranscriptError):
    """YouTube asked us to stop for a while. More tries now only make it longer."""


def _ytdlp_cmd() -> list[str]:
    """How to invoke yt-dlp on this machine.

    pip installs `yt-dlp.exe` into a per-user Scripts directory that Windows
    often leaves off PATH, and says so in a warning most people scroll past.
    Running it as a module works whatever PATH says, so prefer that and only
    fall back to the executable. Resolved once and remembered.
    """
    global _YTDLP
    if _YTDLP is not None:
        return _YTDLP
    for cmd in ([sys.executable, "-m", "yt_dlp"], ["yt-dlp"]):
        try:
            r = subprocess.run([*cmd, "--version"], capture_output=True,
                               text=True, timeout=60)
        except (FileNotFoundError, subprocess.TimeoutExpired):
            continue
        if r.returncode == 0:
            _YTDLP = cmd
            return cmd
    raise TranscriptError(
        "yt-dlp is not available. Install it into the Python you are running "
        f"this with:\n    {sys.executable} -m pip install -U yt-dlp")


_YTDLP: list[str] | None = None


def _cookies_unreadable(r: subprocess.CompletedProcess) -> bool:
    """The browser would not hand over its cookies. Chrome on Windows encrypts
    them so that no other program can read them (yt-dlp issue 10927)."""
    e = (r.stderr or "").lower()
    return r.returncode != 0 and ("dpapi" in e or "cookies database" in e or "cookie database" in e)


def _rate_limited(r: subprocess.CompletedProcess) -> bool:
    return "429" in (r.stderr or "") or "Too Many Requests" in (r.stderr or "")


def _ytdlp(args: list[str], *, timeout=300, retries=RETRIES) -> subprocess.CompletedProcess:
    """Run yt-dlp, waiting out YouTube's rate limit rather than losing the video.

    A 429 is not a failure, it is a request to slow down. Backing off and
    retrying turns a run that lost half its videos into one that takes longer
    and keeps them.
    """
    global COOKIES_FROM
    cmd = _ytdlp_cmd()
    pace = ["--sleep-requests", "1.0", "--retry-sleep", "http:exp=2:120",
            "--extractor-retries", "3"]
    wait = BACKOFF
    for attempt in range(retries + 1):
        try:
            signed = ["--cookies-from-browser", COOKIES_FROM] if COOKIES_FROM else []
            r = subprocess.run([*cmd, *pace, *signed, *args], capture_output=True,
                               text=True, timeout=timeout)
            if signed and _cookies_unreadable(r):
                print(f"    {COOKIES_FROM} will not share its cookies, so I am carrying on "
                      "without them. That is fine.", flush=True)
                COOKIES_FROM = None
                r = subprocess.run([*cmd, *pace, *args], capture_output=True,
                                   text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            raise TranscriptError(f"yt-dlp timed out after {timeout}s") from None
        if not _rate_limited(r):
            return r
        if attempt == retries:
            if not COOKIES_FROM:
                raise RateLimited(
                    "YouTube is still rate limiting after "
                    f"{retries} waits. Signed-out requests from one address get "
                    "limited for hours. Run the same command again later: it "
                    "skips what it already has.\n"
                    "    Or pass a browser's YouTube cookies:\n"
                    "        --cookies-from-browser firefox   (Chrome on Windows does not share its own)\n"
                    "    That makes these ordinary signed-in requests. It uses your "
                    "own account, so only do it on your own machine, and know that "
                    "heavy automated use of any account can get that account limited.")
            return r
        nap = wait + random.uniform(0, wait * 0.3)
        print(f"    rate limited, waiting {nap:.0f}s "
              f"(attempt {attempt + 1} of {retries})", flush=True)
        time.sleep(nap)
        wait *= 2
    return r


def top_videos(handle: str, n: int, *, weakest=False) -> list[dict]:
    """The channel's most-viewed long videos, or its least-viewed.

    Asks for more than n because Shorts and live replays get filtered out.
    The weakest are taken from further back, leaving out the newest uploads.
    """
    url = f"https://www.youtube.com/{handle}/videos"
    r = _ytdlp(["--flat-playlist", "-J", "--playlist-end", str(160 if weakest else max(n * 6, 40)),
                "--no-warnings", url], timeout=420)
    if r.returncode != 0:
        raise TranscriptError(f"{handle}: {r.stderr.strip().splitlines()[-1] if r.stderr.strip() else 'lookup failed'}")
    try:
        data = json.loads(r.stdout)
    except json.JSONDecodeError:
        raise TranscriptError(f"{handle}: yt-dlp returned no usable JSON") from None
    rows = []
    entries = data.get("entries") or []
    for e in entries[NEWEST_SKIPPED:] if weakest else entries:
        dur = e.get("duration") or 0
        if dur < 300:          # under five minutes is a Short or a trailer
            continue
        rows.append({"id": e.get("id"), "title": e.get("title") or "",
                     "views": e.get("view_count") or 0, "seconds": dur})
    if weakest:            # no view count means unknown, not unwatched
        rows = [r for r in rows if r["views"]]
    rows.sort(key=lambda r: r["views"], reverse=not weakest)
    return rows[:n]


def fetch(video_id: str, *, force=False, out_dir: Path | None = None) -> Path | None:
    """Write one transcript file. Returns the path, or None if it was there."""
    folder = out_dir or OUT
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / f"{video_id}.json"
    if dest.exists() and not force:
        return None
    with tempfile.TemporaryDirectory() as td:
        r = _ytdlp(["--skip-download", "--write-auto-sub", "--write-sub",
                    "--sub-lang", SUB_LANGS, "--sub-format", "json3",
                    "--write-info-json", "--no-warnings",
                    "-o", str(Path(td) / "%(id)s.%(ext)s"),
                    f"https://www.youtube.com/watch?v={video_id}"], timeout=300)
        files = list(Path(td).iterdir())
        info = next((p for p in files if p.name.endswith(".info.json")), None)
        subs = [p for p in files if p.suffix == ".json3"]
        if info is None:
            tail = (r.stderr or "").strip().splitlines()
            raise TranscriptError(f"{video_id}: {tail[-1] if tail else 'no metadata returned'}")
        meta = json.loads(info.read_text(encoding="utf-8"))
        segments = []
        if subs:
            j = json.loads(subs[0].read_text(encoding="utf-8"))
            for ev in j.get("events", []):
                txt = "".join(s.get("utf8", "") for s in ev.get("segs", []))
                txt = re.sub(r"\s+", " ", txt).strip()
                if txt:
                    segments.append({"t": round(ev.get("tStartMs", 0) / 1000.0, 2),
                                     "text": txt})
        out = {
            "id": video_id,
            "title": meta.get("title", ""),
            "channel": meta.get("uploader", ""),
            "channel_id": meta.get("channel_id", ""),
            "views": meta.get("view_count"),
            "seconds": meta.get("duration"),
            "upload_date": meta.get("upload_date", ""),
            "fetched": datetime.now().astimezone().isoformat(timespec="seconds"),
            "has_captions": bool(segments),
            "words": sum(len(s["text"].split()) for s in segments),
            "segments": segments,
        }
        dest.write_text(json.dumps(out, ensure_ascii=False, indent=1),
                        encoding="utf-8")
    return dest


def cmd_channels(a) -> int:
    handles = a.handles or CHANNELS
    wrote = skipped = failed = 0
    for h in handles:
        print(f"\n{h}")
        try:
            vids = top_videos(h, a.per)
        except TranscriptError as e:
            print(f"  ! {e}"); failed += 1; continue
        if not vids:
            print("  ! no long-form videos found"); failed += 1; continue
        for i, v in enumerate(vids):
            if i:
                time.sleep(a.pause)
            try:
                p = fetch(v["id"], force=a.force)
            except TranscriptError as e:
                print(f"  ! {e}"); failed += 1; continue
            if p is None:
                print(f"  - have   {v['views']:>12,}  {v['title'][:62]}")
                skipped += 1
            else:
                print(f"  + got    {v['views']:>12,}  {v['title'][:62]}")
                wrote += 1
    print(f"\n{wrote} fetched, {skipped} already here, {failed} failed")
    print(f"written to {OUT}")
    return 0 if wrote or skipped else 1


def cmd_one(a) -> int:
    vid = a.video.strip()
    m = re.search(r"(?:v=|youtu\.be/|shorts/)([A-Za-z0-9_-]{11})", vid)
    vid = m.group(1) if m else vid
    try:
        p = fetch(vid, force=a.force)
    except TranscriptError as e:
        print(f"transcripts: {e}", file=sys.stderr); return 1
    print("already here" if p is None else f"written to {p}")
    return 0


def read_study(path: Path) -> tuple[list[tuple[str, str]], list[tuple[str, int]]]:
    """The study list: (video id, label) to learn from, (handle, count) to compare."""
    teach, weak = [], []
    for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = [x.strip() for x in line.split("|", 2)]
        if len(parts) == 3 and parts[0] == "teach" and re.fullmatch(r"[\w-]{11}", parts[1]):
            teach.append((parts[1], parts[2]))
        elif len(parts) == 3 and parts[0] == "weak" and parts[1].startswith("@") and parts[2].isdigit():
            weak.append((parts[1], int(parts[2])))
        else:
            raise TranscriptError(f"{path.name} line {no} is not a teach or weak line: {line}")
    return teach, weak


def pack(folder: Path) -> tuple[Path, int, int]:
    """Everything fetched for study, one video per line, in one file to send."""
    lines, empty = [], 0
    for kind in ("teach", "weak"):
        for f in sorted((folder / kind).glob("*.json")):
            d = json.loads(f.read_text(encoding="utf-8"))
            empty += not d.get("has_captions")
            lines.append(json.dumps({"kind": kind, **d}, ensure_ascii=False, separators=(",", ":")))
    dest = folder / PACK
    dest.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return dest, len(lines), empty


def cmd_research(a) -> int:
    teach, weak = read_study(Path(a.list) if a.list else STUDY)
    jobs = [("teach", v, label) for v, label in teach]
    failed, wrote, streak, limited = [], 0, 0, False
    print(f"{len(teach)} videos to learn from, and the weakest of {len(weak)} channels. "
          "Safe to stop and run again.\n", flush=True)
    for handle, n in weak:
        try:
            found = top_videos(handle, n, weakest=True)
            jobs += [("weak", v["id"], f"{handle}: {v['title']} ({v['views']:,} views)") for v in found]
            if not found:
                failed.append(f"{handle}: no long videos found")
        except RateLimited:
            limited = True; break
        except TranscriptError as e:
            failed.append(str(e).splitlines()[0]); print(f"  ! {failed[-1][:150]}", flush=True)
    # one of each in turn, so that a run cut short still brings back both kinds
    kinds = [[j for j in jobs if j[0] == k] for k in ("weak", "teach")]
    jobs = [j for pair in zip_longest(*kinds) for j in pair if j]
    for i, (kind, vid, label) in enumerate([] if limited else jobs, 1):
        try:
            p = fetch(vid, out_dir=PRIVATE / kind)
        except RateLimited:
            limited = True; break
        except TranscriptError as e:
            print(f"  {i:>2}/{len(jobs)} FAILED  {label[:70]}\n           {str(e).splitlines()[0][:150]}", flush=True)
            failed.append(label); streak += 1
            if streak == 4:
                print("\nFour failures in a row, so I stopped. Send a picture of this window.")
                break
            continue
        streak = 0
        print(f"  {i:>2}/{len(jobs)} {'have  ' if p is None else 'got   '}  {label[:70]}", flush=True)
        if p is not None:
            wrote += 1
            time.sleep(a.pause)
    if limited:
        print("\nYouTube asked for a break. Nothing is lost: run the same command again in a few hours "
              "and it carries on from here.")
    PRIVATE.mkdir(parents=True, exist_ok=True)
    dest, n, empty = pack(PRIVATE)
    print(f"\n{wrote} new, {len(failed)} failed, {n} packed" + (f" ({empty} have no captions)" if empty else ""))
    print(f"SEND THIS FILE: {dest}" if n else "Nothing to send yet.")
    return 0 if n else 1


def cmd_report(a) -> int:
    files = sorted(OUT.glob("*.json")) if OUT.is_dir() else []
    if not files:
        print("no transcripts yet; run:  python studio/transcripts.py channels")
        return 1
    by_channel: dict[str, list[dict]] = {}
    for f in files:
        d = json.loads(f.read_text(encoding="utf-8"))
        by_channel.setdefault(d.get("channel", "?"), []).append(d)
    total_words = 0
    for ch in sorted(by_channel):
        rows = sorted(by_channel[ch], key=lambda d: d.get("views") or 0, reverse=True)
        print(f"\n{ch}  ({len(rows)})")
        for d in rows:
            total_words += d.get("words") or 0
            wpm = (d["words"] / (d["seconds"] / 60)) if d.get("seconds") else 0
            flag = "" if d.get("has_captions") else "   NO CAPTIONS"
            print(f"  {(d.get('views') or 0):>12,}  {(d.get('seconds') or 0)//60:>3}m  "
                  f"{wpm:>5.0f} wpm  {d.get('title','')[:58]}{flag}")
    print(f"\n{len(files)} videos, {total_words:,} words of transcript")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("channels", help="top videos of each channel")
    c.add_argument("handles", nargs="*", help="@handles; default is the measured list")
    c.add_argument("--per", type=int, default=5, help="videos per channel (default 5)")
    c.add_argument("--force", action="store_true", help="refetch files already here")
    c.add_argument("--pause", type=float, default=3.0,
                   help="seconds between videos; raise it if you still see 429s")
    c.add_argument("--cookies-from-browser", default=None, dest="cookies",
                   metavar="BROWSER",
                   help="chrome, firefox, edge or brave: send that browser's "
                        "YouTube cookies, which clears most rate limiting")
    c.set_defaults(fn=cmd_channels)
    o = sub.add_parser("one", help="a single video")
    o.add_argument("video"); o.add_argument("--force", action="store_true")
    o.add_argument("--cookies-from-browser", default=None, dest="cookies",
                   metavar="BROWSER")
    o.set_defaults(fn=cmd_one)
    s = sub.add_parser("research", help="fetch the study list and pack it into one file to send")
    s.add_argument("--list", default=None, help="another list; default research/script-study.txt")
    s.add_argument("--pause", type=float, default=3.0)
    s.add_argument("--cookies-from-browser", default=None, dest="cookies", metavar="BROWSER")
    s.set_defaults(fn=cmd_research)
    r = sub.add_parser("report", help="what is on disk")
    r.set_defaults(fn=cmd_report)
    a = ap.parse_args(argv)
    global COOKIES_FROM
    COOKIES_FROM = getattr(a, "cookies", None)
    try:
        return a.fn(a)
    except TranscriptError as e:
        print(f"transcripts: {e}", file=sys.stderr); return 1


if __name__ == "__main__":
    raise SystemExit(main())

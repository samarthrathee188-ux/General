"""Thin yt-dlp wrapper for reading public YouTube metadata.

No API key and no quota: yt-dlp reads the same pages a browser does. The
trade is that we are a guest on someone's servers, so every call here is
rate-limited and capped by default.

Two levels of detail:
  * flat  - one request for a whole listing. title, duration, views. fast.
  * full  - one request per video. adds upload_date, likes, comments, tags.
            roughly 3s per video, so it is always opt-in and capped.
"""

from __future__ import annotations

import json
import subprocess
import time
from dataclasses import dataclass, field
from pathlib import Path


class FetchError(RuntimeError):
    pass


def _ytdlp_bin() -> str:
    return "yt-dlp"


def _run(args: list[str], timeout: int = 300) -> dict:
    cmd = [_ytdlp_bin(), "--ignore-config", "--no-warnings", "-J", *args]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if res.returncode != 0 or not res.stdout.strip():
        raise FetchError(
            f"yt-dlp failed ({res.returncode})\n"
            f"{' '.join(cmd[:6])}...\n{res.stderr.strip()[-900:]}"
        )
    return json.loads(res.stdout)


@dataclass
class Video:
    id: str
    title: str
    duration: float | None = None
    view_count: int | None = None
    channel: str | None = None
    channel_id: str | None = None
    upload_date: str | None = None     # YYYYMMDD
    like_count: int | None = None
    comment_count: int | None = None
    tags: list[str] = field(default_factory=list)
    url: str | None = None

    @property
    def minutes(self) -> float | None:
        return None if self.duration is None else self.duration / 60.0


@dataclass
class Channel:
    name: str
    channel_id: str
    subscribers: int | None
    url: str
    description: str = ""
    videos: list[Video] = field(default_factory=list)


def _video_from(e: dict) -> Video:
    return Video(
        id=e.get("id") or "",
        title=e.get("title") or "",
        duration=e.get("duration"),
        view_count=e.get("view_count"),
        channel=e.get("channel") or e.get("uploader"),
        channel_id=e.get("channel_id"),
        upload_date=e.get("upload_date"),
        like_count=e.get("like_count"),
        comment_count=e.get("comment_count"),
        tags=e.get("tags") or [],
        url=e.get("url") or (f"https://www.youtube.com/watch?v={e.get('id')}" if e.get("id") else None),
    )


def search(query: str, limit: int = 20) -> list[Video]:
    """Search YouTube. One request regardless of limit."""
    limit = max(1, min(limit, 50))
    data = _run(["--flat-playlist", f"ytsearch{limit}:{query}"])
    return [_video_from(e) for e in data.get("entries") or [] if e]


def channel_listing(url: str, limit: int = 60) -> Channel:
    """List a channel's uploads, newest first. One request."""
    url = normalise_channel_url(url)
    limit = max(1, min(limit, 400))
    data = _run(["--flat-playlist", "--playlist-end", str(limit), url], timeout=420)
    return Channel(
        name=data.get("channel") or data.get("uploader") or data.get("title") or "?",
        channel_id=data.get("channel_id") or "",
        subscribers=data.get("channel_follower_count"),
        url=data.get("channel_url") or url,
        description=data.get("description") or "",
        videos=[_video_from(e) for e in data.get("entries") or [] if e],
    )


@dataclass
class HydrateStats:
    attempted: int = 0
    succeeded: int = 0
    blocked: int = 0        # YouTube's "confirm you're not a bot" check
    failed: int = 0
    subscribers: int | None = None

    @property
    def ok(self) -> bool:
        return self.attempted == 0 or self.succeeded >= max(2, self.attempted // 2)

    def summary(self) -> str:
        if not self.attempted:
            return "no per-video lookups requested"
        s = f"{self.succeeded}/{self.attempted} per-video lookups succeeded"
        if self.blocked:
            s += (f"; {self.blocked} refused by YouTube's bot check "
                  f"(common from a datacenter/VPN IP, rare from home broadband)")
        if self.failed:
            s += f"; {self.failed} other failures"
        return s


_BOT_CHECK = "confirm you’re not a bot"
_BOT_CHECK_ASCII = "confirm you're not a bot"


def hydrate(
    videos: list[Video],
    limit: int = 12,
    sleep: float = 1.2,
    retries: int = 1,
) -> tuple[list[Video], HydrateStats]:
    """Fetch upload_date/likes/subs for a sample. One request per video.

    Slow (~3s each) and not always permitted: YouTube rate-limits per-video
    lookups and will refuse some outright. Failures are counted and reported
    rather than silently returning empty fields, because a missing date is
    otherwise indistinguishable from a channel with no dates.
    """
    out: list[Video] = []
    st = HydrateStats()

    for v in videos[: max(0, min(limit, 40))]:
        st.attempted += 1
        data = None
        for attempt in range(retries + 1):
            try:
                data = _run([f"https://www.youtube.com/watch?v={v.id}"], timeout=120)
                break
            except FetchError as exc:
                msg = str(exc)
                if _BOT_CHECK in msg or _BOT_CHECK_ASCII in msg:
                    if attempt < retries:
                        time.sleep(sleep * 3)
                        continue
                    st.blocked += 1
                else:
                    if attempt < retries:
                        time.sleep(sleep * 2)
                        continue
                    st.failed += 1
            except (subprocess.TimeoutExpired, json.JSONDecodeError):
                if attempt < retries:
                    continue
                st.failed += 1
            break

        if data is None:
            out.append(v)
            time.sleep(sleep)
            continue

        st.succeeded += 1
        merged = _video_from(data)
        merged.view_count = data.get("view_count") or v.view_count
        merged.duration = data.get("duration") or v.duration
        # Channel listings omit the subscriber count surprisingly often;
        # any single video page carries it.
        if st.subscribers is None and data.get("channel_follower_count"):
            st.subscribers = data["channel_follower_count"]
        out.append(merged)
        time.sleep(sleep)

    return out + videos[len(out):], st


def normalise_channel_url(url: str) -> str:
    """Accept @handle, bare name, channel URL, or a /videos URL."""
    u = url.strip()
    if not u.startswith("http"):
        u = f"https://www.youtube.com/{u if u.startswith('@') else '@' + u}"
    u = u.rstrip("/")
    for tab in ("/videos", "/shorts", "/streams", "/featured", "/about"):
        if u.endswith(tab):
            u = u[: -len(tab)]
            break
    return u + "/videos"


def download_thumbnail(video_id: str, dest: Path) -> Path | None:
    """Grab a video's thumbnail straight from the CDN, for pattern study."""
    import urllib.request

    dest.parent.mkdir(parents=True, exist_ok=True)
    for name in ("maxresdefault", "hqdefault"):
        url = f"https://i.ytimg.com/vi/{video_id}/{name}.jpg"
        try:
            with urllib.request.urlopen(url, timeout=25) as r:
                if r.status == 200:
                    data = r.read()
                    if len(data) > 2000:
                        dest.write_bytes(data)
                        return dest
        except Exception:
            continue
    return None

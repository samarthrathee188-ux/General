"""ytscout - read public YouTube metadata and judge whether a niche is winnable.

No API key: yt-dlp reads the same pages a browser does.
"""

from .analyse import ChannelReport, opportunity_score, report, watch_hours_needed
from .fetch import (
    Channel,
    FetchError,
    HydrateStats,
    Video,
    channel_listing,
    download_thumbnail,
    hydrate,
    normalise_channel_url,
    search,
)

__all__ = [
    "Channel",
    "ChannelReport",
    "FetchError",
    "HydrateStats",
    "Video",
    "channel_listing",
    "download_thumbnail",
    "hydrate",
    "normalise_channel_url",
    "opportunity_score",
    "report",
    "search",
    "watch_hours_needed",
]

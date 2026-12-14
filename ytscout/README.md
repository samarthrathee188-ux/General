# ytscout

Read public YouTube metadata and judge whether a niche is winnable.
**No API key, no quota, no cost** — `yt-dlp` reads the same pages a browser does.

## Install

```bash
pip install yt-dlp pytest
python -m pytest tests/ -q
```

## Use

```bash
python scout.py search  "how roman concrete was made" --limit 20
python scout.py niche   "roman engineering" "lost technology" --top 15
python scout.py channel @SomeChannel --sample 60 --dates 12
python scout.py thumbs  @SomeChannel --top 9
python scout.py maths   --views 40000 --minutes 18
```

## What the metrics mean

| Metric | Reading |
|---|---|
| views per subscriber | >1.0 = algorithm-driven, enterable. <0.3 = old channel coasting. |
| outlier ratio (p90/median) | high = format and topic decide outcomes. You want high. |
| months active | a young channel winning now proves the opening is current. |
| uploads/month | >20 is a team. Don't pick that fight. |
| median length | feeds the 8,000-watch-hour arithmetic (`maths`). |

`opportunity_score` ranks candidates and prints its reasons. It is a
shortlist for you to read, not a verdict — it cannot tell you whether a
topic is interesting.

## The trap in search results

`search` returns a topic's **best** videos, not its typical ones. Measured
14 Dec 2026, searching "how stock prices move":

| Channel | Views on the video that ranked | That channel's median over 30 videos |
|---|---|---|
| Lumovest | 1,256,723 | **3,600** |
| Concerning Reality | 2,613,161 | **994** |

Both produced a million-view video. Both typically get four figures or
fewer. A niche can look healthy in search and still be a lottery.

**So never judge a niche from search medians alone.** Run `channel` on the
channels the search surfaced and read *their* medians. That is the number
you would be signing up to match.

## Speed and limits

- `search` and `channel` listings: one request each, ~1–10s.
- `--dates` costs one request *per video* (~3s) and is capped at 40.
- **YouTube's bot check refuses per-video lookups from datacenter and VPN
  IPs.** Measured 0/6 succeeding from a cloud container; home broadband is
  normally fine. Failures are counted and reported, never hidden — a missing
  date is otherwise indistinguishable from a channel that has none.

Be a good guest: the defaults are rate-limited and capped. Don't remove that.

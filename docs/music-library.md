# Music library

Same rule as `images/LICENCES.md`: a track is listed here when it has been
downloaded, and each entry carries source URL, licence and date. A file with
no line here does not go in a film.

## Tracks

**None yet.** No track has been downloaded.

When this was built (2026-12-18) the build container could not reach any music
host: archive.org, freemusicarchive.org, incompetech.com, opengameart.org,
pixabay.com, commons.wikimedia.org and musopen.org all failed at the network
proxy (HTTP 403, host not allowed). `bed()` was therefore built and tested
against ffmpeg-synthesised audio only. Nothing below has been verified.

## Candidate sources (unchecked, to be fetched from the owner's own machine)

For each candidate, open the track's own page and record the licence shown
there on the day. A site-wide claim is not enough.

| Source | What to check before using |
|---|---|
| Free Music Archive (freemusicarchive.org), filter to CC0 | The licence on the individual track page is CC0, not CC-BY or CC-BY-NC. |
| Internet Archive (archive.org), CC0 / public-domain audio collections | The item's licence field says CC0 or Public Domain Mark; uploaders are not always the rights holder. |
| OpenGameArt.org, CC0 audio filter | Licence on the asset page; many entries there are CC-BY or GPL and must be skipped. |
| Wikimedia Commons, public-domain or CC0 audio | The file's own licence template; confirm the performance as well as the composition. |
| Kevin MacLeod / incompetech.com | Mostly CC-BY (attribution required), not CC0. Usable only if the credit goes in every upload description. Check the track page. |
| Pixabay Music | Pixabay's own content licence, not CC0. Read the current terms and check it allows monetised YouTube use. |

Look for: ambient or slow instrumental, no vocals, no strong beat, at least
60 seconds so the loop point is rare (the bed is looped to fill the film).

## Entry format

```
- file: music/<name>.wav
  title:
  artist:
  source_url:
  licence:          # exactly as the track page states it
  licence_url:
  retrieved: YYYY-MM-DD
  attribution_required: yes/no
```

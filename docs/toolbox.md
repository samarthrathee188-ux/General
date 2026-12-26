# Toolbox: everything a new session or a new laptop needs

Read this when a tool, skill or file seems to be missing. What we are doing right now is in `STATUS.md`.

## Get working again

| Where | Do this |
|---|---|
| New cloud session | `bash tools/setup-studio.sh` (measured: 16 s from an empty folder, 25 December 2026) |
| Windows laptop, once | `git clone https://github.com/samarthrathee188-ux/General.git`, then in that folder `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and `.\tools\setup-studio.ps1`. **Not yet run on Windows** |
| Windows laptop, after that | `git pull`, then start `claude` in the folder. Skills, the agent and `CLAUDE.md` load by themselves |
| Branch | `main` has everything. A plain `git clone` is enough |

The installers put big files in `~/varnish` (Windows: `C:\Users\<you>\varnish`), never in git.

## Skills kept in this repository (`.claude/skills/`)

They load in every session, cloud or laptop. The five outside packs are MIT and each folder keeps its LICENSE. **Our own rules win over all of them**:
no invented facts, no "you won't believe", nothing spoken without a source id.

| Skill | From | Use it for |
|---|---|---|
| `varnish-film` | ours | The order of work for a film |
| `director` | the owner | Directing a short film: movement, light, camera, sound |
| `yt-script`, `yt-retention`, `yt-package` | Jakeschincariol/youtube-agent-skill @ a2feb21 | Scoring hooks (`hookscore.py`), reading a retention export (`retention.py`), checking a title with its thumbnail (`title.py`) |
| `storytelling`, `viral-hooks` | artemnovitckii/content-skills @ 1c6e909 | "But" and "so" between beats; the four ways a hook fails |
| `spoken-script` | ThomasPraun/spoken-script | Writing for the ear; `script_stats.py` |
| `creating-story-foundations`, `revising-stories` | jackterror/writers-room-story-engine @ f146ab0 | Finding what is really wrong with a story, in the right order |
| `humanizer` | blader/humanizer @ 772ddef | Taking the AI sound out of a script |
| `varnish-script` | ours | **The script room.** Topic, facts, plan, script, judge, in that order, one file handed to the next |
| agents `topic-scout`, `story-researcher`, `story-architect`, `script-writer`, `script-judge` | ours (`.claude/agents/`) | The five specialists of the script room |
| agent `prompt-director` | ours (`.claude/agents/`) | The production prompt, once per film, after the judge says SHIP |

`hookscore.py` says of itself that it hardly separates a creator's hits from their misses. Use it to catch a bad hook, never to prove a good one.

Not copied: ToggleOps' `youtube-script-writer`. Its terms are "for this job only"; load it again with the ToggleOps connector.

## Tools

| Tool | Version | Where |
|---|---|---|
| Kokoro-82M, voice `am_fenrir` | kokoro-onnx 0.6.1, model v1.0 | `~/varnish/voices`, checked by SHA-256 in the installer |
| three.js | 0.170.0 | `studio/scene3d/package.json` |
| Playwright and Chromium | 1.63.0 | Draws the frames. Already in cloud sessions |
| ffmpeg | 6.1.1 here | Joins, masters |
| Fonts Anton, Archivo Black (OFL) | 5.3.1 | npm, for thumbnails |
| Voice, sound and thumbnails for any film | ours | `studio/scene3d/film/voice.py` (takes the script as its first argument), `synth.py`, `scripts/<slug>/film/score.py`, `thumbnails/th.html` with `shot.js` |
| Library of Congress newspaper search | ours | `research/evening_star.py` |
| Topic scoring; films beating their own channel | ours | `ytscout/topics.py --score`; `ytscout/outliers.py` with `outlier-seeds.txt` |
| Script checker | ours | `studio/scriptcheck.py` (format: `.claude/skills/varnish-script/format.md`) |
| Directed voice: stress, pauses, tones | ours, needs `onnx` | `studio/scene3d/film/delivery.py`, used by `voice.py` |

## Connectors

These belong to the owner's Claude account, not to this repository, so each place has to be connected once: vidIQ (150 credits a month, next refill 21 January
2027), ToggleOps (free tier), Canva, Google Drive. The YouTube channel has been connected to vidIQ
since 25 December 2026 (channel `UChHgarZXE7gWLTFcDqoihIg`). `vidiq_channel_analytics` with report `audience_retention` reads the curve for 5 credits; on day one YouTube had no data yet.

## Not in git, and how to get it back

| What | How |
|---|---|
| Finished films and rendered pieces | Rebuild with `render_all.sh`. The owner has SALTED in `D:\` |
| Narration audio, `timing.json` | `scripts/<slug>/film/voice.py` |
| Voice model, `node_modules`, Python environment | The installers above |
| Newspaper page scans | Addresses are in each `sources.md` |

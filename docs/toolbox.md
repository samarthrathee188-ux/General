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
| `varnish-film` | ours | **The whole loop,** seventeen steps from topic to what viewers taught us. Say "next film" |
| `director` | the owner | Directing a short film: movement, light, camera, sound |
| `yt-script`, `yt-retention`, `yt-package` | Jakeschincariol/youtube-agent-skill @ a2feb21 | Scoring hooks (`hookscore.py`), reading a retention export (`retention.py`), checking a title with its thumbnail (`title.py`) |
| `storytelling`, `viral-hooks` | artemnovitckii/content-skills @ 1c6e909 | "But" and "so" between beats; the four ways a hook fails |
| `spoken-script` | ThomasPraun/spoken-script | Writing for the ear; `script_stats.py` |
| `creating-story-foundations`, `revising-stories` | jackterror/writers-room-story-engine @ f146ab0 | Finding what is really wrong with a story, in the right order |
| `humanizer` | blader/humanizer @ 772ddef | Taking the AI sound out of a script |
| `varnish-script` | ours | **The script room.** Topic, facts, plan, script, judge, in that order, one file handed to the next |
| `beta-reader-panel`, `developmental-editor`, `line-editor` | Calliope-Editor/writing-skills @ 2fad031 | Blind viewers; the shape of a story; weak lines |
| `made-to-stick`, `contagious` | wondelai/skills @ 5702729 | One idea, made concrete; what people pass on |
| `copy-editing` | coreyhaines31/marketingskills @ 52e78c7 | One editing pass, one job |
| `ai-slop-detector` | FeedHive/ai-slop-detector @ 95d5507 | 120 patterns that read as machine-made. The spoken ones are also in `studio/scriptcheck.py` |
| `varnish-vidiq` | ours, 2 January 2027 | Which vidIQ call at which step, what it costs, what it is worth, and the A/B/C set |
| agents `topic-scout`, `story-researcher`, `story-architect`, `script-writer`, `fact-checker`, `cold-viewer`, `script-judge` | ours (`.claude/agents/`) | The script room. Each one's `skills:` line loads its skills in full when it starts |
| `blender-pbr-materials`, `blender-lighting-lookdev` | EL4CTEO/blender-skills @ d26a132, without its scripts | Measured values for real materials; how to light and judge them |
| `animation-principles`, `shot-composition` | iart-ai/motion-design-skills @ 1af5229 | Timing, easing, weight; framing and depth |
| `object-reasoning` | viettranx/3dviz-pro-max @ d077e0e, two of its guides | Every object is its own design problem |
| agent `visual-director` | ours (`.claude/agents/`) | What the viewer sees, object by object; judges stills |
| `thumbnail-design` | ArnavPuri/designskills, MIT, 27 December 2026 | Thumbnail layouts; our rulebook wins where they differ |
| `film-sound`, `film-build`, `film-review` | ours, 27 December 2026 | The rules of the sound, the build and the first screening |
| `lean-analytics` | wondelai/skills @ 5702729 | One number that matters, a line drawn before the result |
| agents `sound-director`, `film-builder`, `film-critic`, `channel-analyst` | ours (`.claude/agents/`) | Sound; making the film; watching it cold; learning from its viewers |
| agent `package-architect` | ours (`.claude/agents/`) | Title and thumbnail as one thing, against the real shelf |
| agent `showrunner` | ours (`.claude/agents/`) | Runs the whole loop. On a laptop: `claude --agent showrunner` |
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
| The gate; what our films taught us; a finished film measured | ours | `studio/storygate.py`; `studio/lessons.py` with `research/lessons.json`; `studio/filmcheck.py`; `studio/silent.py`, the test with the sound off |
| Library of Congress newspaper search | ours | `research/evening_star.py` |
| Topic scoring; films beating their own channel | ours | `ytscout/topics.py --score`; `ytscout/outliers.py` with `outlier-seeds.txt` |
| How, what if and why explainers that won in the last month | ours | `ytscout/month.py` with `month-seeds.txt` |
| Cutaways, exploded views, labels that follow a part: 133 worked examples in three.js | doorlessai/explainer-video @ ec2b640, MIT | `~/varnish/explainer-video`, put there by the installer. Read `styles/INDEX.md`, then one style's `STYLE.md` and `demo/index.html`. Test: `CHROME_PATH=/opt/pw-browsers/chromium node core/render/render-video.mjs machine-cutaway-3d --fps 24 --duration 3 --out cut.mp4` |
| The words for pictures, and what our renderer does with each | ours | `studio/visual_words.json`, `python studio/shotcheck.py --words` |
| Is every object designed? Does a still look like a film? | ours | `studio/shotcheck.py`; `studio/framecheck.py` |
| Contact shadows, light shafts, motion blur, wet floors | ours | `ao`, `rays`, `shutter` in `studio/scene3d/film/stage.js`; `wet.js` |
| People sculpted in one skin: hands, heads, cloth, hair, candles | ours | `studio/scene3d/film/`: `clay.js` (soft shapes that melt into one surface), `palm.js`, `face1818.js`, `folk1818.js` |
| Bodies that move: bones of fixed length, planted hands and feet, cloth that crumples at a joint and goes flat where it is pulled | ours; the folds after Müller and Chentanez, *Wrinkle Meshes* (2010) | `rig.js`: `track`, `solve`, `skin`. A man costs .05 to .15 s a frame |
| Hands that pinch, open, shut and are pressed by what they hold; heads that look about, blink and talk | ours | `fingers.js`: `skinHand`, `pinch`; `live.js`: `liveHead`. Shapes of the mouth from the narrator's words: `scripts/06-pyramid-door/film/mouth.py` |
| Jumps in the finished picture, which `--probe` cannot see in a carried skin or a shadow | ours | `python studio/jumps.py clip.mp4 <first second>` |
| Open sea, sky, splashes and blasts | ours, after Tessendorf's published method | `studio/scene3d/film/water.js`: `openSea`, `heaven`, `burst`; used in `blast.js` |
| Thumbnails: the real shelf, outliers, legibility, a feed with ours hidden in it | ours | `studio/thumbcheck.py`; words are set with `studio/packaging/lay.js`; fonts in `studio/fonts/` (OFL) |
| The gatekeeper | ours | `studio/storygate.py`: what is done, what is missing, who is next |
| Script checker | ours | `studio/scriptcheck.py` (format: `.claude/skills/varnish-script/format.md`) |
| Directed voice: stress, pauses, tones, whole passages | ours, needs `onnx` | `studio/scene3d/film/delivery.py`, used by `voice.py` |
| Table read: a whole script spoken before anything is drawn | ours | `studio/tableread.py` |
| The listener: which lines came out wrong | ours, needs `faster-whisper` | `studio/voicecheck.py` |

## Connectors

These belong to the owner's Claude account, not to this repository, so each place has to be connected once: vidIQ (**2,000 credits a month** since 2 January 2027, next refill 2 February; use it through `.claude/skills/varnish-vidiq/`), ToggleOps (free tier), Canva, Google Drive. The YouTube channel has been connected to vidIQ
since 25 December 2026 (channel `UChHgarZXE7gWLTFcDqoihIg`). `vidiq_channel_analytics` with report `audience_retention` reads the curve for 5 credits; on day one YouTube had no data yet.

## Not in git, and how to get it back

| What | How |
|---|---|
| Finished films and rendered pieces | Rebuild with `render_all.sh`. The owner has SALTED in `D:\` |
| Narration audio, `timing.json` | `scripts/<slug>/film/voice.py` |
| Voice model, `node_modules`, Python environment | The installers above |
| Newspaper page scans | Addresses are in each `sources.md` |

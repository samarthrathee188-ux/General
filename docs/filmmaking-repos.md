# GitHub survey: tools and rules that make an agent a filmmaker

**Searched 20 December 2026.** Every repository below was found through
GitHub's own search API, and every licence was read from the repository's own
`LICENSE` file or its README — not from the search index, which was wrong in
one case that mattered.

---

## The finding that changes things

The best of these are not renderers. **They are rule sets** — laws an agent
can check against its own output. That matters because our renderer is already
faster than theirs: Pillow at 0.31 s per second of video, parallax at 0.37,
against roughly 6.6 for anything that goes through a browser.

**We did not have a rendering problem. We had a direction problem.** The laws
are portable; the engines are not worth swapping.

---

## Ranked, with licences read

| Repo | Stars | Licence | Usable for a monetised channel? |
|---|---|---|---|
| [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) | 3,872 | **MIT** | **Yes** |
| [feitangyuan/onetake](https://github.com/feitangyuan/onetake) | 5,282 | PolyForm **Noncommercial** | **No**, free. $79 one-time commercial licence exists |
| [Phantom-Con-Artist/unparalleled-motion-design](https://github.com/Phantom-Con-Artist/unparalleled-motion-design) | 111 | MIT | Yes, but alpha and Remotion-based |
| [motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas) | 21,417 | MIT | Yes. Last push 2 Jul 2026 |
| [3b1b/manim](https://github.com/3b1b/manim) | 97,932 | MIT | Yes |
| [academa-labs/manimgx](https://github.com/academa-labs/manimgx) | 3,121 | MIT | Yes. "The animation engine for agents" |
| [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill) | 1,906 | MIT | Yes, but Remotion was benchmarked and rejected |
| [Mort1d/motion-graphics-skills](https://github.com/Mort1d/motion-graphics-skills) | 94 | MIT | Yes |
| [krisyangdev/motionboard](https://github.com/krisyangdev/motionboard) | 86 | MIT | Yes |
| [kiselas/every-frame-is-code](https://github.com/kiselas/every-frame-is-code) | 146 | MIT | Yes |
| [imMamdouhaboammar/motion-graphics-skills](https://github.com/imMamdouhaboammar/motion-graphics-skills) | 96 | **PROPRIETARY, all rights reserved** | **No** |

**Two licence traps caught by reading the files.** GitHub's search index
reported `imMamdouhaboammar/motion-graphics-skills` as "NOASSERTION"; its
`LICENSE` opens *"PROPRIETARY AND CONFIDENTIAL LICENSE (ALL RIGHTS
RESERVED)"*. And `onetake`, the second-largest repository here, is PolyForm
Noncommercial — the same shape of problem as VoiceStudio, except that unlike
VoiceStudio it sells a commercial licence for $79 one time.

---

## bang-motion, read in full

MIT, 3,872 stars, version 1.19.0, by Bang Tutorial. Cloned and read.

**It is an Agent Skill, not a library.** `SKILL.md` plus eight reference
documents, 3,401 lines in all. The deliverable it produces is a single
`index.html` driven by GSAP, optionally Three.js, exported frame-by-frame to
MP4 through puppeteer and ffmpeg. **The whole skill is written in Indonesian**,
which is no obstacle to reading it but is worth knowing before anyone else
opens it.

### What it says about films exactly like ours

`references/anti-ppt.md` carries a table headed "common failure patterns in
explainers". It describes a thirty-second history explainer in six scenes.
Translated:

| What was built | Why it is a slideshow | What it should have been |
|---|---|---|
| Six `<section class="scene">`, each a full-bleed photo, cross-faded | Changing section is changing slide, whatever the transition | One flowing world; scenes change because the camera or the world moves |
| Each section: kicker, two-line title, credit | Three tiers of text is a slide layout | One big number or sentence, plus one label living in the world |
| Motion is only Ken Burns on the photo and a scale bump at each cut | The same motion at every cut is a template | Parallax, objects crossing, whip, instruments, camera breathing differently per moment |
| **No subject persisting between scenes** | **Nothing is carried for the viewer** | **A hero present for more than 60% of the running time** |

That is video one and video two, described by someone who has never seen them.

And from the same file, the line that explains why better rendering did not
help: *"One image and one sentence per scene, changing each scene, is still a
slideshow even if the camera moves."*

### Its other principles worth keeping

1. One shot, one statement. A sentence of five words or fewer beats a complete
   one. *"If a scene feels short of information, that is the sign the scene is
   right."*
2. Attention order inside a scene: sentence first, main object second,
   supporting detail last. Never reversed.
3. Long text is a bug. Past six words, split the scene or make it a visual.
4. Metadata is not content.
5. Movement is part of the sentence. Push in means emphasis; a pan means
   gradual reveal; a pull-back is a reveal. Choose the move that means what
   the line means.
6. Transitions belong to a motion designer, not a video-editor preset. The two
   named failures are a whip that exposes the edge of the world, which reads
   as turning a page, and a shock spin with blur at every cut.

---

## What was taken, and what was left

**Taken: the mechanically checkable laws.** `SKILL.md` insists the test be run
against the *code*, not the feeling. That idea is now in our pipeline as
`slideshow_warnings()` in `studio/studio/film/script.py`, measuring the three
signatures our script format can see:

- a run of more than three consecutive beats on one component
- the share of beats that are a still or a flat card, above 55%
- any stretch longer than three minutes with nothing that moves or builds

Run against video two, the film that was rejected, it reports:

```
! 78 of 84 beats are a still or a flat card (93%)
! beats 23+: 6.7 minutes pass with nothing that moves or builds
```

**That is the criticism, in numbers, before a frame is rendered.**

**Left: the engines.** Everything here renders through a browser or through
Manim. Our Pillow path is roughly twenty times faster than a browser on this
hardware, and parallax gives real camera movement at a third of a second per
second of video. Swapping the engine would cost speed and buy nothing the laws
do not already give.

**Worth revisiting:** `academa-labs/manimgx` describes itself as an animation
engine for agents with a fast Manim-compatible API, and Manim renders well on
CPU. If a film ever needs a diagram that genuinely draws itself — a mechanism
assembling, a chart constructing — that is the one to benchmark next.

**Worth $79 if the channel earns:** `onetake`'s commercial licence. Its
continuity method — designing the *boundary* between beats so that something
on screen survives and becomes the next beat — is the one idea here that our
format cannot express yet, and it is the difference between cutting and
carrying.

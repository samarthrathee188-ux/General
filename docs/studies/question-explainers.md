# How, What if, Why: the explainers that won in December 2026

Studied 2 January 2027. The owner asked for a wider field: explainers, how things work, documentary, invented stories, with titles that begin with how, what if, when, where or why.
**To learn from, never to copy.** Read from YouTube listings (titles, views, lengths, pictures). **Not seen:** anybody's retention, and the films themselves. Tool: `python ytscout/month.py` (73 seconds). Data: `research/month-wins-2027-01-02.json`.

## 1. Does a question title win? Not by itself
6,091 long videos on 36 big explainer channels, each against the median of the twenty uploads around it:

| Title starts with | Videos | Median | Three times usual or more |
|---|---|---|---|
| how | 809 | 0.98 | 8.0% |
| why | 900 | 1.00 | 8.7% |
| what | 285 | 1.08 | 12.6% |
| what if | 115 | 1.01 | 11.3% |
| when | 72 | 1.00 | 6.9% |
| where | 14 | 0.91 | too few |
| **any question** | **2,195** | **1.00** | **9.1%** |
| **anything else** | **3,896** | **0.99** | **9.3%** |

On 20 small channels with a hit last month, 57 of 262 question titles passed 100,000 views (22%) and 26 of 142 others (18%). Those channels were picked because of a question-title hit, so this leans towards questions.
**So:** use a question title, it costs nothing and is what the owner wants. Do not expect it to lift a weak premise.

## 2. What the small winners share
Real subjects only; "of N" is how many of the channel's latest uploads passed 100,000.

| Film | Views | Channel's usual | Hits |
|---|---|---|---|
| Why Planes Can't Fly Higher Than 40,000 Feet? (3D Animation), Mach Mechanics, 16 min | 4.2M | 4,000 | 4 of 41 |
| Why Nobody Could Beat This 18-Foot Spear (Until Rome Did), Don Explains History, 8 min | 3.7M | 9,600 | 1 of 9 |
| Why Nobody Could Break the Roman Shield Wall (Until Parthia Did), Against the Ages, 9 min | 3.3M | new | 1 of 5 |
| How People Survived Winter Before Electricity, The Shelter Log, 14 min | 3.1M | 32,000 | 5 of 13 |
| How AI Actually Works (3D Animation), Exploded Works, 28 min | 2.2M | 116,000 | 14 of 29 |
| How Ancient Humans Survived Bedbugs & Fleas, Guy Limit, 11 min | 1.15M | 1,150 | 4 of 27 |
| Why Does Squeezing a Solid Steel Bar Make a Hole in the Middle?, Proof by Bounce, 9 min | 825K | 352 | 4 of 19 |
| How People Survive -80°C in Antarctica, Mikkel Stories, 13 min | 623K | 5,500 | 4 of 11 |

Three forms repeat across channels that do not know each other:
1. **Nobody could, until.** An unbeatable thing, then the one who beat it. The title gives the winner away and keeps *how*. This is our own lane ("one person beats something enormous") in another coat.
2. **How did they survive it?** A misery everybody has felt (cold, itching, hunger) without the thing we use against it.
3. **That should be impossible.** A solid bar that grows a hole; a ball nobody can clamp. Two channels ran the same four puzzles and both did well, so the puzzle did the work, not the brand.

**How it really works, in 3D** wins too, most steadily for Exploded Works. Its weak ones (tanks 5,500, the A-10 7,500) are about things viewers do not use; AI, WiFi and fuel are things they do.

**The pictures:** one object, one number or two to four words, and the contradiction visible: 18 feet of spear against one man; two chickens and 10,000,000 years; a toilet and "Where does it all go?".

**The other side.** The same channels have films with 92, 161 and 541 views. Most of these are one hit in ten or twenty. Nobody here has found a switch.

## 3. The invented "What if you" story
The biggest numbers of the month: TOI 48.8M, Miko 16.3M, and channels with a hit in every second film. It is also the worst bet for us:
- At least six channels ran "what if your grandmother, grandfather, mother or father secretly trained you" in one month.
- YouTube refuses income to films that "mimic existing formats or stories to a degree that the videos feel interchangeable" ([policy](https://support.google.com/youtube/answer/1311392)).
- The rule that every fact has a source, which is what Varnish is, does not survive beside invented events on one channel.

Allowed by the same page: "using AI to visualize a unique character and narrative you invented". So fiction can be paid, if it is really ours. **Recommendation: a second channel, later,** once this one earns. The true "what if" (physics, the body, the Earth, each step sourced) fits here.

## 4. Will it be paid? YouTube's own page, read 2 January 2027
| They refuse | What we do |
|---|---|
| "AI-generated content made with generic or unoriginal templates" | no two films in a row with the same shape (`research/story-ledger.json`) |
| "Image slideshows, templated storylines" | everything drawn and moving |
| Content "for the sole purpose of getting views", built on shock | the title is answered, from sources |
| Retelling others' text with nothing added | our own research, our own finding in every film |
| AI personas giving health, legal, financial or political advice | we explain how a thing works; we never advise. Body films: no treatment, no "you should" |
| Realistic invented events without a label | the AI-use setting on every upload ([Help](https://support.google.com/youtube/answer/14328491)) |

AI pictures, AI voice and no face are not on the list of refusals. Nobody can promise approval: a person reviews the whole channel.
**The door:** 1,000 subscribers and 4,000 watch hours until 31 January 2027, 8,000 hours from 1 February ([Help](https://support.google.com/youtube/answer/12843009)). Fan funding opens at 500 and 3,000.

## 5. Skills and repositories found
Stars from GitHub, 2 January 2027. "Read" means opened and read, not run.

| Repository | Stars, licence | Verdict |
|---|---|---|
| doorlessai/explainer-video | 8,664, MIT | **Best find for pictures.** 133 three.js and canvas styles, cutaways and exploded views among them; the same engine as ours. Run on 2 January 2027: a bulldozer and its hydraulic cylinder taken apart, clean and detailed; 72 frames at 1920x1080 and one still in 29 s, start included, one process. That one scene is 793 lines of code, so it is a book of examples, not a button. `framecheck.py` calls its still flat and smooth as plastic: our light, texture and air still have to go on. Study its camera and cutaway code; do not ship its copies of other channels' looks |
| yaxeen/storytelling-skills | 86, MIT | Read. `channel-formula` is good: compare your winners with your flops. The rest repeats what we have, with figures that carry no source |
| Jakeschincariol/youtube-agent-skill | 12,996, MIT | We already have its three best parts |
| TubeLabHQ/youtube-research-skills | 1,928, MIT | Not opened. By its description does what `ytscout` does |
| AgriciDaniel/claude-youtube | 1,288, MIT | Not opened. Channel audits, scripts |
| doorlessai/stickman-video-director | 16,186, MIT | Readme read. One message, one stickman film: the mass-produced look YouTube refuses |
| one-click "faceless factories" (several) | - | Leave alone, for the same reason |

**What we lack is not a skill.** There are 29 in this repository. What no repository can give is viewers' behaviour on our own films.

## 6. The teachers
Found: Kallaway "How To Become A Master Storyteller" (`t5Z-Q1bg1tU`, 3.3M), "Give me 15 mins, and I'll make your hooks impossible to skip" (`2byPP_9F0-Q`, 1.36M), heyDominik "I Studied 1,000 Hooks" (`Xqy9L-88wcw`, 928K). Kallaway's next best for us: `LmXpbP7dD48`, `jtmstMt4WLc`, `KyC8r-zitVE`, `pNIYikmYsyw`, `_Z11mjFh2zY`, `LvuoNlYRs7g`, `WluuZB_ck9Q`.
**Read:** eleven Kallaway transcripts and a summary of heyDominik, written up in `docs/studies/kallaway.md`.

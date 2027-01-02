# Growth playbook: from film two on

Written 24 December 2026, after SALTED went live. The owner's decision: the first film proved the
pipeline; from here every choice serves **views, then monetisation**. A personal connection to the
topic is not a criterion. It may help; it never decides.

## Who is getting views now

Public YouTube listings, last 90 days, read 24 December 2026. Dates on listings are approximate.

| Channel | Uploads | Median views | Best | Use it for |
|---|---|---|---|---|
| kurzgesagt | 10 | 9.7M | 25M | One idea per film, colour, warmth |
| fern | 18 | 5.1M | 12M | Tension, evidence look, three viewpoints |
| RealLifeLore | 12 | 1.55M | 3.9M | News turned into "why" |
| ColdFusion | 17 | 1.2M | 2.9M | Big companies in trouble |
| Half as Interesting | 15 | 689K | 1.8M | Short, one odd question |
| Fascinating Horror | 20 | 528K | 2.4M | One event, plain telling, 11 minutes |
| **Lume** | 28 | **460K** | 4.2M | **Our closest model** |
| The Infographics Show | 40 | 230K | 2.6M | Topical titles; volume we cannot match |
| 5-Minute Crafts | 40 | 37K | 382K | Nothing. Its reach is mostly from the past |

James Jani and MagnatesMedia posted nothing in the window. Keep them as craft references only.

**Why Lume.** Faceless, about 404,000 subscribers, 169 uploads, uploading now, true stories. It is the
right size to learn from. fern's numbers come with a full studio.

## The shape that works

**One ordinary, harmless person quietly beats a huge system.** A bench against an airport. A tenant
against a hotel. Lume's catalogue by theme (113 films with public counts, median 367K):

| Theme | Films | Median |
|---|---|---|
| Lived somewhere rent-free | 3 | 1.6M |
| Printed money | 8 | 886K |
| Refused or fought back | 7 | 765K |
| Beat a casino | 18 | 627K |
| Heist, robbery | 36 | 368K |
| Hackers | 10 | 282K |

Small samples at the top; treat them as a strong hint, not a law. Small channels are breaking out with
the same shape: "City Treasurer Stole $53.7 Million While Her Town Cut Jobs" has 1.7M views on a
5,700-subscriber channel.

**Title form:** `He [did the impossible thing] for [time or number]. Then [the twist].` Plain words, a
person first, one number or one name the whole world knows, a second sentence that turns it.

**Script form**, from the 4.2M airport film (3,588 words, 22:55):

- 156 words a minute; median sentence 12 words; 21% at six words or fewer; 39% at fifteen or more.
  SALTED measured 160, 13, 19%, 42%. Our rhythm is right already.
- Opens on a man in pyjamas buying a fish sandwich. The strange fact lands at 0:17.
- At 0:49 it says what the film is really about, as a contradiction: everyone who tries to get him out
  keeps losing, and he could leave whenever he likes.
- **No questions at all.** The gap is made by the facts.
- One object carries the film (the red bench). One device counts (three offers to leave).
- The biggest reveal is held to 17:50: almost nothing he said about himself was true.
- It ends on somebody else's one-line verdict.

## The gate: an idea must pass all six

1. **Known by everyone.** The title holds a name, place or object a teenager in any country knows, or a
   situation needing no explanation (living in a mall).
2. **A place, a thing or an event big enough to walk around in,** that should have been impossible or nearly failed, with at least five turns nobody expects (the owner, 2 January 2027; it replaces "one person against something enormous"). People come through it; none of them is the subject. Evidence: `studies/place-films.md`.
3. **Demand is visible NOW** (the owner, 2 January 2027). Long films only: in the last month at least three channels under 100,000 subscribers passed 100,000 views on it (`python research/now.py`, `research/now_lead.py`), and vidIQ shows a phrase for it with more than 50,000 searches a month and competition under 45. Old hits do not count. Checked before any research starts.
4. **The best films on it leave room**: short, old, dull, or missing the best part.
5. **Sources we can open.** At least five primary documents reachable before a line is written.
6. **Full ads and a clean conscience.** No violence as spectacle, no living private person accused.

Then rank by thumbnail: could a stranger name the subject at 190 px in one second?

## The slate, scored

About 90 subjects were measured with `ytscout/topics.py`; six finalists were scored on 24 December 2026.
Data: `research/topic-scores-2026-12-24.json`. Formula: `research/topic_score.py`.

| | Search /15 | Views this year /20 | Small channels winning /20 | Alive this month /10 | Room /15 | Hook /12 | Sources, safety /8 | Total |
|---|---|---|---|---|---|---|---|---|
| **Alcatraz, the 1962 escape** | 14.2 | 20.0 | 19.2 | 10 | 12.3 | 11 | 7 | **94** |
| Amelia Earhart, "found" again | 12.7 | 16.8 | 18.2 | 10 | 2.7 | 10 | 8 | **78** |
| D.B. Cooper | 14.5 | 9.0 | 14.5 | 10 | 10.7 | 10 | 6 | **75** |
| The Backrooms photograph | 12.9 | 19.1 | 9.3 | 10 | 10.3 | 8 | 5 | **75** |
| OceanGate | 11.3 | 12.9 | 14.6 | 10 | 6.3 | 10 | 4 | **69** |
| Mary Celeste | 14.8 | 3.8 | 6.0 | 2 | 6.0 | 10 | 7 | **50** |

The first five columns are calculated. The last two are judgement. A score ranks ideas against each other; it
is not a chance of success.

**Dropped on the numbers:** the Mona Lisa theft (no film over 300K this year, no small-channel win), the
lottery couple, Barings Bank, Troy's gold, Concorde, Blockbuster, the World Cup dog. **Dropped on the gate:**
Nvidia smuggling and the GTA VI hacker (open cases, living people), MH370 (a recent mass tragedy, very crowded).

**A lesson in measuring.** The tool first counted recommended channels' subscribers as the channel's own, which
invented small-channel wins. It is fixed and tested. Check any surprising number against a channel you know.

### Second scoring: who clicks without looking for it?

The owner asked for one more search aimed at Tier 1 viewers and at people who come across a film by chance. Search volume was left out,
only English titles counted, and the channel behind every small-channel win was read by hand (`research/topic_score_tier1.py`).

| | Small channels /30 | Views /20 | Alive /10 | Ceiling /10 | Hook /15 | Room /5 | Sources, safety /10 | Total |
|---|---|---|---|---|---|---|---|---|
| **Mariana Trench, the 1960 dive** | 25.0 | 18.1 | 10 | 10 | 14 | 4 | 9 | **90** |
| Amelia Earhart | 21.9 | 16.1 | 6.7 | 6.0 | 12 | 3 | 9 | **75** |
| D.B. Cooper | 16.8 | 9.0 | 6.7 | 9.0 | 12 | 3 | 7 | **64** |
| Alcatraz | 0 | 20.0 | 10 | 7.0 | 13 | 3 | 8 | **61** |
| Deepest hole on Earth | 9.1 | 13.2 | 5.0 | 8.0 | 12 | 3 | 5 | **55** |
| Biosphere 2 | 15.2 | 6.8 | 0 | 2.0 | 12 | 4 | 6 | **46** |

**Why Alcatraz fell from 94.** Its small-channel wins were Hindi, Telugu, Urdu and Russian films, film recaps, and "AI just solved it" clickbait.
With the clickbait counted it reaches 80. YouTube also shows translated titles, so an English title does not prove an English film.

**Not measured:** the share of trench viewers in Tier 1 countries. The vidIQ credits ran out first. English-language channels winning is a
stand-in, not proof.

**Trending topics.** News pays off when the film is out within days and the facts are settled. Ours takes
about two days and needs sources, so most films should be evergreen stories with a famous name, and a news
hook used only when it is free: the 2025 Louvre robbery makes the 1911 one current.

## What makes it ours

The topics roam; the signature does not. In every film: a reconstructed miniature world with real
documents cut into it, the RECONSTRUCTION label, burned-in captions, Fenrir's voice, one planted object,
and an ending on what the record does not settle. A viewer should know it is Varnish with the sound off.

## What film one taught us

- **Keep:** the script rhythm test, facts traced to primary sources, `--probe` before rendering, real
  documents on screen, the thumbnail judged at 190 px beside competitors.
- **Change, topic:** nobody was searching for the diamond hoax (best film 38,800 views). Demand comes first.
- **Change, thumbnail and title:** design both before the script. The script must pay them off by 1:00.
- **Change, picture:** faces barely move and too many scenes are men at tables. Film two needs working eyes
  and brows, busier sets, crowds, and a new place every minute or two.
- **Cost, measured:** 2 h 20 min to render, 23 min to join, plus checks.

## Reading the results

Look at 48 hours and at 7 days, in this order: click-through rate, share still watching at 0:30, average
view duration, where the traffic comes from. Low clicks: change the thumbnail. Good clicks and a fall
before 0:30: the opening broke the promise. Good retention and few impressions: publish the next one.
Never judge a topic on fewer than about 1,000 impressions.

## How long should a film be? Measured 25 December 2026

**Decision: 12 to 17 minutes for a one-story film. Stop when the story runs out. Never pad, and never under 8 minutes** (YouTube allows ads inside a video from 8).

`research/length_study.py`, data in `research/length-study-2026-12-25.json`: 440 English-titled videos ranked by views this year on true-story searches, against 446 ordinary recent
uploads, because long videos look like winners partly because so many are made. "Ratio" is the share of small-channel wins (over 100K views, under 100K subscribers, non-English
channels taken out by hand) divided by the share of uploads. Above 1 means that length wins more often than it should.

| Minutes | 4-8 | 8-12 | 12-20 | 20-30 | 30-45 | 45-70 | 70+ |
|---|---|---|---|---|---|---|---|
| Small-channel wins | 1 | 11 | 23 | 20 | 14 | 12 | 15 |
| Ratio | 0.40 | **2.21** | **1.79** | 1.01 | 0.98 | 0.55 | 0.75 |

- **On ocean and Mariana Trench searches, 12 to 20 minutes wins most** (ratio 2.45, 12 small-channel wins, median 1.95M; counted before the hand check).
- **One real story, narrated, small channel:** 26 films read by hand. 19 run 10 to 22 minutes, the median is 17.5, one is over 35.
- **The same story at different lengths:** 22 men under two boats: 17:23 got 1.3M, 17:30 got 464K, 33:28 got 257K. Six boys on an island: 10:58 got 1.3M, 20:24 got 1.12M, 57:40 got 905K.
- The 40 to 60 minute hits are mostly nature films, sleep films, full films and big channels.
- YouTube Help (answer 141805): "make your videos the appropriate length depending on the content"; relative watch time matters more for short videos, absolute watch time for longer ones.
- **What we cannot see:** other channels' retention. Our own curve should overrule all of this once it exists.

**"Explained in 8 minutes" is a list format.** It wins for "Every X explained in N minutes" (viruses, GPU features, war tactics). For a single disaster it had 27K. It also promises
an answer, and our film's honest answer is that nobody knows.

**Tier 1 demand** (vidIQ, 23 December 2026): "mariana trench" has about 933,000 searches a month. The US is the biggest single market with 17%, then Pakistan 14% and Vietnam 13%. "mariana trench explained"
is 40% US but down 51%. **"mariana trench dive" is up 102% and "mariana trench fish" up 90%.** "mariana trench documentary" is 25% India, so keep the word documentary out of the title.


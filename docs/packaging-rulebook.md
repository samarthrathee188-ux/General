# The packaging rulebook: one title and one picture, made as one thing

For the `package-architect` agent, written 27 December 2026. Evidence: **A** experiments, or very large samples with a clear method; **B** one smaller study, a company's own data, or our own measurement; **C** what good designers agree on.
The owner's two guides (@atifdzn, "Thumbnail Maxxing", 35 checks; @taste.dsg, "Taste Notes 01") are C: good craft, no data shown. The second claims 2 percent of clicks for an AI thumbnail and 9 for a designed one, gives no source, and sells the second kind: do not repeat it. Where a check and the evidence meet, it is marked. The owner's own notes (`craft-library.md`) win over everything here.

## 1. What is known, and how well

| # | Rule | Evidence | So |
|---|---|---|---|
| P1 | **A picture is understood in a blink.** People find a named scene among pictures shown for as little as 13 thousandths of a second, better with more time | A ([Potter and others, 2014](https://pubmed.ncbi.nlm.nih.gov/24374558/), abstract) | One scene that can be named in three words. If a stranger cannot say what it is after one second, it is not finished |
| P2 | **Eyes go to faces and to words**, 16.6 and 11.1 times more than to other areas of the same size | A for where people look ([Cerf, Frady and Koch, 2009](https://authors.library.caltech.edu/40670), abstract) | A real face or one short word group is the strongest magnet there is. Two magnets, not five |
| P3 | **Looking is not clicking.** In one count of 300,000 viral videos, thumbnails with and without faces did about the same; two or more faces did better than one | B (1of10, read through [Search Engine Journal](https://www.searchenginejournal.com/do-faces-help-youtube-thumbnails-heres-what-the-data-says/563944/), summary only) | A face must do a job. Serious beats grinning: neutral faces led the breakouts in another count of 507,478 (Eden, summary only) |
| P4 | **Few words.** No text, or under ten letters on under 7 percent of the picture, did best among those viral videos; another count found four to six words. They disagree | B, and mixed | Aim for one to three words. A number is best: it is short and it means something alone |
| P5 | **Say enough, not everything.** Over 8,977 headline experiments, too vague lost clicks and so did too complete | A for headlines ([Aubin Le Quéré and Matias, 2025](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11704130/), abstract) | Name the thing and the event. Leave exactly one question open. This is why the owner was right about "It looked back" |
| P6 | **A negative word lifts clicks a little:** 2.3 percent for each, in headlines about 15 words long. Positive words lower them | A for news headlines ([Robertson and others, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10202797/)) | Danger, loss and failure beat triumph, when they are true. A small push, not a trick |
| P7 | **Industry advice about headlines is often wrong about the direction** | A ([Banerjee and Urminsky, 2025](https://econpapers.repec.org/RePEc:inm:ormksc:v:44:y:2025:i:3:p:566-592), abstract) | Test. Do not trust a rule because it is repeated, this file's C rules included |
| P8 | **Short titles did better** among viral videos: best at about five words, falling after six; under 30 letters did best | B (1of10, summary only). Famous channels can afford short titles, so this may be the channel and not the title | Aim for 40 letters, stay under 60. Subject in the first 25 |
| P9 | **What is different and alone is seen first** | A in the laboratory, for simple shapes and colours; C for a page of thumbnails | Look at the shelf before designing. Use the colour, the object or the kind of picture that is missing from it |
| P10 | **YouTube decides its own A/B test by watch time, not by clicks** | YouTube's own page ([A/B test titles and thumbnails](https://support.google.com/youtube/answer/16391400)) | The picture must be true to the film's first minute. A false promise loses the test it was made to win |
| P11 | **There is no good click rate.** Half of all channels and videos sit between 2 and 10 percent; new ones swing wider | YouTube's own page ([FAQ](https://support.google.com/youtube/answer/7628154)) | Compare a film with our own films, from the same traffic source |
| P13 | **A few places should shout, not many** | C (taste.dsg says two stops against eight). Our own count on the Mariana shelf, 55 films: those that most beat their channels had a median of 3 stops, and so did the rest. No difference | `thumbcheck.py` counts them. A hint for tidying up, never a reason to choose |
| P14 | **Start from outliers:** films that beat their *own* channel, not films with many views | B, our measurement. On 27 December 2026 a channel whose usual film gets 154 views had 155,264 with this same dive and one real 1960 photograph | `--outliers` lists them. One case is a lead, not a law |
| P15 | **The subject decides more than the picture's tricks.** A famous subject, or a true superlative (only, first, biggest, nobody), stood in the title of 26 of 44 strong films and 11 of 44 weak ones, 12 channels | B, our own count, 1 January 2027, tagged before the numbers were opened (about 2 in 1,000 by luck; three versions were tried, so a little weaker than that). One tagger, titles only; it does not prove the cause | Put what the whole world knows into the title AND on the picture: "Giza", not "this pyramid". A superlative only with a row in `sources.md` |
| P16 | **No picture trick told strong films from weak ones:** one clear subject 26 against 23 of 52, a question in the picture 13/17, a face 13/10, arrows 8/10, many things 12/11, a number 7/6, an unfinished action 3/4, no words 5/9 | B, our own count, 13 proven channels, 104 pictures, tagged blind. A small trick could hide in a count this small | Tricks are for making an idea readable, never the idea. Anyone who sorts them by "boosts CTR" is giving an opinion |
| P17 | **vidIQ's title score and view forecast do not pick hits.** Ten hit and flop pairs: 92.2 against 91.4; a film with 92 views scored 98 | B, our own test, 2 January 2027 (`docs/studies/vidiq.md`) | Use it for ideas and for the shelf. Never to choose |
| P12 | **Nobody outside YouTube has click rates for other people's videos** | [Thumbnail Bench's study](https://thumbnailbench.com/resources/youtube-thumbnail-study-2026) of 11,223 covers says so itself | Anyone who shows "+38% CTR" from other people's thumbnails is guessing. So are we, until our own test has run |

## 2. The order of work

1. **Read the film.** Its promise, its first minute, its strongest true facts in `sources.md`. Write one line: who would tap this, and why today.
2. **Get the shelf.** `python studio/thumbcheck.py --fetch "the search words" --out shelf/`. Then `python studio/thumbcheck.py --outliers shelf/`: which of them beat their own channel, and by how much? Look at all of it on one sheet. Write down: its colours, its objects, its words, and **what nobody shows**.
3. **Find the "wait, what?"** Three of them, from three different feelings: wonder, fear, disbelief, pity, pride. Three ideas, never three layouts. Four kinds that carry a click, to try each story against: **proof** (the real thing, photographed), **stakes** (what could go wrong), **contrast** (small against huge, warm against cold), **question** (something that should not be there).
4. **Write title and picture together.** The picture shows the moment, the title adds the missing piece. They share no word. Each means something alone; together they leave one question.
5. **Prefer the real thing.** A real photograph in the public domain (US Navy, NOAA, NASA, Library of Congress, through Wikimedia Commons) before a drawing. Never change a real person's face, body or doings: crop, contrast and light only. A licence line for every picture. The Library of Congress answers when Wikimedia refuses: `https://www.loc.gov/photos/?q=...&fo=json`, rights and the large scan at `https://www.loc.gov/item/<id>/?fo=json`. On 1 January 2027 three strangers of three called our drawn pyramid fake, none of two the 1851 photograph with the same words.
6. **Draw the rest in Blender** (`scripts/04-mariana-trench/thumbnails/real/`): one object, one warm light, a dark world.
7. **Set the words** with `studio/packaging/lay.js`.
8. **Measure** with `studio/thumbcheck.py ... --shelf shelf/`. Repair what it lists.
9. **Look at it at full size too, on a big screen.** A drawn person that passes at 168 pixels can look like a doll, or worse, on a television. If a figure can be read as anything but a person, take it out. A real photograph is nearly always the answer.
10. **Ask people who know nothing.** Put it in a feed of real rivals (`--feed`) and show that to three fresh viewers: what did you see first, what is each one about, which would you tap and why. Then show the picture alone, 168 pixels wide.
11. **Hand over three**, best first, with what each is betting on. The owner chooses. YouTube's own test decides.

## 3. The picture

- **It must not look made by a machine.** Same glow, same blue, same centred monster: the average of every picture ever made, and the shelf is full of it. Ours starts from a fact, an object or a photograph that belongs to this story only.
- **Three things at most:** a hero, one supporting thing, one group of words. The hero is the biggest, the brightest and the sharpest.
- **Two colours and one accent.** The accent is on the words or on the hero, not both.
- **Light and dark carry it, not colour.** It must work in black and white, and blurred.
- **Leave room.** An empty dark side is what makes the bright side bright.
- **Eyes and lines point at the hook**, or straight at the viewer.
- **Keep detail in the shadows.** Black holes look cheap on a phone.
- **Nothing half touches.** Overlap on purpose or stay clear. Bottom right belongs to YouTube's clock.
- **Letters at least 14 pixels high on the 168 pixel tile.** One heavy font.

- **Danger must be believable.** A window smashed to pieces seven miles down means everybody is dead, and a careful viewer stops believing. A window that has cracked and is holding is worse to look at, and it is true.

**Five ways to put the question into the picture** (from the owner, 1 January 2027: @balazsballa__, and @taste.dsg "Taste Notes 02", which says of itself "Opinion, not data"). Ideas to try on a story, not proof:
1. *Forbidden:* a warning or a closed thing we want opened. 2. *Something to touch:* one object, nothing else. 3. *About to be caught:* the danger and the person in one frame. 4. *Unfinished:* the second before it is decided. 5. *Hidden place:* an ordinary outside, a secret inside.
Both agree with us on: one story for title and picture, readable on a phone, one to three words, a quiet background, no "shocked face", no machine look. One test for every idea: **can a stranger say the question aloud?** ("Is there really no door?")

## 4. The words

- On the picture: a number with its unit, or the event in two or three plain words. Never a teaser that needs the film ("They weren't alone"), never the title again.
- In the title: the name people search for in the first 25 letters. Then a person, an act or a turn. Plain words a twelve-year-old would say.
- True to the letter. Every number has a line in `sources.md`. "Exaggerate a moment that happens; never invent one."

## 5. After it is up

Change nothing in the first days. When there are enough impressions (YouTube says a test can take up to two weeks), read clicks and watch time together: low clicks, change the picture; good clicks and early exits, the promise was wrong; neither, the idea was wrong.
YouTube's A/B test needs **advanced features** on the channel, a computer, and enough impressions to tell a winner. A small channel may get "performed same" for months: that is an answer too.

## 6. What nobody has proven

That any one of these rules raises clicks on a film like ours. The laboratory work is about looking. The headline work is about news readers from 2013 to 2015. The big counts of thumbnails show what winners look like, not what made them win.

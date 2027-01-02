---
name: varnish-vidiq
description: Use when a Varnish step can use vidIQ - finding what is blowing up now, keyword demand, a rival's transcript, comments or title changes, title ideas, drawn thumbnails, the A/B/C set for an upload, posting time, or reading a film's viewers - or when vidIQ credits have to be planned.
---

# vidIQ in the Varnish loop

**It finds, we judge.** Tested 2 January 2027 (`docs/studies/vidiq.md`): its searches show what we cannot see elsewhere; its scores and forecasts could not tell a 4.2 million hit from a film with 471 views. Never choose, drop or praise anything because of a score.

**The producer (the main session) makes the calls.** Helpers have no vidIQ tools. Before a helper starts, run its row below and write what matters, a page at most, to `research/vidiq/<slug>-<step>.md` (topic: `<date>-topic.md`): date, calls, credits, findings with links. The helper reads that file. Raw answers are long: always set `limit`, and never paste them into a helper.
Load the tools with ToolSearch: `+vidiq <word>`. No vidIQ in the session, or no credits: use the free tools in the last column and say so.

| Step | Calls, in this order | Credits | Free stand-in |
|---|---|---|---|
| **1 topic** | `trending_videos` (long, `titleQuery` the pull in plain words, `sortBy` recentVph, `videoPublishedAfter` 4 weeks back, `subscriberCountMax` 200000, limit 20); the same for a second pull; `keyword_research` mode `rising_vph` with `niche` (which title *forms* and subjects climb); `outliers` (thisMonth, `maxSubscribers` 100000, `minViews` 100000, limit 20); `keyword_research` mode `research` for each of the best five names | 45 | `ytscout/month.py`, `outliers.py`, `topics.py` |
| for the best one | `video_stats`, daily, on the film that leads the wave: is its views-per-hour rising or falling? | 5 | none |
| **2 facts** | nothing. **No fact ever comes from vidIQ or a rival's transcript** | 0 | |
| **3 leads** | `video_transcript` of the leader and of the best rival; `video_comments` of the leader (100, relevance): what did it leave open?; `keyword_research` mode `questions` | 20 | SozAI pages, listings |
| if the picture matters | `video_watch` of the leader, asked for shot lengths, what moves, and where the picture changes (**25, ask the owner**) | 25 | `i.ytimg.com` |
| **5 script** | `before_scripts_outlines_and_edits` and `before_stating_script_length` with `wordsPerMinute` 160. vidIQ does not write the script: it gives guidance. Our own script room wins | 0 | `scriptcheck.py` |
| **15 package** | `title_thumbnail_wins` for the niche (`changedWithin` month, `subscriberCountMax` 100000): what did others change, and what rose?; `generate_titles` (10) with the plain story, never with a fact we have not confirmed; `similar_thumbnails` by description of each of our three ideas: is it already there?; `generate_thumbnail` for an idea our own tools cannot draw (**22 each, ask the owner once for the set**); `youtube_preview` for the three | 28, or 94 with three pictures | `thumbcheck.py` |
| **16 release** | `best_time_to_post`; then the A/B/C set below | 0 | |
| **17 after** | day 2, 7, 28: `video_performance`; `channel_analytics` report `audience_retention` (`filters` video==ID) and `traffic_sources`. With the owner's laptop open and the vidIQ extension running: `channel_analytics_extended` report `thumbnail_ctr` and `ab_tests` | 15 to 25 a visit | Studio export |

**A whole film: about 210 credits with three drawn thumbnails and no second try.** 2,000 come each month (2 February next). Check `balance` (free) at the start and the end of a step. Keep 200 back for the last week. One call of 20 or more, or anything over this table: ask the owner first, with the sum.

# The AI Coach (the owner does this, before each film)
Our connection has no tool that talks to vidIQ's **AI Coach**; only the owner can, in the app (looked for on 2 January 2027). The `coach_message` tools write to a human being and need a paid coaching plan. So: when a subject is chosen, **give the owner a message to paste**, with the facts already confirmed, the real quotations, the structure we want tested and these rules: no invented quotation or number, nothing we have marked false, one question for the whole film, no forecast. What comes back is a draft and a set of claims: save it word for word as `scripts/<slug>/owner-opening.md`, keep its voice and order, check every fact.
Its scores and its "this carries 40% of retention" have no source.

# Titles and thumbnails
1. Our own leads first, then `generate_titles`. Take a word, a turn or an angle from it, seldom a whole title. Strike out what is not true to the letter: on film four it offered "Why This Doctor Ignored the Cure", and he did not ignore it.
2. A drawn thumbnail obeys `docs/packaging-rulebook.md` like any other: no machine look, no real person's face, body or doings invented, nothing that did not happen. Look at the pixels at full size and at 168. Licence line: "generated with vidIQ for Varnish", with the date. A realistic one needs the AI-use setting, which we set on every film.
3. Give it a frame of our own film as `referenceImages`, so that picture and film are one world. Never a rival's thumbnail.

# The A/B/C set (YouTube's own test, [Help](https://support.google.com/youtube/answer/16391400))
- Three pairs, title and thumbnail together, **three different reasons to click**, never three wordings. YouTube says itself that versions too alike find no winner.
- **The best one goes first:** if there is no clear winner YouTube keeps the first.
- The winner is chosen by watch time, not clicks: each must be kept by the first minute.
- All three at least 1280 by 720, or YouTube shrinks them all. Touch nothing while it runs, up to two weeks; any change stops it.
- **On a computer only,** with advanced features switched on. So: the owner's laptop, at upload.
- A young channel gets few impressions, and then "inconclusive" is the usual answer. It is an answer about the traffic, not about the titles.
- If a film lies flat after the test: change the *idea* of title and picture once, and write it down. Others' films have risen 6 to 56 days after such a change. A live film is otherwise finished.

# Never
Update, publish, schedule or comment on YouTube through vidIQ unless the owner asks for that one act. Put our private figures, or anybody's user name, in this public repository: they go to `research/private/`. Pay for `youtube_ab_test_insights_generate` (100) before five tests have ended. Use vidIQ's video, voice or clip makers for a film: our narrator, engine and look are settled. Trust "views" from before and after 27 August 2026 side by side: vidIQ notes that YouTube now counts from the first frame, so compare `engagedViews`.

# Studio prompt chain v2 (2 Dec 2026)

Replaces prompts 1, 2 and 6 of the 16 Nov chain (`CHANNEL_GROWTH_PLAYBOOK.md` section 9). Prompts 3, 4 and 5 stay as they were. Changes come from the 2 Dec channel review (`CHANNEL_REVIEW_2026-12-02.md`). Paste one prompt at a time into the same YouTube Studio AI chat.

New order: **0 → 1 → 1b → 2 → 3 → 4 → 5**, then **6** on day 7. Prompt 0 is once a month.

## 0. Monthly: what is working now (new)
```
Look at my channel's last 28 days. List: (a) my 10 Shorts and my 5 long videos that gained the most subscribers, with views, subscribers and subscribers per 1,000 views; (b) the search terms that brought the most views to my long videos; (c) the videos that sent the most traffic to my other videos (suggested); (d) the topics and channels my audience also watched this month. Then group my videos into topic clusters and tell me which cluster gives the most subscribers per 1,000 views and which gives the least. Be specific: titles and numbers, no general advice.
```

## 1. Idea: find the topic (v3, 2 Dec 2026, replaces the v2 prompt 1)
Why v3: v2 asked for 10 ideas, so Studio padded the list with topics already covered, Shorts that never cleared the bar, and textbook proofs that 1b then dropped. v3 builds the 1b tests into the search and only returns ideas that pass them. Fewer ideas, each a clear opportunity.
```
Act as a YouTube strategist for my math channel. Do this in three steps and show your work for steps 1 and 2.

STEP 1 - Inventory. List every Short and long video I published in the last 120 days that got more than 25,000 views or more than 100 subscribers, with views, subscribers, subscribers per 1,000 views and publish date. For each, say whether I already have a long video on the same object (check all my videos, not only recent ones).

STEP 2 - Candidates. Build 15 candidates, only from these sources:
(A) a Short from step 1 that has NO long video yet. The long video must not re-explain the Short: it must answer the next question the Short leaves open (for example, the t^2 -> t^3/3 Short leads to "why every power divides by n+1, and why 1/x breaks it").
(B) a question my viewers asked in comments on my top 20 videos in the last 60 days that I have not answered in any video.
(C) a math story with a named person, company or result that has YouTube uploads in the last 14 days with more than 100,000 views; give titles, views and dates.
(D) a topic from my Research tab's content gaps or "searches across YouTube" that matches my audience.

STEP 3 - Kill test. Test every candidate and drop it if ANY answer is no:
1. Proven demand: does the source have numbers (my Short over 25k views or 100 subscribers, a comment question with likes, a trending upload over 100k in 14 days, or a search term with volume)?
2. Gap: is it absent from my channel? Already covered, so drop anything that is mainly: fundamental theorem of calculus, integrals as area, derivatives as stretch factors, slope and area connected, radians, logarithms, 0/0, 1^infinity, 0^0, i^i, (-1)^pi, e^i, integration by parts, product rule vs chain rule, chain rule, absolute value in calculus, integral of 1/x, speedometer/instant speed, hyperbolic functions, rebuilding trig from one circle, trig identities, trig table, inverse trig, sine rule, circle theorems, cone = 1/3 cylinder, Taylor series n!, limits, matrices as transformations, vectors, divergence theorem, Navier-Stokes, Riemann hypothesis, Koch snowflake, base-3 even numbers.
3. Not obvious: would a Class 11-12 or first-year student see something in the first 15 seconds that is NOT in their textbook? State that exact thing.
4. Fits 3-4 minutes without padding: name 3 payoffs, one per minute.
5. Not seasonal or exam-only, and not an opinion or a vague paradox.

OUTPUT: only the candidates that pass all 5, at most 5, ranked by expected subscribers per 1,000 impressions. For each: one-sentence promise; source and its numbers; the non-textbook fact for the first 15 seconds; the 3 payoffs; the search phrase; the one picture; the closest past video of mine and its numbers. If fewer than 3 pass, say so and list the best rejected ones with the test they failed. Do not pad the list.
```

## 1b. Kill test before we commit (new)
```
Take idea number [N]. Argue against it. Answer in numbers where you can: (1) does any video of mine on the same object already exist, and how did it do? (2) in the last 30 days, how many videos on YouTube cover it, and do the top 3 have more than 100k views? (3) can the whole payoff land in 3-4 minutes? (4) would a Class 11-12 or first-year student learn something they have not seen, or would the first 15 seconds feel obvious to them? (5) what single fact would make this flop? Then give a verdict: make it, change it (say how), or drop it.
```

## 2. Thumbnail and title as one package (updated)
```
For idea number [N], write 4 title and thumbnail packages. Use my data: titles that name the object and promise a strange result or a payoff win ("Claude 'Solved' Riemann Hypothesis?—Here's the Catch" 3.95%, "You Truly Don't Understand What The Chain Rule Is" 3.69%, "What is (-1)^Pi? It's way weirder than you think" 3.54%, "This Integration by Parts Shortcut Feels Like Cheating" 3.25%); titles with no object or an opinion lose ("Why Memorizing Trigonometry Identities Is a Mistake" 1.1%, "The Triangle That Shouldn't Exist" 1.2%, "The Most Controversial Power in All of Mathematics" 2.0%, which hid the 0^0 it was about). "Why ..." on its own is not the problem. 77.6% of my viewers are on phones. For each package give: the title (under 55 characters, with the formula, number or named thing in it); the thumbnail element by element (one formula or picture, at most 4 words, what is circled or crossed out, colours); how title and thumbnail work together without repeating; the curiosity gap; and the moment in the first 15 seconds that pays it off. Rank the 4 and say which 2 to run in Test & Compare.
```

## 3, 4, 5: unchanged
Use prompts 3 (hook), 4 (outline) and 5 (SEO) from `CHANNEL_GROWTH_PLAYBOOK.md` section 9, with one change in prompt 4: set [X] to 3-4 minutes unless prompt 1b found strong search demand.

## 6. Day-7 review (updated)
```
It has been 7 days since I published "[TITLE]". Give me: impressions, CTR, views, average view duration, % viewed, and subscribers gained with subscribers per 1,000 views, each compared with my last 10 long videos and with my Shorts from the same week; traffic sources (Browse, Suggested, Search, Shorts feed, external) and the search terms that brought views; which videos sent viewers to it and where its viewers went next; retention at 0:15, 0:30, 1:00, 2:00 and the end, the three biggest drops and any spikes with timestamps; and which thumbnail won if Test & Compare ran, with its watch-time share. Then answer: did this topic grow the channel or only get views? Name the single change for my next video and the next topic from my strongest cluster.
```
Paste the answer back to Claude; it goes into the packaging ledger and the next review.

## For Claude (free research, no vidIQ)
When Claude looks for topics without Studio: (1) read the owner's latest Studio export if one is attached; (2) list our own Shorts from the last 60 days over 25k views or 100 subscribers; (3) for a trend, show YouTube uploads from the last 14 days with views and dates (WebSearch on youtube.com, returnyoutubedislikeapi.com for counts); (4) YouTube autocomplete only to word the title, never as the reason to make a film. Spend vidIQ credits only on what nothing else gives.

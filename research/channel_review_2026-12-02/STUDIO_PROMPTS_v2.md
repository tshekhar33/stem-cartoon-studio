# Studio prompt chain v2 (2 Dec 2026)

Replaces prompts 1, 2 and 6 of the 16 Nov chain (`CHANNEL_GROWTH_PLAYBOOK.md` section 9). Prompts 3, 4 and 5 stay as they were. Changes come from the 2 Dec channel review (`CHANNEL_REVIEW_2026-12-02.md`). Paste one prompt at a time into the same YouTube Studio AI chat.

New order: **0 → 1 → 1b → 2 → 3 → 4 → 5**, then **6** on day 7. Prompt 0 is once a month.

## 0. Monthly: what is working now (new)
```
Look at my channel's last 28 days. List: (a) my 10 Shorts and my 5 long videos that gained the most subscribers, with views, subscribers and subscribers per 1,000 views; (b) the search terms that brought the most views to my long videos; (c) the videos that sent the most traffic to my other videos (suggested); (d) the topics and channels my audience also watched this month. Then group my videos into topic clusters and tell me which cluster gives the most subscribers per 1,000 views and which gives the least. Be specific: titles and numbers, no general advice.
```

## 1. Idea: find the topic (updated)
```
Act as a YouTube strategist for my math channel. My data so far: my biggest long video is "This Visualization Makes Calculus Click" (fundamental theorem of calculus as one picture, 6% CTR over 2.8M impressions). My Shorts that grow the channel explain why a rule students already use is true, with one picture: "But Why The Integration of t^2 Is t^3/3?" (62k views and 372 subscribers in 2 days), the Thales right-angle Short (133k, 554 subscribers), "This Triangle Has Three Right Angles" (53k). My best recent long video rode live news with a named actor and a specific catch: "Claude 'Solved' Riemann Hypothesis?—Here's the Catch" (3.95% CTR, 52.6% viewed at 3:09). What failed: opinion titles ("Why Memorizing Trigonometry Identities Is a Mistake", 1.1% CTR), vague paradox titles ("The Triangle That Shouldn't Exist", 1.2%), and films over 5 minutes (20-30% viewed). Since October my long videos gain about 1.4 subscribers per 1,000 views; my Shorts gain 3.3.

Give me 10 ideas for a 3-4 minute visual math video, from two sources only: (A) the long version of one of my own Shorts from the last 60 days that beat 25k views or 100 subscribers, on a calculus, trigonometry or Class 9-12 geometry rule; (B) a math story that is trending on YouTube right now, with a named person, company or result. For each idea give: the one-sentence promise; source A or B with the evidence (my Short's views and subscribers, or the trending videos' titles, views and upload dates in the last 14 days); the search term people type for it; the one picture that makes it click; how crowded the topic is; and which of my past videos it should perform like. Reject any idea that is an opinion, a vague paradox, or needs more than 4 minutes. Rank by expected subscribers per 1,000 impressions (CTR x % viewed x subscribe rate of the matching past video), and tell me which one to make first.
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

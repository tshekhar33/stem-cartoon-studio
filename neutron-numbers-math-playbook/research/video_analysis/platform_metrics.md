# YouTube Shorts platform metrics: what each number means

Compiled 2026-10-27 to 2026-10-28 for Neutron & Numbers. Source IDs (P-xx, T-xx) refer to `research/source_register/video_sources.csv`.

## How this was sourced (read first)

- Every official page here was found with web search. **No official page could be opened directly.** WebFetch failed with a DNS error (`ENOTFOUND`) for support.google.com, blog.youtube, techcrunch.com, arxiv.org, substack.com and every other host tried. Reddit was refused.
- So each "official" item below is the text that the search engine pulled from the official page (a snippet or summary). The wording is close to the page but it is not a verified, full-page quotation. Before you treat a definition as final, check it on the live Help page or with the "?" tooltips in YouTube Studio.
- Labels used here:
  - **Official**: a YouTube Help Center page, the official YouTube Blog, or a YouTube staff post on the Help Community.
  - **Official, via press**: a YouTube statement quoted by news coverage. The primary page was not retrieved.
  - **Community/third-party**: tool vendors, blogs and creators. These are useful for interpretation but are not authoritative.
- YouTube changes analytics labels often. Every date and label in this file is as found on 2026-10-27/28.

## 1. Shorts feed funnel: "Shown in feed", "Viewed vs. swiped away", "Stayed to watch"

| Metric | Definition as found | Label | Source |
|---|---|---|---|
| Shown in feed | "The number of times that your Shorts showed in the Shorts Feed." | Official | P-01 (Help 12220281, content performance, mobile), P-02 (Help Community post 273390203) |
| Viewed (vs. swiped away) | Older label: "The percentage of times that viewers viewed your Shorts versus swiped away." YouTube launched it alongside "Shown in feed" as two new Shorts metrics, in Advanced Analytics and content-level analytics on Studio web and mobile. The Community post is about 3.5 years old, so roughly early 2023. | Official | P-02, P-01 |
| Stayed to watch | Current label: "The percentage of times viewers stayed to watch past the initial seconds of a Short." Some Help pages list it as a Content-tab metric. | Official | P-01, P-03 (Help 2991785 family / Studio Help) |
| Seconds threshold for "stayed" | **Not published.** Third-party guides say YouTube publishes no exact number of seconds. In a 2023 Creator Insider interview, as reported in the press, Shorts product lead Todd Sherman said the view threshold is kept private and adjusted so that it cannot be gamed. | Official, via press (Sherman); community (no-threshold notes) | P-10, T-03, T-04 |
| Benchmarks such as "aim for 70–80% viewed" | No official benchmark exists. These figures are vendor rules of thumb. | Community/third-party | T-01, T-02, T-05 |

What this means for us: "Stayed to watch" is the official metric for the channel's 1–2-second problem. It measures the share of *feed impressions* in which the viewer did not swipe away during the first few seconds. Our own Shorts score 51–64.5% here but 81–87% on average viewed (`own_channel_evidence.md`). So the loss happens at this gate, not in the body of the video.

## 2. Views, engaged views, and the 2025 and 2026 counting changes

| Item | What was found | Label | Source |
|---|---|---|---|
| Shorts view counting change, **31 March 2025** | "Starting 3/31/2025, we're updating how Shorts views are counted. Views will count the number of times a Short starts to play or replay, with no minimum watch time requirement." The previous method was kept as **engaged views**. YouTube said "views may be higher moving forward". | Official (Help 2991785 snippet); official, via press (TechCrunch, 26 Mar 2025; Entrepreneur; Digital Music News, 27 Mar 2025) | P-03, P-11, T-06 |
| Engaged views | "How many times viewers stayed to watch past the initial seconds, not including any loops. This metric only applies to Shorts." It sits in Advanced Mode of YouTube Analytics. | Official | P-01, P-03 |
| Monetisation basis | YouTube Partner Program (YPP) earnings are still based on "engaged views" and "engaged watch hours". YPP eligibility is still based on "qualified views". | Official | P-03 |
| Unique viewers (Shorts) | For Shorts, engaged views are used to estimate unique viewers. They reflect the people who stayed to watch. | Official | P-04 (Help 7577916 family) |
| Further change, **24 August 2026** (all formats) | "Beginning August 24, 2026, views are counted the moment a video starts to play across all formats, including Shorts, long-form videos (VOD), and live streams." Press coverage announcing it ran on 17 Aug 2026 (TechCrunch, 9to5Google, Engadget, The National). YouTube says YPP earnings and eligibility are unaffected. | Official (Help 2991785 snippet); official, via press | P-03, P-12 |
| Count verification | YouTube may "temporarily slow down, freeze, or change your metric count, and discard low-quality playbacks". Verified updates can take several days. | Official | P-03 |

**Implications for the competitor table.** Public view counts on Shorts posted after 31 Mar 2025 count every start and replay. They are not comparable with older Shorts, and they say nothing about stayed-to-watch. For our own Shorts, record **engaged views** next to views. Divide subscribers and likes by engaged views, not by views. (The own-channel file already does this.)

## 3. Average view duration and average percentage viewed (Shorts)

| Item | What was found | Label | Source |
|---|---|---|---|
| Average view duration (AVD), Shorts | "For Shorts, this is calculated from engaged views and their corresponding watch time." So AVD counts only viewers who stayed to watch, and swipe-aways are excluded. | Official | P-01, P-05 (Help 9313698 engagement page) |
| Average percentage viewed (APV), Shorts | Official pages found describe it with AVD. We did not find an explicit official sentence saying APV is computed on engaged views, though this follows if AVD is. | Official (partly inferred) | P-05 |
| APV above 100% | This happens when engaged viewers replay all or part of a Short (loops). Engaged views exclude loops, but watch time includes replays. | Community/third-party | T-07 (Creator Essentials glossary), T-08 (vidIQ looping article) |
| Interpretation | Because AVD and APV come only from viewers who stayed, a Short can show 85% average viewed and still lose half its feed audience in the first seconds. That is our situation. | Analysis of the official definitions | — |

## 4. Maximum Shorts length (verified: 3 minutes from 15 October 2024)

| Item | What was found | Label | Source |
|---|---|---|---|
| Announcement | Official YouTube Blog post "Tall updates coming to Shorts", 3 Oct 2024: Shorts of up to 3 minutes from **15 Oct 2024**. It was called the top-requested creator feature. It came with a player redesign and a "Show fewer Shorts" option. | Official (blog found by search, not fetched); press coverage on 3–4 Oct 2024 (Tubefilter, 9to5Google, PetaPixel) | P-06, T-09 |
| Rule | Square or vertical videos of up to 3 minutes count as Shorts if uploaded on or after 15 Oct 2024. Earlier uploads keep their old classification. The previous cap was 60 seconds. | Official (Help 15424877 "Understand three-minute YouTube Shorts") | P-07 |
| Official Artist Channels | The help pages give a later cutoff, **8 Dec 2025**, for some music or artist channels. | Official | P-07 |
| Recommendations for longer Shorts | Longer Shorts may take a few weeks to appear as Shorts on channel pages and may not reach the Shorts feed right away. At launch YouTube said it would "improve recommendations for longer Shorts" over the coming months. This is a forward-looking statement, so its current state is unknown. | Official (Help 15424877); official, via press (9to5Google) | P-07, T-09 |
| Copyright and length | A Short over 1 minute with an active Content ID claim was blocked globally. One help-page snippet says that from **24 Sep 2026** such Shorts may stay playable, with claims flagged at upload. The exact wording was not verified. | Official (snippet only) | P-08 |

There is no official guidance that a particular length performs better. As reported in the press, Sherman (2023) advised creators to prioritise storytelling over hitting a specific length (P-10).

## 5. Retention graph, "typical" retention, and "relative" retention

| Item | What was found | Label | Source |
|---|---|---|---|
| Retention as a key Shorts metric | YouTube's Shorts Content-tab guidance says "watch time (hours) and audience retention are key metrics for understanding audience engagement with your content". It also says to compare videos of the same type, because audience behaviour differs across formats. | Official | P-09 (Help 12942217, Content tab tips, Shorts variant) |
| Typical retention (grey band) | "Typical retention is the engagement that the last 10 of your videos of a similar length have maintained." It shows as the grey section of the chart. "See more" lets you compare with all YouTube videos of similar length. | Official, but documented for videos. We could not confirm that the Shorts retention chart uses the same band. | P-13 (Help 9314415 key moments) |
| "Relative retention" for Shorts | We found **no current official page** that defines a Shorts "relative audience retention" view. The term exists for long-form in older Studio documentation. Its presence for Shorts is **not verified**. | Not verified | — |
| Key moments (intro, top moments, dips, spikes) | This is documented for videos at video level. No source confirmed a Shorts-specific intro or key-moments breakdown. | Official (videos only) | P-13 |
| Processing delay | Retention data "typically takes 1–2 days to process". | Official | P-13 |
| Per-second Shorts retention | Google Ads Help mentions an "Audience retention" card with a Shorts format option. That is for ads, not organic Studio. | Official (Ads context) | P-14 |

What to do with this: for each of our Shorts, export the retention curve and record the value at 1 s, 2 s, 3 s and at the end. The stayed-to-watch percentage tells us the size of the swipe-away. The curve tells us the shape of the drop after that.

## 6. Subscriber metrics

| Item | What was found | Label | Source |
|---|---|---|---|
| Subscribers by content type | The Content tab's Subscribers report shows subscribers gained from videos, Shorts, live streams, posts and "Others". "Others" covers subscriptions from YouTube search and the channel page. | Official | P-09, P-01 |
| Shorts key-metrics card | Shows views, likes and subscribers together for Shorts. | Official | P-09 |
| Conflicting older definition | An older Shorts help page defines "Subscribers" as *change compared to your typical performance*. This conflicts with the "gained" framing. Treat it as possibly outdated. | Official (older, conflicting) | P-09 |
| Validation | Subscriber, like and view counts are validated and may be adjusted. | Official | P-03 |
| Creator Awards | Subscribers gained from Shorts count towards Creator Awards milestones. | Official | P-01 |
| Per-video subscribers | Studio shows subscribers gained per Short (per-video analytics). The own-channel file uses "subs per 1K engaged views". That ratio is our own derived metric, not an official one. | Official (metric); derived (ratio) | P-01 |

## 7. What the Shorts feed optimises for (official statements only)

| Statement | Label | Source |
|---|---|---|
| Shorts "are ranked based on performance and viewer personalization". | Official (Help 11914225, Search & discovery tips, Shorts) | P-15 |
| When a Short is recommended, the system looks at whether the viewer chooses to watch it, ignores it, or clicks "not interested". | Official | P-15 |
| Signals it uses: "the % of viewers who chose to view, avg. view duration and avg. % viewed". | Official | P-15 |
| Recommendation signals in general: what viewers watch and do not watch, likes, where and when they watch, and survey results. | Official (How YouTube recommendations work, 16089387) | P-16 |
| The Shorts feed "may tune up on the recency of content". | Official | P-15 |
| One video's underperformance does not penalise the channel. Long-term performance can suffer if a given viewer keeps not watching a channel's videos when they are recommended. | Official | P-15 |
| "Relative watch time is more important for short videos and absolute watch time is more important for longer videos." | Official (YouTube performance FAQ, 141805) | P-17 |
| Shorts viewers swipe through content without knowing what comes next. This differs from long-form, where viewers choose a specific video. Deleting and re-uploading risks being seen as spam. | Official, via press (Todd Sherman, Creator Insider, Aug 2023: TechCrunch 25 Aug 2023, Search Engine Journal) | P-10 |
| "Explore then exploit": a Short is shown first to a seed audience and then expanded. | Community/third-party framing (vidIQ). It is not an official quote. | T-04 |

**Bottom line.** Officially, the Shorts feed weighs whether people **choose to view** (the stayed-to-watch or swipe gate) and then **how long** they watch, both as average view duration and as average percentage viewed. For short videos the relative measure matters more. For Neutron & Numbers, the stayed-to-watch percentage is the metric to move first. Average viewed (83–87%) is already strong.

## 8. Not verified, or not observed

- The exact current wording of each Help page, because no page could be opened.
- Whether the Shorts retention chart shows a "typical" band or "relative retention" in today's Studio.
- The number of seconds behind "stayed to watch" or "engaged view". YouTube does not publish it.
- Any official benchmark for stayed-to-watch, average view duration or average percentage viewed. None exists in official sources.
- The YPP thresholds for Shorts (third-party sites cite 10M engaged views in 90 days). Not checked here and not needed for this task.

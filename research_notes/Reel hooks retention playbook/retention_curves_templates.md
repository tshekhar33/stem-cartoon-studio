# Short-Form Retention Curves and Beat-by-Beat Templates for 45-75 s Vertical Educational Videos

> **Method note (read first).** WebSearch worked in this session, but WebFetch could not open any page: up.csail.mit.edu, www.cs.rochester.edu, www.socialmediatoday.com and creatorhouse.app all failed DNS because the session's network policy blocks them. Every finding below therefore comes from search-engine summaries of the linked pages, not from reading the primary documents in full. Figures marked **[secondary]** were reported by an aggregator citing someone else. Figures marked **[vendor]** come from a company selling analytics or editing tools, with no published methodology. Figures marked **[anecdotal]** come from one creator's account. Re-check exact numbers before quoting them publicly.

---

## 1. What do platform analytics show about typical Shorts/Reels retention curves, and are there benchmarks by length bucket?

### Takeaway
Neither YouTube nor Meta publishes official benchmarks for Shorts or Reels retention. The usable numbers are one large creator-side study (Paddy Galloway, 2023, 3.3B views) plus vendor aggregates from 2025-26. They agree on three points:
- The 0-3 s "swipe gate" is the single most decisive moment.
- Roughly 70%+ "viewed" (not swiped) is where Shorts start to perform.
- Completion falls steadily with length: about 70%+ for under-15 s reels, about 45-50% for 30-60 s+ reels.

Two metric changes in 2025 alter how these numbers must be read:
- YouTube now counts every play and replay as a view (since 31 Mar 2025).
- Instagram added a Skip Rate metric for the first 3 s (Aug 2025).

### Cited Findings

**YouTube Shorts: "Viewed vs. Swiped Away" (VVSA)**
- YouTube publishes no official VVSA benchmark. One guide argues that any quoted "good" percentage is really one channel's number, not a standard, and recommends building your own bands from your last 20 Shorts of the same format. — [Versely](https://www.versely.studio/blog/viewed-vs-swiped-away-the-shorts-hook-gate); [1of10](https://1of10.com/blog/youtube-shorts-analytics/)
- Studio shows the metric as "How many chose to view," next to a "shown in feed" count. — [Versely](https://www.versely.studio/blog/viewed-vs-swiped-away-the-shorts-hook-gate)
- **Paddy Galloway study (April 2023; 3.3B views, 33 channels, about 5,400 Shorts):**
  - Shorts under 60% VVSA "rarely performed well."
  - The best performers were typically at 70-90% VVSA.
  - Shorts with average view duration (AVD) above 50 s averaged 4.1M views.
  - Galloway called this "early research" and stressed outliers at every length.
  - Sources: [Galloway on X (VVSA chart)](https://x.com/PaddyG96/status/1646898368495382528); [Galloway thread (Thread Reader)](https://threadreaderapp.com/thread/1646898356419981315.html); [Digital Information World, Apr 2023](https://www.digitalinformationworld.com/2023/04/paddy-galloway-decoded-youtube-shorts.html)
- In the same study, most Shorts were 20-40 s long, and "really short shorts" were rare. — [Galloway on X (length distribution)](https://x.com/PaddyG96/status/1646898359808974851?lang=en)
- **Creator-blog VVSA bands, 2025-26 [vendor/secondary].** The search summary did not say which of these sites gave which band:
  - 70% viewed = "viral territory," 50/50 = average, 30% viewed = "dies immediately."
  - 70%+ = workable, 80%+ = strong.
  - A "healthy" swipe-away rate is 10-30%.
  - Sources: [ReelRise](https://reelrise.app/guide/viewed-vs-swiped-away-the-only-youtube-shorts-metric-that-matters/); [Retensis](https://retensis.com/blog/youtube-shorts-analytics-metrics-explained); [Humble & Brag](https://humbleandbrag.com/blog/youtube-shorts-benchmarks); [Joyspace](https://joyspace.ai/youtube-shorts-analytics-metrics-growth)

**YouTube Shorts: average percentage viewed (APV) and loops**
- APV can exceed 100% because rewatched runtime counts. Example: a 30 s Short watched 1.5 times on average shows 150%. — [Prepublish](https://prepublish.ai/blog/viewed-vs-swiped-away-youtube-shorts); [1of10](https://1of10.com/blog/youtube-shorts-analytics/)
- YouTube's glossary, as quoted by a blog, computes the average only over viewers who stayed to watch. APV therefore describes the non-swipers, not everyone who saw the Short. — [Prepublish](https://prepublish.ai/blog/viewed-vs-swiped-away-youtube-shorts)
- Typical Shorts APV is "near 73%," citing vidIQ and ShortsIntel **[secondary; original data not seen]**. — [GoFaceless](https://www.gofaceless.ai/en/blog/youtube-shorts-retention-rate-benchmarks)
- Community APV targets conflict: 90%+ for Shorts under 35 s; 70%+; or "beat 100%". One blog cites 300%+ for a 15 s Short, which is implausible as a norm. — [1of10](https://1of10.com/blog/youtube-shorts-analytics/); [GoFaceless](https://www.gofaceless.ai/en/blog/youtube-shorts-retention-rate-benchmarks); [Falconvid](https://falconvid.ai/blog/youtube-shorts-loop-ending)

**YouTube view-counting change (31 March 2025)**
- Since 31 Mar 2025, a Shorts view counts "the number of times a Short starts to play or replay, with no minimum watch time requirement."
- The old metric continues as "engaged views" in Analytics Advanced Mode. YouTube advises using engaged views to compare content published before that date.
- Sources: [Social Samosa](https://www.socialsamosa.com/news-2/youtube-shorts-now-count-every-play-replay-view-8895256); [PPC Land](https://ppc.land/youtube-changes-how-shorts-views-are-counted-from-march-31/); [Sprout Social support](https://support.sproutsocial.com/hc/en-us/articles/35874991211533-YouTube-Shorts-View-Count-Update-March-2025); [eMarketer](https://emarketer.com/content/youtube-shorts-changes-view-count-rules-match-tiktok--instagram)

**Instagram Reels**
- In August 2025 Instagram added **Skip Rate** to Reels Insights, alongside a retention graph.
  - Skip Rate is the share of views where the viewer swiped away within the first 3 s.
  - It is reached via View insights, then the retention section.
  - Sources: [Social Media Today](https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/) (as summarised in search); [NBK Social](https://www.nbksocial.com/journal/how-to-read-instagram-skip-rate-and-share-rate/); [Wavevision](https://www.wavevision.io/blog/instagram-reels-high-skip-rate-how-to-find-and-fix-the-first-frame-problem)
- Coverage of Adam Mosseri's January 2025 comments says he named **watch time, likes and sends** as the top three ranking signals **[secondary]**. — [Metricool Instagram news](https://metricool.com/instagram-news/); [CreatorFlow](https://creatorflow.so/blog/instagram-analytics-creators-metrics-guide/)
- Meta does not publish a single universal completion-rate benchmark for Reels. — [Grow Creator](https://growcreator.pro/blog/instagram-reels-completion-rate-benchmark)

**Reels completion and retention by length bucket**

| Length | Dash Social average completion **[secondary, via CreatorHouse]** | Retensis "aim / strong" retention targets (2026) **[vendor]** | Slidy Creator completion range (own account data) **[anecdotal/vendor]** |
|---|---|---|---|
| 7-15 s | 74% | under 15 s: >55% / >70% | 65-85% |
| Under 15 s, all | 72% | — | — |
| 15/16-30 s | — | >45% / >60% | 45-70% |
| 30/31-60 s | 49% | >40% / >55% | 25-45% |
| 60 s+ | 46% | >30% / >45% | — |

Sources: [CreatorHouse citing Dash Social](https://creatorhouse.app/blog/instagram-reel-hook-rate-hold-rate-completion-rate-benchmarks); [Retensis](https://retensis.com/blog/good-instagram-reels-retention-rate); [Slidy Creator](https://slidycreator.com/blog/instagram-reel-length-guide/)

- Retensis defines "retention" as average watch time divided by Reel length. It notes that for tutorial content, saves can matter as much as completion. — [Retensis](https://retensis.com/blog/good-instagram-reels-retention-rate)
- **Conflict:** Dash Social's 49% average completion for 30-60 s Reels sits above Slidy's 25-45% range and above Retensis's "aim" target of 40%. The three sources almost certainly define "completion" or "retention" differently. — sources as above

### Inferences
- **The typical curve shape (inferred from how the metrics are defined, not from a published aggregate):**
  - A cliff at 0-3 s. This is what VVSA and Skip Rate measure.
  - Then a gentler, roughly steady decline through the body.
  - A small uptick or a value above 100% at the end when the video loops.
  - Because YouTube computes APV only over viewers who did not swipe, a strong APV can hide a weak hook. Read VVSA and APV together.
- For a 60-70 s reel, a realistic benchmark is about 45-55% average watch percentage. That is roughly 30 s of watch time, which is more absolute watch time than a 20 s reel at 75%.
- After 31 Mar 2025, YouTube view counts are inflated by swipes and replays. Use engaged views or VVSA for any before/after comparison of the studio's own videos.

### Gaps
- I found no official YouTube or Meta aggregate curve, meaning a "typical Shorts retention graph" with per-second percentages. All curve-shape claims are inferred from metric definitions or vendor descriptions.
- I could not open Dash Social's original report to check how it defines "completion," its sample size or its date.
- I found no Facebook-specific (as opposed to Instagram) completion benchmarks by length bucket, apart from the Socialinsider engagement data in section 3.
- The vidIQ/ShortsIntel "about 73% average APV" figure could not be traced to a primary source.

---

## 2. Where do the steepest drops occur, and which edits measurably flatten the curve?

### Takeaway
The steepest drop is at 0-3 s. That is why both YouTube (VVSA) and Instagram (Skip Rate) built metrics around it. The best measured evidence on what flattens the early curve is Emplifi's 2025-26 analysis of about 10,000 Facebook Reels:
- Human speech in the first 3 s improved retention.
- A visible face in the first 3 s improved retention.
- On-screen text helped music-only Reels but *slightly hurt* speech-driven Reels.

Practitioners name the midpoint as a second sag, but no controlled data supports that. No public controlled A/B test isolates cut frequency.

### Cited Findings

**Where the drops are**
- Instagram defines Skip Rate over the first 3 s. Mosseri has reportedly called the first three seconds "super important" while saying a hook "doesn't have to be bait" **[secondary]**. — [NBK Social](https://www.nbksocial.com/journal/how-to-read-instagram-skip-rate-and-share-rate/); [TrueFuture Media](https://www.truefuturemedia.com/articles/lower-instagram-reels-skip-rate)
- Galloway's 2023 study advises making "your first second really punchy." — [Digital Information World](https://www.digitalinformationworld.com/2023/04/paddy-galloway-decoded-youtube-shorts.html)
- Practitioner guides name two danger zones: the 3 s swipe decision and the midpoint, where energy sags. They recommend a re-hook near the middle **[practitioner opinion]**. The search summary did not say which of these guides makes the claim. — [Reelyze](https://getreelyze.com/guides/reel-script-structure); [Wild and Free Tools](https://wildandfreetools.com/blog/viral-reel-script-structure/); [StratBoost](https://www.stratboost.ai/blogs/instagram-reel-script-template/)

**Measured effects: Emplifi Facebook Reels study (10,110 Reels from 704 brand Pages) [vendor, large-N, observational]**

| Variable | Effect on retention |
|---|---|
| Human speech in first 3 s (vs. music-only opening) | +11.7% at 3 s; +24.7% at 10 s; +6.6% at 30 s |
| Person visible ≥1 s within first 3 s | About +10% at 10 s |
| Text overlay, music-based Reels | Helps |
| Text overlay, speech-driven Reels | −6% at 10 s; −4.5% at 30 s |
| Vertical format | Strongest gain at 30 s |
| Loops | Mainly help short clips |

Sources: [Emplifi Facebook Reels data](https://emplifi.io/resources/facebook-reels-data/); [Social Media Today](https://www.socialmediatoday.com/news/human-speech-and-presence-help-drive-reels-engagement/); [TechJuice](https://www.techjuice.pk/?p=226042)

- **Conflict on text overlays within Emplifi's own materials.** One Emplifi summary reports an overall text gain without the speech split:
  - +5.1% at 3 s, +7.6% at 10 s (+7.5% on another page), and about no change at 30 s.
  - The same summary still notes a −6% at 10 s for speech-driven videos.
  - Sources: [Emplifi](https://emplifi.io/resources/facebook-reels-data/); [Emplifi blog](https://emplifi.io/?p=23678)

**Test tooling**
- YouTube's full-video A/B testing ("test up to 3 versions," Shorts included) shows a retention curve for each alternative cut. A Creator Insider video in Sept 2026 described it. This is now the most direct way to measure whether an edit flattens the curve. — [PPC Land](https://ppc.land/youtube-to-test-up-to-3-versions-of-one-video-on-real-viewers-shorts-too/)
- No public controlled test isolating cuts per minute or text density was found. One vendor recommends testing one variable at a time, hooks first (3-4 weeks), then captions. — [Shortzly](https://shortzly.com/blog/short-form-video-ab-testing)

### Inferences
- For a narrated STEM cartoon:
  - Start the voice on frame 1, with no music-only cold open.
  - Put a character face on screen within the first second.
  - Treat large headline text overlays as something to test, not a default. Emplifi's data suggests they compete with narration in speech-driven Reels.
  - Word-level burned captions are a different thing from headline overlays and are not covered by the Emplifi split (see Gaps).
- Plan the re-hook at the midpoint (about 25-35 s in a 60 s reel). This is where practitioners report sag, and where a viewer who passed the 3 s gate has spent enough time to judge whether the payoff is worth the rest.

### Gaps
- I found no published case study with before/after retention curves for adding a re-hook mid-video. The evidence for mid-video sag is practitioner opinion.
- Emplifi's methodology (controls, how "speech-driven" was classified, whether captions counted as "text overlay") was not visible. Pages could not be fetched.
- I found no data on the drop just before the end (the "outro cliff"), other than practitioner advice to keep endings short (see section 4).

---

## 3. What is the relationship between length and performance for Reels in 2024-2026, and does a 60-70 s reel need a different structure than a 20 s reel?

### Takeaway
Both major platforms raised their limit to 3 minutes:
- YouTube Shorts in October 2024.
- Instagram Reels in January 2025. Instagram also made 90-180 s Reels eligible for recommendation.

Completion percentage falls with length, but engagement and views do not. Socialinsider's 2025-26 aggregates put the best Instagram engagement and median views at **45-60 s**, with a second peak at 120-180 s. Galloway found longer Shorts that hold attention outperform. A 60-70 s reel trades completion percentage for absolute watch time, so it needs internal re-hooks that a 20 s one-reveal reel does not.

### Cited Findings

**Platform changes**
- YouTube Shorts extended to 3 minutes in October 2024. — [Kontentino](https://www.kontentino.com/blog/why-do-shorter-videos-perform-better-on-instagram-than-long-ones/); [Social Media Today](https://www.socialmediatoday.com/news/instagram-officially-expands-reels-length-to-3-minutes/737766/)
- Instagram Reels:
  - Mosseri announced 3-minute Reels around 18-21 Jan 2025. He said the 90 s cap had kept focus on short-form, but creators found it too short for longer stories. — [Storyboard18, 21 Jan 2025](https://www.storyboard18.com/digital/instagram-extends-reels-to-three-minutes-and-updates-profile-layout-54043.htm); [Lindsey Gamble](https://lindseygamble.com/blog/instagram-three-minute-reels)
  - Instagram had not recommended Reels longer than 90 s the year before; with the change it does. — [Social Media Today](https://www.socialmediatoday.com/news/instagram-officially-expands-reels-length-to-3-minutes/737766/); [Lindsey Gamble](https://lindseygamble.com/blog/instagram-three-minute-reels)
  - A marketing blog reports that Mosseri framed short-form as "three minutes and less" and that Instagram generally won't recommend videos over 3 minutes to non-followers **[secondary, unverified against Instagram docs]**. — [Kontentino](https://www.kontentino.com/q-and-a/is-there-still-a-place-for-long-form-video-on-instagram-or-should-everything-be-short/)

**Socialinsider length studies [vendor, large-N]**

| Report | Instagram Reels finding | Facebook Reels finding |
|---|---|---|
| 2025 Reels study (11M posts) | 60-90 s had the highest engagement and average views | — |
| Later Reels-length analysis | 45-60 s had the highest engagement rate (0.35%) and highest median views (10,374); over 3 min fell to 0.15% | — |
| 2026 video statistics | Two peaks for engagement and views: 45-60 s and 120-180 s | Recommends defaulting to 120-180 s where possible |
| Earlier Facebook study | — | 90-120 s got the most engagement; about 1-minute got the most views |

Sources: [Socialinsider Reels length](https://www.socialinsider.io/blog/instagram-reels-length/); [Socialinsider 2025 short-form study](https://www.socialinsider.io/blog/short-form-video-study/); [Socialinsider 2026 video statistics](https://www.socialinsider.io/social-media-benchmarks/social-media-video-statistics); [Socialinsider Facebook video length](https://www.socialinsider.io/blog/how-long-can-a-video-be-on-facebook/)

**Completion versus length**
- Completion falls monotonically with length: 74% (7-15 s), then 49% (30-60 s), then 46% (60 s+) (Dash Social, via CreatorHouse) **[secondary]**. — [CreatorHouse](https://creatorhouse.app/blog/instagram-reel-hook-rate-hold-rate-completion-rate-benchmarks)

**YouTube Shorts (Galloway 2023)**
- Longer Shorts performed better on average. Coverage read this as favouring "40 seconds+" Shorts that hold duration well.
- Galloway cautioned this may reflect viewer preference rather than the algorithm, and that outliers exist at all lengths.
- Sources: [Digital Information World](https://www.digitalinformationworld.com/2023/04/paddy-galloway-decoded-youtube-shorts.html); [VideoGen summary](https://videogen.io/blog/decoding-the-youtube-shorts-algorithm-a-deep-dive-into-3-3-billion-views)

**Academic context**
- Raw watch time is strongly confounded by video duration. Kuaishou's recommender research (KDD 2022) de-biases watch-time labels by duration quantile. In other words, platforms try not to reward length per se. — [Zhan et al., arXiv:2206.06003](https://arxiv.org/pdf/2206.06003)
- Short-video views are extremely concentrated: the Gini coefficient of view counts is 0.977 on Kuaishou versus 0.959 on Bilibili. — [arXiv:2410.16058](https://arxiv.org/html/2410.16058)

### Inferences
- 45-65 s is the evidence-backed sweet spot for an educational reel on Instagram and Facebook:
  - Socialinsider's 45-60 s peak supports it.
  - Galloway's "AVD above 50 s" correlation supports it on Shorts.
  - Facebook may tolerate 90-120 s.
- A 60-70 s reel is structurally different from a 20 s one:
  - A 20 s reel can be hook, one reveal, loop.
  - A 60-70 s reel will lose roughly half its post-gate audience by the end. It needs 2-3 internal re-hooks (open loops that are closed and re-opened) so the decline stays shallow.
  - Its payoff must be strong enough to justify the time; aim for a share or save.
- Because platforms de-bias for duration, a longer reel that is not held well gains nothing. Length is only an advantage when the extra seconds earn watch time.

### Gaps
- I found no published 2024-26 retention curve comparing structures at the same length (for example, a 60 s reel with versus without re-hooks).
- Socialinsider's two Instagram analyses disagree on the best bucket (60-90 s versus 45-60 s). The exact sample periods could not be confirmed without fetching the pages.
- No official Meta statement on how length interacts with recommendations for 60-90 s Reels was retrieved.

---

## 4. Published beat-by-beat templates for ~60 s educational shorts: agreements, disagreements, and a reconciled default

### Takeaway
Named strategists publish structures, not stopwatch timestamps:
- **Jenny Hoyos:** hook, then foreshadow, then a "but/so" progression, then climax, then a quick ending.
- **Kane Kallaway:** hook, then repeated setup-and-rehook "curiosity loops," then a final hook to drive shares.
- **Paddy Galloway:** a punchy first second.

Timestamped 60 s templates exist only in tool-vendor guides. They agree on 0-3 s hook, 3-10 s promise, 10-50 s value beats with a midpoint re-hook, about 50-57 s payoff, and about 57-60 s loop. I found no timestamped template from Ali Abdaal or Alex Hormozi.

### Cited Findings

**Jenny Hoyos (YouTube Shorts; interviews 2023-24)**
- Basic format: "hook," "foreshadowing," "smooth progression," "climax," "quick closing." — [note.com (Yokota)](https://note.com/enspire/n/n4bc2990a768f?hl=en); [Marketing Examined](https://www.marketingexamined.com/blog/jenny-hoyos-short-form-video-playbook)
- Hook:
  - Very short and visual, with the first frame prioritised.
  - Reported length conflicts: about 1 s on Shorts in one interview summary, "no more than 3 seconds" in others. — [Marketing Examined](https://www.marketingexamined.com/blog/jenny-hoyos-short-form-video-playbook); [Medium summary](https://medium.com/@ammarsheikhs/the-secrets-of-youtube-short-sensation-jenny-hoyos-e6026a855e9b)
- Foreshadowing comes right after the hook: what's coming, what the conflict is, and what to expect by the end. — [Marketing Examined](https://www.marketingexamined.com/blog/jenny-hoyos-short-form-video-playbook)
- The progression uses a "but/so" cause-and-effect chain. — [note.com](https://note.com/enspire/n/n4bc2990a768f?hl=en)
- Ending: "keep it as short as possible while giving some sort of payoff." — [Creator Science podcast](https://creatorscience.com/podcast/jenny-hoyos/); [Marketing Examined](https://www.marketingexamined.com/blog/jenny-hoyos-short-form-video-playbook)
- Workflow: write the hook and the final line first, then the foreshadowing, then shoot from a rough script and revise. — [Marketing Examined](https://www.marketingexamined.com/blog/jenny-hoyos-short-form-video-playbook)
- Reported retention target is 90%+ (one aggregator says 95%+). Her Shorts are typically well under 60 s, so this does not transfer to 60-70 s reels **[secondary]**. — [Marketing Examined](https://www.marketingexamined.com/blog/jenny-hoyos-short-form-video-playbook)

**Kane Kallaway (Short Form Academy; podcast about 2024)**
- A short is a hook, then a "dance" of "context and conflict, which is basically just set up, rehook," using "curiosity loops." At the very end he hooks again "with the ending so that they share it." — [Castmagic transcript of the Uploading podcast](https://www.castmagic.io/podcast/rhythm-hooks-and-a-billion-views-kane-kallaways-short-form-video-content-secrets)
- His paid Hooks Workshop teaches "4 core hook components." The content was not accessible. — [Luma event page](https://luma.com/sfa-hooks)
- No timestamped 60 s Kallaway template was found.

**Paddy Galloway (2023 Shorts study)**
- Make the first second "really punchy." There is no published beat timing beyond that. — [Digital Information World](https://www.digitalinformationworld.com/2023/04/paddy-galloway-decoded-youtube-shorts.html)

**Vendor/practitioner timestamped 60 s templates [practitioner opinion]**
- 0-3 s: hook, such as a surprising result, mistake or open loop, in fewer than 8 words.
- 3-10 s: promise or setup. One template puts the promise at 3-6 s.
- 10-50 s: 2-4 tight value beats, each a complete idea, with a midpoint re-hook such as "but here's the part most people miss."
- 50-57 s: payoff that resolves the hook. "The hook creates the loop; the body builds it; the ending closes it."
- 57-60 s: loop line or CTA that sends viewers back to the start.
- Sources: [StratBoost Reel template](https://www.stratboost.ai/blogs/instagram-reel-script-template/); [StratBoost Shorts template](https://www.stratboost.ai/blogs/youtube-shorts-script-template/); [Wild and Free Tools](https://wildandfreetools.com/blog/instagram-reel-script-template/); [Reelyze](https://getreelyze.com/guides/reel-script-structure)
- **Word budget for 60 s conflicts:** 130-160 words versus 150-220 words. — [Wild and Free Tools](https://wildandfreetools.com/blog/viral-reel-script-structure/); [StratBoost](https://www.stratboost.ai/blogs/youtube-shorts-script-template/)

**Agreement and disagreement matrix**

| Element | Hoyos | Kallaway | Galloway | Vendor templates | Agreement? |
|---|---|---|---|---|---|
| Hook length | about 1 s (or 3 s or less), visual first frame | Hook (no stated length) | First 1 s punchy | 0-3 s, under 8 words | **Agree:** front-load within 1-3 s. Disagree on 1 s versus 3 s. |
| Promise / foreshadow | Explicit, right after the hook | "Context" | — | 3-10 s | **Agree** |
| Body mechanism | "But/so" causal chain | Setup, then rehook, repeated | — | 2-4 beats plus midpoint re-hook | **Agree** on repeated tension. Disagree on count and timing. |
| Climax / payoff | Climax, then quick close | Ending re-hooks for shares | — | 50-57 s payoff | **Agree:** payoff late, close fast |
| Ending | As short as possible | Hook for share | — | Loop or CTA, about 3 s | **Disagree:** loop-back versus share prompt versus CTA |
| Retention target | 90%+ | — | VVSA 70-90% | — | Not comparable |

### Inferences

**Recommended default template for a ~60-70 s narrated STEM explainer.** This is a reconciliation by the researcher, not a published template. The timings below are for a 64 s target. For 70 s, stretch beats 4-6 by about 2 s each. For 45 s, merge beats 4 and 5.

| # | Time (s) | Beat | What happens | Evidence basis |
|---|---|---|---|---|
| 0 | 0.0-1.0 | **Cold-open frame** | The payoff image or the paradox is already in motion on frame 1. A character face is on screen. Narration starts on frame 1, with no music-only intro. | Emplifi: speech in first 3 s +11.7% at 3 s, +24.7% at 10 s; face about +10% at 10 s. Hoyos: first frame. Galloway: first second. |
| 1 | 1-3 | **Hook question** | One line of 10 words or fewer that poses a question the viewer can *guess* at, aiming for about 50% confidence. Example: "Which shape holds more: this or this?" | Kang 2009: curiosity peaks at about 50% confidence. Skip Rate is measured at 3 s. |
| 2 | 3-8 | **Foreshadow / stakes** | Say what they will see by the end and why it is surprising: "By the end you'll see why the 'obvious' answer is wrong." | Hoyos foreshadowing; vendor 3-10 s promise |
| 3 | 8-20 | **Setup + first mini-reveal → re-hook 1 (about 18-20 s)** | Minimum context, then a partial answer, ending on "but…" | Kallaway setup→rehook; Hoyos "but/so" |
| 4 | 20-34 | **Deepen + midpoint re-hook 2 (about 30-34 s)** | Complication or prediction prompt ("pause — guess before I show you"), then a twist that re-opens the gap | Practitioner midpoint-sag claim; Kang information gap |
| 5 | 34-50 | **Build to climax** | The decisive visual proof is assembled step by step (Khan-style continuous motion) | Guo 2014: continuous visual flow / tablet drawing more engaging |
| 6 | 50-60 | **Payoff** | Answer the beat-1 question explicitly, with the visual proof on screen | All sources: resolve the hook |
| 7 | 60-64 | **Fast close / loop** | One closing line that (a) restates the surprise in about 5 words, and (b) visually matches frame 0 so the loop is seamless. No long outro. Any share prompt goes inside this line, not after it. | Hoyos: ending as short as possible. Kallaway: end hook for shares. APV above 100% via loops. |

**Production parameters for the default template**
- **Narration budget:** about 150-175 words for 64 s, which is about 140-165 wpm. Brisk delivery is acceptable; Guo 2014 found fast, enthusiastic speakers more engaging (see section 6).
- **Re-hook cadence:** about every 12-15 s. That gives 2 re-hooks at 60 s and 3 at 70 s.
- **Visual change:** a visual change every few seconds is a practitioner heuristic, not measured (see section 5).

**The template differs from a 20 s reel in three ways**
- It has 2-3 internal re-hooks instead of none.
- It has an explicit foreshadow beat.
- It sets an expectation of about 45-55% average watch for the payoff to land.

### Gaps
- I found no timestamped templates from Ali Abdaal or Alex Hormozi. Searches returned none with specific timings, so they are excluded rather than inferred.
- The Kallaway Hooks Workshop ("4 core hook components") and the Short Form Academy materials are paywalled and were not accessible.
- No source reports measured retention outcomes for any named template. All templates are practitioner opinion.

---

## 5. Evidence on captions, on-screen text density, pacing (cuts per minute), music and sound effects

### Takeaway
The only large-N evidence is Emplifi's Facebook Reels analysis:
- Speech beats music-only openings.
- Text overlays help music-based Reels but correlate with slightly *lower* 10 s and 30 s retention on speech-driven Reels.

Caption-lift claims (+15-25%, +38%, 65% vs 37% completion) are unsourced vendor or aggregator numbers. I found no controlled data on cuts per minute or on sound effects. Educational-video research (Guo 2014) supports fast, enthusiastic speech and continuous visual motion.

### Cited Findings

**Speech versus music, and text overlays (Emplifi, Facebook Reels, N = 10,110 [vendor, observational])**
- Speech-first openings:
  - Speech in the first 3 s: +11.7% at 3 s, +24.7% at 10 s, +6.6% at 30 s, versus music-only openings.
  - Text overlays on speech-driven Reels: −6% at 10 s and −4.5% at 30 s.
  - Text helps music-based Reels.
  - Sources: [Emplifi](https://emplifi.io/resources/facebook-reels-data/); [Social Media Today](https://www.socialmediatoday.com/news/human-speech-and-presence-help-drive-reels-engagement/)

**Captions**
- About 65% of users watch captioned Reels to completion versus about 37% without captions **[aggregator, original source not identified]**. — [Zebracat](https://www.zebracat.ai/post/instagram-reels-statistics)
- Burned-in captions raise Shorts retention by 15-25% **[vendor, no methodology]**. — [OpusClip](https://www.opus.pro/blog/ideal-youtube-shorts-length-format-retention)
- Animated word-by-word captions:
  - One creator reported a 22% watch-time jump on a single 60 s reel **[anecdotal]**.
  - A vendor cites a "13.5M clip" study showing a 12-25% lift; the study is not named and could not be verified.
  - Source: [KreateFlo](https://kreateflo.com/blog/can-word-by-word-caption-animation-keep-viewers-hooked)
- Caption tests should vary one element at a time (position, animation, words per chunk), after hook tests. — [Shortzly](https://shortzly.com/blog/short-form-video-ab-testing)

**Pacing**
- Practitioner pacing heuristics such as the "3-7 seconds rule" (change something visually every 3-7 s) exist, but I found no controlled data behind them **[practitioner heuristic; page not opened]**. — [ClickyApps](https://clickyapps.com/creator/video/guides/three-seven-seconds-rule-editing-retention)

**Educational-video evidence (Guo, Kim & Rubin 2014; 6.9M edX sessions)**
- Speaking style: "videos where instructors speak fairly fast and with high enthusiasm are more engaging." Instructors need not deliberately slow down. — [UBC Video Learning Hub summary](https://blogs.ubc.ca/videolearninghub/?p=569); [CUHK summary](https://eddatax.fed.cuhk.edu.hk/?p=641)
- Visual style: Khan-style tablet drawings were more engaging than slides. Recommendation: "introduce motion and continuous visual flow." — same sources
- A secondary handout (not the paper) reports that speaking rates up to about 254 wpm retained viewers about twice as long as rates below about 166 wpm **[secondary; verify against the paper]**. — [Delta State University handout](https://www.deltastate.edu/fordctl/wp-content/uploads/sites/71/2019/09/Viewer-Retention-in-Videos.pdf)

### Inferences
- For narrated cartoons:
  - Keep **sound-off-friendly word-level captions**, since much feed viewing is muted.
  - Avoid *additional* large headline text that duplicates the narration during 0-10 s. Emplifi's speech-driven penalty most plausibly reflects split attention between reading and listening.
  - Treat the distinction between captions and headline overlays as an A/B test candidate for the studio.
- Continuous animated motion (drawing or building the diagram on screen) is better supported by evidence than a high hard-cut rate. Guo's finding on Khan-style motion is the closest evidence-backed analogue for a STEM cartoon.
- Music should sit under the narration, not replace it in the opening.

### Gaps
- I found no controlled study isolating cuts per minute in short-form video.
- I found no data on sound effects (whooshes, dings) and retention.
- I found no data on music presence versus absence under narration, as opposed to music-only openings.
- The caption-lift figures could not be traced to primary sources. The OpusClip, Zebracat and KreateFlo numbers should not be quoted as fact.
- Whether Emplifi counted burned-in captions as "text overlays" is unknown.

---

## 6. Transferable studies on curiosity, video engagement and educational video length

### Takeaway
Two well-cited studies transfer directly:
- **Guo, Kim & Rubin (2014):** engagement on 862 edX videos peaked at about 6 minutes of median engagement time. Shorter, segmented videos held viewers almost to the end, and fast, enthusiastic speech plus continuous visual motion helped.
- **Kang et al. (2009):** curiosity is an inverted-U function of confidence, peaking near 50%. It engages reward circuitry and improves later recall of surprising answers.

No academic experiment specifically tests curiosity hooks in 45-75 s short-form video.

### Cited Findings

**Guo, Kim & Rubin 2014 (ACM L@S, DOI 10.1145/2556325.2566239)**
- Dataset: 6.9M viewing sessions on 862 videos from four edX courses (Fall 2012), with about 128k students. — [UBC summary](https://blogs.ubc.ca/videolearninghub/?p=569); [Bibsonomy record](https://www.bibsonomy.org/bibtex/2ea6e7d9bcdcfedf406d8c9843c5d5687/aho)
- Engagement by length:
  - Median engagement for videos under 6 min was close to 100%.
  - About 50% for 9-12 min videos.
  - About 20% for 12-40 min videos.
  - The maximum median engagement time for any length was about 6 min.
  - Source: [University of Virginia Learning Technologies](https://teaching.virginia.edu/collections/considerations-for-creating-instructional-videos/412)
- Recommendation: segment content into chunks shorter than 6 min. — [UVA](https://teaching.virginia.edu/collections/considerations-for-creating-instructional-videos/412); [UW-Madison KB](https://kb.wisc.edu/remote-instruction/104241)
- **Conflicting secondary summary:** UW-Madison says engagement dropped after 6-9 min for instructor-present videos versus 3-6 min for narrated presentations. This could not be checked against the paper because the PDF hosts are blocked in this session. — [UW-Madison KB](https://kb.wisc.edu/remote-instruction/104241)
- Research on credit-bearing courses (rather than MOOCs) may support slightly longer thresholds for complex topics. — [Boise State](https://talk.confluence.boisestate.edu/wiki/spaces/NAV/pages/3003711496/Video+Duration)

**Kang et al. 2009, "The Wick in the Candle of Learning" (Psychological Science 20(8):963-973)**
- Theory: curiosity arises from an information gap.
- Design: trivia questions with an fMRI component.
- Findings:
  - Curiosity tracks the information gap and is highest when confidence is about 50%.
  - Curiosity activated reward-related regions.
  - Higher curiosity predicted better recall 1-2 weeks later, especially for answers people had guessed incorrectly.
- Limits: the study was exploratory and samples were small (one secondary summary cites 16 participants in one experiment).
- Sources: [Berkeley PDF](https://neuroecon.berkeley.edu/public/papers/Psychol%20Sci%202009%20Kang.pdf); [JSTOR](https://www.jstor.org/stable/40575128); [ResearchGate](https://www.researchgate.net/publication/26682911_The_Wick_in_the_Candle_of_Learning_Epistemic_Curiosity_Activates_Reward_Circuitry_and_Enhances_Memory)

**Short-video recommender research**
- Platforms use continuous swipe-based play and model the full watch-time distribution, not just completion. — [arXiv:2508.12665](https://arxiv.org/pdf/2508.12665); [arXiv:2306.17426](https://arxiv.org/pdf/2306.17426)
- Platforms de-bias watch time for duration. — [arXiv:2206.06003](https://arxiv.org/pdf/2206.06003)
- None of these papers publishes per-second early-exit curves.

### Inferences
- **Kang → hook design.** The ideal hook question is one the viewer *thinks* they can answer but is unsure about (about 50% confidence). That favours "predict-then-reveal" hooks such as "which is bigger?" or "what happens next?" over pure-novelty hooks. Wrong guesses followed by a reveal also improve retention of the concept, which aligns retention with learning.
- **Guo → pacing.** Chunk length is not the binding constraint, because a 60-70 s reel is far below the 6 min threshold. The transferable lessons are:
  - Fast, enthusiastic narration.
  - Continuous visual motion rather than static slides.
  - One concept per segment, since each re-hook segment acts as a "chunk."

### Gaps
- I found no peer-reviewed experiment on information-gap hooks or re-hooks in short-form (under 90 s) vertical video.
- The exact words-per-minute figures and the talking-head versus slides result from Guo et al. could not be verified, because up.csail.mit.edu and cs.rochester.edu are blocked here. The UCSD text copy at pg.ucsd.edu was found in search but not fetched.
- Loewenstein's 1994 information-gap paper is cited only indirectly, via Kang et al.
- To verify these primary sources in a later session, the network policy would need to allow up.csail.mit.edu, cs.rochester.edu, socialmediatoday.com, creatorhouse.app and support.google.com.

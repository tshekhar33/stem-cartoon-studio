# Outlier plan: the hub film

The owner asked (4 Dec 2026) for this film to be planned as an outlier for the channel: SEO, thumbnail, title and
everything else. This file is that plan. It refines film 0 of `SERIES-PLAN.md`. Evidence comes from vidIQ (4 Dec 2026,
about 100 credits) and from our own analytics through vidIQ. The thumbnails are built from code in
`projects/all_of_math/covers_all.py`, and every number they show is checked by `projects/all_of_math/verify_hub.py`.

## 1. The bet in one paragraph

"All of maths explained" videos are breaking out right now, and they keep breaking out year after year. Six of them
have between 174k and 819k views, and four of those six are on channels of 3k to 26k subscribers. The topic carries the
click, not the channel, so a 14.9k channel can win with it. The top results list the branches; Aion's follows one
object, the circle. Ours follows one number where there is no circle at all: **π turns up in every branch, and in one
city it really equals 4.**
Package: "All of Math Explained in 8 Minutes With One Number", three thumbnails in Test & Compare, a 7:42 film built
from six self-contained stops of about 50 seconds. Publish Friday 18 December. The seven deep films then catch the viewers it
brings.

## 2. What "outlier" means for us

Our long videos published since 1 September (29 videos, views from 1 September to 3 December):

| Measure | Value |
|---|---|
| Median views | 1,350 (median engaged views 513) |
| Best in the window | "Why Derivatives Are Actually Stretch Factors": 6,977 views |
| Channel's all-time outliers | "This Visualization Makes Calculus Click": 247k; "Why This Visual Calculus Clicks More Than ANY Lecture Ever Did": 33k |

YouTube counts long-form views from the first frame since 27 August, so views run higher than before. Use engaged
views when comparing against older videos.

**Targets for the hub (28 days):**

| Tier | Views | Multiple of our median | Meaning |
|---|---|---|---|
| Floor | 7,000 | 5× | beats every long video since September |
| Outlier | 15,000 | 11× | a real breakout for the channel |
| Trend hit | 100,000+ | 75× | what the format did for Aion, Catenius and Mentor Mike |

## 3. The evidence

**The format breaks out again and again** (vidIQ search and outliers, 4 Dec 2026):

| Video | Channel (subs) | Views | Length | Age |
|---|---|---|---|---|
| Every Type of Math Explained in 9 Minutes. | Mentor Mike (12k) | 819k | 8:50 | almost 3 years |
| ALL OF MATH explained without the boring stuff | Catenius (3.1k) | 740k (182× the channel) | 10:23 | 2 months |
| Every Possible Math Explained in 15 Minutes | Brain Station (589k) | 560k | 16:16 | 20 months |
| Every Branch of Mathematics Explained | Mr Space Explainer (26k) | 242k | 35:45 | 2 weeks |
| 6 Pillars of Mathematics, Everything Is Connected | Aion (9.6k) | 189k (22.8×) | 24:13 | 10 days |
| Every Branch of Math Explained | ThoughtThrill (62k) | 174k | 13:50 | 14 months |
| Every major branch of mathematics explained | Unpredictable Tony (952) | 25k (227×) | 7:37 | 10 months |
| The Map of Mathematics (the original, 2017) | Domain of Science (1.67M) | 16.3M | 11:06 | almost 10 years |

**But a weak version gets nothing:**
- "The Map of Mathematics: How All the Branches Fit Together": 3.5k.
- "I Animated 40 Branches of Mathematics": 2.1k.
- Near-copies of Aion's video: 5 to 1,600 views (`REFERENCE-TEARDOWN.md` section 0).

The winners share three things:
1. The title opens with "All" or "Every".
2. The title promises ease or speed ("in 9 minutes", "without the boring stuff").
3. The thumbnail says "every branch" at a glance: a grid of labelled branches, or a giant MATHEMATICS.

**Search** (vidIQ, monthly searches, competition from 0 to 100 where lower is easier):

| Phrase | Searches | Competition | Use |
|---|---|---|---|
| all of math explained | 21.1k | 29 | **primary**: first words of the title and of the description |
| all types of math | 18.9k | 15 | description and tags |
| branches of mathematics | 16.9k | 26 | description, chapters, playlist name, backup title |
| math explained | 185.7k (+55 %) | 31 | description |
| digits of pi | 40.7k | 56 | description (number theory stop) |
| number theory | 135.6k (+43 %) | 36 | chapter name |
| all of math explained without the boring stuff | 5.1k | 34 | people search Catenius's title by name: our "all of math explained" can surface next to it. Never copy the phrase |
| every branch of math explained, map of mathematics | under 750 each | | tags only |

Search alone will not make the outlier; Browse and Suggested will. Search does give the film a long tail after the
first 48 hours, when impressions usually fade (`CHANNEL_GROWTH_PLAYBOOK.md` section 8).

**Our own packaging data:**
- Bizarre-result and clarity titles win: 4.90 % and 4.17 % CTR, and the 247k "Makes Calculus Click".
- "Why …" titles averaged 1.8 %.
- 77.6 % of our viewers watch on phones, so every thumbnail must read at 160 px.

## 4. The package

### Title

| Title | Characters | vidIQ score | Role |
|---|---|---|---|
| **All of Math Explained in 8 Minutes With One Number** | 50 | 93 | **primary** |
| The 6 Branches of Mathematics Are Secretly One Thing | 52 | 92 | backup (title test, or the day-3 swap) |
| All of Math Is Secretly About One Number | 40 | 89 | |
| All of Math Explained With One Number | 37 | 87 | |
| Every Branch of Math Is Hiding the Same Number | 46 | 87 | |
| Every Type of Math Is Hiding π (Even Without Circles) | 53 | 85 | |

Why the primary wins:
- It opens with the 21k-a-month phrase.
- It copies the *form* of the 819k video ("… Explained in N Minutes"), not its words.
- It adds a twist none of the top 20 results has ("With One Number").
- It scored highest, and it passes `title_lint.py`.

The backup opens with the second search phrase and the "secretly" bizarre-result form.

**Honesty gates:**
- The master must run 8:00 or less (the built film runs 7:42).
- The hook names the branches, and the description says "six big branches".
- "All of math" is the genre's own phrase. The film earns it by showing where the rest of the map grows from these six.

### Thumbnails (three for Test & Compare)

All three are in `renders/all_of_math_v1/covers/` (1280×720 and 4K).

| Variant | What it shows | What it tests |
|---|---|---|
| **A, six tiles** | a 3×2 grid of the six branches (the street-grid diamond, 355/113, the five-pad clock, the three-cornered roller, the tower of squares, two dice), labelled, with the **same yellow π in every tile** | the trend's own format (a branch grid, as in the 819k and 242k winners), plus a twist that reads at 160 px |
| **B, map + Pip** | the series map: six regions meeting at a glowing π, Pip big and surprised, pointing at it. Text: "IT'S ALL π" | our character and a claim in words (Pip helped the determinants film) |
| **C, six counters** | no headline: one readout per branch; five read **3.14159**, and the grid city's reads **4.00000** in coral | curiosity: the odd one out is true (in a grid city π = 4), and it is the film's first frame |

- **Default:** upload A as the default and run all three from the first minute. Let Test & Compare pick by watch-time
  share; do not change anything while it runs.
- **Feed checks:**
  - `feed_check_dark.png` and `feed_check_light.png`: the phone feed with the title;
  - `legibility_160px.png`;
  - `search_check_A.png`: A in the search list beside the top titles.
- **Private check (not committed):** a Browse mock-up beside the real competitor thumbnails is at
  `/tmp/claude-0/s/649422414458/scratchpad/hub_pack/browse_neighbourhood_PRIVATE.png`. All three stand out: A matches
  the genre at a glance and differs by its yellow pattern, B is the only one with a face and a claim in words, and C is
  the only one built on numbers.
- **Title and thumbnail work together:** the title says "one number"; the thumbnail answers which number (π) and
  raises the question that makes the click: what is π doing in dice, fractions and a clock, and why is one of them 4?
- **`title_lint`:** A and C pass. B warns because "ALL" appears in both the title and the thumbnail. That is a warning
  to test, not a rule; Test & Compare decides.

## 5. The film (built for watch time)

**Length 7:42** (built from the recording; the first plan said 7:45).
- The format's winners run 7:37 to 10:23, and the title promises 8 minutes.
- Our data says viewers stay 1:10–2:10 on long videos, whatever the length. So the film is six self-contained 55-second
  stops: each opens with its own experiment and counter, and pays off within the minute.
- The map lights a region at every stop, so the viewer can see how far there is to go.

**The script** is `projects/all_of_math/script_source.py` (1,061 words), and the paste-ready version is
`projects/all_of_math/audio/ELEVENLABS-SCRIPT.md`. **The hook** below is the first draft
(`projects/all_of_math/design/hook_draft_v2.txt`, `hook_lint.py` PASS); the script's hook says "none of them is about
circles" instead of "not one circle anywhere" (the roller is built from arcs, so the stronger line would overclaim):

```
0:00-0:03  The map (thumbnail B) splits into six tiles (A); a counter starts in each (C). All three thumbnails are on screen by 0:03.
           VO: Geometry, algebra, calculus, probability: six experiments from six branches of maths, and not one circle anywhere.
0:07-0:12  Five counters stop on 3.14159; the city's stops on 4.00000.
           VO: Five counters stop on pi. The sixth stops on four.
0:12-0:20  The tiles pull back into the map. VO: So why is the same number hiding in every branch? School splits them up. They're one map.
0:20-0:30  Title card; region 1 lights. VO: By the end you'll see where pi hides in each, and why this city's pi really is four.
           Watch the map: it turns at every stop.
```

**30-second test** (`LONGFORM_RULES.md` section 5; the full sheet goes in `projects/all_of_math/analysis/` once the
script is final):
- **Hard object:** π in six branches, named in the first sentence.
- **What breaks:** "π is about circles". There is no circle in any of the six, and one counter says 4.
- **What the film proves:** where π hides in each branch, and why it equals 4 in a grid city.
- **First new sentence for a Class-12 student:** "The sixth stops on four", at 0:05.

**Beat sheet**

| Time | Stop | Experiment and counter | The result (one picture, a silent beat after it) | Loop |
|---|---|---|---|---|
| 0:30 | the map | the six regions, one question each: how far, which numbers, which moves, what rolls, what never ends, how likely | | seed: the map turns |
| 0:52 | **Geometry** | Pip walks every corner 4 blocks from the fountain; around ÷ across = 4.000 | the "circle" is a diamond; π depends on the rule for distance, and here it is exactly 4 | **pays the hook's "why four"** at about 1:22 |
| 1:57 | **Number theory** | the fraction machine: 3, 22/7, 333/106, 355/113; digits matching 1, 3, 5, 7 | 355/113 matches π to 6 decimals (Zu Chongzhi, c. 480), and no fraction is ever exact: π is irrational | |
| 2:52 | **Algebra** | Pip hops "times 2" on the five-pad clock: 1, 2, 4, 3, 1 | 2 × 2 = −1 there, so 2 acts like i; i is a quarter turn; π is half a turn (card: the 1/2 = 3 film, same pond) | |
| 3:48 | **Shapes** | the plank rides three-cornered rollers without a bump; the odometer per turn matches round ones | perimeter = π × width for every shape of constant width (Barbier, 1860); the 20p and 50p coins | |
| 4:38 | **Calculus** | Pip stacks tiles of area 1, ¼, 1/9 …; √(6 × total) crawls to 3.14 | the sum is π²/6 (Euler, 1734). Promise kept: "the one that beat mathematicians for decades" | |
| 5:25 | **Probability** | two hats, two numbers, a tally of "share no factor": about 61 % | the chance is 6/π², the calculus tower turned upside down (callback) | |
| 6:17 | why the same number | the six moments in one picture | every stop measured a distance or a turn, and π is half a turn. The map has turned six sixths: a full turn, 2π | **seed paid**; the "same number" loop closes |
| 6:54 | the end | | the comment question, and "the city where π is 4 gets its own film next week" (end screen) | |

**Rules for every stop**, from our own retention data:
- a picture change every 20–30 s;
- no formula read aloud (on screen only);
- no side note after a payoff;
- name the cold open's object again at the payoff;
- Pip does the maths with his body.

**The ending** pitches the next film as a question; it never recaps. The last line answers the first: "π was never
about circles. It's about turning."

**Facts to check** before the script is locked (`FACT-CHECK.md`):
- Zu Chongzhi's dates and 355/113;
- Barbier 1860;
- the 20p and 50p coins as Reuleaux heptagons;
- Euler 1734, and how many years the Basel problem stood (posed 1650, so about 84; say "for decades" unless checked);
- 6/π² as a limiting share.

`verify_hub.py` checks every number the package shows.

## 6. SEO, ready to paste (finalise the chapter times from the cut)

**Description** (the first line is 124 characters and carries the primary phrase; the chapters are measured on
the built film, 7:42):

```
All of math explained with one number: π hides in geometry, algebra, calculus and probability, even where there's no circle.

Six big branches of mathematics, six experiments, and the same number in every one. In a city of square blocks, π is exactly 4. A fraction found 1,500 years ago matches π to six decimals, yet no fraction ever equals it. On a five-hour clock, 2 × 2 = −1, and π turns out to be half a turn. Shapes that roll like wheels without being round, an infinite tower of squares and two random numbers all lead back to 3.14159.

0:00 Six experiments, one number
0:32 The map of math in 30 seconds
0:57 Geometry: the city where π = 4
1:59 Number theory: the fraction that fakes π
2:52 Algebra: the clock where 2 × 2 = −1
3:47 Shapes: wheels that aren't round
4:37 Calculus: the infinite tower of squares
5:23 Probability: π in pure luck
6:28 Why the same number keeps coming back
7:11 Which one surprised you?

The whole series, one branch per film: [playlist link]
1/2 = 3 (And It's Not A Trick): [link]
This Visualization Makes Calculus Click: [link]

Subscribe for one visual idea a week that makes a piece of maths obvious.

#mathematics #pi #visualmath
```

- **Hashtags:**
  - #mathematics is the broad one (3.9M searches a month);
  - #pi is the topic;
  - #visualmath is our niche;
  - never #shorts, #ssc or #vedicmath on this video.
- **Tags** (291 characters; YouTube says tags matter little, mostly for misspellings): all of math explained,
  branches of mathematics, all types of math, every branch of math explained, math explained, types of math, pi, what
  is pi, why is pi 3.14, digits of pi, taxicab geometry, 355/113, basel problem, reuleaux triangle, coprime
  probability, euler's identity, visual math, neutron and numbers.
- **Chapters:**
  - they start at 0:00; there are ten, and each runs 30 s or more;
  - they name the six branches, so Google and YouTube can show Key Moments for "number theory", "probability" and the rest;
  - "The map of math in 30 seconds" is a deliberate exception to the lint's B9 rule ("basic-sounding" chapter titles);
    it promises speed rather than basics.
- **Captions:** upload our own SRT from the timing file, not the auto captions. Exact words help search.
- **Settings:**
  - Category: Education. Language: English.
  - Allow embedding. Allow Shorts remixing (others' Shorts link back to us). Publish to the subscriptions feed.
  - Altered or synthetic content: answer it honestly against YouTube's examples when uploading.
- **Pinned comment:** "Which one surprised you most: the city where π is 4, the fraction, the clock, the rollers,
  the tower, or the dice? One word is enough."
- **Cards:**
  - 2:52 (algebra, the same five-pad pond): 1/2 = 3;
  - 4:37 (calculus): "This Visualization Makes Calculus Click";
  - 7:11: the series playlist.
- **End screen (the last 20 s, from 7:22; the film keeps both slots clear from 7:22):**
  - on 18 December: "This Visualization Makes Calculus Click" plus the playlist and Subscribe;
  - from 25 December: film 1 ("Walk a Circle in This City and π Comes Out as 4"), the hub's own last line.
- **Playlist:** "Branches of Mathematics: π in Every One". Description: "All of math explained through one number. One
  branch of mathematics per film: geometry, number theory, algebra, shapes, calculus, probability, and the finale."

## 7. Launch (18 December) and the first week

**Publish time.** Friday, at the hour Studio's "When your viewers are on YouTube" card shows. Our recent uploads went
out at 12:51 UTC (18:21 in India, 07:51 in New York); keep that unless the card disagrees. **No Premiere**: a waiting
room spends the first hour's audience on a countdown.

**Before launch:**
- Tue 15 Dec, Short: "In This City, π Is Exactly 4" (the geometry stop, 41 s; built, `projects/all_of_math/SHORTS.md`).
- Thu 17 Dec, Short: "Two random numbers, and π falls out" (the probability stop, 30 s; built).
- On 18 December, set both Shorts' related video to the hub.

**Launch day:**
- Pin the comment.
- Reply to every comment for the first two hours. Replies are the cheapest early engagement.
- Post a community poll: "Which branch hides π? Geometry / Algebra / Probability / All of them."
- Do not share the link in groups that won't watch it: viewers who click and leave teach YouTube the wrong audience.

**After launch:**
- Cut the other four stops into Shorts (Tue and Thu through January, as `SERIES-PLAN.md` section 7 already plans).
- Each Short links to the hub as its related video, so the Shorts feed sends viewers to the long video.

**Signals and what to do:**

| When | Signal | Do |
|---|---|---|
| 2 h | CTR under 3 % with over 1,000 impressions | nothing yet; the first audience is subscribers |
| 24 h | impressions over 20k, CTR over 5 % | Browse is testing it widely: reply, pin, post the poll if not done |
| Days 2–7 | views per hour rising day after day (Aion's video built from day 3 to day 7) | push the next Short a day early; do not touch the package |
| Day 3 | CTR under 3.5 % after 5,000 impressions, and the thumbnail test has a winner | swap the title to the backup ("The 6 Branches of Mathematics Are Secretly One Thing") |
| Day 7 | retention at 0:30 under 60 % | the hook ran long; fix it in film 1, not this video |
| Day 7 | Studio prompt 6 (day-7 review) | log the result in the packaging ledger (`CHANNEL_GROWTH_PLAYBOOK.md` section 10) |

**Hub targets (day 7):**
- CTR ≥ 5 % (Browse viewers who chose a "whole map" video click more than our usual 3.6 %);
- 70 % still watching at 0:30;
- average view duration ≥ 3:00 (39 % of 7:42);
- ≥ 15 subscribers per 1,000 views (Aion's breakout gained about 20).

## 8. Production schedule

| Date | Owner | Claude |
|---|---|---|
| Fri 4 Dec | pick the title and approve the three thumbnails | this plan, covers, maths check |
| Fri 4 Dec | approved the plan and asked Claude for the script | the script (`projects/all_of_math/script_source.py`), lints, maths and fact checks, the ElevenLabs script |
| 5–6 Dec | read the script; ask for changes | changes, re-checks |
| Mon 7 Dec | record the narration in ElevenLabs (Dan, same settings) | |
| 8–14 Dec | | storyboard, align, build the six stops (reuse the pond's five-pad clock, the Hopper, counters and the map), proof |
| Fri 11 Dec | publish 1/2 = 3 if it is not out yet (the hub's algebra card points to it) | |
| Tue 15 Dec | review the proof; publish Short 1 | fixes |
| Wed 16 Dec | | master, QA, final captions and chapter times |
| Thu 17 Dec | publish Short 2; upload the hub as Scheduled with the three thumbnails in Test & Compare | the SEO pack with final times |
| Fri 18 Dec | publish, pin, reply | |

**Risk:** 7:42 is about twice the length of our usual film. If the recording slips past 8 December, publish on
Friday 25 December instead; do not cut stops to make the date. The six stops later become the cold opens of the deep
films, so the build is reused.

## 9. Decisions for the owner

1. **Title:** "All of Math Explained in 8 Minutes With One Number" (recommended), with "The 6 Branches of Mathematics
   Are Secretly One Thing" as the backup.
2. **Thumbnails:** run A, B and C in Test & Compare, with A as the default? Or drop one?
3. **Length:** 7:42 (built), up from the 6:30 in the first plan, because the title promises 8
   minutes and the winners run 8 to 10.
4. **Date:** Friday 18 December, with 25 December as the fallback.

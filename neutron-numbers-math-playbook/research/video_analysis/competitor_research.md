# Competitor research: visual-math Shorts and short videos

Neutron & Numbers. Collected 2026-10-27 to 2026-10-31. The data is in `competitor_videos.csv` (43 rows). Sources are listed in `../source_register/video_sources.csv`, with IDs P (official platform), C (competitor data), R (research) and T (third-party commentary on metrics). Platform definitions are in `platform_metrics.md`.

## How this was done, and what it can and cannot show

No video was watched. youtube.com is blocked, and WebFetch failed with a DNS error on every host tried: support.google.com, blog.youtube, substack, arxiv, techcrunch, speakrj, youtubers.me, Invidious and others. Reddit was refused. Everything here therefore comes from web-search results: titles, URLs, descriptions, and the occasional view count or date that a search engine pulled from YouTube, TikTok, TED, Rosetta, SPEAKRJ, Invidious mirrors, press articles and creator posts. The vidIQ MCP was not used.

Three consequences follow.

First, nothing about first frames, on-screen text, narration timing, when the object appears, when the puzzle becomes clear, scene changes or first-insight timecodes was observed for any competitor Short. Those CSV columns read "not observed" in nearly every row. The few partial exceptions are named below.

Second, view counts are public reach figures, not retention. Since 31 March 2025, Shorts views count every start or replay (P-03). Competitors' stayed-to-watch, retention curves and subscriber gains are private. A high count tells us that the feed showed a video widely. It does not tell us that viewers stayed.

Third, the sample is what search surfaced, not a random or complete sample. It over-represents long-running channels with third-party pages (TED-Ed, Numberphile, Veritasium) and under-represents new Shorts-only channels.

Evidence classes used below:
- **A**: published research or measurable official evidence.
- **B**: repeated across several successful videos in this sample (rows cited).
- **C**: a plausible hypothesis that we must test on our own channel.

## What the sample contains (counts)

**Size.** 43 rows from 17 channel labels. 39 rows carry a real observed title. Four do not: the 3Blue1Brown bacteria-grid puzzle and the two MathVisualProofs TikTok posts are described from their descriptions, and STEM in Motion is a channel-level row. 38 rows have a URL to the video or to a page about it.

**Format.**
- 10 are confirmed YouTube Shorts, by /shorts/ URL or #Shorts tag. Three are by 3Blue1Brown or related uploaders, five by BriTheMathGuy, one by Numberphile and one by MathVisualProofs.
- One is listed on a Shorts tab (Veritasium).
- Two are TikTok cross-posts of Shorts (MathVisualProofs).
- Eight are short-format pieces whose Short-or-long status was not confirmed: three 3Blue1Brown monthly puzzles, one Andy Math puzzle and four MathVisualProofs proofs.
- Six are short horizontal explainers made before Shorts existed: one minutephysics video and five TED-Ed riddles.
- Ten are long-form.
- Five have an unknown format.
- One is the channel-level STEM in Motion row.

**Views.** 15 rows have an observed view figure: 334K for a 3Blue1Brown puzzle, over 4M for Andy Math, three Numberphile videos at 197K to 619K, 1.8M for minutephysics, five TED-Ed riddles at 2.5M to 37M, over 95M for Alan Becker, 45M for the Veritasium Collatz video, 96.9M for Primer, and 9.4K for Michael Penn. **None of the 15 is a confirmed YouTube Short.** For the confirmed Shorts, no view count could be paired reliably with a title. One Invidious snapshot of Veritasium's Shorts tab showed counts but scrambled their order. Several figures are platform plays (TED) or undated bios (Andy Math), and each source is noted in the CSV.

**Length.** Only seven durations were observed: 1 min 35 s, about 4 min 30 s, 7 min 31 s, 8 min 17 s, 9 min 32 s, about 14 min and about 22 min. No Short's duration was observed.

**Publish dates.** 13 rows have an observed or approximate date.

**Title formulas** (39 real titles):
- 16 are a bare object or topic name with no hook word. Examples: "The 64 Sugar Cubes Puzzle", "2 Circles, 1 Square", "All the Noble Polyhedra", "The Four Color Theorem", "Taming Infinity".
- 8 ask the viewer a direct question. Five of these are TED-Ed's "Can you solve the ___ riddle?". The others are 3Blue1Brown's "Tie random ends: How many loops?", Mathologer's "What does this prove?" and one interview Short.
- 7 make an impossibility, negation or "everyone gets it wrong" claim: "It's impossible to choose a number at random", "The Simplest Math Problem No One Can Solve", "Infinity Is NOT a Number", "*BAD Math* With Irrational Numbers", and three Vsauce2 titles.
- 5 carry a method label: "(visual proof without words)" or "proofs without words".
- 3 promise speed: "in 26 seconds", "in 60 seconds!", "QUICKLY". One of these overlaps with the method-label group.
- 1 is an opinion or essay title.
- 5 put hashtags in the title itself.

**Opening types.** A video-specific opening was observed for one video only, TED-Ed's prisoner hat riddle. Its description opens "You and nine other individuals have been captured by super-intelligent alien overlords", and the narration states the rules first (C-16). Three channel-level conventions were observed:
- MathVisualProofs says some of its animations have no narration (C-13).
- Alan Becker's "Animation vs. Math" is wordless (C-18).
- STEM in Motion uses an AI voiceover (C-22).

No first frame was observed for any video.

**Series, playlists and continuation.** 19 rows show a series or continuation device:
- TED-Ed's riddle collection: 5 rows.
- 3Blue1Brown's dated monthly puzzles with MoMath: 3 rows.
- MathVisualProofs' "(visual proof without words)" label and topic playlists: 7 rows.
- Numberphile's pattern of a Short as trailer for a full video: 2 rows.
- Primer's blob simulations: 1 row.
- Alan Becker's Animator vs. Animation universe: 1 row.

BriTheMathGuy's descriptions point to his website and a course, which is a funnel rather than a series.

**Recurring characters.** Two rows, both long-form: Primer's blobs and Becker's stick figure. No recurring character was observed in any Short in the sample.

## The ten questions

### 1. Why do certain opening images interrupt scrolling?

The research is clear on two mechanisms (A).
- **Motion onset.** The start of motion captures attention; motion as such does not (Abrams & Christ 2003, R-11).
- **Fast gist.** People extract the gist of a familiar picture at 13 ms per image (Potter et al. 2014, R-10).

These findings come from lab displays of natural scenes, not unfamiliar diagrams. An unlabelled triangle with three points is not "gist" to a scrolling student in the way a face, a hand or a familiar object is.

YouTube says officially that the Shorts feed records whether a viewer "chooses to view" or swipes away. Stayed-to-watch measures the share of viewers who stay past the "initial seconds" (P-01, P-15). That is the decision our Shorts are losing.

Competitors give us **no B evidence** on opening images, because no first frame could be seen. The only repeated signal is indirect, from titles and descriptions. High-reach puzzle pieces name a concrete thing or scenario rather than a theorem: 64 sugar cubes, two circles and a square, a prisoner line-up, a bridge, pirates (rows 1, 11, 27–30). This is a weak B: the scenario is concrete, but whether the first frame showed it is not observed.

Our own data adds n = 3. The Short that opened on an impossible claim against a known rule held 62–64.5% stayed-to-watch, while the two instruction-first or comparison openings held 51–58% (`own_channel_evidence.md`). That is suggestive but **C**.

Working hypothesis (C): frame 0 already moves, already shows one familiar object, and already states a claim that conflicts with something the viewer knows. No title card and no build-up.

### 2. How do you create curiosity without false claims?

Curiosity follows a perceived gap in knowledge. It needs enough prior knowledge to feel nearly closable, and it is short-lived and can disappoint once satisfied (Loewenstein 1994, R-01). Curiosity also improves memory for the answer (Kang et al. 2009, R-02; Gruber et al. 2014, R-03). But a 2024 study found high curiosity can *impair* memory for incidental school facts that come next (R-04). So the gap must be about the very fact we want remembered. Studies of clickbait find that it lowers perceived credibility and can signal manipulative intent, and that it did not reliably raise clicks (R-24). All of this is **A**, though the clickbait work is on news headlines, not video.

**B.** In this sample, titles that state a true but counter-intuitive claim recur among high-reach videos:
- "The Simplest Math Problem No One Can Solve" (row 33, about 45M; a true open problem).
- "It's impossible to choose a number at random" (row 5; true for a uniform distribution over the integers).
- "Infinity Is NOT a Number" (row 14).

Catriona Agg describes her puzzles as "an apparently complex problem to solve using far too little information" (C-23). The curiosity comes from the puzzle itself, not from exaggeration. The "only 1% can solve / 99% fail" formula appears in Mind Your Decisions blog titles (C-26). Its effect on retention is unknown, and the credibility research argues against it. **C.** We should not use it.

Mathemaniac's essay "AI slop is flooding maths YouTube" (row 12, C-24) is a warning specific to a faceless channel with a text-to-speech (TTS) voice. Part of the maths audience is now primed to distrust low-effort AI content. A claim that turns out to be hype costs more for us than for a channel with a human presenter (C).

### 3. Which visual surprises lead to understanding?

**A.** Several findings point the same way.
- Expectation violations trigger learning, not just looking (Stahl & Feigenson 2015, R-07; infants).
- In adults, making a prediction and then being surprised by the answer improves memory (Brod et al. 2018, R-05).
- Animation beats static pictures (d = 0.37), and more so when it is *representational*, that is, when it shows the change itself (Höffler & Leutner 2007, R-18; confirmed by Berney & Bétrancourt 2016, R-19).
- Interesting but irrelevant "seductive details" lower learning (g = −0.33), especially when placed next to the relevant diagram (Sundararajan & Adesope 2020, R-16; Rey 2012, R-17).

So the surprise must *be* the mathematics: a shape that refuses to change area, a sum that rearranges into a square, a rule that breaks. Decorative motion or jokes near the diagram are a cost.

**B (weak, and partly negative).** The sample's clearest "surprise is the maths" formats are:
- dissection and rearrangement proofs (MathVisualProofs, 7 rows);
- symbols turned into objects (Becker, row 32);
- a simple rule producing wild behaviour (Collatz, row 33).

But the dissection format stays small without a hook. MathVisualProofs' recent Shorts show views in the low thousands (C-13), and Michael Penn's plainly titled proof sits at 9.4K (row 38). Elegant visual surprise is necessary for understanding but not enough to stop the scroll.

### 4. How fast must an unfamiliar diagram be understood?

**A, and partly official.** YouTube measures "stayed to watch" over the "initial seconds" and does not publish the threshold (P-01, P-10).
- Fast gist is limited to familiar scenes (R-10).
- Long transient sections of animation or speech overload working memory. Animation beat static images only when sections were short (Wong et al. 2012, R-20; Leahy & Sweller 2011, R-21).
- Pre-training, meaning naming the parts before they move, helps most with complex, fast-paced material (Mayer handbook figures via secondary source, R-15, unverified).

**Not observed for competitors.** The "puzzle clear at second X" field is empty for all 43 rows. There is no B evidence.

**C, from our data and the official definition.** Our viewers leave in the first 1–2 s. That implies the question must be readable within about 1–1.5 s, using one object and at most one label, before any construction lines appear. Test it by comparing stayed-to-watch across otherwise identical openings.

### 5. How do you introduce information progressively?

**A.**
- Segmenting gives small to medium gains (Rey et al. 2019, R-13).
- Signalling, that is highlighting the element being discussed, gives d = 0.38 (Alpizar et al. 2020, R-14).
- Pre-training helps (R-15).
- The transient-information effect argues for short animated steps, each held long enough to be read (R-20, R-21).
- Spoken sentences should stay short, with the key result also on screen (R-21).

**B (thin).** TED-Ed's riddles follow a fixed order at series level: scenario and rules, then an invitation to pause and solve, then the reveal (rows 27–31, C-16). This order recurs across a series with 2.5M–37M views per riddle. The timings were not observed. 3Blue1Brown's monthly puzzles pose the problem and move the solution to a later live session (C-03, C-04). That is progressive disclosure across videos rather than within one.

**C.** Within a Short, use one new element per beat. Highlight it as it is mentioned, and hold it long enough to be read. Never draw construction lines and labels at the same moment.

### 6. When do scene changes help, and when do they confuse?

**A.** In film, cuts that break the *action* change how viewers segment events the most. Cuts that change only place or time have minor effects (Magliano & Zacks 2011, R-22). Viewers often fail to notice match-on-action cuts at all (Smith & Henderson 2008, R-23). Applied to maths: a cut is harmless when the same object carries across it, and costly when the object or the step the viewer was following disappears.

**Not observed for competitors.** Scene changes were observed for one row only: minutephysics' "Taming Infinity", with four chapters listed by Rosetta (row 26). There is no B evidence.

**C.** Keep the mathematical object on screen and continuous through each step. Change scene only when the step changes, and carry the object across the change. Avoid cutting during the first 2 s.

### 7. How do questions and predictions affect attention?

**A.**
- Trying to answer before being taught improves later learning, even when the attempt is wrong. Just seeing the question does not (Richland, Kornell & Kao 2009, R-08; Kornell, Hays & Bjork 2009, R-09).
- Prediction followed by surprise boosts memory in adults (R-05).
- For 9–12-year-olds the benefit appeared only in children with stronger inhibitory control (R-06). That matters for our youngest viewers.
- Curiosity raised by a question carries memory for the answer (R-02).

**B.** 8 of the 39 titles address the viewer with a question. The clearest case is TED-Ed's "Can you solve the ___ riddle?", repeated across five riddles at 2.5M–37M views (rows 27–31). 3Blue1Brown's puzzle Shorts are framed as problems to solve (rows 1–4). This is a repeated pattern, but views are not retention, and most of the evidence comes from one long-running series.

**C.** Whether an explicit on-screen "Predict:" or "Which is bigger?" in the first 2 s raises or lowers stayed-to-watch has to be tested. A question costs reading time, and that time competes with the 1–2 s gate (question 4).

### 8. How do you give a complete payoff without becoming long?

**A, and official.**
- YouTube says relative watch time matters more for short videos (P-17).
- The Shorts feed uses average percentage viewed (P-15).
- Shorts may now run up to 3 min (from 15 Oct 2024; P-06, P-07). Nothing official says longer Shorts do better, and the Shorts lead advised storytelling over hitting a length (P-10).
- In MOOC data, shorter videos were more engaging, with a recommendation of under 6 min (Guo et al. 2014, R-12). That is a different context from the feed.
- The transient-information effect argues for short steps (R-20).

**B.** Two payoff models recur.
- *Closed payoff*: the whole answer in the same video. TED-Ed riddles do this in about 4–5 min (rows 27–31), and minutephysics explains an idea in 1 min 35 s (row 26).
- *Open payoff*: the solution comes elsewhere. 3Blue1Brown's monthly puzzles defer it to a later session (rows 1–4), and Numberphile's Short sends viewers to the full video (rows 6–7).

Both appear among successful examples, so neither is proven better for retention.

**C, from our data.** Our Shorts already hold 83–87% average viewed among those who stay. The body and payoff are not the problem. Do not lengthen them. Spend the effort on the first 2 s.

### 9. What creates a reason to subscribe?

**Official.** Studio reports subscribers gained by content type and per Short (P-09). YouTube recommends linking each Short to a long video, live stream or another Short with the Related Video feature (P-18).

**Not observable for competitors.** Subscriber gains are private, so there is **no B evidence** on what makes people subscribe. Third-party estimates show that even 3Blue1Brown's Shorts average fewer views than its long videos (759K against 1.8M; C-07).

**Our own data (owner-reported).** Long videos bring 12.8 subscribers per 1,000 views, against 3.4 for Shorts. Shorts built on named school rules converted better: Thales 9.3–9.7 per 1,000 engaged views, against 4.9 for a curiosity topic (`own_channel_evidence.md`, n = 3).

**C.** A visible promise of more of the same, useful thing gives a reason to subscribe. For example, a numbered set of school rules ("Rule 3 of 20: geometry rules your teacher uses") with a Related Video link to the next one or to the long video. Measure it as subscribers per 1,000 engaged views.

### 10. How do series drive repeat viewing?

**B.** Named, repeating series appear among the highest-reach examples:
- TED-Ed's riddle collection: same title formula, writer and structure, 2.5M–37M per riddle (rows 27–31).
- 3Blue1Brown's dated monthly puzzle series with an outside partner and live solution sessions (rows 1–4, C-03, C-04).
- Primer's recurring blob simulations: 96.9M (row 34).
- Becker's Animator vs. Animation universe (row 32).

The counter-example is MathVisualProofs. It has a consistent label and topic playlists, but its recent Shorts show low thousands of views (C-13). A series format does not create reach by itself. It multiplies a hook that already works.

**Not observable.** Repeat-viewing and returning-viewer data are private for every competitor. No A-class research tying series to repeat viewing was found or used.

**C.** Give each series a fixed visual signature, a fixed title pattern and an explicit "next" (a Related Video link, P-18). Check returning viewers and subscribers per 1,000 engaged views for series Shorts against one-off Shorts.

## Strongest B-class patterns (and their limits)

1. **The viewer is challenged by name.** "Can you solve the ___?" and "How many…?" titles recur across a very successful series (TED-Ed, 5 rows) and in 3Blue1Brown's puzzles. Limit: it is mostly one channel, and the views are platform plays.
2. **True claims that sound impossible.** Seven of 39 titles say impossible, unsolved, NOT or "everyone gets it wrong". The best-supported is Veritasium's Collatz video at about 45M, a true open problem. Limit: the Vsauce2 view figures in this group could not be paired with titles.
3. **A concrete scenario or object in the promise.** Sugar cubes, a phone number, two circles and a square, prisoners, a bridge (rows 1, 2, 11, 27–30). Limit: the first frames were not seen.
4. **A named series with a cadence or a "next" link.** TED-Ed, 3Blue1Brown monthly, Numberphile Short-to-long, Primer. Limit: no repeat-view data.
5. **Negative pattern: an elegant wordless proof with a plain label stays small.** MathVisualProofs is in the low thousands per Short and Michael Penn's proof is at 9.4K. Limit: channel-level evidence, with few paired counts.

## Channels: verification status

Verified to exist through search:
- 3Blue1Brown, including Shorts. Shorts were moved from @3b1b-shorts to the main channel on 2023-12-06 (C-06).
- Veritasium.
- Morphocular. The channel exists (C-08), but no Short was found.
- Mathemaniac. Only long-form was found. It does not use Manim (PowerPoint, GeoGebra, Mathematica).
- Numberphile.
- Reducible. A GitHub repository holds its Manim code. No Shorts were found.
- Primer, by Justin Helps. No Shorts were found.
- **STEM in Motion**. Verified as "STEM in Motion by Gaurav" (@STEMinMotionbyGaurav). The creator, Gaurav Kannaujiya, is an IIT Bombay software developer and student. The channel uses hand-coded Manim and an AI voiceover (C-22). No individual video title surfaced.
- Andy Math. About 517K subscribers and 2,141 videos as of Feb 2026. Uses Manim.
- MathVisualProofs. Uses ManimGL.
- Mind Your Decisions, by Presh Talwalkar. No Short was confirmed.
- Tipping Point Math, by Prof. Marc Chamberland at Grinnell. No video title was found.
- BriTheMathGuy.

Also found: TED-Ed, minutephysics, Alan Becker, Mathologer, Michael Penn and Vsauce2.

Catriona Agg posts static puzzles on social media (Bluesky and X; 2026 index at C-23). Other channels animate them. She is not a Shorts channel in her own right.

## Not observed or not verified

- **Video content.** First frame, opening narration, when the object appears, when the puzzle is clear, first-insight time, scene changes, final payoff and ending structure were not observed for any confirmed Short.
- **Shorts metrics.** No duration and no reliably paired view count was found for any confirmed YouTube Short.
- **Private data.** Competitors' stayed-to-watch, retention, subscribers gained and returning viewers are private and were not estimated.
- **Missing channel data.**
  - No individual STEM in Motion video was found.
  - No Morphocular, Mathemaniac, Reducible or Primer Shorts were found.
  - No Tipping Point Math video titles were found.
  - No Mind Your Decisions Short was confirmed.
- **Page text.** Full text of official YouTube pages and of the research papers was not read; abstracts and extracts only. Figures marked "via secondary", such as the Mayer handbook effect sizes, were not checked against the original.

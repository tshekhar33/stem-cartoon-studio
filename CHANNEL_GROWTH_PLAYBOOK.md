# Channel growth playbook — Neutron & Numbers

Read this before choosing a topic, writing a script, or packaging any NeutronandNumbers video. For the inside of long videos, `LONGFORM_RULES.md` (the floor test, adopt/ban list and 30-second test) takes precedence. It sits above `RETENTION_PLAYBOOK.md`: that file governs the inside of a video; this one governs what gets made and how it is packaged. Source analysis: Studio Advanced mode lifetime data read 3 Oct 2026, plus the public snapshot in `data/raw/` (30 Sep 2026).

## Why this exists (the numbers)

- Long videos (2 min+): 13% of channel views but 37% of net subscribers — 12.8 subscribers per 1,000 views vs 3.4 for Shorts.
- Long-video medians: 3.6% thumbnail CTR, 32% average viewed. The one hit (This Visualization Makes Calculus Click, tank → rectangle) held 6.0% CTR over 2.8M impressions and 47.8% viewed.
- Shorts lanes by median lifetime views (≥30 days old): complex numbers 21.5k, calculus & analysis 18.5k, geometry & trig 13.5k, algebra 6.3k, physics 3.8k, exam tricks 1.6k.

## 1. Lane

The channel's lane: the why behind rules Class 11–12 and first-year students already use, shown through one object. Calculus, complex numbers, trig and geometry first. Railway-world objects (transition curves, overhead wire, braking) are a test lane.

Out of lane for this channel: SSC/Vedic speed tricks, Hindi exam lessons, railway departmental-exam content, news-led long videos. News may be a Short only, within 72 hours, tied to a lane object, every claim attributed — at most one upload in eight.

## 2. Topic gate (score 1 point each; long video only at 4–5)

- [ ] Do Class 11–12 or first-year students already use this rule?
- [ ] Does the "why" appear as a real question (Math StackExchange, Reddit, comments, class)?
- [ ] Can one picture or motion make the answer feel obvious?
- [ ] Did a Short on it beat ~15k views, or did a small channel get an outlier on it?
- [ ] Can the contradiction be drawn with 0–3 words?

Default source of long videos: our own Shorts outliers (i^i 161k, derivative 112k, x³ cube 100k, log 59k, 0/0 54k, n! vs n^n 54k, uv rectangle 47k, circles 44k).

## 3. Title gate

- [ ] Does the title name one object the viewer already knows plus one tension?
- [ ] Is it 40–60 characters (Shorts ≤50), plain English, read aloud once, spell-checked?
- [ ] Is it free of emoji, hashtags, "99%", "Teachers lied", "No one told you", invented words (Flummox…), and shouting capitals?
- [ ] Does the video actually prove what the title claims (read first and last narration lines together)?
- [ ] Repeat or complement? Median's top videos repeat the title's core on the thumbnail every time (`MEDIAN_TEARDOWN.md`), so this is a Test & Compare question, not a ban. `title_lint.py` only warns on overlap.
- [ ] Does it follow a proven form: "Why [familiar object] [is/does …]", "What [object] really is", or an equation dispute ("… 1 or 9?"), optionally with " – [stance]"? (16 Nov data: the last five "Why …" titles averaged 1.8% CTR against 3.4% for the others; test an outcome promise such as "… Feels Like Cheating" against it; section 8.)
- [ ] Shorts: at most one hashtag (#math); never #vedicmath / #ssc / #harvard on calculus or geometry?

## 4. Thumbnail gate

- [ ] Does one object fill about two-thirds of the frame and read at ~160 px wide?
- [ ] Is the text a small kicker (WHY / WHAT … REALLY IS, up to 3 words) over a heavy payload of up to 4 words or one equation?
- [ ] Does it show the object or equation the viewer recognises? A mystery number alone ("42", "1.4 mm/s") does not say what the video is about.
- [ ] Is there exactly one bright accent, on the surprising thing?
- [ ] Does it use the series template: hero object on the right, text bottom left, series mark top right? The colour scheme (navy + yellow, black monochrome, or black + yellow) is chosen by the Test & Compare run in `MEDIAN_TEARDOWN.md` §8; mock-ups are in `renders/packaging_mocks_v2/`.
- [ ] Have three variants been made for Test & Compare (object + contradiction; same object reframed; no-text)?

## 5. Opening gate (first 10 seconds)

- [ ] Is the title's object on screen at 0.0 s?
- [ ] Is the hook one of: broken rule, prediction bet, checkable small case, impossible picture?
- [ ] Is there one question the viewer could answer wrongly, with no history, theorem name or "today we" before it?

Shorts outline (30–45 s): object + bet (0–3 s) → smallest working case (3–12 s) → one change breaks the prediction (12–25 s) → picture resolves it, one silent second on the result (25–40 s) → cut on the result or next question; Related video link to the long version.

Long outline (6–10 min): broken rule/bet + promise (0:00–0:20) → first small case works (0:20–1:00; Tier 1 or 2 only, never below-floor arithmetic — `LONGFORM_RULES.md`) → harder case breaks it (~1:00) → each section ends in a new failure of the same object → compression object proves the result (70–85%) → one reinterpretation + one larger consequence, end within 20 s of the payoff.

## 6. Narration gate (stock TTS voice is kept)

- [ ] Is the same narrator voice and setting used as the project template specifies?
- [ ] Is there one first-person line, one honest limit, and the standard sign-off?
- [ ] Is there a 0.8–1.2 s silence after the key visual change?
- [ ] Is the script free of: "Have you ever wondered", "Let's dive in", "Today we'll explore", "Boom", "Poof", "Watch closely", "Mind-blowing", "Insane", "literally", "This changes everything", "But here's the thing", "Teachers lied", "No one told you", and any "tap below" before the last 10%?
- [ ] Does the ending land on the result or the next question rather than a recap sentence?
- [ ] Has FACT-CHECK.md been run against the FINAL narration text (counts, dates, years, "proven/disproven" wording, attribution)?

## 7. After publishing (Monday review)

- [ ] Long video day 3 and day 7: is CTR ≥ 3.5% after 5,000 impressions? If not and no test is running, swap the thumbnail.
- [ ] Where is the first big dip in the retention curve, and what script change does it imply?
- [ ] Shorts: are subscribers per 1,000 views ≥ 3? Below that, the topic drifted out of lane.
- [ ] Are long-video subscribers per 1,000 views holding near 12.8?
- [ ] Were the first 20 comments answered and a question pinned?

House targets (recommendations, not platform rules): long videos ≥ 4.5% CTR in week one and ≥ 40% average viewed at 4–6 minutes.

## 8. Data update, 16 Nov 2026 (last 10 long videos, first 24 hours; from Studio's AI)

| Video (as titled on YouTube) | Impr. | CTR | Views | AVD | % viewed | Length* |
|---|---|---|---|---|---|---|
| Why Folding Pizza Fixes a Law of Geometry | 5,280 | 1.02% | 195 | 1:32 | 35.1% | ~4:22 |
| Why Memorizing Trigonometry Identities Is a Mistake | 3,967 | 1.26% | 183 | 1:20 | 22.1% | ~6:03 |
| Why Does The Product Rule 'ADD' Instead of Multiplication | 3,674 | 2.20% | 233 | 1:24 | 27.8% | ~5:02 |
| Is AI About to Rewrite Number Theory | 2,929 | 2.01% | 275 | 1:55 | 37.4% | ~5:08 |
| What is (-1)^Pi? It's way weirder than you think | 2,808 | 4.17% | 438 | 1:12 | 38.7% | ~3:06 |
| This Is Ridiculous! Why Calculus Fails For 1/x (Visual Proof) | 2,234 | 2.51% | 239 | 1:35 | 42.2% | ~3:45 |
| Absolute Value in Calculus: An elegant way to use \|x\| | 2,157 | 2.74% | 265 | 1:31 | 42.4% | ~3:35 |
| Why 0/0 Isn't Impossible: The Speedometer Secret (**our calculus film**) | 1,974 | 1.93% | 204 | **2:11** | 30.5% | ~7:09 |
| This Integration by Parts Shortcut Feels Like Cheating | 1,552 | **4.90%** | 343 | 1:39 | 30.1% | ~5:29 |
| The Hidden Geometry Behind Hyperbolic Functions (**our hyperbolic film**) | 1,217 | 2.96% | 182 | 1:42 | **20.1%** | ~8:29 |

*Length = AVD ÷ % viewed.

What the numbers say (ten videos, so these are leads to test, not laws):
- **Viewers watch about 1:10–2:10 whatever the length.** Longer films get a lower percentage, not many more minutes.
  The first two minutes decide watch time; a long film must earn every extra minute.
- **Our calculus film has the channel's best AVD (2:11)** but a low CTR (1.93%). Our hyperbolic film had the fewest
  impressions and the lowest percentage viewed, with only ~6% at the end.
- **Titles:** the five "Why …" titles averaged 1.8% CTR, the other five 3.4%. The two best (4.90%, 4.17%) promise an
  immediate payoff or a bizarre result ("Shortcut Feels Like Cheating", "way weirder than you think"). Broad or
  abstract statements did worst. This updates the "Why [object] …" form in section 3: test an outcome-promise form
  against it.
- **Openings:** Studio reports a 45–50% loss before 0:30 on slow openings; the best skip greetings and show a
  contradiction or visual problem within 5 s.
- **Search brings views for:** logarithm (1,110) and logarithms (643), Navier–Stokes (531 + 512), trigonometry (440),
  calculus (364). Requested gaps: Euler's identity, intuitive Navier–Stokes, geometric proofs of calculus formulas.
- **The audience also watches:** visual geometric proofs (circle area, tangrams), calculus shortcuts (Feynman's
  trick, integration shortcuts), counter-intuitive paradoxes. Channels: Gravity Assist, Drinking Math, polymathematic,
  Dev Sir (MGD), Math Scribbles, QED Rendered, Transcendental Space, Mathvengers.
- **Audience (28 days):** 89.5% not subscribed; 45% new viewers, so every video must stand alone. India 26%, US 13%.
  Ages 25–34 lead. **77.6% on phones**: text sizes and one-object frames matter more than ever.
- **Discovery:** Browse, then Suggested, then Search. Impressions fade after 24–48 h unless search or suggested
  traffic keeps them going, so search-term topics (logarithm) have a longer tail.

Hyperbolic film retention mapped to the narration (`projects/hyperbolic_functions/audio/timing.json`):

| Studio's mark | Narration at that time | Cause and rule |
|---|---|---|
| Drop 0:00–0:15 (46% left at 0:30) | "This video is about hyperbolic functions, and all of us usually get introduced to them…" then a 9 s sentence reading a formula aloud | Agenda opener. Open on the contradiction instead (`structure_lint.py` S1). |
| Drop 2:39–3:00 | A 10 s sentence repeating the cosh construction for sinh, spoken in words ("the e to the power of x curve and the negative e to the power of negative x curve…") | A repeat said in full. Show the second case fast, with fewer words. |
| Drop 5:03–5:13 | "One more thing you can see: x and y differ by cosh a minus sinh a, which equals…": a side note just after the payoff (the point is on the hyperbola) | A detour after a payoff reads as an ending. Cut it or make it the bridge to the next question. |
| Rewatch 1:17–1:22 | The even part defined: (f(x) + f(−x))/2, shown as the halfway point | A definition that becomes a picture is worth rewatching. |
| Rewatch 3:56–4:01 | "Then why are these functions called hyperbolic?" | The title's question (people may also seek to it). Ask it earlier. |
| Rewatch 7:26–7:37 | Replace x with ix: cos x = cosh(ix) | The climax. Promise it in the first 30 s. |
| End ~6% | "I hope you enjoyed this video. If you have any questions…" at 8:16 | Wrap-up cue. Use a handoff instead (`STUDIO-PLAYBOOK.md` section 10). |

## 9. Asking Studio's AI: idea to upload (prompt chain, 16 Nov 2026)

Paste one prompt at a time in the same Studio chat; each builds on the answer before. Prompts 1–4 come before
recording: bring the answers to Claude, who writes the script and storyboard to `STUDIO-PLAYBOOK.md` section 10, runs
`hook_lint.py`, `structure_lint.py` and the maths checks, and only then is the narration recorded. Prompt 5 runs when
the film is cut (the chapters are known), before upload. Prompt 6 runs seven days after publishing; its answer goes
into section 8 and the lessons ledger.

**1. Idea (trend and demand)**
```
Act as a YouTube strategist for my channel. Use my channel's data (the search terms that bring me views, the channels and topics my audience also watches, my best and worst videos by CTR and retention) and what is trending right now with viewers of math channels like mine. Give me 10 ideas for a 4-6 minute visual math video. For each idea give: the one-sentence promise; the search term or trend it rides, with the evidence from my data or from trends; why my audience would click; how crowded the topic is; and which of my past videos it should perform like. Favour a counter-intuitive result, a shortcut that feels like cheating, or a visual proof of a formula students already use. Rank the ideas by expected watch time per impression (CTR times average view duration), and tell me which one to make first.
```

**2. Thumbnail and title as one package**
```
For idea number [N], write 4 different title and thumbnail packages. Use what my data shows: my high-CTR packages promise a shortcut, a secret or a bizarre result ("Shortcut Feels Like Cheating" 4.9%, "way weirder than you think" 4.17%), my "Why ..." titles averaged under 2%, and 77.6% of my viewers watch on phones. For each package give: the title (under 55 characters); the thumbnail described element by element (the one formula or picture, at most 4 words of text, what is circled or crossed out, the colours); how the title and thumbnail work together without repeating each other; the curiosity gap it opens; and the moment in the first 20 seconds of the video that pays it off. Rank the 4 and say which 2 to run in Test & Compare.
```

**3. Hook that confirms the click**
```
For package number [K], write three versions of the first 30 seconds: the voice-over, plus what is on screen every 5 seconds. Rules: no greeting and no "this video is about"; show the thumbnail's promise within 5 seconds and say it by 20; state what seems broken or what is at stake; end on one question that the video answers only at the end. At most 70 words. For each version, say which of my past openings it resembles and why it should beat the 0:00-0:15 drop on my hyperbolic functions video.
```

**4. Outline for watch time**
```
Now outline the rest of the video, [X] minutes long, for the highest average view duration: 3 or 4 chapters, each harder than the last; a small payoff every 60-90 seconds; a pattern interrupt every 20-30 seconds (say what changes on screen); a bridge sentence between chapters that turns the last payoff into the next question; a climax that answers the opening question; and a final 15 seconds that pitches my next video as an open problem instead of a wrap-up. For each beat give the timestamp, what the viewer sees, the voice-over at about 130-140 words a minute, and the retention risk, using where my past videos lost viewers (slow openings, long formulas read aloud, side notes right after a payoff, wrap-up lines at the end).
```

**5. SEO metadata: keywords, description, hashtags, tags (before upload)**
```
Now research the SEO metadata for this video before I upload it. Title: "[TITLE]". Thumbnail text: "[THUMBNAIL TEXT]". What the video shows: [2-3 sentences]. Chapters: [paste the chapters]. Use my channel's search data (the terms that already bring me views), what people search for on YouTube around this topic right now, and the videos that rank at the top for it. Give me:
1. Keywords: one primary search phrase and 5-8 secondary phrases, each with its evidence (my data, a search trend, or a top-ranking video) and how crowded it is.
2. Title check: is my title searchable as it is? If an important keyword is missing, suggest at most two variants under 55 characters that keep the same hook and promise. No emoji, no hashtags in the title.
3. Description, ready to paste: two opening lines under 150 characters in total that state the payoff and contain the primary keyword (they show in search results and above "...more"); then 3-4 plain sentences that use the secondary phrases naturally; then my chapters exactly as given; then two related videos from my channel and one playlist to link; then a one-line subscribe ask. No keyword stuffing, and nothing the video does not show.
4. Hashtags: exactly 3, for the end of the description (YouTube shows the first three above the title): one broad, one topic, one niche, each with the reason. Never #vedicmath, #ssc or #shorts on this video.
5. Tags: up to 500 characters in total, most important first: the primary phrase, close variants, common misspellings, and related searches my audience makes. Tell me honestly how much tags matter compared with the title, thumbnail and description.
6. A pinned comment that asks a question viewers can answer in one line; which video of mine to put in the end screen and in a card, and at what timestamp.
7. The best day and hour to publish, from when my viewers are on YouTube, and which playlist to add it to.
Finish by ranking items 1-7 by how much each will change impressions and click-through for this video.
```

**6. Day-7 review (after publishing)**
```
It has been 7 days since I published "[TITLE]". For this video give me: impressions, impressions CTR, views and average view duration, compared with my last 10 long videos; the traffic sources (Browse, Suggested, Search, external) and the search terms that brought views; retention at 0:30, 1:00, 2:00 and the end, the three biggest drops and any spikes with timestamps, and how it compares with typical retention for similar videos; which thumbnail won if a Test & Compare ran, with the watch-time share. Then name the single change that would most improve my next video, and the next topic my audience is most likely to watch.
```

Also screenshot the Research tab for the chosen topic ("Searches across YouTube" and "Content gaps"); Studio's AI
says those search logs are not available to it.

**What the metadata can and cannot do** (YouTube Help, checked against our data): the title, thumbnail and the first
lines of the description carry search and suggestion; chapters (from 0:00, at least three, each 10 s or longer) give
Key Moments in Google and YouTube search; the first three description hashtags show above the title, and more than
60 hashtags makes YouTube ignore all of them; YouTube says tags play a minimal role, mostly for common misspellings,
and allows 500 characters. So spend the effort on prompts 2 and 5's title, description and chapters, not on tags.

## 10. Packaging without Studio's AI (from 24 Nov 2026)

The owner's finding: Studio's AI writes hooks and outlines that work (the trig shortcut film, built from its hook and
outline, reported about 67 % retention and about 44 % average viewed), but its titles and thumbnails do not. From now
on Claude drafts and renders the package **before** the hook, and Studio's prompt 3 is given the chosen package, so the
first 20 seconds pay it off.

**The method.**
1. **Evidence first.** Measure the search phrase (vidIQ or Studio's Research tab), list the top results' titles, and
   check this file's CTR data.
2. **One title.** Open with the search words, then make the promise: a bizarre but true result, a secret, a shortcut
   or a clarity claim ("This Visualization Makes Calculus Click", 6.0 %). Never start with "Why"; never copy
   another channel's title. Run `title_lint.py`; 40–60 characters.
3. **Three thumbnails for Test & Compare.** All three show the same object and do not repeat the title:
   - the contradiction the viewer has felt;
   - the same object with the bigger claim;
   - no headline.
4. **Build them in `covers.py`**, with every value from the film's maths check. Check them in
   `legibility_160px.png`, the dark and light feed mock-ups, and a search-results mock-up beside the top titles.
5. **Write the hook to the package.** Give Studio prompt 3 the chosen title and thumbnail. The thumbnail's picture
   opens the film within 3 seconds, and the title's claim is paid off by 15–20 seconds.
6. **Log the result** in the ledger below on day 3 and day 7. Swap the title if CTR is under 3.5 % at 5,000
   impressions after the thumbnail test has settled.

**Packaging ledger** (fill in from Studio; the next package is chosen from these rows):

| Video | Title form | Thumbnail that won | Impressions (day 7) | CTR | Avg viewed |
|---|---|---|---|---|---|
| The Trig Shortcut That Feels Like Cheating | shortcut | ? | ? | ? | about 44 % (owner, 24 Nov) |
| The Chain Rule Is Way Weirder Than You Think | bizarre result | ? | ? | ? | ? |
| The $1M Riemann Trap: Solved at Last? | news question | ? | ? | ? | ? |

## 11. Data update, 6 Dec 2026 (28 days of long videos, from Studio's AI; read by Claude)

**The numbers (owner's paste, 6 Dec):**
- 10,193 long-form views (typical range 3,200–17,300), 111.4 hours, 39.35 % average viewed.
- Average view duration 1:42, up 7 %.
- Views down 35 %, with two fewer uploads; channel CTR 2.49 %. A view-counting update on 16 Nov blurs the
  comparison.

| Traffic | Share | CTR |
|---|---|---|
| Home / Browse | 78 % of views | 3.95 % |
| Suggested | 44 % of impressions | 0.92 % |
| Channel pages / playlists | small | AVD 2:38 / 2:06 (longest watchers) |
| End-screen arrivals | small | 3:23 average watched (69.4 %): the best traffic we have |

| Video (as titled) | Length | Views | CTR | Viewed |
|---|---|---|---|---|
| Claude "Solved" Riemann Hypothesis?—Here's the Catch | 3:09 | 2,830 | 3.94 % | 52.65 % |
| You Truly Don't Understand What The Chain Rule Is | 3:14 | 1,315 | 3.68 % | 41.68 % |
| The Most Controversial Power in All of Mathematics (Visualized) | ? | 1,029 | ? | ? |
| The Hidden Geometry Behind Hyperbolic Functions | 8:33 | ? | 2.32 % | 29.69 % |
| Why 0/0 Isn't Impossible: The Speedometer Secret | 7:09 | ? | ? | 27.92 % |
| All of Math Explained In Only 8 Minutes With One Number (the hub, 1 day old) | 7:43 | ? | ? | 25.92 % |
| The Fractal Paradox That Broke Classical Geometry (Visualised) | ? | ? | 0.63 % | ? |

**What holds up (it agrees with section 8 and with our own films), now rules:**

1. **3:00–5:30 for one idea.**
   - The two best films ran just over 3 minutes and held 42–53 %.
   - Viewers still watch about 1:40–2:10 whatever the length (section 8). A long film loses percentage, not minutes.
   - The series films stay at 3:30.
   - 7 minutes or more only for a broad, many-topic film, like the hub.
2. **No format tags in titles** ("(Visualized)", "(Visual Proof)"). The fractal title with one drew 0.63 %. A
   parenthetical that adds a claim is different: "In This City, Pi Equals 4 (And It's Not a Trick)" scores 93 against
   88 for our film 1 title (vidIQ, 6 Dec).
3. **Frame one moves; the stakes come in under 10 s.** Both films that held 76–80 % at 0:15 open on a concrete action
   or number ("Turn this first gear once…"). Definitions and setup questions lose a third by 0:15. `hook_lint` and
   `structure_lint` S1 already gate this; now the first frame must be moving too.
4. **Pitch the next film before the wrap-up.** Retention falls 15–20 points in the last 15–20 s, yet end-screen
   arrivals are our best viewers. So:
   - the last spoken line names the next film's object;
   - no summary and no sign-off after it;
   - the end screen runs at most 12 s and shows the next film's object, moving.
5. **Ask the comment question mid-film.** Put it at about 40–60 % of the runtime (1:40–2:00 in a 3:30 film), as a
   prediction ("guess before I show you"), while most viewers are still there. The end prompt goes into the pinned
   comment instead.
6. **Series and playlists.** Playlist and channel viewers watch longest. Keep every series film in one playlist, link
   the playlist in each end screen, and make each film's last line set up the next.

**Read with care:**
- **Suggested CTR of 0.92 % is low, but Suggested CTR is low everywhere** (small thumbnails among similar videos). Two
  things move it:
  - **Placement:** the title uses the phrase its neighbours use ("Pi Equals 4").
  - **Contrast:** the thumbnail differs from theirs at 160 px. Film 1's "true, not a trick" tick against every
    neighbour's "π = 4 ?" is that idea.
- **The "turning" callback** (remind viewers at each chapter how this experiment links to the theme) is right for
  many-topic films (the hub, the finale). One line and one visual at each transition.
- **One day of the hub's data proves nothing.** 25.92 % viewed at 7:43 is about 2:00 average, the same minutes as our
  short films. Judge its package by the rule in `series/map_of_maths/OUTLIER-PLAN.md`: CTR at 5,000 impressions, and
  under 3.5 % means swap the thumbnail, then the title.

## 12. Thumbnails: draw the family's genre (added 7 Dec 2026)

The hub film's live thumbnail (six equal tiles, each reading 3.14159) stalled at 2.85 % CTR. The study in
`projects/all_of_math/THUMBNAIL-TEARDOWN.md` judged the niche's outliers on views against channel size, not on tool
scores, and found this:

1. **Every title belongs to a family, and each family has a visual genre that viewers recognise in the feed.**
   - The "ALL OF MATH explained" family uses three: a giant word over a wall of glowing formulas, a ladder of levels
     with faces that crack, or a labelled grid.
   - The "why π…" family uses a black ground, serif maths, π as the answer, and a "Why?" or "HOW?" with an arrow.

   Draw ours in the genre of the family the title is in, then add one twist of our own.
2. **One hero fills the frame:** a word across the full width, or a symbol two thirds of the frame tall.
3. **High contrast and few colours:** black, one neon and white; saturated columns; or saturated icons on white.
   Never mid-tone on mid-tone, as our navy tiles were.
4. **A face with an emotion beats no face.** Pip can carry this: amazed, or cracking level by level.
5. **School objects everyone has met** (πr², a² + b² = c², a sine wave, a bell curve) say "maths class, done better"
   before a word is read.
6. **Very few words, and not the title's.** The picture names the topic; the title sells the angle.
7. **A grid is not a genre on its own.** It works with labels, a header and variety; without them it reads as a
   data table.
8. **Our own breakout look** (one luminous object on black, no text) stays in every test as the control.
9. **The owner's own hand comes first** (learned 9 Dec 2026 from the dark-style films; details in
   `projects/riemann_proof_packaging/STYLE-NOTES.md`).
   - An Anton headline: white, with the key line in yellow, two to four words, as an equation or a question.
   - One neon hero.
   - A dashed yellow circle and a curved arrow.
   - Labelled devices.
   - Nu (with his orbit) reacting at the edge.

   Borrow a family's method inside this hand; never replace the hand with another channel's.

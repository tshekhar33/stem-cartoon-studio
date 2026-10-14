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
- [ ] Does it follow a proven form: "Why [familiar object] [is/does …]", "What [object] really is", or an equation dispute ("… 1 or 9?"), optionally with " – [stance]"?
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

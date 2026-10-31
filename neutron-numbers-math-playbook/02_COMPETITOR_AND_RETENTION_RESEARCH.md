# 02: Competitor and retention research

This file brings four bodies of evidence together and states what each lets us decide:
- competitor visual-math videos (`research/video_analysis/competitor_research.md` and `competitor_videos.csv`, 43 rows);
- YouTube's own Shorts metric definitions (`research/video_analysis/platform_metrics.md`);
- our own Studio numbers (`research/video_analysis/own_channel_evidence.md`);
- the learning-science literature (`research/learning_science/learning_science.md`, LS §n).

The sources are registered in `research/source_register/video_sources.csv` (P = official platform, C = competitor data, R = research, T = third-party commentary) and `learning_sources.csv` (LS-, MC-).

## Evidence classes

- **A**: published research, or measurable official evidence.
- **B**: a pattern repeated across several successful videos in our sample, or in our own data.
- **C**: a plausible hypothesis, to test under `08`.

No class-A or class-B statement here rests on a competitor's retention data, because that data is private.

## 0. What could not be observed (read first)

- **No competitor video was watched.** youtube.com and every other video host were blocked from this environment (DNS failures; Reddit refused). The network policy is set in the environment's settings, not by the playbook. Everything about competitors comes from search-engine extracts: titles, URLs, descriptions, and some view counts and dates.
- **First frames, opening narration, when the object appears, scene changes and payoff timing:** not observed for any confirmed Short. The CSV says "not observed" in those columns rather than guessing.
- **Competitors' stayed-to-watch, retention curves, subscriber gains and returning viewers** are private. None of them are estimated anywhere in this playbook.
- **View counts:** 15 rows have one, and **none is a confirmed Short**. Since 2025-03-31, Shorts views count every start and replay (`platform_metrics.md` §2), so a view count measures reach, not retention.
- **What a session with video access should do first:** watch the first 3 s of 20 named competitor Shorts and fill the empty CSV columns. This is the single biggest gap in this file. The owner can do it by hand, or allow the video hosts in the environment's network settings.

## 1. What the platform measures (official, via search extracts)

| Fact | Class | Consequence for us |
|---|---|---|
| The Shorts feed reports **Shown in feed** and **Stayed to watch** ("stayed to watch past the initial seconds"). The seconds threshold is **not published** | A (official) | Stayed to watch is our primary hook metric (`08` §1). Do not chase a guessed threshold |
| The feed weighs whether viewers choose to view, then average view duration and average percentage viewed. Relative watch time matters more for short videos | A (official) | Fix the gate first. Our body retention is already strong |
| Views count every start and replay from 2025-03-31; "engaged views" keep the old definition. From 2026-08-24, views count from the first frame in all formats | A (official, via press for some details) | Use engaged views as the denominator (`08` §1) |
| Shorts may run up to 3 minutes (from 2024-10-15) | A (official) | Length is a choice, not a cap. No official claim says longer does better |
| The Related Video link connects a Short to a long video or to another Short | A (official) | The series spine and long-form bridge (`03` §6) use it |
| "Aim for 70–80% viewed" and similar benchmarks | Third-party only | Not used. We use our own rolling baseline (`08` §2) |

## 2. Our own evidence (the strongest evidence we have about our audience)

| Finding | Data | Class |
|---|---|---|
| Losses happen at the gate, not in the body | Stayed to watch 51–64.5%, but average viewed 81–87% on all 3 measured Shorts | B (n = 3, consistent) |
| An impossible claim against a known rule held best | Triangle 62–64.5% vs 51–58% | C (n = 1 per hook type) |
| Named school rules convert to subscribers | Thales 9.3–9.7, inscribed angle 7.0, triangle 4.2–4.9 subs per 1K engaged | B− (n = 3) |
| Long videos convert about 4× better than Shorts | 12.8 vs 3.4 subs per 1K views (channel lifetime) | B |
| Stayed-to-watch falls as reach widens | Thales 58 → 54 → 51% (days 3–9) | B (one video) |

There is no audience-geography data, so the US/UK pivot has no baseline (`own_channel_evidence.md` §3). Collect it before reading any US/UK effect into the numbers.

## 3. Competitor patterns (B unless stated) and what we do with them

| # | Pattern in the sample | Evidence (rows in `competitor_videos.csv`) | Limit | Our decision |
|---|---|---|---|---|
| 1 | **The viewer is challenged directly.** "Can you solve…?", "How many…?" | TED-Ed riddles, 2.5M–37M plays (rows 27–31); 3Blue1Brown puzzles (rows 1–4) | Mostly one series; plays are not retention | Hook H4, quick bet (`strategy/retention_system.md` §3); tested by E1 and E2 |
| 2 | **True claims that sound impossible** ("No One Can Solve", "impossible", "NOT") | 7 of 39 titles; Veritasium Collatz about 45M (row 33) | View figures are mostly long-form | Hook H1 is the default, re-tested by E1 and E2. **Only true claims**, and the condition is named in the Short (LS §14) |
| 3 | **A concrete object or scenario in the promise** (sugar cubes, two circles and a square) | Rows 1, 2, 11, 27–30 | First frames not seen | Frame 0 shows one familiar object (`03` §3) |
| 4 | **A named series with a "next"** (TED-Ed, 3Blue1Brown monthly, Numberphile Short-to-long) | Rows 1–7, 27–31, 34 | No repeat-view data | Five families with badges and Related Video links (`03` §6, `09`) |
| 5 | **Negative: elegant wordless proofs with plain titles stay small** | MathVisualProofs low thousands per Short (C-13); Michael Penn 9.4K (row 38) | Few paired counts | The picture alone is not the hook: every pilot pairs a visual proof with a stated claim and spoken narration |
| 6 | **A trust risk for faceless TTS channels** ("AI slop is flooding maths YouTube") | Mathemaniac essay (row 12, C-24) | One essay; an opinion, not data | Zero-error gate (`05`), no hype words, conceptual "why" in every Short, consistent identity, AI-narration disclosure where policy requires (LS §14) |

### Where the gap is

Two findings together describe the opening for this channel:
- Popular math explanation videos are generally **accurate but weak on conceptual meaning** and on linking representations (Thurm 2025, LS-122; B as a differentiator).
- Elegant visual proofs **without a hook** stay small (pattern 5).

So the position is **a hook that stops the scroll, then a visual proof that explains why, tied to a named school rule**. Few channels in the sample do all three at once. That last claim is C: the sample is search-biased and frames were not observed.

## 4. Retention answers (the brief's ten questions, condensed)

The full answers, with sources, are in `competitor_research.md`. This table gives the decision each answer leads to.

| Question | Best evidence | Decision (where it lives) |
|---|---|---|
| 1. Which opening images stop the scroll? | Motion onset captures attention (A, R-11); gist extraction is fast for *familiar* scenes (A, R-10); own data (C) | Frame 0 moves, shows one familiar object and states a claim (`retention_system.md` §2) |
| 2. Curiosity without false claims | Information gap (A, R-01); clickbait lowers credibility (A for headlines, R-24) | Only true claims; close the gap inside the Short; banned hooks (`retention_system.md` §3) |
| 3. Which surprises teach? | Expectancy violation plus prediction (A/B); representational animation d = 0.37 (A); seductive details g = −0.33 (A) | The surprise must *be* the mathematics (`03` §2, LS §6, §12) |
| 4. How fast must a diagram be understood? | Threshold not published (official); transient-information effect (A) | Claim readable in ≤ 1 s, ≤ 8 words, one object (`03` §3) |
| 5. Progressive information | Segmenting (A), signalling d = 0.38 (A), pre-training (A) | One new element per beat; label on the object (`03` §4) |
| 6. Scene changes | Action-breaking cuts cost the most (A, film research) | One continuous object; cut only between beats (`03` §4.1, E3) |
| 7. Questions and predictions | Pretesting (A in labs); prediction then surprise (B) | S3 structure; feasible binary guesses; E1 (`03` §2) |
| 8. A complete payoff without length | Relative watch time (official); our body retention is strong (B) | Do not lengthen; one-sentence explanation plus a named rule (`03` §5, E4) |
| 9. A reason to subscribe | Related Video (official); own data: school rules convert (B−) | Series spine, named rules, long-form bridge (`03` §6) |
| 10. Series and repeat viewing | Named series among top reach (B); a series multiplies a working hook but does not create one (counter-example C-13) | Families plus retrieval Shorts; measure returning viewers (`08`, `09`) |

## 5. What remains unknown (and how to find out)

| Unknown | Why it matters | How to resolve |
|---|---|---|
| Competitor first frames and first 3 s | The main input for hook design | Manual viewing log of 20 Shorts (columns already in the CSV), or allow the video hosts in the network settings |
| Our retention curves | Patterns B and C in `08` cannot be diagnosed without them | Export from Studio for every Short (`08` §1) |
| Audience geography | The US/UK pivot has no baseline | Studio → Audience, now and monthly |
| The stayed-to-watch threshold | Defines what "the gate" is | Not published; work with the relative metric only |
| Whether H1 beats H4 for *our* audience | Default-hook choice | E1 and E2 |
| Whether a pad bed under narration costs attention | The evidence says no music under narration; the house mix has a quiet pad | E11 |

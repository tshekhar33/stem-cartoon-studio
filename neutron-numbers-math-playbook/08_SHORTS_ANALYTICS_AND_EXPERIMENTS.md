# 08: Shorts analytics, diagnosis and experiments

The goal is to improve continuously, not to publish more. Every Short is logged, diagnosed against our own baseline, and either tests one variable or holds all variables at the current default.

- Files:
  - `analytics/tracking_template.csv`: the columns for every snapshot.
  - `analytics/channel_history.csv`: data already on record.
  - `analytics/experiments/E*.md`: one file per running experiment.
- Metric definitions come from YouTube's own documentation, summarised with sources in `research/video_analysis/platform_metrics.md`. Re-check them each quarter, because YouTube renames and redefines Shorts metrics. One example: from 2025-03-31, Shorts "views" count starts and replays, while "engaged views" keep the earlier definition. Verify this date in `platform_metrics.md` before relying on it.

## 1. What to record, and when

**Snapshots** at day 3, day 7 and day 28 after publishing. Fill one row per snapshot in the tracking CSV. Stayed-to-watch falls as a Short reaches colder audiences (Thales: 58% → 54% → 51% from day 3 to day 9). So compare videos at the same day or similar reach, never a day-3 number against a day-28 number.

| Metric (Studio) | Why we track it | Notes |
|---|---|---|
| Shown in feed | Exposure; the denominator for viewed vs swiped | Shorts-feed specific |
| **Viewed vs swiped away** (stayed to watch) | **Primary hook metric.** It measures frame 0 and the first 1–2 s | Not the same as impression click-through. Do not use CTR as the Shorts-feed measure |
| Views, engaged views | Reach. Engaged views is the more stable denominator after the 2025 view-count change | Record both |
| Average view duration / average percentage viewed | Body quality | Read together with length |
| Audience retention curve | Where viewers leave. Read the 3 s, 15 s and 30 s values plus the first big dip, and map the dip to the beat on screen | Export or screenshot every time |
| Likes, comments, shares | Satisfaction and discussion | Count "meaningful comments": ones about the mathematics, or the practice question |
| Subscribers gained | Conversion | Divide by engaged views: **subs per 1K engaged** is our conversion metric |
| Returning viewers | Whether the series works | When Studio reports it |
| Traffic sources | Shorts feed vs search vs browse vs channel | A Short that lives in search behaves differently |
| Geography, age | Whether the US/UK pivot is reaching the US/UK | No baseline exists yet. Collect it now |

## 2. The baseline (no universal thresholds)

YouTube publishes no "good" stayed-to-watch value, and competitors' values are private. All judgements use **our own rolling baseline**: the median of our last 8 Shorts at the same snapshot day. Until 8 exist, use the recorded Euclid Shorts:

| Day-3 to day-5 range on record | Value |
|---|---|
| Stayed to watch | 51–64.5% (median 58%) |
| Average viewed | 81–87% |
| Subs per 1K engaged | 4.2–9.7 |

These are starting points to beat, not benchmarks. Re-compute the baseline after every 4 new Shorts.

## 3. Diagnosing viewer loss (hypotheses to investigate, not verdicts)

| Pattern | Signal (vs baseline, same day) | Investigate first | Candidate fixes (one at a time) |
|---|---|---|---|
| **A. Heavy immediate swipe-away** | Stayed to watch ≥ 5 points under the baseline | Frame 0 at 360 px: is one object recognisable? Is the claim readable in under a second? Do the first 3 spoken words carry tension? Topic familiarity; audience targeting (geography) | Re-cut the first 2 s: stronger claim, bigger object, motion on frame 0. Then test a different hook type (E1, E2) |
| **B. Stays at first, leaves early** (big drop in the first 25% of the length) | Retention at 15 s ≥ 15 points under the baseline, while stayed-to-watch is near the baseline | A gap between the hook and the content, delayed explanation, setup before anything happens, an unclear diagram | Cut the setup. Show the first micro-payoff by 8–10 s. Make sure the hook's promise is visibly pursued |
| **C. Middle drop** | A dip steeper than the baseline curve inside the middle third | Repetition, a static diagram, a confusing transition, too many new symbols, no intermediate reveal | Add a prediction or guess at the dip. Remove a beat. Keep the object continuous through the transition (E3) |
| **D. Strong completion, weak subscriptions** | Average viewed ≥ the baseline, subs per 1K engaged ≤ 0.6 × the baseline | Topic relevance to students. Is it a school rule or a curiosity? Satisfaction; a clear reason to return (series, continuation) | Move toward named school rules. Add a continuation hook in the pinned comment. Use a series badge, title family and playlist |
| **E. Good metrics, little distribution** | Stayed-to-watch and average viewed ≥ the baseline, but shown-in-feed is low | Topic breadth and timing (seasonality). Is the title searchable? | Do not change the format. Try adjacent topics in the same family |
| **F. Confused comments** | Several comments misread the claim | The wording of the claim, or a missing condition | Fix the script and add a pinned clarification. A verification re-check is mandatory |

Read each pattern from at least two Shorts, or one Short with an extreme value, before acting. One Short is a hint, not a diagnosis.

## 4. Experiments (one variable at a time)

**The constraints.**
- There is no native A/B testing for Shorts, so we use matched comparisons.
- Samples will be small. Traffic and recommendation vary from video to video, and topic is a confound.

**Designs we use.**
1. **Alternating series (ABAB).** Within one series, alternate variant A and variant B on comparable topics. Keep everything else fixed: voice, length band, style, sound, posting time.
2. **Matched pairs.** Two Shorts on sibling concepts (the same family and difficulty) differing in one variable.
3. **Re-cut (hooks only).** Re-render only the first 3 s of a built but unpublished Short, and publish whichever variant the experiment assigns.
   - Never re-upload the same Short with a new hook. Duplicate uploads risk being treated as reused content, and they split the data.

**Reading results.**
- Report each arm's median and range at the same snapshot day.
- Act only when every B-arm Short beats the paired A-arm Short, or the medians differ by at least 5 points with n ≥ 4 per arm.
- Otherwise, record "inconclusive" and keep the current default.
- Never change two variables in one comparison.

| ID | Hypothesis (C-class: ours to test) | Variable | Primary metric | Design | Decision rule |
|---|---|---|---|---|---|
| E1 | An immediate visual reveal (the result is visible at 0–2 s) beats a prediction-first opening ("guess before I show you") | Opening type | Stayed to watch | ABAB, 4 + 4 | The winner becomes the default opening for its structure type |
| E2 | A misconception hook ("most people say 6; it's 3") beats a question hook | Hook framing | Stayed to watch; retention at 15 s | Matched pairs, 3 pairs | Same |
| E3 | One continuous object keeps the middle better than multiple scenes plus B-roll | Scene structure | Middle-third slope; average viewed | ABAB, 4 + 4 | Keep B-roll only if not worse |
| E4 | A short version (about 25–30 s) gives higher average viewed and no loss in subscriptions vs about 40–45 s | Length (same concept family) | Average viewed; subs per 1K engaged | Matched pairs, 3 | Adopt the shorter form if subs hold within 20% |
| E5 | An earlier payoff (aha by 50% of the length, then an application) beats a late payoff (aha at about 75%) | Payoff position | Retention after the aha; average viewed | ABAB | — |
| E6 | Adding a second application ("now use it: …") raises subscriptions | Application beat | Subs per 1K engaged; comments | Matched pairs | Keep it if subscriptions rise and average viewed drops by less than 3 points |
| E7 | Speed 1.00 with longer pauses beats 1.08 with short pauses | Voice pacing | Average viewed; retention at 15 s | ABAB | — |
| E8 | A practice-question ending (exam line, then a pinned question) beats a pure loop ending | Ending | Subs per 1K engaged; comments | ABAB | — |
| E9 | Delta at the hook has no effect, or hurts, vs no character | Character | Stayed to watch | ABAB | Drop Delta if it is worse or no better |
| E10 | Sound v2 (sparse cues) vs voice and pad only | Sound | Average viewed | ABAB | Keep the simpler option if it is not worse |
| E11 | Removing the pad bed (voice and sparse cues only) does not lower average viewed. The learning evidence favours no music under narration (LS §15 rule 1, A) | Bed | Average viewed; retention at 15 s | ABAB, 4 + 4 | Drop the pad if voice-only is not worse |

Run **at most one experiment at a time per series**. The 12-week roadmap (`09`) assigns one primary experiment per week.

## 5. Decision rules

| Decision | When |
|---|---|
| **Keep a format** | Two or more Shorts in it are at or above the baseline on stayed-to-watch and subs per 1K engaged |
| **Rework the opening** | Pattern A on two Shorts of a format. Change frame 0 and the first line only; keep the body |
| **Shorten the setup** | Pattern B. Cut beats before the first micro-payoff until it lands by 8–10 s |
| **Change the visual representation** | Pattern C at the same beat type twice, or confused comments about the picture |
| **Simplify the concept** | Patterns B and C together, plus comments asking basic questions. Move prerequisite material to its own Short |
| **Split into a two-part or long version** | The verified explanation needs more than about 60 s, or more than 2 dependent steps after the hook |
| **Expand into a series** | One Short at 2× or more the baseline views with baseline-or-better subs per 1K engaged. Make a same-object follow-up next (the Thales rule) |
| **Stop a format** | 4 Shorts below the baseline on both primary metrics, with no improving trend. Archive the format and its reason in this file |

Every decision is logged with its date, the evidence (row ids in the tracking CSV) and the rule that fired.

## 6. Weekly review (30 minutes)

1. Fill the day-3, day-7 and day-28 snapshot rows due this week.
2. Update the baseline if 4 new Shorts have arrived.
3. Classify each new Short by pattern (A–F), with screenshots of the retention curves.
4. Update every running experiment's file. Close it if its decision rule has fired.
5. Write one line per decision in the decision log below.

## 7. Decision log

| Date | Decision | Evidence | Rule |
|---|---|---|---|
| 2026-10-13 | Adopt the impossible-claim hook as the default | Triangle at 64.5% vs Thales at 58% (n = 1 each) | Early heuristic. It predates this system; re-test under E1 and E2 |
| 2026-10-24 | Sound v2 (sparse) replaces hit-per-change sound | Owner review: "too hectic and loud"; no metrics | Owner decision; E10 checks it |

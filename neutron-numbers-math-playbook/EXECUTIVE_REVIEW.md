# Executive review: Neutron & Numbers Visual Mathematics Playbook

**Date:** 2026-10-31. **For:** the channel owner. **Status:** for review; nothing is published or merged.

## 1. The short version

1. **The problem is the first 1–2 seconds, not the explanation.**
   - On every measured Short, 35–49% of viewers swipe away (stayed to watch 51–64.5%).
   - Viewers who stay watch 81–87% of the video.
   - Every recommendation here starts from that (B, n = 3).
2. **The opportunity is "hook + visual why + named school rule".**
   - Popular math videos are accurate but weak on meaning (Thurm 2025, B).
   - Beautiful wordless proofs with plain titles stay small (B).
   - Our best subscriber converters were named school rules: Thales at 9.3–9.7 subs per 1K engaged views (B−).
3. **The curriculum core is shared.** 128 of 165 atlas concepts serve both US and UK students. GCSE Higher topics (circle theorems, sine and cosine rules, conditional probability, transformations) line up with US Geometry and Algebra II.
4. **15 pilots are ready for production at script stage.**
   - Three have proof-of-concept renders that pass the safe-zone and freeze gates.
   - Verification caught three false or incomplete claims before production.
   - None is production-ready: there is no narration, sound or master yet.
5. **The biggest blind spot is that no competitor Short could be watched** (hosts blocked). Hook design rests on our own data and on research, not on competitor first frames.

## 2. Top topics (from the 165-concept atlas)

Top of the ranked backlog, with why each matters:

| Rank | Concept | Why it is near the top |
|---|---|---|
| 1–2 | **Difference of squares; (a + b)² ≠ a² + b²** | The most confident algebra error (A for over-linearisation); one square explains three identities |
| 3 | **Why the inequality sign flips** | A rule every Algebra I/GCSE student memorises without a reason; a mirror at zero explains it in one move |
| 4 | **Twice as big is 8 times as heavy** | The illusion of linearity (A); a cube splitting into 8 is instantly readable |
| 5 | **Thales, "Always 90°"** | Already published: the best subscriber converter. Its same-object follow-ups (P05 sine rule, the converse) inherit it |
| 6–7 | **Pythagoras by rearrangement; circle area by peeling** | Core formulas whose "why" is a single transformation |
| 9 | **Perpendicular slopes multiply to −1** | A rotation of one slope triangle *is* the proof |
| 11 | **Mean vs median** | A real-world misreading; the balance-beam model is exact |
| 12 | **Completing the square, literally** | The name becomes the picture; continues the (a + b)² square |
| 14 | **Conditional probability ("most positives are false")** | GCSE Higher and US S-CP; strong A-class misconception; natural frequencies make it exact |

The full ranking is in `06_RANKED_EDITORIAL_REPORT.md`. The weights are editorial, and `08` replaces them with data.

## 3. The strongest visual-compression opportunities (one transformation, one rule)

| Transformation | Rules it compresses | Pilots / atlas IDs |
|---|---|---|
| **Shrink a polygon to a point** (angles survive scaling) | Exterior sum 360°, interior sum (n − 2)·180°, each angle of a regular n-gon | P02 |
| **Slide a vertex along its circle** (the inscribed angle is constant) | Inscribed angle, Thales, the sine rule (= 2R), and the obtuse case | P05 (+ published Thales and inscribed angle) |
| **One square cut into pieces** | (a + b)², difference of squares, completing the square, double brackets | P01 → ALG-ID-DIFFSQUARES → P09 |
| **Rotate a slope triangle 90°** | Perpendicular gradients, the slope criterion, the distance formula setup | P07 |
| **A mirror at zero on the number line** | Inequality flip, negative × negative, |x| | P15, NUM-NEG-TIMESNEG |
| **Peel or unroll** | Circle area from circumference; the cone's curved surface | P06, MEN-SA-CONE |
| **Compass swing** | SSA ambiguity, RHS, the sine-rule ambiguous case | P12 |
| **Balance beam / natural-frequency area** | Mean as balance point; Bayes without a formula | P08, P11 |

The rigs carry over between Shorts. Each transformation is built once in `nn_kit` style and reused, which lowers production cost and builds the series identity.

## 4. The first five new Shorts, and their payoffs

The order follows `09` weeks 1–3, alongside the already-built CPX-1 and sin → cos.

| # | Short | Hook (frame 0) | Payoff the viewer leaves with | Why it goes first |
|---|---|---|---|---|
| 1 | **P01 Why (a + b)² isn't a² + b²** | The myth in red, struck to ≠ at 0.5 s, beside a square with two empty gaps | "(a + b)² = a² + 2ab + b²: the two ab pieces are what people forget" | PoC done; the strongest misconception; starts the algebra chain |
| 2 | **P02 Every polygon turns you exactly once** | A walker already moving on a pentagon: "One full turn" | "Outside angles add to 360° (convex); a decagon's are 36°, so the inside is 144°" | PoC done; the purest visual compression; the Thales-type instruction hook |
| 3 | **P13 Up 20%, down 20%** | A bar growing from 100: "+20%, then −20%" | "Percent changes multiply: 1.2 × 0.8 = 0.96, a 4% loss in either order" | Short (32 s), cheap; the misconception arm of E2 |
| 4 | **P05 The sine rule is hiding in a circle** | Triangle in its circle, a vertex sliding; "GCSE Higher" tag | "a/sin A = b/sin B = c/sin C = 2R, the circle's diameter" | PoC done; same-object follow-up to the best converter |
| 5 | **P04 Roll 6 dice: is a six guaranteed?** | Six dice tumbling; YES / NO chips | "For 'at least one', work out 'none' and take it from 1: about 2 in 3" | The question arm of E2, matched with P13 |

## 5. Swipe-away fixes (ranked by expected value; all to be tested)

1. **Frame 0 is the object, already moving.** No title card, no build-in. The object is ≥ 40% of the safe width and readable at 360 px. *All three PoCs do this.*
2. **The claim fits in ≤ 8 words and lands in the first 3 spoken words.** Cut any setup sentence.
3. **An impossible-but-true claim against a known rule** is the default opening (our best stayed-to-watch, 62–64.5%; n = 1). Never a false gotcha.
4. **Name the school rule early** (kicker or caption, e.g. "GCSE Higher"). It costs no time and may help both the stay decision and conversion (C).
5. **Remove off-topic openings and decorative motion.** Seductive details do the most damage early (A).
6. **Check the audience before blaming the hook.** If geography or traffic source changed, a hook fix may not be the answer (`08` pattern A).

The re-cut playbook (one change per Short, never re-uploading) is in `strategy/retention_system.md` §6.

## 6. Experiments to run first

| Order | Experiment | Why first |
|---|---|---|
| Week 1 | **E0 baseline:** export retention curves and geography | Patterns B, C and E cannot be read without curves; the US/UK pivot has no baseline |
| Weeks 2–3 | **E2:** misconception hook (P13) vs question hook (P04), matched pair 1 | The two most-used hook framings in the pilots |
| Weeks 4–6 | **E1:** reveal-first vs prediction-first openings (P09/P10, P06/P03, DIFFSQUARES/P14) | Decides the default opening for each structure |
| Week 7 | **E8:** exam-line ending vs loop ending | Targets subscriber conversion, where our Shorts trail long videos (3.4 vs 12.8 per 1K) |
| When a Short is free to vary | **E11:** pad bed vs voice-only | The learning evidence says no music under narration (A); the house mix has a quiet pad |

Decision rule: act only when every B-arm Short beats its pair, or the medians differ by ≥ 5 points with n ≥ 4 per arm. Otherwise record "inconclusive" (`08` §4).

## 7. Biggest uncertainties

1. **Competitor openings: not observed.** All competitor "patterns" come from titles, not frames.
2. **n = 3 own Shorts with data.** Every own-data finding is a hint, not a law.
3. **Audience geography unknown.** The channel may still be mostly Indian. The US/UK pivot is a change of target with no baseline.
4. **Short-form learning is unproven.** No study shows a 30–60 s Short produces durable learning on its own (C). The playbook optimises for clarity and honesty, not for a learning claim.
5. **Verification independence.** Author, verifier and critic were the same AI session. An owner or second-reader sign-off is recommended, especially for the CPX episodes.
6. **Production capacity.** No master has been made with the new kit yet. Re-plan after week 2.
7. **Official texts.** Curriculum wording comes from mirrors and platform definitions from search extracts, all labelled. Allowing the blocked hosts would let a later session confirm them.

## 8. What the owner needs to decide or do

- [ ] Watch the three PoC renders (`07_FIRST_15_SHORTS/best3/*/poc_540x960.mp4`) and say whether the visual direction is right.
- [ ] Approve or change the first three weeks of `09`.
- [ ] Export retention curves and audience geography (E0).
- [ ] Optional: allow the blocked hosts in the environment's network settings; reconnect the second vidIQ account; log 20 competitor openings.
- [ ] Then: a production session takes P01, P02 and P05 to masters (narration, sound v2, 60 fps master, all gates, layer 3 on the master) for your review before upload.

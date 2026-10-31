# P14: The Pattern That Breaks at 31  (PRF-CONJECTURE)

| Field | Value |
|---|---|
| Family | Maths That Looks Wrong (the "pictures and patterns can lie" inoculation, LS §9 rule 4) |
| Structure | S3 prediction → transformation |
| Alignment | GCSE A6 ("deduce and prove") · NCERT A1.3, A1.4 (retained appendix: deductive reasoning, conjectures) · CCSS: no direct standard (the Mathematical Practice of constructing viable arguments; alignment is weak) |
| Evidence | Patterns that hold for small cases and then fail: Guy 1988 [LS-090]. Students over-trust empirical evidence: Healy & Hoyles 2000 [LS-085]; Chazan 1993 [LS-086]. **B** |
| Estimated length | 41 s (88 words, plus a 2.5 s counting hold) |
| Experiment arms | E1: prediction arm |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H4 quick bet | A circle with 5 points and all chords, regions shaded; the numbers "1, 2, 4, 8, 16, ?" across the top. "One, two, four, eight, sixteen. What comes next?" | 2-2-2-2-2-1-2 | **13** |
| 2 | H1 impossible claim | "This pattern breaks at 31." | 1-2-1-2-2-1-2 | 11 |
| 3 | H5 misconception | "Everyone says 32." | 1-2-2-2-1-1-2 | 11 |

**Selected: hook 1.** It is a feasible prediction ("32"), held with high confidence. That is the ideal setup for hypercorrection (LS §4.4).

## Script

> One, two, four, eight, sixteen. What comes next?
> Put points on a circle, and join every pair. Count the pieces.
> Two points: two pieces. Three: four. Four: eight. Five: sixteen. Doubling, every time.
> So six points must give thirty-two. Let's count.
> Thirty-one.
> It was never doubling. The real count depends on how many times the lines cross.
> And if the six points are evenly spaced, three lines meet in the middle. Then you get thirty.
> A pattern is a guess. A proof is the reason.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–3.4 | Visual question | The 5-point figure (BLUE chords, regions in 2 alternating tints); the sequence row | The chords are still drawing at t = 0 | "One, two… next?" | tick, tick |
| 3.4–8.6 | Setup | Clear to one point on the circle | | "Put points… pieces." | none |
| 8.6–18.4 | Experiment | n = 2, 3, 4, 5, each with its region count (YELLOW numerals placed at region centroids) | Each new point adds its chords; the count ticks up | "Two points… every time." | tock at 16 |
| 18.4–22.0 | Prediction | n = 6, *unevenly spaced* points; "32?" | The chords draw | "So six points… count." | none |
| 22.0–25.4 | Discovery | Regions numbered 1…31, sequentially and fast (about 2.5 s); "31" (YELLOW) and "32?" struck (RED) | The counting sweep | "Thirty-one." | chime at 31 |
| 25.4–31.0 | Explanation | Crossing points highlighted (TEAL dots: 15 of them); caption "regions = 1 + chords + crossings = 1 + 15 + 15" | The dots pop | "It was never… cross." | none |
| 31.0–36.0 | Edge case | Six evenly spaced points; the 3 long diagonals meet at the centre; "30" | Morph from uneven to even spacing; the central triple point glows | "And if… thirty." | none |
| 36.0–39.4 | Payoff | "A pattern is a guess. A proof is the reason." | | "A pattern… reason." | reveal |
| 39.4–41.0 | Sign-off | Hold | | "Follow, and remember." | |

## Visual mechanics

- **Region detection:** compute the planar arrangement (circle arcs plus chord segments). Find faces with a polygon-clipping routine, or rasterise and flood-fill at proof resolution to get centroids for the numerals.
- **The count is computed, not typed:** the scene asserts 31 (uneven) and 30 (even) before rendering.
- Uneven points: angles fixed by the verification seed, chosen so that no three chords meet (checked).

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | For n points on a circle in general position (no three chords through one interior point), joining every pair divides the disc into C(n, 4) + C(n, 2) + 1 regions: 1, 2, 4, 8, 16, 31, 57, … This is Moser's circle problem. |
| 2 Proof | Each interior crossing is fixed by 4 of the points: C(n, 4) crossings. Then Euler's formula, or the incremental count: each chord adds 1 + (the number of crossings on it) regions, so the total is 1 + C(n, 2) + C(n, 4). The Short's caption "1 + chords + crossings" is this argument. Visual classification: **illustration** (counting one case) **plus a named reason**. The full proof is in the pinned comment. |
| 3 Visual correspondence | The region numerals are placed from the computed faces. The even-spacing case must show exactly one triple point (the centre). |
| 4 Numeric | `verify_report.md` P14: the formula; a geometric Euler count on 200 random point sets for each n = 2..6; the regular hexagon gives **30**; n = 7 gives 57. **PASS** (1 NOTE row: the uneven-placement requirement). |
| 5 Edge cases | **Evenly spaced six points give 30, not 31.** This was found in verification. The script now says so explicitly, and the main count uses uneven points. n = 1: 1 region (no chords). |
| 6 Critical review | "It was never doubling": correct, since the formula is a polynomial of degree 4. "A proof is the reason" is the house generality line (LS §9). Pass. |
| **Verdict** | **PASS (script stage)**, with the evenly-spaced condition. |

## Payoff and follow-up

- **Payoff:** distinguish evidence from proof (GCSE A6; NCERT A1.4; the proof-literature risk in LS §9).
- **Pinned comment:** "How many regions for 7 points? (57.) Why does the formula use C(n,4)?"
- **Follow-up:** PRF-CONVERSE, and the missing-square puzzle ("pictures can lie").

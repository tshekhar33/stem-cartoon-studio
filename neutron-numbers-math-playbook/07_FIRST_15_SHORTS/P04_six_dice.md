# P04: Roll 6 Dice: Is a Six Guaranteed?  (PRB-COMPLEMENT)

| Field | Value |
|---|---|
| Family | Maths That Looks Wrong |
| Structure | S3 prediction → transformation |
| Alignment | CCSS HSS-CP.A.1 · GCSE P4 (Foundation and Higher) · NCERT 14.1 (retained) |
| Misconception evidence | "6 × 1/6 = 1, so a six is certain" (adding probabilities of events that are not mutually exclusive): **C**. No study was found; it is related to `misconceptions.md` 6.5 (B) |
| Estimated length | 40 s (102 words) |
| Experiment arms | E1: prediction arm · E2: question arm (matched with P13) |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H4 quick bet | Six dice mid-roll; chips "YES / NO". "Roll six dice. Each has a one-in-six chance of a six. So is a six guaranteed?" | 2-2-2-2-1-2-2 | **13** |
| 2 | H5 misconception | "Most people say six dice guarantee a six." | 1-2-2-2-1-2-2 | 12 |
| 3 | H1 impossible claim | "Six dice. Six chances. No guarantee." | 2-1-2-2-1-1-2 | 11 |

**Selected: hook 1.** Its opening line states the tempting reasoning, so hook 1 also activates the misconception (S5 inside S3).

## Script

> Roll six dice. Each has a one-in-six chance of a six. So is a six guaranteed?
> One-sixth, six times, makes one. That sounds certain. But it counts rolls with two sixes twice.
> Flip it around. Ask: what's the chance of no six at all?
> One die misses five times out of six. Two dice: five-sixths of that. Keep going.
> Six dice: five-sixths to the sixth. About one in three.
> So the chance of at least one six is about two in three. Not certain. For "at least one", work out "none", and take it from one.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–5.2 | Visual question | 6 dice (INK pips) tumbling; chips YES / NO | The dice settle at 1.0 s; the chips pulse once | "Roll six dice… guaranteed?" | tick, tick |
| 5.2–12.0 | Experiment (the tempting sum) | "1/6 + 1/6 + … = 1" (RED); then two dice showing 6, 6 highlighted; "counted twice" | The sum builds; a strike-through | "One-sixth, six times… twice." | tock at the strike |
| 12.0–15.6 | Transformation setup | A probability bar, full width = 1 (BLUE), labelled "no six" | | "Flip it around… at all?" | none |
| 15.6–24.4 | Transformation | The bar shrinks to 5/6, then 5/6 of that…; readouts 0.833, 0.694, 0.579, 0.482, 0.402, 0.335 | Each shrink is a single 0.5 s move; the previous lengths stay as ghost ticks | "One die misses… Keep going." / "Six dice… one in three." | none |
| 24.4–36.8 | Discovery and payoff | The remaining gap fills YELLOW: "at least one six ≈ 0.665"; caption "P(at least one) = 1 − P(none)" | The YELLOW fill sweeps | "So the chance… take it from one." | chime at the fill; reveal at the rule |
| 36.8–40.4 | Sign-off | Hold the rule; dice roll again behind it | | "Follow, and remember." | |

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | For 6 independent rolls of a fair six-sided die, P(at least one six) = 1 − (5/6)⁶ = 31031/46656 ≈ 0.665. In general, P(at least one) = 1 − P(none). |
| 2 Proof | Independence gives P(no six in 6 rolls) = (5/6)⁶. The complement rule finishes it. The animated bar is an **illustration** of repeated multiplication by 5/6. |
| 3 Visual correspondence | Bar lengths are computed (5/6)ⁿ. Readouts rounded to 3 dp and marked "≈". |
| 4 Numeric | `verify_report.md` P04: exact enumeration of 6⁶ = 46,656 outcomes; Monte Carlo of 200,000 (0.665); the bar values. **PASS.** |
| 5 Edge cases | "About one in three" for 0.335 and "about two in three" for 0.665: both correct to 1 dp. Fair die and independence assumed; they are stated by "roll six dice", which is standard. The double-count explanation: 6 × 1/6 = 1 is the *expected number* of sixes, not the probability. That nuance is in the pinned comment, not the Short. |
| 6 Critical review | Does "it counts rolls with two sixes twice" fully explain the error? It is the correct reason the sum overestimates (inclusion–exclusion). Pass. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** the complement method for "at least one" problems (a common GCSE and Algebra II/Statistics item).
- **Pinned comment:** "Chance of at least one head in 3 coin flips? (7/8.)" Plus the expected-value note.
- **Follow-up:** PRB-TWODICE ("Why 7 is the luckiest total") or the birthday problem (S1).

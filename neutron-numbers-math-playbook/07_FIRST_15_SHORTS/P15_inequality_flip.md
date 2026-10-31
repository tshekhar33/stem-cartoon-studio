# P15: Why the Inequality Sign Flips  (ALG-INEQ-FLIP)

| Field | Value |
|---|---|
| Family | Maths That Looks Wrong |
| Structure | S2 familiar rule → contradiction |
| Alignment | CCSS HSA-REI.B.3 (Algebra I) · GCSE A22 · NCERT: none in Class 10 (Class 11 linear inequalities) |
| Misconception evidence | Minus-sign meanings: **A** (Vlassis 2004 [MC-017]); the specific flip error: **B/C** (`misconceptions.md` 1.5) |
| Estimated length | 36 s (99 words) |
| Experiment arms | E8: exam-line ending |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H3 rule, then exception | A number line with two dots at 2 and 5, already sliding together; headline "Except one move". "Inequalities work just like equations. Except one move." | 2-2-2-2-2-2-2 | **14** |
| 2 | H2 instruction with stakes | "Multiply by minus one. Watch the order flip." | 2-2-1-2-2-2-1 | 12 |
| 3 | H5 misconception | "Most people forget to flip the sign." | 1-2-2-2-1-2-2 | 12 |

**Selected: hook 1.**

## Script

> Inequalities work just like equations. Except for one move.
> Two is less than five. Add three to both: still less. Take away ten: still less. The dots slide, side by side.
> Now multiply both by minus one.
> Multiplying by minus one is a mirror at zero. Two lands on minus two. Five lands on minus five.
> Now minus five is the smaller one. The order has flipped.
> So when you multiply or divide by a negative, flip the inequality. Minus two x is less than six. Divide by minus two: x is greater than minus three.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–3.2 | Visual question | Number line −8…8; dots A = 2 (BLUE), B = 5 (TEAL); "2 < 5" | The dots begin a +3 slide at t = 0.2 | "Inequalities… one move." | none |
| 3.2–11.0 | Experiment | "5 < 8", then "−5 < −2" | Both dots slide together (+3, then −10) | "Two is less than five… side by side." | none |
| 11.0–14.0 | Setup | Back to 2 and 5; "× (−1)" | | "Now multiply… minus one." | none |
| 14.0–21.2 | Transformation | A mirror line at 0 (TEAL); the dots reflect in arcs over the line | Each dot flips through the mirror (0.6 s each) | "Multiplying by minus one… minus five." | swish |
| 21.2–25.0 | Discovery | "−2 > −5", with the > in YELLOW; B now on the left | Hold 0.8 s | "Now minus five… flipped." | chime |
| 25.0–34.4 | Payoff (exam line) | "−2x < 6 → ÷(−2) → x > −3"; a shaded ray x > −3; checks "x = 0 ✓", "x = −4 ✗" | Step-by-step rows (residue) | "So when you multiply… minus three." | reveal |
| 34.4–36.0 | Sign-off | Hold | | "Follow, and remember." | |

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | For real a < b: a + d < b + d for every real d. For c > 0, ac < bc. For c < 0, ac > bc and a/c > b/c. For c = 0, ac = bc. Worked example: −2x < 6 ⇔ x > −3. |
| 2 Proof | b − a > 0. For c < 0: bc − ac = (b − a)c < 0, so ac > bc. Visual classification: **illustration** of the case c = −1 as a reflection, with the general reason named ("a negative includes a mirror"). A general negative c is a reflection combined with a stretch, mentioned in the pinned comment. |
| 3 Visual correspondence | The number line is uniform; the reflection is exact about 0. |
| 4 Numeric | `verify_report.md` P15: 1,000 random exact cases (multiply, divide, add, subtract); the reflection; c = 0; the worked example checks. **PASS.** |
| 5 Edge cases | c = 0 is excluded by "a negative". Subtracting a negative does not flip (shown with "take away ten" plus the pinned comment). A non-strict ≤ flips to ≥ in the same way. |
| 6 Critical review | "Inequalities work just like equations, except for one move": also squaring or taking reciprocals can break the order. The hook's "one move" is a simplification. Fix: the payoff names the move precisely ("multiply or divide by a negative"), and the pinned comment adds "and reciprocals of same-sign numbers". Flagged as a minor simplification, acceptable at Algebra I level. |
| **Verdict** | **PASS (script stage)**, with the reciprocal note in the pinned comment. |

## Payoff and follow-up

- **Payoff:** know exactly when the sign flips and why (CCSS A-REI.B.3; GCSE A22).
- **Pinned comment:** "Solve 5 − 3x ≥ 11. (x ≤ −2.)"
- **Follow-up:** NUM-NEG-TIMESNEG ("Why negative times negative is positive"), using the same mirror.

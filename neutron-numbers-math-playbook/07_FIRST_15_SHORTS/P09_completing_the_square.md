# P09: Completing the Square, Literally  (ALG-QUAD-COMPSQ)

| Field | Value |
|---|---|
| Family | Algebra You Can See (#3, after P01 and difference of squares) |
| Structure | S4 two formulas, one object (x² + bx and (x + b/2)² − (b/2)²) |
| Alignment | CCSS HSA-REI.B.4, HSA-SSE.B.3 (Algebra I) · GCSE A11, A18 (Higher) · NCERT: none. Completing the square is absent from the current Class 10 text (sections 4.3 and 4.4 checked against a T1 mirror). The deletion itself is recorded only by a secondary site (`curriculum/ncert/ncert_objectives.csv`, row "4 (old)") |
| Misconception evidence | A weak command of quadratics after instruction: **B** (Vaiyavutjamai & Clements 2006 [MC-024]). Sign errors on the vertex: **C** (`misconceptions.md` 2.6) |
| Estimated length | 43 s (107 words) |
| Experiment arms | E1: reveal arm · E8: exam-line ending |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H1 impossible claim | An x² square and a 6x strip beside it; an empty dashed corner; headline "x² + 6x". "x squared plus six x is a square with a corner missing." | 2-2-2-2-2-2-1 | **13** |
| 2 | H3 rule, then exception | "Why is it called completing the square?" | 1-1-2-2-2-2-2 | 12 |
| 3 | H6 two-for-one | "Every quadratic is a square in disguise." | 1-1-1-1-1-2-2 | 9 |

**Selected: hook 1.**

## Script

> x squared plus six x is a square, with a corner missing.
> Here's x squared. Here's six x: a strip, x long and six wide.
> Cut the strip in half. Move one half round to the side.
> Now it's almost a square, side x plus three. But the corner is empty: three by three, nine.
> So x squared plus six x is x plus three, all squared, minus nine.
> That's literally completing the square: take half of the six, and square it.
> So x squared plus six x plus five is x plus three, all squared, minus four. Lowest point: minus three, minus four.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–3.4 | Visual question | The x² square (BLUE, side 2.6 u) with a 6x strip (BLUE, lighter) to its right; a dashed corner where the completed square would be | The strip slides in at t = 0 | "x squared… missing." | none |
| 3.4–9.0 | Experiment | Labels "x", "x", "6" | | "Here's x squared… six wide." | none |
| 9.0–14.0 | Transformation | The strip splits into two 3x strips; one moves under the square | A single rigid move (rotate 90° and translate) | "Cut the strip… to the side." | swish |
| 14.0–21.6 | Discovery | The L-shape plus the empty 3×3 corner (RED dashed) → fills YELLOW with "9" | The corner fills | "Now it's almost… nine." | chime |
| 21.6–27.4 | Explanation | Caption: "x² + 6x = (x + 3)² − 9" | Terms appear on their words; "− 9" points to the corner | "So x squared… minus nine." | none |
| 27.4–32.6 | Generality | "half of b, squared: (b/2)²"; the strip width morphs 6 → 4 → 8 (the corner morphs 4, 16) | One morph | "That's literally… square it." | none |
| 32.6–41.4 | Payoff | Exam line: "x² + 6x + 5 = (x + 3)² − 4"; a small parabola with its turning point at (−3, −4) (YELLOW dot) | The parabola draws in the caption band | "So x squared… minus four." | reveal |
| 41.4–43.0 | Sign-off | Hold | | "Follow, and remember." | |

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | For all real x, b: x² + bx = (x + b/2)² − (b/2)². Example: x² + 6x + 5 = (x + 3)² − 4, with roots −1 and −5 and turning point (−3, −4). |
| 2 Proof | Expand (x + b/2)² = x² + bx + b²/4. Visual classification: **proof** for x, b > 0 (an area rearrangement); the algebra line covers all reals. |
| 3 Visual correspondence | The strip widths are computed from b; the rearrangement is rigid (rotate and translate), so the area is visibly conserved. The parabola uses equal axis scales or labels its axes. |
| 4 Numeric | `verify_report.md` P09: both identities (exact grid proofs); the roots and the turning point. **PASS** (1 NOTE row: the positive-lengths condition). |
| 5 Edge cases | b < 0: the picture removes the strip instead; not shown, and the algebra covers it. Turning point sign: (x + 3)² is minimised at x = −3. This is said aloud ("minus three"), against `misconceptions.md` 2.6. |
| 6 Critical review | "Move one half round to the side": "round" is UK-leaning, but the meaning is clear in US English; it could be replaced by "over to" if it fails the US/UK review. Flagged, not blocking. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** complete the square and read off the turning point (GCSE Higher A18; CCSS A-SSE.B.3b).
- **Pinned comment:** "Write x² + 10x + 21 as (x + p)² + q. ((x + 5)² − 4.)"
- **Follow-up:** the quadratic formula by completing the square on ax² + bx + c (a long-video candidate); ALG-QUAD-DISCRIM.

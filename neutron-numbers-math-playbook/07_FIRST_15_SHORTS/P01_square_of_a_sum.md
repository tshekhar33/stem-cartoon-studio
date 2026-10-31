# P01: Why (a + b)² Isn't a² + b²  (ALG-ID-SQUAREBINOM) · one of the best 3

| Field | Value |
|---|---|
| Family | Algebra You Can See (#1) |
| Structure | S5 mistake → refutation (`03` §2) |
| Alignment | CCSS HSA-SSE.A.2 (Algebra I/II), HSA-APR.C.4 (Algebra II) · GCSE A4 · NCERT: none (Class 9 identities, a prerequisite) |
| Misconception evidence | Over-linearisation is **A**: Matz 1982 [MC-013], Van Dooren et al. 2008 [MC-014]. Prevalence of this exact form is **B** (`misconceptions.md` 1.1) |
| Estimated length | 33 s (90 words) |
| Experiment arms | E2: misconception arm |

## Hooks (rubric `strategy/retention_system.md` §4: object, tension, closeness, honesty, visual promise, school, readability)

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H5 misconception | Square with two dashed empty rectangles; headline "(a + b)² = a² + b²" in RED (the myth colour), struck to ≠ at 0.5 s. "Most people write a plus b, squared, as a squared plus b squared." | 2-2-2-2-2-2-1 | **13** |
| 2 | H1 impossible claim | Same square; headline "Two pieces are missing". "This square is missing two pieces." | 2-2-1-2-2-1-2 | 12 |
| 3 | H8 speed | "(a + b)² in one picture" | 2-0-1-2-1-2-1 | 9 |

**Selected: hook 1.** It names the error students make most confidently, which suits hypercorrection (LS §4.4). Frame 0 shows the myth only in the myth colour (RED), with empty RED gaps beside it, and it is struck within 0.5 s. So the myth is never shown unmarked, and it is never the last text (LS §7 hard rule; changed after the PoC review, see `best3/P01_square_of_a_sum/production_pack.md`).

## Script (exact narration)

> Most people write a plus b, squared, as a squared plus b squared. It's wrong, and one picture shows why.
> Try two and three. Five squared is twenty-five. Four plus nine is thirteen. Twelve are missing.
> Build a square with side a plus b. Here's a squared. Here's b squared. And here's what they forgot: two rectangles, each a by b.
> Change a and b, and the gaps never close.
> So a plus b, squared, is a squared, plus two a b, plus b squared. Every time.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–4.6 | Visual question | Square side a+b (BLUE outline, 5.0 u); a² (BLUE fill) and b² (BLUE fill) placed on the diagonal; 2 dashed RED gaps. Kicker "MOST PEOPLE WRITE" → "IT'S WRONG". Headline "(a + b)² = a² + b²" in RED | The square is complete on frame 0; the ≠ slash strikes at 0.5 s; the gaps pulse | "Most people… shows why." | tock at the ≠ |
| 4.6–11.0 | Experiment | Caption: "(2 + 3)² = 25" then "2² + 3² = 13", then "25 − 13 = 12" in YELLOW | Each row fades up on its word | "Try two and three… Twelve are missing." | tick, tick |
| 11.0–20.6 | Transformation | The same square with a = 2, b = 3 grid lines; the a² and b² squares light up; the two ab rectangles fill YELLOW, labelled "ab" | One fill at a time; 6 squares appear in each rectangle (2×3) and are counted: "12" | "Build a square… each a by b." | chime when the 2nd rectangle fills |
| 20.6–24.6 | Discovery (generality) | Labels switch from numbers to letters a, b | a morphs 2 → 3.4 → 1.2; b morphs 3 → 1.5 → 2.6; the rectangles stretch and the gaps never close | "Change a and b… never close." | none |
| 24.6–31.4 | Explanation and payoff | Caption band: "(a + b)² = a² + 2ab + b²" (2ab in YELLOW) | The two rectangles slide down and merge into "2ab" in the equation | "So a plus b… Every time." | reveal (once) |
| 31.4–33.0 | Sign-off | Hold the equation (live: a slow a,b breathing morph, so the freeze gate passes) | | "Follow, and remember." | |

## Visual mechanics

- One continuous object, the (a + b) square, carries all beats (`03` §4.1).
- Generic-then-morph: it starts numeric (2, 3) for the counterexample, then switches to letters and morphs both parameters (LS §9 rule 1).
- Colour roles: BLUE = the given squares; RED = the forgotten gaps while empty; YELLOW = the 2ab answer (`04` §3).
- The wrong statement appears once, crossed by ≠, and is replaced by the correct identity, which is the last text on screen.

## Verification record (`05`)

| Layer | Result |
|---|---|
| 1 Statement | For all real a, b: (a + b)² = a² + 2ab + b². And (a + b)² = a² + b² if and only if ab = 0. Reference: any Algebra I/GCSE text (expansion by the distributive law). |
| 2 Proof | Distributive law: (a + b)(a + b) = a² + ab + ba + b². Visual classification: **proof** for positive lengths (an area dissection of the square). The algebra line covers all reals, so the narration's "every time" is backed by the closing identity, not by the picture alone. |
| 3 Visual correspondence | Rectangles are computed from a, b; the square side equals a + b exactly; there is no non-uniform scaling. Check on the render: the 2 × 3 grid count must show 12 cells total across both rectangles (6 + 6). |
| 4 Numeric | `verify_report.md` P01: identity (exact grid proof), the counterexample 25 vs 13, 1,000 random area checks, the equality case ab = 0. **All PASS.** |
| 5 Edge cases | a = 0 or b = 0: the myth is accidentally true. n/a on screen, because both morph values stay positive. Negative a or b: the picture does not apply; the algebra does. "Every time" refers to the identity, which holds for all reals. Degenerate a = b: fine (the rectangles are squares); the morph passes through it briefly, which is acceptable. |
| 6 Critical review | Could "Twelve are missing" be misread as "12 is always missing"? The next line generalises to 2ab, and 12 = 2·2·3 is shown as the rectangle count. Pass. Does the morph ever show a ≤ 0? No: minimum 1.2. |
| **Verdict** | **PASS (script stage).** Re-check on the final render (layer 3). |

## Payoff and follow-up

- **Payoff:** students stop writing (a+b)² = a² + b²; they can expand by picture.
- **Exam line (pinned comment):** "Expand (x + 5)². Answer: x² + 10x + 25."
- **Follow-up 1:** ALG-ID-DIFFSQUARES on the same square: remove b², slide one rectangle and get (a + b)(a − b).
- **Follow-up 2:** P09, completing the square, which is this picture run backwards.

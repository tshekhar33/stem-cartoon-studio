# P10: Why f(x + 2) Moves Left  (FUN-GRAPH-TRANSLATE)

| Field | Value |
|---|---|
| Family | Maths That Looks Wrong |
| Structure | S3 prediction → transformation |
| Alignment | CCSS HSF-BF.B.3 (Algebra I/II) · GCSE A13 (Higher only) · NCERT: none |
| Misconception evidence | Translations "the wrong way": **C** (teachers report it widely; no research source confirmed; `misconceptions.md` 3.5) |
| Estimated length | 37 s (94 words) |
| Experiment arms | E1: prediction arm · E2: question arm |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H4 quick bet | The parabola y = x² on axes, with "f(x + 2)" and chips "LEFT / RIGHT". "f of x plus two. Does the graph move left, or right?" | 2-2-2-2-2-2-1 | **13** |
| 2 | H5 misconception | "Plus two moves the graph left. Most people say right." | 2-2-2-2-1-2-1 | 12 |
| 3 | H1 impossible claim | "Add two, and the graph moves left." | 2-2-2-1-1-2-2 | 12 |

**Selected: hook 1.** It is a feasible guess: a binary choice that needs no computation (LS §4.1; generation must be feasible, §4.2).

## Script

> f of x plus two. Does the graph move left, or right?
> Here's y equals x squared. Its lowest point is at zero.
> The new graph takes your x, and looks up the old graph two steps ahead.
> So to reach the old lowest point, x only needs to be minus two.
> Every point arrives two steps early. The whole graph slides two to the left.
> Add two to x, and the graph moves left. Take two away, and it moves right. Add two outside, after f, and it moves up.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–3.6 | Visual question | Axes (equal scales), y = x² (BLUE); headline "f(x + 2)"; chips LEFT / RIGHT | A probe dot is already moving on the curve at t = 0 | "f of x plus two… or right?" | tick, tick |
| 3.6–8.0 | Setup | The vertex dot at (0, 0) labelled "lowest point" | | "Here's y equals x squared… zero." | none |
| 8.0–15.2 | Experiment | A probe at x = 1 on the new graph; an arrow reaches 2 steps right to x = 3 on the old graph, reads its height (9), and carries it back to x = 1 | The arrow (RED, the change) runs right, then back; the new point (YELLOW) is placed | "The new graph… two steps ahead." | tock when the point is placed |
| 15.2–20.0 | Discovery | The probe at x = −2 reaches x = 0, the old vertex | Same arrow move | "So to reach… minus two." | chime |
| 20.0–27.0 | Transformation | The whole new curve y = (x + 2)² (YELLOW) built by sweeping the probe; the old curve ghosted | The sweep runs left to right; then the old curve slides 2 left onto the new one | "Every point arrives… two to the left." | swish on the slide |
| 27.0–35.4 | Payoff | Caption rows: "f(x + 2): left 2", "f(x − 2): right 2", "f(x) + 2: up 2" | Each row adds with a small demo shift | "Add two to x… it moves up." | reveal |
| 35.4–37.0 | Sign-off | Hold | | "Follow, and remember." | |

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | For any function f, the graph of y = f(x + c) is the graph of y = f(x) translated by c units in the negative x-direction (left, for c > 0). y = f(x) + c is a translation up by c. References: GCSE A13 ("sketch translations and reflections of a given function"); CCSS F-BF.B.3. |
| 2 Proof | If (a, f(a)) is on y = f(x), then x = a − c gives f((a − c) + c) = f(a), so (a − c, f(a)) is on y = f(x + c). Every point shifts by −c. Visual classification: **proof**. The probe animation is exactly this argument, made general by the sweep. |
| 3 Visual correspondence | Equal axis scales; both curves are computed from the formulas; the probe arrow length is exactly 2 units. |
| 4 Numeric | `verify_report.md` P10: 1,000 random polynomial f; the vertex of (x + 2)² at x = −2. **PASS.** |
| 5 Edge cases | c negative is covered by the "take two away" row. A function with a restricted domain (e.g. √x) is not shown; the rule still holds, with the domain shifted too (pinned comment). |
| 6 Critical review | "Add two outside, after f": is the wording precise enough? The caption shows "f(x) + 2", so the symbols remove the ambiguity. Pass. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** translate graphs correctly (GCSE Higher; CCSS F-BF.B.3).
- **Pinned comment:** "Where is the vertex of y = (x − 4)² + 1? ((4, 1).)"
- **Follow-up:** stretches, f(2x) vs 2f(x), with the same probe mechanic.

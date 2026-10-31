# P07: Why Perpendicular Slopes Multiply to −1  (FUN-LIN-PERP)

| Field | Value |
|---|---|
| Family | One Picture, Several Rules |
| Structure | S2 familiar rule → contradiction (the rule "negative reciprocal" is memorised; the picture shows why) |
| Alignment | CCSS HSG-GPE.B.5, B.4 (Geometry) · GCSE A9 · NCERT: none (Class 11) |
| Misconception evidence | Slope misconceptions in general: **A** (Clement 1989 [MC-021]; Leinhardt et al. 1990 [MC-022]). The specific "perpendicular = −m or 1/m" error: **C** |
| Estimated length | 38 s (92 words) |
| Experiment arms | E8: loop ending |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H2 instruction with stakes | A line on a grid with its slope triangle (3 across, 2 up), already starting to rotate; headline "Turn it 90°". "Turn a line by ninety degrees, and its slope flips upside down, and changes sign." | 2-2-2-2-2-2-2 | **14** |
| 2 | H5 misconception | "Perpendicular slope? Most people just flip the sign." | 1-2-2-2-1-2-2 | 12 |
| 3 | H1 impossible claim | "2/3 and −3/2 always meet at 90°." | 1-1-1-2-1-2-1 | 9 |

**Selected: hook 1.**

## Script

> Turn a line by ninety degrees, and its slope flips upside down, and changes sign. Here's why.
> This line goes three across, two up. Slope: two over three.
> Rotate its little slope triangle a quarter turn.
> The three across becomes three up. The two up becomes two back.
> New slope: three, over minus two. Minus three over two.
> Multiply them: two-thirds times minus three-halves. Minus one. And that works for any slope triangle.
> So perpendicular slopes multiply to minus one, as long as neither line is flat or vertical.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–4.6 | Visual question | Grid (MUTE, 1 u cells); line through the origin, slope 2/3 (BLUE); the slope triangle (run BLUE, rise TEAL) | The triangle starts rotating about the origin at t = 0.3 (ghosted) | "Turn a line… Here's why." | none |
| 4.6–9.0 | Experiment | Labels "3" (run) and "2" (rise); caption "slope = 2/3" | The labels pop on their words | "This line… two over three." | none |
| 9.0–12.6 | Transformation | The slope triangle and line | A rotation of exactly 90° about the origin, 1.2 s, ease in/out; the original stays as a ghost | "Rotate… quarter turn." | swish |
| 12.6–18.0 | Discovery | The rotated run is now vertical, "3 up" (BLUE); the rotated rise is now horizontal, "2 back" (TEAL) | The labels travel with their sides (same colours) | "The three across… two back." | none |
| 18.0–23.0 | Explanation | Caption: "slope = 3 / (−2) = −3/2"; right-angle mark between the lines | | "New slope… three over two." | tock at the right-angle mark |
| 23.0–30.0 | Generality | "2/3 × (−3/2) = −1"; then the triangle morphs (run 3 → 5, rise 2 → 1) and the product stays −1 | One morph, both lines move together | "Multiply them… any slope triangle." | chime at "Minus one" |
| 30.0–36.4 | Payoff | "m₁ × m₂ = −1 (neither line horizontal or vertical)" | | "So perpendicular… flat or vertical." | reveal |
| 36.4–38.0 | Loop | Match cut to the frame-0 rotation start | | "Follow, and remember." | |

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | Two non-vertical, non-horizontal lines with slopes m₁, m₂ are perpendicular if and only if m₁·m₂ = −1. Reference: GCSE A9 ("find the equation of a line through two given points, or through one point with a given gradient"; perpendicular gradients are Higher content); CCSS G-GPE.B.5 ("prove the slope criteria for parallel and perpendicular lines"). |
| 2 Proof | A rotation by +90° maps the direction (r, s) to (−s, r). Slopes s/r and r/(−s) multiply to −1. Conversely, m₁m₂ = −1 means the dot product (1, m₁)·(1, m₂) = 1 + m₁m₂ = 0. Visual classification: **proof** of the "if perpendicular, then the product is −1" direction for any slope triangle. The converse is in the pinned comment. |
| 3 Visual correspondence | Square grid, uniform scale (essential: a non-square grid would make the right angle look wrong). The rotation is exactly 90°, computed. |
| 4 Numeric | `verify_report.md` P07: 1,000 random exact slope triangles (product −1, dot 0); the tempting answers fail. **PASS** (1 NOTE row: the horizontal/vertical exclusion is said aloud). |
| 5 Edge cases | Horizontal and vertical: perpendicular, but there is no finite product; excluded aloud. Negative starting slopes: the morph keeps the slope positive; the rule is general. |
| 6 Critical review | "Flips upside down and changes sign" is the negative reciprocal, which is correct. "Two back" means 2 units in the negative x-direction: shown by the arrow. Pass. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** students find perpendicular lines (GCSE Higher) and prove right angles on coordinate grids (CCSS).
- **Pinned comment:** "A line has slope 4. The slope of a perpendicular line? (−1/4.)"
- **Follow-up:** FUN-LIN-SLOPESIM ("Why a straight line has one slope") and FUN-COORD-DISTANCE.

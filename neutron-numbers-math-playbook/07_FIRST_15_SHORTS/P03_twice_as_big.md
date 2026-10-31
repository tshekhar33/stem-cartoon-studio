# P03: Twice as Big Is 8 Times as Heavy  (RAT-SCALE-AREAVOL)

| Field | Value |
|---|---|
| Family | Maths That Looks Wrong |
| Structure | S3 prediction → transformation |
| Alignment | CCSS HSG-MG.A.1 (Geometry), 7.G.A.1 (prerequisite) · GCSE G19, R12 · NCERT: none |
| Misconception evidence | Linear scaling of area and volume (the illusion of linearity): **A** (De Bock et al. 2007 [MC-015]; Van Dooren et al. 2008 [MC-014]; `misconceptions.md` 4.4) |
| Estimated length | 34 s (85 words) |
| Experiment arms | E1: prediction arm · E8: loop ending |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H4 quick bet | A small cube and a cube with double edges; chips "2×  4×  8×". "Double a cube's size. How much heavier is it?" | 2-2-2-2-2-1-2 | **13** |
| 2 | H1 impossible claim | "Twice as tall. Eight times as heavy." | 2-2-2-1-2-1-2 | 12 |
| 3 | H5 misconception | "Most people say twice the size is twice the weight." | 1-2-2-2-1-1-2 | 11 |

**Selected: hook 1.** Its honesty is a full 2 because the question has no hidden trick. Hook 2's "eight times as heavy" needs the same-material condition, which hook 1 lets the script state. It also serves as an E1 prediction arm.

## Script

> Double a cube's size. How much heavier is it? Two times, four, or eight?
> Make every edge twice as long. Now fill it with copies of the original.
> One layer: four cubes. A second layer: four more. Eight.
> Length doubles. Area: two times two, four. Volume: two times two times two, eight.
> Scale every length by k, and area scales by k squared, volume by k cubed. Same material: eight times the weight.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–4.4 | Visual question | Unit cube (BLUE, isometric) beside a 2× cube outline; chips 2× / 4× / 8× in the caption band | The 2× outline grows from the unit cube at t = 0 | "Double a cube's size… or eight?" | tick, tick (guess pause, 1.5 s) |
| 4.4–9.6 | Experiment | The 2× cube as a wireframe | The edge-length labels "1" → "2" | "Make every edge… original." | none |
| 9.6–15.6 | Transformation | Copies of the unit cube drop in: the bottom layer (4), then the top layer (4) | Each copy drops in sequence, 0.25 s apart; the counter 1…8 (YELLOW) | "One layer… Eight." | tock at 4; chime at 8 |
| 15.6–24.2 | Discovery | Side by side: a segment ×2, a square ×4 (4 tiles), a cube ×8 | A row of three, each built by copying | "Length doubles… eight." | none |
| 24.2–32.4 | Explanation and payoff | "length × k → area × k² → volume × k³" | k morphs 2 → 3 (the cube shows 27 small cubes briefly) | "Scale every length… weight." | reveal |
| 32.4–34.0 | Loop | Back to the frame-0 pair | Match cut to frame 0 | "Follow, and remember." | |

## Visual mechanics

- Isometric cubes drawn as 2D polygons (no 3D camera), with faces shaded BLUE at 3 levels.
- The k = 3 morph shows the generality (27 cubes), held for 1.5 s only, so the explanation stays on the general rule.

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | For similar figures with length scale factor k > 0, areas scale by k² and volumes by k³. Mass scales by k³ if the material (density) is the same throughout. References: GCSE G19 ("apply the concepts of congruence and similarity, including the relationships between lengths, areas and volumes in similar figures"); CCSS 7.G.A.1. |
| 2 Proof | A unit cube scaled by an integer k decomposes into k³ unit cubes (the visual is a **proof** for integer k). For general k, the volume of a box is the product of three lengths, each multiplied by k, and any solid is approximated by boxes. The narration states the general rule; the classification for non-integer k is **illustration plus a named reason**. |
| 3 Visual correspondence | The isometric projection is uniform; the 8 sub-cubes exactly fill the 2× cube. |
| 4 Numeric | `verify_report.md` P03: 1,000 random polygons (area × k²), 1,000 tetrahedra (volume × k³). **PASS.** |
| 5 Edge cases | k < 1 (shrinking) works the same way: not shown, but true. Hollow objects and different materials: excluded by "same material" (NOTE row). k = 1: trivial. |
| 6 Critical review | "Twice as big" is ambiguous: twice the volume, or twice the length? The script says "every edge twice as long". Pass. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** scale areas and volumes of similar shapes correctly; reverse it (volume ratio 27 → length ratio 3).
- **Pinned comment:** "Two similar jugs: one is 3 times as tall. How many times the volume? (27.)"
- **Follow-up:** "Why giants can't exist" (square-cube law). This needs physics framing and is a candidate for a long video.

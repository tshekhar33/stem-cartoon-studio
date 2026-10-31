# P12: The Missing Congruence Rule  (GEO-CONG-CRITERIA)

| Field | Value |
|---|---|
| Family | Maths That Looks Wrong |
| Structure | S5 mistake → refutation (opened with an H1 claim) |
| Alignment | CCSS HSG-CO.B.7, B.8 (Geometry) · GCSE G5 (SSS, SAS, ASA, RHS) · NCERT: none in Class 10 (Class 9 congruence, a prerequisite) |
| Misconception evidence | "SSA proves congruence": **C** (no source in `misconceptions.md`; it is the classic ambiguous case in textbooks) |
| Estimated length | 41 s (99 words) |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H1 impossible claim | Two different triangles side by side, matching marks on two sides and one angle; headline "Same parts. Different triangles." "Same two sides. Same angle. Two different triangles." | 2-2-2-2-2-2-2 | **14** |
| 2 | H5 misconception | "Two sides and an angle don't always fix a triangle." | 1-1-2-2-1-2-2 | 11 |
| 3 | H4 quick bet | "Is side-side-angle a congruence rule?" chips yes/no | 1-2-2-2-1-2-1 | 11 |

**Selected: hook 1.**

## Script

> Same two sides. Same angle. Two different triangles.
> Here's the angle: thirty degrees. Along one arm, a side ten long.
> The third side has to be six long. Swing it like a compass.
> It hits the other arm twice. Here, and here.
> Both triangles have sides ten and six, and the thirty-degree angle. But they're not the same shape.
> That's why side-side-angle isn't a congruence rule. When the angle sits between the two sides, that's S A S, and there's only one triangle.
> The exception: a right angle. Then it's R H S, and it works.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–3.4 | Visual question | Triangle 1 (BLUE) and triangle 2 (TEAL) with matching tick marks and the 30° arc | Triangle 2 flips once beside triangle 1 (they do not match) | "Same two sides… triangles." | tock at the mismatch |
| 3.4–9.2 | Experiment | A 30° angle at A; side AC = 10 along the upper arm; the lower arm extends as a ray | The pieces build | "Here's the angle… ten long." | none |
| 9.2–14.0 | Transformation | A compass arc of radius 6 from C (RED) | The arc sweeps | "The third side… compass." | swish |
| 14.0–18.0 | Discovery | Two intersection points B₁, B₂ (YELLOW dots) | Both land; hold 0.8 s | "It hits… and here." | chime |
| 18.0–25.2 | Explanation | Triangle AB₁C (c ≈ 5.34) and triangle AB₂C (c ≈ 11.98), split apart side by side with matching marks | One slides out | "Both triangles… same shape." | none |
| 25.2–33.4 | Payoff 1 | "SSA ✗" (RED); "SAS ✓": the angle between the sides gives one triangle (a quick demo: angle 30° between 10 and 6) | | "That's why… only one triangle." | none |
| 33.4–39.4 | Payoff 2 | "RHS ✓": a right angle, hypotenuse and side | The compass from the hypotenuse hits once | "The exception… it works." | reveal |
| 39.4–41.0 | Sign-off | Hold the rule list: SSS, SAS, ASA/AAS, RHS | | "Follow, and remember." | |

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | Two sides and a non-included angle (SSA) do not in general determine a triangle. With A = 30°, b = AC = 10 and a = BC = 6: since b sin A = 5 < a = 6 < b = 10, there are exactly two triangles, with c ≈ 5.343 and c ≈ 11.977. SAS, SSS, ASA/AAS and RHS do determine a triangle. References: GCSE G5 (the congruence criteria SSS, SAS, ASA, RHS); CCSS G-CO.B.8. |
| 2 Proof | The law of cosines gives c² − 2bc cos A + (b² − a²) = 0, which has two positive roots when b sin A < a < b. The compass construction is the geometric form of the same fact. Visual classification: **proof** by counterexample (one explicit, computed case is enough to refute "SSA always works"). |
| 3 Visual correspondence | B₁ and B₂ are computed as the circle–ray intersections; the "≈" lengths are shown to 2 dp only if they appear at all (the script does not speak them). |
| 4 Numeric | `verify_report.md` P12: the explicit case; 1,000 random two-solution cases; 1,000 random a ≥ b one-solution cases. **PASS** (1 NOTE row: RHS as the special case). |
| 5 Edge cases | a = b sin A: exactly one (right) triangle. a ≥ b: one triangle (SSA works in that case, which the Short does not claim otherwise). RHS: SSA with a right angle, where the hypotenuse is the longest side, so there is one triangle. AAA: similarity, not congruence, which belongs to a separate Short. |
| 6 Critical review | "SSA isn't a congruence rule" is true as a *criterion* (it does not always work). The script avoids "SSA never works". Pass. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** choose a valid congruence condition in proofs (GCSE G5; CCSS G-CO.B.8).
- **Pinned comment:** "Which rule proves these congruent: 2 angles and a non-included side? (AAS.)"
- **Follow-up:** GEO-SIM-AA ("Two angles are enough", for similarity) as the contrast; the TRG ambiguous case in the sine rule (after P05).

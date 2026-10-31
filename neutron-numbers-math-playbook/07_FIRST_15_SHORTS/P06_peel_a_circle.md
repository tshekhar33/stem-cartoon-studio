# P06: Peel a Circle Into a Triangle  (MEN-CIR-AREA)

| Field | Value |
|---|---|
| Family | Why This Formula Works |
| Structure | S4 two formulas, one object (2πr and πr²) |
| Alignment | CCSS HSG-GMD.A.1 (Geometry), 7.G.B.4 (prerequisite) · GCSE G17 · NCERT 11.1 (retained) |
| Misconception evidence | Confusing πr² with 2πr: **C** (no source in `misconceptions.md`; common teacher report) |
| Estimated length | 42 s (100 words) |
| Experiment arms | E1: reveal arm |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H1 impossible claim | A disc made of visible thin rings, the outer ring already lifting. "Peel this circle, ring by ring, and it turns into a triangle." | 2-2-1-2-2-2-2 | **13** |
| 2 | H5 misconception | "πr² or 2πr? Never mix them up again." | 1-1-2-2-1-2-1 | 10 |
| 3 | H6 two-for-one | "The circle's two formulas are one picture." | 2-1-2-2-2-2-2 | 13 (tie) |

**Selected: hook 1.** It wins the tie under the §4 rule (closeness to the school rule is equal), because it shows motion on frame 0 and its promise is concrete.

## Script

> Peel this circle, ring by ring, and it turns into a triangle.
> Each thin ring straightens into a strip. And it keeps its area.
> The outside ring is the longest: the circumference, two pi r. The rings get shorter toward the middle, down to zero.
> Stack them, and they make a triangle. Its base is two pi r. Its height is r, the radius.
> Half base times height: half of two pi r, times r. Pi r squared.
> So two pi r is the distance around. Pi r squared is the space inside.
> Follow, and remember.

## Storyboard

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–4.0 | Visual question | Disc (r = 2.4 u) of 12 rings, alternating BLUE shades; a cut line from the centre to the top | The outer ring starts to unroll at t = 0.2 | "Peel this circle… triangle." | none |
| 4.0–10.0 | Experiment | The outer ring straightens into a strip of length 2πr, laid flat at the bottom | The unroll is pinned at the cut point; the ring bends open into a trapezoid | "Each thin ring… keeps its area." | tock when it lands flat |
| 10.0–19.2 | Transformation | Rings 2…12 unroll one after another, stacking upward, each shorter | 0.5 s per ring, the last few faster; the stack is centred | "The outside ring… down to zero." | none |
| 19.2–26.8 | Discovery | The stack is a triangle: base label "2πr", height label "r" (TEAL) | The outline of the triangle draws over the stack (YELLOW) | "Stack them… the radius." | chime at the outline close |
| 26.8–33.6 | Explanation | Caption: "½ × 2πr × r = πr²" | Terms appear on their words | "Half base… Pi r squared." | reveal at πr² |
| 33.6–40.4 | Payoff | Split caption: "2πr: around" (BLUE outline) and "πr²: inside" (BLUE fill) | The disc re-forms beside the triangle | "So two pi r… inside." | none |
| 40.4–42.0 | Sign-off | Hold | | "Follow, and remember." | |

## Visual mechanics

- Ring k (inner radius r_k, outer radius r_{k+1}) unrolls into a trapezoid with parallel sides 2πr_k and 2πr_{k+1}, and height r/12. Its area equals the ring's area exactly (verified).
- The stacked trapezoids tile the triangle exactly, because the side lengths grow linearly with the radius.
- The unroll is a bending animation. It is drawn by interpolating each ring's points between polar and flat positions, with the area-correct trapezoid as the target.

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | A circle of radius r has circumference 2πr and area πr². The Short derives the area from the circumference. |
| 2 Proof | Area of an annulus π(r₂² − r₁²) = ½(2πr₁ + 2πr₂)(r₂ − r₁), so the trapezoid has the same area exactly. The trapezoids stack into a triangle of base 2πr and height r, so the total area is πr² for any number of rings. Visual classification: **proof of the area once 2πr is accepted**. The bending is not a rigid motion, so the script says "keeps its area", not "is the same shape". Strictly, the step "a ring straightens into a trapezoid" is a definition of the deformation; the area equality is what carries the proof. |
| 3 Visual correspondence | The trapezoid widths are computed as 2πr_k in the same units as the disc radius; the triangle height equals r on screen. |
| 4 Numeric | `verify_report.md` P06: 1,000 random rings (area equality); stacked trapezoids for n = 4, 16, 64. **PASS** (plus 1 NOTE row: the classification wording). |
| 5 Edge cases | The innermost "ring" is a disc (r₁ = 0), which unrolls to a triangle tip: consistent. The circumference formula is assumed (named on screen as "the circumference"). |
| 6 Critical review | Does the Short claim to prove 2πr? No. It takes 2πr as known and derives πr² from it. Pass. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** students remember which formula is length and which is area, and why the r is squared.
- **Pinned comment:** "Area of a circle with circumference 10π? (25π.)"
- **Follow-up:** GEO-CIR-ARCSECTOR ("Arcs and sectors are just fractions") and MEN-SA-CONE ("Unroll a cone"), which uses the same unroll mechanic.

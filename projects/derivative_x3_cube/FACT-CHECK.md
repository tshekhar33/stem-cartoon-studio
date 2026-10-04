# Fact check — "Why the Derivative of x³ Is 3x²"

All displayed and spoken quantities were reproduced in exact rational arithmetic by `tools/verify_math.py` (**23 checks, all pass**).
No external sources are needed: every claim is elementary algebra. The narration text is `script_source.py`; this file was checked against that text, not an earlier draft.

| Claim (as spoken/displayed) | Check |
|---|---|
| Cube side 2 has volume 8 | 2³ = 8 |
| Side 2.01 has volume 8.120601 | 2.01³ = 8.120601 exactly |
| Gain = 0.120601 | 8.120601 − 8 |
| One slab is 2 × 2 × 0.01 = 0.04; three slabs = 0.12 | exact |
| "0.12 sits in three thin slabs" | 0.12 / 0.120601 = 99.50% of the gain |
| One rod is 2 × 0.01 × 0.01 = 0.0002; three rods = 0.0006 | exact |
| Speck = 0.01³ = one millionth | exact |
| Slabs + rods + speck = 0.120601 | 0.12 + 0.0006 + 0.000001, exact |
| "0.000601 is missing" after the slabs | 0.120601 − 0.12 = 0.000601 |
| Gain ÷ nudge: 12.0601 (0.01), 12.006001 (0.001), 12.00060001 (0.0001) | exact; equals 3x² + 3x·dx + dx² |
| Slabs shrink ×10, rods ×100, speck ×1000 when the nudge shrinks ×10 | components scale as dx, dx², dx³ |
| Limit is 12 = 3 · 2² | slab face area 4, three slabs |
| Centered growth: six slabs 2 × 2 × 0.005 = 0.12, 12 rods = 0.0006, 8 corners = 10⁻⁶ | total equals the same gain exactly |
| Tangent slope of x³ at 2 is 12; at 3 is 27; 3·3² = 27 | exact; numeric derivative agrees |
| (x + dx)ⁿ has dx-coefficient n·xⁿ⁻¹ (n = 3, 4, 5, 10 checked) | binomial coefficient C(n,1) = n |

## Wording hazards and how the film handles them

1. **"Three faces, not six" is true only for a cube anchored at one corner.** Growing from the center uses six faces at half the push, with the identical total. The film says so explicitly (sentences o1–o3). This also corrects the faces/edges/corners mix in the x³ Short, which counted 3 flat faces but 12 edges and 8 corners (two different growth models).
2. **The picture works for whole-number powers only.** Roots and fractions need another argument; sentence f5 states it.
3. **"The derivative of x cubed is the area of three faces"** is shown for the corner-anchored cube (d/dx of side). The film does not claim a surface-area identity for other parametrisations.
4. **Drawing scale.** Acts 0–3 draw slab thickness 0.01 to true scale (about 2 px at 1080p), so a magnifier lens and a macro zoom carry the visibility. Act 4 uses symbolic dx drawn thicker and carries a "not to scale" tag.
5. **Titles/labels are factual claims.** "3 NOT 6" (cover variant A) is only valid with the corner-anchored model. The rendered cover A shows the three pushed faces lit but does **not** draw the anchor corner (an earlier draft of this note said it did). The film itself establishes the anchor in the first seconds (h2: "push its far faces out") and sentences o1–o3 qualify it; if the cover is used on its own, treat "3 NOT 6" as a hook that the video then qualifies, and decide whether that is acceptable for the title/thumbnail promise.

## Honest limit stated in the film

"Counting works for whole numbers. Roots and fractions need another argument." (sentence f5)

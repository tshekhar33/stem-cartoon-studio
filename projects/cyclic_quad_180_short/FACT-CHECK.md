# Fact check

Checked with `tools/verify_geometry.py`: 11 of 11 checks pass, using the corners, arcs and readouts that `scene.py` draws.

| Claim (narration or screen) | Status |
|---|---|
| "Any four points on a circle. Opposite corners always add up to one eighty." | True for a cyclic quadrilateral: the four points in order around the circle, joined in that order. Checked on 2,000 random quadrilaterals, both opposite pairs (largest error 6.3 × 10⁻¹³ degrees). The readouts are measured every frame from the drawn corners, not typed in. The scene keeps the corners in counter-clockwise order with at least 25° between neighbours, so the shape never crosses itself |
| "I memorised that for exams, and never once asked why." | First-person line (channel voice) |
| "Each corner looks across the shape, at an arc on the far side." | Corner A's angle is formed by the chords to B and D; it subtends arc BCD, the arc not containing A. Corner C subtends arc DAB |
| "This corner sees the teal arc. Its opposite sees the gold arc. Together, they're the whole circle." | True: arc BCD and arc DAB share only the endpoints B and D and together cover the circle. Drawn as two arcs from the same tracked values of B and D |
| "At the centre, the whole circle is three sixty." | True: the centre angles of the two arcs are (D − B) and 360 − (D − B), which add to 360. The scene shows 220° and 140° as two sectors that fill the disc |
| "And an angle on the edge is always half the angle at the centre." | True: the inscribed angle theorem, including a reflex centre angle (corner A sees 220° at the centre and measures 110°). Checked on the 2,000 random quadrilaterals. The theorem is used, not proved here; the channel's inscribed-angle Short proves it |
| "So the two corners share half of three sixty. One eighty, every time." | Follows: A + C = ½(D − B) + ½(360 − (D − B)) = 180. Classification: **proof**, given the inscribed angle theorem |
| "If one corner is a hundred, the opposite corner must be eighty." | True: drawn with corners at 195°, 255°, 350° and 455° (= 95°); A measures 100°, C measures 80° |
| "Pull one corner off the circle, and the rule breaks." | True (the honest limit): with C pulled out to 1.3 radii, the pair measures 100° + 67.47° = 167.47° (shown rounded as 100° + 67° = 167°). Pushed inside to 0.75 radii, the sum is 193.7° (not shown). The converse also holds: a convex quadrilateral whose opposite angles add to 180° is cyclic |
| Rounded readouts | Whole degrees. Checked on every frame of the on-circle paths: the two rounded readouts always add to exactly 180 |
| Layout | The corners and centre-angle labels stay inside the safe box x −3.95…3.15, y −1.75…4.05 on every path (hook, "every time", numbers, the pull to 1.3 radii, the loop). The sum line sits under the circle with its left edge fixed at x −2.25, clear of Delta; `safe_zone_check.py` passes |
| Curriculum | Description only: atlas concept GEO-CIR-CYCLIC. GCSE G10 (circle theorems, Higher); CCSS HSG-C.A.3 ("prove properties of angles for a quadrilateral inscribed in a circle"). The atlas has no current NCERT row for it |

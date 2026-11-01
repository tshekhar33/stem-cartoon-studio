# Fact check

Checked with `tools/verify_geometry.py`: 9 of 9 checks pass, using the circle, points and labels that `scene.py` draws.

| Claim (narration or screen) | Status |
|---|---|
| "Pick any point outside a circle. Draw both tangents. They're always exactly the same length." | True: from a point at distance d from the centre of a circle of radius r, each tangent has length √(d² − r²). The scene computes both touching points independently, at angles α ± arccos(r/d). Checked at 2,000 random outside points (largest difference 3.6 × 10⁻¹⁵). The on-screen lengths are computed every frame, not typed in |
| "Join each touching point to the centre. Both make ninety degrees. That's the tangent rule." | True: a tangent is perpendicular to the radius at the point of contact (proved in the previous Short, `../tangent_radius_short`). Checked for both touching points at every random point |
| "Now join the point to the centre. Two right triangles, sharing the same long side." | True: the line from the centre to the point is the hypotenuse of both right triangles (the right angles are at the touching points) |
| "Fold along that line. One triangle lands exactly on the other." | True: reflecting across the line from the centre to the point maps one touching point onto the other. Checked for the drawn position (distance 5, angle −30°). The fold is shown as a 3D rotation about that line |
| "Same long side, same radius, so the tangents must match." | True: right angle, same hypotenuse, same leg (RHS congruence); equivalently, each tangent is √(d² − r²) by Pythagoras. Classification: **proof** (RHS, with the fold as the picture of the congruence) |
| "Radius three, distance five: both tangents are four." | True: √(5² − 3²) = 4, the 3-4-5 triangle. Checked numerically for the drawn position |
| "Slide the point onto the circle, and both shrink to nothing, together." | True: at d = r both lengths are √(r² − r²) = 0, and the two tangents merge into the single tangent at that point. The honest limit: a point inside the circle has no tangents (r/d > 1); the scene never goes inside |
| Live labels | Rounded to one decimal place while the point moves (for example 4.6, 5.2); a whole number is shown only when the length is within 0.0005 of it. Labels fade out below length 1.2 so they do not pile up near the circle |
| Layout | Every point, touching point and length label on every path (the three hook moves, the slide to the circle, the loop back to frame 0) stays inside the safe box x −3.95…3.15, y −1.75…4.05, clear of Delta and the headline band. The circle is inside the box |
| Curriculum | Description only: atlas concept GEO-CIR-TANEQUAL. GCSE G10 (circle theorems, Higher); CCSS HSG-C.A.4 (construct a tangent line from a point outside a circle); NCERT Class 10, "Circles", 10.3 (number of tangents from a point on a circle; the lengths of tangents from an external point are equal) |

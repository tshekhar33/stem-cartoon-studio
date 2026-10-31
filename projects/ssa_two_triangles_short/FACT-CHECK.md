# Fact check

Checked with `tools/verify_geometry.py`: 13 of 13 checks pass, using the exact construction `scene.py` draws.

| Claim (narration or screen) | Status |
|---|---|
| "Same two sides. Same angle. Two different triangles." | True. With a 30° angle, a side of 10 along one arm, and a side of 6 from the far end of that 10 to the other arm, there are exactly two triangles. Their third sides are 10 cos 30° ∓ √(36 − 25) = 5.344 and 11.977. Both triangles have the sides 10 and 6 and the 30° angle, and they are not congruent |
| "Hinge a side of six at the top, and swing it like a compass. It hits the bottom arm twice." | True. The circle of radius 6 about the top meets the bottom line at two points, both on the arm (positive distance from the corner), because 10 sin 30° = 5 < 6 < 10. Drawn exactly at scale 0.55 |
| "Two different shapes" | True. One triangle is obtuse at the swing point (123.56°) and the other acute (56.44°); those angles are supplementary |
| "The catch: the angle isn't between the two sides." | True. The 30° angle is between the side of 10 and the bottom arm, not between the 10 and the 6. That is side-side-angle (SSA), which is not a congruence condition in general |
| "Put it between them, and there's no choice left. Side, angle, side: one triangle." | True. SAS is a congruence criterion. With 10 and 6 joined at the 30° angle, the third side is fixed: √(100 + 36 − 120 cos 30°) |
| "Swing the longest side from the top. It reaches the arm only once. Right angle, hypotenuse, side works." | True. With a right angle at the corner, a side of 10 up and a hypotenuse of 12, the swing meets the full line at ±√44 from the corner. Only one of those points is on the arm; the other is behind the corner (marked ✗ on the dashed extension). RHS (UK) / HL (US) is a congruence criterion |
| When SSA does give one triangle | Not narrated (pinned comment). The general rule, checked on 1,000 random acute cases: two triangles exactly when b sin A < a < b; one when a ≥ b, or when a = b sin A (a right triangle) |
| Curriculum references | Description only: GCSE G5 (SSS, SAS, ASA, RHS); CCSS G-CO.B.7–8 |

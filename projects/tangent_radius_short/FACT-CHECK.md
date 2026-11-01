# Fact check

Checked with `tools/verify_geometry.py`: 9 of 9 checks pass, using the circle, tangents and clipping `scene.py` draws.

| Claim (narration or screen) | Status |
|---|---|
| "Touch a circle with a straight line, anywhere. The angle is always ninety degrees." | True: a tangent is perpendicular to the radius at the point of contact. Every tangent drawn is computed as the line through P = O + R·u(φ) with direction perpendicular to u(φ). Checked at 721 positions |
| "A line that only touches is called a tangent." | Standard definition (one common point). In the scene, a line through the touching point tilted by 15° cuts the circle again, which is checked as a contrast; it is not shown |
| "Walk along the tangent, and keep a string to the centre. Everywhere else, you're outside the circle, so the string is longer than the radius." | True: a point at distance s along the tangent is √(R² + s²) from the centre, which is greater than R for s ≠ 0. The coral part of the string is the excess over the radius, computed every frame |
| "The touching point is the closest." | True: the minimum of √(R² + s²) is at s = 0 |
| "The shortest path from a point to a line always hits it at ninety degrees. Any slant is the long side of a right triangle." | True: for any other point W on the line, the centre, the foot and W form a right triangle with the slant as hypotenuse, which is longer than the leg. Drawn for s = 2.2 |
| "So the radius meets the tangent at ninety. Every time." | This follows: the touching point is the closest point, the closest point is the foot of the perpendicular, so the radius is perpendicular to the tangent. Classification: **proof** (each step is a valid fact; the roll shows generality) |
| "It works backwards too. Square off the end of a radius, and that line is a tangent." | True (the converse): the line perpendicular to a radius at its end is at distance R from the centre, so it meets the circle exactly once. Checked for the drawn radius at −35° |
| Layout | Every tangent drawn (hook roll 125° → −40°, payoff roll 90° → 210° → 150°, converse at −35°) is clipped to the safe box x −3.95…3.15, y −1.75…4.05, clear of Delta and the headline band |
| Curriculum | Description only: GCSE G10 (circle theorems, Higher); CCSS G-C.A.2 (relationships among inscribed angles, radii and chords: "the radius of a circle is perpendicular to the tangent where the radius intersects the circle") |

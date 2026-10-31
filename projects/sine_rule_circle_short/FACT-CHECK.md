# Fact check

Checked with `tools/verify_geometry.py`: 15 of 15 checks pass, using the exact coordinates `scene.py` draws.

| Claim (narration or screen) | Status |
|---|---|
| "The sine rule is just one circle." Hook: each side divided by the sine of the angle across from it lands as a diameter of the triangle's circle | True. This is the extended law of sines: a/sin A = b/sin B = c/sin C = 2R, where R is the radius of the circle through all three corners. Every triangle has exactly one such circle. Shown for the drawn triangle (angles 54°, 74°, 52°): all three ratios equal 6.30 = 2R in scene units |
| "Divide any side by the sine of the angle across from it. You always get the circle's width." | True for the circle through the three corners (the circumcircle). The Short only ever shows that circle |
| "Slide this corner along the circle. The triangle changes. The angle doesn't. Same arc, same angle." | True: the inscribed angle theorem. The corner slides only along its own arc (36°–150° on the circle), never past the other two corners. The live readout is computed every frame and stays exactly 54° |
| "Keep going, until this side runs straight through the middle." | True: at P(36°) the corner is diametrically opposite the fixed corner at 216°, so that side is a diameter |
| "Now it's a diameter, so the angle here is ninety degrees. That's Thales." | True: the angle in a semicircle is 90° (Thales' theorem) |
| "In a right triangle, sine is opposite over the longest side. This side, over the diameter." | True: sin = opposite / hypotenuse, and the hypotenuse is the diameter. The angle at the moved corner still equals the original 54°, so sin 54° = side / diameter |
| "So side over sine is the diameter. Same move, at every corner." | True. The same slide is shown at the other two corners (74° and 52°), giving right angles at the other vertices. This works by sliding because the triangle is acute; an obtuse corner is covered next |
| "And a wide corner, past ninety? Its sine equals the sine of one-eighty minus it. Still the diameter." | True. A corner on the short arc makes 126° = 180° − 54°, and sin 126° = sin 54°, so side / sin is still the diameter. The scene fades the corner across (it does not slide through a vertex) and shows the 54° partner dashed |
| Right-angle case | Not narrated. If the corner is exactly 90°, the opposite side is itself a diameter and sin 90° = 1, which is consistent |
| No curriculum-edition claims | None made in the video. Syllabus tags (GCSE Higher G22; CCSS G-SRT.D.10–11) go in the description only |

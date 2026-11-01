# Fact check

Checked with `tools/verify_geometry.py`: 15 of 15 checks pass, using the exact triangle `scene.py` draws (bottom side 5, hinged side 4, drawn at scale 0.4).

| Claim (narration or screen) | Status |
|---|---|
| "Open the right angle, and Pythagoras breaks." | True. At 90° the squares give 25 + 16 = 41. At 120° the big square is 61 (computed from coordinates, exact), so a² + b² = c² no longer holds |
| "Twenty-five plus sixteen was forty-one. Now the big square is sixty-one. Twenty is missing." | True: 61 − 41 = 20 |
| "Drop a shadow from the top corner, straight down to the bottom line." | Construction: the foot of the perpendicular from the top corner to the line of the bottom side. At 120° it falls 2 behind the corner (4 cos 120° = −2) |
| "This side is five. Its shadow is two. Five times two, twice, is twenty." | True: 2 × 5 × 2 = 20 = 61 − 41 |
| "Close the angle, and the shadow falls inside. Now you take the twenty away. Twenty-one." | True: at 60° the shadow is 4 cos 60° = 2 and lies on the bottom side (0 < 2 < 5); the big square is 41 − 20 = 21 (exact) |
| "At ninety degrees, there's no shadow at all. That's Pythagoras." | True: 4 cos 90° = 0, so the correction vanishes |
| "The shadow is always four times the cosine of the angle." | True: in the small right triangle formed by the drop, cos(angle) = shadow / 4. The shadow is signed: it counts negative when it falls behind the corner, which turns "minus" into "plus" for wide angles. Checked for every whole angle 1°–179° |
| "So the big square is a squared, plus b squared, minus two a b cos C." | True: the law of cosines. Reason (pinned comment): Pythagoras twice through the foot of the drop gives c² = h² + (5 − s)² and 16 = h² + s², so c² = 25 + 16 − 2·5·s. Checked at 60° and 120°, and on 1,000 random triangles |
| On-screen readout of the big square during motion | Live and rounded to a whole number. Exact (21, 41, 61) at the angles where the narration states it |
| Layout | Every square stays inside the Shorts safe box, and clear of Delta and the headline band, for every angle 60°–120° (checked on 241 angles) |

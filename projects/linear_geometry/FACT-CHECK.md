# Fact check: linear geometry (recording v1 and proof v1)

Every recipe on screen is computed by `recipe()` in `src/components.py` from the same u and v the
arrows are drawn with (u = (1.1, 0), v = (0.65, 1.1) in screen units, det [u v] = 1.21 ≠ 0), so a
label cannot drift from its drawing.

| Claim | Check |
|---|---|
| Turning v onto 2u moves every printed point a·u + b·v to (a + 2b)·u, so the drawing lands on one line | substitution; the flower is stored as recipes (a, b) and redrawn with the turning v every frame |
| One v (= 2u) and two u land on the same point | 1·(2u) = 2u |
| −u + 2v = −u + 2(2u) = 3u | substitution v = 2u |
| a·u + b·v = (a + 2b)·u for every recipe | same |
| No recipe of u and 2u leaves the line ("no sideways movement") | every combination is a multiple of u |
| Closest gap from the target to the line is 2.0 lengths of u; the odometer reaches 24.4 | target (0.75, 1.9) is 2.2 above the line y = −0.3; sweeps −2.2 → 2.3 → −6.6 → 2.3 → −2.2 total 26.8 screen units / 1.1 |
| The target is 1.5u + 2v: scale v by 2 to reach its height, slide 1.5 along u | recipe((0.75, 1.9)) = (1.5, 2) |
| Moved targets: above (−1, 3), below (−1.5, −2), farther (−5, 3) | recipe() of (−1.35, 3.0), (−5.15, −2.5), (−5.75, 3.0) |
| u and tilted v are independent: v ≠ k·u and u ≠ k·v | v has a vertical part, u does not; det ≠ 0 |
| w = u + v; 2u + 2v and 2w reach the same point | 2(u + v) = 2u + 2v = (1.3, 1.9) |
| Removing w leaves the span the plane; recipes per point go from many to one | {u, v} already spans R²; with a basis the recipe is unique (det ≠ 0); with w added, a·u + b·v + c·w has a free c |
| "That smallest complete set is a basis" | a minimal spanning set is linearly independent, hence a basis |
| Addresses shown: (1.5, 2), (−2, 1), (−1, −2) | each dot is drawn at P(a, b) = home + a·u + b·v |
| Any real amount, including negatives (slider 2.6, 0.35, −1.8) | the amber arrow is k·v for the slider value k |
| (−1)(−v) = v; 1.5u + 2v = 1.5u − 2(−v) | sign algebra; the rebuilt target uses −v scaled by −2 |
| The flower reprinted with u and −v is identical | a·u + (−b)(−v) = a·u + b·v (max point difference 0.0 in the check) |
| One direction alone, however long or fast, stays on the line | multiples of u |

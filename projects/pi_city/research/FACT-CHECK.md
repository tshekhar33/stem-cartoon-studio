# Fact check: film 1, "Walk a Circle in This City and π Comes Out as 4" (5 Dec 2026)

Every claim in `script_source.py`. The numbers and the geometry are computed in `verify_city.py` (all pass).

| Line | Claim as spoken | Status | Source |
|---|---|---|---|
| c4, c4b, c5 | in a city of blocks, every route of four blocks ends on one slanted line; the "circle" is a diamond; around 32, across 8, so 4 | true (taxicab geometry) | `verify_city.py` |
| c6 | the staircase trick claims ordinary pi is 4, and it is a mistake | true: the staircase's length does not converge to the circle's | standard |
| r1–r3 | a king's moves (chessboard distance): the circle is a square, around 32, across 8, pi 4 | true | `verify_city.py` |
| r3b | sliding from blocks to straight lines to a king's moves, pi falls from 4 to 3.14159 and climbs back to 4 | true for the family of p-distances (p from 1 to infinity): least at straight lines | C. L. Adler and J. Tanton, "π is the Minimum Value for Pi", *The College Mathematics Journal* 31 (2000); `verify_city.py` |
| r4, r5 | streets in three directions: the circle is a hexagon, six steps round, two across, pi 3 | true (the hexagon norm) | `verify_city.py` |
| r6 | Gołąb, 1932: every rule like these gives a pi between 3 and 4 | true: for every norm on the plane, the unit circle's perimeter in its own norm is between 6 and 8 (hexagon and parallelogram the extremes) | [Wikipedia, Stanisław Gołąb](https://en.wikipedia.org/wiki/Stanis%C5%82aw_Go%C5%82%C4%85b); [arXiv 2107.07715](https://arxiv.org/pdf/2107.07715v1); 2,000 random rules in `verify_city.py` |
| r7 | blocks give the most, triangle streets the least, ours sits just above the bottom | true: 4 and 3 are the extremes; 3.14159 is nearer 3 | `verify_city.py` |
| o2–o4 | a diamond matches itself after a quarter turn, a hexagon after a sixth; only ordinary distance is the same in every direction | true: a norm that is the same under every rotation is a multiple of ordinary distance | `verify_city.py`; standard |
| o5 | warehouse robots on grids and the wiring inside chips are measured in blocks | true in kind: chip wiring is routed on a grid (Manhattan routing); grid robots move along rows and columns | standard |

**Wording kept modest:** "every rule like these" (rules for distance with circles that are symmetric and convex: norms),
not "every rule"; "that's the pi that keeps turning up", not "that's why it turns up".

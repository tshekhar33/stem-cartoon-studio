# Fact check: The Grid Machine, Episode 1 remake

The machine applies a 2×2 matrix to the plane, read row by row: [[2, 1], [1, 3]] sends (x, y) to (2x + y, x + 3y).
The arrows are where (1, 0) and (0, 1) land, the matrix's columns. Checked with numpy.

| Claim (voice or screen) | Status |
|---|---|
| "These four numbers just flattened an entire sheet into one line." (2 3 / 4 6) | True: [[2, 3], [4, 6]] sends (x, y) to (2x + 3y, 4x + 6y) = (2x + 3y)(1, 2). Every point lands on the line y = 2x |
| "This machine moves every point." | True: a matrix acts on every point of the plane |
| "Every square stretches the same way." | True: a linear map sends every unit square of the grid to a translated copy of the same parallelogram |
| "…the yellow one now covers exactly five." The AREA meter: 1 → 5 | True: area factor \|det\| = \|2·3 − 1·1\| = 5. The meter shows \|det\| of the matrix on screen at every frame |
| "Multiply this diagonal: six. The other diagonal: one. Six minus one: five." | True: ad − bc = 2·3 − 1·1 = 5 (the 2 and 3 diagonal, then the 1 and 1 diagonal) |
| "But try two, three, four, six." "This diagonal: twelve. The other: twelve. Twelve minus twelve. Zero." | True: 2·6 − 3·4 = 12 − 12 = 0 |
| "Both arrows land on the same line, so the square has nowhere to go." | True: the columns (2, 4) and (3, 6) both lie on y = 2x. The unit square goes to a parallelogram with no width: area 0 |
| "The whole sheet folds flat." | True: the image of the whole plane is the line y = 2x ("folds" is a figure of speech: the map squashes the plane onto the line; nothing is folded over) |
| "That zero has a name: the determinant." | True: det [[2, 3], [4, 6]] = 0 (NCERT Class 12, Chapter 4, Determinants) |
| The collapse animation | Illustrative path: both arrows turn onto y = 2x first (the area falls to 0), then stretch to (2, 4) and (3, 6). It ends on the true map. The meter is honest along the path. The 2 1 / 1 3 warp is the straight path from the identity, area 1 + 3u + u², which grows steadily to 5 |
| Post caption: 2x + 3y = 3 and 4x + 6y = −3 never meet | True: same coefficient matrix [[2, 3], [4, 6]], determinant 0, and 3/−3 ≠ 2/4, so the lines are parallel (Class 10, Chapter 3) |

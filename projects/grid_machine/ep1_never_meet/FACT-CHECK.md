# Fact check: The Grid Machine, Episode 1

Black 2x + 3y = 3, red 4x + 6y = −3, blue 5x + 8y = 20. One graph unit is one square of the sheet. Gaps are vertical
distances in squares. Checked with numpy (`np.linalg.solve`) and by hand.

| Claim (voice or screen) | Status |
|---|---|
| "Red and blue both look parallel to black. One of them is lying." | Fair. Red is parallel (slope −2/3, same as black). Blue's slope is −5/8, a difference of 1.7° in angle. Across the visible sheet (x from −6.8 to 6.8) blue's gap runs 1.22 to 1.78 squares, so it looks nearly parallel |
| "Red: one and a half squares, at both ends." | True: black is y = 1 − 2x/3 and red is y = −1/2 − 2x/3, so the gap is 1.5 at every x |
| "Blue: one point three here, one point seven there." | True to one decimal: blue's gap is 1.5 + x/24; the rulers sit at x = −4 (1.33) and x = +4 (1.67) |
| "Thirty-six, and there. Blue hits black." The pin at (−36, 25) | True: 2(−36) + 3(25) = 3 and 5(−36) + 8(25) = 20. "Thirty-six" counts squares along x from the centre (x = 0) |
| "Red might hit a million squares away." The slide to x = −1,000,000 with red's gap still 1.5 | Rhetorical; the picture is exact (the gap is 1.5 everywhere) |
| "Cross-multiply the x and y numbers." On screen a₁b₂ − a₂b₁ | The Class 10 test (NCERT Class 10, Chapter 3, Pair of Linear Equations in Two Variables): a₁/a₂ ≠ b₁/b₂ gives one solution; a₁/a₂ = b₁/b₂ ≠ c₁/c₂ gives none (parallel). a₁b₂ − a₂b₁ ≠ 0 is the same condition without fractions |
| "Red: two times six, minus four times three. Twelve minus twelve. Zero." | True |
| "Blue: two times eight, minus five times three. Sixteen minus fifteen. One." | True |
| "Zero means both lines tilt exactly the same, so the gap never closes." | True: the slopes are −a₁/b₁ and −a₂/b₂, equal exactly when a₁b₂ − a₂b₁ = 0. Zero also allows the same line twice; the screen says "→ parallel (or the same line)". For red the constants do not follow the ratio (3/−3 ≠ 2/4), so it is a separate parallel line |
| "So red never meets black. Not at a million, not ever." | True: 2x + 3y = 3 and 4x + 6y = −3 would need 6 = −3 |
| "Any answer but zero, and they must cross." | True: a₁b₂ − a₂b₁ ≠ 0 gives exactly one solution |
| "In Class twelve, it flattens a whole sheet." | True: a₁b₂ − a₂b₁ is the determinant of the coefficient matrix [[2, 3], [4, 6]] (NCERT Class 12, Chapter 4, Determinants). As a map of the plane, that matrix sends every point onto the line y = 2x (both columns, (2, 4) and (3, 6), lie on it) |
| The closing animation: the sheet squashing toward y = 2x | Illustrative teaser: the grid is squashed across the line y = 2x (a projection path), not the straight-line interpolation of [[2, 3], [4, 6]], which grows the area before collapsing it. Episode 2 shows the real map |
| "NEXT: the zero that flattens the grid" | Episode 2 |

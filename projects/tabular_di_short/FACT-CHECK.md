# Fact check: Tabular integration by parts (the DI method)

Checked with sympy: `integrate(x**2*sin(x), x)` = −x² cos x + 2x sin x + 2 cos x, and its derivative simplifies to x² sin x.

| Claim (voice or screen) | Status |
|---|---|
| "Integration by parts, over and over, without writing a single u or dv." | True as a description of the method. Each row of the table is one application of ∫u dv = uv − ∫v du, with u from the D column and dv from the I column. The table records the steps without writing u and dv out |
| D column: x², 2x, 2, 0 ("differentiate until it dies") | True |
| I column: sin x, −cos x, −sin x, cos x ("integrate sine, again and again") | True. Each entry is an antiderivative of the one above (constants dropped, as the method does) |
| Signs + − + down the side | True: the signs alternate, starting with + |
| The three diagonals give −x² cos x, +2x sin x, +2 cos x; the answer −x² cos x + 2x sin x + 2 cos x + C | True (sympy). "+ C" is on screen (the first draft script left it out) |
| "(−)(−) = +" on the second diagonal | True: sign − times −sin x |
| "Differentiate it back. Everything cancels, except x squared sine x." | True: (−x² cos x)′ = x² sin x − 2x cos x; (2x sin x)′ = 2x cos x + 2 sin x; (2 cos x)′ = −2 sin x. The ±2x cos x and ±2 sin x pairs cancel |
| "Each diagonal is one round of integration by parts. And every round brings a minus sign." The ×(−1) chips | True: each round leaves −∫v du, so the next row's sign flips. The third round (u = 2) leaves −∫0·(…) = 0, which is why the D column stops at 0 |
| "Three diagonals, three terms. That's the entire integral." | True for this integral: D reaches 0 after three steps, so nothing is left over |

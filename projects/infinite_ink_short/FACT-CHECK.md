# Fact check: Infinite ink (x sin(1/x) vs x² sin(1/x))

Arc lengths computed with scipy (`quad`, integrating in t = 1/x one half-period at a time).

| Claim (voice or screen) | Status |
|---|---|
| "Would tracing this curve take infinite ink?" x sin(1/x) on [−1, 1] | Yes: the length on [ε, 1] is 1.935, 3.389, 4.857, 6.323 for ε = 10⁻¹…10⁻⁴, growing about 1.466 per decade (≈ (2/π) ln 10), so it is unbounded |
| "…trapped completely inside the two by two box." | True: \|x sin(1/x)\| ≤ \|x\| ≤ 1 on [−1, 1] |
| INK bar during the hook and zoom | The true length traced so far (one half, then both halves, down to a tenth of the window) from the table above: 1.2 → 8.7 → 21.4 at ×1,000,000 |
| "Even this deep, it keeps bouncing wall to wall." | True: between the walls y = ±x it oscillates infinitely often near 0. Below about 5 px per wiggle the drawing fills the band between the walls, which is what the eye sees |
| "Each bounce shrinks like one over n, … harmonic series … explodes to infinity." Labels 1, ½, ⅓, ¼ | True asymptotically: the n-th peak sits near x = 1/((n + ½)π), so heights ∝ 1/(n + ½) ~ 1/n; Σ 1/n diverges. The labels are the 1/n pattern, not exact peak heights |
| "…pinch those walls tighter with x squared times sine of one over x" | Walls y = ±x² |
| "Zoom in again… It looks totally flat." | True: at window half-width w, the amplitude ≤ w² is invisible next to w |
| "Wait, could hidden microscopic wiggles still make it infinite?" The magnifier | A schematic of the wiggles (labelled "hidden wiggles?"), not a measured scale |
| "Actually, no. These bounces shrink so fast, the whole curve is finite." INK locks at 2.94 | True: the bounces shrink like 1/n² (Σ 1/n² = π²/6 converges). The length of x² sin(1/x) on [−1, 1] = 2.939 |
| "Sine of one over x shatters at zero and runs forever." | True: sin(1/x) has no limit at 0 (no value makes it continuous), and its length near 0 is infinite |
| "x sine of one over x connects cleanly at zero, yet still takes infinite ink." | True: continuous at 0 with f(0) = 0; infinite length |
| "Raise it to x squared, and the length locks down to finite." Tag "Differentiable at 0" | True: f′(0) = lim x sin(1/x) = 0; length 2.94 |
| Puzzle 1: which p makes \|x\|ᵖ sin(1/x) flip from ∞ to finite? | Not answered on screen (the slider wanders). For the pinned comment: finite exactly when p > 1 (bounces ~ n⁻ᵖ, Σ n⁻ᵖ converges iff p > 1); p = 1 is still infinite |
| Puzzle 2: does finite ink guarantee a tangent at 0? | Not answered on screen. For the pinned comment: no. \|x\| has finite length and a corner at 0. (Within this family, every p > 1 has f′(0) = 0, so the counterexample must come from outside it) |

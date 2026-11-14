# Fact check: integration by parts film

Every mathematical result on screen was re-derived in the production session (2026-10-20).

| Claim (time) | Check |
|---|---|
| The area under ln x from 1 to e is 1 (0:00–0:25) | ∫₁ᵉ ln x dx = [x ln x − x]₁ᵉ = (e − e) − (0 − 1) = 1. Rectangle e × 1 = e ≈ 2.718; grey part ∫₀¹ eᵘ du = e − 1 ≈ 1.718 |
| Product rule d(uv) = u dv + v du; the corner du dv vanishes (0:46–1:24) | (u + du)(v + dv) − uv = u dv + v du + du dv; with du = dv = 0.1 the corner is 0.01, with 0.01 it is 0.0001 |
| ∫u dv + ∫v du = (uv)_end − (uv)_start (1:24–1:41) | integrate the product rule along the curve |
| Brook Taylor published integration by parts in 1715 (1:56) | from the plan's fact check (Taylor, *Methodus Incrementorum Directa et Inversa*, 1715); not re-fetched in this session |
| Strips count as negative when u or v decreases (2:16) | ∫u dv with dv < 0 on a decreasing stretch contributes negatively; the picture then subtracts those strips |
| u = ln x, v = x: grey = ∫x · (1/x) dx = ∫₁ᵉ dx = e − 1 (2:23–2:38) | du = dx/x, so v du = dx |
| ∫ln x dx = x ln x − x + C (2:44–2:52) | d/dx (x ln x − x) = ln x + 1 − 1 = ln x. The "+ C" is on screen though not spoken |
| ∫₀¹ x eˣ dx = 1 (2:55–3:05) | [(x − 1)eˣ]₀¹ = 0 − (−1) = 1 |
| With u = x, v = eˣ the region is the log x region mirrored in y = x (3:06–3:18) | the curve (x, eˣ) reflected is (eˣ, x), i.e. u = ln v; the region left of eˣ between heights 1 and e maps onto the region under ln x from 1 to e |
| Bad trade: u = eˣ, dv = x dx gives ∫(x²/2)eˣ dx (3:31–3:37) | v = x²/2, du = eˣ dx |
| ∫x² eˣ dx = (x² − 2x + 2)eˣ + C (3:57–4:21) | derivative: (2x − 2)eˣ + (x² − 2x + 2)eˣ = x² eˣ |
| ∫eˣ sin x dx = ½eˣ(sin x − cos x) + C (4:30–5:02) | I = eˣ sin x − ∫eˣ cos x dx and ∫eˣ cos x dx = eˣ cos x + I, so 2I = eˣ(sin x − cos x); derivative of ½eˣ(sin x − cos x) is eˣ sin x |
| Substitution is the chain rule run backwards (5:14–5:18) | d/dx f(g(x)) = f′(g(x)) g′(x), so ∫f′(g(x)) g′(x) dx = f(g(x)) + C (the "+ C" is left off the slide) |

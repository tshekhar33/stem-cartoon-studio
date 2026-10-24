# Fact check: product rule vs chain rule (script v2 and proof v1)

Every number spoken or shown was recomputed; `src/components.py` (`table_values`) holds the
formulas the table was checked against.

| Claim | Check |
|---|---|
| Exact change of a product: Δ(fg)/Δx = g·Δf/Δx + f·Δg/Δx + (Δf/Δx)(Δg/Δx)·Δx, with f, g at x | expand (f+Δf)(g+Δg) − fg = gΔf + fΔg + ΔfΔg and divide by Δx |
| x² · x³ at x = 1, step 0.1: 2.1, 3.31, 0.6951; total 6.1051 | (1.21−1)/0.1 = 2.1; (1.331−1)/0.1 = 3.31; 2.1 × 3.31 × 0.1 = 0.6951; (1.1⁵ − 1)/0.1 = 6.1051 |
| step 0.01: 2.01, 3.0301, ≈0.0609, 5.1010 | 2.01 × 3.0301 × 0.01 = 0.060905; (1.01⁵ − 1)/0.01 = 5.101005 |
| step 0.001: 2.001, 3.0030, ≈0.0060, 5.0100 ("falls ten times more") | 2.001 × 3.003001 × 0.001 = 0.006009 (0.0609 → 0.0060 is ÷10.1) |
| limit: 2 + 3 + 0 = 5 = (x⁵)′ at 1; inside the third term 2 × 3 = 6 | f′(1) = 2, g′(1) = 3 |
| Chain: Δy/Δx = (Δy/Δu)(Δu/Δx) exactly, provided Δu ≠ 0 | algebraic identity; the proviso is on screen |
| Corner ≈ f′g′Δx²; first derivative leaves f′g′Δx → 0 | Δf = f′Δx + o(Δx), Δg = g′Δx + o(Δx) |
| (fg)″ = f″g + 2f′g′ + fg″; x² · x³ at 1: 20 = 2 + 12 + 6 | (x⁵)″ = 20x³; f″g = 2·1; fg″ = 1·6; 2f′g′ = 2·2·3 |
| (f+g)² − (f−g)² = 4fg; square of side f+g minus centre square of side f−g leaves four f×g rectangles | pinwheel: (0,0)–(f,g), (f,0)–(f+g,f), (g,f)–(f+g,f+g), (0,g)–(g,f+g); needs f > g as drawn |
| ¼[2(f+g)(f′+g′) − 2(f−g)(f′−g′)] = fg′ + gf′ | expansion on screen; ff′ and gg′ cancel |
| (fg)′/(fg) = f′/f + g′/g for f, g > 0 | chain rule on ln; the positivity limit is narrated and shown |
| price +2 %, sales +3 %: revenue about +5 % | 1.02 × 1.03 = 1.0506; the extra 0.06 % = 2 % × 3 % (on screen) |
| (f/g)′ = (f′g − fg′)/g² from ln(f/g) = ln f − ln g | (f/g)·(f′/f − g′/g) = (f′g − fg′)/g² |
| Callback to the integration-by-parts film's vanishing corner | that film (projects/integration_by_parts) shows the du·dv corner vanish |

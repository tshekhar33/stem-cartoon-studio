# Fact-check: Why Paper Can Wrap a Can—but Not a Ball

Every spoken claim, the check behind it, and the number on screen.

| Line | Claim | Check | Verdict |
|---|---|---|---|
| h1, s1c, s1d | A can label unrolls into a flat rectangle without stretching; area = around × height | A cylinder is developable: rolling a sheet round an axis keeps every length (`roll()` in `common.py` is an exact isometry; the grid squares keep their sides on screen) | True |
| p2 | A straw curves tighter than a football, and paper still wraps it | A straw is a cylinder of small radius; its Gaussian curvature is 0 like any cylinder | True |
| s1a | Paper bends but does not stretch | The working model of the whole video (inextensible sheet). Real paper stretches a little; the video never claims otherwise | Fair model |
| s1e–s1f | A cone (party hat) unrolls into a flat fan; curved around, straight down the side | A cone is developable; its generators are straight lines; `cone_roll()` is exact | True |
| s2b | Paper pressed on a ball has too much paper toward the edge and wrinkles | A geodesic circle of radius ρ on a ball of radius R has circumference 2πR sin(ρ/R) < 2πρ. The pleats in `drape()` are sized by the true excess fraction 1 − sin(ρ/R)/(ρ/R) | True |
| s2c | A peeled ball laid flat splits into strips with gaps | Globe gores; the gaps are the same deficit seen from the other side | True |
| s2c2 | Globe makers have printed maps like this (gores) for five hundred years | Martin Waldseemüller's printed globe gores of 1507 are the oldest known; 2026 − 1507 = 519 years | True ("five hundred") |
| t1–t3, z3 | Curl a slice across and the tip stops drooping; bend one way and the other way locks | Gaussian curvature K = κ₁κ₂ stays 0 under bending (no stretching). If κ₁ ≠ 0 across, then κ₂ = 0 along: the slice stays straight | True |
| c2 | On paper, a string of length r draws a circle 2πr long | Euclidean circle | True |
| c3 | On the can, the same string draws a circle exactly 2πr long | The can is an isometric roll of the plane; the drawn curve is the rolled image of a flat circle (`circ_uv` → `roll`) | True |
| c4 | On the ball, the circle comes up about a third short | String r = πR/2 (quarter of a great circle) reaches the equator: circumference 2πR = (2/π)·2πr ≈ 0.637 · 2πr, i.e. 36% short. The bar on screen is 2/π long | True ("about a third") |
| c6 | On a saddle (a chip) the circle comes out too long | Geodesic circle of radius r = 2.67 on z = (x² − y²)/(2a), a = 2.5, traced by RK4 geodesic shooting (`saddle_geodesic_circle`, 120 rays × 250 steps): circumference = 1.123 · 2πr. The bar on screen uses the computed 1.123 | True |
| n1 | How much a small circle falls short is called curvature | Bertrand–Diguet–Puiseux: K = (3/π) · lim (2πr − C(r))/r³. The video names the idea, not the formula | True |
| n2 | Paper 0, can 0, ball positive, chip negative | Plane and cylinder K = 0; sphere K = 1/R² > 0; saddle K < 0 | True |
| n2b | An ant could measure it without leaving the surface, with a string and a ruler | Curvature is intrinsic (Theorema Egregium); the circle test above only uses lengths along the surface | True |
| n2c | Lettuce and coral grow too much edge, so they ruffle: curvature below zero | Ruffled leaves and corals are standard examples of negative (hyperbolic) curvature: more edge than a flat disc of the same radius | True |
| n3–n5 | This curvature multiplies two directions; a can curves around but not up, so 0; a ball curves both ways | K = κ₁κ₂. Cylinder: κ₁ = 1/R, κ₂ = 0. Sphere: κ₁ = κ₂ = 1/R | True |
| n6 | The same number makes a triangle on a ball add up to more than 180° | Gauss–Bonnet / Girard: angle sum − 180° = K × area (in radians) | True |
| z2 | Bending without stretching can never change that number; Gauss proved it and named it the remarkable theorem | Gauss, *Disquisitiones generales circa superficies curvas* (presented 1827): "theorema egregium" | True |
| z4 | Tape measure, a page held curled at the edge, a corrugated roof: curve across, stiff along | Same K = 0 argument as the pizza; standard engineering examples | True |
| m2 | No flat map can keep every distance | A sphere (K > 0) has no isometry to the plane (K = 0), by the Theorema Egregium | True |
| m3 | The usual map keeps shapes and pays with size; toward the poles it blows land up | Mercator is conformal; linear scale sec φ, area scale sec² φ. The Tissot circles on screen grow with sec φ | True |
| m4 | Greenland looks as big as Africa; Africa is fourteen times bigger | Africa 30.37 million km², Greenland 2.166 million km² (published areas, see research notes: WorldAtlas, awesci): ratio 14.0. The coarse outlines in `geo.py` integrate to 29.99M and 2.18M km² on the sphere (ratio 13.8) | True |
| m5 | Cut the map like an orange peel to keep sizes right: gaps again, Greenland shrinks back | Interrupted sinusoidal projection (equal-area, the idea behind Goode's homolosine). Both land shapes are re-projected with the same equal-area formula | True |
| e1 | A can is secretly flat; a ball never is | K = 0 vs K > 0 | True |

## On-screen numbers
- Ball bar: 2/π = 0.637 of the paper bar, with the missing 36% dashed.
- Saddle bar: 1.123 of the paper bar (computed, not chosen).
- "14×": published areas (30.37 / 2.166 = 14.02).
- "(Theorema Egregium, 1827)".

## Model limits said or shown honestly
- Paper is treated as unstretchable. The video never claims real paper cannot stretch at all.
- The map outlines are coarse (about 1–2°). Their areas are checked above, so the 14× comparison holds on screen too.

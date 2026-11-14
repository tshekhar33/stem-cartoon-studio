# Phrase-level visual score

Contract: every operation starts on the spoken word it illustrates. In `src/` each cue is a
lookup into the word timings (`self.w("phrase")`), so the score below is enforced by the code.
The complete as-built list, 239 phrase-locked cues with their operations, is
`analysis/cue_log_v1.tsv` (regenerate with `tools/cue_log.py`). Mean spacing is 1.3 s; the
longest gap between phrase cues is 5.0 s (1:46.7–1:51.8), filled by continuous motion.

| Speech | Visual obligation |
|---|---|
| **S01** one setting / quietly breaks a rule | Ring on the mode switch; rule d/dx sin x = cos x pulses, its "=" becomes a red ≠ in DEG |
| Grab it / Radian mode / sine of zero point zero one | Calculator centred; switch to RAD; the display types sin(0.01) as it is spoken |
| You get back almost exactly what you typed | 0.0099998 written, then "≈ 0.01" in the accepted colour |
| switch to degrees / same thing / guess: same answer? | Switch to DEG, same keys, display shows "?" and holds through the question |
| Fifty-seven times smaller | 0.000174533 appears; RAD and DEG bars, the DEG bar 1/57.3 as long, "÷57.3" |
| **S02** That fifty-seven / slope of sine is cosine | RAD rule exact beside DEG rule with ÷57.3 |
| 2025 study / seven out of ten | Ten figures, seven marked; source line with arXiv number and 70.7% of 769 |
| swings or spins | Pendulum and wheel, T = 2π√(L/g) and v = rω, "both assume radians" |
| where the fifty-seven comes from / never memorise the rule | 57.3 underlined in the DEG rule, then the RAD rule pulses |
| **S03** sine of a small angle is the angle | Small wedge x on the circle, sin x ≈ x with "?", example sin(0.01) |
| Why would a unit care? | "rad or °?" on the wedge |
| **S04** circle with radius one | Circle with radius 1 |
| three hundred sixty equal slices / any number would have worked | 360 ticks and "360 equal slices"; the count cycles through other numbers |
| Walk along the edge / distance is the angle | Walker on the rim, walked arc in the radian colour, θ = s |
| one radian / fifty-seven point three degrees | Arc of one radius, "1 rad ≈ 57.3°" |
| full turn is two pi | Rim marks 1–6 and "full turn = 2π ≈ 6.28" |
| walk just zero point zero one / height above the start is the sine | Lens on the start point, ×133 inset, the 0.01 arc grows |
| almost a straight line going up | Guide arrow up the inset rim |
| Height gained / Distance walked | Height bar and "sin(0.01) = 0.0099998", distance bar and "0.01" |
| **S05** both are lengths, nearly coincide | Bars pulse together |
| not a length… a count of slices | "0.01°" and "0.01° = 1/100 of a slice" |
| every angle… everywhere? | Rule returns with "?" |
| **S06** one unit of distance every second | Walker moves, readouts t and s tick together, dθ/dt = 1, speed = 1 |
| velocity points along the rim, at right angles | Arrow v, right-angle mark, radius drawn |
| height changes: the upward part of your velocity | Dashed v↑ grows; d/dθ sin θ = v↑ |
| Turn the radius triangle a quarter turn | Radius triangle rotates 90° onto the velocity triangle |
| sideways part, cosine, becomes the upward part | cos θ on the radius triangle's base, then on the velocity's upright; v↑ becomes cos θ, ✓ |
| At the start… rate one / At the top… rate zero | Walker to 0°: "rate 1", cos 0 = 1 ✓; to 90°: "rate 0", cos 90° = 0 ✓ |
| **S07** the angle is the distance… speed one | "because", θ = s, \|v\| = 1, walked arc |
| one hundred eighty degrees / slope of sine? | Ring at 180°, equation with "= ?" |
| Moving straight down / minus one | Walker to 180°, arrow down, "?" becomes −1 |
| cosine of one eighty is minus one | cos 180° = −1 ✓ |
| **S08** Now count in degrees | Ticks brighten; 1° slice with leader |
| three-hundred-sixtieth / two pi over three sixty / zero point zero one seven four five | 1° = 1/360 turn = 2π/360 ≈ 0.01745 radius, term by term |
| which is one fifty-seventh | ≈ 1/57.3 radius; ruler of one radius with 57.3 steps, the first step marked 1° |
| per degree… cosine divided by fifty-seven | d/dx sin(x°) ≈ cos(x°) ÷ 57.3 |
| fifty-seven from the start | 0.000174533 ≈ 0.0099998 ÷ 57.3, "the calculator, from the start" |
| Degrees do not make calculus wrong / passenger | ✓, then d/dx sin(x°) = (π/180)·cos(x°) with the brace "passenger" |
| **S09** take the slope of sine four times | RAD chain built step by step to a boxed sin x ✓ |
| In degrees… less than one ten-millionth | DEG chain with powers of π/180; (π/180)⁴ ≈ 9.3×10⁻⁸ < 1/10,000,000; a flat "sine after four slopes" beside the dashed original wave |
| **S10** pendulum's period | Pendulum swinging, L and g labelled, T = 2π√(L/g) term by term |
| replacing the sine of the swing angle with the angle | sin θ → θ "for a small swing" |
| ten degree swing / zero point one seven four five / one seven three six / half a percent | 10° on the swing; 10° = 0.1745 rad; sin(0.1745) = 0.1736; ≈ 0.5% apart |
| sine of ten is ten | "sin 10 = 10" in the false-claim colour |
| what the number thirty actually measured | 30° wedge, its 30 slices, "30 of 360 equal slices" |
| maps, buildings and set squares / angles stay put | Compass, building corner, set square, "angles stay put" |
| Radians win… start changing | Wheel spins faster with a live θ readout in radians |
| **S11** one circle / radius one | Circle and radius 1 |
| Bend the radius around the rim | Radius bends onto the rim; wedge and "1 rad" |
| every radian angle is a distance… one radian per second | Walker, θ = s ⇒ dθ/dt = 1 |
| tiny steps… sine of x is about x | Mini zoom with height and arc; sin x ≈ x |
| every step… slope of sine is cosine | Velocity, cos segment; d/dx sin x = cos x |
| Degree ticks… one fifty-seventh of a radius / the passenger | Ticks return; 1° slice; 1° ≈ 1/57.3 radius becomes passenger = π/180 |
| **S12** angle is the distance itself / passenger is one | DEG passenger π/180 beside RAD passenger = 1; θ = s on the walked arc |
| change per step… only a radian step is a real distance | Three equal steps on the rim; Δθ = Δs |
| e to the i theta walks the unit circle at exactly speed one | Complex plane; walker labelled e^{iθ}; arrow i e^{iθ}; d/dθ e^{iθ} = i e^{iθ}; \|i e^{iθ}\| = 1 |
| our i to the i video | At the top e^{iθ} = i, e^{iπ/2} = i, then i^i |

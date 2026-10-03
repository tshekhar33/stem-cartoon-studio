# Fact check

Every spoken claim and every on-screen number, checked by computation (Python `math`, double
precision) or by source. Times are film times.

## Spoken claims

| Time | Claim | Check | Result |
|---|---|---|---|
| 0:08 | Radian mode: sin of 0.01 gives back almost exactly what you typed | sin(0.01) = 0.0099998333 | True |
| 0:20 | In degrees the result is fifty-seven times smaller | sin(0.01°) = 0.000174532924; ratio 57.2948 | True (57.3, spoken as "fifty-seven") |
| 0:23 | That 57 is why sin′ = cos holds in one mode and not the other | d/dx sin(x°) = (π/180)·cos(x°); numeric derivative at 30° = 0.015115 = (π/180)·cos 30° | True |
| 0:28 | A 2025 study: seven out of ten university students didn't know that | Ben-Zion et al. (2025), arXiv:2503.01525: 769 college students in Israel, the US, China and India; 26.3% correctly said formulas like d/dx sin x = cos x need radians, 70.7% said degrees work too | True. Checked against the paper during topic research; not re-fetched in the production session |
| 0:33 | Physics formulas for anything that swings or spins depend on it | Pendulum period uses sin θ ≈ θ (radians); v = rω needs ω in rad/s | True |
| 0:43 | In radian mode the sine of a small angle is the angle itself | sin x = x − x³/6 + …; at x = 0.01 the gap is 1.7×10⁻⁷ | True as an approximation; the picture says "≈" |
| 0:57 | 360 slices is a choice; any number would have worked | Historical convention (Babylonian base 60); grads (400) and turns also exist | True |
| 1:05 | The distance you walk on a radius-one circle is the angle | Arc length s = rθ with θ in radians; r = 1 | True (definition of the radian) |
| 1:09 | One radian is about 57.3 degrees | 180/π = 57.29578 | True |
| 1:13 | A full turn is two pi, about 6.28 | 2π = 6.2832 | True |
| 1:17–1:31 | Walk 0.01: height gained 0.01, distance walked 0.01 | Height = sin(0.01) = 0.0099998 | True to the precision shown |
| 1:36 | Both are lengths and they nearly coincide | Same as above | True |
| 1:39 | In degrees, 0.01 is a count of slices, not a length on this picture | 0.01° = 1/100 of a 1° slice; its arc is 0.000175 radius | True |
| 1:53–2:20 | At speed one, the slope of sine is the upward part of the velocity, and turning the radius triangle a quarter turn gives the velocity triangle | Position (cos θ, sin θ); velocity (−sin θ, cos θ)·dθ/dt = radius rotated 90°; dθ/dt = 1 ⇒ d(sin θ)/dt = cos θ | True |
| 2:25–2:34 | At the start, rate one = cos 0; at the top, rate zero = cos 90° | cos 0 = 1, cos 90° = 0 | True |
| 2:42–2:54 | At 180° the walker moves straight down at speed one, slope −1 = cos 180° | Velocity at θ = π is (0, −1) | True |
| 2:56 | Each degree walks 1/360 of the way: 2π/360 ≈ 0.01745 of a unit, one fifty-seventh | 2π/360 = 0.0174533 = 1/57.2958 | True (rounded) |
| 3:07 | Per degree, the height changes at cosine divided by 57 | (π/180)·cos(x°) = cos(x°)/57.2958 | True (rounded) |
| 3:18 | The passenger is π/180 | Same | True |
| 3:24 | In radians, four slopes of sine land back on sine exactly | sin → cos → −sin → −cos → sin | True |
| 3:29 | In degrees, back on sine shrunk to less than one ten-millionth | (π/180)⁴ = 9.2792×10⁻⁸ < 10⁻⁷ | True |
| 3:38 | Pendulum period 2π√(L/g) comes from replacing sin θ with θ | Linearising θ″ = −(g/L) sin θ requires θ in radians | True |
| 3:46 | 10° = 0.1745 rad; its sine is 0.1736; half a percent apart | 0.174533 rad; sin = 0.173648; difference 0.510% | True |
| 3:55 | In degrees the same step would claim sin 10 = 10 | Applying sin x ≈ x to x = 10 (degrees) | True as a reductio; shown in the "false claim" colour |
| 4:04 | Degrees suit maps, buildings and set squares, where angles stay put | Compass bearings, 90° corners, 30°/45°/60° set squares | Opinion, reasonable |
| 4:17 | Bend the radius around the rim: that length is one radian | Definition | True |
| 4:42 | Degree ticks cut the rim into 360 pieces, each 1/57 of a radius long | 2π/360 = 0.017453 radius | True (rounded) |
| 4:50 | A radian is the only angle unit where the angle is the distance, so the only one with passenger 1 | A unit worth c radians gives d/dx sin(cx) = c·cos(cx); the factor is 1 only for c = 1 | True |
| 5:05 | e^{iθ} walks the unit circle at exactly speed one | d/dθ e^{iθ} = i·e^{iθ}, modulus 1 | True |

## On-screen labels

| Label | Check | Result |
|---|---|---|
| sin(0.01) = 0.0099998, ≈ 0.01 | 0.0099998333 | True |
| sin(0.01°) = 0.000174533 | 0.000174532924 | True |
| ÷57.3 (degree bar), d/dx sin x° ≈ cos x°/57.3 | 57.2948 / 57.2958 | True, rounded, marked ≈ |
| 7 of 10; source line "arXiv 2503.01525 (2025): 70.7% of 769 students said sin′ = cos in degrees too" | Paper as above | True |
| T = 2π√(L/g), v = rω, "both assume radians" | Standard results | True |
| ×133 on the zoom inset | Inset scale 320 per unit radius ÷ drawn radius 2.4 = 133.3 | True after correction (was ×320) |
| 1 rad ≈ 57.3°; full turn = 2π ≈ 6.28; rim marks 1–6 | As above | True |
| 0.01° = 1/100 of a slice | 0.01/1 | True |
| dθ/dt = 1, speed = 1, \|v\| = 1, θ = s | Unit speed on a unit circle | True |
| cos 0 = 1, cos 90° = 0, cos 180° = −1, slope at 180° = −1 | Exact | True |
| 1° = 1/360 turn = 2π/360 ≈ 0.01745 radius ≈ 1/57.3 radius; ruler "57.3 steps" | As above | True after correction (the last step said "=") |
| d/dx sin(x°) ≈ cos(x°) ÷ 57.3 | Rounded | True after correction (said "=") |
| 0.000174533 ≈ 0.0099998 ÷ 57.3 | 0.0099998/57.3 = 0.000174517 | True after correction (said "=") |
| d/dx sin(x°) = (π/180)·cos(x°) | Chain rule | True |
| Degree chain: (π/180)·cos, −(π/180)²·sin, −(π/180)³·cos, (π/180)⁴·sin | Repeated chain rule, signs checked | True |
| (π/180)⁴ ≈ 9.3×10⁻⁸ < 1/10,000,000 | 9.2792×10⁻⁸ | True |
| 10° = 0.1745 rad; sin(0.1745) = 0.1736; ≈ 0.5% apart | sin(0.1745) = 0.173616 | True |
| 30°, "30 of 360 equal slices"; compass 40°, corner 90°, set square 30° | Illustrative values | True |
| θ = x.xx rad (spinning wheel readout) | Readout is the wheel's own angle in radians | True |
| 1° ≈ 1/57.3 radius → passenger = π/180; RAD passenger = 1 | As above | True |
| Δθ = Δs | Unit circle | True |
| d/dθ e^{iθ} = i e^{iθ}; \|i e^{iθ}\| = 1; e^{iπ/2} = i; i^i | Euler's formula; i^i = e^{−π/2} = 0.2079 (principal value) | True |

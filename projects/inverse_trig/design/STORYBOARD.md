# Storyboard: The Visual Proof That Makes Inverse Trig Obvious

**Studio's outline is the storyboard.** Its beats and voice-over are kept as chosen (hook version 1, five chapters and
the closing question). Planned times are from `audio/timing.planned.json` (3:51 of voice, 4:06 with the end screen);
the film follows the recording. Every number on screen comes from `tools/verify_math.py` and
`research/compute_inverse_trig.py`.

**World: "The Reverse Circle".** The thumbnail's picture: a navy board, one white unit circle, a **cyan beam** for the
input (a height, a width, a slope), a **magenta arc** for the output (the answer, an arc length). Yellow marks what
the voice names, and red marks only the notation trap. It is the sequel to "You Can Rebuild All of Trig From This One
Circle", so the circle is the same object, now read backwards.

## Beats

| Planned | Studio's beat (screen, with the fixes) | Pip's job |
|---|---|---|
| 0:00 | The thumbnail frame: the dot at 0.5, the dashed beam, the magenta arc lighting up | Pip stands on the x-axis by the point (1, 0) |
| 0:04 | The beam runs backwards to the axis; "inverse sine" | Pip walks the arc from (1, 0) up to the beam |
| 0:09 | "TRIG IN REVERSE"; the radius r = 1 lights | Pip stops where the beam lands |
| 0:13 | A bracket on the arc: π/6 ≈ 0.524 = 30° | Pip holds up the bracket |
| 0:20 | Three cards: −90° to 90°, arc-sine, π | Pip points at each |
| 0:30 | The dot slides past 1 into empty space (h6 as recorded) or the arc glows towards a π (h6 fixed) | Pip shrugs at the gap |
| 0:34 | Ch 1: the arc unrolls into a straight ruler beside the radius: the angle in radians is the arc length | **Pip unrolls the arc like a tape** |
| 0:40 | sin⁻¹(0.5) = π/6 ≈ 0.524; the name arc-sine written along the arc | |
| 0:48 | The trap: sin⁻¹(0.5) = 0.524 in white against 1/sin(0.5) = 2.086 (0.5 in radians) in red, a warning edge | Pip stamps the red one |
| 0:59 | Ch 2: the beam at 0.5 extends left: two hits, 30° and 150° | |
| 1:03 | The angle keeps turning: 390°, 510°, … the same two points | **Pip runs laps** round the circle, the counter rising |
| 1:18 | The left half dims; the right half glows (−90° to 90°) | Pip slides the dimmer |
| 1:30 | Cosine: a vertical beam reads widths; the right half hits each width twice (mirror); the upper half glows (0° to 180°) | |
| 1:39 | Tangent: the tangent line at x = 1, the slope beam; the open right half; tan⁻¹(1,000,000) = 89.99994°, the ray never vertical | Pip climbs the tangent line and never reaches the top |
| 1:50 | "the usual choice": all three halves at once (the one-circle diagram) | |
| 1:55 | Ch 3: a point walks round the full circle; its mirror on the right half follows; the zigzag is drawn live | Pip walks the full circle; his twin stays on the right |
| 2:07 | 120° → 60° (the mirror); 10 rad → 3π − 10 ≈ −0.575 | |
| 2:19 | sin⁻¹x + cos⁻¹x = 90°: the two arcs fill a quarter turn | |
| 2:24 | Ch 4: a small step in height and the arc it costs, at height 0, 0.5, 0.9, 0.999; a counter: 1, 1.15, 2.29, 22.4 | **Pip climbs the arc**, slowing near the top |
| 2:46 | 1/√(1 − x²), the small right triangle at the point | |
| 2:51 | Tangent: 1/(1 + x²), the trig symbols fading off the formula | |
| 2:58 | Ch 5: the curve 1/(1 + x²); its area from 0 to 1 fills | Pip paints the area |
| 3:05 | = tan⁻¹1 = π/4: the 45° arc on the circle above | |
| 3:13 | The strips 1, −1/3, +1/5, −1/7 … adding up (with "× 4") | Pip stacks the strips |
| 3:20 | A timeline: Madhava (Kerala, about 1400) … Gregory 1671, Leibniz 1673; no portraits | |
| 3:30 | Partial sums ticking: 1,000 terms, × 4 = 3.1406 | |
| 3:36 | The two triangles (3 : 1 and 2 : 1) lock together: 26.565…° + 18.434…° = 45° | Pip snaps them together |
| 3:50 | "Why?" End screen (15 s): channel slot, next video (the π/4 film) | Pip hosts |

## Notes for the build

- The thumbnail's picture opens the film at 0.0 s (`covers_reverse.py` has its exact geometry).
- The zigzag, the slope counter and the partial sums come from `research/compute_inverse_trig.py`.
- Holds need motion over a real area: the beam pulses, the arc's glow travels, the laps keep turning.
- If the owner adopts the h6 fix, the 0:30 beat changes from "past 1" to the π promise.

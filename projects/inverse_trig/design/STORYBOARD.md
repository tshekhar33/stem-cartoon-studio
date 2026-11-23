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

## As built (24 Nov 2026, on the recording)

The recording is 3:55.6; the pause edit (`tools/insert_pauses.py`) gives it a natural rhythm: 81 edits, 40.4 s
(chapter interludes 15.9 s, payoff silences 8.3 s, breaths at commas and dashes 8.5 s, sentence gaps 5.2 s, question
beats 1.8 s, one held beat 0.3 s). The narration ends at 4:35.9 and the film runs 4:50.9.

**YouTube chapters** (from the chapter cards):

| Time | Chapter |
|---|---|
| 0:00 | Trig in reverse |
| 0:37 | The arc is the angle |
| 1:06 | Why half the circle goes |
| 2:11 | The zigzag |
| 2:47 | How fast the arc grows |
| 3:31 | The arc that finds π |
| 4:15 | One more puzzle |

**Pip, upgraded** (`pip2.py`, on rig v3): a face (eyes that follow what he looks at, blinks, brows, mouth, ten
expressions), reaction marks (!, ?, sweat, sparkles, dizzy stars, z's), hops with squash and stretch, a scarf that
streams with his speed, a slide, and mounts so he walks round the circle, up the line x = 1 and flips between surfaces.
His jobs by chapter:

- Hook: holds the cyan bead at height 0.5 in the cover frame, lifts it to "hand it a height", presents the three
  promise cards, and lets the bead rise past 1 (a push-in on his reaction when the beam misses).
- Chapter 1: pulls the arc straight into a tape 0.524 long; walks into the notation trap (a trapdoor opens in front
  of him), windmills, then hops over the hole and slams a plunger that stamps "NOT THE SAME".
- Chapter 2: runs laps round the circle while his angle counter climbs (390°, 510°, 750°, 870°), ends dizzy
  (a close-up), stomps and the left half breaks off; flips onto the tangent line and climbs it until the slope reaches
  1,000,000; comes back tired and jumps down to present the usual choices.
- Chapter 3: pushes a point past the boundary; walks the circle while his twin (sin⁻¹(sin x)) mirrors him on the right
  half and the zigzag draws itself; stands at 120° and 10 rad with the twin at 60° and −0.575 (a close-up on both).
- Chapter 4: climbs the quarter circle from the vertical wall to the flat top (the meters follow his height), tired
  at 0.999, slides down the arc, lands, and waves the trig symbols away.
- Chapter 5: holds up the key, paints the area under 1/(1 + x²) with a roller, leaps between the partial sums of
  1 − 1/3 + 1/5 − …, runs the 271 years from Madhava to Gregory, and yawns at the slow counter.
- Close: guides the 2 : 1 triangle onto the 3 : 1 triangle to make 45°, shrugs "Why?", hosts the end screen.

**Where the voice is loose, the screen carries the truth** (the owner recorded the queried lines as written):
h6's question is answered on screen ("above 1, the beam misses the circle; no angle has a sine above 1"); "literally"
stays in the voice; "curvature flattens" is shown as "the circle flattens out"; "belongs to Madhava" is shown as
"credited by later Kerala texts"; the series is shown from 1/(1 + x²) = 1 − x² + x⁴ − … and its areas; "1,000 terms
yields 3.1406" is shown as 4 × the sum; 1/sin(0.5) is labelled "(0.5 in radians)".

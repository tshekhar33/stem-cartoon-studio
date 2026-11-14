# Visual system: arctic-phase-walk

One persistent instrument, the unit circle, on a light cool substrate. Every claim is shown as
a measured state on that circle: a walked arc, a height, a velocity, a count of slices.
Constants live in `src/theme.py`; shared constructors in `src/components.py`.

## Palette (STYLE_LIBRARY.json "arctic-science")

| Role | Hex | Meaning in this film |
|---|---|---|
| Background | `#E9F0EE` | cool mint-grey substrate |
| Ink | `#172B33` | circle, structure, ordinary text |
| Context | `#526871` | guides, axes, dimmed context, captions |
| Primary | `#246D78` | walked distance = radian angle (θ, s, arcs, "RAD") |
| Secondary | `#B85C3E` | sine = height |
| Measure | `#8A682F` | cosine = sideways reach; always dashed when drawn as a segment |
| Question | `#745E8A` | degrees, slices, the passenger π/180, open questions |
| Active | `#527F68` | accepted or checked results (✓, ≈ 0.01, ≈ 0.5%) |
| Invalid | `#A43D4A` | false claims only (≠, "sin 10 = 10", the 7 of 10 who got it wrong) |
| Panel | `#DCE7E4` | calculator display and inset paper |

At most two saturated accents carry meaning in a normal frame; small text uses ink or context.
Sine and cosine are separated by hue and by line style (solid vs dashed), so they stay
distinct without colour vision.

## Typography

IBM Plex Sans for words, IBM Plex Mono for the calculator, LaTeX (Computer Modern) for all
mathematics. Equations are 44–66 pt in the lane, labels on the figure 30–44 pt, captions 20–28 pt.
No decorative boxes: an enclosing shape appears only when it is a real region (calculator,
zoom inset, the boxed sin x that the four-slope chain returns to).

## Layout

- Frame 14.22 × 8 units. Circle centre (−3, −0.45), radius 2.4 units, fixed from 0:43 to the end.
- Right-hand equation lane centred at x = 3.55; rows have fixed slots and are aligned on "=".
- The bottom band below y = −3.0 is kept free of active evidence.
- Figure and its explanation share one viewing zone: values sit beside the geometry they describe.

## Background

`PhaseRipples`: four concentric ink rings leave the circle and fade, peak opacity 0.10, one
cycle every 14 s. It is driven by absolute film time, so it joins seamlessly at every chapter
cut and gives every hold a closed motion cycle. Deviation from the library's
"phase-and-caustic-field": the rings run on film time, not on the walker's angle.

## Motion grammar

- Walk: the walker, its dot, the sine segment, the velocity arrow and every attached label are
  functions of one angle tracker; nothing is positioned by hand per frame.
- Measure: values appear on the spoken token, beside the quantity they measure.
- Zoom: a lens ring at the source point, lens lines to an inset frame, a magnification tag
  computed from the inset scale (×133).
- Rotate: the radius triangle turns a quarter turn about the centre and lands on the velocity.
- Pulse: an emphasis is a brief scale pulse in the object's own colour; a line (rim, arc,
  sine, radius, arrow) thickens to up to 1.9 times its stroke, at most 8 wider, and returns.
- Retire: objects fade out fully and are removed with their family.

## Geometry invariants

- The walker's dot is always exactly on the rim at the tracked angle; the sine segment runs from
  the axis to that dot; the velocity arrow is tangent there with length one radius (speed one).
- v↑ is the vertical component of that arrow, R·cos θ, drawn from the walker.
- Ticks are exact 1° divisions; the 1° slice is exactly 2π/360 of the rim.
- The ruler's steps are one radius ÷ 57.2958; the pendulum's swing peaks at exactly 10°.

## Similarity check against the last three projects (STYLE_HISTORY.json)

| Dimension | pi-314-return-short | pi-314-benchmark-short | kakeya_needle_problem_long | This film |
|---|---|---|---|---|
| Substrate | dark charcoal etching | light indigo parchment | true black with documentary inserts | light cool mint-grey |
| Typography | Helvetica Neue, STIX Two Math | Baskerville, Helvetica Neue, STIX | Avenir Next, Baskerville, MathTex | IBM Plex Sans/Mono, LaTeX |
| Hues | cream, charcoal, teal, copper | indigo ink, blue, brown, green | steel blue, copper, white ink | petrol teal, terracotta, ochre, violet |
| Background | static | static | specimen lighting, parallax | ambient phase ripples |
| Focus device | endpoint at 320× | sector comparison | needle specularity | walker on a fixed instrument, zoom ×133 |

At least four dimensions differ from each predecessor. The closest is the parchment
instrument (light substrate, centred instrument); substrate hue, typography, background motion
and the character-led walk distinguish this film. Add this film to `STYLE_HISTORY.json` after
the owner approves it.

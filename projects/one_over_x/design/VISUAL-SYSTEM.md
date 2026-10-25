# Visual system: the 1/x re-upload

The owner asked for a black theme (2026-10-25). The live video was dark grey at 720p, with small
maths and long still stretches. This rebuild keeps its narration and changes the picture.

## The frame

- **Substrate:** pure black `#000000`. Maths in chalk `#EDEDE8` (Computer Modern), labels in IBM
  Plex Sans.
- **Ambient layer:** faint rings (`#2A3138`) centred on the area under the curve. They run on
  absolute film time, so the cuts never jump.
- **One plot (`theme.PLOT`):** plot point (x, y) maps to screen (−5.9 + 1.25x, −2.85 + 3.6y). Every
  chapter that shows the curve uses it, so a region or label made in one chapter sits on the same
  pixels in the next.
- **Lane (right, centre x = 3.6):** the formula column, above the curve's tail.
- **F_n plot (S10–S11):** its own mapping, origin (−6.3, −0.75), 1.12 units per step, x up to 6,
  so the family of curves stays clear of the lane.

## Colour code

| Colour | Meaning |
|---|---|
| Teal `#2EC4B6` (second shade `#1D8C83`) | The area A under 1/x, and the slabs that equal it |
| Gold `#F2C14E` | The logarithm: ln, e, the second region in A(ab) = A(a) + A(b), the +C and the constant |
| Red `#FF5A5F` | What breaks: the zero denominator, infinity, strikes, the "n ≠ −1" sticker |
| Violet `#A78BFA` | The power n and anything it drives |
| Green `#5DD39E` | Checks |
| Dim `#8B96A0`, axis `#5B6670` | Secondary labels, axes and ticks |

## Motion rules

- Every phrase of the narration starts a move (`Chapter.go` at `w(phrase)`); QA fails any stretch
  of 2.5 s or more where only the rings move.
- Areas move by the film's own operations: stretch about the y axis, squash onto the x axis
  (`film.scale_about_axis`), so the viewer sees the area stay the same.
- Live readouts (`DecimalNumber` with updaters) are frozen with `clear_updaters()` before they are
  pulsed or morphed; a changing glyph count breaks Manim's Transform.
- Each chapter rebuilds the exact last frame of the one before. A copy that will move starts
  invisible on top of its original, so two stacked fills never brighten the first frame.
  Region labels sit above moving slabs (`z_index` 3).

## Sound

`tools/sfx.py` (the trig-table system) synthesises marimba plucks, wood and glass ticks, bells,
chimes, whooshes, pops and thuds from each scene's `SFX-CUE` log. The effects track sits about
23 LU under the original voice-and-music track and is mixed before the limiter.

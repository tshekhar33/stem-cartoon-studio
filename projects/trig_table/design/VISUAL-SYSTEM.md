# Visual system: the trig-table film

The owner asked for this film "in style of our radian video", engaging, with smooth motion and
soft, pleasing sound effects (2026-10-25). The radians film is the series standard; the trig
identities v1 was rated "worst", and the main reason was a busy frame with nothing moving.

## The frame

- **Substrate:** the radians mint `#E9F0EE`. Ink `#172B33`. IBM Plex Sans for labels and Computer
  Modern for the maths.
- **Ambient layer:** the radians phase ripples, centred on the circle. They run on absolute film
  time, so the cuts never jump.
- **Instrument (left):** a half circle on a diameter of length 1. It has D = 5.2 screen units,
  its centre is O = (−3.3, −0.3), and it has three quarter cuts. The whole circle fits above the
  safe bottom, so the hexagon and the pi chapters never need a camera move.
- **Docked table (top right):** the film's spine. It starts empty (0:01). Each value lands in its
  cell, by a flight from where it was derived, at the moment the voice says it. It switches to
  squares for the board questions (3:42) and comes back complete for the end screen.
- **Lane (right, under the table):** the working and the live readouts.
- **Delta:** stands at the foot of the lane. It points at what the voice names and waves through
  the end-screen tail.

## One rig

All the geometry hangs off one `Rig` (`src/components.py`) with two trackers:

- **θ (degrees)** moves P. The sides, the drop, the two shadows, the angle arc, the right-angle
  mark and every label riding on them follow it each frame.
- **z** carries the whole instrument between its home on the left and the small copy that sits
  under the table during the board questions (`MINI_K` = 0.6, `MINI_C`). The shrink at 3:40 and
  the return at 4:45 are therefore single smooth moves, with every part still attached.

## Colour code (the radians code)

| Colour | Meaning |
|---|---|
| Amber `#8A682F` | Cosine: the side AP, the left shadow AF = cos²θ, the cos row |
| Rust `#B85C3E` | Sine: the side PB, the right shadow FB = sin²θ, the sin row, every "½" that is sin 30° |
| Purple `#745E8A` | Tangent: the tan row, tan² = right ÷ left |
| Teal `#246D78` | Radius, centre, the equilateral triangle, the hexagon, π, anything the voice is about to explain |
| Green `#527F68` | Checked results (boxes, ticks) |
| Red `#A43D4A` | What cancels, what is not defined, strikes |
| Ghost `#9AABB0` | Memorised without a reason |

## Motion rules

- Every value the voice derives travels: it flies from the lane into its table cell, or from a
  cell into the working, along an arc. Nothing just appears in the table except "n.d.", which
  is the absence of a value.
- The angle moves with `smooth`, and each move lands on the word that names the new angle (the
  quarter-mark runs at 2:17 and 3:01).
- Each chapter rebuilds the exact last frame of the one before. Transient lane items fade 0.3 s
  before the cut. The rig, the table and the hexagon token stay on screen across the cut.

## Sound

`tools/sfx.py` synthesises every sound (no samples) and adds a soft room reverb:

- marimba plucks rising on C-major pentatonic for sequences;
- wood ticks for the quarter cuts;
- glass ticks for table rows;
- bells for results (C, E, G);
- a two-bell chime for a completed box;
- soft whooshes and swishes for moves and line draws;
- a pop for anything landing;
- a low thud for strikes;
- a wood count for the 5-second pause.

Each scene logs `SFX-CUE time kind gain` (`Chapter.sfx`, or `go(..., sfx=)`) at the exact frame.
The SFX track sits about 18 LU under the voice, so the sounds stay soft. It is mixed after the
voice gain and before the limiter.

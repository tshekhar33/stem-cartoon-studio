# Visual system: mint and the area-1 rectangle (v2)

The film's instrument is the rectangle of area 1, with sides cosec θ + cot θ and cosec θ − cot θ
(and its twin, sec θ ± tan θ). Constants live in `src/theme.py`; shared constructors in
`src/components.py`.

## Why v2 exists

The owner rated proof v1 below the radians film and asked for a self-evaluation. Frame by frame
against `radians_master_v1_1080p.mp4`, v1 fell short in these ways:

| v1 problem | Radians film | v2 change |
|---|---|---|
| The rule lived in a tiny text card (22 pt) in the corner; nothing on screen *was* the rule | One persistent instrument, the unit circle | `rule_rect()`: the rectangle itself is docked top-left with readable side labels (32 pt). It leaves the dock whenever a question uses it (S08 p and 1/p, S11, S12, S14) and the twin replaces it at the end of S09 |
| "Write the 1 as its rectangle", the film's core move, was a text substitution | Every claim shown as a measured state | S07, S10, S13: a copy of the docked rectangle flies onto the 1 in the formula, then its two side labels fly into the product that replaces the 1 |
| No measured values; the claim "always 1" was only asserted | Values measured beside the geometry | Live `product_readout()` (DecimalNumbers) under the moving rectangle in S01, S04 (cosec² − cot²), S06 (to 90°) and the end-screen tail |
| Background strip of small rectangles read as platform UI noise | Concentric phase ripples from the instrument | `IsoAreaField`: faint curves x·y = k sweep from the bottom-left corner, every point on one curve the far corner of a rectangle of the same area |
| Text walls: up to 7 lines at one weight | 2–3 large lines | Consumed lines dim to GHOST (S08, S10, S13); the 1-to-rectangle flight makes the key line visually distinct |
| S04–S06 squares small and crammed bottom-left | Instrument fills its half | Squares 2.75 units per unit length (was 2.3), triangle 3.3 (was 3.0), lane equations 44–48 pt |

## Palette

| Role | Hex | Meaning |
|---|---|---|
| Background | `#E9F0EE` | series substrate |
| Ink | `#172B33` | structure, ordinary text |
| Context | `#526871` | guides, braces, the memorised trick |
| Teal | `#17777C` | hypotenuse: cosec θ, sec θ |
| Purple | `#745E8A` | free leg: cot θ, tan θ |
| Amber / Area | `#9A6B1F` / `#E4AE4A` | the side of length 1 and every region of area 1; the measured product 1.000 |
| Red | `#CF4A3E` | what cancels |
| Active | `#527F68` | checked results |
| Ghost | `#9AABB0` | superseded working |

## Layout

- Dock: the rule rectangle's top-left corner at (−6.85, 3.78); board-question cards dock
  right-aligned at x = 6.85, at most 8.4 wide, so the two never meet.
- Delta's rest spot is the foot of the right lane, (6.3, −2.85).
- The band below y = −3.0 holds no evidence.

## Motion grammar

- Dock and use: the docked rectangle is copied, never moved, when a question uses it, so the rule
  stays visible while it is applied.
- Land and unfold: rectangle → soft amber box on the formula's 1 (path arc), then its long and
  short labels → the two brackets of the product, and the box → a box round the product.
- Measure: readouts are functions of the same angle tracker as the rectangle.
- Ask: a question arrives large mid-frame, is read with a highlighter synced to the voice, and
  docks into its card slot before the working starts.
- Background curves run on absolute film time, so every chapter cut joins without a jump.

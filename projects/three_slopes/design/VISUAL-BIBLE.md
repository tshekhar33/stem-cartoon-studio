# Visual bible: "Pier Fair"

The film asks why sine, eˣ and ln x have three different slopes at the same height, and answers with three kinds of
motion: rotation, proportional growth, and growth read backward. The world is a small fair on a pier at night.

## World

- **The pier deck is the x-axis.** Below it is dark water, so negative values dip into the water as in Lantern Lake;
  the channel's night look carries over.
- **Festoon lights** strung across the top of the frame (warm bulbs that breathe slowly), a far skyline of fair
  silhouettes, stars.
- **The unit circle is a Ferris-wheel ring** with spokes and a hub on the deck. The moving point is a gondola that
  always hangs upright. Pip rides it.
- **The exponential is a coaster track** (rails with cross-ties). Pip rides a small cart whose floor tilts with the
  track: the cart's tilt is the slope.
- **The clock is a stopwatch** Pip holds. In the logarithm act it reads time against position.
- **The d/dx machine** (hook only): a fair booth with a hopper. A card goes in, its derivative card comes out.

## Pip and his props (the engagement plan)

Pip is on screen for about 40 % of the film and always has a job (`research/STICKMAN-ENGAGEMENT-STUDY.md`).

| Prop | What it is in the maths | Used in |
|---|---|---|
| **Slope plank** | a board laid along the tangent; its tilt is the slope, a spirit level on it shows the value | hook, sine peak, eˣ at input 1, ln, close |
| **Gondola / cart** | the moving point | sine (riding the wheel), eˣ (riding the coaster) |
| **Arrow copy** | the radius arrow turned a quarter turn: the velocity | sine |
| **Measuring tape** | compares the velocity's vertical part with the position's horizontal part | sine |
| **Formula cards** | the decisive piece of each derivative (cos, −, e, eˣ, 1/x), carried and slotted in on the word | sine, eˣ, ln |
| **Gain triangles** | rise over a fixed step, stamped at two heights, squeezed into planks | eˣ |
| **Stopwatch and flag** | clock reading against chosen position | ln |
| **Fraction card** | Δposition/Δtime, flipped upside down to Δtime/Δposition | ln |
| **Tightrope** | the height-one line across the three graphs, walked in the close | hook, close |

**Reactions:** "!" and "?" pops, 0.3 s after the cue, held about 1 s, at most one every 15 s.
**Close-ups:** about five, 2–2.5× zoom, 1.5–3 s, for character beats (cold open, "Let's see why", the landing dots,
the card flip, "Can you find their slopes?").

## Colour roles

| Colour | Role |
|---|---|
| SKY `#6EC6FF` | sine and its height |
| PINK `#F78FB3` | cosine, the horizontal coordinate, the derivative of sine |
| YELLOW | eˣ, velocity arrows, highlights |
| TEAL `#2CC7C0` | ln x |
| CORAL | 1/x, minus signs, "negative" |
| CREAM | ink, labels, the deck |
| GOLD | the plank's spirit level and slope values |
| LILAC | ghosts and copies |

## Type and layout

- Latin Modern for maths (formula engine `hk.py`), Inter/Plex SemiBold for labels; nothing under 30 px.
- Keep y > 940 free of key text (captions and the progress bar).
- One focal element at a time; Pip never covers a formula.

## Motion and sound

- Every change lands on its spoken word. Joins are transforms (the circle's rim unrolls into the coaster track;
  the board flips across y = x into the ln graph; the panels return in the close), with one cut after the hook.
- SFX: wheel creak and bearings, coaster clack, plank thunk with a level "tick", card whoosh and slot click, a
  stopwatch tick, a page flip for the board, a rope creak on the tightrope, pops for reactions.

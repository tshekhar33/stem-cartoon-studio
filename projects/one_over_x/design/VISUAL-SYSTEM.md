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
- **Lane (right, centre x = 3.6):** the formula column, above the curve's tail. Since v2 it holds
  one small anchor formula at the top (`film.ANCHOR`, y = 3.12, size 44) and at most three rows
  below it (`film.slot(m, k)`, y = 1.8, 0.7, −0.4, size 50). A new row replaces an old one in
  the same slot; it never lands on top of it.
- **F_n plot (S10–S11):** its own mapping, origin (−6.3, −0.75), 1.12 units per step, x up to 6,
  so the family of curves stays clear of the lane.

## Colour code

| Colour | Meaning |
|---|---|
| Teal `#2EC4B6` (second shade `#1D8C83`) | The area A under 1/x, and the slabs that equal it |
| Gold `#F2C14E` | The logarithm: ln, e, the second region in A(ab) = A(a) + A(b), the +C and the constant |
| Red `#FF5A5F` | What breaks: the zero denominator, infinity, strikes, "n ≠ −1" |
| Violet `#A78BFA` | The power n and anything it drives |
| Green `#5DD39E` | Checks |
| Dim `#8B96A0`, axis `#5B6670` | Secondary labels, axes and ticks |

## v2 rules (after the owner's review of proof v1)

The owner rejected proof v1 on 2026-10-25: "too much overlaps, extra figure in the hook, which
was not even needed, and too loud music bed and effects... create like we did so far, don't try
too much". v2 follows the radians film's grammar:

- **The hook is text only.** S01 writes the three power-rule rows as the voice says them and
  folds them into the rule. No curve, no area, no "?" until the voice reaches the area (S02).
- **No boxes, chips, stickers or cards.** Emphasis is colour and a short pulse (`film.pulse`,
  scale 1.1 to 1.3; 1.2 at most on an exponent, so it never touches its neighbours). The only
  marks drawn over maths are short strike lines.
- **One anchor and three rows** in the lane (see The frame). Labels on the plot sit inside or
  beside what they measure.
- **Effects (v3).** v2 had twelve cues at −10 dB and the owner heard none ("the sfx completely
  vanished, include soft and most relevant and professional SFXs"). v3 has 88 cues, one per
  meaningful event and none on ordinary fades, at four levels (`film.FX_*`, dB against the
  trig-table film's levels):
  - results land on bells and chimes (`FX_KEY`, −6): the same bell every time an area equals A,
    a higher bell for e and ln, a chime for each rule, a glass shimmer for the +C;
  - rows and values appear on marimba plucks (`FX_NOTE`, −8), rising through a sequence;
  - counts and small marks are wood and glass ticks (`FX_TICK`, −8): the powers that work, the
    three doublings, the area passing each quarter as the endpoint slides to e, n stepping down
    toward −1 (descending ticks), the five table rows;
  - moves are swishes and whooshes (`FX_MOVE`, −6), and what breaks (the zero, the strike) is a
    soft low thud (`FX_BREAK`, −9). Pops and the sine riser are not used.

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
chimes, whooshes, pops and thuds from each scene's `SFX-CUE` log. Every pitch is on the D-major
pentatonic (D E F# A B), which belongs to the bed's keys (G and D major, ending in A major), so no
effect clashes with the music. In v3 the effects track (88 cues) measures −38.5 LUFS against
the voice-and-music track's −14.2, and is mixed before the limiter.

**The music bed (v2).** No clean voice file exists, so the bed is turned down inside the mixed
track by `tools/reduce_music.py`. The bed is a mono pad of sustained chords below about 1.2 kHz.
The original mix ducks it about 8 dB under the voice and lets it swell back in every pause, so
the script does two things: it turns each pause of 0.25 s or more down by 12 dB (0.1 s cosine
ramps clear of the words), and under the voice it subtracts the pad's steady partials (a 30th
percentile per frequency bin over 2.5 s, over-subtraction 2, floor −20 dB, nothing above 3 kHz).
Measured on the delivered proofs, pauses fell from −29.4 to −38.0 dBFS while speech stayed at
−18.4 / −18.7 dBFS. The music-only tail after the cut comes from the untouched track at −12 dB
and fades out over the last 3 s.

# Visual system: the (-1)^π film

The owner supplied the narration (ElevenLabs voice "Puja", 3:02), a vidIQ outline, the title
"Why (-1)^π is weirder than you think" and two vidIQ thumbnails, and asked for an engaging film
on that audio (2026-10-25). The style is the radians film's, which the owner rates best. The 1/x
rework set two more rules: keep the frame simple (one anchor formula, at most three lane rows,
no boxes or chips, nothing overlapping), and use soft sound effects that are still heard.

## The idea the pictures carry

The voice gives the formulas. The pictures give one meaning for them, all on the unit circle:

- A logarithm of −1 is a walk round the circle that ends at −1: π (half a turn), or 3π, or 5π, …
  Those are the laps of a spiral that moves slightly inward each turn, so the laps never overlap
  (0:44 to 1:01).
- So (−1)^π = e^{π·log(−1)} means "walk π times as far". Each lap k gives a different end point,
  e^{iπ²(2k+1)}. The points step round the circle by 50.97° each. They never repeat and never
  land on the real axis (1:26 to 1:38, and again under the call to action).
- With the principal branch, Delta walks π half-turns (a distance of π² ≈ 9.87, 1.57 turns) and
  lands on cos π² + i sin π² ≈ −0.9027 − 0.4303 i. The reach is amber and the height rust, as in
  the radians film (1:49 to 2:02).
- Raising that point to the power 1/π takes the short way back: e^{i(π−4)} ≈ 0.654 − 0.757 i, a
  red dot far from −1. That is the rule (b^r)^s = b^{rs} failing (2:15).

## The frame

- **Substrate:** the radians mint `#E9F0EE`. Ink `#172B33`. IBM Plex Sans for labels and Computer
  Modern for the maths. The phase ripples are centred on the circle and run on absolute film time,
  so the cuts never jump.
- **Hook (0:00 to 0:07):** only (−1)^π, then "= ?" on "weirder". Nothing else.
- **Intro (0:07 to 0:26):** a centred column under the docked question: b^n, 2³, 5^{1/2}, then the
  rule (b^r)^s = b^{rs} with a green tick. That rule comes back struck through at 2:04.
- **Instrument (left, from 0:27):** the complex plane at the radians film's place: centre
  (−3.0, −0.45), one unit = 2.4. The real axis comes first; the base slides from 1 to −1 and
  wobbles. Then the imaginary axis and the circle draw out of −1.
- **Lane (right):** the anchor (−1)^π at the top, then at most three rows at y = 1.75, 0.55 and
  −0.65. Rows are centred on x = 3.75, and `film.row` asserts that each one is at most 5.9 wide.
- **Delta** stands on the rim at 1 from 0:32. Its one walk with the voice is the climax, π
  half-turns with a wood tick at each half-turn. It waves at "subscribe", then walks a lap round
  the values through the end-screen tail.

## Colour code (the radians code, plus violet for k)

| Colour | Meaning |
|---|---|
| Teal `#246D78` | A walked distance: an angle, a logarithm, the principal value |
| Pale teal `#5E9BA3` | The later laps (3π, 5π) |
| Violet `#745E8A` | The integer k and the values it picks |
| Amber `#8A682F` | Cosine, the reach: −0.9027 |
| Rust `#B85C3E` | Sine, the height: −0.4303 |
| Green `#527F68` | Checked (b > 0, the rule before it breaks, the concrete answer) |
| Red `#A43D4A` | What breaks: the struck rule and the wrong point 0.654 − 0.757 i |
| Ghost `#9AABB0` | Values not picked |

## The narration edit

In the recording, the line after "becomes e to the power of pi times i pi" says "equals e to the
power of minus pi squared times e to the power of pi times zero, which simplifies to e to the
power of minus pi squared times cosine zero plus i sine zero". That is wrong:
e^{π·iπ} = e^{iπ²}, while e^{−π²}(cos 0 + i sin 0) is the real number 0.0000517. The next
sentence ("Numerically, that's about −0.9027 − 0.4303 i") is right.

`tools/edit_voice.py` cuts exactly that span (11.2 s, at −67 and −77 dBFS points between words).
It leaves 3.3 s of silence in its place. In that silence the screen finishes
(−1)^π = e^{π·iπ} = e^{iπ²}, Delta finishes its walk, and = cos π² + i sin π² appears. The tool
also adds four short pauses (0.4 to 0.6 s) where a result needs time to land. The delivered MP3
is never modified. A one-line re-record ("equals e to the i pi squared, which is cos pi squared
plus i sin pi squared") would let the voice say the step instead.

## Sound

`tools/sfx.py` (the 1/x master's synthesiser, on the D-major pentatonic) makes every effect. The
levels are the 1/x master's calibrated ones (`film.FX_*`). There is no music bed.

- Marimba plucks rise as the rows of a chapter appear.
- Swishes play for moves and draws.
- Wood ticks mark each half-turn of the walk.
- Glass ticks rise as the values for k = 0, ±1, ±2, ±3 appear.
- A sparkle plays as the many values fill in.
- Bells play for landings (the principal value).
- Chimes play for checked results.
- A soft thud plays when the rule breaks and when the wrong point appears.

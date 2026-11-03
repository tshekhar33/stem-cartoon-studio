# Visual bible: hyperbolic functions ("Lantern Lake")

## World

The film is set on a still lake at night. It is the same dusk navy, cream line language and Pip as the calculus film, so the channel reads as one series.

| Maths element | In the world |
|---|---|
| **x-axis** | The waterline. A flip over the x-axis is the curve's reflection in the water: it dips through the surface with a ripple. −e^(−x) *is* the reflection of e^(−x). |
| **y-axis** | A thin glass mirror standing on the water. A flip over the y-axis is a 3D card turn about that mirror. |
| **The origin** | Pip's lantern from the calculus film. In the geometry acts, its beam is the ray from the origin to the point, and the light it leaves on the water and sky is the swept area. |
| **The halfway trick** | Pip's elastic: a cream elastic cord with a bead on its midpoint, stretched between two curves. Pip walks along the waterline carrying it, and the bead draws the even or odd part. |

## Colour roles (fixed for the whole film)

| Role | Colour |
|---|---|
| e^x | YELLOW #F4C542 |
| e^(−x), and f(−x) (mirror images) | LILAC #B39DFF |
| Reflections in the water (−e^(−x), −f(−x)) | LILAC, dashed |
| cosh, even parts, even powers | TEAL #2CC7C0 |
| sinh, odd parts, odd powers | CORAL #EF6A67 |
| f, axes, plain maths | CREAM #F7F3E8 |
| Circle, cos and sin | SKY #6EC6FF |
| Hyperbola | GOLD #FFB347 |
| Lantern light, swept area | warm yellow, translucent |
| i, imaginary parts | VIOLET #C792EA |

## Type

- **Maths:** Latin Modern (the TeX textbook face), 60–110 px for formulas. Italic for variables, roman for digits and function names (cosh, sinh, cos, sin).
- **Words:** Inter Display Medium or SemiBold, never under 30 px at 1080p.
- **Bottom 13 %:** no key text there (captions and the progress bar sit on it).

## Motion

- **Flips:** a 3D card turn with perspective: 0.6 s, ease in-out cubic, with a soft glint on the mirror at mid-turn.
- **Water reflections:** they enter by dipping: the copy scales y from 1 to −1 through the waterline over 0.7 s, and a ripple ring spreads on the water.
- **Curves draw** with a glowing pen tip, 0.8–1.4 s.
- **Formulas** build term by term, each term appearing on its spoken word. Substitutions (x → ix, y → iy) morph glyph to glyph.
- **The circle–hyperbola morph** is honest maths: x² + k·y² = 1 with k going 1 → 0 → −1. It passes through the ellipse and the pair of lines x = ±1 into the hyperbola.
- **Camera:** a slow drift on every hold, and push-ins on key reveals. There are no hard cuts inside an act.
- **Pip:**
  - rig v3, walking at the retuned `pace="walk"`;
  - about 12–15 % screen time: the hook, the flips, the elastic walks, placing the lantern and the sign-off.

## Sound (`tools/make_audio.py`)

- **Voice chain:** the calculus chain (high-pass, then 3:1 peak compression, then gain, then a limiter), with the target at −14 LUFS.
- **Effects, ducked 10 dB under the voice:** a glass shimmer on mirror flips, a water ripple on x-flips, chalk on the board, a soft lantern hum under area sweeps, ticks on formula terms and a bell on each result.
- **Pad:** a quiet pad that changes chord per act, ducked 7 dB under the voice.

# Storyboard: The $1M Riemann Trap: Solved at Last?

**Studio's outline is the storyboard.** Its screens and voice-over are kept as chosen (hook version 2, chapters 1–3 and
the outro), with the off-voice fixes in `research/STUDIO-AI-REVIEW.md`. Planned times are from
`audio/timing.planned.json` (2:33 of voice, about 2:50 with the end screen, not Studio's 4:45). Every number on screen
comes from `tools/verify_math.py` and `research/rh_numbers.json`.

**World: "The Proof Room".** The cover's ink-navy board with Lean text drifting at the edges; one 1914–2026 progress
bar that returns; white for counts, yellow for what the voice names, green for proved, dashed yellow for claimed, red
only for the hypothetical off-line zero. No portraits, no logos, no imitation documents.

## Beats

| Planned | Studio's beat (screen, with the fixes) | Pip's job |
|---|---|---|
| 0:00 | "17M" over drifting Lean (Mathlib's statement), the bar from 1914 locks in at two thirds | **Pip pushes the green bar** along, then stops at the dashed part |
| 0:04 | "20 November 2026", "Levent Alpöge", "claimed proof" as plain text cards | Pip holds up the date card |
| 0:10 | A checker ticks through Lean files, every line green | Pip watches the ticks fly past |
| 0:14 | The bar again: 1914 (Hardy) to 2026, the dashed end glowing | Pip walks the bar |
| 0:17 | Our status board, three lights: checked (green), understood (amber, off), accepted by Clay (off) | **Pip flips the switches**; two will not turn on |
| 0:21 | The critical line with real zeros, question marks flickering beside it | Pip carries the "?" |
| 0:26 | Ch 1: primes light up on a number line; the true staircase π(x) climbs beside the smooth Li(x) | **Pip climbs the staircase** |
| 0:31 | At one million: 78,498 against 78,628 (two odometers side by side) | Pip reads both |
| 0:40 | Interrupt: the wobble between the curves becomes a red envelope, the real bound √x ln x / 8π; the staircase stays inside | Pip leans on the envelope wall |
| 0:49 | The staircase pulses like a sound wave; a bridge sketched towards "Euler" | Pip listens |
| 0:56 | Ch 2: 1 + 1/4 + 1/9 + … as shrinking tiles; the product over primes; both settle at π²/6 = 1.6449 | Pip stacks the tiles |
| 1:05 | Interrupt: the number line opens into the complex plane; the strip 0 < Re s < 1 | Pip steps into the strip |
| 1:07 | Our |ζ| landscape along the strip: valleys touching zero at the real heights | Pip points into the first valley |
| 1:11 | The first zero: ½ + 14.13i, a dot on the line | Pip plants a flag |
| 1:15 | Each zero becomes a wave; 3, then 30, then 100 waves rebuild the staircase (computed from real zeros) | **Pip conducts the waves** |
| 1:26 | Ch 3: "Why exactly one-half?" The line alone | Pip on the line |
| 1:28 | Split: a zero on the line, its wave growing like √x | |
| 1:33 | A hypothetical red dot at Re(s) = 0.75; its wave grows like x^0.75 and bursts the envelope (10⁹ against 10⁶ at x = 10¹²) | Pip covers his ears |
| 1:42 | The progress bar fills: 1914 Hardy (infinitely many), 1974 Levinson (⅓), 1989 Conrey (⅖) | Pip pushes the bar, notch by notch |
| 1:56 | A counter races to 10,000,000,000,000 zeros checked, then shrinks beside ∞ | Pip runs beside the counter, then stops |
| 2:01 | August 2026: Alpöge and Furman, ⅔ (the green fill of the cover) | the bar clicks to ⅔ |
| 2:07 | 20 November 2026: the dashed end lights up "all (claimed)"; the Lean files cascade | Pip stares up at the cascade |
| 2:11 | The checker: every logical step ticked (not "syntax", see the review) | |
| 2:14 | The status board again: checked on; understood and accepted still off; "publication, acceptance, then two years" | Pip flips the switches again; still off |
| 2:25 | Hard cut: twin primes (11, 13) glow, the zoom to (1,000,037, 1,000,039), then ∞ with a question mark | Pip looks out at the next pair |
| 2:33 | End screen (15 s): channel slot left, next video right | Pip hosts |

## Notes for the build

- The staircase rebuild is computed in advance (Riemann's formula with the first 100 zeros; about 3 minutes with mpmath
  for 700 points) and cached as data for the renderer.
- The |ζ| landscape and the zeros' heights come from mpmath (`zetazero`), not from a drawing.
- Holds need motion over a real area (playbook): the Lean text drifts, the bar's dashed end pulses, the waves keep
  moving.
- If the owner adopts any query fix, the board and the checker beats change with it.

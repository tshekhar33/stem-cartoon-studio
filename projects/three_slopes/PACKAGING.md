# Packaging: Three slopes at the same height

Covers and titles drafted on 4 Nov 2026. **Nothing is published.** The owner picks.

The rules are the calculus v2 rules, which the owner liked and which the hyperbolic film kept: one famous formula
set huge in Latin Modern, one red provocation, one short tease, at most one film still, a white background, our teal
mark left of YouTube's duration badge.

Script: `covers.py`. Files: `renders/three_slopes_v1/covers/` (3840×2160 PNG and JPEG, 1280×720 JPEG,
`feed_check_light.png`, `legibility_160px.png`).

## The four pairs

| Rank | Cover | Title | Where the film pays it off |
|---|---|---|---|
| **1 (lead)** | Why doesn't this change? / **d/dx eˣ = eˣ** (blue) / *but sin x does | **Why eˣ Is Its Own Derivative (and Sine Isn't)** | the hook (0:00–0:13) asks exactly this; eˣ at 1:33–2:30, sine at 0:13–1:33 |
| 2 | Where does this come from? / **d/dx ln x = 1/x**, the 1/x in red / *read eˣ backward | **Why the Natural Log's Slope Is One Over x** | 2:30–3:51 |
| 3 | Same height. Three slopes? / film still: the three planks on the tightrope / big 0, 1, 1/e | **Three Functions, One Height, Three Different Slopes** | the hook and the close (3:51–4:22) |
| 4 (backup or Short) | The Simplest Proof* / **d/dθ sin θ = cos θ** / film still: Pip riding the wheel / *turn one arrow 90° | **The Derivative of Sine, from a Turning Wheel** | 0:13–1:33 |

**Test & Compare.** Run 1, 2 and 3. Cover 1 is the film's own opening question, so the click is paid off at once.
Cover 3 is the first cover with Pip in it at a readable size: it tests whether the character pulls clicks as well as
attention (this film's improvement goal).

**Lint** (`courses/calculus_visual_intuition/tools/title_lint.py`):

| Cover | Result | Why |
|---|---|---|
| 1 | FAIL | Cover load 8 (words plus the equation). |
| 2 | FAIL | Cover load 8. |
| 3 | WARN | The title repeats "height", "slopes", "three"; cover load 5. |
| 4 | FAIL | Cover load 10. |

As before, the load failures come with the owner's chosen style; treat them as a test, not a gate.

## Description draft

```
Read sine, eˣ and ln x at the same height and their slopes are 0, 1 and 1/e. Why? Sine's slope comes from
rotation (the velocity is the radius turned a quarter turn), eˣ's from proportional growth (the slope copies the
height), and ln x's from reading that growth backward (seconds per unit instead of units per second).

0:00 Same height, three slopes
0:13 Sine: a quarter turn ahead
1:33 eˣ: the slope copies the height
2:30 ln: reading growth backward
3:51 Three answers
```

Run:
```
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/three_slopes/film.py --scale 1 \
    --stills 24.8,250.6,140.5 --still-dir renders/three_slopes_v1/cover_stills --workers 1
PYTHONPATH=src .venv/bin/python projects/three_slopes/covers.py
```

# Packaging: Hyperbolic functions

Covers and titles for the film, drafted on 3 Nov 2026. **Nothing is published.** The owner picks.

## The rules we kept from the calculus covers (v2)

The owner judged the first calculus covers "not impressive"; v2 was rebuilt around famous formulas and kept. The
same rules apply here:
- one famous formula, set huge in Computer Modern (Latin Modern), recognised in a fraction of a second;
- one red provocation that questions it;
- one short tease (a red line, or an asterisk footnote in black);
- at most one inset, a real still from our film;
- a white background and nothing else; our teal mark sits left of the spot where YouTube draws the duration badge.

Script: `covers.py`. Files: `renders/hyperbolic_functions_v1/covers/` (3840×2160 PNG and JPEG, 1280×720 JPEG,
`feed_check_light.png` with the paired titles, `legibility_160px.png`).

## The four pairs

| Rank | Cover | Title | Where the film pays it off |
|---|---|---|---|
| **1 (lead)** | Why is this called cosine? / **cosh x = (eˣ + e⁻ˣ)/2**, "cosh" circled in red / *the answer is an area | **Hyperbolic Functions: Where the Name Comes From** | the chalkboard hook (0:06–0:30); the answer at 5:20–7:04 |
| 2 | This should not work... / **cos x = cosh(ix)** / ...but it does | **Trig and Hyperbolic Trig Are Secretly One Idea** | 7:04–8:15 |
| 3 | Change one sign... / **x² + y² = 1** beside **x² − y² = 1**, the minus circled / ...and cos becomes cosh | **From the Circle to the Hyperbola: cosh and sinh** | 3:55–4:30 and 7:58–8:13 |
| 4 (backup or Short) | Not a typo. / **cosh² x − sinh² x = 1**, the minus in heavy red / *it's a hyperbola / film still (the lantern's sector) | **cosh² − sinh² = 1, Explained with One Picture** | 4:30–5:20 |

**Test & Compare.** Run 1, 2 and 3. Cover 1 promises the film's own hook and its real answer (area, not angle), so
viewers who click on it are served from the first second. Cover 2 is the strongest surprise, but its payoff starts at
7:04: watch its average view duration against cover 1's before keeping it.

**Lint** (`courses/calculus_visual_intuition/tools/title_lint.py`, calibrated on Median):

| Cover | Result | Why |
|---|---|---|
| 1 | FAIL | Cover load 9 (words plus the equation). |
| 2 | FAIL | Cover load 9. |
| 3 | FAIL | Cover load 8; the title repeats "cosh". |
| 4 | WARN | The title repeats "cosh" and "sinh"; cover load 6. |

As with the calculus covers, the load failures are expected: the reference's own covers carry the same load and the
owner asked for that style. Treat them as a test, not a gate.

## Description draft

```
Why is (eˣ + e⁻ˣ)/2 called a cosine, and where is the hyperbola? We build cosh and sinh from e^x by mirrors and
reflections, then find the hyperbola they trace, the area that plays the part of the angle, and the one line of
Euler that turns them back into cos and sin.

0:00 The worst introduction
0:30 Three curves from one
0:44 Even, odd, and the halfway trick
1:57 cosh and sinh: two halves of e^x
3:02 Taylor series bonus
3:31 Derivatives
3:55 Circle vs hyperbola
5:20 Why this pair? Area, not angle
7:04 Euler: two sides of one coin
```

Run:
```
PYTHONPATH=src .venv/bin/python -m mograph.render --film projects/hyperbolic_functions/film.py --scale 1 \
    --stills 4.6,413.5,302.2 --still-dir renders/hyperbolic_functions_v1/cover_stills --workers 1
PYTHONPATH=src .venv/bin/python projects/hyperbolic_functions/covers.py
```

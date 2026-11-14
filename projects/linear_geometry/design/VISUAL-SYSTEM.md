# Visual system: linear geometry (identity "mint-paper-and-printer")

The owner asked for this film in the style of the earlier ones, so the substrate, ink, typography
and guide are the series' own. The plane, the printer, the accents and the ambient layer belong
to this film. Values live in `src/theme.py`; positions in `src/components.py`.

## Series elements

- Substrate `#E9F0EE`, ink `#172B33`, dimmed context `#526871`, panels `#DCE7E4`.
- IBM Plex Sans for words, IBM Plex Mono for live numbers, LaTeX for mathematics.
- Delta, the studio's guide (`delta.py` at the repository root), points at whatever the narration
  names from the foot of the right lane, stays on screen across every chapter cut, waves on the
  subscribe line, and walks to the lower left to wave in the end-screen tail.

## This film's encoding

| Meaning | Colour | Shape cue besides colour |
|---|---|---|
| the first command u | teal `#17777C` | horizontal arrow from home; the line it spans |
| the second command v (2u, then tilted, then −v) | amber `#9A6B1F` | the arrow that turns; its panel icon turns with it |
| the third arrow w = u + v, "dependent", "redundant" | red `#CF4A3E` (text `#B23A30`) | struck-through panel row |
| targets, predictions, questions, addresses | purple `#745E8A` | dashed ring with a cross; the PREDICT tag |
| reachable: the span, "independent", "basis", checks | green `#527F68` | the tint on the sheet; the thick span line |
| the printer head | ink | a small filled square with a light nozzle dot |
| the printed pattern | ink | an 8-petal flower |

## Layout

- The window onto the plane is a light "printer sheet" (`#F4F8F6`) from x = −6.95 to 2.6 with
  home at (−2.2, −0.3); u = (1.1, 0), tilted v = (0.65, 1.1) in screen units. It stays on screen
  through every cut, so the window named in S10 is the same frame the viewer has watched all along.
- The right lane (x 2.95 to 6.95) holds the commands panel at the top (one row per command, its
  icon pointing the way the command points) and the equations and term cards below it.
- Stacked journeys (S04) sit 0.62 above and below the line so the base arrows stay readable.

## Ambient layer

Nine faint short arrows along the bottom band, each slowly turning and breathing (peak stroke
opacity 0.11), driven by absolute time so chapter joins do not jump.

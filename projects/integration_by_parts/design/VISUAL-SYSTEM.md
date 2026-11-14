# Visual system: integration by parts (identity "mint-ledger-rectangles")

The owner asked for this film to match the radians film, so the substrate, ink, typography and
guide are the series' own. The accents and the ambient layer belong to this film. Values live in
`src/theme.py`.

## Series elements (shared with the radians film)

- Substrate `#E9F0EE`, ink `#172B33`, dimmed context `#526871`, panels `#DCE7E4`.
- IBM Plex Sans for words, LaTeX for mathematics.
- Delta, the studio's guide (`delta.py` at the repository root), points at whatever the
  narration names, walks the curve in S06 and the loop in S11, and waves in the end-screen tail.

## This film's encoding

| Meaning | Colour | Shape cue besides colour |
|---|---|---|
| the integral of u dv, "the red area" | red `#CF4A3E` (text `#B23A30`) | solid fill with a solid edge |
| the integral of v du, "the grey area" | grey `#97A5AA` (text `#5C6B71`) | lighter fill with a dashed edge |
| u, the vertical side | teal `#246D78` | always vertical |
| v, the horizontal side | ochre `#8A682F` | always horizontal |
| corner, guesses, unknowns, the bad trade, negative strips | purple `#745E8A` | rings, question marks, crosses |
| accepted result | green `#527F68` | check marks |

Orientation is fixed for the whole film: v runs along the bottom and u up the side, so the
integral of u dv is the area under the curve and the integral of v du the area beside it. The
one deliberate exception is S08, where u = x lies along the bottom; reflecting across the
diagonal is what swaps the axes back.

Ambient layer: four faint 16:9 outlines growing out of the lower-left corner (peak opacity
0.065), driven by absolute time so chapter joins do not jump; the radians film used ripples.

## Documented exceptions

1. Red marks a valid quantity here, the narration's "red area", although the studio's colour
   rules reserve red for invalid states. The narration names the colour, so the area must be red;
   invalid states in this film (the bad trade, cancelled factors) use purple instead.
2. Series art direction overrides the "new identity per project" guidance, at the owner's
   request.

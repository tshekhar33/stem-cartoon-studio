# 4D power rule: "Why ∫xⁿ dx Divides by n+1 (It's 4D Geometry)"

Long version of the owner's Short "But Why The Integration of t^2 Is t^3/3?" (82.8k views, +485 subs in 28 days).
Plan from the owner's YouTube Studio prompt chain (idea #1, package 1, opening version 1), fact-checked here.

- Script v1: `script/pr4d_script_v1.txt` (577 words, about 3:50, no stage directions). Notes doc with the
  fact-check and beat sheet: https://claude.ai/artifact/3SycK7hWxGtx88KZY7CCCL
- Thumbnails: `plan/pr4d_thumb_owner_v1.png` (owner's AI image), `plan/pr4d_thumb_A2_v1.png` (accurate redraw,
  `src/thumbs.py`, `manim -s -r 3840,2160 --disable_caching thumbs.py ThumbA2`). Font: Anton (OFL), installed to
  ~/.local/share/fonts from github.com/google/fonts.

## Maths notes
- The cube [0,t]^(n+1) splits into n+1 congruent pyramids {x_k is the biggest coordinate}. They share the tip
  (the origin corner) and the long diagonal; each rests on one of the n+1 cells at the far corner. Slicing the
  "last coordinate biggest" pyramid at height x gives an n-cube of side x, so ∫₀ᵗ xⁿ dx = t^(n+1)/(n+1).
- Cones from the centre would give 2(n+1) pieces (8 for the tesseract), so the thumbnail circle is on the corner.
- The Studio outline's 1/x climax was cut: a 0-dimensional cube has "volume" 1, not 0, and the area under 1/x
  from 0 is infinite. The owner's 1/x film already covers the break.
- The picture covers whole-number powers only; the script says "for any whole number n".
- Ending: (x+dx)^4 − x^4 = 4x³dx + 6x²dx² + 4x dx³ + dx⁴ (4 slabs, 6 plates, 4 rods, 1 corner).

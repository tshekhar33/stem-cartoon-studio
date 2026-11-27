# Storyboard: Determinants Are Way Weirder Than You Think

**Studio's outline is the storyboard** (hook version 1, three chapters, the climax and the open-loop outro), with the
on-screen corrections in `research/STUDIO-AI-REVIEW.md`. Planned times are from `audio/timing.planned.json` (2:23 of
voice before the pause edit); the film follows the recording. Every number on screen comes from `tools/verify_math.py`.

**World: "The Flipping Sheet".** The thumbnail's picture: a dark slate board with soft bokeh; the plane is a sheet with
a straight cyan grid that can tilt in perspective and turn over in 3D. The two vectors are **blue** and **orange**
(chapter 2 names them), their parallelogram glows yellow, and the flipped side of space is tinted orange, as on the
cover. Red marks only "this flipped" (the arrow, −A); green marks what is kept.

**Two Pips** (the inverse trig film's `pip2.py`, with its face, expressions and reaction marks):
- **Pip**, the host, stands in our world, in front of the sheet: he drags the vectors (his hand on the arrow tip),
  cuts the scrap paper, shows the right-hand rule, tries to rescue his twin and turns the sheet over.
- **Flat Pip** is printed inside the unit square, so every matrix acts on him too: he is sheared, stretched to five
  times his area, mirrored upside down when the determinant turns negative, and squashed into a line at zero. The
  matrix is applied to the canvas, so this is exact, not a drawing of it. He is the film's running gag and its proof.

## Beats

| Planned | Studio's beat (screen, with the fixes) | Pip's job |
|---|---|---|
| 0:00 | The cover's picture moving: the sheet in perspective, the yellow parallelogram of [2 1; 0 2] with Flat Pip inside | Pip grabs the orange arrow's tip |
| 0:00–0:04 | "Drag this vector across the axis": the orange vector (1, 2) slides down; the area readout falls 4, 3, 2, 1, 0 | Pip drags; Flat Pip is squashed flat at 0 (a paper-thin line, a squeak) |
| 0:04–0:07 | "flips inside out": the vector passes to (1, −2); the parallelogram reappears below, tinted orange; the red arrow arcs from the dashed old shape to the new one | Flat Pip reappears upside down and mirrored, dizzy |
| 0:07–0:11 | "negative four": a stamp det = −4, the label −A | Pip gasps, "!" |
| 0:11–0:19 | "shouldn't exist…": a ruler measures 4 squares; "mirror reflection": the start shape reflected in the axis lines up with the new one | Pip looks from Flat Pip to the mirror; "?" |
| 0:20 | Ch 1 "The area machine": the brackets [a b; c d] fade away ("Forget the brackets") | Pip waves the brackets off screen |
| 0:23–0:30 | The unit square (area 1) on a straight grid; the grid shears and stretches under [3 1; 1 2]: the square becomes a parallelogram | Flat Pip stretches with it |
| 0:30–0:37 | "a single scaling factor": area 1 → 5, a ×5 dial; small squares everywhere grow by 5 | Pip counts on his fingers |
| 0:37–0:48 | The outer box 4 × 3 = 12; the scrap paper cut away: two rectangles (1 each) and four triangles (1.5, 1.5, 1, 1) fly off | **Pip cuts with giant scissors**; the scraps fly past him |
| 0:44 | 12 − 2 − 3 − 2 = 5: what is left is the parallelogram, "ad − bc" written along it | Pip holds up the leftover |
| 0:48–0:55 | "when your vectors swap sides?": the two vectors start to cross | Pip watches, worried |
| 0:55 | Ch 2 "The handedness trap": blue (2, 0.5) and orange (1, 2), a curved sweep arrow from blue to orange, counter-clockwise; readout +3.5 | Pip traces the sweep with his arm |
| 1:00–1:04 | "standard positive rotation … thumb points right at you": the sheet tilts to 3D; a thumb arrow rises out of the screen | **Pip makes the right-hand rule**: a big cartoon right hand curls with the sweep, thumb up out of the page |
| 1:04–1:10 | "Cross them over": blue is dragged across orange's line (reflected); the sweep turns clockwise and red; readout −3.5 | Pip drags blue across |
| 1:06–1:13 | "flip upside down": the hand turns over, thumb into the screen | **Pip flips over too**: a somersault that lands him upside down |
| 1:13–1:18 | "not negative square footage … left-handed world": area 3.5 in both; a sign switch +/−; Flat Pip's mirror image | Pip (upside down) shrugs; an alarm bell rings |
| 1:18–1:24 | "So flipping space inverts the sign … stop halfway": the vectors line up on one line | Pip flips back, watches the gap close |
| 1:24 | Ch 3 "The black hole of space": det [2 1; 4 2] = 0; every grid point slides onto the line y = 2x | **Flat Pip is sucked into the line** |
| 1:28–1:37 | "collapse of information … smashed onto a single line": many points land on one; (1, 0) and (0, 2) both go to (2, 4) | Pip watches two dots merge |
| 1:37–1:40 | "There is no coming back": no inverse: an arrow back from the line splits into "?" | **Pip tries to pull Flat Pip out of the line**, fails, sad |
| 1:40 | The climax: the sheet with the hook's shapes lifts into 3D | Pip lifts a corner of the sheet |
| 1:45–1:51 | "flipped it over in the third dimension": the sheet turns over about the x-axis (a half-turn, det +1 in space); seen from the front, its picture is the mirror image | **Pip turns the sheet over**; Flat Pip, on it, comes round upside down and mirrored, exactly as in the hook |
| 1:51–1:55 | "a turn through an extra dimension": the hook's red flip arrow replays, now as the half-turn | Pip points: same picture |
| 1:55–2:03 | "Determinants don't calculate formulas … which way your universe is facing": two dials: scale (4) and facing (±) | Pip stands between the dials |
| 2:04 | Outro: a 3D box sheared into a parallelepiped by u, v, w | Pip stands on top of the box |
| 2:08–2:15 | "a bizarre vector shortcut … cross-product": v × w rises perpendicular to the base | Pip holds the v × w arrow up like a pole |
| 2:15–2:21 | "how does multiplying it back give you pure volume?": u·(v×w) pulses; "?" | Pip shrugs |
| 2:21 | End screen (15 s): channel slot, next video (the cross-product film) | Pip hosts |

## Notes for the build

- The hook shape is the start's exact mirror image (diag(1, −1) [2 1; 0 2] = [2 1; 0 −2]), so the climax's half-turn
  of the sheet reproduces the hook's picture exactly.
- Flat Pip is drawn through the matrix (`canvas.concat`) so shear, stretch, flip and collapse are the true images.
- Holds need motion over a real area: the grid's dash flow, the sweep arrow's travel, the dials' needles, Pip's idle.
- Keep the film near 3:05: the natural pauses go after the payoffs, and the chapter breaks are 2 s (the inverse trig
  film's 3 s breaks added 16 s).

## As built (27 Nov 2026)

The owner recorded the script as written (narration 2:26 raw) and asked for 3:30, with the extra time spread evenly
after the hook rather than parked at the end. `tools/insert_pauses.py` (target mode) froze the first 28 s and added
51.8 s by meaning (chapter interludes, payoff silences, question beats, breaths), capped per kind: per 30 s of the film
3.1, 7.5, 11.6, 9.8, 8.3, 9.1 and 2.5 s. The narration ends at 3:18; the end screen is 12 s. Chapter cards at 0:20,
1:05, 1:52, 2:15 and 2:48.

Changes from the plan above:
- The collapse matrix is [1 0.5; 2 1] (det 0): every point lands on y = 2x, and (1, 0) and (0, 2) both land on (1, 2).
- The host pulls the hook's orange tip with a rope, hand over hand (not by hand), so the drag reads at a distance.
- Chapter 1: the host cuts the six scrap pieces with scissors, one snip each; the pieces fly off.
- Chapter 2: a cartoon fist in the host's raised hand gives the thumb; it turns over at "upside down" and he
  somersaults; the alarm bell rings at "left-handed".
- Chapter 3: the host hauls on a rope tied to Flat Pip in the line and cannot pull him out.
- Chapter 4: the host turns a crank on the sheet's x-axis (geared two turns per half-turn) instead of lifting a corner.
  The dials say "how much space scales ×4" and "which way it faces: flipped"; the screen adds "det = 0: a dimension is
  lost" for the voice's loose c10.
- Outro: during the chapter card the flat (v, w) parallelogram waits on the floor ("a flat area"); u lifts it into the
  parallelepiped. The screen says "a cross product, then a dot product" for the voice's "flat cross-product". The host
  stands beside the box, not on it.

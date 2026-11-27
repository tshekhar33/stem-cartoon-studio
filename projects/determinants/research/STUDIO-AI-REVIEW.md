# Review of YouTube Studio's package and voice-over (27 Nov 2026)

The owner ran the Studio chain for determinants, chose package 2 ("Determinants Are Way Weirder Than You Think", the
"IT FLIPS INSIDE OUT" thumbnail) and hook version 1, and asked for the film to start from Studio's script.

## What the last three films say (the owner's numbers, 27 Nov)

| Film | Length | Retention (the owner's figure) | Average % viewed | Average view duration |
|---|---|---|---|---|
| Chain rule | 3:14 | 64 % | 42 % | about 81 s |
| Riemann | 3:15 | 66 % | 52 % | about 101 s |
| Inverse trig | 4:51 | 60 % | 37 % | about 108 s |

- **People watch for about 80 to 110 seconds whatever the length**, so the percentage falls as the film grows: the
  inverse trig film held viewers longest in seconds but scored lowest in percent. A film near 3 minutes keeps the
  percentage high without losing watch time.
- **The inverse trig hook lost the most early** (60 %). Its first 30 seconds spoke eight seconds of numbers (0.5, π/6,
  0.524, 30°, −90°, 90°; hook lint B1) and asked its question only at 0:33. Riemann's hook (66 %) put a concrete stake
  first.
- **This hook is built the other way:** one number ("negative four"), the question at about 0:15, and the
  thumbnail's picture moving at 0:00. Hook lint: PASS A1, A2, B1 (no numbers in the first minute but "negative four").

**To compare films properly**, send the retention curve's three biggest drops on the inverse trig film (time and
size). The playbook maps each drop to the beat on screen at that moment.

## Studio's numbers are off again

- **Length.** Studio says about 540 words for 4:00. The voice-over is **379 words** (the hook as version 1 plus the
  outline's lines). At this voice's pace that is about 2:23 of narration, about 2:50 with the natural pauses, and
  about 3:05 with the end screen.
- **Word counts per beat** are inflated throughout (for example "58 words" for a 33-word line).

**Recommendation: record it as written and let the film run about 3:05.** That is the length of the two films with the
best percentages. If you want 4:00 instead, ask Studio for about 130 more words, mostly in chapter 3 (38 words today),
and tell Claude before recording.

## Decision: Studio's voice-over is used word for word

`script_source.py` is Studio's text, all of it, in Studio's order (hook version 1, then each beat). Only "2D" and "3D"
are spelled for the voice ("two D", "three D"). `tools/check_script.py` compares it with the pasted text: **PASS**, 379
words, token for token.

## Lines to query (the owner decides; none is changed)

**Worth fixing before recording** (`tools/verify_math.py` prints these as NOTE lines):

| Line | Issue | Smallest fix |
|---|---|---|
| a3 "Apply any transformation, and that square stretches into a parallelogram." | Only a linear transformation (a matrix) turns a square into a parallelogram. | "Apply any **linear** transformation, …" |
| c10 "They measure how many dimensions your transformation preserved, and which way your universe is facing." | Wrong: counting the dimensions kept is the rank. The determinant says how much space is scaled; 0 means at least one dimension is lost, not how many. | "They measure **how much your transformation scales space**, and which way your universe is facing." |
| c8 "The mirror reflection was an extra physical dimension all along." | Overstated: the sign belongs to the plane itself; a flip can be done as a half-turn through a third dimension. | "The mirror reflection was **a turn through** an extra dimension all along." |
| x2 "… calculates this entire 3D volume using only a flat cross-product." | The shortcut is a cross product and then a dot product, u·(v×w). | "… using **one cross product and one dot product**." |

**Loose but fine** (the screen carries the precise version):

| Line | Issue | What the screen shows |
|---|---|---|
| h3 "this shape has an area of negative four" | Deliberate: the paradox the film resolves at o7 ("isn't negative square footage"). | det = −4 |
| c4 "Millions of independent coordinates …" | Every point of the plane, infinitely many, lands on the line. | the whole grid collapsing onto the line |
| a5 "the excess corner boxes" | Two rectangles and four triangles. | all six pieces cut away |

## Studio's on-screen notes, corrected

- **0:00 "grabs the top-right basis vector"**: the top-right point of a square is a corner (i + j), not a basis
  vector. The film drags one vector, the orange one.
- **0:20 "the matrix [1 3; 2 2]"**: its determinant is −4, but it cannot come from dragging one vector of the start
  shape. The film uses [2 1; 0 2] (det 4): drag the orange vector (1, 2) straight down across the axis to (1, −2).
  The area passes 0 when it lies on the axis and ends at det [2 1; 0 −2] = −4, the start's exact mirror image.
  That is "space flips inside out" and "its own mirror reflection" at once.
- **0:55 "two corner rectangles and two triangles"**: two rectangles and **four** triangles. With [3 1; 1 2]:
  12 − 2 − 3 − 2 = 5 = ad − bc.
- **1:30 "+3.5"**: blue (2, 0.5), orange (1, 2) give +3.5. Crossed over (blue reflected across orange's line), −3.5.
- **1:55 "a real human hand model"**: Pip shows the right-hand rule instead (the channel's character, no
  photoreal hand).
- **3:45 u·(v×w)**: correct; it equals det [u v w].

## Gates on the planned timing

- `tools/check_script.py`: **PASS**, 379 words, token for token.
- `tools/verify_math.py`: **25 / 25** computed checks pass; 7 NOTE lines (above).
- `tools/check_elevenlabs.py`: **PASS**, 6 blocks.
- `hook_lint.py`: **WARN** on A3 only: no "by the end" promise. The hook's question at 0:15 is the promise, so it passes
  when checked by hand. PASS: A1, A2 ("vector" at 0:00), B1.
- `structure_lint.py`: **WARN** on S3 only: 161 words a minute as planned; the pause edit after recording brings it to
  about 135. PASS: S1, S2 (question at 0:15), S4, S7 (handoff).

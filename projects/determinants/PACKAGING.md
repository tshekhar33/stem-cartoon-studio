# Packaging: Determinants Are Way Weirder Than You Think

Drafted 27 Nov 2026 from the owner's Studio chain (package 2, hook version 1). **Nothing is published.** The owner
decides. Chapters and the description follow the recording.

## The evidence behind the pick

Our own records (`CHANNEL_GROWTH_PLAYBOOK.md` section 8) confirm Studio's two benchmarks: "What is (-1)^Pi? It's way
weirder than you think" got 4.17 % CTR and "This Integration by Parts Shortcut Feels Like Cheating" got 4.90 %. The five
"Why …" titles averaged 1.8 %.

**Title (43 characters, `title_lint.py` PASS):** "Determinants Are Way Weirder Than You Think". It opens with the search
word and makes the bizarre-result promise; it does not start with "Why".

## Covers (`covers_det.py`, `renders/determinants_v1/covers/`)

The owner chose an AI draft. It is rebuilt from code with the same layout (IT FLIPS / INSIDE on a yellow box / OUT;
a glowing parallelogram on a two-tone grid; a red flip arrow; −A), and three maths fixes:

| Draft | Problem | Fixed |
|---|---|---|
| curved, bulging grid | a matrix keeps grid lines straight, parallel and evenly spaced: the film's whole point | a straight grid seen in perspective |
| grid inside the shape ignores its sides | the shape is not on the grid | the shape sits exactly on the grid |
| nothing shows what flipped | the arrow points at nothing | the start shape dashed above the axis (det [2 1; 0 2] = 4); the arrow carries it across; the glowing shape below is its exact mirror image, det [2 1; 0 −2] = −4, labelled −A; the flipped half of the plane is orange |

| Cover | What it adds | Lint |
|---|---|---|
| A | the owner's design, fixed | PASS |
| B | the same, with Pip big at the foot of the sheet, pointing at the flipped shape, surprised ("!") | PASS |

Run A against B in Test & Compare under the one title: it tests whether a face (Pip) lifts CTR on this channel.
Both read at 160 px (`legibility_160px.png`); in B the duration badge covers nothing important.

## Hook (version 1) pays off the package

The film opens on cover A's picture moving: the orange vector is dragged down across the axis, the area falls to 0,
and the shape flips into its mirror image with det = −4 within 7 seconds.

## The film as built (27 Nov 2026)

Built on the owner's recording (Dan, Friendly Relaxed) of Studio's hook version 1 and outline, stretched to the owner's
3:30 with pauses spread evenly after the hook (`FINAL-QA-REPORT.md`). The four queried lines were recorded as written;
the screen carries the precise statements. **Nothing is published.** The owner decides.

**Title:** "Determinants Are Way Weirder Than You Think" (43 characters). **Cover:** A against B in Test & Compare.
The film's first second is cover A's picture; then Pip pulls the rope and the shape flips.

**Chapters** (each starts on a chapter card; all at least 10 s):

```
0:00 Space flips inside out
0:20 The area machine
1:05 The handedness trap
1:52 The black hole of space
2:15 Flipped through 3D
2:48 One more paradox
```

**Description opening** (search words first, under 150 characters): "The determinant explained visually: why
ad − bc is an area, why it goes negative when space flips, and why det = 0 means no inverse."

**Pinned comment (draft):** "The cross product v × w points straight out of the base, and its length is the base's
area. So why does a dot product with u give the whole volume? Guess before the next video."

**End screen (12 s, from 3:18):** the left slot for the channel or a playlist, the right slot for the next video (the
triple-product film the outro promises); until it exists, use "Best for viewer" or the chain rule film (64 % retention).

**Before upload:** run prompt 5 of `CHANNEL_GROWTH_PLAYBOOK.md` section 9 with these chapters; check the answer
against the film (no claim the film does not show).

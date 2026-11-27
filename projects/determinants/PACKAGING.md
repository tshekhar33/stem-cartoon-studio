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

## Still to do

- The owner decides the queried lines (`research/STUDIO-AI-REVIEW.md`) and the length (record as written, about 3:05;
  or ask Studio for about 130 more words).
- After the recording: chapters, the description and the pinned comment, from the measured times.

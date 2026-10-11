# Packaging: The Moon Is Falling

## Titles

All titles were linted with `courses/calculus_visual_intuition/tools/title_lint.py`.

| | Title | Chars | Lint |
|---|---|---|---|
| **Primary** | The Moon Is Falling. Why Has It Never Hit Us? | 45 | PASS |
| Search variant | Newton's Laws From Zero: Why the Moon Never Lands | 49 | PASS |
| Alternative | Why a Sheet of Paper Falls Like a Book (Newton's Laws) | 54 | PASS |
| Course-style | Motion, Force and the Moon: Newtonian Mechanics From Scratch | 60 | PASS |
| Rejected | The Moon Is Falling Right Now. Newton Explains Why It Never Lands | 65 | FAIL (> 60) |

**Reasoning.** The primary title states a true but surprising fact and opens a question. The hook closes the first half of that loop in its first 40 seconds ("the Moon is falling, 1.4 mm every second"). The final part pays it off in full. "Newton's laws" goes in the description, the chapters and the first spoken minute, where search can find it.

## Thumbnails (one object at two-thirds of the frame, one accent, 0–3 tokens)

| | Composition | Tokens |
|---|---|---|
| **A (lead)** | A big Moon top-right on the indigo night-lab stage. A gold arrow points from it down toward a curved Earth horizon, labelled **1.4 mm/s**. Pip stands small at bottom-left on the number-line floor, head tilted up. | "1.4 mm/s" |
| B | A book and a sheet falling side by side, the sheet fluttering, with a large red "?" between them. Pip's arms are out in the drop pose. | "?" |
| C | Pip in the skydive arch in front of the Moon, with a cyan velocity arrow and a lime acceleration arrow. | none |

Check A and B at 160 px wide. Use Test & Compare with A against B for the first 5,000 impressions.

## Chapters (YouTube description)

```
0:00 The book, the sheet and the falling Moon
0:57 Where is it? Distance vs displacement
2:28 How fast? Speed vs velocity
4:07 Speeding up: acceleration
5:49 Letting go: free fall
7:42 Thrown: projectiles
8:56 Round and round: circular motion
10:37 Who is moving? Frames of reference
12:22 Newton's first law
13:55 Newton's second law: F = ma
16:30 Newton's third law
18:10 Weight, normal force and friction
20:07 Falling and missing: raindrops, skydivers, the ISS, the Moon
23:48 What's next
```

The times above come from the planned timing. They will be replaced from `audio/timing.json` once the narration is aligned.

## Description, first lines (draft)

> The Moon is falling toward us, about 1.4 millimetres every second, and it has been falling for four and a half billion years. Why hasn't it landed? This is Newtonian mechanics from zero: position, velocity, acceleration, free fall, projectiles, circular motion, frames of reference, Newton's three laws, and the everyday forces. It ends with Newton's own Moon test, which you can check yourself.

## Short (cut from the hook)

A vertical 9:16 Short of about 45 s, cut from the hook. It runs:
- the book and the sheet;
- the sheet on top of the book (they land together);
- "the Moon is falling, 1.4 mm every second";
- an end on "so why hasn't it landed?"

It links to the long video. It is built natively at 1080×1920 with burned word captions, the same way as the logarithm Short.

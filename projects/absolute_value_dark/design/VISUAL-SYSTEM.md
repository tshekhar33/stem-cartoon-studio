# Visual system: the absolute-value film

The look is the radians film's, which the owner rates best, with the rules from the 1/x rework:

- one anchor formula, and at most three lane rows;
- no boxes or chips;
- nothing overlapping;
- the hook shows only what the voice says;
- soft sound effects on meaningful events only.

## The idea the pictures carry

Absolute value is a distance from zero, a ruler that ignores direction. Every chapter shows that
one idea in a new place:

- the fold (−a lands on a);
- the V (outputs below zero flip up);
- |x − 2| = 3 (three steps from 2, either way);
- the 3-4-5 triangle (seven steps, five straight);
- |3 + 4i| = 5 and the circle;
- the triangle inequality;
- the ruler.

The background ripples leave whichever zero is on screen, so every ring is a set of points at one
distance.

## The frame

- **Substrate:** mint `#E9F0EE`, ink `#172B33`, IBM Plex Sans for labels and Computer Modern for
  the maths.
- **Hook, fold and close (0:00 to 0:31, 3:05 to the end):** a full-width number line
  (`theme.LINE`), with a centred formula above it.
- **Instrument (left) and lane (right) from 0:31.** Each chapter's frame is in `theme.py`: GRAPH,
  SHIFT, GRID, PLANE, TRI. `chapter.MOVES` times the moves between frames, and the ripples follow
  the zero on the same clock.
- **Lane:** the anchor at (3.75, 2.95) and rows at y = 1.75, 0.55 and −0.65. `film.row` asserts
  that each row is at most 5.9 wide.
- **Delta** stands at 2 and walks the steps (1:16 to 1:48), then waves through the end-screen
  tail while a point glides along the line with its live |x|.

## Colour code

| Colour | Meaning |
|---|---|
| Teal `#246D78` | A distance: how far, \|x\|, the straight line, the magnitude |
| Amber `#8A682F` | A movement with a direction: arrows, steps, the legs a and b |
| Rust `#B85C3E` | The negative half, which folds over and flips up |
| Green `#527F68` | Checked answers (5 and −1) |
| Red `#A43D4A` | What cannot happen (the straight path longer than the steps) |

# Thumbnail and title teardown: the hub's two families (7 Dec 2026)

This teardown follows the owner's note: do not lean on vidIQ's scores. The evidence here is what YouTube itself
shows: views, and views against the channel's subscribers (a rough outlier ratio). The thumbnails were studied by
eye.

The hub film's title, "All of Math Explained in 8 Minutes with One Number", sits in two families of videos. Each
family has its own proven way of drawing the topic.

## Family 1: "ALL OF MATH explained"

| Video | Views | Subscribers | Views ÷ subs | Thumbnail method |
|---|---|---|---|---|
| Catenius, "ALL OF MATH explained without the boring stuff" (Oct 2026) | 821K | 3.2K | 254× | one giant white word, MATHEMATICS, across the full width; a wall of glowing yellow school formulas on black; real mathematicians' faces with meme props (googly eyes, sunglasses) and two "big brain" memes |
| Yuzu, "ALL OF MATH explained in 60 Minutes" (30 Nov 2026) | 39K in 7 days | 214 | 183× | a ladder of 7 rainbow columns, LEVEL 1 to 7; a formula in each (1 + 1 = 2 up to e^iπ + 1 = 0); a meme face in each, cracking from calm to crying to spiral eyes |
| Mentor Mike, "Every Type of Math Explained in 9 Minutes." | 820K | 12K | 68× | a grid of 15 flat, bright, round icons on white, each labelled |
| Not Your Classroom, "ALL OF MATH explained in 54 minutes" | 229K | 6K | 38× | Science Box's template: a neon magenta formula wall on a purple grid; the giant word MATHEMATICS |
| Science Box, "ALL OF MATH explained in 14 minutes" | 1.33M | 36K | 37× | as above (the template's original) |
| Mr Space Explainer, "Every Branch of Mathematics Explained" (Nov 2026) | 268K | 27K | 10× | a header line of title text, then a grid of 15 illustrated scenes, each labelled |
| Domain of Science, "The Map of Mathematics" | 16M | 1.7M | 10× | the whole map, dense, with a giant hand-lettered yellow title over it |

## Family 2: "π everywhere"

| Video | Views | Subscribers | Views ÷ subs | Thumbnail method |
|---|---|---|---|---|
| 3Blue1Brown, "Why colliding blocks compute pi" | 6.7M | 8.8M | 0.8× | a concrete scene (two blocks, motion lines); "3,141 collisions" in big serif; a red "Why?" with a hand-drawn red arrow |
| 3Blue1Brown, "Why is pi here? And why is it squared?" | 7.5M | | | the sum 1 + 1/4 + 1/9 + … = π²/6, the answer in yellow, a ring of glowing lighthouses |
| 3Blue1Brown, "Why π is in the normal distribution" | 2.2M | | | the bell curve in 3D, its formula above, π in yellow with a yellow arrow pointing at it |
| Zach Star, "The Most Unusual Ways Pi Shows Up" | 415K | 1.4M | 0.3× | one glowing green π made of digits on black, with four lines of condensed text |
| STEM in Motion, "Why π Shows Up Without Circles" | 97K | 36K | 2.7× | "π… without circles?" in white and red serif; one glowing tunnel of polygons on black |
| Perhaps Barksley, "Why π Appears Everywhere In Mathematics" | 67K | 2.9K | 23× | "HOW?" in big serif; random dots in a square, an arrow, a huge white serif π; black ground, three elements |
| The Shape of Numbers, "The Map of Mathematics Explained: Why Pi Keeps Showing Up Everywhere" (Nov 2026) | 3K | 102 | 30× | "ALL MATH, ONE MAP" in serif, white and yellow; a wheel of regions round a yellow sun (our concept, smaller) |

## What they do that works

1. **They draw the family's genre.** A viewer scanning "all of math" results recognises it at once:
   - the giant word over a formula wall;
   - the level ladder;
   - the labelled grid.

   The π family's genre is a black ground, serif maths, π as the answer, and a "Why?" with an arrow.
2. **The hero fills the frame.**
   - The giant word spans the full width and about a third of the height, in a heavy, narrow face.
   - Barksley's and Zach Star's π stands about two thirds of the frame tall.
3. **High contrast, few colours.**
   - Black, one neon (yellow or magenta) and white type.
   - Or saturated rainbow columns.
   - Or saturated flat icons on white.

   Never mid-tone on mid-tone.
4. **Faces with an emotion that escalates.**
   - Yuzu's ladder of cracking faces.
   - Catenius's mathematicians, made funny with props.

   A face is the fastest thing to read in a feed.
5. **Things everyone met at school.** a² + b² = c², the quadratic formula, πr², a sine wave and a bell curve tell
   the viewer "maths class, done better" before a word is read.
6. **One question and one arrow.** "Why?" or "HOW?" in a big serif, and an arrow from the surprising thing to π.
   This is the π family's hook.
7. **Very few words, and not the title's.** MATHEMATICS, HOW?, Why?, LEVEL 1–7. The picture names the topic; the
   title sells the angle.
8. **In the "all of" family, abundance is the promise.**
   - Dense walls and grids read as "everything is here".
   - Density fails only when nothing is the hero.

## Why the live thumbnail (C) fails next to them

- It borrows the grid but drops what makes a grid work: no labels, no header, no faces, no variety. The same number
  appears six times, so it reads as a data table.
- It is navy on navy with small yellow numbers: mid-tone on mid-tone.
- It has no hero. All six tiles are the same size.
- Neither family draws the topic this way, so in the "all of math" results it does not look like an "all of math"
  video.

## What we built with their methods

All of these are drawn from code with the film's own objects and Pip, in
`renders/all_of_math_v1/covers_outlier/` and `covers_revival/`. Side-by-side sheets against the competitors are made
for review only and are not stored in the repository.

| Ours | Method borrowed from | What is ours in it |
|---|---|---|
| **O1, MATHEMATICS wall** | Catenius, Science Box, Not Your Classroom | a neon formula wall in which every π glows yellow; the giant narrow word; "= π" under it; Pip's amazed face as the human element |
| **O3, Levels** | Yuzu, Mentor Mike | six coloured columns, LEVEL 1 to 6; π in a stranger place each time (a circle, 355/113, π²/6, e^iπ, dice 6/π², the city where π = 4); Pip from happy to dizzy, with sweat and stars |
| **O2, Why π?** | 3Blue1Brown (blocks), Barksley | dice, the five-hour clock, 355/113 and the grid city, each with an arrow into one huge white serif π; a red "Why?" with its arrow |
| **T1, glass π** | our own breakout (247K) and Zach Star | one luminous glass π on black, with thin beams out to six small branch objects |
| T2, dice + π | our breakout's look | two lit dice and a burning π (kept for a later round) |

## The test (YouTube Test & Compare, three slots)

**Test O1, O3 and T1.**
- The title belongs to the "ALL OF MATH" family, and O1 and O3 use that family's two strongest methods. The
  family's outliers are 254× and 183× their channels' size, and both are under three months old.
- T1 keeps our own breakout look for our existing audience.
- O2 matches a "Why does π…" title better. Keep it, and T2, for the title test.

## Titles

- **The "ALL OF MATH" family writes the topic in capitals, then "explained", then a time box.** "ALL OF MATH
  explained in 14 minutes", "…without the boring stuff", "…in 60 Minutes", "…in 54 minutes". Four of its six
  outliers do this, including the two fastest-growing. Ours already has the skeleton but not the capitals.
  - **Title test (after the thumbnail test): "ALL OF MATH explained in 8 minutes (with one number)".**
- **The π family leads with "Why" and one specific surprise.** "Why π Shows Up Without Circles", "Why colliding
  blocks compute pi", "Why is pi here?".
  - **The alternative angle, to pair with O2: "Why Does π Show Up in ALL of Math?"**

# Retention plan: film 2, "This Fraction Fakes π to 6 Decimal Places" (the 30-second test)

Done on the drafted script on 6 Dec 2026, before recording. Run the linters again on `audio/timing.json` after the
recording is aligned.

**1. Linters (planned timing)**
- `hook_lint.py audio/timing.json`: PASS.
  - A1: the first line states the tension.
  - A2: "converge" at 0:06.
  - A3: the promise at 0:20.
  - B1: 5 s below the floor in the first minute.
- The first draft failed B1 because the hook read out three fractions (31 s of spoken arithmetic in the first
  minute). The fix: the voice names the idea, and the screen carries the fractions.
- `structure_lint.py audio/timing.json`: WARN on S3 only (146 words a minute planned). The pause edit fills the film
  to 3:30 (`FILM_TARGET`), which should bring the pace to about 130. S1, S2, S4 and S7 pass.
- The planner now models Dan at 0.205 s a syllable, measured on film 1 (it was 0.185).

**2. The first 30 seconds, read aloud**
- **Hard object:** the best fractions for π, and why none is exact.
- **What breaks:** "a good enough fraction is π". 355/113 is right to six decimals, and still no fraction can ever
  equal π.
- **What the film proves:**
  - why 355/113 is so good (the 292);
  - why a fraction's game always ends;
  - why the square's game never does;
  - that Lambert proved π's never ends.
- **First new sentence for a Class-12 student:** "builds fractions that converge on pi" (0:06).

**3. A good student's wrong answers**
- "Why is 355/113 so good?" → "Because 113 is big." 106 is nearly as big and gets only 5 digits. The reason is the 292.
- "Can a better fraction be small?" → "Probably." Not below a bottom number of 16,604.
- "Is the diagonal of a square a fraction of its side?" → "If you measure finely enough." Never: the game repeats.

**4. First and last lines**
- The first line says no fraction can ever equal π.
- l1 and l2 prove it: Lambert, and the game that never ends.
- The last line hands off to film 3 ("π is half a turn") and asks the comment question: how many digits of π do you
  know?

**5. Thumbnail promise**
- The cold open must show 355/113 beside π with the matching digits lit, the series thumbnail idea.

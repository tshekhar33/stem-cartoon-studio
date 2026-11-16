# The Grid Machine, Episode 1 (remake): "These four numbers flattened a sheet"

Draft for owner review. The owner records or generates the voice. Episode 1 v1 (`../ep1_never_meet`) stays as it is.

## Why remake
Comparing the channel's winners (Thales 120K, i^i 237K, water 149K, a²−b² 86K, "Trig Click" 1M on Facebook) with its
losers showed v1 had the losers' traits:
- a quiz-style, curriculum-framed hook ("Which one never meets black?", "Class 10", "Class twelve");
- 156 words, with arithmetic read aloud;
- about 10 on-screen elements;
- a "1/7" series tag and a "NEXT:" chip.

The remake follows the winners instead:
- the most satisfying motion is on screen at frame 0;
- one punchline;
- meaning shown as motion (arrows landing on one line);
- arithmetic shown as tiles that cancel, not read out;
- 111 words;
- a loop ending.

## Script (111 words, 632 characters)
| id | Line | Time (target) | Picture |
|---|---|---|---|
| h1 | These four numbers just flattened an entire sheet into one line. | 0.0–3.2 | Frame 0: the sheet already mid-collapse, gold square thinning to a sliver; the machine window shows 2 3 / 4 6. Badge: **AREA 1 → 0** |
| s1 | Rewind. This machine moves every point. Watch the yellow square. | 3.6–7.6 | The collapse runs backwards to a clean grid; the gold unit square and two arrows (coral, blue) light up; the window changes to 2 1 / 1 3 |
| — | *(1.5 s, no voice)* | | Pip grabs the lever; a click |
| t1 | Pull. Every square stretches the same way, and the yellow one now covers exactly five. | 9–15 | Smooth warp: every tile becomes the same slanted tile; the gold tile's area counter ticks 1 → 5 |
| — | *(1.4 s)* | | Five unit tiles slide into the gold shape and fit exactly |
| t2 | Five. Where is that hiding in these four numbers? | 16.5–19.5 | The four numbers pulse; "×5 ?" |
| — | *(1.0 s)* | | |
| r1 | Multiply this diagonal: six. The other diagonal: one. Six minus one: five. | 20.5–26.5 | A diagonal arrow through 2 and 3 throws out 6 coral tiles; the other through 1 and 1 throws 1 blue tile; the blue tile cancels one coral tile with a pop; 5 remain and slide into the gold shape |
| — | *(1.4 s)* | | |
| e1 | But try two, three, four, six. Grow, or shrink? Lock in your guess. | 28–33.5 | The window changes to 2 3 / 4 6; chips GROW · SHRINK |
| — | *(3.0 s)* | | 3-2-1 over the humming machine (moving, not still) |
| e2 | This diagonal: twelve. The other: twelve. Twelve minus twelve. Zero. | 36.5–41.5 | 12 coral tiles and 12 blue tiles; they cancel in pairs, pop-pop-pop, nothing left; counter 0 *before* the lever |
| e3 | Pull. Both arrows land on the same line, so the square has nowhere to go. The whole sheet folds flat. | 42–49 | Lever: both arrows swing onto one line; the gold square squeezes to a sliver; the whole sheet collapses onto the line |
| — | *(2.4 s)* | | The collapse finishing: the reel's most satisfying motion |
| lp | That zero has a name: the determinant. And it's exactly why | 51.5–55 | Badge **det = 0**; cut back to the frame-0 picture. The sentence runs on into the first line ("…why these four numbers just flattened an entire sheet into one line"). Hard stop |

The timings assume about 45–50 s of voice. Silent beats take the cut to **61–63 s** (the Facebook challenge needs at least 60 s).
If the voice runs shorter or longer, I adjust the silent beats in the edit.

**Loops:**
- The main question ("how can four numbers flatten a sheet?") opens at 0 s and closes at about 49 s.
- Mini-loop: "where is five hiding?" opens at about 17 s and closes at about 26 s.
- Prediction (grow or shrink?) at about 30 s. The answer is neither: it vanishes.
- Re-hooks at about 17 s ("Where is that hiding?"), 28 s ("But try…") and 42 s ("Pull.").

## Delivery notes (for recording)
- **Tone:** curious and a little amazed, as if showing a friend a trick. Not a teacher.
- **h1:** confident and quick, with a slight lift on "flattened". No pause before it.
- **"Rewind."** Short and crisp, then a beat.
- **"Pull."** (twice): short, almost a whisper of anticipation.
- **"Five." and "Zero."** Land them. Leave a small pause before each.
- **"Grow, or shrink?"** Genuinely asking. **"Lock in your guess."** Playful.
- **lp:** let "And it's exactly why" trail upward, unfinished. It loops into the first line.
- **Numbers:** read 2 3 / 4 6 as "two, three, four, six".

## Audio wanted
- **Preferred:** one file per line, named `h1`, `s1`, `t1`, `t2`, `r1`, `e1`, `e2`, `e3`, `lp` (WAV or MP3).
- **Also fine:** one file with the lines in order and at least 0.8 s of silence between them.
- No music or effects.
- **For voice continuity:** ElevenLabs voice `FSZ4QLofSALZxepAyq63`. Settings used before: speed 1.03, stability 0.4, style 0.3. That take paused long inside lines; speed 1.06–1.08 may suit this script better.

## Facts
- [[2, 1], [1, 3]] has determinant 2·3 − 1·1 = 5: every square's area is multiplied by 5.
- [[2, 3], [4, 6]] has determinant 2·6 − 3·4 = 0. Its columns (2, 4) and (3, 6) both lie on y = 2x (the arrows), so the whole plane maps onto that line.
- "The machine" reads its numbers row by row: 2 3 / 4 6.

## Post caption (draft)
These four numbers flatten an entire sheet into a single line. 📐
Multiply the diagonals and subtract: 2·6 − 3·4 = 0. That zero is the determinant, and it's also why 2x + 3y = 3
and 4x + 6y = −3 can never meet (Class 10 meets Class 12).
Before the lever came down, did you guess grow or shrink?

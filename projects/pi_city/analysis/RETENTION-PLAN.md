# Retention plan: film 1, "Walk a Circle in This City and π Comes Out as 4" (the 30-second test)

Done on the drafted script on 5 Dec 2026, before recording. Run the linters again on `audio/timing.json` after the
recording is aligned.

**1. Linters (planned timing)**
- `hook_lint.py audio/timing.json`: PASS.
  - A1: the first sentence names the broken thing.
  - A2: "So why four?" at 0:11.
  - A3: the promise at 0:16.
  - B1: 2 s below the floor in the first minute.
- `structure_lint.py audio/timing.json`: WARN, on S3 only: 155 words a minute planned, against a target of 130–140.
  - Dan reads at about 0.185 s a syllable.
  - The pause edit fills the film to 3:30 (`FILM_TARGET`), which brings the pace to about 143. The hub's edit did the
    same: 148 planned became 142.
  - S1, S2, S4 (25 pauses of 0.8 s or more) and S7 (the handoff at 2:52 planned) pass.

**2. The first 30 seconds, read aloud**
- **Hard object:** a circle walked around a fountain, and π measured off it.
- **What breaks:** "π is 3.14159, always". Here it comes out as exactly 4, with the same definition, no trick and no
  mistake.
- **What the film proves:**
  - why π is 4 here (the rule for distance);
  - every value π can take under such a rule (Gołąb, 1932: from 3 to 4);
  - why ours is the only round one.
- **First new sentence for a Class-12 student:** "It comes out as exactly four" (0:05).

**3. The first 90 seconds, by tier**

| Planned time | Lines | Tier |
|---|---|---|
| 0:00–0:28 | the walk, π = 4, "why four?", the promise, the map seed | 2 (the claim and the crack) |
| 0:30–0:40 | a circle is a rule; distance is a rule too | 1, 10 s, ending in a crack ("you chose yours without noticing") |
| 0:40–0:57 | the streets, routes of four blocks, the corners | 0 (the instruments, about 15 s) |
| 0:57–1:10 | the diamond; 32 around, 8 across: π = 4 | 2 |

**4. A good student's wrong answers** (first two minutes)
- "Around ÷ across for the diamond?" → "π, because it's a circle." It is 4.
- "Is this the staircase trick?" → "Yes, the famous fake proof." No: the rule changed, so nothing is wrong.
- "A king's moves: a different π?" → "Surely." It is 4 again.
- "Slide from blocks to a king: where is π smallest?" → "At one end." It dips to 3.14159 at straight lines, in the
  middle.

**5. First and last lines**
- The first line says π "comes out wrong".
- The thesis answers it: ordinary distance is the only rule that doesn't care which way you face, and that's the π
  that keeps turning up.
- The last spoken line hands off to film 2 ("the fraction that fakes it to six decimal places") and asks the comment
  question ("what would π be in your city?").

**6. Thumbnail promise kept**
- The cold open shows the city, the diamond and Pip walking (thumbnail A).
- The counter at 4.00000 also appears in the cold open (C).
- The three circles side by side appear at Gołąb's range (B).
- See `PACKAGING.md`.

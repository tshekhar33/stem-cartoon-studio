# Review of YouTube Studio's AI answers (16 Nov 2026)

Idea 5, "What Happens When Area Goes Negative?", answers a viewer's question on the channel's biggest video ("What if
the tank begins draining?"). The owner chose package 1's title, the covers of packages 1 and 4, hook option 2 ("Exam
Trap") and its outline.

## Kept

- Title: **The Calculus Secret That Drains Your Area** (41 characters).
- Covers: "AREA CAN DECREASE" and "CURVE DIPS BELOW" (rebuilt, below).
- The exam-trap opening; the two exam questions (integral against area); paint for area; cutting at the crossing and
  flipping with absolute value; the car's velocity with an odometer and displacement; the tank as the climax; the
  handoff to the 1/x film.

## Changed, and why

| Studio's version | Script | Why |
|---|---|---|
| Hook numbers +3 and −5 (net −2, area 8); cover B says +5 and −8 | +5 and −8 everywhere (net −3, area 13), from one exact curve (`curve.py`) | The opening must confirm the cover, and every number must be true for the curve on screen. |
| Studio ranked package 1 against package 3 for Test & Compare | Cover A (package 1) against cover B (package 4), as the owner chose, under package 1's title | Package 4's cover is the clearest at phone size; its title is the weakest, so only its cover is used. |
| 5:00 | 3:24 planned | Viewers watch about 1:10–2:10 whatever the length; the trig recording ran fast, so 469 words fill 3:09 of voice. |
| The tank only in the outline's climax, without the viewer | "In my water tank video, one of you asked: what if the tank starts draining?" | Answering a named viewer question is the strongest reason this video exists, and gives the one first-person line. |
| A recap card at 4:10 ("The next time you see an integral…") | Cut; a one-line punchline instead | A wrap-up cue (`structure_lint.py` S6). |
| — | Added: the level peaks exactly where the curve crosses zero; a dip of exactly 5 gives a total of 0 although 10 litres moved | Two extra payoffs that make the climax more than a restatement of the hit video's "area is only the picture". |

## Errors found

**Covers (AI images).**
- Cover 1 stacks loose cubes of different sizes, some poking above the curve. Integral strips are upright, share one
  width and reach the curve. `covers.py` draws real strips.
- Cover 2's +5 and −8 were not tied to any curve. `covers.py` draws the film's curve, whose areas really are 5 and 8.

**Hook and outline.**
- "Calculus says area can be negative": area is never negative; the integral counts area below the axis as negative.
  The script keeps the two words apart.
- "You'll fail your calculus exam every single time": an overclaim. Cut.
- Chapter 3 mixes units: "+30 meters", "−50 meters", then "mile marker 30" and "80 miles". The script uses metres
  throughout, on the same curve (5 m forward, 8 m back).
- "Calculus wasn't invented to measure carpet": historically wrong (area problems drove integration from Archimedes
  on). Cut.
- "Here is the truth textbooks hide": a teacher-blame line the channel's narration gate bans. Cut.
- The handoff said the area under 1/x "never goes negative, stretches all the way to infinity, and still cannot be
  calculated". The 1/x film (transcript in `courses/calculus_visual_intuition/data/transcripts/`) is about the power
  rule failing at n = −1 for an area that clearly exists. The script says exactly that.
- The outline's formulas are garbled ("$(dx)(+3) = +3,dx$"); the screen shows them correctly.

## Overlap (for the owner)

"Why Integrals Are More Than Just Area?" and the tank video already say "area is only the picture". This film keeps
to what they did not cover: the sign. Its new payoffs are the exam trap, the car that reverses, the level peaking at
the crossing, and a total of zero with water still moving.

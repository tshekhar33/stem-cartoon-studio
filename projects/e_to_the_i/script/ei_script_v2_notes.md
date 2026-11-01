# e^i script v2: notes (2026-11-01)

Script: `ei_script_v2.txt`. It is plain text for ElevenLabs: numbers are spelled out, there are no bracketed cues, and each paragraph break is a pause. It is 3,767 characters and 745 words, about 4:30 at Liam's pace (167 wpm in the absolute-value film), plus breaths, so about 4:40.

## What changed from v1, and why (owner's vidIQ review, 16:09 UTC)

| vidIQ point | Change |
|---|---|
| "Add a step at right angles to it, half as long" will lose viewers if the picture is not perfect | Paragraph 4 now states one rule, "multiplying by i turns an arrow a quarter turn", using the first step, where it is obvious (1 turned up is i). Paragraph 5 reuses that rule: "keeps your arrow, and adds half of it, turned a quarter turn". The geometry stays the same, but the words are simpler. |
| The jump from the limit to the series is abrupt | Paragraph 11 is now a test with stakes: "If the answer is right, a completely different definition has to land on the very same point." |
| 600 words is short; expand to 8–12 min | Rejected. The owner's films run 3–6 min, DE5 itself is 4:07, and one ElevenLabs take is capped at 5,000 characters. Instead, two new facts were added (about 1 min), because the audience stays for facts they don't know: the calculator in degree mode (paragraph 8, a callback to the radians film), and i^i coming from the same circle (paragraph 13, which closes the loop for the viewer who asked under the i^i video). |
| Hook 5/5 | Kept. Paragraph 2 now ends "Why that angle, of all angles?" so the hook matches the new title, "Why e to the Power i Lands at 57.3°". |

## Picture per paragraph (radians grammar: one anchor formula, at most 3 rows, nothing overlapping)

| # | Starts about | Voice | Screen (only what the voice says) | Rung word |
|---|---|---|---|---|
| 1 | 0:00 | What is e to the power i? | "e^i = ?" at frame 0 (the thumbnail's formula); at "a computer says" the digits 0.5403 + 0.8415i type in under it | |
| 2 | 0:10 | viewer asked; by hand; hint 57.3° | the unit circle draws; a faint ray at 57.3° with its label (the thumbnail's picture) | |
| 3 | 0:22 | e^i can't mean e·e·…; e = (1 + 1/n)^n | anchor formula becomes e^i = (1 + i/n)^n | |
| 4 | 0:38 | n = 1, the quarter-turn rule | the arrow to 1; at "multiplying by i" a copy swings 90° about 0 and lands pointing up (right-angle mark); then the step 1 → 1 + i; readout 45°, 1.414 | Quarter turn |
| 5 | 1:00 | n = 2 | the arrow; half of it (a tick at the midpoint), swung a quarter turn, placed at its tip with a right-angle mark; sum lands; repeated once; lands at 0.75 + i; 53.13°, 1.25 | Turn and stretch |
| 6 | 1:28 | n = 4, 10; guess | paths of 4 and 10 steps; live angle readout 56.14°, 57.11°; then a held breath for the guess | Hug the circle |
| 7 | 1:45 | n = 1000, the limit | **The big image**: n slides 1 → 1000 as the paths collapse onto the arc, with live angle and length; the arc equal to the radius lights up; the ray from paragraph 2 matches; the digits from paragraph 1 return | One radian |
| 8 | 2:30 | calculator, degree mode | a plain calculator readout: "RAD cos 1 = 0.5403" then "DEG cos 1 = 0.9998"; the 1° ray beside the 1 rad ray | |
| 9 | 2:45 | why one radian | one step zoomed: the thin right triangle, turn ≈ 1/n | |
| 10 | 3:05 | the stretch | stretch per step √(1 + 1/n²); 1000 of them give 1.0005 | |
| 11 | 3:25 | the test: a second definition | arrows 1, i, −1/2, −i/6, 1/24 turning 90° and shrinking, spiralling onto the same point | Same point |
| 12 | 3:55 | e^it; half turn | the point slides t = 1, 2, 3, then π, onto −1; e^iπ = −1 as half a turn | Half a turn |
| 13 | 4:15 | quarter turn, i^i | the point at π/2 is i; e^{iπ/2} = i; raise to i: e^{−π/2} = 0.208 lands on the real axis; footnote "principal value"; no sign-off | |

## Breaths (set in the edit at true silences)

- 2 to 3 s at each chapter change: after paragraphs 2, 6 (the guess), 7 and 10.
- 0.5 to 1 s after each question.
- The music swells only in the guess breath (after paragraph 6) and into the end screen.

## Checks (all computed)

- (1 + i/2)² = 0.75 + i. (1 + i/1000)^1000 = 0.54057 + 0.84189i, length 1.0005, angle 57.2958°.
- cos 1° = 0.99985, so "zero point nine nine nine eight". cos 1 rad = 0.540302.
- After 5 series terms: 0.5417 + 0.8333i, 0.0083 from e^i, so "within a hundredth".
- i^i (principal value) = e^(−π/2) = 0.20788, so "zero point two zero eight". The screen shows "principal value" in small type, because i^i has other values (e^(−π/2 − 2πk)).
- **Hook matches the thumbnail and title.** e^i, the circle, 57.3°.
- **Ending.** It ends on the i^i fact, with no sign-off and no recap.

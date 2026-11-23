# Packaging: inverse trigonometric functions (24 Nov 2026)

The owner's call: Studio's AI writes hooks and outlines that work (the trig shortcut film, from Studio's hook and
outline, reported about 67 % retention and about 44 % average viewed), but its titles and thumbnails do not. So
packaging is done here, from data, before the hook is written, and the hook is then written to pay off the package.
**Nothing is published.** The owner chooses.

## 1. The other research report (Antigravity, 24 Nov), checked

**Keep.**
- Skip one-shot chapter lectures, "how to evaluate" tutorials and exam-trick videos. Our dossier says the same.
- "One diagram" is the right core: the film's spine is already one picture, the half of the unit circle where each
  inverse answers.
- The Shorts cluster fits: the arcsin(sin x) trap, sin⁻¹ ≠ 1/sin, sin⁻¹x + cos⁻¹x = π/2.
- The application ideas (atan2, robot arms) work as Shorts. Snell's law θ₂ = sin⁻¹((n₁/n₂) sin θ₁) is correct.

**Correct or drop.**
- **"Near-zero animated explainers": not quite.** At least six animated "inverse trig explained visually" videos went
  up in Oct–Nov 2026 (Visual Math Lab's is 16 minutes long). All have under 400 views. Animation alone does not get
  clicked; the package and the story do.
- **Title 1 copies another channel.** "Inverse Trig Visualized: One Diagram to Rule Them All" is Mathematical Visual
  Proofs' title with one word changed. Do not use it.
- **The suggested 8–15 minutes is too long.** Our viewers watch about 1:10–2:10 whatever the length; the 4:12 trig
  film held about 44 %. Aim for about 5 minutes.
- **The pitch-black, no-text thumbnail** is worth testing (cover C below), but not as the main cover. Our best CTRs
  came from a visible contradiction or a bizarre result.
- **The 82/85 scores** come from a rubric with no data behind it; they are opinions.

## 2. What gets this channel clicked (the evidence)

| Signal | Source |
|---|---|
| "This Visualization Makes Calculus Click": 6.0 % CTR over 2.8M impressions; 47.8 % viewed | `CHANNEL_GROWTH_PLAYBOOK.md` |
| A shortcut or a bizarre result: "This Integration by Parts Shortcut Feels Like Cheating" 4.90 %; "What is (-1)^Pi? It's way weirder than you think" 4.17 % | §8 |
| Titles starting with "Why …" averaged 1.8 %; broad statements did worst | §8 |
| 77.6 % watch on phones: one object, a few huge words, readable at 160 px | §8 |
| In search, every top result for "inverse trigonometric functions" has a plain label title ("Evaluating Inverse Trigonometric Functions", "Inverse Trigonometric Functions", "Inverse trig functions: arcsin"). A title with a promise stands out (`search_results_mock.png`) | vidIQ, 23 Nov |
| The searchable phrase: "inverse trigonometric functions" (about 48,000 a month), "inverse trig" (8,700), "inverse sine" / "sin inverse" (3,750) | `research/RESEARCH-DOSSIER.md` |

**Our method.** Search pulls in viewers who type the topic, and browse and suggested pull in viewers who did not. So
a title opens with the search words, then makes the promise. The thumbnail shows the object and the contradiction,
and does not repeat the title. One title; three thumbnails in Test & Compare: the contradiction, the same object
with a bigger claim, and no headline.

## 3. Titles (all `title_lint.py`; the first is recommended)

| Title | Characters, lint | Why, or why not |
|---|---|---|
| **Inverse Trig: Your Calculator Hides Infinitely Many Angles** | 58, PASS | Search words first; then a bizarre, checkable claim (sin x = ½ has infinitely many solutions, the calculator shows one); "your calculator" is an object every student owns. The film's first 15 s pays it off. |
| This One Picture Makes Inverse Trig Click | 41, PASS | The channel's 6.0 % pattern; a clarity promise. **Backup**: swap to it if CTR stays under 3.5 % after 5,000 impressions. |
| Your Calculator Hides Infinitely Many Angles | 44, PASS | The strongest browse title, but it drops the search words; use it for a Short. |
| Inverse Sine of ½: Is It 30° or 150°? | 37, WARN (short) | An equation dispute (Median's best form); good for a Short or a community post. |
| Inverse Trig Functions: The Picture Textbooks Skip | 50, PASS | Search-first, but "textbooks skip" is a weaker promise. |
| arcsin Is Secretly an Arc Length | 32, WARN (short) | A secret-identity title; better as a Short about the name. |
| ~~Inverse Trig Visualized: One Diagram to Rule Them All~~ | 53, PASS | Rejected: copies Mathematical Visual Proofs' title. |
| ~~Every Inverse Trig Function Explained in One Circle~~ | 51, PASS | Rejected: "explained" is the label every competitor uses. |

## 4. Thumbnails (`covers.py` → `renders/inverse_trig_v1/covers/`)

All three: navy, one yellow accent, hero object on the right, text bottom left, the N&N mark top right; every value
checked (sin 30° = sin 150° = ½; 390°, 510°, 750°, 870° too: `research/compute_inverse_trig.py`).

| Cover | What it shows | Text (lint) | Its job in the test |
|---|---|---|---|
| **A** (lead) | A calculator: sin⁻¹(0.5) = 30. The unit circle: the line at height ½ hits 30° (white) and 150° (yellow, glowing) | WHY NOT 150°? (PASS) | the contradiction a student has felt |
| **B** | The same object; the angles 30°, 390°, 750° and 150°, 510°, 870° stacked at the two points | SAME SINE: ∞ ANSWERS (PASS) | the bigger claim, the title's word "infinitely" made visible |
| **C** | The right half of the circle lit yellow (−90° to 90°, where sin⁻¹ answers), 30° on it, 150° in the dark half | no headline; "sin⁻¹" on the arc | the answer, teased; the "one diagram" idea |

Checks: `legibility_160px.png` (all three read at feed size on dark), `feed_check_dark.png` and
`feed_check_light.png` (with the title wrapped as the app shows it), `search_results_mock.png` (cover A and the title
among the top four results' titles; their thumbnails are grey boxes).

**Test & Compare:** run A, B and C under the one title from upload. YouTube picks by watch-time share. After it
settles (or 14 days), keep the winner. If CTR is still under 3.5 % at 5,000 impressions, swap the title to the backup
and note it in the ledger (`CHANNEL_GROWTH_PLAYBOOK.md` §10).

## 5. The hook must pay off the package (Studio prompt 3, with the package filled in)

```
Package chosen. Title: "Inverse Trig: Your Calculator Hides Infinitely Many Angles". Thumbnail: a calculator showing sin⁻¹(0.5) = 30 beside the unit circle, where the dashed line at height ½ also hits 150° (glowing yellow), with the words "WHY NOT 150°?". Write three versions of the first 30 seconds: the voice-over, plus what is on screen every 5 seconds. Rules: open on the thumbnail's exact picture (the calculator answer, then the 150° point lighting up) within the first 3 seconds; say "inverse sine" or "inverse trig" by 10 seconds; by 15 seconds show that 390°, 510° and every 360° more also have sine ½, so the title's "infinitely many angles" is paid off; by 20 seconds promise that one picture decides which angle the calculator picks, and that the same function secretly computes π; no greeting and no "this video is about"; do not teach SOHCAHTOA or special angles, state them only; end on one question the video answers only at the end. At most 70 words.
```

Prompt 4 stays as in `research/RESEARCH-DOSSIER.md` section 8.

## 6. Description opening (search; under 150 characters)

```
Inverse trigonometric functions in one picture: why sin⁻¹(½) is 30°, not 150°, and how half a circle decides every
answer.
```
Then the chapters (from the recording), and "Class 12 · NCERT Chapter 2 · JEE · AP Precalculus" once, in a sentence
that is true of the film.

## 7. What the owner sends back after upload (the packaging ledger)

Day 3 and day 7: impressions, CTR, average view duration, percentage viewed, the Test & Compare winner and its
watch-time share. These go in the ledger, so the next package is chosen from our own results, not from a guess.

## 8. Decision, 24 Nov: the π/4 film first

**What changed.** vidIQ read the owner's channel (it can see what our research could not):
- The owner's June Short "The Best Way to Understand Reverse Trig" already covers principal values. It got 6,184 views,
  against an average of 18,978 for the channel's Shorts over 90 days. So the "calculator's choice" angle has weak
  evidence on this channel, and a long film on it would repeat that Short.
- Long-form, last 90 days: 1,797 views on average. The top long videos are "Why Integrals Are More Than Just Area…"
  (8,698), "Why Derivatives Are Actually Stretch Factors" (6,973) and "You Can Rebuild All of Trig From This One Circle"
  (3,711, the trig film). Viewers stay for one geometric picture that proves a rule.

**The film:** tan⁻¹(½) + tan⁻¹(⅓) = π/4.
- Two never-ending angles (26.565…° and 18.434…°) add to exactly 45°. One picture proves it: stand one right
  triangle on the other, and the tip lands on the diagonal of a square.
- The same identity then shows three more things:
  - why the tan⁻¹ addition rule works, and multiplying (2 + i)(3 + i) = 5 + 5i;
  - the trap: tan⁻¹2 + tan⁻¹3 is 135°, but the rule says −45°;
  - how arctangent formulas like it computed π (Machin, 1706, 100 digits).
- About 4:30. Every number is checked in `research/compute_inverse_trig.py` (54 checks).
- **The "calculator's choice" film is parked**, not dropped. It becomes the handoff at the end of this film ("your
  calculator said −45°, not 135° — which angle does it pick, and why?") and can be the next video. Its covers stay in
  `renders/inverse_trig_v1/covers/`.

**The owner's two thumbnail drafts, fixed** (`covers_pi4.py` → `renders/inverse_trig_v1/covers_pi4/`). The layouts and
colours are kept; the maths was wrong in both.

| Draft | What was wrong | Fix |
|---|---|---|
| Draft 2 (equation): A, the lead | θ₁ and θ₂ sat at the vertex facing the sides 2 and 3, so they were tan⁻¹2 = 63.4° and tan⁻¹3 = 71.6°: as drawn, θ₁ + θ₂ = 135°, not π/4. The sides were not to scale (the base "1" was longer than "3"). The merged shape had no 45° angle anywhere (its tip angle is 7.1°). | Triangles 3 : 1 and 2 : 1 with the angles where tan = ⅓ and ½. The merged shape is the real construction: orange O(0,0)–(6,0)–A(6,2), cyan on its hypotenuse to C(5,5), on the dashed diagonal of a square, marked 45°. The text is kept: π/4, tan⁻¹(½) + tan⁻¹(⅓), ?. |
| Draft 1 (π/4 on top): B | "2 = 1" is false and reads as a fake proof. The triangles were not 2 : 1 or 3 : 1, and side by side they showed no angle sum. | "26.565…° + 18.434…°", red accent on the "+". The dots matter: 26.565 + 18.434 is 44.999, which is the itch the thumbnail creates. Same triangles and the same construction below. |

Both pass `title_lint.py` with the title, and both read at 160 px (`legibility_160px.png`). See also
`feed_check_dark.png` and `search_results_mock.png` (beside blackpenredpen's "How to evaluate arctan(1/2)+arctan(1/3)=?"
and the other titles for this identity).

**Title:** "Inverse Trig: Two Messy Angles That Add Up to Exactly 45°" (57 characters, PASS). It opens with the search
words and makes a bizarre but true promise; it does not repeat either thumbnail.

**Backup title** (swap at under 3.5 % CTR after 5,000 impressions): "tan⁻¹(1/2) + tan⁻¹(1/3) = π/4, Seen in One
Picture" (50, PASS).

**vidIQ's packaging, checked.**
- Its title 4 (its pick) is 64 characters, and its title 1 is 72; both FAIL the 60-character limit. Its title 1 also
  opens with "Why".
- Its title 3 ("…Your Teacher Never Proved Visually") breaks the no-teacher-blame rule.
- "Tan⁻¹ addition identities are CBSE board repeaters" is unverified: the rationalised NCERT chapter may have dropped
  the properties section. Say "Class 12 inverse trigonometric functions" in the description; do not promise a board
  question.
- Drop the tag "inverse trigonometry one shot": the film is not a one-shot.
- Keep its pinned-comment idea (a vote on the next proof).

**Test & Compare:** A against B under the one title, from upload.

## 9. Studio prompts for the π/4 film (final; run 3, pick a version, then 4)

**Prompt 3 (hook, with the package)**
```
New video. Title: "Inverse Trig: Two Messy Angles That Add Up to Exactly 45°". Thumbnail: a big yellow π/4, the white text tan⁻¹(½) + tan⁻¹(⅓), a big yellow question mark, and two right triangles (legs 3 and 1, legs 2 and 1) stacked so the tip lands on the diagonal of a square. Write three versions of the first 30 seconds: the voice-over, plus what is on screen every 5 seconds. Facts to use exactly: tan⁻¹(1/2) = 26.565…° and tan⁻¹(1/3) = 18.434…°, decimals that never end; together they make exactly 45°, which is π/4. Rules: open on the thumbnail's picture within 3 seconds; say "inverse tangent" or "inverse trig" by 10 seconds; pay off the title by 15 seconds (two messy angles, exactly 45°); by 20 seconds promise that one picture proves it, and that the same trick was used to compute π to 100 digits; no greeting and no "this video is about"; do not teach SOHCAHTOA, state it only; end on one question the video answers only at the end. At most 70 words.
```

**Prompt 4 (outline and full voice-over)**
```
Now outline the rest of the video, about 4 minutes 30 seconds, for the highest average view duration. Write the whole voice-over, hook included, between 580 and 620 words, and give the word count. Chapters, in this order:
1) The picture: a right triangle with legs 3 and 1 has the angle tan⁻¹(1/3) = 18.43°; a right triangle with legs 2 and 1 has tan⁻¹(1/2) = 26.57°. Stand the second triangle on the long side of the first: its tip lands exactly on the diagonal of a square, so the two angles add to 45°. With the corner at (0, 0), the triangles' corners are (6, 2) and (5, 5): equal x and y, which is the diagonal.
2) Why it lands there: the rule tan(A + B) = (tan A + tan B) / (1 − tan A · tan B), stated, not taught: (1/2 + 1/3) / (1 − 1/6) = 1, and tan⁻¹1 = 45°. Then the same fact with complex numbers: multiplying complex numbers adds their angles, and (2 + i)(3 + i) = 5 + 5i, which points at exactly 45°.
3) The trap: try tan⁻¹2 + tan⁻¹3. The rule gives (2 + 3) / (1 − 6) = −1, which says −45°, but the real sum is 135°: when the product of the two numbers is more than 1, the sum passes 90°, and inverse tangent only answers between −90° and 90°, so add 180°. Bonus: tan⁻¹1 + tan⁻¹2 + tan⁻¹3 = 180°, which is π.
4) Why π hunters cared: tan⁻¹x = x − x³/3 + x⁵/5 − … crawls at x = 1 but races for small x. Splitting π/4 into tan⁻¹(1/2) + tan⁻¹(1/3) (a formula credited to Euler) makes it faster. In 1706 John Machin used π/4 = 4·tan⁻¹(1/5) − tan⁻¹(1/239) to compute 100 digits of π by hand. Only four formulas of this two-term kind exist (Machin's, Euler's, Hermann's and Hutton's), as Størmer proved in 1895.
5) The last 15 seconds pitch my next video as an open question, no wrap-up: my calculator said tan⁻¹(−1) is −45°, not 135°. Out of infinitely many angles, which one does it pick, and why?
Use only these numbers. Do not claim this identity is an exam or board question. Give a small payoff every 60-90 seconds, a pattern interrupt every 20-30 seconds (say what changes on screen), a bridge sentence between chapters, and a climax that answers the opening question. For each beat give the timestamp, what the viewer sees, the voice-over, and the retention risk. At the end, print the complete voice-over again as one plain block, with no stage directions, and its word count.
```

## 10. A second outside packaging report (24 Nov), checked

The owner shared a "Gate 2: Packaging & CTR" report with nine title and thumbnail pairs for a broad "inverse trig
visualized" film. It does not change section 8: the π/4 film goes first.

**Do not use.**
- **Its predicted CTRs (8.5–15 %) are invented.** This channel's long-video median is 3.6 %; its best ever is 6.0 %.
- **Its primary pick copies another channel's title**: "Inverse Trig Visualized: One Diagram to Rule Them All" is
  Mathematical Visual Proofs' title plus one word.
- **"Don't memorize" (its A/B variant) has already failed here.** "Why Memorizing Trigonometry Identities Is a Mistake"
  got 1.26 % CTR and 22.1 % viewed.
- **Its evidence is mega-channels** (3Blue1Brown, 7–18M views), whose views come from audience size, not from a title
  pattern.
- **Claims that cannot be true or checked**: "passed the 160 px squint test" with no thumbnail made yet; "95 % of
  students …"; "nobody has ever rendered …".
- **Lint**:
  - pair 5 FAILS (shouting "ARC", 39 characters, opens with "Why");
  - pair 7 FAILS (73 characters; and "Explained" is the label it calls low-CTR);
  - pair 9 opens with "Why" and is imprecise (it is the trig functions' domains that are restricted, not the
    inverses').
- **Pair 6's thumbnail says "NO FORMULAS."** while showing √(1 − x²).
- **The AI image prompts.** The owner's last two AI thumbnails both had wrong maths. Render from code with checked
  values.
- **Pure #000000 backgrounds** lose their edge in YouTube's dark mode; test against navy, do not assume.

**Keep for the next film (the parked broad film).**
- **Pair 4's hero diagram**: one circle, the right half lit for arcsin, the upper half for arccos, the tangent line for
  arctan. It is correct, and it extends cover C. Draw the arcs at offset radii, because they overlap in the first
  quadrant. Use an original title.
- **Pair 3's minimalist "arcsin(x) = ?"** as a no-headline variant.
- **Pair 5's idea** (arcsin returns an arc length) as a Short titled "arcsin Is Secretly an Arc Length".

**The best of the nine (the owner asked for one pick): pair 1's thumbnail with pair 6's title.**
- **Thumbnail (pair 1, "TRIG IN REVERSE"):** a bead at height 0.5 on the y-axis shoots a beam to the circle, and the
  arc from (1, 0) to that point glows. That arc is π/6 = arcsin(0.5), so the picture is the definition of inverse trig,
  and it is true. It is the most original of the nine, uses three words, and keeps the bottom right clear.
- **Title (pair 6): "The Visual Proof That Makes Inverse Trig Obvious"** (48 characters, PASS). It has the shape of
  the channel's best CTR ever ("This Visualization Makes Calculus Click", 6.0 % over 2.8M impressions). Pair 1's own
  "hidden geometry" shape got 2.96 % on the hyperbolic film.
- **Runners-up:** pair 4's three-arc diagram (needs an original title) and pair 9's lit principal branch (needs a
  title that does not open with "Why").
- **Fixes:** render from code with the checked arc (not an AI image); label the bead "0.5"; test navy against black.

## 11. Studio prompts for the "TRIG IN REVERSE" package (the broad film)

Title "The Visual Proof That Makes Inverse Trig Obvious"; thumbnails `covers_reverse.py`. If this film is made first,
the π/4 film becomes its handoff and the next video. Every number is in `research/compute_inverse_trig.py`.

**Prompt 3 (hook, with the package)**
```
New video. Title: "The Visual Proof That Makes Inverse Trig Obvious". Thumbnail: a unit circle; a glowing dot at height 0.5 on the vertical axis sends a dashed beam to the right, to the circle; the arc from the point (1, 0) up to where the beam lands glows magenta; big text "TRIG IN REVERSE". Write three versions of the first 30 seconds: the voice-over, plus what is on screen every 5 seconds. Facts to use exactly: sine takes an angle and gives a height; inverse sine takes a height and gives back the angle, and on a circle of radius 1 that angle (in radians) is the length of the glowing arc; the arc for height 0.5 is π/6, about 0.524, which is 30°. Rules: open on the thumbnail's exact picture within 3 seconds (the dot at 0.5, the beam, the arc lighting up); say "inverse trig" or "inverse sine" by 10 seconds; pay off "trig in reverse" by 15 seconds; by 20 seconds promise that this one picture explains why inverse sine only answers between −90° and 90°, why it is called arc-sine, and how the same function secretly computes π; no greeting and no "this video is about"; do not teach SOHCAHTOA or special angles, state them only; end on one question the video answers only at the end. At most 70 words.
```

**Prompt 4 (outline and full voice-over)**
```
Now outline the rest of the video, about 5 minutes, for the highest average view duration. Write the whole voice-over, hook included, between 650 and 700 words, and give the word count. Chapters, in this order:
1) Trig in reverse: sine turns an angle into a height; inverse sine turns a height back into the arc. On a circle of radius 1, the angle in radians is the arc length, so sin⁻¹(0.5) is the arc π/6, about 0.524, which is why it is called arc-sine. The notation trap in one line: sin⁻¹(0.5) is 0.524, but 1/sin(0.5) is 2.086, a different thing.
2) The choice: the height 0.5 meets the circle twice, at 30° and 150°, and again every 360° (390°, 510°, ...): infinitely many angles. To give one answer, keep half the circle. Sine keeps the right half, where every height appears exactly once: −90° to 90°. Cosine reads widths, and the right half gives each width twice, so it keeps the upper half: 0° to 180°. Tangent reads slopes and keeps the open right half: every slope once, and 90° is never reached (the inverse tangent of one million is 89.99994°). Call these "the usual choice", not "the only possible choice".
3) The zigzag: walk a point all the way round the circle; inverse sine always answers from the right half, so sin⁻¹(sin x) folds into a zigzag: sin⁻¹(sin 120°) = 60°, and sin⁻¹(sin 10) = 3π − 10, about −0.575. Bonus in one line: sin⁻¹x + cos⁻¹x is always 90°.
4) The slopes: how fast does the arc grow as the height grows? Near height 0 the circle runs straight up, about one to one; near the top it runs almost flat, and at height 0.999 a tiny step walks about 22 times as far along the arc as it climbs. That is the derivative 1/√(1 − x²). For inverse tangent the slope is 1/(1 + x²): no trig left at all.
5) The climax: the area under 1/(1 + x²) from 0 to 1 is tan⁻¹1, which is π/4. Expanding it gives 1 − 1/3 + 1/5 − 1/7 + ... = π/4, a series credited to Madhava of Kerala around 1400, more than 250 years before Gregory (1671) and Leibniz (1673). It is slow: 1,000 terms give 3.1406.
6) The last 15 seconds pitch my next video as an open question, no wrap-up: tan⁻¹(1/2) is 26.565...° and tan⁻¹(1/3) is 18.434...°, decimals that never end, yet together they make exactly 45°. Why?
Use only these numbers. Do not claim any of this is an exam or board question. Give a small payoff every 60-90 seconds, a pattern interrupt every 20-30 seconds (say what changes on screen), a bridge sentence between chapters, and a climax that answers the opening question. For each beat give the timestamp, what the viewer sees, the voice-over, and the retention risk. At the end, print the complete voice-over again as one plain block, with no stage directions, and its word count.
```

## 12. The film as built (24 Nov 2026)

Built on the owner's recording of Studio's hook version 1 and outline (`FINAL-QA-REPORT.md`). **Nothing is
published.** The owner decides.

**Title:** "The Visual Proof That Makes Inverse Trig Obvious" (48 characters). **Cover:** A (navy) against B (black) in
Test & Compare; C (no headline) as a reserve. The film's first frame is cover A's picture, with Pip holding the bead.

**Chapters** (each starts on a chapter card; all at least 10 s):

```
0:00 Trig in reverse
0:37 The arc is the angle
1:06 Why half the circle goes
2:11 The zigzag
2:47 How fast the arc grows
3:31 The arc that finds π
4:15 One more puzzle
```

**Description opening** (search words first, under 150 characters): "Inverse trig functions explained with one
picture: inverse sine turns a height back into an arc, why arcsin only answers from −90° to 90°, and how it finds π."

**Pinned comment (draft):** "tan⁻¹(1/2) + tan⁻¹(1/3) = 45° exactly, though both are endless decimals. Can you see
why before the next video? Hint: multiply (2 + i)(3 + i)."

**End screen:** the right slot is for the next video (the π/4 film, `PACKAGING.md` sections 8–9); until it exists,
use "Best for viewer" or "You Can Rebuild All of Trig From This One Circle".

**Before upload:** run prompt 5 of `CHANNEL_GROWTH_PLAYBOOK.md` section 9 with these chapters; check the answer
against the film (no claim the film does not show).

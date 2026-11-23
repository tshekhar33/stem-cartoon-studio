# Research dossier: inverse trigonometric functions (23 Nov 2026)

The owner asked for "the Internet's best video about inverse trigonometric functions". This file holds the search
data, the competition, what learners get stuck on, the history worth telling, the computed numbers, a recommended
angle, and pre-filled Studio prompts. Every number in it is checked by `compute_inverse_trig.py` (43 checks, all pass;
`inverse_trig_numbers.json`).

## 1. Topic gate (`CHANNEL_GROWTH_PLAYBOOK.md` §2): 5 / 5

| Question | Answer |
|---|---|
| Class 11–12 or first-year students already use it? | Yes: NCERT Class 12 Chapter 2; AP Precalculus; A level; first-year calculus (the derivatives) |
| The "why" is a real question? | Yes: "why inverse trig functions have certain domains" (vidIQ question search); forum threads on why the ranges are what they are and what arcsin would look like without them |
| One picture can make it obvious? | Yes: half of the unit circle decides every answer (section 6) |
| A Short or a small channel broke out on it? | Yes: "Inverse Sine of Sine" (Mr H Tutoring, 48 s) 150K views, outlier score 33; "Pi From Three Arctangents" (Mathematical Visual Proofs) 59K |
| The contradiction in 0–3 words? | "30°? 150°?" |

## 2. Search demand (vidIQ, 23 Nov 2026)

| Phrase | Searches a month | Competition (0–100) | Notes |
|---|---|---|---|
| inverse trigonometric functions class 12 | about 62,500 | 64 | India 95 %; up 99.9 % (board-exam season); Hindi one-shots own it |
| inverse trigonometric functions | about 48,300 | 58 | US 40 %, India 20 %, Canada 20 %: **the main target** |
| inverse functions | about 34,400 | 55 | down 50.8 %; broader than our topic |
| inverse trigonometric functions class 12 one shot | about 9,200 | 66 | lecture intent, not ours |
| inverse trig | about 8,700 | 58 | |
| inverse trigonometry | about 6,100 | 48 | |
| inverse trig functions | about 4,900 | 49 | |
| sin inverse | about 3,750 | 45 | |
| arctan, arcsin arccos arctan, derivative of arctan, sin inverse graph | under 750 each | 9–57 | the long tail; "sin inverse graph" has competition 9 |

**Reading.** "inverse trigonometric functions" is the searchable phrase in English (48K a month, competition 58), with
India as a strong second market and a Class-12 wave on top. Our channel's audience is 26 % India and 13 % US
(`CHANNEL_GROWTH_PLAYBOOK.md` §8). Put "inverse trigonometric functions" in the title or the first description line,
and "Class 12 · NCERT Chapter 2 · JEE" in the description (true: the film covers that chapter's principal values).
Indian board exams run in February–March, so the Class-12 wave should keep growing until then: publish in December.

## 3. Competition: what exists and what wins

| Kind | Examples (views) | What they do | Gap |
|---|---|---|---|
| Classic tutorials | The Organic Chemistry Tutor "Evaluating Inverse Trigonometric Functions" (2.0M, 22:47, 2021); Khan Academy "arcsin" (1.8M, 10:36, 2009) and "arctan" (708K); Professor Dave (587K, 6:54); Mario's Math Tutoring (254K); Brian McLogan (247K) | Rules, ranges stated, many examples | Ranges are given as facts; no single picture; long |
| Indian one-shots | Dear Sir (2.6M, 1:25:38), Shivang Maths Academy (2.5M), Science and Fun (1.7M, 1:49:08) | Full chapter, exercises, Hinglish | Exam drill, not understanding; hours long |
| New "explained visually" videos (2026) | Visual Math Lab (16:04, 389 views, Oct 2026), Six Minutes, SCIREON, JEEVisionX, kineticcanvas, Mined Explained (all under 400 views) | Syllabus tours with synthetic voices and Manim | Prove that "visual" alone is not a reason to watch: same list of facts, no story |
| Visual proofs and "secret identity" videos | Mathematical Visual Proofs "Trig Visualized: One Diagram to Rule them All" (1.02M, 4:15) and "Pi From Three Arctangents" (59K, short); Michael Penn "Is Arcsin Secretly a Logarithm?" (42.5K in 5 weeks); blackpenredpen "arctan(1/2) + arctan(1/3)" (50.8K); Mr H Tutoring "Inverse Sine of Sine" (150K, short) | One surprising fact, one picture | One fact each; nobody joins them into the whole subject |

**The gap.** No video makes the whole subject one idea: an inverse trig function **chooses one arc**, and that choice
explains the ranges, the name, the arcsin(sin x) zigzag, the derivatives, and why arctan computes π. The over-performers
above are each one piece of that story.

**Our own data to respect.**
- "Why …" titles averaged under 2 % CTR; promises of a shortcut, a secret or a bizarre result got 4–5 % (§8).
- Viewers watch about 1:10–2:10 whatever the length, so the first two minutes must carry the best idea.
- Our earlier "Why Memorizing Trigonometry Identities Is a Mistake" got 1.26 % CTR and 22.1 % viewed: avoid a lecture
  framing.
- The trig shortcut film (`projects/trig_shortcut/`) already built the "two shadows on the unit circle" world: this
  film can be its sequel and reuse the look.

## 4. Where learners get stuck (evidence)

1. **"Which angle?"** sin x = ½ has infinitely many solutions (30°, 150°, 390°, 510°, …) but the calculator returns
   30°. Forum and Q&A threads ask why the ranges are what they are and what arcsin would look like without them; vidIQ
   lists "why inverse trig functions have certain domains" as a question search.
2. **Why these ranges**, and why arccos's range ([0, π]) differs from arcsin's ([−π/2, π/2]). The ranges are a
   convention chosen to make one-to-one, continuous pieces that include the small angles; some textbooks differ for
   arcsec (The Math Doctors). Use NCERT's branches (section 5) and say "the usual choice".
3. **sin⁻¹ is not 1/sin.** Students treat inverse and reciprocal as the same (a teaching case from UGA's Situations
   project: cosecant taken as the inverse of sine); prospective teachers evaluated inverse trig "like exponents"
   (Malambo 2021).
4. **arcsin(sin x) ≠ x.** The zigzag graph; a JEE staple (sin⁻¹(sin 10) = 3π − 10). A 48-second Short on it has 150K
   views.
5. **Domain versus extreme values** confused (Malambo 2021); arcsin(2) "undefined" without knowing why.
6. **Quadrants lost by arctan(y/x)**: (−1, −1) gives 45°, but the direction is −135°. Programming fixed this with the
   two-argument atan2 (FORTRAN IV, 1961).
7. **Derivatives memorised without a picture**: 1/√(1 − x²) and 1/(1 + x²).
8. **The name "arc"**: few know that arcsin x is literally an arc length on the unit circle.

## 5. The maths (all computed, `compute_inverse_trig.py`)

**The choice (one half of the circle each, NCERT's principal branches).**

| Function | Input | Output | The half of the unit circle |
|---|---|---|---|
| sin⁻¹ | [−1, 1] (a height) | [−π/2, π/2] | the right half: every height exactly once |
| cos⁻¹ | [−1, 1] (a width) | [0, π] | the upper half: every width exactly once (the right half fails: cos(−t) = cos t) |
| tan⁻¹ | every real number (a slope) | (−π/2, π/2) | the open right half: every slope once; 90° itself is never reached (tan⁻¹(10⁶) = 89.99994°) |
| cot⁻¹, sec⁻¹, cosec⁻¹ (NCERT) | | (0, π); [0, π] − {π/2}; [−π/2, π/2] − {0} | follow from the same halves |

**Numbers.**
- sin⁻¹(½) = 30° = π/6; the solutions of sin x = ½ in [0°, 720°) are 30°, 150°, 390°, 510°.
- sin⁻¹(0.5) = 0.5236, but 1/sin(0.5) = 2.0858 (radians): the notation trap in one line.
- **The name.** The arc length from height 0 to height x on the unit circle is ∫₀ˣ dt/√(1 − t²) = arcsin x (checked at
  0.5, 0.8, 0.99); arcsin 1 = π/2, a quarter of the circle.
- **The zigzag.** sin⁻¹(sin 2) = π − 2 = 1.1416; sin⁻¹(sin 10) = 3π − 10 = −0.5752; sin⁻¹(sin 120°) = 60°; but
  sin(sin⁻¹ x) = x on [−1, 1].
- **Complementary.** sin⁻¹x + cos⁻¹x = π/2; tan⁻¹x + tan⁻¹(1/x) = π/2 for x > 0.
- **Slopes.** d/dx sin⁻¹x = 1/√(1 − x²): 1 at 0, 1.1547 at 0.5, 2.2942 at 0.9, 7.0888 at 0.99, 22.366 at 0.999 (the arc
  runs almost straight up near the top, so a tiny gain in height costs a long walk). d/dx tan⁻¹x = 1/(1 + x²): 1, 0.5,
  0.2, 0.0099 at 0, 1, 2, 10: no trig left in it.
- **π.** The area under 1/(1 + x²) from 0 to 1 is π/4; over the whole line it is π. tan⁻¹1 + tan⁻¹2 + tan⁻¹3 = π
  (45° + 63.435° + 71.565°); tan⁻¹(½) + tan⁻¹(⅓) = π/4.
- **Series.** 4(1 − ⅓ + ⅕ − …): 3.041840 after 10 terms, 3.131593 after 100, 3.140593 after 1,000, 3.141493 after
  10,000 (slow). The faster √12 series (π = √12 (1 − 1/(3·3) + 1/(5·3²) − …)) needs 22 terms for 11 correct decimals.
  Machin's 4 tan⁻¹(⅕) − tan⁻¹(1/239) = π/4 needs about 72 + 21 terms for 100 digits.
- **Beyond ±1.** sin⁻¹2 = 1.5708 − 1.3170i (π/2 − i ln(2 + √3), principal value): not a real angle.
- **atan2.** tan⁻¹((−1)/(−1)) = 45°, but the point (−1, −1) is at −135°.
- **CORDIC** (how calculators compute it): rotate by tan⁻¹(2⁻ᵏ) = 45°, 26.565°, 14.036°, 7.125°, 3.576°, 1.790°, …
  using only shifts and adds; the gain is 0.607253; 16 steps take (4, 3) to tan⁻¹(¾) = 36.87° within 0.002°.
- **Everyday angles.** A 1:12 wheelchair ramp: tan⁻¹(1/12) = 4.76°; a 10 % road: 5.71°; the 3-4-5 triangle: 36.87° and
  53.13°.

## 6. History worth telling (sourced)

- **Madhava of Sangamagrama** (Kerala, about 1350–1425) is credited with the arctangent series and π/4 = 1 − ⅓ + ⅕ − …,
  more than 250 years before James Gregory (1671) and Leibniz (1673; Wikipedia). None of Madhava's own texts survive; later
  Kerala texts (Nilakantha; Jyeshthadeva's *Yuktibhāṣā*, about 1530) attribute it to him. Say "credited to Madhava".
  It suits the channel's audience (India 26 %), and it is true.
- **John Machin, 1706**: π to 100 decimal places with 4 tan⁻¹(⅕) − tan⁻¹(1/239) = π/4 and the arctangent series.
- **CORDIC**: Jack Volder, Convair, begun 1956 for the B-58 bomber's navigation computer, published 1959 (IRE
  Transactions on Electronic Computers, EC-8, pp. 330–334); later the method in pocket calculators.
- **atan2**: first in FORTRAN IV (IBM, 1961), to keep the quadrant that y/x throws away.
- **"Arc"**: in radians on the unit circle, the angle is the arc length, so the inverse returns an arc. The inverse
  hyperbolic functions are written arsinh, not arcsinh, because they return an area, not an arc: a handoff to our
  hyperbolic functions film.

## 7. Recommendation

**Angle: "the calculator's choice".** sin⁻¹(½) has infinitely many honest answers; the calculator picks one. The film
shows the one picture that makes the choice (a half of the unit circle), and then everything that follows from it: the
ranges, the name, the zigzag, the slopes, and π. Search-first wording: "inverse trigonometric functions".

**Spine (about 650–700 words, about 5 minutes; above-floor from the first line, `LONGFORM_RULES.md`):**

| Time | Beat | The picture |
|---|---|---|
| 0:00 | The calculator says sin⁻¹(½) = 30°. But 150° has the same sine, and so do 390°, 510°: infinitely many. Which one is "the" answer, and who decided? Promise: one picture decides every inverse trig answer, and the same function secretly computes π. | the unit circle with the line at height ½ cutting it twice; a calculator display |
| 0:30 | **The choice.** Keep half of the circle. The right half meets every height exactly once: −90° to 90°. Cosine reads widths, and the right half gives each width twice, so it keeps the upper half: 0° to 180°. Tangent reads slopes: the open right half, every slope once, 90° never reached. | the halves light up one by one; the three ranges appear as arcs, not as a table |
| 1:30 | **Why "arc".** On the unit circle the angle in radians is the arc length: sin⁻¹x is the length of arc you walk to reach height x. The notation trap in one line: sin⁻¹(0.5) = 0.524, but 1/sin(0.5) = 2.086. | a walker on the arc, a height meter; two calculator lines |
| 2:00 | **The zigzag.** Walk all the way round: the point's height repeats, but sin⁻¹ always answers on the right half, so sin⁻¹(sin x) folds into a zigzag. sin⁻¹(sin 10) = 3π − 10. | the mirror twin on the right half drawing the zigzag live |
| 2:45 | **The slopes.** How fast does the arc grow as the height grows? Near height 0 the circle runs straight up; near the top it runs nearly flat: at height 0.999 a tiny step walks 22 times as far along the arc as it climbs. 1/√(1 − x²). For tangent, a step along the tangent line turns the angle by 1/(1 + x²): no trig left. | the small right triangle at the point; a counter for the ratio |
| 3:45 | **The climax.** Add up 1/(1 + x²) from 0 to 1 and you get tan⁻¹1 = π/4. Expand it: 1 − ⅓ + ⅕ − … (credited to Madhava, Kerala, about 1400). Three squares show tan⁻¹1 + tan⁻¹2 + tan⁻¹3 = π. Machin computed 100 digits with it in 1706. | the area filling; partial sums ticking; three squares |
| 4:45 | **Handoff.** sin⁻¹(2) has no real answer, and the inverse hyperbolic functions measure an area, not an arc (arsinh). Next video. | the walker stops at the top of the circle; end screen to the hyperbolic film |

**Optional beats (if Studio's outline has room, or as Shorts):** atan2 and the lost quadrant (a robot or a game
character turning to face a point); CORDIC (the calculator's 45°, 26.6°, 14.0° … rotations); the wheelchair ramp
(4.76°).

**Titles to test in prompt 2** (no "Why …"; each true as shown):
- "Your Calculator Hides Infinitely Many Angles" (44 characters; bizarre result)
- "Inverse Trig Functions: The Picture Your Textbook Skips" (55; search-first)
- "sin⁻¹(½) Has Infinitely Many Answers" (35; equation dispute, the form Median wins with)
- "arcsin Is Secretly an Arc Length" (32; secret identity, like Michael Penn's 42K)

**Thumbnail idea:** the unit circle with the horizontal line at ½ crossing it twice; one dot labelled 30° (green tick),
the other 150° with an orange question mark; a small calculator showing "sin⁻¹(0.5) = 30". At most 3 words: "WHY ONLY 30°?"
or "30°? 150°?". Navy and yellow series template.

**Shorts to cut from the film:** "sin⁻¹(sin 10) = 3π − 10" (the zigzag, JEE); "tan⁻¹1 + tan⁻¹2 + tan⁻¹3 = π"; "your
calculator turns by 45°, 26.6°, 14°…" (CORDIC); "arctan lost the quadrant" (atan2).

**Risks.** Teaching Tier 0 (SOHCAHTOA, special angles) in the first minute: state them, never teach them. Listing all
six functions: show three, mention the other three's ranges once on screen. Overclaiming history: Madhava is "credited
with"; Gregory 1671, Leibniz 1673.

## 8. Studio prompts, pre-filled for this film

The topic is chosen, so prompt 1 becomes a check of the channel's own data (vidIQ credits ran out before this was
done). Run these in one Studio chat, in order: 1, 2 (pick a package K), 3 (pick a hook version), 4.

**Prompt 1 (my channel's data on this topic)**
```
I'm planning a 5-minute visual video on inverse trigonometric functions (arcsin, arccos, arctan) for my channel. Use my channel's data and tell me: 1) my videos and Shorts about trigonometry, the unit circle or inverse functions, each with impressions, CTR, views, average view duration and percentage viewed; 2) the search terms about trigonometry or inverse trig that already bring me views, with view counts; 3) comments on my videos that ask about inverse trig, sin⁻¹, arcsin, principal values, or domain and range, quoted; 4) the channels and videos my audience also watches on this topic; 5) whether now is a good time for it (Indian Class 12 board exams are in February-March) and the best day and hour to publish. Then say whether this topic should perform like my best or my worst long videos and why, and which of my existing videos to put in the end screen.
```

**Prompt 2 (titles and thumbnails)**
```
For my next video, about inverse trigonometric functions (arcsin, arccos, arctan), write 4 title and thumbnail packages. The video's idea: the calculator says sin⁻¹(½) = 30°, but 150°, 390°, 510° have the same sine, so there are infinitely many answers; the calculator chooses one, and one picture explains the choice: keep half of the unit circle (the right half for sine, the upper half for cosine, the open right half for tangent). The same picture explains the name "arc" (the answer is an arc length on the unit circle), why sin⁻¹(sin x) zigzags, the derivatives 1/√(1−x²) and 1/(1+x²), and why arctan computes π (tan⁻¹1 + tan⁻¹2 + tan⁻¹3 = π; 1 − 1/3 + 1/5 − … = π/4). My data: titles that promise a shortcut, a secret or a bizarre result get 4-5% CTR; "Why..." titles average under 2%; 77.6% of my viewers watch on phones; the main search phrase is "inverse trigonometric functions" (about 48,000 searches a month), with a large Class 12 audience in India. For each package give the title (under 55 characters), the thumbnail element by element (one picture, at most 4 words, colours, what is circled), how title and thumbnail work together without repeating, the curiosity gap, and the moment in the first 20 seconds that pays it off. Rank them and name the 2 for Test & Compare.
```

**Prompt 3 (hook)**
```
For package number [K], write three versions of the first 30 seconds: the voice-over, plus what is on screen every 5 seconds. Rules: no greeting and no "this video is about"; say "inverse trig" or "inverse sine" in the first 10 seconds; do not teach SOHCAHTOA or special-angle values, state them only; show the thumbnail's promise within 5 seconds and say it by 20; end on one question the video answers only at the end. At most 70 words.
```

**Prompt 4 (outline and voice-over)**
```
Now outline the rest of the video, about 5 minutes, for the highest average view duration. Write the whole voice-over, hook included, between 650 and 700 words, and give the word count. Order: the calculator's choice (infinitely many angles, one answer); the choice as one picture: keep half of the unit circle (right half for sine, range -90° to 90°; cosine reads widths and the right half gives each width twice, so the upper half, 0° to 180°; tangent: the open right half, every slope once, 90° never reached); why it is called "arc" (on the unit circle the angle in radians is the arc length; sin⁻¹(0.5) = 0.524 but 1/sin(0.5) = 2.086); the zigzag of sin⁻¹(sin x) (sin⁻¹(sin 10) = 3π − 10); the slopes (at height 0.999 the arc grows 22 times faster than the height, which is 1/√(1−x²); for tangent 1/(1+x²)); the climax: the area under 1/(1+x²) from 0 to 1 is tan⁻¹1 = π/4, so 1 − 1/3 + 1/5 − … = π/4, a series credited to Madhava of Kerala around 1400, more than 250 years before Gregory (1671) and Leibniz (1673), and tan⁻¹1 + tan⁻¹2 + tan⁻¹3 = π shown with three squares; a final 15 seconds that pitches my next video as an open problem (sin⁻¹2 has no real answer; inverse hyperbolic functions measure an area, not an arc), no wrap-up. Use only these numbers. Say "the usual choice" for the ranges, not "the only possible choice". 3 or 4 chapters, each harder than the last; a small payoff every 60-90 seconds; a pattern interrupt every 20-30 seconds (say what changes on screen); a bridge sentence between chapters; a climax that answers the opening question. For each beat give the timestamp, what the viewer sees, the voice-over, and the retention risk. At the end, print the complete voice-over again as one plain block, with no stage directions, and its word count.
```

## 9. Not done in this pass

- vidIQ credits ran out (4 left), so the channel's own trig videos and Shorts were not listed; check them in Studio
  (an inverse-trig Short that did well would be the best cover and end-screen link).
- Screenshot Studio's Research tab for "inverse trigonometric functions" ("Searches across YouTube", "Content gaps"):
  Studio's AI cannot see those search logs.

## Sources (read through search on 23 Nov 2026)

- vidIQ keyword research, YouTube search and outliers (23 Nov 2026): the figures in sections 2 and 3.
- [The Math Doctors: Ranges of inverse trig functions](https://themathdoctors.org/?p=863)
- [Physics Forums: How would the arcsin function look without a restricted range?](https://www.physicsforums.com/threads/how-would-the-arcsin-function-look-like-without-a-restricted-range.554224/)
- [Emory: Inverse trigonometric functions](https://math.oxford.emory.edu/site/math111/inverseTrig/)
- [UGA Situations: inverse trig (inverse versus reciprocal)](https://jwilson.coe.uga.edu/situations/situation.3/Sitn03InvTrig060725.pdf)
- [Malambo (2021), implicit misconceptions about trigonometric concepts](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........777623824d4c2442ae90b83dee5d08c1)
- [arXiv 2509.19357: The inverse function fallacy](https://arxiv.org/pdf/2509.19357)
- [Keith Conrad: the names of the trig functions](https://kconrad.math.uconn.edu/math1131f19/handouts/trigfunctionnames.pdf)
- [nLab: inverse trigonometric functions](https://ncatlab.org/nlab/show/inverse+trigonometric+functions)
- [Wikipedia: Madhava series](https://en.wikipedia.org/wiki/Madhava_series); [Yuktibhāṣā](https://en.wikipedia.org/wiki/Yuktibh%C4%81%E1%B9%A3%C4%81); [Kerala school](https://en.wikipedia.org/wiki/Kerala_school_of_astronomy_and_mathematics); [Arctangent series](https://en.wikipedia.org/wiki/Arctangent_series)
- [Brown University: Machin's formula](https://www.math.brown.edu/~res/M10/machin.pdf); [UBC: computing π](https://personal.math.ubc.ca/~feldman/m121/pi.pdf); [arXiv 0807.0872: history of formulas for π](https://arxiv.org/pdf/0807.0872)
- [Wikipedia: CORDIC](https://en.wikipedia.org/wiki/CORDIC); [Jack E. Volder](https://en.wikipedia.org/wiki/Jack_E._Volder)
- [Wikipedia: atan2](https://en.wikipedia.com/wiki/Atan2); [gfortran ATAN2](https://gcc.gnu.org/onlinedocs/gcc-4.8.2/gfortran/ATAN2.html)

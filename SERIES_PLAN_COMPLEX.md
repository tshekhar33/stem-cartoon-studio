# New Shorts series: "Complex Numbers Are Geometry" (plan, 2026-10-24)

**Status.** The owner chose this direction on 2026-10-24, over "Euclid Level 2" and "Calculus rules, seen". It replaces `SERIES_PLAN_TRIG.md`, which the owner rejected as "too basic". Nothing here is built yet.

**The idea.** Students meet complex numbers as algebra rules: ω, modulus, argument, locus questions, De Moivre. Each Short shows the shape hiding inside one rule, so the rule becomes impossible to forget. This is the help the Euclid series gave ("why the rules you already use are true"), one level up: Class 11–12 and JEE.

## Series spine (revised 2026-10-24, after the owner asked "is this really a series?")

The owner was right: the first draft was a playlist of topics with a shared look. A series needs one question that every episode moves forward. The fix: one spine and two seasons.

**Season 1: "Multiplying is turning".** It ends in the payoff "i to the i is a real number". Each episode adds the one piece the next one needs:

| # | Episode | The piece it adds | The question it leaves (pinned comment and description) |
|---|---|---|---|
| 1 | Why the Cube Roots of 1 Add Up to 0 (**built**, `projects/omega_sum_short`) | Multiplying by ω is a turn; equal turns cancel | "Same picture, seven arrows: what do their chords multiply to?" |
| 2 | Multiply These 6 Chords: Exactly 7 | The same arrows, n of them; zⁿ − 1 factors into the arrows | "So what does multiplying by i do?" |
| 3 | Why i × i Turns You Around | i is a quarter turn | "Turn and stretch together: what is (1 + i)⁸?" |
| 4 | Why (1 + i)⁸ Is Exactly 16 | Powers are repeated turns (De Moivre) | "Turn by A, then by B: what formula falls out?" |
| 5 | The sin(A + B) Formula Is Just Multiplication | Turns add, so trig formulas are multiplication | "Which number turns by exactly θ?" |
| 6 | Why e to the iπ Lands on −1 | e^{iθ} is the turn by θ; i = e^{iπ/2} | "Then what is i to the i?" |
| L | Long: Why i to the i Is a Real Number | The spine's payoff | — |

**Season 2: "Equations are shapes".** Build it after the Season 1 data. It ends in the long video "Every complex locus is a line or a circle":
- \|z − a\| = \|z − b\| is a line, and the Apollonius circle;
- the arg arc (the inscribed angle and Thales);
- the farthest point is 7;
- roots come in mirror pairs.

Series identity across episodes:
- The same dial and colours.
- The title family.
- A playlist.
- The description line "Episode n of Complex Numbers Are Geometry".
- The pinned comment carries the next episode's question; the loop stays clean on screen.

The planned on-screen "COMPLEX n/9" badge is dropped: frame 0 has no free corner inside the safe zone, because the kicker spans the top and Delta holds the bottom-left.

The calendar below is the first draft. Re-date it to this order: episode 1 on Oct 27, then every two days.

## Why this direction

### Our own data
From CHANNEL_GROWTH_PLAYBOOK.md and RETENTION_PLAYBOOK.md.

- **Complex numbers is the channel's best Shorts lane.** It has a 21.5K median, against 18.5K for calculus and 13.5K for geometry and trig.
- **i^i is the biggest Short** at 161K.
- **Named rules students use convert best.** Thales converted 9.3 subscribers per 1,000 engaged views, and the inscribed angle 7.0.
- **Two episodes are those circle theorems in disguise.** In episode 4, the arg-locus arc is the inscribed angle, and its 90° case is Thales. So the series reuses the channel's best converters.
- **Same Short structure as Euclid.** The hook is an impossible claim against a known rule, proved visibly by about 3 s. The body is one draggable object with a live readout, which held 83–87% average viewed.

### Syllabus (secondary sources, 2026-10-24; check the official NTA and JEE Advanced brochures before scripting)
- **JEE Main** keeps the Argand diagram and modulus and argument. Coaching lists say the triangle inequality and square roots of complex numbers were removed: [PW](https://www.pw.live/iit-jee/exams/jee-mains-deleted-syllabus), [PW 2026 overview](https://store.pw.live/blogs/jee-exams/jee-mains-2026-syllabus).
- **JEE Advanced** lists polar form, the triangle inequality, cube roots of unity and geometric interpretations. The source is an unofficial reproduction: [Careers360](https://www.careers360.com/question-jee-advanced-syllabus-full-list). De Moivre is cited as JEE Advanced but not CBSE: [eSaral](https://www.esaral.com/complex-numbers-class-11-notes/).
- **NCERT Class 11 (rationalised)** dropped polar representation and the square root of a complex number; the Argand plane stays: [Careers360](https://www.careers360.com/question-after-ommiting-30-of-syllabuswhich-topics/chapters-are-removed-from-the-syllabus-of-class-xith11th-maths), [GeeksforGeeks](https://geeksforgeeks.org/cbse-class-11-maths-notes).
- **So:** never say "your book" for polar form or De Moivre, and never say "JEE Main" for the triangle inequality. Each episode below carries a syllabus tag.

### Still to do
- **The vidIQ competitor study.** It is capped at 50 credits. The connected account has 4 credits, and each call costs 5.
  - Reconnect vidIQ with the owner's second account at https://claude.ai/customize/connectors, then start a new session.
  - Run 2 outlier searches (complex-number Shorts; JEE maths Shorts) and up to 6 transcripts of the top hooks.
  - Refine the hook lines below before each build.

## Series identity

- **Name:** "Complex Numbers Are Geometry". Alternatives: "See the Complex Plane" and "Complex, Drawn".
  - Playlist in episode order.
  - Every description links the playlist.
- **Recurring object: the dial.** The complex plane, with faint axes and the unit circle, is on screen in every episode. The colours never change:
  - the moving point z is yellow with a glow;
  - fixed points (a, b, 1, ω) are blue;
  - lengths and moduli are teal;
  - angles and arguments are red arcs.
- **Reminder line.** Every episode that needs it gives a 2 s reminder: "Multiplying turns and stretches." That is the series' one rule, rehearsed once per Short.
- **Episode badge:** "COMPLEX n/9", small and muted, top-left inside the safe box. Check that it clears the headline before the first master.
- **Build rules:** `SHORTS_PLAYBOOK_V2.md` (midnight, Lexend, the safe-zone gate, Delta only at the hook and the payoff, hook → lock → B-roll → build → rehook → payoff → loop).
- **Machinery:** reuse the sin → cos tools (`glow()`, `gdot()`, the baseline `row()`, `sched()`, the renderer-time clock). Build the dial once as a shared rig in `src/`.
- **The help in every episode:**
  1. **Exam line.** At the payoff, the rule in the form a student writes it, for at least 1.5 s.
  2. **Pinned practice question.** A JEE-style question in the pinned comment. Post the worked answer as a reply after 24 h.
- **Sign-off:** "Follow, and remember."

## Season 1 calendar

One Short every two days. The built sin → cos Short keeps Oct 30.

| # | Date | Title (≤ 50) | Syllabus |
|---|---|---|---|
| 1 | Tue Oct 27 | Why the Cube Roots of 1 Add Up to 0 (built; the first title, "Three Numbers, None Zero, That Add to Zero", was weak because 1 + 2 − 3 = 0 too) | JEE Advanced lists cube roots of unity; JEE Main unclear |
| 2 | Thu Oct 29 | This Complex Equation Is a Straight Line | Modulus: JEE Main and Advanced |
| — | Fri Oct 30 | Why sin Turns Into cos (built) | — |
| 3 | Sat Oct 31 | Why (1 + i)⁸ Is Exactly 16 | De Moivre: JEE Advanced; not CBSE |
| 4 | Mon Nov 2 | This arg Equation Draws an Arc | Argument: JEE Main and Advanced |
| 5 | Wed Nov 4 | The Farthest Point on This Circle Is 7 | Triangle inequality: JEE Advanced; removed from JEE Main |
| 6 | Fri Nov 6 | The sin(A + B) Formula Is Just Multiplication | The formula is CBSE Class 11; the proof uses polar form (beyond CBSE) |
| 7 | Sun Nov 8 | Multiply These 6 Chords: Exactly 7 | Beyond syllabus (roots of unity; a JEE Advanced-level idea) |
| 8 | Tue Nov 10 | Why e to the iπ Lands on −1 | Beyond syllabus (from the 2026-10-22 plan) |
| 9 | Thu Nov 12 | Why Complex Roots Come in Mirror Pairs | Nature of roots: JEE Main and Advanced |
| L | Sat Nov 14 | Long video (16:9, 6–8 min): Why i to the i Is a Real Number | Series finale (from the 2026-10-22 plan) |

Bonus foundation Short (backlog): "Why i × i Turns You Around". Post it if comments ask why multiplying turns.

## Episodes

### 1. Three Numbers, None Zero, That Add to Zero
| Beat | Content |
|---|---|
| Frame 0 | Three blue unit arrows at 0°, 120° and 240° slide tip to tail and snap into a closed equilateral triangle. "1 + ω + ω² = 0" |
| First words | "Three numbers, none of them zero, add to exactly zero." |
| Lock | "These are the cube roots of one. Every JEE book uses this. Here's why it's true." |
| B-roll | A three-blade ceiling fan, blades 120° apart |
| Build | ω is a turn of 120°; ω² is two turns. Laid tip to tail, three equal arrows turning 120° each time come back to the start |
| Rehook | "Guess ω³." 1: three turns of 120° make 360° |
| Payoff | The triangle closes, so the sum is 0 |
| Exam line | ω³ = 1, 1 + ω + ω² = 0 |
| Practice question | If ω ≠ 1 is a cube root of unity, find (1 + ω)(1 + ω²). Answer: (1 + ω + ω²) + ω³ = 0 + 1 = 1 |

### 2. This Complex Equation Is a Straight Line
| Beat | Content |
|---|---|
| Frame 0 | z is dragged around while two teal lengths to the blue points 2 and 2i read out live; wherever they match, z leaves a yellow trail that is a straight line. "\|z − 2\| = \|z − 2i\|" |
| First words | "This equation is a straight line." |
| Lock | "Equal distance from two points. That's all it says." |
| B-roll | A phone exactly as far from two cell towers |
| Build | The points equidistant from a and b form the perpendicular bisector of ab; here it is the line y = x |
| Rehook | "Change it to \|z − 2\| = 2\|z − 2i\|. Guess the shape." A circle (Apollonius), centre −2/3 + 8i/3, radius 4√2/3 |
| Payoff | Ratio 1 gives a line; any other ratio gives a circle |
| Exam line | \|z − a\| = \|z − b\| is the perpendicular bisector; \|z − a\| = k\|z − b\| with k ≠ 1 is a circle |
| Practice question | Locus of \|z − 1\| = \|z + 1\|. Answer: the imaginary axis |

### 3. Why (1 + i)⁸ Is Exactly 16
| Beat | Content |
|---|---|
| Frame 0 | An arrow of length √2 at 45° multiplies itself eight times. Each step turns 45° and stretches by √2; the spiral lands on the real axis at 16. "(1 + i)⁸ = 16" |
| First words | "Eight steps, and you land on plain sixteen." |
| Lock | "Multiplying turns and stretches." |
| B-roll | An octagonal STOP sign: eight 45° turns make one full turn |
| Build | Lengths multiply: (√2)⁸ = 16. Angles add: 8 × 45° = 360° |
| Rehook | "Guess (1 + i)⁴." −4: length 4, angle 180° |
| Payoff | De Moivre in one picture |
| Exam line | (cos θ + i sin θ)ⁿ = cos nθ + i sin nθ; \|zⁿ\| = \|z\|ⁿ, arg zⁿ = n · arg z |
| Practice question | Find (1 − i)⁶. Answer: 8i (length 8, angle −270°, which is the same as 90°) |

### 4. This arg Equation Draws an Arc
| Beat | Content |
|---|---|
| Frame 0 | z slides along a yellow arc through the blue points a and b; the red angle azb reads the same value everywhere. "arg = same angle" |
| First words | "Every point on this arc sees the same angle." |
| Lock | "That's what arg of (z − a) over (z − b) equals theta means." |
| B-roll | A football goal: the spots where the goal looks equally wide lie on an arc |
| Build | arg((z − a)/(z − b)) is the angle between the two arrows from z. A fixed angle over a fixed chord is the inscribed-angle rule (the Euclid Short that converted at 7.0 per 1,000) |
| Rehook | "Guess the shape when the angle is 90°." A semicircle on ab (Thales, which converted at 9.3 per 1,000) |
| Payoff | A fixed arg is an arc through a and b |
| Exam line | arg((z − a)/(z − b)) = θ is an arc through a and b; θ = π/2 gives a semicircle on ab |
| Practice question | Locus of arg((z − 1)/(z + 1)) = π/2. Answer: the upper half of \|z\| = 1, without ±1 (check: z = i gives (i − 1)/(i + 1) = i) |

### 5. The Farthest Point on This Circle Is 7
| Beat | Content |
|---|---|
| Frame 0 | z runs around a circle with centre 3 + 4i and radius 2; a teal readout of \|z\| peaks at exactly 7. "max \|z\| = 7" |
| First words | "The farthest point on this circle is exactly seven away." |
| Lock | "No calculus. One straight line." |
| B-roll | A dog on a 2 m leash tied 5 m from you |
| Build | The centre is 5 from 0 (the 3–4–5 triangle). The farthest point is on the same line, one radius further: 5 + 2 |
| Rehook | "Guess the nearest." 5 − 2 = 3 |
| Payoff | The triangle inequality, seen as a straight line |
| Exam line | On \|z − c\| = r: \|c\| − r ≤ \|z\| ≤ \|c\| + r (for \|c\| ≥ r) |
| Practice question | If \|z − 3 − 4i\| = 2, find the least value of \|z\|. Answer: 3 |

### 6. The sin(A + B) Formula Is Just Multiplication
| Beat | Content |
|---|---|
| Frame 0 | Two unit arrows at angles A and B multiply; the product arrow sits at A + B, and its height is labelled "sin(A + B)". "sin(A+B) = ×" |
| First words | "The sin of A plus B formula is just multiplication." |
| Lock | "Multiplying turns. Turn by A, then by B." |
| B-roll | A turntable on a turntable (a spinning ride): the turns add |
| Build | (cos A + i sin A)(cos B + i sin B), expanded into four terms; the i-terms are the height |
| Rehook | "Guess cos(A + B)." It is the real part: cos A cos B − sin A sin B |
| Payoff | Both sum formulas from one multiplication |
| Exam line | sin(A + B) = sin A cos B + cos A sin B |
| Practice question | Find cos 75° this way. Answer: (√6 − √2)/4 ≈ 0.259 |

### 7. Multiply These 6 Chords: Exactly 7
| Beat | Content |
|---|---|
| Frame 0 | A regular 7-gon in the unit circle. Six teal chords from one corner light up with their lengths (0.868, 1.564, 1.950 …) and multiply to "= 7.000" |
| First words | "Multiply these six lengths. You get exactly seven." |
| Lock | "Messy decimals, perfect answer. Why?" |
| B-roll | Seven friends around a round table |
| Build | The corners are the 7th roots of unity. z⁷ − 1 = (z − 1)(z⁶ + … + 1), so the six other roots are the zeros of 1 + z + … + z⁶. At z = 1 the product of distances is 1 + 1 + … + 1 = 7 |
| Rehook | "Guess it for a square." √2 × 2 × √2 = 4 |
| Payoff | n corners give the product n |
| Exam line | ∏ \|1 − ωᵏ\| = n for k = 1 … n − 1 |
| Practice question | The 5th-roots case. Answer: 5 |

### 8. Why e to the iπ Lands on −1
From the 2026-10-22 plan, restyled to the dial.

| Beat | Content |
|---|---|
| Frame 0 | (1 + iπ/n)ⁿ drawn as n tiny steps for n = 4, 8 and 64; the path curls onto the unit circle and ends at −1. "e^{iπ} = −1" |
| First words | "Take e to the i pi in tiny steps, and you land on minus one." |
| B-roll | A bank passbook: compound interest (1 + 1/n)ⁿ → e |
| Build | A real rate grows the amount; an imaginary rate only turns it. π of turning is half a circle |
| Rehook | "Go twice as far: guess." e^{2πi} = 1, back home |
| Exam line | e^{iθ} = cos θ + i sin θ |
| Practice question | Write e^{iπ/2} in a + ib form. Answer: i |

### 9. Why Complex Roots Come in Mirror Pairs
| Beat | Content |
|---|---|
| Frame 0 | The roots of x³ − x² + x − 1 appear on the dial: 1 on the axis, and i and −i as mirror twins across the real axis. "roots = mirror twins" |
| First words | "This root has a twin across the mirror." |
| Lock | "Real coefficients can't tell up from down." |
| B-roll | A mountain and its reflection in a lake |
| Build | Conjugation is the mirror in the real axis. It fixes real coefficients, so p(z̄) is the mirror of p(z), and a root's mirror is a root |
| Rehook | "Can a cubic have no real root? Guess." No: the twins pair up, and an odd count leaves one on the axis |
| Exam line | With real coefficients, non-real roots come as z and z̄ |
| Practice question | If 2 + 3i is a root of x² + bx + c = 0 with b, c real, find b and c. Answer: b = −4, c = 13 |

### Long video (Nov 14): Why i to the i Is a Real Number
The outline is in `SERIES_PLAN_2026-10-22.md`. Build it with `LONGFORM_PLAYBOOK.md` and owner rule 7: thumbnail "i^i = 0.2078…", with the same promise at 0:00. Bridges from episodes 3 and 8: multiplying turns, and e^{iθ} walks the circle.

## Fact checks to carry into each FACT-CHECK.md

| Claim | Check |
|---|---|
| 1 + ω + ω² = 0, ω³ = 1 | ω = e^{2πi/3}; the sum of all n-th roots of unity is 0 for n > 1 |
| \|z − 2\| = \|z − 2i\| is y = x | Perpendicular bisector of (2, 0) and (0, 2): midpoint (1, 1), slope 1 |
| \|z − 2\| = 2\|z − 2i\| is a circle | It expands to x² + y² + (4/3)x − (16/3)y + 4 = 0: centre (−2/3, 8/3), r² = 32/9 |
| (1 + i)⁸ = 16; (1 + i)⁴ = −4 | (1 + i)² = 2i; (2i)² = −4; (−4)² = 16 |
| (1 − i)⁶ = 8i | (1 − i)² = −2i; (−2i)³ = 8i |
| arg((z − 1)/(z + 1)) = π/2 | z = i gives i. The locus is the upper unit semicircle without ±1 |
| max/min \|z\| on \|z − 3 − 4i\| = 2 | \|3 + 4i\| = 5; so 7 and 3 |
| sin(A + B) from multiplication | (cos A + i sin A)(cos B + i sin B) = cos(A + B) + i sin(A + B) |
| cos 75° = (√6 − √2)/4 | cos 45° cos 30° − sin 45° sin 30° = 0.2588 |
| 7-gon chords multiply to 7 | Chords 2 sin(kπ/7): 0.8678, 1.5637, 1.9499 (each twice); product (2.6458)² = 7. In general ∏(1 − ωᵏ) = n. For radius r, the product is n · r^{n−1} |
| The square gives 4 | \|1 − i\| · \|1 + 1\| · \|1 + i\| = √2 · 2 · √2 |
| e^{iπ} = −1 | (1 + iπ/n)ⁿ → e^{iπ}; the polygon approaches the unit circle |
| Roots of x³ − x² + x − 1 | (x − 1)(x² + 1): 1, i, −i |
| 2 ± 3i: b = −4, c = 13 | Sum of roots 4 = −b; product 4 + 9 = 13 = c |

## Gates

| When | Signal | Action |
|---|---|---|
| 48 h after each Short | Record stayed-to-watch, average viewed, subscribers per 1,000 engaged and practice-question comments in the project's POSTMORTEM.md | — |
| After episodes 1–3 | Median stayed-to-watch ≥ 62% and subscribers ≥ 5 per 1,000 | Keep the series as the main lane |
| After episodes 1–3 | Subscribers < 3 per 1,000 | Switch to the runner-up, "Euclid Level 2" (Morley, Napoleon, Monge, Ptolemy, Pascal, butterfly, nine-point circle) |
| Any Short | Stayed-to-watch < 55% | Re-cut the next hook as a pure impossible claim; keep the body |
| Any Short | > 100K views | Same-object follow-up next |
| Before every render | — | Owner rule 7 table (thumbnail ↔ hook ↔ aha) in the project's RETENTION-PLAN.md |

## Runner-up directions (owner review, 2026-10-24)

- **Euclid Level 2.** Beyond-syllabus olympiad geometry: Morley, Napoleon, Monge, Ptolemy, Pascal, butterfly, nine-point circle. The most direct sequel to the Euclid series; expect curiosity-level conversion.
- **Calculus rules, seen.** The proven lane, but it overlaps existing Shorts. Topics: lim sin x/x, eˣ, integration by parts, chain rule, ∫1/x, (1 + 1/n)ⁿ, Rolle/MVT.

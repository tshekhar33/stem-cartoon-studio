# New Shorts series: "Trig Without Memorizing" (plan, 2026-10-24)

> **Rejected by the owner on 2026-10-24 ("that's too basic").** It is replaced by `SERIES_PLAN_COMPLEX.md`. This file is kept for reference only. Its Season 3 (mensuration) is still an available backup.

The owner asked for a brand-new series that helps viewers the way the Euclid geometry series did. This plan is a proposal for owner review. Nothing in it is built yet.

## Why trigonometry, and why this format

### Our own data
From RETENTION_PLAYBOOK.md (evidence updates 2026-10-13 and 2026-10-17) and CHANNEL_GROWTH_PLAYBOOK.md.

- **Named school rules convert best.** Subscribers per 1,000 engaged views:
  - Thales "always 90°": 9.3
  - Inscribed angle: 7.0
  - The curiosity triangle: 4.9

  Subscribers came for "why the rules from school are true", mostly circles.
- **Bodies already work.** Average viewed was 83–87% on every Euclid Short. Every loss was in the first second.
- **The hook that works** is an impossible claim against a rule the viewer knows, proved visibly by about 3 s.
- **Lanes.** Geometry and trig Shorts have a 13.5K median. Exam speed tricks have 1.6K and are out of lane. This series is "why the rule is true", never "how to do it faster".

### Outside research
Web, 2026-10-24. These are blog and news sources, not official data or surveys.

- **Marks.** Trigonometry carries 12 of the 80 theory marks in CBSE Class 10 maths. Blogs often call it one of the hardest chapters (blogs, not a student survey):
  - [Physics Wallah weightage](https://www.pw.live/school-prep/exams/cbse-class-10-maths-weightage)
  - [Teachoo](https://www.teachoo.com/question/3086)
  - [Oswal](https://oswalpublishers.com/blog/toughest-and-easiest-chapters-in-cbse-class-10-maths/)
  - [Aakash](https://www.aakash.ac.in/blog/cbse-class-10-maths-syllabus-2026-important-chapters-topics-marks-weightage)
- **Timing.** CBSE Class 10 boards are expected from about mid-February to March 2027. There is no official date sheet yet. November to January is revision season:
  - [Careers360](https://news.careers360.com/cbse-date-sheet-2027-live-updates-class-10-12-board-exam-schedule-time-table-release-date-latest-news-updates/amp)
  - [CareerIndia](https://www.careerindia.com/news/cbse-class-10-date-sheet-2027-expected-release-date-065467.html)
- **Syllabus traps.** These items were deleted from the rationalised NCERT books. Never say "your book" for them; say "every trig course":
  - "Trigonometric ratios of complementary angles" (Class 10): [PW deleted syllabus](https://www.pw.live/school-prep/exams/cbse-class-10-maths-deleted-syllabus-2023-24)
  - The sine and cosine rules (Class 11): [Oswal](https://oswalpublishers.com/blog/cbse-class-11-maths-deleted-syllabus/), [GeeksforGeeks](https://geeksforgeeks.org/cbse-class-11-maths-notes)

### Fit with what we have
- **Trig is the unit circle,** our best-converting object (circles).
- **The sin → cos Short** (built 2026-10-24) already has the look, the rig and the `row()` type.
- **Class 10 trig follows** the Class 9–10 geometry that the Euclid series covered, so the same viewers grow into it.

### Not done
- **The vidIQ competitor study.** The connected account still has 4 credits, and each call costs 5. The owner has a second vidIQ account with credits (2026-10-24).
  - To use it, reconnect the vidIQ connector at https://claude.ai/customize/connectors with that account, then start a new session; connectors load at session start.
  - Run the capped 50-credit study before episode 1 is scripted: 2 outlier searches (trigonometry Shorts; Class 10 maths Shorts) plus up to 6 transcripts of the top hooks.
  - Use the results to refine each hook line in the table below.
- **The owner's 95% stayed-to-watch first frames.** Still requested.

## Series identity

- **Name:** "Trig Without Memorizing". Alternatives: "Trig, Seen" and "See the Trig".
  - Playlist in episode order.
  - Every description links the playlist.
- **One recurring object: the "trig wheel".**
  - A unit circle (radius 1), a spoke, and its right triangle:
    - yellow height = sin;
    - blue base = cos;
    - teal tangent segment = tan.
  - The colours never change across the series, so a returning viewer reads every Short at once.
  - Build it once as a shared rig in `src/` from the sin → cos machinery: `glow()`, `gdot()`, `row()`, `sched()` and the renderer-time clock.
- **Episode badge:** "TRIG 3/8", small and muted, top-left inside the safe box, for the whole Short. Check that it clears the headline before the first master.
- **Every Short follows `SHORTS_PLAYBOOK_V2.md`:** midnight palette, Lexend, the safe-zone gate, Delta only at the hook and the payoff, hook → lock → B-roll → build → rehook → payoff → loop.
- **Each episode adds two helps.** This is the "helps viewers" part:
  1. **Exam line.** At the payoff, the rule in the exact form a student writes it in an exam, for at least 1.5 s ("sin²θ = 1 − cos²θ").
  2. **Pinned practice question.** One NCERT-style question in the pinned comment. Reply with the worked answer after 24 h. Comments are the signal; the answer is the help.
- **Sign-off:** "Follow, and remember." (house standard).

## Season 1: Class 10 trigonometry (8 Shorts and 1 long video)

Cadence: one Short every two days, matching the Euclid series. The built sin → cos Short keeps its Oct 30 slot as a bonus, since it uses the same wheel.

| # | Date | Title (≤ 50) | Frame 0 (≤ 4 words) and first spoken words | One-move proof | Rehook (guess) |
|---|---|---|---|---|---|
| 1 | Tue Oct 27 | Why sin² + cos² Is Always 1 | A ladder of length 1 slides down a wall. Its yellow (sin²) and blue (cos²) squares change size; the readout stays "= 1". "One square grows, one shrinks. Together, always one." | Pythagoras on the ladder: height sin θ, foot cos θ, length 1 | "At 45°, which square is bigger?" Equal: ½ and ½ |
| 2 | Thu Oct 29 | Why sin 30° Is Exactly One Half | An equilateral triangle (a road sign) is cut down the middle. "sin 30° = ½". "Sin 30 is exactly one half. Cut this triangle and see." | Side 2 and half-base 1: opposite 1 over hypotenuse 2 | "Now guess sin 60." Altitude √3, so √3/2 |
| — | Fri Oct 30 | Why sin Turns Into cos (built) | — | — | — |
| 3 | Sat Oct 31 | The Whole Trig Table Is One Pattern | Five bars rise at 0°, 30°, 45°, 60°, 90°, labelled √0/2 … √4/2. "0 1 2 3 4". "Zero, one, two, three, four. That's the whole sine table." | A square cut on its diagonal gives 45° (√2/2); with episode 2's cut, the whole row | "Guess the cos row." The same list, backwards |
| 4 | Mon Nov 2 | Why tan 90° Has No Value | A ray turns toward 90°; where it meets the tangent line races up and off the frame. "tan 90° = ?" "Tan 90 has no value. Watch this line try." | On the wheel, tan θ is where the ray meets the line x = 1. At 90° the ray is parallel to that line and never meets it | "Guess tan 89°." 57.29 |
| 5 | Wed Nov 4 | Why sec 60° Is Exactly 2 | A ray at 60° to the tangent line; a measuring tape along it reads 2. "sec 60° = 2". "Sec 60 is exactly 2. You can measure it." | The same picture: legs 1 and tan θ, hypotenuse sec θ. Pythagoras gives 1 + tan²θ = sec²θ (also episode 1 divided by cos²θ) | "Guess sec 0°." 1: the ray lies on the radius |
| 6 | Fri Nov 6 | This Shadow Is as Tall as the Tower | A tower and its shadow, sun at 45°; the shadow swings up and matches the height. "shadow = tower". "This shadow is exactly as tall as the tower." | tan 45° = 1, so height = shadow × tan θ | "Sun at 60°: longer or shorter shadow?" Shorter: height = √3 × shadow |
| 7 | Sun Nov 8 | Looking Up, Looking Down: Same Angle | A lookout on a tower and a boat; both sight angles are marked and stamp "same". "Looking down, looking up: the same angle. Always." | The horizontal at the top is parallel to the ground; alternate angles are equal (the Euclid series' rule) | "Depression 30° from the top: elevation from the boat?" 30° |
| 8 | Tue Nov 10 | Walk 20 m Closer and You Know the Height | Two observers 20 m apart, at 30° and 60°; the near sight line stamps "20 m". "Walk 20 metres closer, and the top is exactly 20 metres away." | The angle at the top is 60° − 30° = 30° (exterior angle), so the triangle is isosceles. Height = 20 sin 60° = 10√3 ≈ 17.3 m | "Guess the height." 17.3 m |
| L | Thu Nov 12 | Long video (16:9, 6–8 min): "The Whole Trig Table From One Circle" | Thumbnail promise: the whole table drawn by one turning spoke. The same promise is shown at 0:00 (owner rule 7) | Built from episodes 1–5 with long-form pace (`LONGFORM_PLAYBOOK.md`). Mid-video tease: "tan 90° breaks the table. We'll come back to it." | Paid off at 70–80% |

B-roll for each Short (drawn in code, same geometry, ≤ 1.5 s):
1. A real ladder.
2. A triangular road sign.
3. An exam sheet with the table.
4. Railway tracks that never meet (the railway test lane).
5. A measuring tape.
6. A school flagpole.
7. A lighthouse and a boat.
8. Two friends with phone inclinometers.

## Season 2: Class 11 trigonometry (outline; script after the Season 1 data and the vidIQ study)

| Title idea | Impossible claim | Picture |
|---|---|---|
| Why Half a Circle Is π Radians | "Half a circle is 3.14 radii long." | Radii laid around the rim |
| Why sin(A + B) Isn't sin A + sin B | "sin 30° + sin 60° = 1.37. A sine above 1? Impossible." | The rotated-rectangle proof of sin(A + B) |
| Why sin 2θ Isn't 2 sin θ | "sin 60° = 0.87, but 2 sin 30° = 1." | One triangle's area computed two ways |
| Why sin x ≈ x for Small Angles | "sin 0.1 is 0.0998. Almost exactly 0.1." | Arc against chord on the wheel |
| Why sin Is Negative Here | "This sine is below zero." | The wheel's shadows in the four quadrants |
| (Season finale long video) | — | — |

## Season 3 (backup; Class 9–10 mensuration, "Formulas, Unfolded")

Use it if Season 1 converts at fewer than 3 subscribers per 1,000 views, or as the December run before the boards. It reuses the paper/can/ball 2.5D engine.

- Three cones fill one cylinder.
- A ball is ⅔ of its cylinder.
- A ball's skin is 4 of its shadows.
- A cone's surface unrolls to πrl.
- Peel a circle into a triangle (the parked Nov 1 Short).
- A sector's area is a slice of πr².

## What happens to the 2026-10-22 plan

- **Built:** sin → cos keeps Oct 30.
- **Unbuilt** (i × i, slide rule, cube, e^{iπ}, peel the circle, 1/0, and the i^i long video):
  - They move to a bonus backlog, available when the owner wants daily uploads. They are high-view lanes (complex numbers 21.5K, calculus 18.5K) but convert below named school rules.
  - "Peel a circle" moves into Season 3.
- **Owner to confirm,** or name slots to keep.

## Fact checks to carry into each FACT-CHECK.md

| Claim | Check |
|---|---|
| sin²θ + cos²θ = 1 | Pythagoras with hypotenuse 1; holds for every θ |
| sin 30° = ½, sin 60° = √3/2 | Equilateral side 2: half-base 1, altitude √(4 − 1) = √3 |
| sin 45° = √2/2 | Right isosceles legs 1, 1, hypotenuse √2: 1/√2 = √2/2 |
| tan 90° undefined | cos 90° = 0, so sin/cos has no value. As θ → 90° from below, tan θ grows without bound; just past 90° it is negative. Say "not defined", never "infinity" |
| tan 89° ≈ 57.29 | tan(89°) = 57.2900 |
| sec 60° = 2; 1 + tan²θ = sec²θ | sec = 1/cos = 2. The identity is sin² + cos² = 1 divided by cos²θ, valid where cos θ ≠ 0 |
| Shadow at 45° equals the height | tan 45° = 1. Assumes level ground and parallel sun rays |
| Elevation = depression | Alternate angles with the horizontal at the top parallel to level ground |
| 30°/60°, 20 m walk gives 17.3 m | The top's angle is 30°, so the near sight line = 20 m and height = 20 sin 60° = 17.32 m. General case: h = d·tanα·tanβ / (tanβ − tanα) |
| sin 30° + sin 60° = 1.366 | Greater than 1, so sin(A + B) ≠ sin A + sin B |
| sin 0.1 = 0.0998 | sin(0.1) = 0.0998334 |

## Gates

| When | Signal | Action |
|---|---|---|
| 48 h after each Short | Record stayed-to-watch, average viewed, subscribers per 1,000 engaged and comments on the practice question in the project's POSTMORTEM.md | — |
| After episodes 1–3 | Median stayed-to-watch ≥ 62% and subscribers ≥ 5 per 1,000 | Keep the series as the main lane |
| After episodes 1–3 | Subscribers < 3 per 1,000 | The topic is off-lane: switch to Season 3 (mensuration) |
| Any Short | Stayed-to-watch < 55% | Re-cut the next hook as a pure impossible claim; keep the body |
| Any Short | > 100K views | Same-object follow-up next (the Thales rule) |
| Before every render | — | Owner rule 7 table (thumbnail ↔ hook ↔ aha) in the project's RETENTION-PLAN.md |

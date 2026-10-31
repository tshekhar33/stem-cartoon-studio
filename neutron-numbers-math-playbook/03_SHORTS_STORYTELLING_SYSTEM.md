# 03: Shorts storytelling system

The visual-compression mechanic is how a Neutron & Numbers Short tells a story:

> **Visual question → experiment → transformation → discovery → explanation → payoff.**

The viewer sees a mathematical object, watches it change, discovers what stays true, and leaves knowing *why*. Every structure below is a different way of running that one chain. Each structure states its evidence and its best use.

Evidence labels follow `research/learning_science/learning_science.md` ("LS §n"):
- **A**: replicated research finding.
- **B**: mechanism from a small number of studies, or our own data at n ≤ 3.
- **C**: our hypothesis, to test under `08`.

Own-channel data comes from `research/video_analysis/own_channel_evidence.md` ("OWN").

**The transfer caveat applies everywhere.** No study shows that a 30–60 s Short produces durable learning on its own (LS §11, C). These rules make a Short clear, honest and watchable. They do not guarantee learning.

---

## 1. The six beats and their time budget

The default length band is 35–50 s. That is the Euclid series range (OWN: 50.5–54.5 s), cut down slightly because average viewed was already 81–87%, so length is not the bottleneck. E4 tests shorter versions.

| Beat | Job | Default window (45 s Short) | Must contain | Must not contain |
|---|---|---|---|---|
| **1. Visual question** | Show one object, plus a claim or question about it, so the viewer has a reason to stay | 0.0–2.5 s | The object on frame 0, a claim or question in ≤ 8 words, motion within 0.5 s | Logo, title card, greeting, "In this video…" |
| **2. Experiment** | The viewer watches the object being tested: moved, measured, repeated | 2.5–12 s | At least 2 visibly different cases; the measured value visible each time | New symbols before they are needed |
| **3. Transformation** | One continuous change that carries the argument: cut, slide, rotate, reflect, rescale, unfold | 12–28 s | One motion at a time; earlier steps stay on screen (LS §15 rule 6, A/B) | Simultaneous unrelated motion; decorative movement |
| **4. Discovery** | The invariant appears: what stayed the same, or the hidden equality | 28–33 s | A visible highlight; 0.6–1.0 s of stillness so it lands | A wall of text |
| **5. Explanation** | Why it must be true, in one sentence plus the picture; the generality line | 33–41 s | "This works for any …, because …" (LS §9, B); the condition named precisely | A full formal proof; new examples |
| **6. Payoff** | The school rule it gives you, or a use of it, ending on the correct statement | 41–45 s | The named rule, the exam line or application, a loop or continuation | Leaving a wrong statement on screen (LS §7) |

**Rules for the budget.**
- The **first micro-payoff lands by 8–10 s**. A micro-payoff is the first visible result of the experiment, such as the first "90°" reading. This is the pattern B fix in `08`.
- The **discovery lands no later than 75% of the length**. E5 tests putting it at 50%.
- A beat may be compressed to almost nothing, but its job must still be done. For example, in a 25 s Short the experiment can be 2 cases in 4 s.

---

## 2. Story structures

Choose one structure per Short. The structure decides the opening line, the order of the beats, and where the surprise sits. Record it in the `structure_type` column of `analytics/tracking_template.csv`.

### S1. Impossible result

- **Shape:** State a result that sounds wrong ("Three right angles in one triangle"). Show that it is true, then show *why*. Name the condition that makes it possible.
- **Beats:**
  - Visual question: the impossible claim on top of the object.
  - Experiment: show it happening.
  - Transformation: reveal the hidden condition, e.g. the surface is curved.
  - Discovery: the familiar rule's assumption.
  - Payoff: the rule restated with its condition.
- **Evidence:**
  - Expectancy violation followed by explanation helps learning (LS §6; B for older learners, C for this format).
  - OWN: the "three right angles" Short had the best stayed-to-watch on record (62.2–64.5%, n = 1). It also had the weakest subscriber conversion (4.2–4.9 per 1K engaged). Use S1 for reach and pair it with a school-rule payoff.
- **Risk:** A "gotcha" that relies on a hidden trick reads as clickbait. The condition must be stated plainly and must be mathematically fair (LS §14 rule 2).
- **Fits:** non-Euclidean triangles, 0.999… = 1, the circle-regions 31, the birthday problem, sin 30° being the same in every right triangle with a 30° angle.

### S2. Familiar rule, then contradiction

- **Shape:** State a rule everyone knows. Show a case that seems to break it, then resolve the case: either the rule has a condition, or the "contradiction" is a misreading.
- **Beats:**
  - Visual question: "You know A. So why does this happen?"
  - Experiment: the breaking case.
  - Transformation: find the condition.
  - Discovery: the rule, made exact.
  - Payoff: the exam-safe wording.
- **Evidence:**
  - The curiosity gap is strongest when the viewer feels *close* to knowing (LS §5, B). A known rule gives that closeness.
- **Fits:**
  - Angles in a triangle vs on a sphere.
  - √(x²) = |x|, not x.
  - Dividing an inequality by a negative.
  - "Multiplying makes bigger", which fails below 1.
  - Squaring both sides creating an extraneous root (ALG-EQ-EXTRANEOUS).

### S3. Prediction, then transformation

- **Shape:** Ask for a prediction with 2–3 visible options. Run the transformation and reveal the answer. Explain why.
- **Beats:**
  - Visual question: a question with an A/B choice on screen for 1.5–2 s.
  - Experiment and transformation: the object morphs toward the answer.
  - Discovery: the answer, highlighted.
  - Explanation: why.
  - Payoff: the rule, plus "comment your guess".
- **Evidence:**
  - Prequestions help learning of the prequestioned item: g ≈ 0.54, specific to that item (LS §4.1; A in labs, C for silent guessing in a feed).
  - Surprise appears only when a prediction was made (LS §4.3, B).
- **Risk:** The prediction must be quick. A 3 s silent pause on frame 0 is a swipe risk. E1 tests prediction-first against reveal-first openings.
- **Fits:** "Which is bigger?" comparisons; the area of a sector; doubling a side and what happens to the area; probability questions.

### S4. Two formulas, one object

- **Shape:** Show two formulas the viewer learned separately. Build one object that *is* both of them, then show the moment they coincide.
- **Beats:**
  - Visual question: "These are the same rule."
  - Experiment: build the object.
  - Transformation: read the object one way, then the other.
  - Discovery: the equality.
  - Payoff: when to use which.
- **Evidence:**
  - Linked representations are what popular math videos lack (Thurm 2025, LS §14; B as a differentiator).
  - Dual coding and contiguity: the label sits on the object (LS §15 rule 2, A).
- **Fits:**
  - Area of a triangle ½bh vs ½ab sin C.
  - The distance formula as Pythagoras.
  - The area of a circle from rearranged sectors (πr²) vs circumference.
  - Compound interest as repeated multiplication (RAT-PCT-MULTIPLIER).
  - The sine rule from two heights.

### S5. Mistake, then refutation

- **Shape:** Name a confident, common mistake. Break it with a counterexample, explain it with a picture, and end on the correct rule.
- **Beats:**
  - Visual question: "Most people say ___." The wrong answer appears in the myth colour, struck through within 1 s of the counterexample.
  - Experiment: the numeric counterexample.
  - Transformation: the picture that shows what was missed.
  - Discovery: the missing piece.
  - Payoff: the correct rule on screen, last.
- **Template (LS §7, verbatim order):** activate, refute explicitly, explain why with a picture, state the correct rule and end on it.
- **Evidence:**
  - Refutation text: g = 0.41 (A in science, B for math video).
  - Hypercorrection: confident errors are corrected more readily (LS §4.4; A for facts, B for math concepts).
  - Erroneous examples in decimals: d = 0.62 at one week (Adams et al. 2014, LS §7).
- **Hard rules:**
  - The wrong statement appears once.
  - It is marked as wrong: RED, struck through.
  - It is never the final frame, and never thumbnail text on its own.
  - Pair it with the correct model (Barbieri 2023: incorrect-only examples underperform, LS §8).
- **Fits:**
  - (a+b)² ≠ a² + b².
  - √(a+b) ≠ √a + √b.
  - 0.1 + 0.2 and place value.
  - A percentage increase then the same percentage decrease does not return to the start.
  - Mean vs median under outliers.
  - "A bigger triangle has a bigger sine."

### S6. Real world, then model

- **Shape:** Start from a real object or question that *is* the mathematics. Build the mathematical model on top of it, solve, and check the answer against reality.
- **Beats:**
  - Visual question: the real object with the question ("How tall is that tree, from its shadow?").
  - Experiment: measure.
  - Transformation: abstract into a diagram, keeping the real object faint behind it.
  - Discovery: the relationship.
  - Payoff: the answer, plus what the model ignores.
- **Evidence:**
  - Seductive details hurt when they are off-topic (LS §12, A). A real-world opening is allowed only if the Short then *uses* that object.
  - Thurm 2025 found real-world connections weak in popular videos (B, differentiator).
- **Fits:**
  - Heights and distances (NCERT 9.1).
  - Bearings (GEO-BEARINGS).
  - The can that uses the least metal (MEN-DESIGN-CAN).
  - Misleading charts (STA-CHARTS-MISLEAD).
  - Simpson's paradox (STA-SIMPSON).
  - Modelling accuracy (NUM-MODEL-ACCURACY).

### S7. Look different, then identical (use with care)

- **Shape:** Show two or more things that look different and prove they are equal.
- **OWN:** The inscribed-angle v2 used this opening and had the weakest stayed-to-watch (51%), though the highest average viewed (87%) and a good subscriber rate (7.0).
- **Rule:** Never open on "look different". Open on the *claim of equality* stated as surprising ("These four angles are the same size"), so S7 becomes a variant of S1. Keep S7 as the shape of the middle, not of the hook.

### S8. Retrieval and "which tool?" (series Shorts)

- **Shape:** Show 3 look-alike problems. The viewer picks the method before anything is solved. Reveal the method for each and why.
- **Evidence:**
  - Retrieval practice beats re-study (Adesope 2017, A).
  - Interleaving confusable categories in math: d = 0.83 (Rohrer 2020, A in classrooms; C for what a Short can deliver; LS §13).
- **Use:** every 6–8 Shorts within a series, never as a channel's first Short. Prior Shorts are the "pre-training" (LS §1.6).

### Structure choice table

| If the concept… | Use | Avoid |
|---|---|---|
| has a result most viewers would bet against | S1 | S7 opening |
| is a rule with a hidden condition | S2 | S1 if the "trick" is only notation |
| has a quick, guessable answer | S3 | S3 if the guess needs computation |
| connects two school formulas | S4 | S1 hype |
| has a widely held wrong version | S5 | Any structure that shows the myth last |
| comes from measurement or design | S6 | Off-topic real-world openers |
| is a second or later Short in a series | S8 occasionally | S8 as a channel's first contact |

---

## 3. The opening (0–3 s)

Own data says losses happen at the start, not in the body: stayed-to-watch was 51–64.5% while average viewed was 81–87% (OWN §2, moderate). So the opening gets the most engineering. `strategy/retention_system.md` has the full checklist. The essentials:

1. **Frame 0 is a picture, not a title.**
   - One recognisable object, at least 40% of the safe-box width, readable at 360 px.
   - The claim sits in the headline zone (`nn_kit.head`, kicker 54, headline 100–124).
2. **Movement in the first 0.5 s, and it must be the mathematics moving.** A point slides, a shape rotates, a number ticks. Decorative motion breaks the coherence rule (LS §15 rule 1, A).
3. **The first spoken words carry tension.**
   - The first 3 words should contain the claim, the number, or "Most people". Not "So", "Today", "Hey", or "Here's".
   - Narration starts at 0.0–0.2 s.
4. **The claim is short.** At most 8 words on screen, and it can be read in under 1 s. It names the familiar thing the viewer already knows, which is the closeness that drives curiosity (LS §5, B).
5. **Promise only what the Short delivers.** The title, frame 0 and the payoff must match (LS §14 rule 2).

**Opening line patterns** (fill the blanks from the Episode Blueprint, section B):

| Pattern | Example | Structure |
|---|---|---|
| Impossible claim | "This triangle has three right angles." | S1 |
| Rule, then "so why" | "Angles in a triangle make 180°. Not this one." | S2 |
| Quick bet | "Bigger area: the square or the circle?" | S3 |
| Hidden sameness | "Two formulas. One triangle." | S4 |
| Most people say | "Most people say a² + b². They're wrong." | S5 |
| Real question | "One shadow. That's all you need for the height." | S6 |
| Instruction with stakes | "Put this point anywhere on the circle. The angle is always 90°." | S1 (the Thales opening, best subscriber converter) |

Each pilot in `07_FIRST_15_SHORTS/` writes **3 hooks** in different patterns and records which one was selected and why.

---

## 4. The middle (experiment and transformation)

The middle is where the visual compression happens. Keep the viewer by giving them something to **watch change**, not something to read.

1. **One continuous object.**
   - Keep the same object on screen through the whole middle. Transform it rather than cutting to a new diagram.
   - Cuts are allowed only between beats, and the object should carry over (same position, same colours).
   - E3 tests one continuous object against multiple scenes.
2. **Generic, then morph.**
   - Label with letters (a, b, θ), not only numbers.
   - Animate the parameter changing at least once, so the viewer sees the argument does not depend on one picture (LS §9 rule 1, B).
   - This is the main place where animation earns its cost (LS §3).
3. **One motion at a time, with the residue left behind.**
   - Earlier steps stay visible: ghosted copies, fixed equation rows (LS §15 rule 6, A/B).
   - Never remove an equation the viewer needs in order to understand the next step (transient-information effect, LS §2).
4. **Narration names what is moving, as it moves.**
   - Each spoken clause is synchronised to its visual change within about 0.2 s (temporal contiguity, LS §15 rule 2, A).
   - Labels sit on the object.
5. **Colour carries meaning.** Use the roles in `04` §3: BLUE for the given, YELLOW for the invariant or answer, RED for wrong or removed, TEAL for the construction. The roles stay the same across the series (LS §15 rule 4, A).
6. **Intermediate reveals every 6–8 s.**
   - A number lands, a piece snaps into place, a highlight fires.
   - These are the micro-payoffs that keep the curve flat, and they are what the pattern C fix in `08` adds at a dip.
7. **No new symbol without a picture.**
   - At most 2 new symbols per Short. If the concept needs more, split it or make a pre-training "Part 0" (LS §1.6).
8. **Demonstration B-roll.**
   - A brief cut-away (≤ 2 s) to a real object is allowed only in S6. The B-roll must be the same object as the model.
   - No stock footage, and no decorative B-roll.

---

## 5. The payoff (discovery, explanation, ending)

1. **The discovery gets stillness.** Hold 0.6–1.0 s after the invariant lights up, before narration continues. The freeze gate in `04` §7 forbids a fully static hold of 2.5 s or more, so keep a live detail moving.
2. **The explanation is one sentence plus the picture.** Patterns:
   - "This works for any ___, because ___."
   - "The picture shows *why*; the algebra shows it *always* works."
   - Text plus image is more persuasive than the image alone (Inglis & Mejía-Ramos 2009, LS §9, B).
3. **Name the school rule.**
   - Give the name a student would see in class or on an exam: "the angle in a semicircle", "the sine rule", "GCSE Higher: circle theorems".
   - OWN: named school rules converted best (Thales 9.3 and inscribed angle 7.0 subs per 1K engaged, against 4.9 for the curiosity topic; weak to moderate evidence).
4. **End on the correct statement.** The last readable text is the true rule or the answer. This matters most for S5.
5. **Choose one ending:**
   - **Loop ending:** the last frame matches frame 0, so a replay feels continuous. OWN: no measured gain (n = 1).
   - **Exam line:** "On the exam: ___", plus a pinned practice question. E8 tests this against the loop.
   - **Continuation:** "Next: what happens when the point leaves the circle." Use it only when that Short exists or is scheduled within 7 days. A continuation that never arrives breaks trust (LS §14 rule 2).
6. **Sign-off:** at most 1.5 s of voice: "Follow, and remember." (`04` §9). No end card, and no "like and subscribe" monologue.

---

## 6. Subscriber conversion

A view becomes a subscriber when the viewer expects *more of the same, and soon*. Own data suggests the school-rule angle matters (weak to moderate). Platform research (`platform_metrics.md`) gives no subscriber formula. Everything below is C unless stated.

1. **Series spine.**
   - Every Short belongs to one of the five families in `09` (Geometry That Explains Itself; Algebra You Can See; Why This Formula Works; One Picture, Several Rules; Maths That Looks Wrong).
   - Show a badge in the kicker, e.g. "WHY IT WORKS · 3", and use the same title family and the same playlist.
2. **Same-object follow-ups (the Thales rule).** When a Short over-performs, make the next Short on the *same* object with a new question (`08` §5, "Expand into a series").
3. **Callbacks.** Each core idea reappears 2–4 times in later Shorts at widening gaps ("Remember the (a+b)² square?"). This is spacing at the series level (LS §13; A as a learning effect, C for delivery).
4. **Retrieval Shorts.** Every 6–8 Shorts in a family, run an S8 "which tool?" or "10-second quiz" Short that uses earlier Shorts.
5. **Pinned comment.** One practice question, and the curriculum strand: "GCSE Higher · Circle theorems · CCSS G-C.A.2 · NCERT 10.2". It also serves the credibility rule (LS §14 rule 4).
6. **Long-form bridge.** Long videos convert at 12.8 subs per 1K views against 3.4 for Shorts (OWN, channel-level). Each family should have one long video that gathers its Shorts. Link it with the related-video feature.
7. **Consistent identity.** The same voice (Kokoro af_heart), palette, type and sign-off in every Short. A consistent presenter predicts channel popularity (Welbourne & Grant 2016, LS §14; B for popularity).

---

## 7. Script rules (narration)

- **Conversational, second person:** "you", "your triangle", "watch this side". The personalisation effect is d = 0.30 for retention and 0.54 for transfer (LS §15 rule 8, A).
- **Narrate the picture; do not print the narration.** On screen: the mathematics and key words only. Captions are available, not burned in (LS §15 rule 3; A for modality, B for redundancy).
- **Precision words are mandatory:** "for a right-angled triangle", "in degrees", "for x ≠ 0", "on a flat surface". `05` checks them.
- **Word budget.** At voice speed 1.08, about 2.6–2.8 words per second. A 45 s Short is about 105–115 words, including pauses at the discovery.
- **Banned:** the phrases listed in `04` §9 ("Have you ever wondered", "Mind-blowing", "Teachers lied", …), plus any promise the mathematics cannot keep, such as "you won't believe" or "secret trick".
- **Spoken mathematics:** follow the table in `04` §9, e.g. "x squared", not "x two"; "a over b", not "a slash b".
- **US and UK wording:** follow `04` §4. Prefer words that are the same in both varieties, and avoid "math" or "maths" in narration unless it cannot be avoided.

---

## 8. Storyboard format (used in `07`)

Each pilot's storyboard is a time-coded table:

| t (s) | Beat | On screen (objects, positions in frame units) | Motion | Narration (exact words) | Sound cue (`audio/sfx_cues.json` kind) |
|---|---|---|---|---|---|

- Positions use the `nn_kit` frame: CX = −0.405, safe box x −4.05..3.24, y −4.0..6.4.
- Sound cues follow `SHORTS_PLAYBOOK_V2.md` §7: sparse, at most one cue per beat, only on mathematically meaningful events.

---

## 9. Quality gate for a story (before verification)

A script moves to `05` verification only when every answer is yes:

- [ ] Is a single object recognisable on frame 0 at 360 px?
- [ ] Does the claim fit in ≤ 8 words, and do the first 3 spoken words carry tension?
- [ ] Does the first micro-payoff land by 10 s?
- [ ] Is there one continuous transformation, with one motion at a time?
- [ ] Is the parameter morphed at least once (the generality is visible)?
- [ ] Is the generality line said aloud?
- [ ] Is the condition stated precisely?
- [ ] Is the school rule named?
- [ ] Is the last readable text the correct statement?
- [ ] Are there no seductive details or off-topic facts?
- [ ] Does the title promise exactly what the Short delivers?
- [ ] Is the structure (S1–S8) recorded, along with the experiment arm, if any?

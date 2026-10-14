# Long-form rules: what we adopt and what we ban

Read this before writing any long video (2 minutes or more) for Neutron & Numbers. Where it disagrees with the opening guidance in `RETENTION_PLAYBOOK.md`, `CHANNEL_GROWTH_PLAYBOOK.md` §5 or `AGENTS.md` §14–15, this file wins (section 7 lists the changes).

**Evidence.**
- Five transcripts of the channel's own long videos, supplied by the channel owner on 14 Oct 2026, each with the owner's verdict. They are kept in `courses/calculus_visual_intuition/data/transcripts/`.
- The Studio summary in `CHANNEL_GROWTH_PLAYBOOK.md`.
- A teardown of 27 videos from Median, a 276K–522K-view maths channel (`MEDIAN_TEARDOWN.md`, 14 Oct 2026). It refined the tiers, A3, B2, B4 and the structure template.

**Limits.**
- Five videos is a small sample, and the outcome labels are the owner's.
- No retention curves came with them. V3 uses the same tank example as the 2.8M-impression hit, but its chapters run past 3:45 while the hit is 3:19, so it is probably one of the two *Why Integrals Are More Than Just Area* uploads (5.3 % CTR and 44.5 % viewed, or 3.9 % and 29.7 %). This is an inference from the Studio table.
- Treat these rules as the house standard, and test them in every postmortem (section 9).

## The rule in one sentence

Viewers come to see a hard idea made simple by a picture, and they leave when we make an easy idea simple. The difficulty comes from the topic. The simplicity comes from the visual.

## 1. What the five openings did

Times are caption start times from the YouTube transcripts.

| Video | Owner's verdict | First sentence | Hard object first named | Promise | Below-floor material in the first minute | First insight |
|---|---|---|---|---|---|---|
| **V1** Divergence theorem ("Fluid Flow in a Box") | Failed: low AVD | "One unit enters this box each second." | "calculus theorem" 1:10; "divergence" 2:19; "divergence theorem" 3:14 | None | 0:00–0:59: one in, one and a half out, net half; "That answer was easy for one box." | The inner faces cancel (0:49–0:59), but nothing is at stake yet |
| **V2** "The 7-Unit Path vs. The 5-Unit Shortcut" (vectors) | Failed | "With this one puck, we can build vector addition, multiplication by a number, and coordinates." | Vectors only at floor level from 0:00. "Coordinates are a language" at 4:11. Span and basis in the last line (5:24) | None, only an agenda | 0:09–1:05: what displacement is, √(4² + 3²) = 5, distance vs displacement, free vectors vs position | 3:58: the same move gets new coordinates (3, 4) |
| **V3** Integral: area vs accumulation (the tank) | Success | "Stop treating the integral as a formula, because an integral is not really about area." | Integral at 0:00 | The first line is the thesis | 0:09–0:24: 2 L/min × 3 min = 6 L. It is called trivial ("Nothing here feels like calculus") and turned into a graph at 0:24 | 0:37–0:51: area is a multiplication machine, and its units are litres, not square minutes |
| **V4** "The Mystery of the Single Point" (derivative) | Some engagement | "A single point cannot have a slope." | Calculus 0:13, derivative 0:26 | 0:24, explicit | 0:37–0:58: slope as rise over run on a straight line, re-taught right after the promise | 2:14–2:41: the neighbours' slopes 7 → 6.5 → 6.1 → 6.01 close in on 6 |
| **V6** "The Exception Everyone Memorizes" (1/x) | High retention and AVD | "Integrate x², and you get x³/3." | Integrate 0:00, 1/x 0:18 | 0:35, explicit | None. The memorised power rule (0:00–0:14) is stated, not taught, and breaks at 0:16: "Except one." | 0:54–1:10: stretch ×2, squash ÷2, and the area lands exactly on 2 to 4 |

**What separates the successes from the failures:**

1. **A belief the viewer holds.** The successes open on a belief the viewer already holds and break it within about 16 seconds. The failures open on something nobody has an opinion about (V1's box bookkeeping) or on a syllabus (V2).
2. **The hard object, named early.** The successes name it by 0:26 at the latest. The failures name it after 1:00, or only in the last line.
3. **Below-floor material.** The successes skip it, or use it for about 15 seconds as an obvious set-up for a bigger claim (V3). The failures spend 40–60 seconds teaching it.
4. **Questions.** The successes ask questions a Class-12 student could get wrong, such as "So is the area under 1/x infinite?" The failures ask questions with an obvious answer, such as "Do all those new surfaces change the answer?"
5. **When the best idea arrives.** The successes cash their first insight between 0:40 and 1:10. The failures save their best idea for the end: V2's closing question about span and basis is a better hook than its opening.
6. **The middle case.** V4 had a strong hook and an explicit promise. Then it spent about 20 seconds re-teaching slope as rise over run, and its first visual payoff came at 2:14. Our hypothesis is that this cost it, but there is no curve to confirm it.

## 2. The floor

The audience is Class 11–12 and first-year students (`CHANNEL_GROWTH_PLAYBOOK.md` §1). Every idea in a script belongs to one of three tiers.

| Tier | What it is | Examples |
|---|---|---|
| **0: below the floor** | Anything a Class-10 pass student can already do | Arithmetic, fractions and percentages. Counting and "one in, one out" bookkeeping. Rate × time; speed = distance ÷ time. The area of a rectangle or triangle. Pythagoras and 3-4-5. Distance vs displacement. Reading a graph or a coordinate. Slope as rise over run. Repeated doubling, and powers as repeated multiplication. "An arrow has a length and a direction." |
| **1: the floor** | Rules they memorised without the why | The power rules for derivatives and integrals, and the n ≠ −1 exception. Chain and product rules. Integral = area. Limits and 0/0. Log laws and e. i² = −1, sin² + cos² = 1, radians. Vector addition and scaling, the dot-product formula, matrix multiplication. F = ma, g ≈ 9.8 m/s², projectile independence, the inverse-square law. |
| **2: above the floor (the payload)** | Why a Tier-1 rule is true, where it breaks, what it secretly measures, the theorem that joins two of them, or a consequence they never saw | Why ∫ 1/x dx is a logarithm. The fundamental theorem of calculus. The divergence theorem. Why an orbit is falling. What span and basis are. |

**How each tier may be used:**

- **Tier 0 is never taught**, anywhere in a long video. It may appear only as an *instrument*, which means all of the following:
  - a number worked out on screen in passing;
  - only after the Tier-2 claim is on the table;
  - at most two sentences, or about 10 seconds;
  - turned into something new within 15 seconds, as V3's 6 L became a rectangle.
- **Tier 1 is stated, never taught.** In the first 30 seconds it may appear only as the thing that is about to crack, for at most 15 seconds, as in V6.
- **Tier 2 is named, or visibly at stake, by 0:15.** It is the reason the video exists.

**Tiers classify sentences, not topics.**
- A school-level object with a deep "why" is allowed, and it reaches the largest audience.
- Median's three biggest videos are about negative × negative, 6 ÷ 2(1 + 2) and 0⁰ (`MEDIAN_TEARDOWN.md`).
- None of them teaches the object (how to multiply negatives, how to apply PEMDAS). They prove why the rule holds, or show that it is only a convention.
- A why-question about a familiar object counts as the Tier-2 stake in A2.

When unsure of the tier, ask: *could a Class-12 student say this sentence before we do?* If yes, the sentence is Tier 0 or Tier 1. Cut it, shrink it into an instrument, or make it the thing that breaks.

## 3. Adopt: every long video does these

- **A1. The first line sits inside a held belief.** Open on one of these:
  - a Tier-1 rule the viewer trusts;
  - an impossible-but-true fact;
  - a claim against a common belief, which the ending then supports.

  Examples: V3, V4, V6.
- **A2. Name the hard object by 0:15.** Make the Tier-2 stake visible by 0:30.
- **A3. Promise by 0:45.** Say "By the end, you'll see …" and name the payoff that the last line delivers (V4 at 0:24, V6 at 0:35). A first-line thesis that the ending resolves can stand in for it, as in V3. Giving the answer early is allowed: Median states its verdict by about 0:45 in every top video and keeps the *why* as the suspense. A promise may also be a list of two to four why-questions ("why exactly 3.14, why the digits never end, why it changes in curved space").
- **A4. Familiar material gets 15 seconds at most, then it cracks.** V6 cracks at 0:16.
- **A5. Arithmetic is an instrument, never a lesson.** Section 2 defines an instrument.
- **A6. First insight by 1:15, aiming for 0:45.** The insight is a picture that shows the viewer something they could not have said before (V3 at 0:37, V6 at 0:54–1:10).
- **A7. The picture does the proving.**
  - Each step is a visible change: stretch and squash, rectangles thinning, neighbours closing in. About one second of silence follows.
  - The narration names what changed. It does not explain what the viewer has just watched.
- **A8. Carry one question through the film.** Each chapter ends on a harder case of the same object, or on the next open part of the first question. V6 runs: does the area exist? → which logarithm is it? → why did the formula break?
- **A9. Use numbers the viewer can check.**
  - Converging sequences, or a prediction followed by the exact value. Examples: V4's 6.01 → 6, and 9.12 against 9.1204; V6's 0.693, which sits between ½ and 1.
  - Include at least one "what will the next one be?" checkpoint.
- **A10. Answer a question that students actually ask.** Record its source in the brief: a comment, a Stack Exchange post, or a class. The owner credits V3's success to exactly this.
- **A11. Include one honest footnote and one first-person line in the last 15 %.** V6 does both: "One honest footnote …" and "For years I memorised the exception …".
- **A12. The last line answers the first line.** Then ask one bigger question that points forward. No recap list. V6 ends: "The power rule only needed its constant back."

## 4. Ban: never in a long video

- **B1. Teaching Tier-0 material, anywhere.** In the first 60 seconds, no Tier-0 material at all beyond an A5 instrument. In an opening, this explicitly bans:
  - Pythagoras and 3-4-5;
  - distance vs displacement;
  - rise over run;
  - one-in-one-out bookkeeping;
  - rate × time as a lesson;
  - doubling or powers as a lesson;
  - "a vector is an arrow".

  Examples: V1, V2.
- **B2. Topic agendas.** A list of things to learn instead of a question to answer: "With this one puck we can build A, B and C"; "Today we're going to learn …"; "In this video we'll cover …". Example: V2.
  - A greeting ("Hello everyone") is discouraged but not banned. Median's 522K negative-numbers video opens with one, and the held belief follows within 10 seconds.
  - "Today we'll answer: why …?" is a promise (A3), not an agenda.
- **B3. Retreat phrases.** "Let's start smaller", "Let's start simple", "Let's start with the basics", "a quick refresher", "Before we get to …, let's …", "First, let's recall …". Example: our own Newton v1, line h2.
- **B4. Questions with an obvious answer for a Class-12 student.** Examples:
  - V1 at 0:13: "Do all those new surfaces change the answer?"
  - Newton v1, h3: "Which hits the floor first?" Class-11 textbooks answer this.

  Test: write down the wrong answer a good student would give. If you cannot, cut the question.

  The fix: prove the question is real within 30 seconds, using one of these:
  - authorities disagree (calculators, Excel against Google, the comments section, two textbooks);
  - history resisted the idea ("it took more than 1,000 years to accept negative numbers");
  - the formula contradicts itself, as in V6, where it fails on an area that clearly exists.
- **B5. Withholding.** Any of these:
  - the hard object's name after 0:30;
  - the promise after 0:45;
  - the best question saved for the last 20 %.

  V1 named the theorem only at 3:14. V2 raised span and basis in its last line.
- **B6. Definition chains and textbook order.**
  - At most two definition sentences in a row before the first insight.
  - Never the order definition → example → theorem.
  - Name a thing after the picture has made the name necessary (`AGENTS.md` §13).
- **B7. Falling back to the floor after the hook.** Once the promise is made, do not re-teach Tier-0 or Tier-1 basics. Example: V4 at 0:37–0:58 (a hypothesis, see section 1).
- **B8. Talk-down words aimed at the material.**
  - Banned: easy, simple, simply, obviously, basic, trivial, "even a child", "everyone knows", "of course".
  - Allowed: voicing the viewer's belief so it can be broken ("That feels obvious."), and the sign-off "Making the complex, simple."
  - Example: V1 at 0:05, "That answer was easy for one box."
- **B9. Basic titles and chapter titles.**
  - A title whose tension a Class-12 student can resolve in their head is banned, for example "The 7-Unit Path vs. The 5-Unit Shortcut".
  - So are chapters named like a syllabus, such as "What is a Displacement Vector?" or "Fluid Flow in a Box".
  - The title gate in `CHANNEL_GROWTH_PLAYBOOK.md` §3 still applies.
- **B10. Endings that recap, or that open the real hook.** Example: V2.

The phrase bans in `CHANNEL_GROWTH_PLAYBOOK.md` §6 still apply.

## 5. The 30-second test (a gate before the narration is recorded)

1. **Run the linter** and fix every FAIL. Read every WARN.

   ```
   python3 courses/calculus_visual_intuition/tools/hook_lint.py projects/<slug>/script_source.py
   ```

   A plain `.txt` script works too; times are estimated at 140 words per minute (change with `--wpm`).
2. **Read the first 30 seconds aloud** and write down the answers:
   - What hard object is this about?
   - What belief breaks, or what impossible thing is shown?
   - What will the video prove?
   - Which is the first sentence a Class-12 student would find new? It must start by 0:15.
3. **Mark every sentence of the first 90 seconds** as Tier 0, 1 or 2.
   - Tier 0: instruments only, about 10 seconds in total.
   - Tier 1: 15 seconds at most, ending in a crack.
4. **Write down a good student's wrong answer** for every question in the first two minutes.
5. **Read the first and last lines together.** The last line must answer the first.
6. **After recording, run the linter again** on `audio/timing.json`, which has measured times.

Put the answers in the project's `analysis/RETENTION-PLAN.md`.

**About `hook_lint.py`.**
- It is a flagger, not a predictor. Its word lists were seeded from the five transcripts.
- On those five it agrees with the owner's verdicts:

  | Video | Linter verdict |
  |---|---|
  | V1 | FAIL |
  | V2 | FAIL |
  | V3 | WARN: no explicit promise |
  | V4 | PASS: 10 s of below-floor material, at the edge |
  | V6 | PASS |

  Run `hook_lint.py --calibrate` to reproduce this. Agreement on the data it was built from proves nothing about a new script.
- It cannot judge whether a question's answer is obvious, or whether familiar material is being taught or used. Steps 2–5 are the real gate.

## 6. Structure templates

**4–8 minutes, one claim.**

| Time | Beat |
|---|---|
| 0:00–0:15 | **Crack.** State the held rule fast, or show the impossible fact. Name the object. |
| 0:15–0:35 | **Stake.** Make the tempting wrong answer visible, and prove the question is real (B4's fix). V6 asks "So is the area infinite?" and then shows the 1 × 1 square. |
| 0:35–0:45 | **Promise**, or the stance plus a list of why-questions. |
| 0:45–1:15 | **First insight**, from a picture with numbers the viewer can check. |
| 1:15 to about 75 % | **Chapters.** Each ends on a harder case of the same object. Include one prediction checkpoint and numbers that converge. |
| about 75–85 % | **The viewer's objection.** Voice the smart objection and answer it. This is the late re-hook (V6's "+C"; Median's "why not just define 1 ÷ 0 = ∞?"). |
| 75–90 % | **Proof.** The one picture that compresses the argument proves the main result. |
| Last 10–15 % | **Close.** Resolve the first line. Add the honest footnote and the first-person line. Ask one forward question and one comment question. Sign off. |

**8–12 minutes, layered.** Use this only when the topic has at least three genuinely deeper sub-questions. It is the AVD experiment in `MEDIAN_TEARDOWN.md` §6.

| Time | Beat |
|---|---|
| 0:00–0:20 | **The familiar fact**, stated fast and not taught. |
| 0:10–0:40 | **The crack**, and proof that the question is real. |
| 0:30–1:00 | **Stance plus a promise list** of two to four why-questions. |
| 1:00–2:30 | **Make the familiar strange.** Either history of resistance, or the common explanations stated fairly and shown to fall short. Use it only to raise the stakes, never as a lecture. |
| 2:30 to about 80 % | **One layer per promised question**, each deeper and each opened with a plain cue ("This is the part textbooks skip."). Every layer ends with a visible result. |
| about 80–90 % | **The viewer's objection**, answered. |
| Last 60 s | **Back to the title question**, one quotable line, and a comment question. |

Both fit the eight beats of `RETENTION_PLAYBOOK.md`; they fix the beats' times for long videos.

## 7. Changes to the existing playbooks

- **`CHANNEL_GROWTH_PLAYBOOK.md` §5**, long outline, "first small case works (0:20–1:00)". The small case must be Tier 1 or Tier 2: a case the viewer cannot already do in their head. It is never Tier 0.
- **`RETENTION_PLAYBOOK.md` check 2**, "checkable micro-payoff". In the tank example the micro-payoff is the switch: the same 6 L appears as a rectangle. The 2 × 3 = 6 is only the instrument.
- **`RETENTION_PLAYBOOK.md` check 5**, "honest contrarian claim".
  - A contrarian first line is now adopted (A1); V3 shows it works.
  - The honesty clause stays: the ending must support the claim.
  - V3's "not really about area … Area is only the picture" passes, because the film goes on to say what the area is a picture of.
- **`AGENTS.md` §15**, "First 30 seconds", still applies. This file adds the floor test.
- **`CHANNEL_GROWTH_PLAYBOOK.md` §3–4**, title and thumbnail gates, amended from `MEDIAN_TEARDOWN.md`:
  - repeating the title on the thumbnail is now a test, not a ban;
  - thumbnail text is a small kicker plus a payload of up to 4 words or one equation;
  - the object must be on the cover;
  - every long video uses one series template.

## 8. Audit of our own recent films

**Newton v1, "The Moon Is Falling"** (built on the owner's recorded narration). Linter verdict: **FAIL**.

- **What passes:**
  - The first line is a Tier-2 question: "So why doesn't it hit us?"
  - The promise comes at 0:38.
  - A striking number arrives at 0:45: 1.4 mm.
- **What fails:**
  - B3: "Let's start smaller." at 0:06.
  - B4: "Which hits the floor first?" at 0:10. Class-11 students know the textbook answer.
  - A4: the two-ball demonstration (Tier 1, projectile independence) runs from 0:06 to 0:34, about 28 seconds.
  - B5 in spirit: the Moon calculation, which is the payoff the first line asks for, arrives only at 4:46–5:21.
- **Repair.**
  - "Let's start smaller." can be cut from the recording at word level (0:06–0:07).
  - Moving the promise and the 1.4 mm lines (h9–h11) up behind h1 needs care: h9's "it" refers to h8. The cleanest fix is one re-recorded bridging line in the owner's voice.
  - Nothing has been changed yet. The delivered renders stay as they are.

**The 22-minute Newton draft** (`script_long_draft.py`, never recorded). Linter verdict: **FAIL**.
- It opens on "A heavy book." and names nothing above the floor until about 2:20 (times estimated at 140 words per minute).
- It must be rewritten under these rules before anyone records it.

**42 Folds** (the logarithm film). Linter verdict: **FAIL**.

- **What passes:**
  - A prediction bet with a tempting wrong answer ("A thousand? A million?").
  - The answer at 0:28 and the promise at 0:43.
  - The doubling in the hook (0:04–0:10) is an instrument for the bet, not a lesson, so it passes.
- **What fails:**
  - A2: "logarithm" is first named at 0:38.
  - B1 and B6: from 0:51 to 1:20 the film teaches powers as repeated multiplication ("Two, times two, times two, is eight. We write it two to the power three") and then gives a three-part definition of a logarithm.
- **Repair:**
  - One new line naming the logarithm inside the bet, before 0:15.
  - Cut or compress the first 30 seconds of chapter 1.

## 9. What would change these rules

Each `POSTMORTEM.md` records:
- R30, R60 and AVD from Studio;
- the time of the first Tier-2 sentence;
- the seconds of Tier-0 material in the first minute;
- the `hook_lint.py` verdict.

Revisit these rules after the next three long videos.

- If a video that passes these rules still loses viewers before 0:30, the floor or the hook form is wrong, not just the execution.
- If a video that breaks a rule holds viewers, record which rule it broke and why it worked, then amend the rule here.

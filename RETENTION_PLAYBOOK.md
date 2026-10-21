# Retention playbook for new math videos

Read this before scripting every new NeutronandNumbers video, then complete the project's `analysis/RETENTION-PLAN.md` before detailed visual scoring or rendering. For evidence and limitations, see the [benchmark audit](../retention-audit-2026-09-26/RETENTION-AUDIT.md) and the [channel's highest-view video case study](../retention-audit-2026-09-26/BEST-VIDEO-CASE-STUDY.md). This is a production hypothesis set, **not** a guarantee of retention, a fixed re-hook clock, or a substitute for YouTube Studio data.

## Governing test

At each opening transition, ask: **Does the viewer still know what question is open, what object or quantity is being followed, and what visible result would answer it?** The first visible result should be a checkable local proof, not the formal name of the tool that will eventually prove it.

The channel's integral outlier shows a productive representation change: a tank fills at 2 L/min for 3 min, then a graph rectangle represents the **same 6 L**. The matrix opening shows the risk of a representation change without an immediate bridge: a spatial transformation gives way to scouts and bottles before the first spatial consequence is resolved. Preserve the **mathematical invariant** across handoffs; literal reuse of the same pixels is not required.

## Opening contract for normal-length videos

Plan the eight beats—Hook → Promise → Minimum Setup → First Micro-Payoff → Complication/Re-hook → Main Payoff → Conceptual Reinterpretation → Next-Video Bridge—but allow beats to overlap, recur, or change order when a visible proof supports it. Record every divergence and why it helps this particular explanation. High-view benchmark videos frequently preview payoff before setup or omit an early micro-payoff; public views cannot tell us which opening retained viewers.

Before production, make a 0:00–0:45 table in `analysis/RETENTION-PLAN.md` showing, for each 3–10-second interval: title/thumbnail promise, open viewer question, visible object or measured quantity, action, exact evidence delivered, and setup cost. Include the first micro-payoff time and the next question it creates. Mark each handoff from physical object → graph → equation or analogy → mechanism with a **handoff invariant**: the shared quantity, units, value, geometry or causal relationship, and the exact moment it becomes visible in the destination representation.

Apply these checks:

1. **Title-to-frame match:** the first substantive frame must visibly concern the title's mathematical object or a plainly connected measured example. A muted first-12-second review should expose the unresolved question. A numerical time target is an experiment, not a universal rule.
2. **Checkable micro-payoff:** show one small result that a viewer can verify before general notation or a long analogy. For the integral outlier this was 2 L/min × 3 min = 6 L, then the same 6 L as a rectangle. A verbal answer or formula name alone does not qualify.
3. **Setup budget:** count every new noun, symbol, unit, cast member, axis and rule before the first micro-payoff. Remove or postpone anything not needed for that result. Test the next three normal-length videos with no more than eight seconds of pre-payoff setup before 0:30 where the subject allows; document exceptions.
4. **Continuity over decoration:** color coding and motion must clarify *which two states are compared*. If a viewer needs to infer the legend, add one local label or redundant shape cue despite the minimal-text convention.
5. **Honest contrarian claim:** compare the hook sentence with the final proof. Challenge an incomplete belief without contradicting a true statement used later. “Area is the picture of accumulation, with units set by the axes” is safer than “integrals are not really about area.”
6. **Earned re-hook:** after each local answer, alter one constraint of the same object and make a new falsifiable prediction. Do not insert a generic animation or question on a fixed clock.
7. **Payoff breathing room:** list the dependency steps in the hardest claim, especially the ending. Allocate a distinct visual action and reading hold for each. If the final result needs more steps than the remaining time supports, simplify the thesis or move the result to a later video.

## Pre-render cold-read gate

Show the opening silently at phone size to a person unfamiliar with the script, or run a structured self-review when no tester is available. Ask what the video will prove, which quantity survives each representation handoff, and what the first demonstrated result was. A title card, visual activity, or polished movement does not pass if these cannot be answered. Inspect frames at 0, 5, 10, 15, 20, 25, 30, 37 and 45 seconds, plus every semantic transition.

## Post-publication learning loop

In `POSTMORTEM.md`, record R15, R30, R60, AVD and average percentage viewed from YouTube Studio when available, plus the full curve's largest dips/spikes, traffic source mix, new/returning split, video length, title/thumbnail, and observation window. Compare like-length videos and like traffic segments. Evaluate conditional survival R30/R15 and R60/R30 to locate the weak interval. Note which planned handoff or re-hook coincided with each change, while separating correlation from cause. Public views and comments can suggest hypotheses but cannot replace private retention data. If Studio data are missing, mark the conclusion **unverified** and keep the planned test alive.

## Initial three-video experiment

The [audit](../retention-audit-2026-09-26/RETENTION-AUDIT.md) defines three sequential hypotheses: title-object/result by 0:08–0:12; setup capped at eight seconds and first proof by 0:25; and a same-object harder test by 0:28–0:55. Their 5-point conditional-retention and 10% AVD targets are editorial decision thresholds, not forecast effect sizes. Use matched traffic and length baselines, and revise after the first Studio curves are available. Shorts should apply the same causal continuity test over their own duration; do not force 30-second thresholds onto a shorter film.

## Uphill-race production lesson — 2026-09-28

[Uphill race](../uphill_race/analysis/RETENTION-PLAN.md) implements a same-endpoint bet, a first measured result at 10.3 seconds, and a harder competing path with its result at 26.7 seconds. The formal time ledger begins at 36.8 seconds. These are **implemented experiments, not audience-validated wins**; update the linked postmortem with Studio measurements before promoting them to proven channel preferences.

For future supplied narration, independently check every spoken numerical result against the model before scoring visuals; preserve the original audio and document any reversible repair. For reused visual scenes, audit inherited labels at the caller's first and final semantic states: a clean child scene can overlap a new parent label. Require one visible owner per label zone and include actual late synthesis frames in the final-master contact review. Cap exported captions at the next phrase onset so ASR overlaps do not become double subtitles. Static stock inserts should receive restrained camera motion or a meaningful reconstruction handoff; verify actual frame differences and distinguish slow teaching motion from broad freeze-detector thresholds.

## Shorts hook rules: Thales data lesson, 2026-10-11

> **Shorts only.** Long videos follow `LONGFORM_PLAYBOOK.md` for pace, sound and on-screen text (owner decision, 2026-10-18). Shorts keep these rules; they are working.
> **Shorts v2 (2026-10-21):** look (midnight palette, Lexend), the safe-zone gate and the hook / B-roll / rehook / payoff outline are in `SHORTS_PLAYBOOK_V2.md`, which overrides these rules where they differ.

Thales scored 58% stayed-to-watch but ≈83% average viewed. The swipe happened in the first 1–2 s, not in the explanation. Every Short now follows these rules:

1. **Tension in the first three spoken words.** Give the claim or contradiction first ("Three right angles." / "Five angles. Five spots."); instructions come after.
2. **Plain-words claim on frame 0.** Use big type ("5 spots. 1 angle.") and no notation such as ∠P.
3. **The object fills the frame.** Use thick strokes and one bright accent colour, readable at thumbnail size.
4. **Motion and a sound hit on frame 0.** No fade-in from empty.
5. **Loop ending.** The last line runs into the first line, and the last frame matches frame 0.
6. **Keep the body.** Proof pacing that holds ≈80% average viewed is working; don't shorten it to fix a hook problem.

### Evidence update, 2026-10-13

The triangle Short's contradiction hook reached 64.5% stayed-to-watch versus Thales at 54–58%. Average viewed is ≈81–83% on both, so the body is fine.

Combine the two winning ingredients:

- **Topic:** a rule students already use. Thales converts at 4.8 subscribers per 1,000 views.
- **Hook:** a contradiction ("look different → identical", "three right angles"). It should reach a **visible checkable payoff by about 2.5 s**, not just a claim.

The first build to apply this is the inscribed angle v2 hook: the five angles stack into one by 2.7 s.

Still unknown: what the channel's 95% Shorts do in their first second. Get their first frames from the owner.

### Owner review lesson: BPT v1 rejected, 2026-10-14

A Short can follow the hook rules and still break the house formula. BPT v1 was rejected before upload because it was:

- A small figure with five letters (A–E).
- An abstract ratio payoff in small type.
- A four-step proof.
- Vague headlines ("the key move").

The formula of the Shorts with real data (Thales, triangle 270°):

1. **One big object** fills the frame. Avoid letters unless they're spoken.
2. **The payoff is seen, not read.** Things land, match, tile or stamp. Numbers appear only as big headline readouts (`90°+90°+90°=270°`, `60% = 60%`, `3:2 = 3:2`).
3. **Rhythmic stamps on counted words.** Measure the real word onsets from the narration audio (`audio/word_onsets.json`); don't use character-proportional estimates for counted words.
4. **One-move proof** (one extra line, one tiling, one slide), then count or read the result.
5. **Serif MathTex headlines in the house style.** The Inter-bold headlines in the inscribed and Varignon Shorts are untested; keep them only if their data beats Thales and the triangle.

## Fact-check lesson: the same-area Short (2026-10-14)

- **Check the current rationalised NCERT book before saying "your class N book".** The 2023-24 Class 9 book has 12 chapters. It dropped "Areas of Parallelograms and Triangles", "Constructions" and "Probability".
- For dropped topics, keep the classroom-rule lock-in, but anchor it to a rule that every syllabus still teaches. For example: "Every math book says base times height."
- The same rule applies to the Viviani v2 rework: no "class nine book" line.

## Evidence update 2026-10-17: three Shorts, one pattern

| Short | Views | Stayed to watch | Average viewed | Subs per 1,000 engaged |
|---|---|---|---|---|
| Thales "always 90°" (named school rule, circles) | 120K | 51% | 83% | **9.3** |
| Triangle "three right angles" (impossible claim, curiosity) | 41.9K | **62.2%** | 83% | 4.9 |
| Inscribed angle v2 ("look different → identical") | 25.4K | 51% | **87%** | 7.0 |

1. **The body works everywhere.** 83–87% average viewed on all three. Don't touch proof pacing.
2. **Every loss is in the first second.** Stayed to watch drifts down about 3 points per doubling of reach, but the gap between Shorts is the hook.
3. **Only the impossible claim hooks.** It must break a rule the viewer already knows ("three right angles" against 180°). "These look different, they're the same" is a weak contradiction and scored the worst. Replace hook rule 2's "contradiction" with: **an impossible claim against a known rule, proved visibly by about 3 s**.
4. **Named school rules convert; circle theorems convert best.** Thales converts at 9.3 subscribers per 1,000 engaged, the inscribed angle at 7.0 even with a weak hook, and the curiosity triangle at 4.9. Subscribers came for "why the rules from school are true", mostly circles.
5. **Winning formula for the next Shorts:** a circle (or named) school rule × an impossible-claim hook × the existing body.
6. **Risk in the queue.**
   - BPT v2 opens with "Same marks?" and same-area opens with "Same area?". Both use the "same" pattern that scored worst.
   - Re-cut their first 3 s with impossible claims before posting, or post and watch stayed-to-watch at 48 h.

## Owner tactics for long videos (2026-10-17, from the channel owner)

Pace, sound effects, music and on-screen text density for long videos are set in `LONGFORM_PLAYBOOK.md`, separate from the Shorts rules.

These are hypotheses to test against Studio retention curves. The baseline is "7 Geometry Rules That Never Break".

1. **Hook = explain, then twist, under 10 s.**
   - Open by visually *explaining* one thing about the topic, so the viewer gets a quick "aha" (for example, a can is a rolled-up rectangle: the label unrolls flat).
   - Then the topic object drops into the same picture and fails.
   - Then a *harder* question lands (for example, "Both are round. What is the ball doing that a can never does?").
   - Never open on a formula or a theorem name. A grade-8 formula in the hook gives viewers an exit.
2. **The title, thumbnail and hook ask the same question.**
3. **Known school math is a 2–3 s reminder.** It lands on the object ("Around, times height. You know this one."). It is never a lesson.
4. **One mid-video tease, board-creator style.**
   - Introduce a second, familiar problem mid-explanation and give a glimpse of the method: "bend one way, and the other way locks straight".
   - Give a time anchor: "we'll come back to it right after the ball". Pay it off 60–80% of the way in.
   - The glimpse is what keeps viewers who already know the problem.
   - Use at most two open loops: the title question and the tease.
   - Avoid banned bait such as "No one told you".
5. **Less "AI-made" feel.**
   - Predict, then test, then surprise.
   - One honest first-person misstep.
   - Drawings appear at the moment they are explained.
   - Pauses before reveals.
   - A conversational rhythm rather than a list rhythm.
6. **Channel motto: making complex simple.** Name the deep idea (for example, Gauss's "remarkable theorem") only after the viewer has seen it work.
7. **The hook question and the aha are clear, and match the thumbnail (owner rule, 2026-10-18; applies to every video, long or Short).**
   - Write each thumbnail's promise in one plain sentence ("this corner is always 90°", "a triangle with 270°").
   - The hook must ask, or visibly show, that same promise in the first ~10 s. A thumbnail promise first seen near the end is a broken promise for everyone who clicked that thumbnail.
   - The aha must be visible with the sound off: one object, one change, and the result on screen in big plain type or as a picture, with one sentence of voice.
   - Gate: before rendering, list every thumbnail with the second its promise appears in the hook and the second its aha is shown and explained. Record the list in the project's `analysis/RETENTION-PLAN.md`.

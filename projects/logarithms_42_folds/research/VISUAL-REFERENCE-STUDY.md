# Reference style study — user-supplied logarithm explainer

**Purpose:** learn *how* a well-edited explainer turns narration into pictures, then build our own film with that grammar. This is a study of principles. Our film uses an original script, original characters, an original central metaphor, an original palette and original layouts. Nothing from the reference (frames, drawings, script text, layouts) is copied into this repository.

## Source and method

- **Source:** a user-supplied video-only stream of a Vietnamese logarithm explainer (YouTube `qdozt1oV-dY`): 1280×718, 60 fps, 10:29.5, no audio track. The narration content came from the transcript the user pasted. The transcript is not stored here.
- **Audio and sound design were not available** in the file, so sound effects were not studied. If the separate audio stream is supplied later, the same tools can measure SFX density and timing against visual events.
- **Tools** (run in the session scratchpad and not committed):
  - per-frame ffmpeg scene scores;
  - motion density, the mean absolute grey-level difference at 160×90, for every one of the 37,772 frames;
  - detection of still runs and of motion-burst onsets;
  - labelled contact sheets every 2 s across the whole film and every 0.5 s across the hook;
  - frame strips at 75–100 ms steps across three transitions;
  - k-means palette over saturated pixels, plus background and floor medians.

## Measured fingerprint

| Measure | Value |
|---|---|
| Hard cuts (scene score > 0.35) | **1** in 629.5 s (at 3:35) |
| Time with any visible motion | **36.7 %** (the frame is fully still 63 % of the time) |
| Response after a narration line starts | median **0.78 s** (p25 0.05 s, p75 2.97 s). The transcript has line-level timestamps, so this is approximate. |
| Motion burst length | median 0.07 s, p90 0.32 s: mostly pops and typed glyphs, few long moves |
| Mean frame luma | 5–11 out of 255 (near-black stage) |

| Chapter | Length | Moving | Beats / min | Median gap | Holds ≥ 1.4 s | Holds ≥ 3 s | Longest hold |
|---|---|---|---|---|---|---|---|
| Hook | 32 s | 72 % | 13.1 | 1.95 s | 1 | 0 | 2.2 s |
| Inverse question | 109 s | 20 % | 30.3 | 1.71 s | 26 | 3 | 3.6 s |
| Orders of magnitude | 81 s | 29 % | 28.1 | 1.43 s | 13 | 4 | 3.6 s |
| Multiplication to addition | 92 s | 33 % | 34.6 | 1.55 s | 14 | 1 | 3.7 s |
| Log scales | 130 s | 51 % | 15.2 | 2.53 s | 14 | 4 | 5.8 s |
| e and ln | 159 s | 28 % | 26.4 | 1.75 s | 24 | 9 | 6.4 s |

- **Palette:**
  - background `#010101`, rising to a floor glow of `#141414` at the bottom edge;
  - two actor colours, blue `#396791` and green `#3B8869`;
  - answer accent amber `#D8BA64`;
  - red `#A83F30` only for the subscribe button and the pH spectrum.
- **Chapter card:** about 3.25 s in total. The previous scene dims to about 25 % within 0.25 s while the card fades in, the card holds for about 2.5 s, it fades out over 0.5 s, and an actor walks into the new chapter.
- **Highlight ring:** draws on in about 0.2 s, holds about 0.6 s, then snaps off.
- **Counting tokens:** one appears every 0.3–0.4 s, on the counted word.
- **Answer reveal:** the "?" morphs into the answer in about 0.1 s with a glow.

## The grammar: why it works

1. **One continuous world.** There is almost no cutting. Every change is a camera move, a morph, a dissolve or an actor walking off, so the viewer never has to re-orient.
2. **Actors live inside the diagram.** Two stick figures act the hook out as a silent mini-film. They come back at conceptual pivots (log of 1, negative logs, ln, pH, perception) and as comic punctuation.
3. **Symbols are physical props.** Actors carry numbers in, climb the title word, insert a minus sign, and send zeros tumbling. Abstract symbols gain weight and cause and effect.
4. **One visual beat per phrase.** In explanation chapters a new beat lands every 1.4–1.8 s (26–35 per minute). Text appears as it is spoken.
5. **Readable stillness.** The rhythm is pop, read, pop. Results are left to sit while the voice explains them.
6. **Ruthless minimalism.**
   - Thin white line art on black.
   - One geometric sans for both prose and math.
   - A tiny letter-spaced grey eyebrow names the current operation ("exponent", "logarithm", "integer part", "rule of 72").
7. **Colour has jobs.** White is content, grey is context, amber is the answer, and the actor colours identify who is acting.
8. **One recurring motif carries every multiplication.**
   - Hop arcs labelled ×2, ×10, ×32 and ×1000 appear on number lines, magnitude ladders, seismographs and pH bars.
   - The same diagram, with its arrow reversed, distinguishes exponent from logarithm.
9. **Focus by dimming.** When a part is named, everything else drops to about 25 %, and a brace or curved leader ties the token to the diagram.
10. **Ledgers accumulate.** New rows arrive bright while older rows dim. The general rule stays pinned, small, at the top while a worked example plays in the centre.
11. **Highlight grammar.** A drawn ring, a soft spotlight disc behind a label, and a "?" that morphs into the answer.
12. **Real objects in line art,** for example a bank, an animal, a speaker, a barbell, coin stacks, bacteria and a seismograph strip. One archival portrait acts as an authenticity anchor.
13. **Data-viz restraint.** Thin lines, a legend, step functions converging to a smooth curve, and a dashed limit line.
14. **Gags reset attention** about every 60–90 s.
15. **Bookend.** The ending returns to the opening scene and closes the loop.

## Where it is weak (our opportunities)

- **Audio hook:**
  - It opens on a scenario question with no bet and low stakes.
  - The answer is stated at 0:13, but the explanation is deferred to 9:38.
  - The finance framing narrows the audience.
- **Inert holds.**
  - There are holds of up to 6.4 s, and 26 holds of 1.4 s or more in one chapter alone.
  - Our system's rule 18 allows no identical composition beyond 1.4 s, and needs closed motion cycles on holds.
- **Chapter cards** cost about 16 s with no information.
- **Latency.** Beats land about 0.8 s after the phrase. We lock to forced-aligned word onsets (±0.1 s).
- **Learning gaps:**
  - no change of base, and no way to estimate a logarithm mentally;
  - log tables but no slide rule, which is the most physical demonstration of × → +;
  - the earthquake ×32 is asserted rather than shown;
  - perception is shown with one example, not as the general ratio idea (octaves);
  - the rule of 72 is justified as "69.3 nudged up" without checking its accuracy;
  - there are no prediction moments for the viewer.
- **Colour does not encode role:** base, target and count are all white.

## What we will not copy

Their script and its order of examples, the bank and 8 % framing, the blue and green stick-figure actors, the black stage, the brick and ×2-tile metaphor, the hop-arc motif, their chapter-card design, the subscribe-button gag, and the portrait layout.

We keep the **principles**: one continuous world, actors as prop-handlers, beat cadence, focus by dimming, motif reuse and a bookend. Our own surface is defined in `../design/ART-DIRECTION-BRIEF.md`.

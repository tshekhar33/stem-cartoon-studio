# Production QA checklist

## Planning gates

- [ ] Project brief is locked.
- [ ] Recording facts and word timings are documented.
- [ ] Fact check is complete.
- [ ] Reference study records principles rather than copied expression.
- [ ] Word-level semantic visual coverage is 100%.
- [ ] Every causal claim is demonstrated physically, geometrically, or through
      a visible measurement; changing text alone does not count.
- [ ] Hook visibly establishes subject, stakes, experiment, and open question.
- [ ] `analysis/RETENTION-PLAN.md` maps the opening at 3–10-second resolution,
      identifies the first checkable micro-payoff, and explains every
      first-minute representation handoff with a visible invariant.
- [ ] The title/thumbnail object or a plainly connected measured example is
      legible in the opening at phone size; the first result answers its setup.
- [ ] The hook's contrarian wording remains mathematically true after the
      final proof.
- [ ] The hardest payoff, including the ending, has a distinct visual action
      and reading hold for every necessary inference.
- [ ] Every spoken equation term has a reveal/highlight/leader target.
- [ ] Object lifecycle is complete.
- [ ] Captions and highlights are mapped as dependents of their referents.
- [ ] Every figure, explanation, equation, and annotation has one layout owner.
- [ ] Physical start/end/zero/full markers are geometry-derived.
- [ ] Visual system and limiting-state invariants are documented.
- [ ] Resolved high-risk keyframes use production-identical constructors.

## Proof

- [ ] Source compiles or type-checks.
- [ ] Complete half-resolution proof rendered.
- [ ] Whole-video contact sheet inspected.
- [ ] Transcript-derived onset/midpoint/exit audit inspected.
- [ ] Targeted start/mid/resolved/extreme frames inspected.
- [ ] Equation-token onset frames inspected.
- [ ] Physical-marker extreme frames inspected.
- [ ] High-risk frames inspected at final resolution.
- [ ] Teaching-flow watch completed.
- [ ] Silent phone-size cold-read completed for the opening and every new
      representation; unresolved question and carried quantity remain clear.
- [ ] Layout/color-only watch completed.

## Freeze-frame inspection

- [ ] No text-text overlap.
- [ ] No text-geometry overlap.
- [ ] No card-geometry overlap.
- [ ] No clipping.
- [ ] No essential evidence in the bottom band.
- [ ] Figure and explanation share one viewing zone.
- [ ] Explanatory text stays inside its owning card or zone.
- [ ] The currently spoken equation term is locally identifiable.
- [ ] No complete formula appears before its dependencies are introduced.
- [ ] Comparison lines remain distinguishable.
- [ ] Limiting geometry remains visible.
- [ ] No obsolete objects remain.
- [ ] No caption or highlight survives a change to its referent's semantic
      state.
- [ ] No empty explanatory container remains.
- [ ] No unsafe transform artifact appears.
- [ ] Focus boxes, rings, underlines, and spotlights never travel through an
      unrelated owner; old focus exits before new focus enters.
- [ ] Outgoing and incoming text owners do not share a layout zone at
      transition onset, 25%, 50%, 75%, or resolution.
- [ ] The project equation-count limit passes at transition onset, midpoint,
      and resolved frames—not only in static keyframes.
- [ ] Symbols, signs, units, and numbers are correct.
- [ ] One dominant focus is clear.
- [ ] Resolved frames have adequate reading holds.
- [ ] Every resolved hold longer than 0.75 seconds has perceptible object-local
      closed motion; atmospheric motion alone does not qualify.
- [ ] The calibrated full-film audit reports no identical composition longer
      than 1.4 seconds.

## Final master

- [ ] Correct dimensions and frame rate.
- [ ] Correct codec and pixel format.
- [ ] AAC 48 kHz stereo unless otherwise specified.
- [ ] Fast start enabled.
- [ ] Duration verified.
- [ ] Full video/audio decode passed.
- [ ] Freeze and black detection were rerun on the muxed upload master.
- [ ] Whole-video contact sheet regenerated from the muxed upload master.
- [ ] Targeted audit regenerated from the muxed upload master.
- [ ] Loudness and true peak verified.
- [ ] Captions end correctly.
- [ ] Cover inspected.
- [ ] Upload master, proof, captions, cover, editable source, audit, and QA
      report all exist.

## Quality score

| Category | Weight | Score |
|---|---:|---:|
| Accuracy | 20 |  |
| Word-level visual coverage | 20 |  |
| Attention and hierarchy | 15 |  |
| Layout and readability | 15 |  |
| Motion and object permanence | 10 |  |
| Color and accessibility | 10 |  |
| Sync and audio | 5 |  |
| Technical delivery | 5 |  |
| **Total** | **100** |  |

Minimum final-render score: 90/100 with no blocking defect.

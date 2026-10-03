# Postmortem (production, before publication)

YouTube Studio data (R15/R30/R60, AVD, average percentage viewed) does not exist yet. Add it
here after publication, by traffic source, and compare it with `analysis/RETENTION-PLAN.md`.

## Defects found during production

| Defect | Root cause | Category | Gate that should catch it | Prevention now in place |
|---|---|---|---|---|
| Walkers, ripples, pendulum and wheel snapped slightly at every animation boundary | Manim starts every `play` at t = 0 with `last_t = 0`, so the first frame of each play hands dt = 0 to updaters and dt-driven clocks lose one frame per play | Tooling | 8 | `Chapter.update_to_time` restores dt = 1/30 on every frame after the chapter's first; verified with a test scene |
| Readout digits invisible; pulses flashed white | `DecimalNumber` defaults to white; `Indicate` without a colour flashes the mobject's reported colour, which is #FFFFFF for MathTex groups and #000000 for Text | Colour | 6 | Every number gets an explicit colour; `pulse()` without a colour is a pure scale pulse |
| Moving labels lagged behind their targets while fading in | `FadeIn` suspends the faded mobject's updaters | Motion | 9 | Labels that move during a fade are faded through an opacity tracker inside their updater |
| Cues fired on the wrong occurrence of a repeated phrase ("minus one.", "speed one,", "radius one.") and S11 failed to find cues that live in S10 | Phrase lookup searched from the chapter start | Timing | 4 | Explicit `after=` windows on repeated phrases; the chapter clock logs any cue more than one frame late |
| At the 2:54 cut the downward arrow turned from solid black to dashed | `always_redraw` keeps the z-index of its first mobject; S07 created v↑ at 90°, where it is an invisible plain line with z = 0, so at 180° it hid under the arrow, while S08's rebuilt state drew it on top | Lifecycle | 9 | Every branch of `up_component` sets the same z; `qa_preview.py` now compares the busiest 8×8 block across every cut at full resolution (this cut measured 24 against about 3.5 around it; the whole-frame average had missed it) |
| Zoom tag claimed ×320; the inset is 133 times the drawn circle | The tag was typed from the inset's scale per unit radius, not divided by the drawn radius (2.4) | Fact | 2 | The tag is computed from the inset geometry (`zoom_tag`) |
| Three labels used "=" with the rounded 57.3 | Rounding treated as identity | Fact | 2 | "≈" wherever 57.3 or 1/57.3 stands for 180/π |
| The e^{iθ} label slid through the walker twice near the end | It moved radially from outside to inside the rim at the walker's own angle | Layout | 9 | The label stays 1.0 beyond the rim (clear of the head) and rests while the walker crosses the lower half |
| The voice was limited 3 dB harder than the true-peak target needed | An implicit mono-to-stereo upmix puts the voice 3 dB down in each channel after the limiter | Audio | 10 | The voice is duplicated at unity before limiting; gain reduction above 3 dB fell from 2.6% to 0.2% of speech windows |
| Linear loudness normalisation could not reach −16 LUFS | The recording peaks at −1.0 dBTP while measuring −22.5 LUFS | Audio | 1 | Static gain plus a look-ahead limiter at 192 kHz, gain refined until within 0.2 LU |
| 12 of the 13 emphasis moments on lines showed nothing (at the 13th the rim only changed colour), e.g. "Sine is your height", "speed one" | `Indicate` at scale 1.0 in the line's own colour is a no-op; on an `always_redraw` line the redrawn copies also drop the colour | Motion | 4 | `pulse(m, colour, 1.0)` is a stroke pulse (up to 1.9× the width, at most +8, there and back); every pulse was checked at its peak frame against the frame before it |

## What should produce comprehension and engagement (hypotheses, unverified)

- The viewer can reproduce the 57× result on their own calculator within 20 s.
- The same circle carries the whole argument, so each step adds one thing to a known picture.
- Two prediction moments (the calculator guess, the 180° test) give the viewer stakes.
- The 57 opened in the hook is visibly paid off at 3:12.

## Final benchmark metrics (proof)

- 9,436 frames = 314.533 s, exact; zero cue overruns across 239 phrase-locked cues.
- No freezes of 1 s or more, no black frames, no decode errors; all 11 cuts clean on both cut metrics.
- Mix −15.9 LUFS, −2.0 dBTP, LRA 3.8 LU.
- Self-assessed quality score 90/100 (see `proof/QA-REPORT-v1.md`); audience comprehension unverified.

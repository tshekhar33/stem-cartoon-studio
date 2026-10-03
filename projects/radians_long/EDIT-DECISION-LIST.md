# Edit decision list

Chapter boundaries sit in the silence between paragraphs, rounded once on the 30 fps master
clock (`src/chapter.py`). Each chapter opens on the exact frame the previous one closed on, then
retires what it no longer needs.

| Time | Chapter | Spoken purpose | Principal visual | Carried question/quantity | Entry state | Resolved state | Risk |
|---|---|---|---|---|---|---|---|
| 0:00.0–0:22.7 | S01 Hook | A calculator setting breaks a rule; viewer tries sin(0.01) in RAD then DEG and guesses | Calculator with DEG/RAD switch; both results; RAD vs DEG bars; d/dx sin x ≠ cos x | The factor 57 | Calculator, rule with ≠ | Both results, DEG bar 57.3× shorter | Hook must show a result within 15 s (result lands at 0:20) |
| 0:22.7–0:43.1 | S02 Stakes | The 57 decides whether sin′ = cos; 7 of 10 students miss it; physics depends on it; promise | RAD rule vs DEG rule with ÷57.3; 7-of-10 figures with source line; pendulum and wheel with their formulas | Why 57? | S01 end frame, fading | Both rules side by side | Study line must stay readable |
| 0:43.1–0:50.0 | S03 Small angle | In radians sin x ≈ x; why would a unit care? | Small wedge x on a circle, "sin x ≈ x ?", "rad or °?" | Why does the unit matter? | RAD rule | Wedge plus question | Short chapter (7 s) |
| 0:50.0–1:31.6 | S04 Circle | 360 is a choice; a radian is a distance; 1 rad ≈ 57.3°; 2π ≈ 6.28; a 0.01 walk | Unit circle and walker; counts cycling; arc = angle; rim marks 1–6; ×133 zoom inset with height and distance | θ = s | Wedge retired, circle kept | Inset: height 0.0099998 beside distance 0.01 | Inset is small on phones |
| 1:31.6–1:52.6 | S05 Coincide | Both are lengths, so they coincide; in degrees 0.01 is a count; why cosine everywhere? | Inset bars coincide; 0.01° = 1/100 of a slice; rule with "?" | Slope everywhere? | S04 inset state | Rule with question mark | Two representations of 0.01 at once |
| 1:52.6–2:35.4 | S06 Velocity | Speed one; velocity ⟂ radius; slope of sine = upward velocity; quarter-turn triangle; checks at 0 and 90° | Walker with t = s readout; velocity arrow, right-angle mark, dashed v↑; rotating radius triangle; cos labels | d/dθ sin θ = cos θ | Circle with walker | cos θ in the rule, ✓, checks | Densest proof; triangle rotation |
| 2:35.4–2:54.2 | S07 Test | Memory anchor; quick test at 180° | θ = s, \|v\| = 1; ring at 180°; "= ?" becomes −1; cos 180° = −1 ✓ | Viewer prediction | S06 checks state | −1 and its check | Prediction gap must be visible before the answer |
| 2:54.2–3:20.8 | S08 Degrees | Count in degrees: 1/360 turn ≈ 1/57.3 radius; height changes at cos/57; the 57 from the start; passenger π/180 | 360 ticks and the 1° slice; equation chain; ruler of 57.3 steps; calculator values recalled; passenger brace | Passenger π/180 | S07 end state | d/dx sin(x°) = (π/180)·cos(x°), "passenger" | 1° slice is thin |
| 3:20.8–3:33.9 | S09 Pile-up | Four slopes: back to sine in radians, shrunk below 10⁻⁷ in degrees | RAD chain to boxed sin x ✓; DEG chain with powers of π/180; result; flat "sine after four slopes" | Compounding passenger | Passenger equation | Both chains, number, flat wave | Two long chains on screen |
| 3:33.9–4:12.2 | S10 Pendulum | Physics rides on radians; 10° swing numbers; sin 10 = 10 absurdity; what 30° measures; where degrees fit; radians when angles change | Swinging pendulum with L, g, θ; T = 2π√(L/g); sin θ → θ; numbers; 30° wedge; compass, building, set square; spinning wheel with radian readout | When angles change | Pile-up retired | Wheel turning, θ readout | Many objects in sequence |
| 4:12.2–4:49.7 | S11 Synthesis | The whole argument on one circle | Radius bent into 1 rad; walker; mini zoom; rows θ = s ⇒ dθ/dt = 1, sin x ≈ x, d/dx sin x = cos x, 1° ≈ 1/57.3 radius → passenger = π/180 | Everything | Wheel from S10 | Four-row summary beside the circle | Summary density |
| 4:49.7–5:14.5 | S12 Passenger | Only the radian has passenger 1; derivatives measure change per step; e^{iθ} walks at speed one; i^i | DEG π/180 vs RAD 1; Δθ = Δs steps; complex plane, e^{iθ} walker with i e^{iθ} arrow; e^{iπ/2} = i; i^i | Link to the i^i video | S11 summary | e^{iθ} = i at the top, i^i | Last frame is the end screen's base |

## Transition grammar

- Create/write: equations fade in term by term on the spoken token; geometry is drawn (Create, GrowArrow).
- Transform: only between compatible shapes (radius to bent radius, radius triangle to velocity triangle); text is swapped by fade, never morphed.
- Move/path: the walker and every dependent (dot, sine segment, labels, arrows) are functions of one angle tracker.
- Indicate: scale pulses in the object's own colour; no default white flash. A line is
  emphasised by its stroke instead: up to 1.9 times as thick (at most 8 wider) and back.
- Dim/remove: retired objects fade out completely and are purged from the scene so nothing returns.
- Zoom/crop: zoom insets are separate frames with lens lines to the source point and a magnification tag computed from the geometry.

## Acceptance

- [x] Each chapter has one principal visual argument.
- [x] Chapter transitions occur at rhetorical turns or pauses (silence midpoints).
- [x] Every chapter ends on a readable resolved frame.
- [x] The final visual answers or extends the opening question (passenger 1 vs π/180, then e^{iθ}).
- [x] Each first-minute representation handoff visibly preserves its recorded value (the 57.3 measured on the calculator in S01 becomes the divisor in S02's degree rule and returns in S08; the circle persists from S03 on).

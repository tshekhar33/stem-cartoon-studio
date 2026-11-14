# Object lifecycle

Each chapter is rendered separately, so every object that crosses a cut is rebuilt by the next
chapter from the same constructor and state (`test_end_state()`, `zoom_end_state()`, `world()`),
and the boundary is audited frame by frame (`proof/QA-REPORT-v1.md`). Retired objects are faded
out and purged with their whole family (`Chapter.go`), so nothing can reappear.

| Object | Constructor | Enters | Exits | Slot and notes |
|---|---|---|---|---|
| Background phase ripples | `PhaseRipples(t)` | 0:00 | end | Full frame, behind everything; phase is a function of absolute time, so it is continuous across cuts |
| Calculator | `components` calculator | 0:00 (S01) | 0:23 (S02 opening) | Left half; mode switch and display are sub-objects |
| Rule d/dx sin x = cos x | `tex` rows | 0:00 | 4:50 in its last form | Top or right lane; carries ≠ (S01), RAD/DEG tags (S02), "?" (S05), cos θ and ✓ (S06–S07) |
| RAD/DEG bars, ÷57.3 | S01 | 0:20 | 0:23 | Right lane; the ÷57.3 moves into S02's degree rule |
| Study figures and source line | S02 | 0:29 | 0:33 | Centre; source line stays with the figures |
| Unit circle, horizontal axis, centre dot | `world()` | 0:43 | end | Circle centre (−3, −0.45), radius 2.4, never moves |
| Degree ticks (360) | `ticks()` | 0:53 | 5:05 | On the rim; dimmed when not the subject, bright in S08 and S11 |
| Walker (Delta), walker dot | `walker_group`, `dot_follow` | 1:03 | end | On the rim at the angle tracker; every dependent reads the same tracker |
| Walked arc, rim marks 1–6 | `arc_mob` | 1:03 | 1:31 | Rim |
| Zoom inset, lens, ×133 tag, height/distance bars | `ZoomInset`, `zoom_tag` | 1:17 | 1:43 | Right lane; lens lines from the start point; tag computed from the inset scale |
| Sine segment and label | `sine_seg`, `sine_label_updater` | 1:53 | 5:05 | Vertical from the axis to the walker |
| Velocity arrow, v↑ (dashed), right-angle mark | `velocity_arrow`, `up_component` | 2:02 | 2:54; again 4:36–4:42 and 5:09–end | Tangent at the walker; v↑ shares the arrow's z so it shows on top at 0° and 180° |
| Radius and velocity triangles | `rotated_triangle` | 2:13 | 2:24 | Rotates about the circle centre then moves to the walker |
| 180° ring and label | S07 | 2:43 | 2:55 | At P(π) |
| 1° slice and leader | `slice_parts()` | 2:57 | 3:21; again 4:46–4:50 | Rim at 0° |
| Degree equation chain, ruler | S08 | 2:58 | 3:07 | Right lane, chain aligned on "="; ruler below |
| Passenger equation and brace | `passenger_eq()` | 3:18 | 3:34 | Right lane, then the top of S09 |
| RAD/DEG derivative chains, result, flat wave | S09 | 3:24 | 3:34 | Full width rows |
| Pendulum (rod, bob, L, g, θ, 10°) | S10 | 3:35 | 4:00 | Left; θ(t) = amplitude·cos(2πt/period) with t accumulated from dt, period set so the swing peaks at +10° on "A ten degree swing" |
| 30° wedge, slices; compass, building, set square | S10 | 3:59 | 4:09 | Centre band |
| Spinning wheel and θ readout | `WheelAbs`, `wheel_readout` | 4:09 | 4:13 | Angle is a function of absolute time, so S10 and S11 agree at the cut |
| Bent radius, 1 rad wedge and label | S11 | 4:17 | 4:25 | Circle |
| Mini zoom inset | `mini_inset()` | 4:31 | 4:50 | Between circle and lane |
| Summary rows A–D | S11 | 4:23 | 5:00 | Right lane, fixed slots; row D becomes "passenger = π/180" |
| θ = s arc label, RAD/DEG passenger rows | S12 | 4:50 | 5:00 | Arc label outside the rim |
| Equal steps, Δθ = Δs | S12 | 5:00 | 5:05 | Rim and lane |
| Complex-plane axes, Re/Im, e^{iθ} label, i e^{iθ} arrow and label, final equations, i^i | S12 | 5:05 | end | e^{iθ} label sits 1.0 beyond the rim (clear of the walker's head); it rests while the walker crosses the lower half |

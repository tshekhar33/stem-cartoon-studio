# Reference study: Median, "Giải tích là gì?" ("What is calculus?")

The owner supplied this video on 1 Nov 2026 as a high-reach example to learn from. It is a 640×356, 30 fps download, 15:35 long. This file records what the video does, measured where possible. It also lists what we will *not* reuse, so our film is not a duplicate.

**Method.**
- Frames every 5 s with timecodes, plus full-frame-rate strips around every appearance of the stick figure.
- The figure was located automatically with a blue-pixel mask.
- Colours were sampled from stills, and loudness was measured with `ebur128`.
- No reference frames are committed; they stay in the session scratchpad (house rule).

**Limits.**
- No transcript was available: the vidIQ connector had 4 credits left and a transcript costs 5, and offline Vietnamese speech recognition is not installed. The narration's content below is therefore inferred from the on-screen text and the visual sequence.
- How the animation was made (mocap, rotoscoping, or a puppet rig) is inferred from the motion; we cannot see the tools.

## 1. Structure (timecodes measured)

| Time | Section | What happens on screen |
|---|---|---|
| 0:00–0:08 | Cold open | A small blue stick figure walks along a line. A glowing pen tip draws the line just ahead of him, and it curves upward into a hill. |
| 0:08–0:21 | | The hill steepens. His stride shortens and he leans into it. A horizontal reference line and an angle "?" appear. He stops on one point, and a soft spotlight blooms under his feet. |
| 0:22–0:23 | | A white right-triangle ruler slides in with a brief frame flash. He turns and runs off left, leaving the maths behind. |
| 0:24–0:40 | | Δx and Δy labels; "độ dốc = Δy/Δx" (slope). The triangle shrinks to the point: "độ dốc = ?/?". |
| 0:41–0:49 | | A year counter rewinds on a timeline: 2018 → 1925 → 1737 → 1678 → 1676, then "Gi…" types itself (Giải tích, calculus). |
| 0:50–1:00 | | A montage of dense, frightening formulas (limits, ε–δ, double integrals, series) drifting in depth. |
| 1:00–1:58 | Sponsor | Odoo (a TikTok Shop connector), in a light-mode UI style. |
| 2:00–4:00 | Part 1 (slope) | Axes, y = x², and a secant from (1, 1) to (2, 4) with slope 3. A table of shrinking intervals gives slopes 3, 2.5, 2.1, 2.01, 2.001 → 2. |
| 4:00–5:30 | Part 2, "Nút thắt của câu chuyện" (the knot) | Secant → tangent. With Δx = 0 the slope is 0/0, "meaningless". A fan of lines rotates through the point. A split screen compares a slope of 2.2 at Δx with Δx = 0. |
| 5:30–7:45 | Part 3, "Giới hạn, nghệ thuật tiến gần" (limits, the art of approaching) | The word "giới hạn" / "limit", with the figure leaning on the last letter. (x² − 25)/(x − 5) at x = 5 gives 0/0; a table from 4.9 to 5.1 gives → 10; factoring gives x + 5 for x ≠ 5; a graph with a hole at (5, 10); 19th-century ε–δ bands in green and blue. |
| 7:45–10:15 | Part 4, "Đạo hàm, tốc độ thay đổi tức thời" (derivative, instantaneous rate of change) | A zoom inset (Δx → 0); the difference-quotient definition; f(x) = x² gives f′(x) = 2x, checked at 1, −1.1 and 0.9. Then the figure carries a ball along the parabola, which flattens into a ramp onto a rooftop. He drops it: s = 5t², 20 m at t = 2; average speeds 25, 20.5, 20.05, 20.005 → 20; v = s′ = 10t = 20 m/s. |
| 10:15–13:00 | Part 5, "Tích phân, cộng những mảnh rất mỏng" (integral, adding very thin pieces) | Area under x² from 0 to 1, "S = ?". The figure stands at x = 1, then walks back, planting partition posts; each lands with a vertical light flash. Rectangles: 4 give 0.47 (upper, overshoot in pink), 10 give 0.385, 100 give 0.338, 1000 give 0.3338 → 1/3. A split screen of derivative and integral; ∫ f(x) dx as "summa". Then v = 10t, whose area is 20 m: the same 20 m as the dropped ball. |
| 13:00–14:50 | Fundamental theorem | s = 5t² ↔ v = 10t, with arrows for derivative and integral. The area function S(x) and "S′(x) = ?". The figure pushes a green strip from x to x + Δx: ΔS ≈ f(x)Δx, so S′(x) = f(x). "Định lý cơ bản của giải tích"; ∫₀¹ x² dx = 1/3 via x³/3. |
| 14:50–15:15 | Close | Portraits of Newton and Leibniz; tangent and area side by side; the area pulses. |
| 15:15–15:35 | Credits | Thanks to channel members, then a name roll. |

**Shape.** The content runs about 13:20, excluding the sponsor and credits. Part cards ("PHẦN N" plus a title, centred on black) mark five parts. Every part ends on a number table that converges (→ 2, → 10, → 20, → 1/3). The two physics examples (the dropped ball, then v = 10t) tie the derivative and the integral to the *same* 20 m: one object seen from both sides.

**Against our rules.** It fits the layered template in `LONGFORM_RULES.md` §6:
- the familiar fact (slope) arrives fast;
- the crack (?/?) comes at 0:34;
- the stakes come from history (the timeline) and from fear (the formula montage);
- there are five layers;
- the figure walks back in for the payoffs.

It breaks B5 in one place: the word "calculus" appears only as a typed title at 0:47. The 0/0 crack is strong, though.

## 2. The stick figure

**Screen time.**
- The figure is on screen for about **110 s of 935 (12 %)**, in five scenes:
  - the cold open (0:01–0:23);
  - the limit word (5:35–5:44);
  - the falling ball (9:08–10:05);
  - the partition posts (10:40–10:48);
  - the strip push (13:29–13:41).
- The other blue detections (8:19, 11:46–11:57, 14:57) are blue maths, not the figure.
- The lesson: the character is spent on the moments that need a body. He is not a mascot standing beside every equation.

**Drawing.**

| Feature | Measurement |
|---|---|
| Colour | Steel blue `#2F6183` on black; the far arm and far leg are darker and greyer (a depth cue) |
| Head | A filled circle, diameter about **0.21–0.22 of figure height**, with a small dark mark that shows which way it faces |
| Body | One torso stroke and limbs of near-constant width, about 0.05 H; no hands or feet beyond slightly hooked ends |
| Edges | Soft, like a brush or a light blur |

These proportions are almost exactly ours (rig v2: head 0.19 H, limbs 0.047 H). **The gap is motion and finish, not proportion.**

**Motion: why it looks smooth and real.**
1. **Drawn on ones.** A one-second filmstrip of the run (0:22.6–0:23.6) shows **30 different poses in 30 frames** and no held frames.
2. **Biomechanical joint paths.** The detail suggests mocap or rotoscoping, though this is an inference:
   - the stance knee flexes on landing;
   - the heel peels before toe-off;
   - the swing foot travels low and back before it reaches forward;
   - arm swing comes with elbow bend;
   - the torso leans into the hill, and the stride shortens as the slope steepens.
3. **Real-time pacing.** Walks run at human speed, with no cartoon snap. Holds of 1–2 s keep a little sway, so the figure never freezes dead.
4. **He touches the maths.** He stands on the point (spotlight), leans on a word, carries the ball on the curve that becomes the ramp, plants posts (light flashes), and pushes the strip open.

## 3. The maths look

| Element | Measured or observed |
|---|---|
| Background | Pure black `#000000`, with a floor glow toward `#141414` at the bottom edge |
| Lines and labels | `#CCCCCC`, about 1–1.5 px at 360p; a small light sans for labels |
| Area fill | Grey `#323232`; the active piece is green (secant `#328F64`, area pieces `#194D2D` to a bright green) |
| Tangent | Steel blue `#3F6D8D` |
| Over-estimates | Pink; yellow ellipses mark answers |
| Camera | Long continuous takes with drift and push-ins, few hard cuts; picture-in-picture zoom insets and split screens |
| World–maths transforms | The parabola flattens into a ramp onto a rooftop; a pen tip draws the ground the figure walks on |
| Audio | −17.3 LUFS integrated, LRA 2.9 LU, sample peak **+0.4 dBFS** (over full scale) |

## 4. What he does better than our films so far

1. **Character motion.** His gait has stance-knee flex, heel–toe roll and real timing. Our rig v2 uses a symmetric sine foot lift, which looks floaty, and has no feet. The 42 Folds paper puppet was weaker still.
2. **Restraint.** About 12 % character time; the maths owns the screen.
3. **Maths becomes the set.** Curves turn into ground and ramps, so the maths and the story share one space.
4. **Converging tables, every part.**

## 5. Where we can beat him

1. **A world, not a void.** One railway story in our own palette (navy, cream, teal, yellow, coral, green). His film is white lines on black.
2. **A character with a job and an identity.** A loco pilot with a cap, which also gives a clear facing cue. His figure is a generic guide.
3. **Better motion than his.** Normative gait curves (hip, knee and ankle angles over the gait cycle) with foot locking, feet with heel–toe roll, tapered limbs, depth shading, subframe motion blur, and settle on stops. See `design/VISUAL-BIBLE.md` and rig v3.
4. **Original transforms.**
   - The track becomes the distance axis; kilometre posts become ticks.
   - The speed record unrolls as a tape that becomes the speed graph.
   - The pilot carries a lantern that *is* the "now" line in the fundamental theorem.
5. **Audio headroom.** True peak −1 dBTP or lower, not +0.4 dBFS.

## 6. What we will not reuse

These sequences belong to his film; ours uses none of them:
- the hill drawn by a pen tip, and the climb;
- the rewinding year counter;
- the formula-fear montage;
- y = x² with the secant table 3 → 2.001;
- (x² − 25)/(x − 5) and its hole at (5, 10);
- the ε–δ bands;
- the rooftop ball drop with s = 5t² and 20 m;
- the area under x² from 0 to 1 with 4 / 10 / 100 / 1000 rectangles → 1/3;
- the posts planted with light flashes;
- the strip push from x to x + Δx;
- the Newton and Leibniz portraits.

Shared, standard ideas are fair to use, but our objects, numbers, staging and wording are our own:
- slope as a ratio;
- secant becoming tangent;
- Riemann sums;
- the fundamental theorem.

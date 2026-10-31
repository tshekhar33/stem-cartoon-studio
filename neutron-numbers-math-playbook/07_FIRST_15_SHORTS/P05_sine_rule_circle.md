# P05: The Sine Rule Is Hiding in a Circle  (TRG-SINERULE) · one of the best 3

| Field | Value |
|---|---|
| Family | One Picture, Several Rules |
| Structure | S4 two formulas, one object (the sine rule + Thales + the inscribed angle) |
| Alignment | CCSS HSG-SRT.D.10, D.11 (Geometry, plus standards) · GCSE G22 (Higher only) · NCERT: none (sine rule not in Class 10) |
| Misconception evidence | Not a misconception Short. The gap is that the sine rule is memorised without meaning. Thurm 2025 [LS-122] found popular videos weak on conceptual meaning (B) |
| Estimated length | 48 s (124 words) |
| Experiment arms | E1: reveal arm |
| Series value | Same object as the channel's Thales Short (9.3 subs per 1K engaged, the best on record) and the inscribed-angle Short: the "same-object follow-up" rule (`08` §5) |

## Hooks

| # | Type | Frame 0 / first line | Scores | Total |
|---|---|---|---|---|
| 1 | H6 two-for-one | Triangle ABC inscribed in a circle (BLUE), vertex A already sliding; kicker "GCSE HIGHER · SINE RULE", headline "Hiding in a circle". "The sine rule is hiding in this circle." | 2-1-2-2-2-2-2 | **13** |
| 2 | H2 instruction with stakes | "Slide this corner. The angle never changes." | 2-2-1-2-2-1-2 | 12 |
| 3 | H3 rule, then exception | "You learned a over sine A. Here's where it comes from." | 1-1-2-2-1-2-1 | 10 |

**Selected: hook 1.**
- The level tag (GCSE Higher) is on frame 0, which respects expertise reversal (LS §8).
- "Hiding" promises a visual discovery the Short delivers.
- Hook 2 is kept as the E2 alternative.

## Script

> The sine rule is hiding in this circle.
> Any triangle fits inside exactly one circle. Call its radius R.
> Now slide this corner along the circle. The triangle changes, but the angle at the corner stays the same. That's the inscribed angle rule.
> Keep sliding, until this side is a diameter.
> Now it's a diameter, so the angle here is ninety degrees. Thales.
> In a right triangle, opposite over hypotenuse is sine. So a, over two R, is sine A.
> Which means a over sine A is two R. And the same works at every corner.
> Obtuse corners too: they give the same sine.
> So a over sine A, b over sine B, c over sine C: all equal the diameter.
> Follow, and remember.

## Storyboard (frame-level plan in `best3/P05_sine_rule/production_pack.md`)

| t (s) | Beat | On screen | Motion | Narration | Cue |
|---|---|---|---|---|---|
| 0.0–2.4 | Visual question | Circle R = 2.6 u, triangle ABC (B, C fixed; A on the major arc). Headline | A drifts along the arc from t = 0 | "The sine rule… circle." | none |
| 2.4–6.6 | Experiment setup | Radius R drawn from the centre O (TEAL), label "R" | | "Any triangle… radius R." | none |
| 6.6–15.8 | Experiment | Angle A arc (YELLOW) with a live readout "A = 52°" | A slides over a 100° range; the readout stays exactly 52°; ghost copies of earlier triangles at 0.15 opacity | "Now slide… inscribed angle rule." | tock when the readout is first seen to hold |
| 15.8–19.6 | Transformation | A heads toward A′, the point opposite B | The slide ends where BA′ passes through O | "Keep sliding… diameter." | none |
| 19.6–24.4 | Discovery 1 | Diameter BA′ = 2R (TEAL); right-angle mark at C | The right-angle mark draws | "Now it's a diameter… Thales." | chime |
| 24.4–31.6 | Explanation | Caption: "sin A = a / 2R" (a in BLUE on side BC) | Side BC pulses with the word "opposite"; the diameter with "hypotenuse" | "In a right triangle… sine A." | none |
| 31.6–38.4 | Discovery 2 | "a / sin A = 2R"; then the same construction flashes at B and at C (0.8 s each) | Two quick re-slides with other vertices | "Which means… every corner." | none |
| 38.4–41.2 | Edge case | An obtuse A on the minor arc; "sin(180° − A) = sin A" (MUTE caption) | A short slide onto the minor arc | "Obtuse corners too… same sine." | none |
| 41.2–46.4 | Payoff | "a/sin A = b/sin B = c/sin C = 2R" (2R in YELLOW) | The three ratios assemble | "So a over sine A… diameter." | reveal |
| 46.4–48.0 | Sign-off | Hold; A drifts slowly again | | "Follow, and remember." | |

## Visual mechanics

- All points are generated from the circle: A(t) = O + R·(cos t, sin t).
- The angle readout is computed from coordinates every frame, rounded to the nearest degree. It is constant because the angle is exactly constant: no visual lie.
- Ghost copies of the triangle show that the shape changed while the angle did not (residue, LS §15 rule 6).

## Verification record

| Layer | Result |
|---|---|
| 1 Statement | In any triangle ABC with circumradius R: a/sin A = b/sin B = c/sin C = 2R (the extended law of sines). Reference: GCSE G22 ("know and apply the sine rule"); CCSS G-SRT.D.10 ("prove the Laws of Sines and Cosines"). |
| 2 Proof | (1) Every triangle has a unique circumcircle. (2) The inscribed angle theorem: points on the same arc subtend the same angle at BC. (3) Choose A′ diametrically opposite B, on the same arc as A when A is acute. Then ∠BCA′ = 90° (Thales), and sin A = sin A′ = BC/BA′ = a/2R. (4) Obtuse A: A lies on the minor arc, and the inscribed angle from the major arc is 180° − A, with the same sine. (5) Right A: BC itself is a diameter, so a = 2R and sin A = 1. Visual classification: **proof**. Each step is a named theorem, and the slide is general (it starts from a random triangle). |
| 3 Visual correspondence | The live readout and the right-angle mark are computed. A′ is computed as −B relative to O. Check on the render: the readout must not flicker between two integers during the slide (exact constancy plus consistent rounding). |
| 4 Numeric | `verify_report.md` P05: 1,000 random triangles, max error below 1e−7; the slide keeps A within 1e−9; the end-of-slide right angle; the obtuse case. **PASS.** |
| 5 Edge cases | Obtuse A: handled on screen (38.4–41.2 s). Right A: mentioned in the pinned comment. Degenerate triangle: never shown, because A stays at least 10° from B and from C along the arc. A at B: excluded. |
| 6 Critical review | "Any triangle fits inside exactly one circle" is true (the circumcircle is unique) for non-degenerate triangles. "The same works at every corner" is true by symmetry, and the Short shows it twice. Pass. |
| **Verdict** | **PASS (script stage).** |

## Payoff and follow-up

- **Payoff:** students know *why* the ratios match, and get 2R as a bonus result.
- **Exam line (pinned comment):** "a = 7, A = 30°. Find the circumradius. (R = 7.)"
- **Follow-up:** TRG-COSINERULE ("Pythagoras for every triangle") as the next Short in the family; a callback to Thales in the description.

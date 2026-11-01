# Fact check

Checked with `tools/verify_geometry.py`: 14 of 14 checks pass, using the circle, chord, tangent and labels that `scene.py` draws.

| Claim (narration or screen) | Status |
|---|---|
| "This angle stays fifty degrees, even when its triangle collapses into a tangent." | True: every point P on the far arc sees chord TA at half the 100° arc, 50°. Checked at 4,000 positions up to 0.001° from T. As P reaches T, the ray from P to T turns into the tangent ray on A's side (checked at 1°, 0.1° and 0.01° from T), and the angle becomes the tangent-chord angle, also exactly 50°. The readout is measured from the drawn points every frame, not typed in |
| "It's the alternate segment theorem." | Standard name (GCSE): the angle between a tangent and a chord equals the angle in the alternate segment. Checked on 2,000 random chords and far-arc points (largest error 7.2 × 10⁻¹³ degrees) |
| "I hated it at school, until I saw why." | First-person line (channel voice) |
| "Draw the diameter from the touching point, and slide the point to its far end. Still fifty." | True: T' (the far end of the diameter) lies on the far arc, so it also sees 50° |
| "Thales says this corner is ninety." | True: in triangle T-A-T', T-T' is a diameter, so the angle at A is 90° (the Thales Short) |
| "And the tangent rule says the tangent meets the diameter at ninety too." | True: the tangent is perpendicular to the radius at T (the tangent Short), and the diameter runs along that radius |
| "So both fifty-degree angles are ninety, minus the same forty. They have to match." | True. At T, the chord splits the 90° between the tangent and the diameter into 50° + 40°. In triangle T-A-T', the angles are 90° (A) + 40° (T) + 50° (T'), so the far corner is 90° − 40° as well. Classification: **proof**. It uses Thales, the tangent rule, and the fact that all points on the far arc see the chord at the same angle (the inscribed angle theorem, shown in the hook) |
| "One catch. On the near side, the angle is one thirty. That's why it's the opposite segment." | True: every point on the near arc sees chord TA at 180° − 50° = 130° (checked at 1,000 positions). The scene draws the obtuse wedge at Q (320°) and puts 130° in the headline; a label would not fit inside the thin near triangle |
| Layout | The moving point and its readout stay inside the safe box x −3.95…3.15, y −1.75…4.05 on every path (hook, the climb back during the name, the far end, the opposite segment, the loop). The 50° and 40° labels at T do not overlap; the 40° label clears the diameter and sits above the chord; the yellow right-angle square fits inside the ring-shaped angle marks. The circle and the tangent are inside the box |
| Curriculum | Description only: atlas concept GEO-CIR-ALTSEG, marked UK-specific: GCSE G10 (circle theorems, Higher). The atlas has no CCSS or NCERT row for it. The atlas's misconception, "matching the angle to the wrong segment", is the one the near-side beat (130°) addresses |

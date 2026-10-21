# Fact check: Why sin Turns Into cos

| Line | Claim | Check | Verdict |
|---|---|---|---|
| h1 | The speed of this shadow (the height) is the other shadow (the floor position) | Point P(t) = (R cos t, R sin t) at one radian per second. The wall shadow is R sin t, and its speed is d/dt (R sin t) = R cos t, which is the floor shadow's position measured from the centre | True (angles in radians, unit angular speed) |
| l1 | That's why the derivative of sine is cosine | d/dx sin x = cos x, with x in radians | True |
| b1 | On a Ferris wheel, your height is the sine | Height above the axle = R sin t. With R as the unit, that is sin t | True (measured from the axle, in units of the radius) |
| k1 | Your speed points along the wheel, at a right angle to the spoke | Velocity of uniform circular motion is tangent to the circle, perpendicular to the radius: P'(t) · P(t) = 0 | True |
| k2 | Turn the spoke a quarter turn and you get the speed arrow | P'(t) = R(−sin t, cos t) is P(t) rotated by +90°; at one radian per second it has the same length R | True (unit angular speed) |
| r2 | At the very top your height stops changing, and the floor shadow is at zero | At t = 90°, P'(t) = (−R, 0): no vertical part; floor position R cos 90° = 0 | True |
| p1 | The arrow's upward part is the floor shadow, turned a quarter turn | Vertical part of P'(t) = R cos t = horizontal position of P | True |
| p2 | The speed of sine is cosine, every time | Holds for all t | True |

On screen:
- "d/dx sin x = cos x" is set in the brand typeface as a stacked fraction.
- The live graph draws sin t (yellow) and its slope cos t (blue) over one lap at a time.

Honest limits:
- The match needs angles in radians. In degrees, d/dx sin x = (π/180) cos x.
- The narration avoids degrees for the derivative. The only degree label is the right angle, "90° to the spoke".

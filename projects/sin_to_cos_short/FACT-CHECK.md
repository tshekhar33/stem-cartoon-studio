# Fact check: Why sin Turns Into cos (v2 script, 2026-10-24)

The v1 script ("The speed of this shadow is the other shadow") is kept in git history and in `output/upload-master.sha256` (v1 master hash).

| Line | Claim | Check | Verdict |
|---|---|---|---|
| h1 | The steepness of a sine wave is a cosine wave | The slope of y = sin x is d/dx sin x = cos x, with x in radians | True |
| l1 | That's no coincidence. The reason is a circle | sin and cos are the height and the horizontal position of a point on the unit circle; the derivation below uses only the circle | True (framing) |
| c1 | A sine wave is just the height of a point going round and round | A point at angle t on the unit circle is (cos t, sin t); its height over time traces y = sin t | True (unit radius, one radian per second) |
| c2 | Its motion always points a quarter turn away from the spoke | Velocity P'(t) = (−sin t, cos t) is P(t) rotated by +90°: tangent to the circle, at a right angle to the radius | True |
| r1–r2 | At the very top it is rising at speed zero; it is moving sideways; that is why the wave is flat at its peak | At t = π/2, P'(t) = (−1, 0): no vertical part. The slope of sin x at x = π/2 is cos(π/2) = 0 | True |
| p1 | Turn the triangle a quarter turn: its flat side stands up, and that is exactly how fast the height grows | The triangle has spoke P(t), height sin t, base cos t. Turned +90°, the spoke becomes P'(t) (same length, since the angular speed is one radian per second) and the base becomes a vertical side of length cos t, which is the vertical part of P'(t) = d/dt (sin t) | True (unit angular speed) |
| p2 | The flat side is the cosine. So the steepness of sine is cosine. Always | The base of the triangle is cos t; this holds for every t | True |

On screen:
- **Two waves (hook and payoff).** Yellow y = sin t; blue y = cos t, drawn by the ski's steepness. Both use one radius per radian vertically. The screen's horizontal axis is stretched (0.70 units per radian), so the blue curve is the slope in math units, not the slope of the drawn yellow curve in screen units. The shapes and the zero crossings match exactly.
- **The fed wave (4.5–7.9 s).** The small circle's radius equals the wave's amplitude, and the wave is y = sin(θ + (x − x_head)/0.70). On the first frame of the circle it equals the hook's wave exactly.
- **The aha angle.** The aha uses t = 0.6 rad (cos 0.83, sin 0.56), so the blue and yellow sides are clearly different lengths. The rotated spoke lands exactly on the motion arrow, which is drawn with the spoke's length.
- **No degrees.** The only right-angle sign is the corner mark. "¼ turn" is used instead of 90°.

Honest limits:
- The match needs angles in radians. In degrees, d/dx sin x = (π/180) cos x.
- "How fast" means speed per radian of turning (one radian per second). The script never names a time unit.

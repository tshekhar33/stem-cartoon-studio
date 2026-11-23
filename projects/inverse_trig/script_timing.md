# The Visual Proof That Makes Inverse Trig Obvious — narration with planned timing

Narrator: ElevenLabs (to be recorded from audio/ELEVENLABS-SCRIPT.md, fully spelled).
The maths is written as it reads on screen; the timing counts the spoken words. `[tag]` marks a word-level visual trigger. Times are *planned*, not measured.

## HOOK — hook version 1: trig in reverse  (0.3–33.2 s)

- **h1** `0.30–3.56` ⟦sine⟧Regular sine starts with an angle and gives you back a height.
- **h2** `3.87–8.14` ⟦inverse⟧Inverse sine runs in reverse: you hand it a height, and it hands back the ⟦angle⟧angle.
- **h3** `8.54–12.56` ⟦reverse⟧This is trig in reverse, where the angle equals the length of this ⟦arc⟧glowing arc.
- **h4** `12.96–19.64` ⟦half⟧At height 0.5, this arc measures ⟦pi6⟧π/6, or about 0.524—exactly 30 degrees.
- **h5** `20.04–29.45` ⟦promise⟧This single picture reveals why inverse sine only answers between ⟦range⟧−90° and 90°, why we call it ⟦name⟧arc-sine, and how it secretly calculates ⟦pi⟧π.
- **h6** `29.95–33.18` ⟦q⟧But what breaks the geometry the moment that height exceeds one?

## ARC — chapter 1: trig in reverse  (34.4–58.2 s)

- **a1** `34.38–39.12` ⟦radius⟧On a circle of radius one, the angle in radians is literally the ⟦length⟧arc length.
- **a2** `39.52–46.77` That is why ⟦sininv⟧sin⁻¹(0.5) gives the arc π/6, roughly 0.524, and why we call it ⟦arcsine⟧arc-sine.
- **a3** `47.57–58.23` ⟦trap⟧Don't fall into the notation trap: sin⁻¹(0.5) is 0.524, but ⟦recip⟧1/sin(0.5) is 2.086, a completely different thing.

## CHOICE — chapter 2: the choice  (59.4–113.6 s)

- **k1** `59.44–62.41` ⟦dilemma⟧But feeding in a height creates an immediate dilemma.
- **k2** `62.81–74.92` ⟦twice⟧That horizontal line at height 0.5 slices the circle twice, at 30° and ⟦p150⟧150°, and again every 360° at ⟦more⟧390° and 510°.
- **k3** `75.31–77.86` ⟦infinite⟧Infinitely many angles share that exact height.
- **k4** `78.47–82.88` ⟦discard⟧To make inverse sine a true function with one output, we must discard half the circle.
- **k5** `83.28–89.31` ⟦right⟧Sine keeps the right half, from −90° to 90°, where every height appears exactly once.
- **k6** `89.92–98.42` ⟦cosine⟧Cosine tracks horizontal widths; keeping the right half would ⟦double⟧double up every width, so cosine keeps the ⟦upper⟧upper half, from 0° to 180°.
- **k7** `99.03–109.69` ⟦tangent⟧Tangent reads slopes and keeps the open right half, where every slope appears once and 90° is never reached—the inverse tangent of ⟦million⟧one million is 89.99994°.
- **k8** `110.28–113.62` ⟦usual⟧These ranges are the usual choice, not the only possible choice.

## ZIGZAG — chapter 3: the zigzag  (114.8–143.1 s)

- **z1** `114.83–117.48` ⟦beyond⟧What happens when you force a point beyond this boundary?
- **z2** `117.88–120.25` ⟦walk⟧Walk a point continuously round the circle.
- **z3** `120.65–127.04` Because inverse sine only answers from that right half, the composition sin⁻¹(sin x) folds into a sharp ⟦zigzag⟧zigzag.
- **z4** `127.54–132.10` ⟦f120⟧Feed in 120°, and inverse sine reflects it back to ⟦f60⟧60°.
- **z5** `132.50–138.03` ⟦ten⟧Feed in 10 radians, and it lands at ⟦three⟧3π − 10, roughly −0.575.
- **z6** `138.63–143.09` ⟦bonus⟧As a bonus: sin⁻¹ x + cos⁻¹ x is always ⟦ninety⟧90°.

## SLOPES — chapter 4: the slopes  (144.3–177.0 s)

- **s1** `144.28–147.19` ⟦closer⟧But look closer at how this arc stretches as that height climbs.
- **s2** `147.59–149.71` ⟦fast⟧How fast does the arc grow as the height climbs?
- **s3** `150.21–155.09` ⟦bottom⟧Near height zero, the circle is nearly vertical, trading height for arc almost one to one.
- **s4** `155.49–165.59` ⟦peak⟧Near the peak, the curvature flattens horizontally: at height 0.999, a tiny step upwards walks about ⟦x22⟧22 times as far along the arc as it climbs.
- **s5** `166.19–170.28` ⟦deriv⟧That rate is the derivative 1/√(1 − x²).
- **s6** `170.68–177.00` ⟦tan⟧For inverse tangent, that slope simplifies cleanly to ⟦atan⟧1/(1 + x²), leaving no trig functions behind ⟦notrig⟧at all.

## PI — chapter 5: the climax, π  (178.2–214.5 s)

- **p1** `178.19–181.18` ⟦key⟧This derivative holds the key to our opening riddle.
- **p2** `181.57–184.66` ⟦remember⟧Remember how this geometry secretly calculates π?
- **p3** `185.06–192.10` ⟦area⟧The area under 1/(1 + x²) from zero to one equals tan⁻¹(1), which is exactly ⟦quarter⟧π/4.
- **p4** `192.70–199.09` ⟦expand⟧Expanding this curve yields 1 − 1/3 + 1/5 − 1/7, continuing forever to reach ⟦reach⟧π/4.
- **p5** `199.69–209.85` ⟦madhava⟧This discovery belongs to Madhava of Kerala around 1400, more than 250 years before ⟦gregory⟧Gregory in 1671 and Leibniz in 1673.
- **p6** `210.25–214.53` ⟦slow⟧It converges slowly: summing 1,000 terms yields ⟦t3⟧3.1406.

## NEXT — the next video as an open question  (216.1–230.6 s)

- **x1** `216.13–230.06` ⟦puzzle⟧Consider this puzzle: tan⁻¹(1/2) is 26.565…° and tan⁻¹(1/3) is 18.434…°, two infinite decimals that never settle, yet together they combine into exactly ⟦f45⟧45°.
- **x2** `230.47–230.65` ⟦why⟧Why?

---
Words: 528. Narration ends at 230.6 s; end-screen hold to 245.6 s (4:05.6). Mean pace 137 wpm including pauses.

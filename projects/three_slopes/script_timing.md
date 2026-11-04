# Hyperbolic functions — narration (reconstructed transcript) with planned timing

Narrator: ElevenLabs, Liam (the owner's recording; transcript reconstructed, see audio/TRANSCRIPT-NOTES.md).
Numbers are written as spoken. `[tag]` marks a word-level visual trigger. Times are *planned*, not measured.

## HOOK — the same height, three different slopes  (0.0–13.2 s)

- **h1** `0.00–1.92` Differentiation measures ⟦change⟧change.
- **h2** `2.31–6.98` So why does ⟦ex⟧e to the x come back ⟦unchanged⟧unchanged, while ⟦sine⟧sine becomes ⟦cosine⟧cosine?
- **h3** `7.38–9.74` Put them and ⟦log⟧log; read them at the ⟦sameh⟧same height.
- **h4** `10.14–12.16` Their ⟦slopes⟧slopes will still be different.
- **h5** `12.46–13.15` Let's see ⟦why⟧why.

## SINE — rotation: the velocity is a quarter turn ahead  (13.6–107.7 s)

- **s1** `13.55–15.40` Start with ⟦sinpeak⟧sine at its highest point.
- **s2** `15.80–18.24` Its height is ⟦h1⟧one, but its slope is ⟦s0⟧zero.
- **s3** `18.64–22.66` To see where that zero comes from, ⟦follow⟧follow the point drawing the wave.
- **s4** `23.16–29.16` It travels around a ⟦circle⟧circle of radius one, with its angle increasing by ⟦rad⟧one radian each second.
- **s5** `29.55–31.41` Its height is ⟦sinang⟧sine of the angle.
- **s6** `31.70–34.10` Its horizontal coordinate is ⟦cosang⟧cosine.
- **s7** `34.50–39.37` Because the radius is one, it also travels ⟦unitdist⟧one unit of distance each second.
- **s8** `39.77–45.91` Its ⟦vel⟧velocity points along the tangent, a ⟦quarter⟧quarter turn ahead of the radius, and its ⟦speed1⟧speed is one.
- **s9** `46.31–51.74` So take the ⟦radarrow⟧radius arrow, ⟦rot90⟧rotated ninety degrees, and ⟦movecopy⟧move that copy to the point.
- **s10** `52.14–53.68` You have its ⟦haveval⟧velocity.
- **s11** `54.08–56.75` Now look only at the ⟦vcomp⟧vertical component.
- **s12** `57.15–63.80` After that rotation, the velocity's vertical component ⟦equals⟧equals the position's ⟦hcomp⟧horizontal component.
- **s13** `64.19–66.18` The vertical position was ⟦wassin⟧sine.
- **s14** `66.58–68.84` Its rate of change is therefore ⟦iscos⟧cosine.
- **s15** `69.24–72.53` The derivative has ⟦appeared⟧appeared inside the geometry.
- **s16** `72.92–78.06` At the ⟦top⟧top, the point moves sideways: height one, vertical velocity ⟦v0⟧zero.
- **s17** `78.45–80.86` At the ⟦right⟧right-hand edge, it moves straight up:
- **s18** `81.16–83.67` height zero, vertical velocity ⟦v1⟧one.
- **s19** `84.06–86.03` On the ⟦left⟧left, it moves straight down.
- **s20** `86.42–90.81` ⟦trace⟧Trace those signed velocities as the angle changes, and they ⟦drawcos⟧draw cosine.
- **s21** `91.27–95.00` The ⟦horiz⟧horizontal component gives another result for free.
- **s22** `95.39–100.91` The rotated arrow's horizontal component is the ⟦negh⟧negative of the original height.
- **s23** `101.31–104.42` So the derivative of cosine is ⟦negsin⟧negative sine.
- **s24** `104.82–107.73` That ⟦minus⟧minus sign records the direction of motion.

## EXP — growth: the slope copies the height  (108.2–171.4 s)

- **x1** `108.23–110.73` Now change the motion from rotation to ⟦growth⟧growth.
- **x2** `111.23–117.19` On an ⟦expc⟧exponential curve, a fixed input step ⟦mult⟧multiplies every starting height by the same factor.
- **x3** `117.59–121.47` Start ⟦twice⟧twice as high, and the gain over that same step is ⟦twicegain⟧twice as large.
- **x4** `121.88–124.38` Divide each gain by the ⟦divide⟧shared input step.
- **x5** `124.78–128.30` The rate estimates still have that ⟦twoone⟧two-to-one relationship.
- **x6** `128.70–132.24` ⟦shrink⟧Shrink the step, and the local rates keep the ⟦sameprop⟧same proportion.
- **x7** `132.74–137.78` For an exponential, the derivative must be a ⟦const⟧constant times the current height.
- **x8** `138.18–139.99` The constant depends on the ⟦base⟧base.
- **x9** `140.39–144.57` The special choice ⟦e⟧e makes the slope equal to one where the height is ⟦one1⟧one.
- **x10** `144.97–147.84` That fixes the multiplier at ⟦oneall⟧one everywhere.
- **x11** `148.25–153.12` At ⟦in1⟧input one, the height is about ⟦e27⟧two point seven one eight, and ⟦soslope⟧so is the slope.
- **x12** `153.53–156.99` The derivative of e to the x is ⟦dexex⟧e to the x.
- **x13** `157.28–162.81` ⟦plot⟧Plot those slope values against the original input, and they ⟦land⟧land on the original curve.
- **x14** `163.31–168.58` The ⟦selfcopy⟧self-copying rule says that the function's rate grows in exactly the same way as its height.
- **x15** `169.08–171.38` Both ⟦readouts⟧readouts keep matching as the point ⟦climbs⟧climbs.

## LOG — reading the growth backward  (171.9–258.2 s)

- **l1** `171.88–175.10` Keep that exponential journey, but ⟦reverse⟧reverse the question.
- **l2** `175.40–178.96` Instead of asking which ⟦whichpos⟧position a clock reading produces,
- **l3** `179.36–182.51` ask which ⟦whichclock⟧clock reading belongs to a chosen position.
- **l4** `183.01–185.88` That backward reading is the ⟦natlog⟧natural logarithm.
- **l5** `186.38–188.16` Its ⟦inpos⟧input is now position.
- **l6** `188.47–189.59` Its ⟦outtime⟧output is time.
- **l7** `190.00–193.74` Near ⟦pos2⟧position two, the point moves at ⟦two⟧two units per second.
- **l8** `194.24–195.98` Read that relationship ⟦backward⟧backward:
- **l9** `196.38–197.96` ⟦half⟧half a second per unit.
- **l10** `198.35–203.40` Near ⟦pos4⟧position four, four units per second becomes a ⟦quartersec⟧quarter second per unit.
- **l11** `203.79–208.74` The ⟦faster⟧faster the point travels, the less the clock changes for a small change in position.
- **l12** `209.34–212.46` To make this exact, take one ⟦piece⟧small piece of the journey.
- **l13** `212.96–216.12` ⟦fwd⟧Forward: compare change in position with change in time.
- **l14** `216.62–219.79` ⟦bwd⟧Backward: compare change in time with change in position.
- **l15** `220.19–221.94` These fractions are ⟦recips⟧reciprocals.
- **l16** `222.34–227.17` ⟦shrink2⟧Shrink the same piece in both readings, and their limiting rates remain ⟦recips2⟧reciprocals.
- **l17** `227.67–231.13` At ⟦posx⟧position x, the exponential's forward rate is ⟦ratex⟧x.
- **l18** `231.44–234.38` So the logarithm's backward rate is ⟦onex⟧one over x.
- **l19** `234.68–237.79` That gives the ⟦dln⟧derivative of natural log x.
- **l20** `238.29–240.97` ⟦larger⟧Larger inputs mean a smaller positive slope.
- **l21** `241.37–243.70` The logarithm keeps rising, but ⟦flattens⟧flattens.
- **l22** `244.10–249.22` This applies to ⟦positive⟧positive inputs: those are the positions the exponential reaches.
- **l23** `249.72–254.37` The reciprocal is the forward velocity turned into ⟦timeper⟧time per distance.
- **l24** `254.57–258.24` It comes from ⟦exchange⟧exchanging what we know and what we're asking for.

## CLOSE — the same height, three answers  (258.8–290.8 s)

- **c1** `258.83–260.96` Now put the ⟦three⟧three points at the same height.
- **c2** `261.36–261.56` ⟦onee⟧One.
- **c3** `261.96–263.33` Can you find their ⟦find⟧slopes?
- **c4** `263.74–266.42` ⟦sinez⟧Sine is at its peak, so its slope is ⟦zero⟧zero.
- **c5** `266.92–270.06` The ⟦natexp⟧natural exponential has height one and ⟦slope1⟧slope one.
- **c6** `270.56–275.26` The logarithm's height one occurs at ⟦inpute⟧input e, so its slope is ⟦onee2⟧one over e.
- **c7** `275.67–278.13` The same height gives ⟦threerates⟧three different rates.
- **c8** `278.53–280.72` Sine's answer comes from ⟦rotation⟧rotation.
- **c9** `281.12–283.96` The exponential's comes from ⟦propg⟧proportional growth.
- **c10** `284.46–287.37` The logarithm's comes from ⟦readback⟧reading that growth backward.
- **c11** `287.87–290.81` The formulas tell us how the ⟦outmove⟧output is moving.

---
Words: 734. Narration ends at 290.8 s; end-screen hold to 302.8 s (5:02.8). Mean pace 151 wpm including pauses.

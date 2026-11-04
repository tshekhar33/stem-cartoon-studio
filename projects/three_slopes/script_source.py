"""Narration for "Three slopes at the same height": the owner's ElevenLabs recording (voice "Liam", made 1 Nov 2026,
uploaded 4 Nov 2026). Why sine, e to the x and the natural log have different slopes at the same height.

No text came with the audio. This transcript was reconstructed from it (see audio/TRANSCRIPT-NOTES.md):
pocketsphinx free recognition phrase by phrase, content words rebuilt from the maths, unclear words checked with
constrained decoding (JSGF alternatives) and a phoneme decode. [[tag]] marks the spoken word that triggers a visual
(design/SHOT-LIST.md). Maths is written as spoken.

Fields: (id, text, pause_before_seconds, kind)
"""

TAIL_END_SCREEN = 12.0

ACTS = [
    ("HOOK", "the same height, three different slopes", [
        ("h1", "Differentiation measures [[change]]change.", 0.0, "hook"),
        ("h2", "So why does [[ex]]e to the x come back [[unchanged]]unchanged, while [[sine]]sine becomes "
               "[[cosine]]cosine?", 0.4, "hook"),
        ("h3", "Put them and [[log]]log; read them at the [[sameh]]same height.", 0.4, "hook"),
        ("h4", "Their [[slopes]]slopes will still be different.", 0.4, "hook"),
        ("h5", "Let's see [[why]]why.", 0.3, "hook"),
    ]),
    ("SINE", "rotation: the velocity is a quarter turn ahead", [
        ("s1", "Start with [[sinpeak]]sine at its highest point.", 0.4, "body"),
        ("s2", "Its height is [[h1]]one, but its slope is [[s0]]zero.", 0.4, "body"),
        ("s3", "To see where that zero comes from, [[follow]]follow the point drawing the wave.", 0.4, "body"),
        ("s4", "It travels around a [[circle]]circle of radius one, with its angle increasing by [[rad]]one radian "
               "each second.", 0.5, "body"),
        ("s5", "Its height is [[sinang]]sine of the angle.", 0.4, "body"),
        ("s6", "Its horizontal coordinate is [[cosang]]cosine.", 0.3, "body"),
        ("s7", "Because the radius is one, it also travels [[unitdist]]one unit of distance each second.", 0.4, "body"),
        ("s8", "Its [[vel]]velocity points along the tangent, a [[quarter]]quarter turn ahead of the radius, and its "
               "[[speed1]]speed is one.", 0.4, "body"),
        ("s9", "So take the [[radarrow]]radius arrow, [[rot90]]rotated ninety degrees, and [[movecopy]]move that copy "
               "to the point.", 0.4, "body"),
        ("s10", "You have its [[haveval]]velocity.", 0.4, "body"),
        ("s11", "Now look only at the [[vcomp]]vertical component.", 0.4, "body"),
        ("s12", "After that rotation, the velocity's vertical component [[equals]]equals the position's "
                "[[hcomp]]horizontal component.", 0.4, "body"),
        ("s13", "The vertical position was [[wassin]]sine.", 0.4, "body"),
        ("s14", "Its rate of change is therefore [[iscos]]cosine.", 0.4, "body"),
        ("s15", "The derivative has [[appeared]]appeared inside the geometry.", 0.4, "body"),
        ("s16", "At the [[top]]top, the point moves sideways: height one, vertical velocity [[v0]]zero.", 0.4, "body"),
        ("s17", "At the [[right]]right-hand edge, it moves straight up:", 0.4, "body"),
        ("s18", "height zero, vertical velocity [[v1]]one.", 0.3, "body"),
        ("s19", "On the [[left]]left, it moves straight down.", 0.4, "body"),
        ("s20", "[[trace]]Trace those signed velocities as the angle changes, and they [[drawcos]]draw cosine.", 0.4,
         "body"),
        ("s21", "The [[horiz]]horizontal component gives another result for free.", 0.45, "body"),
        ("s22", "The rotated arrow's horizontal component is the [[negh]]negative of the original height.", 0.4, "body"),
        ("s23", "So the derivative of cosine is [[negsin]]negative sine.", 0.4, "body"),
        ("s24", "That [[minus]]minus sign records the direction of motion.", 0.4, "body"),
    ]),
    ("EXP", "growth: the slope copies the height", [
        ("x1", "Now change the motion from rotation to [[growth]]growth.", 0.5, "body"),
        ("x2", "On an [[expc]]exponential curve, a fixed input step [[mult]]multiplies every starting height by the "
               "same factor.", 0.5, "body"),
        ("x3", "Start [[twice]]twice as high, and the gain over that same step is [[twicegain]]twice as large.", 0.4,
         "body"),
        ("x4", "Divide each gain by the [[divide]]shared input step.", 0.4, "body"),
        ("x5", "The rate estimates still have that [[twoone]]two-to-one relationship.", 0.4, "body"),
        ("x6", "[[shrink]]Shrink the step, and the local rates keep the [[sameprop]]same proportion.", 0.4, "body"),
        ("x7", "For an exponential, the derivative must be a [[const]]constant times the current height.", 0.5, "body"),
        ("x8", "The constant depends on the [[base]]base.", 0.4, "body"),
        ("x9", "The special choice [[e]]e makes the slope equal to one where the height is [[one1]]one.", 0.4, "body"),
        ("x10", "That fixes the multiplier at [[oneall]]one everywhere.", 0.4, "body"),
        ("x11", "At [[in1]]input one, the height is about [[e27]]two point seven one eight, and [[soslope]]so is the "
                "slope.", 0.4, "body"),
        ("x12", "The derivative of e to the x is [[dexex]]e to the x.", 0.4, "body"),
        ("x13", "[[plot]]Plot those slope values against the original input, and they [[land]]land on the original "
                "curve.", 0.3, "body"),
        ("x14", "The [[selfcopy]]self-copying rule says that the function's rate grows in exactly the same way as its "
                "height.", 0.5, "body"),
        ("x15", "Both [[readouts]]readouts keep matching as the point [[climbs]]climbs.", 0.5, "body"),
    ]),
    ("LOG", "reading the growth backward", [
        ("l1", "Keep that exponential journey, but [[reverse]]reverse the question.", 0.5, "body"),
        ("l2", "Instead of asking which [[whichpos]]position a clock reading produces,", 0.3, "body"),
        ("l3", "ask which [[whichclock]]clock reading belongs to a chosen position.", 0.4, "body"),
        ("l4", "That backward reading is the [[natlog]]natural logarithm.", 0.5, "body"),
        ("l5", "Its [[inpos]]input is now position.", 0.5, "body"),
        ("l6", "Its [[outtime]]output is time.", 0.3, "body"),
        ("l7", "Near [[pos2]]position two, the point moves at [[two]]two units per second.", 0.4, "body"),
        ("l8", "Read that relationship [[backward]]backward:", 0.5, "body"),
        ("l9", "[[half]]half a second per unit.", 0.4, "body"),
        ("l10", "Near [[pos4]]position four, four units per second becomes a [[quartersec]]quarter second per unit.",
         0.4, "body"),
        ("l11", "The [[faster]]faster the point travels, the less the clock changes for a small change in position.",
         0.4, "body"),
        ("l12", "To make this exact, take one [[piece]]small piece of the journey.", 0.6, "body"),
        ("l13", "[[fwd]]Forward: compare change in position with change in time.", 0.5, "body"),
        ("l14", "[[bwd]]Backward: compare change in time with change in position.", 0.5, "body"),
        ("l15", "These fractions are [[recips]]reciprocals.", 0.4, "body"),
        ("l16", "[[shrink2]]Shrink the same piece in both readings, and their limiting rates remain "
                "[[recips2]]reciprocals.", 0.4, "body"),
        ("l17", "At [[posx]]position x, the exponential's forward rate is [[ratex]]x.", 0.5, "body"),
        ("l18", "So the logarithm's backward rate is [[onex]]one over x.", 0.3, "body"),
        ("l19", "That gives the [[dln]]derivative of natural log x.", 0.3, "body"),
        ("l20", "[[larger]]Larger inputs mean a smaller positive slope.", 0.5, "body"),
        ("l21", "The logarithm keeps rising, but [[flattens]]flattens.", 0.4, "body"),
        ("l22", "This applies to [[positive]]positive inputs: those are the positions the exponential reaches.", 0.4,
         "body"),
        ("l23", "The reciprocal is the forward velocity turned into [[timeper]]time per distance.", 0.5, "body"),
        ("l24", "It comes from [[exchange]]exchanging what we know and what we're asking for.", 0.2, "body"),
    ]),
    ("CLOSE", "the same height, three answers", [
        ("c1", "Now put the [[three]]three points at the same height.", 0.6, "close"),
        ("c2", "[[onee]]One.", 0.4, "close"),
        ("c3", "Can you find their [[find]]slopes?", 0.4, "close"),
        ("c4", "[[sinez]]Sine is at its peak, so its slope is [[zero]]zero.", 0.4, "close"),
        ("c5", "The [[natexp]]natural exponential has height one and [[slope1]]slope one.", 0.5, "close"),
        ("c6", "The logarithm's height one occurs at [[inpute]]input e, so its slope is [[onee2]]one over e.", 0.5,
         "close"),
        ("c7", "The same height gives [[threerates]]three different rates.", 0.4, "close"),
        ("c8", "Sine's answer comes from [[rotation]]rotation.", 0.4, "close"),
        ("c9", "The exponential's comes from [[propg]]proportional growth.", 0.4, "close"),
        ("c10", "The logarithm's comes from [[readback]]reading that growth backward.", 0.5, "close"),
        ("c11", "The formulas tell us how the [[outmove]]output is moving.", 0.5, "close"),
    ]),
]

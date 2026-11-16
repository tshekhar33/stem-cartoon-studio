"""Narration for "The Calculus Secret That Drains Your Area": YouTube Studio's chosen script, word for word (hook option 2
"Exam Trap" and its outline), as the owner selected it on 16 Nov 2026. Nothing in the spoken text is changed; the lines
Claude would query are listed in research/STUDIO-AI-REVIEW.md for the owner to decide, and only on-screen details are
corrected (the car's units are miles throughout; every number is true for the curve in curve.py).

Numbers, as Studio wrote them: a hill of area 3 above the axis and a trough of area 5 below (integral −2, total area 8);
the car reads the same shape at ten times the scale (30 miles forward, 50 back: displacement −20, odometer 80).

Fields: (id, text, pause_before_seconds, kind). [[tag]] marks the spoken word that triggers a visual
(design/STORYBOARD.md). A pause of 1.4 s or more marks a payoff silence the edit keeps.
"""

TAIL_END_SCREEN = 15.0

ACTS = [
    ("HOOK", "the exam trap (option 2)", [
        ("h1", "[[wave]]Calculate the area of this wave like a normal shape, and you'll fail your calculus exam every "
               "single time.", 0.3, "hook"),
        ("h2", "[[geo]]Geometry says area is always positive.", 0.4, "hook"),
        ("h3", "[[calc]]Calculus says area can be negative, [[cancel]]cancel out your work, [[vanish]]or vanish "
               "entirely.", 0.4, "hook"),
        ("h4", "[[q]]But if the math can erase physical space, what is this integral actually tracking when the curve "
               "sinks beneath the floor?", 0.5, "hook"),
    ]),
    ("SLICE", "the minus sign in the slice", [
        ("s1", "[[rects]]Every integral is just an infinite sum of tiny rectangles.", 1.0, "build"),
        ("s2", "[[hill]]Up here on the green hill, the width is a positive step forward, and the height is a positive "
               "number.", 0.4, "build"),
        ("s3", "[[mult]]Multiply them together, and you get positive space.", 0.4, "build"),
        ("s4", "[[below]]But slide beneath the horizontal axis, and the rules of multiplication don't change, [[geom]]the "
               "geometry does.", 0.5, "build"),
        ("s5", "[[width]]The width step is still moving to the right, which is positive.", 0.6, "build"),
        ("s6", "[[neg5]]But the curve is down here at negative five.", 0.4, "build"),
        ("s7", "[[negarea]]Positive width times negative height creates negative area by simple arithmetic.", 0.4,
         "build"),
        ("s8", "[[signed]]Your integral isn't measuring floor space; it's multiplying signed coordinates.", 0.4,
         "build"),
        ("s9", "[[delete]]That's why the negative rectangle literally deletes part of your positive shape.", 0.4,
         "payoff"),
        ("s10", "[[exam]]Which means on your next exam, two questions that sound completely identical will give you two "
                "completely different answers.", 1.6, "check"),
    ]),
    ("TWO", "the two different questions", [
        ("e1", "[[painter]]If a question asks for total geometric area, the painter doesn't care if the paint is above "
               "the floor or on the ceiling, [[eight]]it takes eight liters of paint to cover both hills.", 0.6,
         "build"),
        ("e2", "[[integral]]But if the question asks for the definite integral, the red valley cancels out the green "
               "peak, [[minus2]]leaving you with negative two.", 0.4, "payoff"),
        ("e3", "[[cut]]To find actual geometric area, calculus requires you to cut the integral right where the curve "
               "hits zero.", 1.4, "build"),
        ("e4", "[[reflect]]You reflect the bottom half into the positive sky using absolute value bars.", 0.4, "build"),
        ("e5", "[[forget]]If you forget to make this split, the negative half eats your positive work.", 0.4, "build"),
        ("e6", "[[deeper]]But this raises a much deeper problem: why did mathematicians create signed area in the first "
               "place?", 0.5, "check"),
        ("e7", "[[carpet]]Because calculus wasn't invented to measure carpet in a house. [[moving]]It was built to track "
               "something constantly moving in time.", 1.0, "check"),
    ]),
    ("CAR", "the true purpose: net accumulation", [
        ("m1", "[[velocity]]When your vertical axis is velocity, the area under the curve isn't a physical slab of dirt, "
               "[[distance]]it's distance traveled.", 0.8, "build"),
        ("m2", "[[forward]]When the car drives forward at positive speed, you accumulate forward position.", 0.4,
         "build"),
        ("m3", "[[drops]]But when velocity drops below zero, the car isn't upside down. [[reverse]]It's driving in "
               "reverse.", 0.4, "build"),
        ("m4", "[[subtract]]The negative area must subtract your forward progress, or your GPS is completely useless.",
         0.4, "build"),
        ("m5", "[[odo]]Your odometer measures total geometric area: [[eighty]]eighty miles driven, regardless of "
               "direction.", 1.4, "build"),
        ("m6", "[[disp]]But your displacement, where you actually stand relative to home, is the definite integral. "
               "[[minus20]]It has to be negative twenty.", 0.4, "payoff"),
        ("m7", "[[orbits]]If calculus didn't allow area to go negative, you couldn't track orbits, battery drain, or water "
               "flow in any system on earth.", 0.5, "build"),
        ("m8", "[[back]]Which brings us directly to the question from the opening: what is the integral actually "
               "tracking when the curve sinks beneath the floor?", 1.0, "check"),
    ]),
    ("METER", "the climax and the final answer", [
        ("k1", "[[truth]]Here is the truth textbooks hide behind formal symbols: an integral is not an area calculator.",
         1.0, "build"),
        ("k2", "[[meter]]It is a net accumulation meter.", 0.4, "payoff"),
        ("k3", "[[picture]]Area is just the visual picture we use on paper.", 0.4, "build"),
        ("k4", "[[rate]]The math doesn't see squares or boundaries; it sees rate multiplied by change.", 0.4, "build"),
        ("k5", "[[green]]Green adds to the inventory; [[red]]red draws from the inventory.", 0.4, "build"),
        ("k6", "[[balance]]It isn't destroying physical space, it's tracking the true balance.", 0.4, "payoff"),
        ("k7", "[[nexttime]]The next time you see an integral produce a negative number, don't assume you made a "
               "calculation mistake.", 1.4, "build"),
        ("k8", "[[panic]]Don't panic and slap on absolute value signs.", 0.4, "build"),
        ("k9", "[[giving]]Ask what the system is giving up.", 0.4, "build"),
        ("k10", "[[reason]]The negative sign isn't an error in the math, it's the only reason calculus can model the "
                "real world.", 0.4, "payoff"),
    ]),
    ("CLOSE", "next video pitch and open problem", [
        ("c1", "[[now]]Now you know what happens when area goes negative.", 1.4, "close"),
        ("c2", "[[never]]But what happens when area never goes negative, stretches all the way to infinity, and still "
               "cannot be calculated?", 0.4, "close"),
        ("c3", "[[click]]Click here to see calculus break down.", 0.4, "close"),
    ]),
]

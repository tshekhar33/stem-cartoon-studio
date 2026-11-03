"""Narration for the hyperbolic functions film: the owner's ElevenLabs recording (voice "Liam", 3 Nov 2026).

No text came with the audio. This transcript was reconstructed from it (see audio/TRANSCRIPT-NOTES.md):
pocketsphinx free recognition phrase by phrase, content words rebuilt from the maths, and unclear words checked
with constrained decoding and a phoneme decode. [[tag]] marks the spoken word that triggers a visual
(see design/SHOT-LIST.md). Maths is written as spoken.

Fields: (id, text, pause_before_seconds, kind)
"""

TAIL_END_SCREEN = 12.0

ACTS = [
    ("HOOK", "the worst introduction, and three questions", [
        ("h1", "This video is about [[title]]hyperbolic functions, and all of us usually get introduced to them in the "
               "[[worst]]worst possible way.", 0.0, "hook"),
        ("h2", "Someone [[board]]writes e to the power of x plus e to the power of negative x, all divided by two, on "
               "the board and says, [[says]]this is hyperbolic cosine.", 0.4, "hook"),
        ("h3", "[[why]]Why?", 0.4, "hook"),
        ("h4", "I mean, why we call this function [[name]]hyperbolic cosine? And what's it got to do with the "
               "[[cosine]]cosine we already know?", 0.4, "hook"),
        ("h5", "And what does it have to do with a [[hyperbola]]hyperbola?", 0.3, "hook"),
        ("h6", "Let's start with the [[formulas]]formulas, and then we'll find the [[geometry]]geometry hiding behind "
               "them.", 0.5, "hook"),
    ]),
    ("THREE", "three curves from one", [
        ("t1", "This is [[ex]]e to the power of x.", 0.4, "body"),
        ("t2", "If I [[flipy]]flip it over the y-axis, I get [[emx]]e to the power of negative x.", 0.3, "body"),
        ("t3", "If I then [[flipx]]flip that over the x-axis, I get [[nemx]]negative e to the power of negative x.",
         0.4, "body"),
        ("t4", "[[three]]Three curves, all from one.", 0.4, "body"),
    ]),
    ("EVENODD", "even, odd, and the halfway trick", [
        ("e1", "But now look at this [[cosg]]graph.", 0.4, "body"),
        ("e2", "This is [[cos]]cosine of x.", 0.4, "body"),
        ("e3", "[[cosflip]]Flip it over the y-axis and you get cosine of negative x, which is [[same]]exactly the "
               "same graph.", 0.4, "body"),
        ("e4", "You can see cosine of x [[survives]]survives this flip without changing.", 0.4, "body"),
        ("e5", "That's why it is called [[even]]even.", 0.3, "body"),
        ("e6", "And an [[odd]]odd function is one that doesn't survive it.", 0.3, "body"),
        ("e7", "A [[trick]]trick I actually like very much. Watch it.", 0.4, "body"),
        ("e8", "Just take any [[f]]function f.", 0.4, "body"),
        ("e9", "Now [[mirror]]mirror it across the y-axis, and you get f of negative x.", 0.4, "body"),
        ("e10", "Now take the point [[halfway]]exactly halfway between f of x and f of negative x.", 0.4, "body"),
        ("e11", "That's the [[evenpart]]even part.", 0.3, "body"),
        ("e12", "The [[sum]]sum of f of x and f of negative x, divided by two.", 0.3, "body"),
        ("e13", "And on the other hand, the halfway point between f of x and [[negf]]negative f of negative x is "
                "nothing but the [[oddpart]]odd part.", 0.3, "body"),
        ("e14", "The [[diff]]difference between f of x and f of negative x, divided by two.", 0.3, "body"),
        ("e15", "These aren't made-up names; you can [[prove]]prove them as well.", 0.4, "body"),
        ("e16", "I mean, in the even part, putting in [[swap]]negative x swaps the two terms, and see, "
                "[[nochange]]nothing changes at all.", 0.3, "body"),
        ("e17", "But in the odd part, swapping them [[flipsign]]flips the sign.", 0.3, "body"),
        ("e18", "If you [[addboth]]add both even and odd parts, the f of negative x terms [[cancel]]cancel out, and "
                "you'll get your f of x [[back]]back again.", 0.3, "body"),
        ("e19", "So we can conclude from here that every function is an [[eplus]]even part plus an odd part.", 0.4,
         "body"),
    ]),
    ("HALVES", "cosh and sinh: the two halves of e to the x", [
        ("c1", "Now let's do it with [[doex]]e to the power of x.", 1.2, "body"),
        ("c2", "The [[evenex]]even part will be e to the power of x plus e to the power of negative x, all divided by "
               "two.", 1.0, "body"),
        ("c3", "The [[oddex]]odd part will be e to the power of x minus e to the power of negative x, all divided by "
               "two.", 0.4, "body"),
        ("c4", "We call them [[names]]hyperbolic cosine and [[sinhname]]hyperbolic sine.", 0.4, "body"),
        ("c5", "So now you can see that hyperbolic cosine and hyperbolic sine are simply the [[halves]]two halves of "
               "the exponential function.", 0.4, "body"),
        ("c6", "And if you graph hyperbolic cosine, just take the [[twographs]]e to the power of x and e to the power "
               "of negative x graphs, and at each x, [[mark]]mark the halfway point.", 0.4, "body"),
        ("c7", "You'll get this [[smoothu]]smooth U.", 0.5, "body"),
        ("c8", "Notice it's [[symm]]symmetric, and at x equals zero, it's [[atone]]exactly at one, because both curves "
               "are one there.", 0.4, "body"),
        ("c9", "For hyperbolic sine, do it with the e to the power of x curve and the [[negcurve]]negative e to the "
               "power of negative x curve we got by flipping e to the power of negative x over the x-axis.", 0.5,
         "body"),
        ("c10", "The halfway point makes this [[scurve]]S-shaped curve through the origin.", 0.4, "body"),
        ("c11", "Look, the hyperbolic cosine is [[symy]]symmetrical about the y-axis, while hyperbolic sine is "
                "[[symo]]symmetrical about the origin.", 0.4, "body"),
    ]),
    ("SERIES", "Taylor series split by parity", [
        ("s1", "If you know [[taylor]]Taylor series, here's a cool fact.", 0.4, "body"),
        ("s2", "If not, [[skip]]skip ahead.", 0.3, "body"),
        ("s3", "e to the power of x equals [[series]]one plus x plus x squared divided by two factorial plus x cubed "
               "divided by three factorial, and so on.", 0.4, "body"),
        ("s4", "In this series, [[evenpow]]even powers behave like even functions and [[oddpow]]odd powers behave "
               "like odd functions.", 0.4, "body"),
        ("s5", "So [[split]]split the series by parity, and you'll get the even power terms, which are "
               "[[coshser]]hyperbolic cosine, and hyperbolic sine through the [[sinhser]]odd power terms.", 0.4,
         "body"),
    ]),
    ("DERIV", "differentiate term by term", [
        ("d1", "Now let's [[diffr]]differentiate.", 0.4, "body"),
        ("d2", "If you take a term of hyperbolic cosine, the [[powdown]]power comes down, [[cancels]]cancels one "
               "factor in the factorial, and out comes the [[prev]]exact previous term of hyperbolic sine.", 0.4,
         "body"),
        ("d3", "So the [[dcosh]]derivative of hyperbolic cosine of x with respect to x equals hyperbolic sine of x, "
               "and in the same way, the [[dsinh]]derivative of hyperbolic sine of x equals hyperbolic cosine of x.",
         0.4, "body"),
    ]),
    ("GEOM", "circle and hyperbola: one sign apart", [
        ("g1", "But we still haven't seen any [[nohyp]]hyperbola here. Then why are these functions called "
               "hyperbolic?", 0.4, "body"),
        ("g2", "Let's see the [[geo]]geometry.", 0.4, "body"),
        ("g3", "Here's a [[circle]]circle: x squared plus y squared equals one.", 0.4, "body"),
        ("g4", "And here's a [[hyper]]hyperbola: x squared minus y squared equals one.", 0.4, "body"),
        ("g5", "All that changed is [[onesign]]one sign.", 0.4, "body"),
        ("g6", "For the circle, we know [[pyth]]sine squared of theta plus cosine squared of theta equals one.", 0.4,
         "body"),
        ("g7", "It's just saying that the [[cpoint]]point with coordinates cosine of theta and sine of theta lies on "
               "the circle of radius one.", 0.4, "body"),
        ("g8", "So let's try the same thing on the hyperbola, with [[hpoint]]x equals hyperbolic cosine of a and y "
               "equals hyperbolic sine of a.", 0.4, "body"),
        ("g9", "You could [[expand]]expand the squares and see everything cancel, but we already have the "
               "[[shortcut]]shortcut.", 0.4, "body"),
        ("g10", "[[dsq]]Hyperbolic cosine squared of a minus hyperbolic sine squared of a equals hyperbolic cosine of a "
                "plus hyperbolic sine of a, multiplied by [[factor2]]hyperbolic cosine of a minus hyperbolic sine of "
                "a, which equals [[eprod]]e to the power of a multiplied by e to the power of negative a, which equals "
                "[[one1]]one.", 0.4, "body"),
        ("g11", "So the point with coordinates hyperbolic cosine of a and hyperbolic sine of a is [[onhyp]]always on "
                "the hyperbola.", 0.4, "body"),
        ("g12", "One more thing you can see: x and y [[differ]]differ by hyperbolic cosine of a minus hyperbolic sine "
                "of a, which equals e to the power of negative a, which [[shrinks]]shrinks to zero.", 0.5, "body"),
        ("g13", "So the point gets [[closer]]closer and closer to the line y equals x.", 0.4, "body"),
        ("g14", "That line is the [[asym]]asymptote.", 0.4, "body"),
    ]),
    ("AREA", "why this pair: area, not angle", [
        ("a1", "Now, [[satisfying]]satisfying, but I'd be [[fooling]]fooling you if I said that proves something.",
         0.5, "body"),
        ("a2", "Plenty of other pairs, like x equals [[sectan]]secant of theta and y equals tangent of theta, there "
               "are [[lots]]lots of ways to travel along a hyperbola.", 0.4, "body"),
        ("a3", "So why is this one [[special]]special?", 0.4, "body"),
        ("a4", "To answer that, let's go back and look closely at how we define the [[regtrig]]regular trig "
               "functions.", 0.5, "body"),
        ("a5", "Put a point on the [[unitc]]unit circle at angle theta from the positive x-axis.", 0.5, "body"),
        ("a6", "Its [[horiz]]horizontal coordinate is cosine of theta, and its [[vert]]vertical coordinate is sine of "
               "theta.", 0.4, "body"),
        ("a7", "And if you [[track]]track the horizontal coordinate as theta grows, you trace the "
               "[[coswave]]cosine wave; the vertical coordinate [[sinwave]]traces sine.", 0.5, "body"),
        ("a8", "There's also a different way to say the same thing, using [[area]]area.", 0.5, "body"),
        ("a9", "The [[slice]]slice from the origin to that point is theta over two pi of the circle, and the circle "
               "has [[areapi]]area pi.", 0.5, "body"),
        ("a10", "So the slice has [[th2]]area theta divided by two.", 0.4, "body"),
        ("a11", "If we count the region [[bothsides]]above and below the x-axis, the area is [[exth]]exactly theta.",
         0.5, "body"),
        ("a12", "So I can [[redefine]]redefine cosine and sine: find a point on the circle where the swept area is "
                "theta divided by two, and [[readoff]]read off its coordinates.", 0.5, "body"),
        ("a13", "[[anglearea]]Angle and area are two ways to name the same point on the circle.", 0.5, "body"),
        ("a14", "I'm doing this because the area version is the one that [[carries]]carries over to the hyperbola.",
         0.5, "body"),
        ("a15", "On the hyperbola, we [[samething]]do the same thing.", 0.5, "body"),
        ("a16", "Take a point on the curve, and look at the [[region]]region between the x-axis, the line from the "
                "origin to the point, and the curve.", 0.4, "body"),
        ("a17", "Count it [[updown]]above and below the x-axis, and call the [[totala]]total area a.", 0.5, "body"),
        ("a18", "Each side is [[a2]]a divided by two.", 0.4, "body"),
        ("a19", "So now, give me an [[givea]]area a: that fixes a point on the hyperbola.", 0.5, "body"),
        ("a20", "Its horizontal coordinate is [[hcosh]]hyperbolic cosine of a, and its vertical coordinate is "
                "[[hsinh]]hyperbolic sine of a.", 0.4, "body"),
        ("a21", "That's the [[geodef]]geometric definition of these hyperbolic functions.", 0.4, "body"),
    ]),
    ("COMPLEX", "Euler: the same coin", [
        ("x1", "One more connection, using [[complex]]complex numbers.", 0.5, "body"),
        ("x2", "You may know [[euler]]Euler's formula: e to the power of i x equals cosine of x plus i times sine of "
               "x.", 0.5, "body"),
        ("x3", "Put that [[nextto]]next to ours: e to the power of x equals hyperbolic cosine of x plus hyperbolic "
               "sine of x.", 0.5, "body"),
        ("x4", "For Euler, it's a [[theorem]]theorem. For us, it was a [[defn]]definition.", 0.5, "body"),
        ("x5", "But they look so [[alike]]alike, it can't be an accident.", 0.5, "body"),
        ("x6", "Replace [[repl]]x with i x in ours, and the left side becomes e to the power of i x, "
               "[[matching]]matching Euler's.", 0.5, "body"),
        ("x7", "Compare [[reim]]real and imaginary parts, and you get [[cosrel]]cosine of x equals hyperbolic cosine "
               "of i x, and [[sinrel]]sine of x equals hyperbolic sine of i x divided by i.", 0.3, "body"),
        ("x8", "You can [[check]]check the first one directly.", 0.5, "body"),
        ("x9", "Hyperbolic cosine of i x is [[ixform]]e to the power of i x plus e to the power of negative i x, all "
               "divided by two, and that's exactly the [[cosformula]]formula for cosine.", 0.5, "body"),
        ("x10", "And remember the [[remsign]]sign we flipped at the start, turning the circle into a hyperbola?", 0.6,
         "body"),
        ("x11", "Replace [[yiy]]y with i times y in x squared minus y squared equals one, and the "
                "[[minusplus]]minus becomes a plus.", 0.5, "body"),
        ("x12", "The hyperbola [[becomes]]becomes the circle.", 0.4, "body"),
        ("x13", "Trig and hyperbolic trig are [[coin]]two sides of the same coin.", 0.6, "close"),
    ]),
    ("OUTRO", "sign-off", [
        ("o1", "I hope you [[enjoy]]enjoyed this video.", 0.6, "close"),
        ("o2", "If you have any questions, leave them in the [[comments]]comments, and I'll see you in the next one.",
         0.4, "close"),
    ]),
]

"""Narration for "The Chain Rule Is Way Weirder Than You Think": YouTube Studio's chosen script, word for word
(package 3, hook version 2 and its outline), as the owner selected it on 20 Nov 2026. Nothing in the spoken text is
changed. The lines Claude would query are listed in research/STUDIO-AI-REVIEW.md for the owner to decide, and only
on-screen details are corrected (the walk is in miles, as spoken; every gear ratio on screen is true for the gears in
gears.py).

Two symbols are written as the voice says them: Studio's `du/dx` is read "d-u d-x" (captions and the screen show
du/dx) and `u` is read as the letter.

Numbers, as Studio wrote them: one turn of the first gear turns the middle gear twice; one turn of the middle gear
spins the final gear five times; so the final gear turns ten times (2 x 5 = 10). The walk: 2 miles + 3 miles = 5 miles.
The stretch: x2 then x3 = x6.

Fields: (id, text, pause_before_seconds, kind). [[tag]] marks the spoken word that triggers a visual
(design/STORYBOARD.md). A pause of 1.4 s or more marks a payoff silence the edit keeps.
"""

TAIL_END_SCREEN = 15.0

ACTS = [
    ("HOOK", "the gear train, hook version 2", [
        ("h1", "[[gear1]]Turn this first gear once, and the [[gear2]]middle gear turns twice.", 0.3, "hook"),
        ("h2", "[[g2turn]]Turn that middle gear, and the [[gear3]]final gear spins five times.", 0.5, "hook"),
        ("h3", "[[formula]]Everyone memorizes the chain rule formula, but nobody stops to ask [[why]]why rates "
               "multiply.", 0.6, "hook"),
        ("h4", "[[rulers]]If intermediate changes were distances, they'd [[add]]add up.", 0.4, "hook"),
        ("h5", "[[q]]So what physical reality turns calculus into a transmission box that multiplies instead?", 0.5,
         "hook"),
    ]),
    ("LINEAR", "chapter 1: the linear illusion", [
        ("s1", "[[steps]]Our brains think in steps.", 1.2, "build"),
        ("s2", "[[walk]]Walk two miles to a station, then [[trail]]three miles on a trail, and you traveled [[five]]five "
               "miles.", 0.4, "build"),
        ("s3", "[[addition]]That's addition.", 0.4, "build"),
        ("s4", "[[seq]]In calculus, when two processes connect in sequence, our intuition expects their rates of change "
               "to [[expect]]simply add together.", 0.5, "build"),
        ("s5", "[[rubber]]Functions don't add distance; they [[stretch]]stretch space.", 0.9, "build"),
        ("s6", "[[factors]]As we proved when exploring stretch factors, a derivative is a [[local]]local scaling ratio.",
         0.4, "build"),
        ("s7", "[[double]]If step one doubles your input and [[triple]]step two triples that result, you haven't "
               "[[notadd]]added three units.", 0.5, "build"),
        ("s8", "[[scaled]]You've scaled an already stretched piece of rubber.", 0.4, "payoff"),
        ("s9", "[[bridge1]]Stretching explains why two scale factors compound, but what happens when the stretching "
               "[[varies]]changes at every single millimeter?", 1.5, "check"),
    ]),
    ("GEARBOX", "chapter 2: the variable gearbox", [
        ("g1", "[[static]]Real functions aren't static multipliers.", 1.0, "build"),
        ("g2", "[[shift]]With non-linear curves, the gear ratio shifts continuously.", 0.4, "build"),
        ("g3", "[[ellipse]]Picture two elliptical gears meshing.", 0.5, "build"),
        ("g4", "[[far]]When teeth meet far from the axle, the ratio surges; [[close]]when they meet close, it crawls.",
         0.5, "build"),
        ("g5", "[[dudx]]The derivative d-u d-x is just the instant gear radius at that [[contact]]exact point of "
               "contact.", 0.6, "build"),
        ("g6", "[[zoom]]Look right at the contact point.", 0.9, "build"),
        ("g7", "[[u]]The intermediate variable u is simply the linear speed where teeth touch.", 0.4, "build"),
        ("g8", "[[match]]Because the contact speed must match on both gears, that intermediate speed [[cancel]]cancels "
               "right out of the equation.", 0.5, "build"),
        ("g9", "[[remains]]What remains isn't magic fraction canceling—it's [[transmission]]pure mechanical "
               "transmission.", 0.5, "payoff"),
        ("g10", "[[bridge2]]Canceling gear teeth works smoothly in one dimension, but what happens when you feed one "
                "gear into [[two]]two directions at once?", 1.5, "check"),
    ]),
    ("CLIMAX", "chapter 3: the climax and the opening answer", [
        ("k1", "[[answer]]Now we can answer why calculus forces rates to multiply.", 1.0, "build"),
        ("k2", "[[chain]]When changes happen along the same chain of dependencies, each layer [[layer]]scales the output "
               "of the previous layer.", 0.4, "build"),
        ("k3", "[[geometry]]Multiplication is the geometry of scaling.", 0.5, "payoff"),
        ("k4", "[[split]]When paths split, those distinct geometric stretches [[sum]]add together, but within any "
               "single chain, [[link]]every link multiplies the stretch of the link before it.", 0.9, "build"),
        ("k5", "[[hidden]]That is the hidden geometry of the chain rule.", 1.0, "build"),
        ("k6", "[[leibniz]]Leibniz's notation didn't invent fractions that magically cancel; it described a "
               "[[cascade]]cascade of physical gear ratios.", 0.5, "build"),
        ("k7", "[[rulers2]]When you chain two functions, you aren't laying rulers side by side.", 0.5, "build"),
        ("k8", "[[box]]You're building a transmission box where every link [[mult]]multiplies the speed of the "
               "universe behind it.", 0.4, "payoff"),
    ]),
    ("CLOSE", "final open problem", [
        ("c1", "[[flat]]Gears multiply smoothly as long as space stays flat.", 1.6, "close"),
        ("c2", "[[twist]]But twist that transmission onto a curved surface, and standard calculus [[jam]]jams "
               "completely.", 0.4, "close"),
        ("c3", "[[bends]]When space itself bends, what replaces the chain rule?", 0.5, "close"),
        ("c4", "[[breaks]]That answer breaks ordinary calculus entirely.", 0.5, "close"),
    ]),
]

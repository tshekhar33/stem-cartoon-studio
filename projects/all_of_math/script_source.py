"""Narration for the hub film "All of Math Explained in 8 Minutes With One Number" (series/map_of_maths/OUTLIER-PLAN.md).

Drafted by Claude to the outlier plan's beat sheet on 4 Dec 2026, after the owner approved the plan and asked for the
script ("STUDIO-PLAYBOOK.md section 10, best route for new films": Claude drafts, the lints pass, then the owner
records). The hook is hook_draft_v2 with one honesty fix: "none of them is about circles" (the roller is built from
arcs and the pond is a ring, so "not one circle anywhere" would overclaim).

The maths, checked in verify_hub.py:
  Geometry       grid-city circle of radius 4 is a diamond: around 32 blocks, across 8, ratio 4
  Number theory  3, 22/7 (2 decimals), 333/106 (4), 355/113 (6); pi irrational (Lambert 1761)
  Algebra        times 2 on 5 pads: 1, 2, 4, 3, 1; 2 x 2 = 4 = -1; a half turn is pi radians
  Shapes         constant width w: perimeter pi w (Barbier 1860); 20p and 50p are Reuleaux heptagons
  Calculus       1 + 1/4 + 1/9 + ... = pi^2/6 = 1.6449 (Euler 1734); the sine's zeros n pi give sum 1/(n pi)^2 = 1/6
  Probability    two random whole numbers share no factor with chance 6/pi^2 = 60.8 %: product of (1 - 1/p^2)

SPELL gives how the voice says names (the captions keep the spelling). Fields: (id, text, pause_before_seconds,
kind). [[tag]] marks the spoken word that triggers a visual. Tags never equal a sentence id.
"""
import re

TAIL_END_SCREEN = 12.0       # end screen after the last line
FILM_TARGET = 462.0          # 7:42: the 6:59 recording plus beats after payoffs (about 141 wpm); the title promises
                             # 8 minutes, so the master must stay at or under 480 s

SPELL = [("Reuleaux", "Ruh-loh"), ("Zu Chongzhi", "Zoo Chong-jur"), ("Euler's", "Oiler's"), ("Euler", "Oiler"),
         ("Barbier", "Bar-bee-ay")]
SAY = dict(SPELL)
TTS_SPELL = tuple(k for k, _ in SPELL)


def spell(text):
    """Spell the names for the voice; cue tags are left untouched."""
    parts = re.split(r"(\[\[[a-z0-9_]+\]\])", text)
    for i in range(0, len(parts), 2):
        for k, v in SPELL:
            parts[i] = parts[i].replace(k, v)
    return "".join(parts)


ACTS = [
    ("HOOK", "six experiments, one number (0:00)", [
        ("h1", "[[branches]]Geometry, algebra, calculus, probability: six [[experiments]]experiments from six branches "
               "of maths, and none of them is about [[circles]]circles.", 0.3, "hook"),
        ("h2", "Five counters stop on [[pi5]]pi.", 1.8, "hook"),
        ("h3", "The sixth stops on [[four]]four.", 1.0, "hook"),
        ("h4", "So why is the same number [[hiding]]hiding in every branch?", 1.2, "hook"),
        ("h5", "School splits them [[apart]]up. They're one [[map]]map.", 0.6, "hook"),
        ("h6", "By the end you'll see where pi hides in [[each]]each, and why this city's pi really is "
               "[[really4]]four.", 0.6, "promise"),
        ("h7", "Keep an eye on the map: it [[turns]]turns at every stop.", 0.5, "promise"),
    ]),
    ("MAP", "the map of math in 30 seconds (0:29)", [
        ("m1", "Each region asks one [[question]]question.", 2.0, "body"),
        ("m2", "[[geo]]Geometry: how far? [[num]]Number theory: what can whole numbers do? [[alg]]Algebra: what "
               "happens when you repeat a move?", 0.6, "body"),
        ("m3", "[[shp]]Shapes: what can roll? [[cal]]Calculus: what if you never stop adding? [[pro]]Probability: "
               "how likely?", 0.6, "body"),
        ("m4", "Six questions with [[nothing]]nothing in common. Pip asks them all, starting with [[howfar]]how "
               "far.", 1.0, "body"),
    ]),
    ("GEOMETRY", "the city where pi = 4 (0:52)", [
        ("g1", "Here's a city of square [[blocks]]blocks, with a [[fountain]]fountain in the middle.", 2.0, "build"),
        ("g2", "Pip can only walk along the [[streets]]streets, so distance is counted in blocks.", 1.0, "build"),
        ("g3", "He marks every corner exactly [[fourblocks]]four blocks from the fountain.", 1.2, "build"),
        ("g4", "That's a circle: every point the same distance from a centre. Here, it comes out as a "
               "[[diamond]]diamond.", 1.8, "build"),
        ("g5", "Measure it the way pi is [[defined]]defined: around, divided by across.", 1.2, "build"),
        ("g6", "Around is [[around32]]thirty-two blocks. Across is [[across8]]eight.", 1.8, "build"),
        ("g7", "Thirty-two divided by eight is [[is4]]four.", 1.4, "payoff"),
        ("g8", "This isn't the famous [[staircase]]staircase trick, where pi equals four by mistake. Nothing is "
               "wrong here.", 2.0, "objection"),
        ("g9", "We changed the [[rule]]rule for distance, and pi changed with it.", 1.0, "payoff"),
        ("g10", "Switch back to [[straight]]straight-line distance: the diamond rounds into a [[round]]circle, and the "
                "counter slides back to [[back314]]three point one four one five nine.", 1.6, "build"),
        ("g11", "Pi comes from a rule for distance, and the ordinary rule gives the pi the other five regions keep "
                "[[finding]]finding.", 1.4, "payoff"),
        ("g12", "But can you even [[writeit]]write that pi down?", 1.4, "build"),
    ]),
    ("NUMBERS", "the fraction that fakes pi (1:57)", [
        ("n1", "Here's a fraction [[machine]]machine, hunting for the fraction closest to pi.", 2.0, "build"),
        ("n2", "[[f3]]Three. [[f22]]Twenty-two over seven: two decimal places right. [[f333]]Three hundred "
               "thirty-three over one hundred six: four.", 1.6, "build"),
        ("n3", "Then [[f355]]three hundred fifty-five over one hundred thirteen: six places, found by Zu Chongzhi in "
               "[[china]]China about fifteen hundred years ago.", 1.6, "payoff"),
        ("n4", "So keep cranking. Surely one fraction is [[exactly]]exactly pi?", 1.6, "build"),
        ("n5", "Number theory says [[no]]no. In seventeen sixty-one, Lambert proved pi is [[irrational]]irrational: "
               "no fraction of whole numbers will ever equal it.", 1.4, "payoff"),
        ("n6", "Its digits never fall into a repeating [[pattern]]pattern. You can only get closer.", 1.0, "build"),
        ("n7", "And close is plenty: NASA steers spacecraft across the solar system with [[fifteen]]fifteen decimal "
               "places.", 1.2, "footnote"),
        ("n8", "So if pi can't be cut into pieces, maybe it's better as a [[move]]move.", 1.4, "build"),
    ]),
    ("ALGEBRA", "the clock where 2 x 2 = -1 (2:52)", [
        ("a1", "This is the [[pond]]pond from my last video: five lily pads, numbered zero to four, like a clock.",
         2.0, "build"),
        ("a2", "Algebra is about moves. The move here: [[times2]]times two.", 1.0, "build"),
        ("a3", "From one, Pip hops to [[h2pad]]two, [[h4pad]]four, then eight, which wraps to [[h3pad]]three, then "
               "six, which wraps to [[h1pad]]one. Four hops, and he's home.", 1.4, "build"),
        ("a4", "Two hops in a row is [[times4]]times four.", 1.6, "build"),
        ("a5", "And on five pads, four is one step short of zero: four is [[minus1]]minus one.", 1.0, "build"),
        ("a6", "So two times two equals minus one. Here, two is the [[sqrt]]square root of minus one.", 1.6,
         "payoff"),
        ("a7", "On the number line, times minus one is a [[half]]half turn, and the move that does half of that is a "
               "[[quarter]]quarter turn: the number [[i]]i.", 1.8, "build"),
        ("a8", "So where's pi? Measure a half turn the way mathematicians measure angles, and it's exactly "
               "[[halfpi]]pi.", 1.4, "payoff"),
        ("a9", "If pi measures turning, does it hide in things that [[roll]]roll, even when they aren't round?", 1.6,
         "build"),
    ]),
    ("SHAPES", "wheels that aren't round (3:48)", [
        ("s1", "Pip slides a [[plank]]plank across round logs. It stays level as they roll.", 2.0, "build"),
        ("s2", "Now he swaps them for [[these]]these: three corners, three curved sides.", 1.2, "build"),
        ("s3", "The plank still rides perfectly [[flat]]flat.", 1.8, "payoff"),
        ("s4", "This shape is the same [[width]]width in every direction, like a circle. It's a "
               "[[reuleaux]]Reuleaux triangle.", 1.4, "build"),
        ("s5", "And every full turn carries it as far as a round log of the same width: [[piw]]pi times the width.",
         1.2, "payoff"),
        ("s6", "Yes, it's built from [[arcs]]arcs. But in eighteen sixty, Barbier proved it for [[every]]every shape "
               "of constant width: around is always pi times the width.", 1.6, "objection"),
        ("s7", "You may have one in your [[pocket]]pocket: Britain's twenty pence and fifty pence coins have constant "
               "width, so coin machines measure them like round ones.", 1.2, "footnote"),
        ("s8", "So pi hides in edges. Can it hide in whole numbers, added [[forever]]forever?", 1.4, "build"),
    ]),
    ("CALCULUS", "the infinite tower of squares (4:38)", [
        ("c1", "Pip builds a tower of square [[tiles]]tiles: area one, then a [[quarter4]]quarter, a ninth, a "
               "sixteenth, forever.", 2.0, "build"),
        ("c2", "Each adds less than the last, and the total settles just under [[settle]]one point six five.", 1.8,
         "build"),
        ("c3", "Mathematicians spent decades trying to name that [[name]]number. Euler cracked it in seventeen "
               "thirty-four.", 1.2, "build"),
        ("c4", "He looked at the sine [[wave]]wave, which crosses zero at pi, two pi, three pi: every half turn.",
         1.0, "build"),
        ("c5", "Take one over each crossing, squared, and add them up: exactly one [[sixth]]sixth.", 1.6, "payoff"),
        ("c6", "Multiply through by pi squared, and the tiles total [[pi2over6]]pi squared over six.", 1.4,
         "payoff"),
        ("c7", "That's why the counter lands on [[lands]]pi.", 1.2, "payoff"),
        ("c8", "Remember that total. It's about to turn up somewhere with no [[waves]]waves at all.", 1.6, "build"),
    ]),
    ("CHANCE", "pi in pure luck (5:25)", [
        ("p1", "Two [[hats]]hats full of whole numbers. Pip draws one from each and asks: do they share a factor?",
         2.0, "build"),
        ("p2", "[[pair1]]Six and ten share two. [[pair2]]Nine and fifteen share three. [[pair3]]Seven and ten "
               "share nothing.", 1.2, "build"),
        ("p3", "After thousands of [[tally]]draws, the pairs with nothing in common settle near [[p61]]sixty-one "
               "percent.", 1.8, "build"),
        ("p4", "Here's why. Both numbers are even a [[evens]]quarter of the time, so three quarters survive the "
               "twos.", 1.4, "build"),
        ("p5", "Both are multiples of three one time in [[nine]]nine, so eight ninths survive the threes, and so on "
               "through every [[prime]]prime.", 1.0, "build"),
        ("p6", "Multiply the survivals, and you get one over the calculus total: the tower, [[upside]]upside "
               "down.", 1.4, "payoff"),
        ("p7", "So the chance is [[six_pi2]]six over pi squared. Pure luck, and pi falls right out.", 1.6, "payoff"),
        ("p8", "Of all six, this is my [[favourite]]favourite.", 1.6, "body"),
        ("p9", "Six regions, the same number every time. [[why]]Why?", 1.2, "build"),
    ]),
    ("WHY", "why the same number keeps coming back (6:17)", [
        ("w1", "Look back at where pi came [[from]]from.", 2.0, "build"),
        ("w2", "In the city, from going [[around]]around. On the pond, a [[halfturn]]half turn. The rollers "
               "[[rollturn]]turn as they roll. Euler's wave crosses zero every half turn, and the dice "
               "[[inherit]]inherited his answer.", 1.0, "build"),
        ("w3", "Even the fractions could only [[chase]]chase it: pi isn't a size you can cut up. It's how big a half "
               "turn is.", 1.2, "payoff"),
        ("w4", "Wherever something turns, waves or rolls, pi turns [[withit]]up.", 1.4, "payoff"),
        ("w5", "And the map turned a [[sixth_t]]sixth at every stop. Six sixths: one full turn. [[twopi]]Two pi.",
         1.4, "payoff"),
        ("w6", "Pi was never really about circles. It's about [[turning]]turning.", 2.0, "payoff"),
    ]),
    ("NEXT", "which one surprised you? (6:54)", [
        ("x1", "Which one surprised you most: the city, the fraction, the pond, the rollers, the tower or the "
               "[[dice]]dice? One word is enough.", 2.2, "close"),
        ("x2", "Next week, the city where pi is four gets its own [[film]]film. If a city can change pi, which pi "
               "did your school [[teach]]teach you?", 1.4, "close"),
    ]),
]

ALL_ACTS = ACTS

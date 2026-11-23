"""Narration for "The Visual Proof That Makes Inverse Trig Obvious": YouTube Studio's voice-over, word for word (hook
version 1 and its outline), as the owner chose it on 24 Nov 2026 (research/studio_voiceover.txt, as pasted, in
LaTeX). Only the notation is changed: Studio's LaTeX ($\\pi/6$, $-90^\\circ$, $\\sin^{-1}(0.5)$ …) is written as it
reads on screen (π/6, −90°, sin⁻¹(0.5) …). tools/check_script.py checks the words against the pasted text. The lines
Claude would query are in research/STUDIO-AI-REVIEW.md for the owner to decide; none is changed here.

SPELL gives how the voice says each piece of maths, longest first (the replacements run in this order). The
recording script (audio/ELEVENLABS-SCRIPT.md) is fully spelled, so the voice cannot misread a symbol; the planned
timing counts the spoken words.

Fields: (id, text, pause_before_seconds, kind). [[tag]] marks the spoken word that triggers a visual
(design/STORYBOARD.md). Tags never equal a sentence id.
"""

import re

TAIL_END_SCREEN = 15.0

SPELL = [
    ("1 − 1/3 + 1/5 − 1/7", "one minus a third plus a fifth minus a seventh"),
    ("1/√(1 − x²)", "one over the square root of one minus x squared"),
    ("1/(1 + x²)", "one over one plus x squared"),
    ("sin⁻¹ x + cos⁻¹ x", "sine inverse x plus cos inverse x"),
    ("sin⁻¹(sin x)", "sine inverse of sine x"),
    ("sin⁻¹(0.5)", "sine inverse of zero point five"),
    ("1/sin(0.5)", "one over sine of zero point five"),
    ("tan⁻¹(1/2)", "tan inverse of one half"),
    ("tan⁻¹(1/3)", "tan inverse of one third"),
    ("tan⁻¹(1)", "tan inverse of one"),
    ("3π − 10", "three pi minus ten"),
    ("26.565…°", "twenty-six point five six five… degrees"),
    ("18.434…°", "eighteen point four three four… degrees"),
    ("89.99994°", "eighty-nine point nine nine nine nine four degrees"),
    ("−0.575", "minus zero point five seven five"),
    ("0.524", "zero point five two four"),
    ("0.999", "zero point nine nine nine"),
    ("2.086", "two point zero eight six"),
    ("3.1406", "three point one four zero six"),
    ("0.5", "zero point five"),
    ("−90°", "minus ninety degrees"),
    ("360°", "three hundred sixty degrees"),
    ("390°", "three hundred ninety degrees"),
    ("510°", "five hundred ten degrees"),
    ("150°", "one hundred fifty degrees"),
    ("120°", "one hundred twenty degrees"),
    ("180°", "one hundred eighty degrees"),
    ("90°", "ninety degrees"),
    ("60°", "sixty degrees"),
    ("45°", "forty-five degrees"),
    ("30°", "thirty degrees"),
    ("0°", "zero degrees"),
    ("π/6", "pi over six"),
    ("π/4", "pi over four"),
    ("π", "pi"),
    ("1400", "fourteen hundred"),
    ("1671", "sixteen seventy-one"),
    ("1673", "sixteen seventy-three"),
    ("1,000", "one thousand"),
    ("250", "two hundred fifty"),
    ("22", "twenty-two"),
    ("10 radians", "ten radians"),
    ("30 degrees", "thirty degrees"),
]
SAY = dict(SPELL)
TTS_SPELL = tuple(k for k, _ in SPELL)


def spell(text):
    """Spell the maths for the voice; cue tags ([[x22]]) are left untouched."""
    parts = re.split(r"(\[\[[a-z0-9_]+\]\])", text)
    for i in range(0, len(parts), 2):
        for k, v in SPELL:
            parts[i] = parts[i].replace(k, v)
    return "".join(parts)


ACTS = [
    ("HOOK", "hook version 1: trig in reverse", [
        ("h1", "[[sine]]Regular sine starts with an angle and gives you back a height.", 0.3, "hook"),
        ("h2", "[[inverse]]Inverse sine runs in reverse: you hand it a height, and it hands back the [[angle]]angle.",
         0.3, "hook"),
        ("h3", "[[reverse]]This is trig in reverse, where the angle equals the length of this [[arc]]glowing arc.", 0.4,
         "hook"),
        ("h4", "[[half]]At height 0.5, this arc measures [[pi6]]π/6, or about 0.524—exactly 30 degrees.", 0.4, "hook"),
        ("h5", "[[promise]]This single picture reveals why inverse sine only answers between [[range]]−90° and 90°, why "
               "we call it [[name]]arc-sine, and how it secretly calculates [[pi]]π.", 0.4, "hook"),
        ("h6", "[[q]]But what breaks the geometry the moment that height exceeds one?", 0.5, "hook"),
    ]),
    ("ARC", "chapter 1: trig in reverse", [
        ("a1", "[[radius]]On a circle of radius one, the angle in radians is literally the [[length]]arc length.", 1.2,
         "build"),
        ("a2", "That is why [[sininv]]sin⁻¹(0.5) gives the arc π/6, roughly 0.524, and why we call it "
               "[[arcsine]]arc-sine.", 0.4, "payoff"),
        ("a3", "[[trap]]Don't fall into the notation trap: sin⁻¹(0.5) is 0.524, but [[recip]]1/sin(0.5) is 2.086, a "
               "completely different thing.", 0.8, "check"),
    ]),
    ("CHOICE", "chapter 2: the choice", [
        ("k1", "[[dilemma]]But feeding in a height creates an immediate dilemma.", 1.2, "build"),
        ("k2", "[[twice]]That horizontal line at height 0.5 slices the circle twice, at 30° and [[p150]]150°, and again "
               "every 360° at [[more]]390° and 510°.", 0.4, "build"),
        ("k3", "[[infinite]]Infinitely many angles share that exact height.", 0.4, "payoff"),
        ("k4", "[[discard]]To make inverse sine a true function with one output, we must discard half the circle.",
         0.6, "build"),
        ("k5", "[[right]]Sine keeps the right half, from −90° to 90°, where every height appears exactly once.", 0.4,
         "payoff"),
        ("k6", "[[cosine]]Cosine tracks horizontal widths; keeping the right half would [[double]]double up every "
               "width, so cosine keeps the [[upper]]upper half, from 0° to 180°.", 0.6, "build"),
        ("k7", "[[tangent]]Tangent reads slopes and keeps the open right half, where every slope appears once and 90° "
               "is never reached—the inverse tangent of [[million]]one million is 89.99994°.", 0.6, "build"),
        ("k8", "[[usual]]These ranges are the usual choice, not the only possible choice.", 0.6, "payoff"),
    ]),
    ("ZIGZAG", "chapter 3: the zigzag", [
        ("z1", "[[beyond]]What happens when you force a point beyond this boundary?", 1.2, "check"),
        ("z2", "[[walk]]Walk a point continuously round the circle.", 0.4, "build"),
        ("z3", "Because inverse sine only answers from that right half, the composition sin⁻¹(sin x) folds into a "
               "sharp [[zigzag]]zigzag.", 0.4, "payoff"),
        ("z4", "[[f120]]Feed in 120°, and inverse sine reflects it back to [[f60]]60°.", 0.5, "build"),
        ("z5", "[[ten]]Feed in 10 radians, and it lands at [[three]]3π − 10, roughly −0.575.", 0.4, "build"),
        ("z6", "[[bonus]]As a bonus: sin⁻¹ x + cos⁻¹ x is always [[ninety]]90°.", 0.6, "payoff"),
    ]),
    ("SLOPES", "chapter 4: the slopes", [
        ("s1", "[[closer]]But look closer at how this arc stretches as that height climbs.", 1.2, "build"),
        ("s2", "[[fast]]How fast does the arc grow as the height climbs?", 0.4, "check"),
        ("s3", "[[bottom]]Near height zero, the circle is nearly vertical, trading height for arc almost one to one.",
         0.5, "build"),
        ("s4", "[[peak]]Near the peak, the curvature flattens horizontally: at height 0.999, a tiny step upwards walks "
               "about [[x22]]22 times as far along the arc as it climbs.", 0.4, "payoff"),
        ("s5", "[[deriv]]That rate is the derivative 1/√(1 − x²).", 0.6, "payoff"),
        ("s6", "[[tan]]For inverse tangent, that slope simplifies cleanly to [[atan]]1/(1 + x²), leaving no trig "
               "functions behind [[notrig]]at all.", 0.4, "payoff"),
    ]),
    ("PI", "chapter 5: the climax, π", [
        ("p1", "[[key]]This derivative holds the key to our opening riddle.", 1.2, "build"),
        ("p2", "[[remember]]Remember how this geometry secretly calculates π?", 0.4, "check"),
        ("p3", "[[area]]The area under 1/(1 + x²) from zero to one equals tan⁻¹(1), which is exactly [[quarter]]π/4.",
         0.4, "payoff"),
        ("p4", "[[expand]]Expanding this curve yields 1 − 1/3 + 1/5 − 1/7, continuing forever to reach [[reach]]π/4.",
         0.6, "build"),
        ("p5", "[[madhava]]This discovery belongs to Madhava of Kerala around 1400, more than 250 years before "
               "[[gregory]]Gregory in 1671 and Leibniz in 1673.", 0.6, "build"),
        ("p6", "[[slow]]It converges slowly: summing 1,000 terms yields [[t3]]3.1406.", 0.4, "payoff"),
    ]),
    ("NEXT", "the next video as an open question", [
        ("x1", "[[puzzle]]Consider this puzzle: tan⁻¹(1/2) is 26.565…° and tan⁻¹(1/3) is 18.434…°, two infinite "
               "decimals that never settle, yet together they combine into exactly [[f45]]45°.", 1.6, "close"),
        ("x2", "[[why]]Why?", 0.4, "close"),
    ]),
]

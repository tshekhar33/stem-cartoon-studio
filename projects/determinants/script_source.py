"""Narration for "Determinants Are Way Weirder Than You Think" (package 2): YouTube Studio's voice-over, word for word,
as the owner chose it on 27 Nov 2026: hook version 1 ("The Physical Law Broken"), then the outline's voice-over beat
by beat (research/studio_voiceover.txt, as pasted). tools/check_script.py checks the words against the pasted text.
The lines Claude would query are in research/STUDIO-AI-REVIEW.md for the owner to decide; none is changed here.

SPELL gives how the voice says the few symbols, longest first; cue tags are never spelled. The recording script
(audio/ELEVENLABS-SCRIPT.md) is fully spelled; the planned timing counts the spoken words.

Fields: (id, text, pause_before_seconds, kind). [[tag]] marks the spoken word that triggers a visual
(design/STORYBOARD.md). Tags never equal a sentence id.
"""
import re

TAIL_END_SCREEN = 12.0       # a short end screen: the owner asked not to stretch the music there
FILM_TARGET = 210.0          # the owner asked for a 3:30 film (27 Nov 2026)

SPELL = [
    ("2D", "two D"),
    ("3D", "three D"),
]
SAY = dict(SPELL)
TTS_SPELL = tuple(k for k, _ in SPELL)


def spell(text):
    """Spell the symbols for the voice; cue tags ([[d3]]) are left untouched."""
    parts = re.split(r"(\[\[[a-z0-9_]+\]\])", text)
    for i in range(0, len(parts), 2):
        for k, v in SPELL:
            parts[i] = parts[i].replace(k, v)
    return "".join(parts)


ACTS = [
    ("HOOK", "hook version 1: the physical law broken", [
        ("h1", "[[drag]]Drag this vector across the axis, and the area [[flat]]flattens to zero.", 0.3, "hook"),
        ("h2", "Keep pushing, and space [[flips]]flips inside out.", 0.3, "hook"),
        ("h3", "Linear algebra says this shape has an area of [[neg4]]negative four.", 0.4, "hook"),
        ("h4", "[[noneg]]But negative area shouldn't exist in our physical universe.", 0.4, "hook"),
        ("h5", "What does it actually mean when a [[matrix]]matrix turns space into its own [[mirror]]mirror reflection?",
         0.4, "hook"),
    ]),
    ("AREA", "chapter 1: the area machine", [
        ("a1", "[[brackets]]Forget the brackets for a second.", 1.2, "build"),
        ("a2", "Start with a [[unit]]unit square of area one.", 0.4, "build"),
        ("a3", "Apply any transformation, and that square [[stretch]]stretches into a parallelogram.", 0.4, "build"),
        ("a4", "That's all a [[det1]]determinant is: a single [[factor]]scaling factor telling you how much the original "
               "area grew or shrunk.", 0.4, "payoff"),
        ("a5", "When you subtract the excess [[corners]]corner boxes from the [[outer]]outer rectangle, you aren't doing "
               "messy algebra.", 0.6, "build"),
        ("a6", "You're cutting away [[scrap]]scrap paper.", 0.3, "build"),
        ("a7", "What's left behind is the exact [[footprint]]footprint of your new grid.", 0.3, "payoff"),
        ("a8", "Cutting scrap paper makes sense for [[positive]]positive numbers.", 0.8, "build"),
        ("a9", "But what happens to that paper when your vectors [[swap]]swap sides?", 0.3, "check"),
    ]),
    ("HAND", "chapter 2: the handedness trap", [
        ("o1", "[[order]]Look at the order.", 1.2, "build"),
        ("o2", "Sweeping from [[blue]]blue to [[orange]]orange turns [[ccw]]counter-clockwise.", 0.3, "build"),
        ("o3", "In physics, that's standard [[posrot]]positive rotation.", 0.3, "build"),
        ("o4", "Your [[thumb]]thumb points right at you.", 0.3, "payoff"),
        ("o5", "[[cross]]Cross them over, and the clock [[reverses]]reverses.", 0.6, "build"),
        ("o6", "To follow the same sweep, your right hand has to [[upside]]flip upside down.", 0.3, "build"),
        ("o7", "A negative determinant isn't negative [[footage]]square footage.", 0.4, "build"),
        ("o8", "It's an [[alarm]]alarm bell warning you that space has been flipped into a [[lefty]]left-handed world.",
         0.3, "payoff"),
        ("o9", "So flipping space [[inverts]]inverts the sign.", 0.8, "build"),
        ("o10", "But what happens if you stop [[halfway]]halfway, right on the boundary?", 0.3, "check"),
    ]),
    ("ZERO", "chapter 3: the black hole of space", [
        ("c1", "When the determinant hits [[hitzero]]zero, the area vanishes.", 1.2, "build"),
        ("c2", "But the [[scary]]scary part isn't zero area.", 0.3, "build"),
        ("c3", "It's the [[collapse]]collapse of information.", 0.3, "build"),
        ("c4", "Millions of independent coordinates on the plane are [[smashed]]smashed onto a single line.", 0.3,
         "build"),
        ("c5", "There is [[noback]]no coming back.", 0.3, "payoff"),
    ]),
    ("FLIP", "the climax: flipped through the third dimension", [
        ("c6", "[[payoff]]Here is the payoff: a negative determinant in 2D isn't an imaginary realm.", 1.2, "build"),
        ("c7", "It's what happens when you view a 2D sheet after someone [[flipover]]flipped it over in the third "
               "dimension.", 0.3, "build"),
        ("c8", "The mirror reflection was an [[extra]]extra physical dimension all along.", 0.3, "payoff"),
        ("c9", "[[noformula]]Determinants don't calculate formulas.", 0.8, "build"),
        ("c10", "They measure how many dimensions your transformation preserved, and which way your universe is "
                "[[facing]]facing.", 0.3, "payoff"),
    ]),
    ("NEXT", "the next video as an open problem", [
        ("x1", "In 3D, [[three]]three vectors create a volume called a [[ppd]]parallelepiped.", 1.4, "close"),
        ("x2", "But there is a bizarre vector shortcut that calculates this entire 3D volume using only a flat "
               "[[crossp]]cross-product.", 0.3, "close"),
        ("x3", "If the cross-product makes a [[perp]]perpendicular vector, how does multiplying it back give you "
               "[[pure]]pure volume?", 0.4, "close"),
        ("x4", "We solve that geometric paradox [[here]]right here.", 0.4, "close"),
    ]),
]

"""Narration for "1/2 = 3 (And It's Not A Trick)" (package 4, "The Verified Paradox"): YouTube Studio's voice-over,
word for word, as the owner chose it on 28 Nov 2026: the outline built from hook version 2 ("The Transmission
Inversion"), beat by beat (research/studio_voiceover.txt, as pasted). tools/check_script.py checks the words against
the pasted text. The lines Claude would query are in research/STUDIO-AI-REVIEW.md for the owner to decide; none is
changed here.

The maths: arithmetic on a clock of n hours (the integers mod n). On a 5-hour clock 2 x 3 = 6 = 1, so 3 is the number
that undoes doubling: 1/2 = 3. On a 6-hour clock 2 x k is always 0, 2 or 4, so 1/2 does not exist.

SPELL gives how the voice says symbols (none: Studio wrote every number as words). Cue tags are never spelled.

Fields: (id, text, pause_before_seconds, kind). [[tag]] marks the spoken word that triggers a visual
(design/STORYBOARD.md). Tags never equal a sentence id.
"""
import re

TAIL_END_SCREEN = 12.0       # the end screen; the owner asked not to stretch music there (27 Nov 2026)
QUESTION_HOLD = 4.0          # the film ends on p4's open question: a short hold on the √−1 tease before the end screen
FILM_TARGET = None           # no length asked for: natural pauses only (see research/STUDIO-AI-REVIEW.md, length)

SPELL = []
SAY = dict(SPELL)
TTS_SPELL = tuple(k for k, _ in SPELL)


def spell(text):
    """Spell the symbols for the voice; cue tags are left untouched."""
    parts = re.split(r"(\[\[[a-z0-9_]+\]\])", text)
    for i in range(0, len(parts), 2):
        for k, v in SPELL:
            parts[i] = parts[i].replace(k, v)
    return "".join(parts)


ACTS = [
    ("HOOK", "the transmission inversion (hook version 2, as the outline restates it)", [
        ("h1", "You take one [[object]]object, cut it in [[cut]]half, and get [[zp5]]zero-point-five.", 0.3, "hook"),
        ("h2", "But on this [[scale]]scale, half balances exactly with [[three_units]]three whole units.", 0.3, "hook"),
        ("h3", "No camera [[tricks]]tricks, and no illegal [[cheats]]algebra cheats.", 0.3, "hook"),
        ("h4", "Every single step here is mathematically [[verified]]verified.", 0.4, "hook"),
        ("h5", "If dividing by two doesn't make things [[smaller]]smaller, standard arithmetic has been "
               "[[hiding]]hiding something from you.", 0.3, "hook"),
        ("h6", "What fundamental [[rule]]rule has to break before half becomes [[becomes3]]three?", 0.3, "hook"),
    ]),
    ("CLOCK", "chapter 1: the hidden clockwork", [
        ("k1", "Think about how regular [[wall]]clocks work.", 1.2, "build"),
        ("k2", "Add [[add5]]five hours to ten on a standard wall clock, and you don't get [[fifteen]]fifteen—you get "
               "[[get3]]three.", 0.3, "build"),
        ("k3", "We do this everyday without batting an eye.", 0.3, "build"),
        ("k4", "Now, look at a system with only [[five_nums]]five numbers: zero through [[four]]four.", 0.6, "build"),
        ("k5", "If you walk [[walk3a]]three steps, and then [[walk3b]]another three steps, you've taken [[six]]six "
               "steps total.", 0.3, "build"),
        ("k6", "But on this dial, six is just [[six_one]]one.", 0.3, "payoff"),
        ("k7", "Because the dial [[wraps]]wraps around every five units, two groups of three land squarely on "
               "[[lands1]]one.", 0.6, "build"),
        ("k8", "In this closed world, two times three [[isnt6]]isn't six.", 0.3, "build"),
        ("k9", "Two times three equals [[equals1]]one.", 0.3, "payoff"),
        ("k10", "That means three is the exact number you multiply two by to return back to your "
                "[[start]]starting point.", 0.4, "build"),
        ("k11", "If multiplying two by three gives you one, what happens the moment you try to run that exact "
                "operation [[backwards]]backwards?", 0.8, "check"),
    ]),
    ("HALF", "chapter 2: the inversion trap", [
        ("d1", "In primary school, you learned that dividing is just asking: what number, multiplied by the "
               "[[bottom]]bottom, recreates the [[top]]top?", 1.2, "build"),
        ("d2", "If you want half of something, you find what times [[times2]]two equals one.", 0.3, "build"),
        ("d3", "Normally, that's [[normal]]zero-point-five.", 0.3, "build"),
        ("d4", "But on our five-point dial, zero-point-five doesn't [[noexist]]exist.", 0.3, "build"),
        ("d5", "There are no [[nodecimal]]decimal points.", 0.3, "build"),
        ("d6", "There are only whole [[positions]]positions: zero, one, two, three, and four.", 0.3, "build"),
        ("d7", "So we ask the exact same fundamental question: what [[whole]]whole number, multiplied by two, equals "
               "one?", 0.8, "check"),
        ("d8", "We just [[proved]]proved it two steps ago.", 0.3, "build"),
        ("d9", "Three times two [[wrap5]]wraps around five to land on [[land1]]one.", 0.3, "build"),
        ("d10", "That means, by the strict, rigorous [[definition]]definition of division, dividing one by two doesn't "
                "give you a [[broken]]broken piece.", 0.4, "build"),
        ("d11", "It gives you [[gives3]]three.", 0.3, "payoff"),
        ("d12", "Half is literally [[half3]]three.", 0.3, "payoff"),
        ("d13", "This works flawlessly when your dial has five hours—but watch what happens the second we add just "
                "[[onemore]]one more number to the wheel.", 0.8, "check"),
    ]),
    ("SIX", "chapter 3: the six-hour wheel", [
        ("s1", "On a [[sixclock]]six-hour clock, try to find half.", 1.2, "build"),
        ("s2", "You need a number times two that lands on [[need1]]one.", 0.3, "build"),
        ("s3", "Test them: [[t2]]two, [[t4]]four, [[t0]]zero, [[t2b]]two, [[t4b]]four, [[t0b]]zero.", 0.3, "build"),
        ("s4", "You can test [[forever]]forever, and you will never hit one.", 0.3, "build"),
        ("s5", "The dial [[skips]]skips it entirely.", 0.3, "build"),
        ("s6", "On a six-point wheel, division completely [[breaks]]breaks.", 0.4, "build"),
        ("s7", "Half does not equal [[not3]]three.", 0.3, "build"),
        ("s8", "Half does not equal [[anything]]anything.", 0.3, "payoff"),
        ("s9", "Division is physically [[impossible]]impossible here.", 0.3, "build"),
    ]),
    ("ANSWER", "the climax: division is a partner, and primes always have one", [
        ("p1", "Here is the answer to the [[paradox]]paradox: our intuition breaks because we assume division is "
               "about [[cutting]]cutting things into smaller pieces.", 1.2, "build"),
        ("p2", "In reality, division is about finding an inverse [[partner]]partner.", 0.4, "payoff"),
        ("p3", "And in finite systems, that partner only exists when the clock size is a [[prime]]prime number.", 0.4,
         "payoff"),
        ("p4", "Once you accept that primes turn fractions into [[integers]]integers, an even weirder door opens: what "
               "happens when you try to take the [[sqrt]]square root of negative one on this dial?", 0.8, "check"),
    ]),
]

# Studio's last beat (the next video's pitch) was not in the owner's recording of 28 Nov 2026: the narration ends on
# p4's question. It is kept here so the word-for-word check still covers Studio's whole text; the film, the timing and
# the captions use ACTS only.
NOT_RECORDED = [
    ("NEXT", "the next video as an open problem", [
        ("x1", "In normal math, the square root of negative one requires inventing [[imaginary]]imaginary numbers.",
         1.2, "close"),
        ("x2", "But on a five-hour clock, you don't need imaginary numbers [[noneed]]at all.", 0.3, "close"),
        ("x3", "In fact, negative one has [[tworoots]]two perfectly real square roots sitting right in "
               "[[plain]]plain sight.", 0.4, "close"),
    ]),
]

ALL_ACTS = ACTS + NOT_RECORDED

"""Single source of truth for the narration of 'Why the Derivative of x^3 Is 3x^2'.

Every sentence has a stable id. Inline markers [[tag]] precede the spoken word that triggers a visual
(word-level cue). tools/build_script.py turns this into script.md, captions.srt and audio/timing.json.
Numbers are written as they are spoken. All values verified by tools/verify_math.py.

Fields: (id, text, pause_before_seconds, kind)
  kind: 'hook' fast delivery | 'body' normal | 'hold' = followed by an intentional silent beat (pause_before of NEXT line)
"""

ACTS = [
    ("HOOK", "bet and promise", [
        ("h1", "A cube, [[side]]two units on each side. [[vol]]Volume: eight.", 0.25, "hook"),
        ("h2", "[[push]]Push its far faces out by [[hund]]one hundredth. How much volume does that add?", 0.20, "hook"),
        ("h3", "The new volume is [[count]]eight point one two oh six oh one.", 1.10, "hook"),
        ("h4", "And [[pt12]]point one two of that gain sits in just [[slabs3]]three thin slabs.", 0.25, "hook"),
        ("h5", "Three faces, [[not6]]not six. [[why]]That is why the derivative of x cubed is three x squared.", 0.30, "hook"),
    ]),
    ("A1", "the small case works", [
        ("a1", "Each slab is [[two1]]two by [[two2]]two, and [[thick]]one hundredth thick.", 0.70, "body"),
        ("a2", "[[four]]Four times point oh one: point oh four. [[three]]Three slabs: [[sum12]]point one two.", 0.40, "body"),
        ("a3", "I memorized this rule in Class eleven, and never once asked why it was a three.", 0.55, "body"),
        ("a4", "But the cube really gained point one two oh six oh one. [[miss]]Point oh oh oh six oh one is missing.", 0.50, "body"),
    ]),
    ("A2", "the harder case breaks it, then the accounting closes", [
        ("b1", "[[zoom]]Zoom in on the corner.", 0.80, "body"),
        ("b2", "Where two slabs meet, there is a thin [[rod]]rod: two by point oh one by point oh one.", 0.45, "body"),
        ("b3", "[[rods3]]Three rods: point oh oh oh six.", 0.40, "body"),
        ("b4", "Where all three meet, a [[speck]]speck: one hundredth cubed. One millionth.", 0.45, "body"),
        ("b5", "Slabs, rods, speck. [[close]]Add them up, and the missing volume is exactly accounted for.", 0.45, "body"),
    ]),
    ("A3", "shrink the nudge", [
        ("c1", "[[shrink]]Now shrink the nudge, and divide the gain by it.", 1.20, "body"),
        ("c2", "[[r1]]A hundredth: twelve point oh six oh one.", 0.40, "body"),
        ("c3", "[[r2]]A thousandth: twelve point oh oh six oh oh one.", 0.40, "body"),
        ("c4", "[[tenth]]Shrink the nudge ten times, and the slabs shrink ten times. [[rodsh]]The rods, a hundred. [[speckh]]The speck, a thousand.", 0.45, "body"),
        ("c5", "[[twelve]]What survives is twelve: three times two squared, the area of the three slabs, per unit of nudge.", 0.60, "body"),
        ("c6", "That number is the derivative of x cubed at two.", 0.40, "body"),
    ]),
    ("A3b", "the six-faces objection", [
        ("o1", "[[obj]]Objection: a cube has six faces.", 1.00, "body"),
        ("o2", "Grow it from the center instead, and [[six]]six faces each move half as far.", 0.40, "body"),
        ("o3", "Six slabs, point oh oh five thick. Same point one two. [[same12]]Same twelve.", 0.45, "body"),
    ]),
    ("A4", "any cube", [
        ("d1", "[[sx]]Now let the side be x, not two.", 0.90, "body"),
        ("d2", "Each slab is x by x by dx. [[t1]]Three of them: three x squared dx.", 0.45, "body"),
        ("d3", "Each rod is x by dx by dx. [[t2]]Three of them: three x dx squared. [[t3]]The speck: dx cubed.", 0.45, "body"),
        ("d4", "[[div]]Divide by dx. The rods and the speck still wear a dx, so as it shrinks, [[gone]]they vanish.", 0.50, "body"),
        ("d5", "[[only]]Only three x squared survives. The derivative of x cubed is the area of three faces.", 0.80, "body"),
    ]),
    ("A5", "volume against side: the slope is the slabs", [
        ("e1", "[[plot]]Plot volume against the side.", 0.90, "body"),
        ("e2", "[[slope2]]At two, the curve climbs twelve for every one step across.", 0.45, "body"),
        ("e3", "Same twelve. [[same]]Same three slabs.", 0.45, "body"),
        ("e4", "[[at3]]At three: three times nine, twenty-seven. The slope follows the slabs, wherever the cube grows.", 0.80, "body"),
    ]),
    ("A6", "counting: the power rule, and the next question", [
        ("f1", "[[x4]]Does this work for x to the fourth? You cannot draw it, but you can count.", 0.90, "body"),
        ("f2", "[[three_fac]]x cubed is x times x times x. Hand the nudge to one factor, and the other two stay. [[choices]]Three choices, each leaving x squared.", 0.45, "body"),
        ("f3", "[[four_fac]]x to the fourth: four choices, each leaving x cubed. Four x cubed.", 0.45, "body"),
        ("f4", "[[nfac]]Any whole power n: n choices, each leaving x to the n minus one.", 0.45, "body"),
        ("f5", "Counting works for whole numbers. Roots and fractions need another argument.", 0.40, "body"),
        ("f6", "[[rect]]Next: two different lengths grow at once. Which one adds more area?", 0.90, "body"),
    ]),
]

# pacing model for planned timing (seconds). Replaced by measured timing when the locked narration exists.
PACE = {"hook": 0.37, "body": 0.42}      # seconds per syllable-weight unit group, see build_script.py
TAIL_END_SCREEN = 9.0                    # silent-narration end-screen hold after the last sentence

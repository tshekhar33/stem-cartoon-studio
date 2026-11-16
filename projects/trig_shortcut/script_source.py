"""Narration for "The Trig Shortcut That Feels Like Cheating" (working title), written for the owner to record in
ElevenLabs before the film is built (16 Nov 2026).

Built from the owner's YouTube Studio prompt chain (idea 5, package 1, hook and outline; see
research/STUDIO-AI-REVIEW.md for what was kept, changed and corrected), to the structure blueprint in
STUDIO-PLAYBOOK.md section 10 and the channel data in CHANNEL_GROWTH_PLAYBOOK.md section 8.

Spine: the chosen thumbnail (the trig table crossed out beside the unit circle) is the first frame.
  hook    the table fits in one line: sin of 0, 30, 45, 60, 90 = root 0..4 over 2 (pays off the thumbnail by 0:20)
          open loop: the angles step unevenly, the count is even; where does the counting come from?
  ch 1    the two shadows: cos = floor shadow, sin = height; Pythagoras; every quadrant is a mirror
  ch 2    the numbers: hexagon gives 1/2, Pythagoras gives root 3 over 2, the 45-degree mirror gives root 2 over 2
  ch 3    tangent on the wall: sin/cos by similar triangles; the tangent row; 90 degrees is division by zero
  ch 4    climax: double the angles, their shadows cut the floor into four equal steps; sin^2 = half the gap
  close   handoff: flip one sign and the circle becomes a hyperbola (end screen: the hyperbolic functions film)

Gates: hook_lint.py, structure_lint.py (on audio/timing.planned.json), tools/verify_math.py.
[[tag]] marks the spoken word that triggers a visual (design/STORYBOARD.md).
Fields: (id, text, pause_before_seconds, kind). A pause of 1.4 s or more marks a payoff silence or a picture-only
beat: the edit inserts it even if the recording runs on (the voice is cut at the sentence boundary and the later
cues shift with it).
"""

TAIL_END_SCREEN = 15.0

ACTS = [
    ("HOOK", "the table fits in one line", [
        ("h1", "[[table]]Every sine and cosine on this table, you were told to memorize.", 0.4, "hook"),
        ("h2", "[[cross]]You never had to. [[line]]All of it fits in one line.", 0.4, "hook"),
        ("h3", "[[ang]]Write the five famous angles. [[roots]]Under them, the square roots of zero to four, "
               "[[over2]]all over two.", 0.5, "hook"),
        ("h4", "[[simp]]Simplify, and that's every sine on the sheet.", 0.4, "hook"),
        ("h5", "[[rev]]Read it backwards, and that's every cosine.", 0.4, "payoff"),
        ("h6", "[[steps]]But the angles step unevenly: thirty, then fifteen, fifteen, thirty. [[count]]And the roots "
               "still count up in perfect order.", 1.6, "hook"),
        ("h7", "[[q]]Why should uneven angles count so neatly?", 0.5, "hook"),
        ("h8", "[[promise]]By the end, you'll see the reason hiding in one circle, and you won't need the table "
               "again.", 0.5, "promise"),
    ]),
    ("SHADOWS", "the two shadows", [
        ("s1", "[[circle]]Here's the circle. [[radius]]Radius one.", 0.9, "build"),
        ("s2", "[[walk]]Walk a point around it, and it casts two shadows.", 0.4, "build"),
        ("s3", "[[cos]]Its shadow on the floor is the cosine. [[sin]]Its height is the sine.", 0.4, "build"),
        ("s4", "[[tri]]The radius never changes, so Pythagoras holds at every angle: [[pyth]]cosine squared plus sine "
               "squared is one.", 0.5, "payoff"),
        ("s5", "[[m150]]The point at a hundred and fifty mirrors the point at thirty: [[same]]same height, same sine, "
               "[[left]]but its shadow falls left, so the cosine is negative.", 1.6, "build"),
        ("s6", "[[signs]]Every sign rule, in every quadrant, is which side the shadow falls on.", 0.5, "payoff"),
        ("s7", "[[bridge1]]That settles the signs. But why is the sine of thirty [[half_q]]exactly one half?", 1.6,
         "check"),
    ]),
    ("NUMBERS", "where the numbers come from", [
        ("n1", "[[hex]]Fit six equal triangles around the centre: a hexagon.", 0.6, "build"),
        ("n2", "[[eq]]Each has two sides of length one and a sixty-degree corner, so its third side is one too.", 0.4,
         "build"),
        ("n3", "[[p30]]The point at thirty is the top of an upright side, [[cut]]and the floor cuts that side in half. "
               "[[half]]Height: one half.", 0.4,
         "payoff"),
        ("n4", "[[leg]]Pythagoras gives its floor shadow: [[r3]]root three over two.", 1.4, "build"),
        ("n5", "[[flip]]Flip the picture across the forty-five degree line, [[swap]]and the two shadows swap: that's "
               "sixty.", 0.5, "build"),
        ("n6", "[[p45]]At forty-five, the point sits on the mirror, so its shadows are equal. [[sq2]]Two equal squares "
               "make one, [[r2]]so each shadow is root two over two.", 0.5, "build"),
        ("n7", "[[filled]]Every number on the sheet, from a hexagon, a mirror and Pythagoras.", 0.5, "payoff"),
        ("n8", "[[bridge2]]The table's last column is tangent, and tangent lives outside the circle.", 1.6, "check"),
    ]),
    ("TANGENT", "tangent on the wall", [
        ("t1", "[[wall]]Stand a wall against the circle, touching it at one point. [[touch]]Tangent means touching.",
         0.6, "build"),
        ("t2", "[[ray]]Extend the radius to the wall. [[hit]]The height where it hits is the tangent.", 0.4, "build"),
        ("t3", "[[sim]]The small triangle and the big one have the same shape, and the big one's floor is one, "
               "[[ratio]]so the tangent is sine over cosine.", 0.4, "build"),
        ("t4", "[[tanrow]]Divide the line by its reverse, and the tangent row writes itself.", 0.5, "payoff"),
        ("t5", "[[ninety]]At ninety, that's root four over root zero. [[div0]]Division by zero.", 1.6, "build"),
        ("t6", "[[t89]]At eighty-nine degrees, the ray hits the wall about fifty-seven up. [[t899]]At eighty-nine point "
               "nine, about five hundred and seventy-three.", 0.5, "build"),
        ("t7", "[[t90]]At ninety, the ray runs parallel to the wall, and they never meet. [[pic]]That's division by "
               "zero, as a picture.", 0.5, "payoff"),
        ("t8", "[[t91]]One degree further, the line through the centre hits the wall below the floor: [[neg]]the "
               "tangent jumps from huge and positive to huge and negative.", 1.6, "build"),
        ("t9", "[[bridge3]]Sine, cosine, tangent, all from one circle. [[loop]]But why does the line count so "
               "neatly?", 0.6, "check"),
    ]),
    ("COUNT", "where the counting comes from", [
        ("k1", "[[sq]]Square the sines, [[quarters]]and they climb in even quarters.", 1.6, "build"),
        ("k2", "[[double]]Now double each angle, [[drop]]and drop each doubled point to the floor.", 0.5, "build"),
        ("k3", "[[ruler]]The shadows land in four equal steps, because sixty degrees is the hexagon's corner.", 0.5,
         "payoff"),
        ("k4", "[[far]]From the far end of the floor, each doubled point is seen at the original angle, [[chord]]so the "
               "line from the near end is two sines long, [[gap]]and its shadow is two sines times a sine.", 1.6,
         "build"),
        ("k5", "[[formula]]That's the double-angle formula from your syllabus, drawn as a length.", 0.5, "build"),
        ("k6", "[[halve]]Halve each step, [[quarters2]]and you get the squares of the sines.", 0.5, "build"),
        ("k7", "[[answer]]The hexagon cuts the floor into four equal steps, [[cheat]]and the cheat line reads them "
               "off.", 0.5, "payoff"),
        ("k8", "[[nomemo]]No table. One circle.", 1.9, "payoff"),
    ]),
    ("CLOSE", "handoff", [
        ("c1", "[[bend]]Now flip one sign in the circle's equation, [[hyper]]and it opens into a hyperbola. The same two "
               "shadows become hyperbolic cosine and sine.", 1.9, "close"),
        ("c2", "[[noangle]]But on a hyperbola there's no angle to turn. [[next]]So what are they measured by?", 0.5,
         "close"),
    ]),
]

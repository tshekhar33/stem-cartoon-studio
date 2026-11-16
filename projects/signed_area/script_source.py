"""Narration for "The Calculus Secret That Drains Your Area" (working title), written for the owner to record in
ElevenLabs before the film is built (16 Nov 2026).

From the owner's Studio prompt chain (idea 5 "What Happens When Area Goes Negative?", package 1, hook option 2 "Exam
Trap", the outline), reviewed in research/STUDIO-AI-REVIEW.md, to the blueprint in STUDIO-PLAYBOOK.md section 10.
It answers the question a viewer left on the channel's biggest video (the water tank, "This Visualization Makes
Calculus Click"): what happens when the tank drains?

One curve all film long (tools/verify_math.py): a hump of area 5 above the axis, then a dip of area 8 below it.
  hook    the exam trap: 5 above, 8 below; thirteen sounds right; the integral is minus three; area can't be negative
          open loop: what is the integral counting when the curve dips below?
  ch 1    thin strips: width times a negative height is negative; the strips add to 5 - 8 = -3
  ch 2    two exam questions: the integral (-3) and the area (13, paint); cut at the crossing, flip, add: |f|
  ch 3    the curve as a car's velocity: 5 m forward, 8 m reversing; odometer 13, displacement -3
  ch 4    climax, the tank: the rate fills 5 litres, then drains 8; the running total rises to 5 and falls to -3
  close   handoff: 1/x never dips below, yet the power rule fails there (end screen: the 1/x film)

Gates: hook_lint.py, structure_lint.py (audio/timing.planned.json), tools/verify_math.py.
Fields: (id, text, pause_before_seconds, kind). A pause of 1.4 s or more marks a payoff silence or a picture-only
beat that the edit keeps even if the recording runs on.
"""

TAIL_END_SCREEN = 15.0

ACTS = [
    ("HOOK", "the exam trap", [
        ("h1", "[[wave]]What's the integral under this curve? [[plus5]]Above the axis, it holds an area of five. "
               "[[minus8]]Below the axis, an area of eight.", 0.3, "hook"),
        ("h2", "[[ask]]Add them up.", 0.6, "hook"),
        ("h3", "[[thirteen]]Thirteen sounds right. [[stamp]]It's wrong. [[minus3]]The integral is minus three.", 1.6,
         "payoff"),
        ("h4", "[[drain]]The part below the axis doesn't add to your total. It drains it.", 1.0, "hook"),
        ("h5", "[[cant]]But area can't be negative. [[tiles]]Nobody can lay minus eight tiles.", 0.4, "hook"),
        ("h6", "[[q]]So what is the integral really counting when the curve dips below?", 0.4, "hook"),
        ("h7", "[[promise]]By the end, you'll see what it counts, and why the minus sign is its most useful part.", 0.4, "promise"),
    ]),
    ("STRIPS", "width times a signed height", [
        ("s1", "[[slice]]Cut the region into thin strips.", 1.0, "build"),
        ("s2", "[[up]]On the hump, each strip is a step right times a height above the axis: positive.", 0.8,
         "build"),
        ("s3", "[[down]]In the dip, the step still goes right, but the height is below the axis, [[neg]]so the strip "
               "counts as negative.", 0.6, "build"),
        ("s3b", "[[one]]A strip a tenth wide and three high adds three tenths. [[two]]A strip a tenth wide in the dip, "
                "four below the axis, adds minus four tenths.", 0.6, "build"),
        ("s4", "[[sum]]The integral adds every strip. [[cancel]]Five, then minus eight: minus three.", 1.2, "payoff"),
        ("s5", "[[exam]]So two exam questions that sound the same have different answers.", 1.6, "check"),
    ]),
    ("TWO", "the integral and the area", [
        ("e1", "[[integral]]The integral from start to end: minus three. [[area]]The area between the curve and the "
               "axis: thirteen.", 0.5, "build"),
        ("e2", "[[paint]]Area is paint: covering both regions takes thirteen, above or below.",
         0.8, "build"),
        ("e3", "[[cut]]To get it from integrals, find where the curve crosses zero and cut there. [[flip]]Flip the dip "
               "above the axis, [[add]]and add.", 0.6, "build"),
        ("e4", "[[abs]]That's the integral of the absolute value: thirteen.", 1.2, "payoff"),
        ("e5", "[[why]]So why keep a total that can go negative at all?", 1.6, "check"),
    ]),
    ("CAR", "velocity and displacement", [
        ("m1", "[[car]]Let the curve be a car's velocity. [[fwd]]While it's above the axis, the car drives forward: "
               "five metres.", 0.6, "build"),
        ("m2", "[[rev]]Below the axis, the velocity is negative. [[reverse]]The car isn't upside down. It's "
               "reversing: eight metres back.", 1.2, "build"),
        ("m3", "[[odo]]Its odometer counts every metre: thirteen. [[where]]But where is the car now? [[behind]]Three "
               "metres behind where it started.", 1.4, "build"),
        ("m4", "[[match]]That's the integral: minus three. [[dir]]The minus sign is the direction.", 0.8, "payoff"),
    ]),
    ("TANK", "the tank that drains", [
        ("k1", "[[tank]]In my water tank video, one of you asked: what if the tank starts draining?", 1.6, "build"),
        ("k2", "[[rate]]Now the curve is the flow through the pipe. [[fill]]Positive, water flows in: five litres. "
               "[[drain2]]Below zero, the flow reverses: eight litres out.", 0.6, "build"),
        ("k3", "[[sweep]]Sweep along the curve and watch the level: [[up5]]up to five, [[down3]]then down to minus "
               "three.", 0.8, "build"),
        ("k3b", "[[peak]]The level peaks exactly where the curve crosses zero: [[stop]]the tank stops filling and "
                "starts draining.", 1.4, "build"),
        ("k3c", "[[zero]]And if the dip held exactly five, [[back]]the level would end where it began, [[moved]]though "
                "ten litres moved through the pipe.", 0.6, "build"),
        ("k4", "[[answer]]That's what the integral counts: not area, but total change, [[neg2]]and a negative rate "
               "takes away.", 1.0, "payoff"),
        ("k5", "[[final]]Area is what you paint. The integral is what you're left with.", 1.0, "payoff"),
    ]),
    ("CLOSE", "handoff", [
        ("c1", "[[next]]Now a curve that never dips below: one over x. [[rule]]The power rule finds the area under "
               "every power of x except this one, [[zero]]where it divides by zero.", 1.8, "close"),
        ("c2", "[[how]]So how do you find that area?", 0.8, "close"),
    ]),
]

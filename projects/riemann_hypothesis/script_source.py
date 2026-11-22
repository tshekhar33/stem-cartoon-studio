"""Narration for "The $1M Riemann Trap: Solved at Last?": YouTube Studio's chosen script, word for word (hook version 2
and its outline), as the owner selected it on 22 Nov 2026. Nothing in the spoken text is changed. The lines Claude
would query are listed in research/STUDIO-AI-REVIEW.md for the owner to decide; only on-screen details are corrected.

Numbers stay as Studio wrote them. SAY gives how the voice says each one (for the planned timing and the alignment);
TTS_SPELL lists the two that the recording script spells out, because a voice can read them more than one way.

Fields: (id, text, pause_before_seconds, kind). [[tag]] marks the spoken word that triggers a visual
(design/STORYBOARD.md). A pause of 1.4 s or more marks a payoff silence the edit keeps.
"""

TAIL_END_SCREEN = 15.0

SAY = {
    "20": "twenty", "2026": "twenty twenty-six", "112-year": "one-hundred-twelve-year",
    "78,498": "seventy-eight thousand four hundred ninety-eight",
    "78,628": "seventy-eight thousand six hundred twenty-eight",
    "14.13i": "fourteen point one three i", "100": "one hundred", "0.75": "zero point seven five",
    "1914": "nineteen fourteen", "1974": "nineteen seventy-four", "1989": "nineteen eighty-nine",
}
TTS_SPELL = ("14.13i", "0.75")

ACTS = [
    ("HOOK", "the 17-million-line catch, hook version 2", [
        ("h1", "[[lines]]Seventeen million lines of code just [[challenged]]challenged mathematics.", 0.3, "hook"),
        ("h2", "[[date]]On 20 November 2026, mathematician [[alpoge]]Levent Alpöge announced a [[claimed]]claimed proof.",
         0.4, "hook"),
        ("h3", "[[built]]Built alongside AI, it has been [[checked]]fully checked by computer.", 0.4, "hook"),
        ("h4", "[[timeline]]But this 112-year timeline holds a [[catch]]hidden catch.", 0.5, "hook"),
        ("h5", "[[clay]]The result is not yet accepted by the Clay Institute.", 0.4, "hook"),
        ("h6", "[[q]]Can humans ever understand the logic, or will it [[unsolved]]remain unsolved?", 0.5, "hook"),
    ]),
    ("WOBBLE", "chapter 1: the wobble and the staircase", [
        ("w1", "[[primes]]Individual primes look random, but their total count follows a [[smooth]]smooth curve with "
               "[[wobbles]]tiny wobbles.", 1.2, "build"),
        ("w2", "[[million]]At one million, the real count is [[count]]78,498.", 0.4, "build"),
        ("w3", "[[estimate]]The smooth estimate predicts 78,628.", 0.3, "payoff"),
        ("w4", "[[rh]]The Riemann Hypothesis does not predict where every individual prime lands.", 0.9, "build"),
        ("w5", "[[limits]]Instead, it limits how far the real count can [[stray]]stray from the smooth curve.", 0.4,
         "payoff"),
        ("w6", "[[loud]]The question is how loud those wobbles can get—and the answer begins with a bizarre bridge "
               "built by [[euler]]Euler.", 1.4, "check"),
    ]),
    ("EULER", "chapter 2: Euler's bridge to the zeros", [
        ("e1", "[[sum]]Euler proved a sum over all whole numbers equals a [[product]]product over primes.", 1.0, "build"),
        ("e2", "[[two]]At input two, this zeta function equals [[pi2]]pi squared over six.", 0.4, "payoff"),
        ("e3", "[[plane]]Riemann extended this across the complex plane.", 0.9, "build"),
        ("e4", "[[strip]]Inside the critical strip, the function [[drops]]drops to zero.", 0.4, "build"),
        ("e5", "[[first]]The very first zero appears at one-half plus [[z1]]14.13i.", 0.4, "build"),
        ("e6", "[[wave]]Each zero adds a single wave.", 0.9, "build"),
        ("e7", "[[combine]]Combine the first 100 waves, and the jagged prime staircase [[rebuilds]]rebuilds before your "
               "eyes—provided every zero sits in [[exact]]one exact place.", 0.4, "payoff"),
    ]),
    ("LINE", "chapter 3: the line at one half, the progress and the claim", [
        ("n1", "[[why]]Why exactly one-half?", 1.6, "check"),
        ("n2", "[[online]]A zero on the line generates a wave that grows only like the [[sqrt]]square root of x.", 0.5,
         "build"),
        ("n3", "[[offline]]But a single zero off the line adds a wave growing like x to the [[x75]]0.75—a note far too "
               "loud that [[shatters]]shatters prime distribution.", 0.4, "payoff"),
        ("n4", "[[century]]For a century, mathematicians pushed down that line.", 1.2, "build"),
        ("n5", "[[hardy]]In 1914, Hardy proved infinitely many zeros lie on it.", 0.4, "build"),
        ("n6", "[[levinson]]Levinson reached one third in 1974.", 0.3, "build"),
        ("n7", "[[conrey]]Conrey reached two fifths in 1989.", 0.3, "build"),
        ("n8", "[[trillion]]Computers checked the first ten trillion zeros, but checking points is [[notproof]]not a "
               "proof.", 0.6, "build"),
        ("n9", "[[august]]Then in August 2026, Alpöge and Furman proved at least [[twothirds]]two thirds sit on the "
               "line.", 0.4, "payoff"),
        ("n10", "[[nov]]On 20 November 2026, Alpöge claimed [[all]]all of them.", 1.0, "build"),
        ("n11", "[[lean]]The Lean check means the syntax contains no logical flaws.", 0.4, "build"),
        ("n12", "[[notyet]]But the proof is not yet accepted.", 0.4, "build"),
        ("n13", "[[prize]]The Clay prize requires two full years of publication, and right now, no human has "
                "[[explained]]explained what Claude's code actually did.", 0.4, "payoff"),
    ]),
    ("CLOSE", "the next open problem", [
        ("c1", "[[machine]]If machine verification can conquer the Riemann Hypothesis without human words, what happens "
               "when we point it at [[twin]]twin primes?", 1.6, "close"),
        ("c2", "[[open]]That problem is still wide open.", 0.4, "close"),
    ]),
]

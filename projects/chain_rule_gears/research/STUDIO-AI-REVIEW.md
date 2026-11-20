# Review of YouTube Studio's AI answers (20 Nov 2026)

Idea: "The Hidden Geometry of the Chain Rule" (Studio's first choice by watch time per click; it builds on the
channel's "Why Derivatives Are Actually Stretch Factors"). The owner chose package 3 ("The Chain Rule Is Way Weirder
Than You Think", cover text `THEY MULTIPLY?!`), hook version 2 ("The Physical Machine") and its outline.

## Decision: Studio's script is used word for word

`script_source.py` is Studio's hook version 2 and outline voice-over, all 432 words, unchanged. A check compares it
word by word with Studio's text (`research/studio_voiceover.txt`): identical. Two symbols are spelled as the voice says
them: `du/dx` is written "d-u d-x", and `u` is the letter u. Captions and the screen show du/dx.

## What changed, all off the voice-over

- **One gear train behind every number** (`gears.py`): 60, 30 and 6 teeth. One turn of gear 1 turns gear 2 twice
  (60/30); one turn of gear 2 turns gear 3 five times (30/6); so gear 3 turns 2 × 5 = 10 times. The hook's on-screen
  tags ×1, ×2, ×10 are true for it, and the sizes follow the teeth, so the fastest gear is the smallest.
- **Cover A** (Studio's package 3 design): the AI design put ×2, ×5 and ×10 on the three gears, as if each were that
  gear's own speed (then the speeds would be 2, 5 and 10, and 2 × 5 would not be what the picture shows). The rebuilt
  cover puts ×2 and ×5 on the two meshes and rings the final gear's ×10.
- **Chapter 1's walk**: Studio's screen said "+2m" and "+3m" (metres); the voice says miles. The screen uses miles.
- **Chapter 2's screen**: shows the true relation for the elliptical gears, du/dx = r₁/r₂ (the ratio of the two
  contact radii), and puts "far from the axle" on the driving gear's axle, where the voice's claim is true.
- **Chapter 3's differential**: the two paths are ×2·×3 = 6 and ×4; the differential adds them to 10, the opening's
  ×10 again. (A differential's carrier turns at the average of its inputs; a 2:1 output stage makes the sum.)
- **Length**: Studio's timestamps assume 4:00, but the script is 432 words. At this voice's speed (about 163 words a
  minute on the last two films) the narration runs about 2:45, and the film about 3:00 with the end screen.

## Lines to query (the owner decides; none is changed)

**Wrong as spoken** (the maths check lists these as NOTE lines):

| Line (planned time) | Issue | Smallest fix, if wanted |
|---|---|---|
| "The derivative d-u d-x is just the instant gear radius at that exact point of contact." (1:15) | du/dx is the ratio of the two contact radii, r₁/r₂, not one radius. | "radius" → "**ratio**" |
| "The intermediate variable u is simply the linear speed where teeth touch." (1:23) | u is the middle gear's turning (its angle). The tooth speed at a contact is shared by the two gears of one mesh; it is not u. Also "simply" (talk-down list). | "…u is simply **the turn of the middle gear**." |
| "…that intermediate speed cancels right out of the equation." (1:27) | What cancels in (dy/du)(du/dx) is du, the middle gear's turn. | "speed" → "**turn**" |
| "…standard calculus jams completely. When space itself bends, what replaces the chain rule? That answer breaks ordinary calculus entirely." (2:30–2:42) | On a curved surface the chain rule still holds: each ratio becomes a grid of numbers (a Jacobian matrix) and the grids multiply (`verify_math.py` checks this on a sphere). Nothing replaces it, and calculus does not jam. | "…onto a curved surface, and **one ratio is no longer enough**. When space itself bends, **what does the chain rule become**? That answer **takes calculus beyond single numbers**." |

**Gates and style** (true, but flagged by the lints or the channel's rules):

| Line (planned time) | Issue | Smallest fix, if wanted |
|---|---|---|
| "…our intuition expects their rates of change to simply add together." (0:30) | `hook_lint.py` FAILs "simply" in the first minute (talk-down word). | delete "simply" |
| "As we proved when exploring stretch factors…" (0:40) | That video shows it; it does not prove it. | "proved" → "**saw**" |
| "Leibniz's notation … described a cascade of physical gear ratios." (2:11) | Leibniz's notation describes ratios of small changes; the gears are our picture of it. | "it **describes** a cascade of **ratios, like gears**" |
| "…multiplies the speed of the universe behind it." (2:21) | Vague: the speed behind each link is the previous link's. | "universe" → "**link**" |

**Fine as spoken** (noted, no change): "when teeth meet far from the axle, the ratio surges" is true for the driving gear's
axle (ratio 4 at the far vertex, 1/4 at the near one, for the film's ellipses); "you haven't added three units" is
shown as ×2 then ×3 = ×6 against 2 + 3 = 5.

## Gates on the planned timing (Studio's text)

- `hook_lint.py`: **FAIL** B8 ("simply" at 0:30). **WARN** A1 (the first sentence names gears, not a calculus term; the
  chain rule is named at 0:07, A2 PASS), **WARN** A3 (no "by the end" promise; the opening question is answered at
  1:46, "Now we can answer why…", which the rule accepts when checked by hand), **WARN** B1 (11 s of plain arithmetic in
  the first minute: the 2 + 3 walk and the double-then-triple).
- `structure_lint.py`: **WARN** S3 (159 words a minute, planned at the voice's real speed; target 130–140). PASS S1, S2
  (question at 0:16), S4 (10 pauses of 0.8 s or more), S7 (handoff at 2:36).
- `tools/verify_math.py`: 35 / 35 checks pass (every number on screen and on the covers), plus the 4 NOTE lines above.
- Titles (`title_lint.py`): "The Chain Rule Is Way Weirder Than You Think" PASS with both covers.

## Packages not used, and why

- **Package 1** ("The Calculus Shortcut That Feels Illegal", `NEVER USE ALGEBRA`), Studio's rank 1: the chosen hook and
  outline never show algebra being skipped, so the cover's promise is not paid in the first 20 seconds.
- **Package 2** (`IT'S JUST GEARS`): its payoff (the formula over the gears) is in the chosen hook at 0:07, so its
  design is cover B under the chosen title.
- **Package 4** ("How Gears Secretly Solve the Chain Rule"): Studio's rank 4.

## After the recording (20 Nov 2026)

The owner recorded Studio's text as written (voice Joseff Novak, "Calm and Professional", 2:56): every queried line is
in the recording unchanged, so the film follows Studio's words and the screen shows the true relations
(du/dx = r₁/r₂ at the contact; u labels the middle gear; the close draws the gears grinding as the voice says, with no
claim on screen). Measured gates: hook **FAIL** B8 ("simply" at 0:32), WARN A1, A3, B1; structure PASS (144 words a
minute: this voice preset reads slower than the last two recordings).

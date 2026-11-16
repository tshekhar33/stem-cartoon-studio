# Review of YouTube Studio's AI answers (16 Nov 2026)

Idea 5, "What Happens When Area Goes Negative?", answers a viewer's question on the channel's biggest video ("What if
the tank begins draining?"). The owner chose package 1's title, the covers of packages 1 and 4, hook option 2 ("Exam
Trap") and its outline.

## Decision: Studio's script is used word for word

`script_source.py` is Studio's hook option 2 and outline voice-over, all 613 words, unchanged (a script check compares
it word by word). An earlier draft rewrote it (commit 8582a2b); the owner rejected that, rightly: the owner chose this
script. Claude's role here is to build it faithfully and to flag, not to rewrite.

## What changed, all off the voice-over

- **Cover B's numbers**: the AI image said +5 and −8, the script says 3 and 5 (integral −2, area 8). The cover now
  reads +3 and −5 so the film confirms it; the design is unchanged.
- **The car's units on screen**: the outline's screens said "+30 meters", "−50 meters", then "mile marker 30" and
  "80 miles"; the voice says "eighty miles" and "negative twenty". The screens use miles throughout.
- **Every picture is true**: one curve (`curve.py`) has a hill of area exactly 3 and a valley of area exactly 5, depth
  exactly 5 at the bottom ("the curve is down here at negative five"); the car reads it at ten times the scale.
- **Cover A's strips**: the AI image stacked loose cubes; real integral strips are upright and share one width.

## Lines to query (the owner decides; none is changed)

| Line | Issue | Smallest fix, if wanted |
|---|---|---|
| "Calculus says area can be negative" (0:10) | Area itself is never negative; the integral counts area below the axis as negative ("signed area"). | "Calculus says signed area can be negative" |
| "creates negative area by simple arithmetic" (0:53) | `hook_lint.py` FAILs "simple" in the first minute (a talk-down word on the channel's list). | "…by plain arithmetic" |
| "Because calculus wasn't invented to measure carpet in a house" (2:03) | Historically, integration grew out of area problems (Archimedes onward). | "Because calculus isn't only for measuring carpet in a house" |
| "the area under the curve … it's distance traveled" (2:11) | Under a velocity curve the integral is displacement; distance is the odometer's total, as the script itself says at 2:38. | "it's how far you've moved" |
| "Here is the truth textbooks hide behind formal symbols" (3:12) | The channel's narration gate bans teacher-blame lines. | "Here is what the formal symbols are really saying" |
| "The next time you see an integral produce a negative number…" (3:34) and "Now you know what happens when area goes negative." (3:59) | Recap and wrap-up lines; the blueprint says they signal the end and lose viewers before the end screen. | Cut "Now you know what happens when area goes negative." |
| "stretches all the way to infinity, and still cannot be calculated" (4:02) | The area under 1/x from 1 to infinity is infinite; the linked 1/x film is about the power rule failing for an area that does exist (from 1 to 2). | "never goes negative, and still breaks the rule for areas?" |

## Gates on the planned timing (Studio's text)

- `hook_lint.py`: **FAIL** B8 ("simple" at 0:53); **WARN** A3 (no explicit "by the end" promise by 0:45; the opening
  question is answered at the climax, which the rule accepts when checked by hand). PASS A1, A2, B1.
- `structure_lint.py`: **WARN** S3 (146 words a minute, planned at the voice's real speed). PASS S1, S2 (question at
  0:17), S4 (10 pauses), S7.

# Review of YouTube Studio's AI answers (16 Nov 2026)

The owner ran the prompt chain from `CHANNEL_GROWTH_PLAYBOOK.md` section 9 and chose idea 5 ("Why Every Trig Identity
Collapses Into One Circle"), package 1 (title "The Trig Shortcut That Feels Like Cheating", cover "NEVER MEMORIZE
TRIG" with the trig table crossed out beside the unit circle), and sent the hook options and the outline. This file
records what the script keeps, what it changes, and the errors found.

## Kept

- The package: title, cover idea, colours (navy, cyan cosine, lime sine, yellow radius, red X).
- The cover's promise paid in the first seconds: the table is crossed out at 0:05.
- The outline's chapter order for the middle: sine and cosine as two shadows with Pythagoras, then tangent as a length
  on the touching line, then the drive to 90° (57, then 573, then parallel lines, then the sign flip).
- The handoff to the hyperbolic functions film by bending the circle into a hyperbola.

## Changed, and why

| Studio's version | Script | Why |
|---|---|---|
| The "shortcut" is never shown: the hook says "one circle replaces your cheat sheet" | The hook shows a real shortcut: sin 0°…90° = √0/2 … √4/2, cosines read backwards, tangents by dividing | The title promises a shortcut that feels like cheating. It has to be paid by 0:20, or the click feels baited. |
| Open loop: "where does tangent actually touch reality when your angle flips upside down?" | "The angles step unevenly (30, 15, 15, 30), yet the roots count 0, 1, 2, 3, 4. Why?" | One sharp question, answered at the climax (double the angles; the hexagon cuts the floor into four equal steps). |
| Climax: "the master machine", all six functions at once | The answer to the opening question, then "No table. One circle." | Six functions at once is clutter, and it answers no question asked. Cotangent, secant and cosecant are not on the cover's table. |
| A recap card at 4:10 ("The next time you face a trigonometry problem…") | Cut | It is a wrap-up cue (`structure_lint.py` S6). |
| Five to six minutes | 4:41 | Channel data: viewers watch about 1:10–2:10 whatever the length; 3–4 minute videos hold 38–42 %. |
| Formulas spoken in full | The screen shows the values; the voice points | The hyperbolic film lost viewers on formulas read aloud (2:39–3:00). |

## Errors found

**Cover image (AI-generated).** The crossed-out table has wrong values, visible around the X:
- "sin 45° = 1/2" (it is √2/2);
- "tan 45° = √2" (it is 1);
- "tan 60° = √3/2" (it is √3);
- "tat 20° = √3" (a typo, and tan 20° ≈ 0.364);
- "cos 50°" (not one of the special angles);
- several duplicate cells (cos 45° four times, sin 30° three times), and a √2/2 in the tangent column.

On a "never memorize" video, a wrong table invites "your table is wrong" comments and costs trust. `covers.py` rebuilds
the same layout with the correct 0°, 30°, 45°, 60°, 90° values, at 3840×2160. The circle half of the image was correct.

**Hook and outline.**
- "It's why most students fail trigonometry": an unsupported claim. Cut.
- "Every formula you've ever struggled with is just two shadows": an overclaim; the angle-addition formulas need a
  second picture. The script claims only what it shows (the special values, signs, the Pythagorean identity,
  tangent, the double-angle formula).
- Hook option 2, 0:25–0:30: "The angle spins to 0°: the vertical bar shrinks to nothing, and an orange line shoots off
  into infinity". Wrong: at 0° the tangent is 0; it runs off to infinity at 90°.
- Hook option 1, 0:20–0:25: "the green bar shoots outside the circle, morphing into a tangent line". Wrong: the sine
  never leaves the circle; the tangent is a different segment.
- Beat 3.2: "the ray shoots backward into the floor" and "tangent flips from positive infinity to negative infinity".
  Past 90° it is the line through the centre, extended backward, that meets the wall below the floor; and the tangent
  is undefined at 90°, going from large positive to large negative. The script says exactly that.
- Beat 3.1: "At 89.9 it's astronomical" and "the lines are running out of universe". The script gives the numbers:
  about 57 at 89° and about 573 at 89.9°.

**Data.** Studio's idea list mixes up headlines and descriptions between ideas (idea 2's headline is Feynman's trick,
idea 4's is a trig headline). It quotes 3.23 % CTR for the integration-by-parts video, while the 24-hour table gave 4.90 %
(lifetime against first-24-hours figures). Treat its numbers as rough.

## Overlap risk (for the owner)

Two existing videos cover nearly the same topic: "You Can Rebuild All of Trig From This One Circle" (3.85 % CTR,
1:39 AVD; Studio's benchmark for this idea) and "Why Memorizing Trigonometry Identities Is a Mistake" (1.26 % CTR,
22 % viewed, one of the two weakest of the last ten). The second one had 3,967 impressions, so YouTube showed the topic
widely and the packaging lost the click. This film tests the opposite packaging on the same demand, and its content
differs (the one-line shortcut, the hexagon, the wall, the doubled angles). Studio ranked the chain-rule-as-gears idea
first; it stays the next candidate.

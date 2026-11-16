# ElevenLabs script: The Calculus Secret That Drains Your Area

Paste one block per generation, in order: six blocks, one per act. Each block is under v3's 3,000-character limit.
Export MP3 at 192 kbps or higher (or WAV) and name the files `act1_hook` … `act6_close`. Sending one joined file
also works. Do not add gaps between acts: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Joseff Novak**, the voice of the trig film (or Liam, if you prefer the earlier films' voice) |
| Stability | **Natural**. "Creative" overacts the tags; "Robust" ignores them. |
| Speed | Default |

**This is Studio's script word for word** (hook option 2 and its outline, 613 words), as chosen. Keep the pause tags:
the trig recording ran at about 163 words a minute whatever the Speed setting, and the picture needs its silences.
The edit also inserts the payoff silences at sentence boundaries.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. Never speed-edit numbers. If a word changes, tell Claude: the
captions and the alignment come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]` …), and replace `[pause]` with
`<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (the exam trap (option 2))

```
Calculate the area of this wave like a normal shape, and you'll fail your calculus exam every single time.
Geometry says area is always positive.
Calculus says area can be negative, cancel out your work, or vanish entirely.
[curious] But if the math can erase physical space, what is this integral actually tracking when the curve sinks beneath the floor?
```

## Act 2: Slice (the minus sign in the slice)

```
Every integral is just an infinite sum of tiny rectangles.
Up here on the green hill, the width is a positive step forward, and the height is a positive number.
Multiply them together, and you get positive space.
But slide beneath the horizontal axis, and the rules of multiplication don't change, the geometry does.
The width step is still moving to the right, which is positive.
But the curve is down here at negative five.
Positive width times negative height creates negative area by simple arithmetic.
Your integral isn't measuring floor space; it's multiplying signed coordinates.
That's why the negative rectangle literally deletes part of your positive shape.
[long pause]
Which means on your next exam, two questions that sound completely identical will give you two completely different answers.
```

## Act 3: Two (the two different questions)

```
If a question asks for total geometric area, the painter doesn't care if the paint is above the floor or on the ceiling, it takes eight liters of paint to cover both hills.
But if the question asks for the definite integral, the red valley cancels out the green peak, leaving you with negative two.
[long pause]
To find actual geometric area, calculus requires you to cut the integral right where the curve hits zero.
You reflect the bottom half into the positive sky using absolute value bars.
If you forget to make this split, the negative half eats your positive work.
[curious] But this raises a much deeper problem: why did mathematicians create signed area in the first place?
[pause]
Because calculus wasn't invented to measure carpet in a house. It was built to track something constantly moving in time.
```

## Act 4: Car (the true purpose: net accumulation)

```
When your vertical axis is velocity, the area under the curve isn't a physical slab of dirt, it's distance traveled.
When the car drives forward at positive speed, you accumulate forward position.
But when velocity drops below zero, the car isn't upside down. It's driving in reverse.
The negative area must subtract your forward progress, or your GPS is completely useless.
[long pause]
Your odometer measures total geometric area: eighty miles driven, regardless of direction.
But your displacement, where you actually stand relative to home, is the definite integral. It has to be negative twenty.
If calculus didn't allow area to go negative, you couldn't track orbits, battery drain, or water flow in any system on earth.
[pause]
[curious] Which brings us directly to the question from the opening: what is the integral actually tracking when the curve sinks beneath the floor?
```

## Act 5: Meter (the climax and the final answer)

```
[serious] Here is the truth textbooks hide behind formal symbols: an integral is not an area calculator.
It is a net accumulation meter.
Area is just the visual picture we use on paper.
The math doesn't see squares or boundaries; it sees rate multiplied by change.
Green adds to the inventory; red draws from the inventory.
It isn't destroying physical space, it's tracking the true balance.
[long pause]
The next time you see an integral produce a negative number, don't assume you made a calculation mistake.
Don't panic and slap on absolute value signs.
Ask what the system is giving up.
The negative sign isn't an error in the math, it's the only reason calculus can model the real world.
```

## Act 6: Close (next video pitch and open problem)

```
Now you know what happens when area goes negative.
[curious] But what happens when area never goes negative, stretches all the way to infinity, and still cannot be calculated?
Click here to see calculus break down.
```

# ElevenLabs script: The Visual Proof That Makes Inverse Trig Obvious

Paste one block per generation, in order: seven blocks (the hook, Studio's five chapters and the closing question).
Each block is under v3's 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV). Sending one joined file
also works. Do not add gaps between blocks: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | Your choice. **Joseff Novak** matches "You Can Rebuild All of Trig From This One Circle", which this film follows; Dan was the Riemann voice. |
| Stability | **Natural**. "Creative" overacts the tags; "Robust" ignores them. |
| Speed | Default |

**This is Studio's voice-over word for word** (hook version 1 and its outline, 530 words), as chosen. Every piece of
maths is spelled the way the voice should say it, so no symbol can be misread: sin⁻¹(0.5) is "sine inverse of zero
point five", 1/√(1 − x²) is "one over the square root of one minus x squared", −90° is "minus ninety degrees", π/4 is
"pi over four", and so on (the full list is `SPELL` in `script_source.py`). The screen shows the notation.

**Before recording, decide the queried lines** in `research/STUDIO-AI-REVIEW.md` (the hook's last question is never
answered; "literally"; "curvature"; "belongs to Madhava"). If you change any line, tell Claude first: the script, this
file and the checks are rebuilt from `script_source.py`.

**Listen for:** "arc-sine" (one word, ARC-sine); "Madhava" (MAH-dhuh-vuh); "Kerala" (KEH-ruh-luh); "Leibniz"
(LIBE-nits); "eighty-nine point nine nine nine nine four degrees" read in full; "sixteen seventy-one" and "sixteen
seventy-three" as years. If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. Never speed-edit numbers. If a word changes, tell Claude: the
captions and the alignment come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]`), and replace `[pause]` with
`<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (hook version 1: trig in reverse)

```
Regular sine starts with an angle and gives you back a height.
Inverse sine runs in reverse: you hand it a height, and it hands back the angle.
This is trig in reverse, where the angle equals the length of this glowing arc.
At height zero point five, this arc measures pi over six, or about zero point five two four—exactly thirty degrees.
This single picture reveals why inverse sine only answers between minus ninety degrees and ninety degrees, why we call it arc-sine, and how it secretly calculates pi.
[curious] But what breaks the geometry the moment that height exceeds one?
```

## Act 2: Arc (chapter 1: trig in reverse)

```
On a circle of radius one, the angle in radians is literally the arc length.
That is why sine inverse of zero point five gives the arc pi over six, roughly zero point five two four, and why we call it arc-sine.
[pause]
Don't fall into the notation trap: sine inverse of zero point five is zero point five two four, but one over sine of zero point five is two point zero eight six, a completely different thing.
```

## Act 3: Choice (chapter 2: the choice)

```
But feeding in a height creates an immediate dilemma.
That horizontal line at height zero point five slices the circle twice, at thirty degrees and one hundred fifty degrees, and again every three hundred sixty degrees at three hundred ninety degrees and five hundred ten degrees.
Infinitely many angles share that exact height.
To make inverse sine a true function with one output, we must discard half the circle.
Sine keeps the right half, from minus ninety degrees to ninety degrees, where every height appears exactly once.
Cosine tracks horizontal widths; keeping the right half would double up every width, so cosine keeps the upper half, from zero degrees to one hundred eighty degrees.
Tangent reads slopes and keeps the open right half, where every slope appears once and ninety degrees is never reached—the inverse tangent of one million is eighty-nine point nine nine nine nine four degrees.
These ranges are the usual choice, not the only possible choice.
```

## Act 4: Zigzag (chapter 3: the zigzag)

```
[curious] What happens when you force a point beyond this boundary?
Walk a point continuously round the circle.
Because inverse sine only answers from that right half, the composition sine inverse of sine x folds into a sharp zigzag.
Feed in one hundred twenty degrees, and inverse sine reflects it back to sixty degrees.
Feed in ten radians, and it lands at three pi minus ten, roughly minus zero point five seven five.
As a bonus: sine inverse x plus cos inverse x is always ninety degrees.
```

## Act 5: Slopes (chapter 4: the slopes)

```
But look closer at how this arc stretches as that height climbs.
[curious] How fast does the arc grow as the height climbs?
Near height zero, the circle is nearly vertical, trading height for arc almost one to one.
Near the peak, the curvature flattens horizontally: at height zero point nine nine nine, a tiny step upwards walks about twenty-two times as far along the arc as it climbs.
That rate is the derivative one over the square root of one minus x squared.
For inverse tangent, that slope simplifies cleanly to one over one plus x squared, leaving no trig functions behind at all.
```

## Act 6: Pi (chapter 5: the climax, π)

```
This derivative holds the key to our opening riddle.
[curious] Remember how this geometry secretly calculates pi?
The area under one over one plus x squared from zero to one equals tan inverse of one, which is exactly pi over four.
Expanding this curve yields one minus a third plus a fifth minus a seventh, continuing forever to reach pi over four.
This discovery belongs to Madhava of Kerala around fourteen hundred, more than two hundred fifty years before Gregory in sixteen seventy-one and Leibniz in sixteen seventy-three.
It converges slowly: summing one thousand terms yields three point one four zero six.
```

## Act 7: Next (the next video as an open question)

```
Consider this puzzle: tan inverse of one half is twenty-six point five six five… degrees and tan inverse of one third is eighteen point four three four… degrees, two infinite decimals that never settle, yet together they combine into exactly forty-five degrees.
[curious] Why?
```

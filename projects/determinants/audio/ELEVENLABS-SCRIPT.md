# ElevenLabs script: Determinants Are Way Weirder Than You Think

Paste one block per generation, in order: six blocks (the hook, Studio's three chapters, the climax and the closing
question). Each block is far under the 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV). Sending one
joined file also works. Do not add gaps between blocks: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags), or the model you used for the inverse trig film |
| Voice | **The same voice and settings as the inverse trig recording** (its file name shows stability 50, similarity 75), so the channel keeps one voice |
| Speed | Default |

**This is Studio's voice-over word for word** (hook version 1 and the outline, 379 words), as chosen. Only "2D" and
"3D" are spelled ("two D", "three D") so the voice cannot misread them; the screen shows the symbols.

**Before recording, decide the queried lines** in `research/STUDIO-AI-REVIEW.md` ("any transformation", "how many
dimensions … preserved", "an extra physical dimension", "a flat cross-product"). If you change any line, tell Claude
first: the script, this file and the checks are rebuilt from `script_source.py`.

**Listen for:** "parallelepiped" (par-uh-lel-uh-PIE-ped, stress on PIE); "two D" and "three D" as letters;
"counter-clockwise" in one breath; "determinant" (dee-TER-min-ant). If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. If a word changes, tell Claude: the captions and the alignment
come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]`), and replace `[pause]` with
`<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (hook version 1: the physical law broken)

```
Drag this vector across the axis, and the area flattens to zero.
Keep pushing, and space flips inside out.
Linear algebra says this shape has an area of negative four.
But negative area shouldn't exist in our physical universe.
[curious] What does it actually mean when a matrix turns space into its own mirror reflection?
```

## Act 2: Area (chapter 1: the area machine)

```
Forget the brackets for a second.
Start with a unit square of area one.
Apply any transformation, and that square stretches into a parallelogram.
That's all a determinant is: a single scaling factor telling you how much the original area grew or shrunk.
When you subtract the excess corner boxes from the outer rectangle, you aren't doing messy algebra.
You're cutting away scrap paper.
What's left behind is the exact footprint of your new grid.
[pause]
Cutting scrap paper makes sense for positive numbers.
[curious] But what happens to that paper when your vectors swap sides?
```

## Act 3: Hand (chapter 2: the handedness trap)

```
Look at the order.
Sweeping from blue to orange turns counter-clockwise.
In physics, that's standard positive rotation.
Your thumb points right at you.
Cross them over, and the clock reverses.
To follow the same sweep, your right hand has to flip upside down.
A negative determinant isn't negative square footage.
It's an alarm bell warning you that space has been flipped into a left-handed world.
[pause]
So flipping space inverts the sign.
[curious] But what happens if you stop halfway, right on the boundary?
```

## Act 4: Zero (chapter 3: the black hole of space)

```
When the determinant hits zero, the area vanishes.
But the scary part isn't zero area.
It's the collapse of information.
Millions of independent coordinates on the plane are smashed onto a single line.
There is no coming back.
```

## Act 5: Flip (the climax: flipped through the third dimension)

```
Here is the payoff: a negative determinant in two D isn't an imaginary realm.
It's what happens when you view a two D sheet after someone flipped it over in the third dimension.
The mirror reflection was an extra physical dimension all along.
[pause]
Determinants don't calculate formulas.
They measure how many dimensions your transformation preserved, and which way your universe is facing.
```

## Act 6: Next (the next video as an open problem)

```
In three D, three vectors create a volume called a parallelepiped.
But there is a bizarre vector shortcut that calculates this entire three D volume using only a flat cross-product.
[curious] If the cross-product makes a perpendicular vector, how does multiplying it back give you pure volume?
We solve that geometric paradox right here.
```

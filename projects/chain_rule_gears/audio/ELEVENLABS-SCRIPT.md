# ElevenLabs script: The Chain Rule Is Way Weirder Than You Think

Paste one block per generation, in order: five blocks, one per act (the hook and Studio's chapters). Each block is
under v3's 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV) and name the files `act1_hook` …
`act5_close`. Sending one joined file
also works. Do not add gaps between acts: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Joseff Novak**, the voice of the trig and signed-area films |
| Stability | **Natural**. "Creative" overacts the tags; "Robust" ignores them. |
| Speed | Default |

**This is Studio's script word for word** (package 3, hook version 2 and its outline, 432 words), as chosen. Two
symbols are spelled as the voice should say them: Studio's `du/dx` is written `d-u d-x`, and `u` is the letter u.
Keep the pause tags: the last two recordings ran at about 163 words a minute whatever the Speed setting, and the
picture needs its silences. The edit also inserts the payoff silences at sentence boundaries.

**Listen for:** "d-u d-x" said as letters ("dee-you dee-ex"), "u" said as the letter, "Leibniz's" said
"LIBE-nits-iz". If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. Never speed-edit numbers. If a word changes, tell Claude: the
captions and the alignment come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]` …), and replace `[pause]` with
`<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (the gear train, hook version 2)

```
Turn this first gear once, and the middle gear turns twice.
Turn that middle gear, and the final gear spins five times.
Everyone memorizes the chain rule formula, but nobody stops to ask why rates multiply.
If intermediate changes were distances, they'd add up.
[curious] So what physical reality turns calculus into a transmission box that multiplies instead?
```

## Act 2: Linear (chapter 1: the linear illusion)

```
Our brains think in steps.
Walk two miles to a station, then three miles on a trail, and you traveled five miles.
That's addition.
In calculus, when two processes connect in sequence, our intuition expects their rates of change to simply add together.
[pause]
Functions don't add distance; they stretch space.
As we proved when exploring stretch factors, a derivative is a local scaling ratio.
If step one doubles your input and step two triples that result, you haven't added three units.
You've scaled an already stretched piece of rubber.
[long pause]
[curious] Stretching explains why two scale factors compound, but what happens when the stretching changes at every single millimeter?
```

## Act 3: Gearbox (chapter 2: the variable gearbox)

```
Real functions aren't static multipliers.
With non-linear curves, the gear ratio shifts continuously.
Picture two elliptical gears meshing.
When teeth meet far from the axle, the ratio surges; when they meet close, it crawls.
The derivative d-u d-x is just the instant gear radius at that exact point of contact.
[pause]
Look right at the contact point.
The intermediate variable u is simply the linear speed where teeth touch.
Because the contact speed must match on both gears, that intermediate speed cancels right out of the equation.
What remains isn't magic fraction canceling—it's pure mechanical transmission.
[long pause]
[curious] Canceling gear teeth works smoothly in one dimension, but what happens when you feed one gear into two directions at once?
```

## Act 4: Climax (chapter 3: the climax and the opening answer)

```
[serious] Now we can answer why calculus forces rates to multiply.
When changes happen along the same chain of dependencies, each layer scales the output of the previous layer.
Multiplication is the geometry of scaling.
[pause]
When paths split, those distinct geometric stretches add together, but within any single chain, every link multiplies the stretch of the link before it.
[pause]
That is the hidden geometry of the chain rule.
Leibniz's notation didn't invent fractions that magically cancel; it described a cascade of physical gear ratios.
When you chain two functions, you aren't laying rulers side by side.
You're building a transmission box where every link multiplies the speed of the universe behind it.
```

## Act 5: Close (final open problem)

```
Gears multiply smoothly as long as space stays flat.
But twist that transmission onto a curved surface, and standard calculus jams completely.
[curious] When space itself bends, what replaces the chain rule?
That answer breaks ordinary calculus entirely.
```

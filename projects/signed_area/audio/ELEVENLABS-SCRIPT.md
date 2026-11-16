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

**Pace.** The trig recording ran at about 163 words a minute whatever the Speed setting, so this script is shorter
(469 words) and leaves the picture its silences: keep the pause tags. The edit inserts the payoff silences at
sentence boundaries even if the voice runs on.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. Never speed-edit numbers. If a word changes, tell Claude: the
captions and the alignment come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]` …), and replace `[pause]` with
`<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (the exam trap)

```
[curious] What's the integral under this curve? Above the axis, it holds an area of five. Below the axis, an area of eight.
Add them up.
[long pause]
[serious] Thirteen sounds right. It's wrong. The integral is minus three.
[pause]
The part below the axis doesn't add to your total. It drains it.
But area can't be negative. Nobody can lay minus eight tiles.
So what is the integral really counting when the curve dips below?
By the end, you'll see what it counts, and why the minus sign is its most useful part.
```

## Act 2: Strips (width times a signed height)

```
Cut the region into thin strips.
[pause]
On the hump, each strip is a step right times a height above the axis: positive.
In the dip, the step still goes right, but the height is below the axis, so the strip counts as negative.
A strip a tenth wide and three high adds three tenths. A strip a tenth wide in the dip, four below the axis, adds minus four tenths.
[pause]
The integral adds every strip. Five, then minus eight: minus three.
[long pause]
So two exam questions that sound the same have different answers.
```

## Act 3: Two (the integral and the area)

```
The integral from start to end: minus three. The area between the curve and the axis: thirteen.
[pause]
Area is paint: covering both regions takes thirteen, above or below.
To get it from integrals, find where the curve crosses zero and cut there. Flip the dip above the axis, and add.
[pause]
That's the integral of the absolute value: thirteen.
[long pause]
[curious] So why keep a total that can go negative at all?
```

## Act 4: Car (velocity and displacement)

```
Let the curve be a car's velocity. While it's above the axis, the car drives forward: five metres.
[pause]
Below the axis, the velocity is negative. The car isn't upside down. It's reversing: eight metres back.
[long pause]
Its odometer counts every metre: thirteen. But where is the car now? Three metres behind where it started.
[pause]
That's the integral: minus three. The minus sign is the direction.
```

## Act 5: Tank (the tank that drains)

```
[warm] In my water tank video, one of you asked: what if the tank starts draining?
Now the curve is the flow through the pipe. Positive, water flows in: five litres. Below zero, the flow reverses: eight litres out.
[pause]
Sweep along the curve and watch the level: up to five, then down to minus three.
[long pause]
The level peaks exactly where the curve crosses zero: the tank stops filling and starts draining.
And if the dip held exactly five, the level would end where it began, though ten litres moved through the pipe.
[pause]
That's what the integral counts: not area, but total change, and a negative rate takes away.
[pause]
Area is what you paint. The integral is what you're left with.
```

## Act 6: Close (handoff)

```
Now a curve that never dips below: one over x. The power rule finds the area under every power of x except this one, where it divides by zero.
[pause]
[curious] So how do you find that area?
```

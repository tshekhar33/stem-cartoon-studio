# ElevenLabs script: All of Math Explained in 8 Minutes With One Number

Paste one block per generation, in order: ten blocks (the hook, the map, six stops, why the same number, and the
question at the end). Every block is far under the 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV).
Sending one joined file also works. Do not add gaps between blocks: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Dan, Friendly Relaxed, the same settings as the 1/2 = 3 and determinants recordings** (stability 50, v3), so the channel keeps one voice |
| Speed | Default |

**Drafted by Claude** to the approved outlier plan (`series/map_of_maths/OUTLIER-PLAN.md`), 1,061 words for a
film of about 7:21. Every number is written as words. Names are spelled the way they should sound: the captions keep the real
spelling (Reuleaux, Zu Chongzhi, Euler, Barbier).

**Listen for:**
- "pi" as "pie", every time;
- "Ruh-loh" (Reuleaux), "Zoo Chong-jur" (Zu Chongzhi), "Oiler" (Euler), "Bar-bee-ay" (Barbier);
- "the number i" said as the letter i ("eye");
- "three point one four one five nine" evenly, like a counter;
- a small lift on the surprises: "The sixth stops on four", "Thirty-two divided by eight is four", "Two times two equals
  minus one".

If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. If a word changes, tell Claude: the captions and the alignment
come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]`, `[amazed]`, `[warm]`), and replace
`[pause]` with `<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (six experiments, one number (0:00))

```
Geometry, algebra, calculus, probability: six experiments from six branches of maths, and none of them is about circles.
[long pause]
Five counters stop on pi.
[pause]
The sixth stops on four.
[pause]
[curious] So why is the same number hiding in every branch?
School splits them up. They're one map.
By the end you'll see where pi hides in each, and why this city's pi really is four.
Keep an eye on the map: it turns at every stop.
```

## Act 2: Map (the map of math in 30 seconds (0:29))

```
Each region asks one question.
Geometry: how far? Number theory: what can whole numbers do? Algebra: what happens when you repeat a move?
Shapes: what can roll? Calculus: what if you never stop adding? Probability: how likely?
[pause]
Six questions with nothing in common. Pip asks them all, starting with how far.
```

## Act 3: Geometry (the city where pi = 4 (0:52))

```
Here's a city of square blocks, with a fountain in the middle.
[pause]
Pip can only walk along the streets, so distance is counted in blocks.
[pause]
He marks every corner exactly four blocks from the fountain.
[long pause]
That's a circle: every point the same distance from a centre. Here, it comes out as a diamond.
[pause]
Measure it the way pi is defined: around, divided by across.
[long pause]
Around is thirty-two blocks. Across is eight.
[long pause]
[amazed] Thirty-two divided by eight is four.
[long pause]
This isn't the famous staircase trick, where pi equals four by mistake. Nothing is wrong here.
[pause]
We changed the rule for distance, and pi changed with it.
[long pause]
Switch back to straight-line distance: the diamond rounds into a circle, and the counter slides back to three point one four one five nine.
[long pause]
Pi comes from a rule for distance, and the ordinary rule gives the pi the other five regions keep finding.
[long pause]
But can you even write that pi down?
```

## Act 4: Numbers (the fraction that fakes pi (1:57))

```
Here's a fraction machine, hunting for the fraction closest to pi.
[long pause]
Three. Twenty-two over seven: two decimal places right. Three hundred thirty-three over one hundred six: four.
[long pause]
Then three hundred fifty-five over one hundred thirteen: six places, found by Zoo Chong-jur in China about fifteen hundred years ago.
[long pause]
[curious] So keep cranking. Surely one fraction is exactly pi?
[long pause]
Number theory says no. In seventeen sixty-one, Lambert proved pi is irrational: no fraction of whole numbers will ever equal it.
[pause]
Its digits never fall into a repeating pattern. You can only get closer.
[pause]
And close is plenty: NASA steers spacecraft across the solar system with fifteen decimal places.
[long pause]
So if pi can't be cut into pieces, maybe it's better as a move.
```

## Act 5: Algebra (the clock where 2 x 2 = -1 (2:52))

```
This is the pond from my last video: five lily pads, numbered zero to four, like a clock.
[pause]
Algebra is about moves. The move here: times two.
[long pause]
From one, Pip hops to two, four, then eight, which wraps to three, then six, which wraps to one. Four hops, and he's home.
[long pause]
Two hops in a row is times four.
[pause]
And on five pads, four is one step short of zero: four is minus one.
[long pause]
[amazed] So two times two equals minus one. Here, two is the square root of minus one.
[long pause]
On the number line, times minus one is a half turn, and the move that does half of that is a quarter turn: the number i.
[long pause]
So where's pi? Measure a half turn the way mathematicians measure angles, and it's exactly pi.
[long pause]
If pi measures turning, does it hide in things that roll, even when they aren't round?
```

## Act 6: Shapes (wheels that aren't round (3:48))

```
Pip slides a plank across round logs. It stays level as they roll.
[pause]
Now he swaps them for these: three corners, three curved sides.
[long pause]
[amazed] The plank still rides perfectly flat.
[long pause]
This shape is the same width in every direction, like a circle. It's a Ruh-loh triangle.
[pause]
And every full turn carries it as far as a round log of the same width: pi times the width.
[long pause]
Yes, it's built from arcs. But in eighteen sixty, Bar-bee-ay proved it for every shape of constant width: around is always pi times the width.
[pause]
You may have one in your pocket: Britain's twenty pence and fifty pence coins have constant width, so coin machines measure them like round ones.
[long pause]
So pi hides in edges. Can it hide in whole numbers, added forever?
```

## Act 7: Calculus (the infinite tower of squares (4:38))

```
Pip builds a tower of square tiles: area one, then a quarter, a ninth, a sixteenth, forever.
[long pause]
Each adds less than the last, and the total settles just under one point six five.
[pause]
Mathematicians spent decades trying to name that number. Oiler cracked it in seventeen thirty-four.
[pause]
He looked at the sine wave, which crosses zero at pi, two pi, three pi: every half turn.
[long pause]
Take one over each crossing, squared, and add them up: exactly one sixth.
[long pause]
Multiply through by pi squared, and the tiles total pi squared over six.
[pause]
That's why the counter lands on pi.
[long pause]
Remember that total. It's about to turn up somewhere with no waves at all.
```

## Act 8: Chance (pi in pure luck (5:25))

```
Two hats full of whole numbers. Pip draws one from each and asks: do they share a factor?
[pause]
Six and ten share two. Nine and fifteen share three. Seven and ten share nothing.
[long pause]
After thousands of draws, the pairs with nothing in common settle near sixty-one percent.
[long pause]
Here's why. Both numbers are even a quarter of the time, so three quarters survive the twos.
[pause]
Both are multiples of three one time in nine, so eight ninths survive the threes, and so on through every prime.
[long pause]
Multiply the survivals, and you get one over the calculus total: the tower, upside down.
[long pause]
[amazed] So the chance is six over pi squared. Pure luck, and pi falls right out.
[long pause]
Of all six, this is my favourite.
[pause]
[curious] Six regions, the same number every time. Why?
```

## Act 9: Why (why the same number keeps coming back (6:17))

```
Look back at where pi came from.
[pause]
In the city, from going around. On the pond, a half turn. The rollers turn as they roll. Oiler's wave crosses zero every half turn, and the dice inherited his answer.
[pause]
Even the fractions could only chase it: pi isn't a size you can cut up. It's how big a half turn is.
[long pause]
Wherever something turns, waves or rolls, pi turns up.
[long pause]
And the map turned a sixth at every stop. Six sixths: one full turn. Two pi.
[long pause]
[warm] Pi was never really about circles. It's about turning.
```

## Act 10: Next (which one surprised you? (6:54))

```
Which one surprised you most: the city, the fraction, the pond, the rollers, the tower or the dice? One word is enough.
[long pause]
[curious] Next week, the city where pi is four gets its own film. If a city can change pi, which pi did your school teach you?
```

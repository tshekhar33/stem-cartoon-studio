# ElevenLabs script: What Is Calculus, Really?

Paste one block per generation, in order: seven blocks, one per act. Each block stays under v3's 3,000-character limit. Export WAV, or MP3 at 192 kbps or higher, and name the files `act1_hook` … `act7_close`. Do not add gaps between acts: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3**. The bracket tags are v3 audio tags. |
| Voice | The 42 Folds voice (Adam), for series continuity |
| Stability | **Natural**. "Creative" overacts the tags; "Robust" ignores them. |
| Speed | Default |

**If a line comes out wrong**
- If a line overacts, regenerate only that line, or delete its emotion tag.
- If the voice rushes a number table, regenerate that block. Never speed-edit the numbers.

**Pause tags**

| Tag | Length | Use |
|---|---|---|
| `[short pause]` | about 0.4 s | between thoughts |
| `[pause]` | about 0.8 s | after a result the picture must show |
| `[long pause]` | about 1.2 s | the prediction beat ("What will a thousandth of a second give?") and the turn into the close |

These are not decoration: the animation needs those seconds. Keep them.

**For Multilingual v2, Turbo or Flash** (no v3):
- delete every emotion tag (`[curious]`, `[warm]` …);
- replace `[short pause]` with `<break time="0.4s" />`, `[pause]` with `<break time="0.8s" />`, and `[long pause]` with `<break time="1.2s" />`.

**Check.** The spoken words are identical to `script_source.py`. `tools/check_elevenlabs.py` checks this, so forced alignment and captions match.

## Act 1: Hook

```
[curious] A train's speedometer claims something impossible: your speed at one single instant.
[short pause]
Freeze that instant... and you hit the question that started calculus.
[short pause]
In a frozen instant, the train covers no distance in no time. And speed is distance over time.
[short pause]
Nothing over nothing. [short pause] Your calculator calls that an error. The needle says seventy-two.
[short pause]
[curious] So why does it get a number at all?
[pause]
And the odometer adds up kilometres, though the speed never holds still. What is it adding?
[pause]
[warm] Both dials run on one idea: calculus. [short pause] By the end, you'll see where the seventy-two comes from, how the odometer adds up a speed that never stops changing, and why both dials are secretly ONE dial.
```

## Act 2: Older than trains

```
[thoughtful] This frozen instant is older than trains.
[pause]
Nearly two and a half thousand years ago, the Greek thinker Zeno froze an arrow in flight. [short pause] At any single instant, he said, the arrow just sits in one place. It isn't moving. And time is made of instants. [short pause] [curious] So when does the arrow ever move?
[pause]
For two thousand years, nobody could turn that into mathematics.
[short pause]
Then Isaac Newton in England, and a few years later Gottfried Leibniz in Paris, found the same answer independently... [amused] and spent years arguing about who found it first.
[pause]
Their answer starts with a trick. [short pause] [softly] Never stand on the instant. Walk up to it.
```

## Act 3: The speedometer (derivative)

```
[calm] Here's the journey as a picture: time along the bottom, distance from the platform going up.
[short pause]
The train speeds up steadily, so the curve bends upward. This one is distance equals a quarter of t squared.
[short pause]
The instant we froze was forty seconds after leaving, with the needle on seventy-two. By then the train is four hundred metres out.
[pause]
We can't measure speed at the instant. But we can measure it over one second. [short pause] From forty to forty-one seconds, the train covers twenty point two five metres: twenty point two five metres per second.
[short pause]
Shrink the window to a tenth of a second: [short pause] twenty point zero two five.
[short pause]
A hundredth of a second: [short pause] twenty point zero zero two five.
[pause]
[curious] What will a thousandth of a second give?
[long pause]
Twenty point zero zero zero two five.
[pause]
Every window is a real division. No zeros anywhere. [short pause] And the answers are closing in on one number: twenty metres per second.
[short pause]
Twenty metres per second, times three point six, is seventy-two kilometres an hour. [short pause] [satisfied] That's the needle.
[pause]
[softly] Here's the part textbooks rush past. [short pause] We never divided by zero. We asked where the honest divisions are heading. [short pause] That destination has a name: a limit.
[pause]
Now watch the picture while the window shrinks. The line through two points swings round... and settles into the one line that just touches the curve at forty seconds.
[short pause]
Zoom in on that point, and the curve straightens out until you can't tell it from the line.
[short pause]
Its steepness is the speed at that instant. [short pause] That steepness is called the derivative.
[pause]
You can do every window at once. Over any window h, the average speed works out to twenty, plus h over four. [short pause] Shrink h, and the extra part melts away.
[short pause]
Do it for any time t, and you get speed equals t over two.
[short pause]
And the rule you memorised, that the derivative of t squared is two t? [short pause] It's this zoom, done once, for every point at the same time.
```

## Act 4: The odometer (integral)

```
Now turn the question around. [short pause] Suppose all you have is the speedometer. Can you work out how far the train went?
[short pause]
If the speed stayed fixed, it's one multiplication. On a speed graph, that's a rectangle, and its area is the distance.
[short pause]
But our train's speed climbs the whole time: a straight line, up to twenty metres per second at forty seconds.
[short pause]
So cut the forty seconds into four strips, and pretend the speed is frozen inside each one. Use the speed at the start of each strip, and you get three hundred metres. [short pause] [matter-of-fact] Too little.
[short pause]
Use the speed at the end of each strip: five hundred. [short pause] Too much.
[pause]
The truth is trapped between them. [short pause] Cut thinner. Ten strips: three hundred and sixty, and four hundred and forty.
[short pause]
A hundred strips: three hundred and ninety-six, and four hundred and four.
[pause]
The gap closes on one number. [short pause] Four hundred metres.
[pause]
And four hundred is exactly where the distance curve put the train at forty seconds. [short pause] The strips agree with the odometer.
[pause]
Adding thinner and thinner strips is the second half of calculus: the integral. [short pause] Leibniz wrote it as a tall, stretched S, for sum.
[pause]
For a straight speed line, a triangle would have done. [short pause] Calculus earns its keep when there's no triangle at all.
[short pause]
Here's the whole run to the next station: speed up, cruise, brake. And real speed wobbles all the way.
[short pause]
No shape from geometry fits that. [short pause] The strips still do. Thinner and thinner, and the total settles on two kilometres: the distance between the stations.
```

## Act 5: One dashboard (fundamental theorem)

```
So one dial is a slope, and the other is an area. [short pause] [intrigued] Here's the surprise: they're the same dial, read two ways.
[pause]
Stack the two graphs: distance above, speed below, sharing one clock.
[short pause]
Carry a lantern along the clock. [short pause] The lantern is now.
[short pause]
Below, the area behind the lantern is everything the train has covered so far. That's the odometer reading: the height of the distance curve above.
[short pause]
Now step the lantern forward, just a little. [short pause] The area grows by one thin sliver. Its height is the speed right now. Its width is the tiny step.
[pause]
So the odometer turns at exactly the rate the speedometer shows. [short pause] The slope of the top graph is the height of the bottom one.
[pause]
Slope of the distance is the speed. Area under the speed is the distance. [short pause] Differentiation and integration undo each other.
[pause]
[warm] That's the fundamental theorem of calculus. [short pause] Your textbook gives it two chapters. On a train, it's one dashboard.
[pause]
It also hands you a shortcut. To add up the speed t over two from zero to forty seconds, you don't need a single strip. [short pause] Ask which distance has t over two as its slope. [short pause] A quarter t squared. At forty: four hundred. [amused] Done.
```

## Act 6: The objection

```
Now, a fair objection. [skeptical] A real speedometer doesn't take a limit. It counts wheel turns over a short window, a fraction of a second, and divides. That's an average!
[pause]
[warm] You're right, and that's the honest footnote. [short pause] One reason a needle can trail a little behind a hard brake is that it's always reporting the last window.
[short pause]
Calculus is why that average is worth trusting. It says exactly what the averages approach, and how far off any window can be. [short pause] For our train, a window of h seconds is off by h over four metres per second. [short pause] A tenth of a second is off by just two and a half centimetres per second.
```

## Act 7: Close

```
[softly] So, back to the frozen instant. [short pause] At that instant, the train really does move zero metres in zero seconds. [short pause] Seventy-two isn't a division at all. It's where every honest division is heading.
[long pause]
[reflective] I used to think calculus was two chapters of formulas. [short pause] It's one idea, asked in two directions. [short pause] How fast is it changing right now? And how much has it added up so far?
[pause]
[curious] Next time: if speed is the slope of distance, what's the slope of speed, and why does your stomach feel it when the train brakes?
[short pause]
[friendly] Tell me in the comments: when the train brakes to a stop at the next station, what does the speedometer read, and what is the odometer doing at that moment?
[pause]
[warm] Neutron and Numbers. [short pause] Making the complex, simple.
```

# ElevenLabs script: 1/2 = 3 (And It's Not A Trick)

Paste one block per generation, in order: six blocks (the hook, Studio's three chapters, the climax and the next
video's question). Each block is far under the 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV).
Sending one joined file also works. Do not add gaps between blocks: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Dan, Friendly Relaxed, the same settings as the determinants recording** (its file name shows stability 50, v3), so the channel keeps one voice |
| Speed | Default |

**This is Studio's voice-over word for word** (the outline from hook version 2, 520 words), as chosen. Every number is
already written as words, so nothing needs spelling.

**Before recording, decide the queried lines** in `research/STUDIO-AI-REVIEW.md`. One line is wrong as worded (act 5,
"that partner only exists when the clock size is a prime number": half also exists on a 9-hour clock). Its smallest
fix is printed under act 5; paste that block instead if you accept it. If you change any line, tell Claude: the
script, this file and the checks are rebuilt from `script_source.py`.

**Listen for:** "zero-point-five" read as "zero point five", not "zero five"; "six-hour" and "five-hour" as "six hour"
and "five hour"; "Two times three equals one" with a small lift on "one" (it is the surprise); the list "two, four,
zero, two, four, zero" evenly spaced, like a machine ticking. If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. If a word changes, tell Claude: the captions and the alignment
come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]`, `[amazed]`), and replace
`[pause]` with `<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (the transmission inversion (hook version 2, as the outline restates it))

```
You take one object, cut it in half, and get zero-point-five.
But on this scale, half balances exactly with three whole units.
No camera tricks, and no illegal algebra cheats.
Every single step here is mathematically verified.
If dividing by two doesn't make things smaller, standard arithmetic has been hiding something from you.
[curious] What fundamental rule has to break before half becomes three?
```

## Act 2: Clock (chapter 1: the hidden clockwork)

```
Think about how regular clocks work.
Add five hours to ten on a standard wall clock, and you don't get fifteen—you get three.
We do this everyday without batting an eye.
Now, look at a system with only five numbers: zero through four.
If you walk three steps, and then another three steps, you've taken six steps total.
But on this dial, six is just one.
Because the dial wraps around every five units, two groups of three land squarely on one.
In this closed world, two times three isn't six.
Two times three equals one.
That means three is the exact number you multiply two by to return back to your starting point.
[pause]
[curious] If multiplying two by three gives you one, what happens the moment you try to run that exact operation backwards?
```

## Act 3: Half (chapter 2: the inversion trap)

```
In primary school, you learned that dividing is just asking: what number, multiplied by the bottom, recreates the top?
If you want half of something, you find what times two equals one.
Normally, that's zero-point-five.
But on our five-point dial, zero-point-five doesn't exist.
There are no decimal points.
There are only whole positions: zero, one, two, three, and four.
[pause]
[curious] So we ask the exact same fundamental question: what whole number, multiplied by two, equals one?
We just proved it two steps ago.
Three times two wraps around five to land on one.
That means, by the strict, rigorous definition of division, dividing one by two doesn't give you a broken piece.
It gives you three.
Half is literally three.
[pause]
[curious] This works flawlessly when your dial has five hours—but watch what happens the second we add just one more number to the wheel.
```

## Act 4: Six (chapter 3: the six-hour wheel)

```
On a six-hour clock, try to find half.
You need a number times two that lands on one.
Test them: two, four, zero, two, four, zero.
[amazed] You can test forever, and you will never hit one.
The dial skips it entirely.
On a six-point wheel, division completely breaks.
Half does not equal three.
Half does not equal anything.
Division is physically impossible here.
```

## Act 5: Answer (the climax: division is a partner, and primes always have one)

```
Here is the answer to the paradox: our intuition breaks because we assume division is about cutting things into smaller pieces.
In reality, division is about finding an inverse partner.
And in finite systems, that partner only exists when the clock size is a prime number.
[pause]
[curious] Once you accept that primes turn fractions into integers, an even weirder door opens: what happens when you try to take the square root of negative one on this dial?
```

**The same block with the smallest fix** (the prime line; paste this one instead if you accept it):

> Here is the answer to the paradox: our intuition breaks because we assume division is about cutting things into smaller pieces.
> In reality, division is about finding an inverse partner.
> And in finite systems, that partner exists for every number only when the clock size is a prime number.
> [pause]
> [curious] Once you accept that primes turn fractions into integers, an even weirder door opens: what happens when you try to take the square root of negative one on this dial?

## Act 6: Next (the next video as an open problem)

```
In normal math, the square root of negative one requires inventing imaginary numbers.
But on a five-hour clock, you don't need imaginary numbers at all.
[curious] In fact, negative one has two perfectly real square roots sitting right in plain sight.
```

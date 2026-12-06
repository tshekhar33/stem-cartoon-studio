# ElevenLabs script: This Fraction Fakes π to 6 Decimal Places (map-of-maths film 2)

Paste one block per generation, in order: five blocks (the hook, the measuring game, how close, the game no fraction
can win, the next question). Every block is far under the 3,000-character limit. Export MP3 at 192 kbps or higher (or
WAV). Sending one joined file also works. Do not add gaps between blocks: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Dan, Friendly Relaxed, the same settings as the hub and film 1** (stability 50, similarity 75), so the series keeps one voice |
| Speed | Default |

**Drafted by Claude** to the series brief, 431 words for a film of about 3:30 (`series/map_of_maths/SERIES-PLAN.md`,
film 2). Every number is written as words. One name is spelled the way it should sound: "Zoo Chong-jur" is Zu Chongzhi
(the captions keep the real spelling).

**Listen for:**
- "pi" as "pie", every time;
- "Zoo Chong-jur" (Zu Chongzhi, a Chinese name);
- "two hundred and ninety-two" said clearly, both times;
- "three fifty-five over one thirteen" as "three-fifty-five over one-thirteen";
- a small lift on the surprises: "and jams", "two hundred and ninety-two times", "never a fraction of its side".

If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]`, `[amazed]`), and replace
`[pause]` with `<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (a fraction that fakes pi (0:00))

```
This fraction fakes pi to six decimal places, yet no fraction can ever equal pi.
[pause]
Pip's machine builds fractions that converge on pi, each one closer than the last.
[amazed] Then it finds this one, seven digits right, and jams.
[pause]
[curious] So why is this one so good, and why can no fraction ever hit pi exactly?
By the end you'll see the hidden number that makes it so good, and a game that never ends.
And watch the map: it has turned again.
```

## Act 2: Game (a measuring game (0:30))

```
The machine plays a measuring game.
[pause]
Measure pi with a stick: it fits three times, with a little piece left over.
[pause]
Now measure the stick with that piece. It fits seven times, and stopping there gives twenty-two over seven.
[pause]
Measure that piece with the next, smaller leftover: it fits fifteen times, and the fraction gets closer.
[pause]
Then just once, and out comes our fraction, seven digits right.
[long pause]
[amazed] And the next piece fits two hundred and ninety-two times.
[pause]
A piece that fits two hundred and ninety-two times is tiny, so stopping just before it leaves almost nothing over. That's its secret.
[pause]
Mathematicians call this game a continued fraction.
```

## Act 3: Close (how close is close? (1:20))

```
Zoo Chong-jur found it in China fifteen hundred years ago, and called it the close ratio.
[pause]
[amazed] How close? Build a fence around the whole Earth using it instead of pi, and you'd be off by less than three and a half metres.
[long pause]
To beat it, the machine needs a bottom number over sixteen thousand. That's the jam.
```

## Act 4: Never (a game no fraction can win (1:50))

```
[curious] So could the game ever end, with nothing left over? Put your guess in the comments, then watch.
[pause]
For a real fraction, it always does: every piece is made of whole steps, and whole steps can't shrink forever.
[pause]
Try it on three fifty-five over one thirteen: three, seven, sixteen, and it stops dead.
[long pause]
Now play it on a square: measure the diagonal with the side. It fits once.
[pause]
Measure the side with what's left: it fits twice, and the leftover makes a smaller copy of the very same square.
[long pause]
[amazed] So the game repeats forever: two, two, two. The diagonal of a square is never a fraction of its side.
[long pause]
In seventeen sixty-one, Lambert proved that pi's game never ends either.
[pause]
No fraction will ever equal pi. And unlike the square's twos, pi's numbers have no known pattern: seven, fifteen, one, two hundred ninety-two, one, one, one, two.
```

## Act 5: Next (a size or a move? (3:00))

```
[curious] So pi can't be written down as a size. Maybe it's better as a move.
[pause]
Next week, a five-hour clock shows it: there, two is the square root of minus one, and pi turns out to be half a turn.
```

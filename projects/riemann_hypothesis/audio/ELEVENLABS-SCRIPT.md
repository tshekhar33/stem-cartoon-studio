# ElevenLabs script: The $1M Riemann Trap: Solved at Last?

Paste one block per generation, in order: five blocks, one per act (the hook, Studio's three chapters and the
outro). Each block is under v3's 3,000-character limit. Export MP3 at 192 kbps or higher (or WAV) and name the files
`act1_hook` … `act5_close`. Sending one joined file
also works. Do not add gaps between acts: the edit adds them.

**Settings**

| Setting | Value |
|---|---|
| Model | **Eleven v3** (the bracket tags are v3 audio tags) |
| Voice | **Joseff Novak**, the voice of the trig and signed-area films |
| Stability | **Natural**. "Creative" overacts the tags; "Robust" ignores them. |
| Speed | Default |

**This is Studio's script word for word** (hook version 2 and its outline, 383 words), as chosen. Two numbers are
spelled the way the voice should say them: Studio's `14.13i` is written "fourteen point one three i", and `0.75` is
written "zero point seven five". Everything else is as Studio wrote it, digits included; ElevenLabs reads dates and
counts well. Keep the pause tags: the picture needs its silences. The edit also inserts the payoff silences.

**Listen for:** "Alpöge" (the Turkish name: AHL-puh-geh); "Conrey" (CON-ree); "78,498" and "78,628" read in full;
"20 November 2026" read as a date. If one comes out wrong, regenerate that block.

| Tag | Length | Use |
|---|---|---|
| `[pause]` | about 0.8 s | a beat before the next idea |
| `[long pause]` | about 1.2 s | after a result the picture must show |

**If a line comes out wrong:** regenerate that block. Never speed-edit numbers. If a word changes, tell Claude: the
captions and the alignment come from this text.

**For Multilingual v2, Turbo or Flash** (no v3): delete the mood tags (`[curious]` …), and replace `[pause]` with
`<break time="0.8s" />` and `[long pause]` with `<break time="1.2s" />`.

`tools/check_elevenlabs.py` checks that these blocks speak exactly the words of `script_source.py`.

## Act 1: Hook (the 17-million-line catch, hook version 2)

```
Seventeen million lines of code just challenged mathematics.
On 20 November 2026, mathematician Levent Alpöge announced a claimed proof.
Built alongside AI, it has been fully checked by computer.
But this 112-year timeline holds a hidden catch.
The result is not yet accepted by the Clay Institute.
[curious] Can humans ever understand the logic, or will it remain unsolved?
```

## Act 2: Wobble (chapter 1: the wobble and the staircase)

```
Individual primes look random, but their total count follows a smooth curve with tiny wobbles.
At one million, the real count is 78,498.
The smooth estimate predicts 78,628.
[pause]
The Riemann Hypothesis does not predict where every individual prime lands.
Instead, it limits how far the real count can stray from the smooth curve.
[long pause]
[curious] The question is how loud those wobbles can get—and the answer begins with a bizarre bridge built by Euler.
```

## Act 3: Euler (chapter 2: Euler's bridge to the zeros)

```
Euler proved a sum over all whole numbers equals a product over primes.
At input two, this zeta function equals pi squared over six.
[pause]
Riemann extended this across the complex plane.
Inside the critical strip, the function drops to zero.
The very first zero appears at one-half plus fourteen point one three i.
[pause]
Each zero adds a single wave.
Combine the first 100 waves, and the jagged prime staircase rebuilds before your eyes—provided every zero sits in one exact place.
```

## Act 4: Line (chapter 3: the line at one half, the progress and the claim)

```
[curious] Why exactly one-half?
A zero on the line generates a wave that grows only like the square root of x.
But a single zero off the line adds a wave growing like x to the zero point seven five—a note far too loud that shatters prime distribution.
[pause]
For a century, mathematicians pushed down that line.
In 1914, Hardy proved infinitely many zeros lie on it.
Levinson reached one third in 1974.
Conrey reached two fifths in 1989.
Computers checked the first ten trillion zeros, but checking points is not a proof.
Then in August 2026, Alpöge and Furman proved at least two thirds sit on the line.
[pause]
[serious] On 20 November 2026, Alpöge claimed all of them.
The Lean check means the syntax contains no logical flaws.
But the proof is not yet accepted.
The Clay prize requires two full years of publication, and right now, no human has explained what Claude's code actually did.
```

## Act 5: Close (the next open problem)

```
[curious] If machine verification can conquer the Riemann Hypothesis without human words, what happens when we point it at twin primes?
That problem is still wide open.
```

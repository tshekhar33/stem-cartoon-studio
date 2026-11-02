# Packaging: What Is Calculus, Really?

## v2 (2 Nov 2026): current

The owner judged v1 (below) "not impressive". It was not clickworthy.

**Diagnosis.** The reference's covers work because the hero is a formula every calculus student already knows, shown broken or questioned. The viewer recognises it in a fraction of a second, then feels the conflict:
- the power rule giving x⁰/0;
- the Leibniz series;
- "is e irrational?".

v1's heroes were our own objects: 0 m / 0 s with units, a run of decimals, a dial icon. It also had too many small elements.

**v2 rule.** Each cover has:
- one famous formula, set huge in Computer Modern;
- one red provocation above it;
- one short tease below it or as an asterisk footnote;
- at most one inset;
- nothing else.

Script: `covers_v2.py`. Files: `renders/calculus_what_is_v1/covers_v2/` (the v1 files stay in `covers/`).

| Rank | Cover | Title | Copies the reference's... | Where the film pays it off |
|---|---|---|---|---|
| **1 (lead)** | This is wrong... / **0/0 = 72** / ...or is it? | **Something out of Nothing** | "This is wrong... x⁰/0 ...or is it?" with "Beauty out of Nonsense" (307K, 7×) | the hook, 0:00–0:42, then 1:19–2:28 |
| 2 | **The Fundamental Theorem**: Why do these undo each other? / The Simplest Proof* / huge red ∫ ⇄ d/dx / *requires one train | **The Fundamental Theorem of Calculus: the Simplest Proof** | "Why is π irrational? The Simplest Proof* *requires some Calculus" with "Pi is Irrational: The Simplest Proof" | the lantern and sliver, 4:34–5:44 |
| 3 | Where does this come from? / **f′(x) = lim h→0 (f(x+h) − f(x))/h** in blue / film still / *no dividing by zero | **The Derivative from a Speedometer (Limit Definition)** | "Where does this come from? π/4 = 1 − 1/3 + …" with "π/4 as an Infinite Series (Leibniz series)" | the shrinking windows, 1:38–2:28 |
| 4 (backup or Short) | Motion is impossible.* / a frozen arrow / *Zeno, 450 BC / ...calculus disagrees | **Zeno's Arrow: the Paradox Calculus Was Built to Solve** | the asterisk twist | 0:42–1:19 |

**Test & Compare.** Run 1, 2 and 3.

**Payoff timing.** The FTC cover promises a proof that arrives at 4:34. Add YouTube chapters so FTC viewers can find it. Then watch its average view duration against cover 1's before keeping it.

**Lint** (`title_lint.py`, calibrated on Median):

| Cover | Result | Why |
|---|---|---|
| 1 | WARN | The title is 24 characters. |
| 2 | FAIL | The cover load is 12, and the title repeats the cover's words. |
| 3 | FAIL | The cover load is 9. |
| 4 | WARN | — |

The failures are expected: the reference's own covers carry the same load, and the owner asked for that style. Treat this as a test, not a gate.

Run:
```
PYTHONPATH=src .venv/bin/python projects/calculus_what_is/covers_v2.py
```

---

## v1 (superseded)

Thumbnails and titles in the white-board equation style the owner pointed to on 2 Nov 2026. That channel's covers and titles work as a pair. We copy the grammar, not the channel: no face, no name and no logo of theirs. The script is `covers.py`; the files are in `renders/calculus_what_is_v1/covers/`.

## The grammar we copied

1. **Background.** A white background, nothing else.
2. **Hook line.** A red, heavy serif italic line that provokes: "This is wrong...", "Where does this come from?", "Why is ...?".
3. **Hero.** One large textbook-set equation (Computer Modern) in black or blue.
4. **Second line.** A tease or answer in red or black: "...or is it?", "The Simple Proof!".
5. **Footnote.** An asterisk that adds a twist: "*no piecewise functions", "*requires some Calculus".
6. **Inset.** A small real still from the video in the presenter's spot. Ours is a still drawn with the film's own world and character, because we have no face cam.
7. **Mark.** A teal mark in the bottom-right corner, half under the timestamp. Ours is "N&N".
8. **Title.** A short, calm phrase that does not shout the cover's hook again ("Beauty out of Nonsense", "π/4 as an Infinite Series (Leibniz series)", "Pi is Irrational: The Simplest Proof").

## Three pairs (one per Test & Compare slot)

| Slot | Cover | Title | Copies the reference's... |
|---|---|---|---|
| **A (lead)** | This is wrong... / 0 m over 0 s = 72 km/h / ...or is it? | **Speed out of Nothing** | "This is wrong... ∫x⁻¹ = x⁰/0 ...or is it?" with "Beauty out of Nonsense" (307K, 7× the channel's usual) |
| B | Where does the 72 come from? / 20.25/1, 2.0025/0.1, 0.200025/0.01, … → 20 m/s = 72 km/h / *no dividing by zero / film still | **72 km/h as a Limit (the Derivative)** | "Where does this come from?" with "π/4 as an Infinite Series (Leibniz series)" |
| C | What is calculus? / The Simplest Answer* / giant dial / 72.000000000 running off the edge / *requires one train | **Calculus: the Simplest Explanation** | "Why is e irrational? The Simple Proof!" with the giant letter, and "Why is π irrational? The Simplest Proof* *requires some Calculus" |

**Why A leads.**
- It is the closest match to the reference's best performer: a "wrong" division by zero, then doubt.
- It is the video's real hook: the train covers 0 m in 0 s at the frozen instant, yet the needle reads 72.
- The film answers the cover honestly: 72 is not 0 ÷ 0, it is where the honest divisions are heading.

**Facts.** Every number is in `FACT-CHECK.md` and `tools/verify_math.py`:
- 20.25 / 1, 2.0025 / 0.1 and 0.200025 / 0.01 m/s;
- 20 m/s = 72 km/h.

## Lint (`courses/calculus_visual_intuition/tools/title_lint.py`)

| Pair | Result | Why |
|---|---|---|
| A | WARN | The title is 20 characters, under the playbook's 40. |
| B | FAIL | The cover load is 8, over the playbook's 7. |
| C | FAIL | The cover load is 9, and the title repeats "calculus" and "simplest". |

**These results are expected.** The playbook's limits came from the Median teardown. This reference uses shorter titles and denser covers: its 85K "Pi is Irrational" cover carries the same load of 9 as our C.

**Treat it as a test.** If B or C loses its Test & Compare slot, cut them to:
- B: drop the "→ 20 m/s = 72 km/h" line.
- C: drop "The Simplest Answer*".

**Alternate title for C** if repeating the cover's words hurts: "Calculus is One Idea: the Simplest Explanation" (lint PASS, 46 characters).

## Files

- `cover_{A,B,C}_*_3840x2160.png`: 4K lossless.
- `cover_{A,B,C}_*_3840x2160.jpg`: 4K, under 2 MB.
- `cover_{A,B,C}_*_1280x720.jpg`: YouTube's recommended size.
- `feed_check_light.png`: the three pairs in a light-theme feed.
- `legibility_160px.png`: the covers at 160 px wide.

Run:
```
PYTHONPATH=src .venv/bin/python projects/calculus_what_is/covers.py
```

# Retention plan — 42 Folds to the Moon

Times are **planned** (`audio/timing.json`). The ElevenLabs read will run about 10 % faster. Every beat is keyed to a sentence id and `[[tag]]`, so the plan survives re-timing.

## The hook at 3–10 s resolution (course rule: at most 8 s of setup before the first payoff)

| Planned time | Words (id) | Visual | Carried question / value |
|---|---|---|---|
| 0:00–0:04 | h1 "One sheet of paper. A tenth of a millimetre thick." | Frame 1: a paper figure on a paper desk lifts a single sheet. A ruler callout gives "0.1 mm". **The Moon is already in frame**, a small paper cut-out in the top corner. | Object + number on screen at 0:01; the sheet and the Moon in the same frame create the question before it is asked |
| 0:04–0:08 | h2 "Fold it: two layers. Again: four. Again: eight." | Three crisp folds. The layer count pops in vermilion (2, 4, 8) and the stack's edge shows its layers. | **First micro-payoff at 0:05:** doubling made visible |
| 0:09–0:12 | h3 "…until the stack reaches the Moon?" | The camera tilts up the empty sky to the Moon, and a dashed line labelled "384,400 km" draws on. | Stakes: the distance |
| 0:12–0:16 | h4 "A thousand? A million? Lock in your guess." + 1.2 s hold | Three paper tags drop: "1,000", "1,000,000", "?". A clock ticks during the silent hold. | **Bet:** viewers commit to a number, which buys the next 15 s |
| 0:16–0:27 | h5–h7, folds 23, 27, 32 | Exponential pull-back. Each fold takes equal time and doubles the scale, while the counter races. Milestones slide past in line art: tallest building (fold 23), airliners (27), the Space Station's orbit (32). The world darkens as the column leaves the sky. | **Payoffs 1–3** at 0:16, 0:21 and 0:24. The viewer's guess is being tested live. |
| 0:27–0:30 | h8 "And at fold forty-two, … the Moon." | A beat of silence (0.5 s break), then the column touches the Moon and a vermilion **42** is stamped. | **Main payoff at about 0:29** (the title promise kept) |
| 0:30–0:36 | h9 "Real paper gives up after about a dozen folds…" | The record strip (12 folds) appears as a small inset; the inset then folds away. | Pre-empts the "you can't fold paper 42 times" objection |
| 0:36–0:42 | h10 "That forty-two is a logarithm… how many times?" | The 42 lifts off the page and becomes `log₂(Moon ÷ sheet) = 42`: the base in teal, the target in ink, the count in vermilion. | Thesis in one line; the role colours begin |
| 0:42–0:50 | h11 promise | Three paper tags preview the payoffs, each with a tiny animated icon: a seismograph needle, a speaker, a coin stack. The tags pin to the top edge (open loops). | Open loops paid at about 4:40, 5:10 and 6:30 |

## Re-hooks and open loops through the body

| Planned | Device | Opens | Closes |
|---|---|---|---|
| 0:51 | "Start forward" over a role-coloured machine | How does backwards work? | c4 (1:15) |
| 1:45 | "Now a strange one: the log of one" | Zero folds? | c10 |
| 1:55 | "Do not fold. Cut." | Negative logs | c11 |
| 2:30 | "Now the Moon, in your head" | Promise 1 from 0:45 | d10 (2:55) |
| 3:20 | "One superpower" | Why × → +? | m4 |
| 3:40 | "In sixteen fourteen…" (story turn) | What did people do before calculators? | m8 / m11 (Apollo) |
| 4:32 | The tags pinned at 0:45 fall into the scene one by one | Promise 2 (quakes, ears) | s3, s5 |
| 5:15 | "And your own senses count the same way" | A personal twist | s9 / s10 |
| 5:54 | "It comes from money" | Promise 3 (savings) | n12 |
| 7:25 | Silent return to the sheet and the Moon (no spoken recap) | Next question | end screen |

## Payoff step counts (each gets a distinct visual action and a reading hold)

- **Moon in your head:** 2¹⁰ ≈ 10³ (fold stack beside a 1,000 counter) → ten folds = three zeros (stamp) → 12.5 zeros × 10/3 (two-part slide) → 42 (stamp, callback to the hook). That is **4 steps over about 25 s**.
- **× → +:** 8 layers → ×4 → 32 → folds 3 + 2 = 5 → the rule. **4 steps.**
- **Slide rule:** two rulers → slide 2 to 3 → read 6 → Apollo. **4 steps.**
- **e:** five compounding rows, each drawn as a step chart converging to a dashed 2.718 line. **5 steps**, at about 4 s each.

## Holds policy

The reference was still for 63 % of its runtime, with holds of up to 6.4 s. Ours keep the reading pause but never freeze:

- the paper breathes, with a slight flutter of loose edges;
- a slow light sweep across the paper surface;
- ±1.5 % camera drift;
- characters blink and shift their weight.

No composition stays identical beyond 1.4 s (system rule 18). The freeze audit runs on the proof, where grain is removed.

## Known risks

1. **Definitions block (c5, about 1:20).** Three named parts at once. Mitigation: each part lifts out of the equation as it is named, with role colour and a leader to the fold stack. The same three colours then repeat in every later equation.
2. **The scales chapter is a list.** Each scale gets a different physical action: a needle trace, waves pushing paper tags, a lemon squeeze, candles. No two use the same layout.
3. **The compounding numbers (n3–n6)** come at a quick pace. Mitigation: one chart that accumulates, never a new screen.
4. **Ending.** No recap (course rule 1). The return to the sheet is silent, followed by one new question; the end screen arrives within 20 s.

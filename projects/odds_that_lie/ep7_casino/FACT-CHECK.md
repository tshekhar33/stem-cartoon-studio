# Fact check: Odds That Lie, Episode 7 (finale)

A single-zero (European) roulette wheel; a ₹1 even-money bet on red each spin.

| Claim | Status |
|---|---|
| "The casino never cheats. It still wins." | True on average: the expected value of a ₹1 bet on red is (18/37)(+1) + (19/37)(−1) = −1/37 ≈ −₹0.027 for the player |
| "Last time: a positive test, and you're probably fine." | Recap of Episode 6 (about 9%) |
| "A roulette wheel has thirty-seven pockets: eighteen red, eighteen black, and one green zero." | True for single-zero wheels. (American wheels add a double zero: 38 pockets, house edge 2/38 ≈ 5.3%) |
| "Bet on red, and you win eighteen times in thirty-seven. Just under half." | True: 18/37 ≈ 48.6% |
| "On one spin, you'd barely notice. But a casino runs millions of spins, every single day." | The chart is a simulation (numpy, seed 37): 100 spins of ±₹1 (noisy), then 1,000,000 spins drawn from the normal approximation (mean +n/37, s.d. √n for the house). Over 1,000,000 spins the house is up about ₹27,000 ± ₹1,000. "Millions every day" is an illustration of scale, not a figure for a particular casino |
| "It keeps about one rupee in every thirty-seven that's bet. Nobody has to cheat. That tiny edge never misses." | True as a long-run average: 1/37 ≈ 2.7% house edge; the law of large numbers makes the total close to it |
| The recap tiles: 1 in 6, 1 in 64, 23 people, 1 in 221, 75%, 9%, 1 in 37 | Episodes 1–7 |

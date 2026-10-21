# Fact check: Riemann + AI film

Mathematical results were recomputed in the production session (2026-10-21) by
`tools/compute_data.py` (mpmath, 30-digit precision) and a numpy sieve; the log is
`OUT/compute_data.log` (not committed). News facts and quotes were re-read from Quanta on
2026-10-21.

## Mathematics

| Claim (time) | Check |
|---|---|
| 78,498 primes up to 1,000,000 (0:00) | sieve: π(10⁶) = 78,498 |
| Gauss's guess is off by about 130 at a million (0:10–0:25) | li(10⁶) = 78,627.55, so li − π = 129.55. The curve drawn is li(x), the integral of Gauss's density 1/ln x |
| 1 + 1/4 + 1/9 + … : 1.55 after ten terms, 1.644 after a thousand, settles on π²/6 (0:37–0:51) | partial sums 1.54977 and 1.64393; π²/6 = 1.64493 |
| The same sum is a product over primes, one factor per prime; 1/12^s = 1/4^s · 1/3^s · 1 (0:51–1:11) | Euler product Σ n^(−s) = Π (1 − p^(−s))^(−1) for s > 1; 12 = 2² · 3 |
| 1/3^s = 1/3^σ · e^(−it ln 3): a size and a turn (1:17–1:40) | 3^(−s) = e^(−s ln 3) with s = σ + it |
| The arrow chain curls into 0 at s = ½ + 14.13i (1:40–1:56) | first zero ½ + 14.134725i (mpmath `zetazero(1)`); the film draws the alternating sum η(s) = (1 − 2^(1−s)) ζ(s), whose factor vanishes only on Re s = 1, so it has the same zeros inside the strip; |η(ρ₁)| = 1.6·10⁻¹⁵; the spiral uses even partial sums, which converge smoothly |
| Next zeros at 21.02 and 25.01 (1:56–2:02) | 21.022040 and 25.010858 |
| More than 12 trillion zeros checked, all on the line (2:12) | Platt and Trudgian (2021) verified RH up to height 3·10¹², about 1.236·10¹³ zeros |
| Each zero adds a wave; 100 waves snap into steps at 2, 3, 5, 7, 11 (2:20–2:35) | explicit formula: smooth curve + Σ over zeros; with 100 zero pairs the largest gap to π(x) on 1.5 ≤ x ≤ 12.5, at least 0.15 from any jump, is 0.12 |
| The real part sets how fast a wave grows: √x at ½ (1,000 at a million), x^0.9 at 0.9 (over 250,000) (2:36–2:57) | a zero ρ contributes a term of size ~x^(Re ρ)/|ρ|; 10⁶ ^ 0.5 = 1,000, 10⁶ ^ 0.9 = 251,189 |
| Riemann showed every zero is in the strip 0 to 1 (2:58) | no zeros for Re s > 1 (Euler product) and, by the functional equation, none with Re s < 0 except the trivial ones |
| 1896: Hadamard and de la Vallée Poussin ruled out the edges, giving the prime number theorem (3:03–3:08) | standard; no zeros on Re s = 1 |
| For 130 years nobody could push a straight wall in from either edge (3:08–3:17) | known zero-free regions have the form σ > 1 − c / log t (later improved to (log t)^(−2/3)(log log t)^(−1/3)), so they narrow toward Re s = 1 as t grows; the film draws them schematically |
| If the 7/8 wall holds, the error can never grow faster than about x^(7/8); 177,828 at a million (4:13–4:19) | if every zero has Re ρ ≤ θ, then π(x) − li(x) = O(x^θ log x); "about" covers the log factor. 10⁶ ^ (7/8) = 177,828 |

## News facts (Quanta, 19 Oct 2026, re-read 21 Oct)

| Claim (time) | Source |
|---|---|
| OpenAI released 722 machine-written papers this month (3:18) | Quanta and Axios. Quanta also says OpenAI announced 377 results on 6 October, so its two counts conflict; the recording says 722 |
| Two of them build walls; they don't prove the Riemann hypothesis (3:24–3:33) | Quanta: quasi-RH, zeros between 1/8 and 7/8 (first paper) and 1/12 and 11/12 (second) |
| "a surprising synthesis of well-known ideas" (3:33) | Alexander Dunn (Georgia Tech): "The proof is a surprising synthesis of well-known ideas." |
| One key piece is a 2021 formula (3:36) | Quanta: a formula Dunn and Radziwiłł proved in 2021 is a crucial ingredient |
| First paper dated 30 September, walls 1/8 and 7/8, 199 pages, verified in Lean (3:43–3:53) | Quanta |
| Five days later, a second paper: walls 1/12 and 11/12, 49 pages, not machine-checked, the only one of the 722 a person edited (3:53–4:05) | Quanta (the second paper's URL is dated 5 October) |
| Mathematicians read the shorter one (4:05) | Radziwiłł: "The reason why people look mostly at the 11/12 result is that it's shorter." |
| "In a sense, the vast majority of consequences of RH already follow from quasi-RH." (4:19–4:26) | Maksym Radziwiłł (NYU), verbatim on screen |
| Not peer reviewed yet; "horribly written" (4:27–4:31) | Radziwiłł by email: both papers "are horribly written (in a way that would lead to immediate rejection at any mathematical journal)" |
| Sarnak won't call it a theorem until people have checked every detail (4:32–4:36) | Sarnak by email: he won't consider the result "a Theorem" until humans have checked and understood all the details. Shown on screen as a paraphrase, without quotation marks |

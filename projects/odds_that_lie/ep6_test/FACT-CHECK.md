# Fact check: Odds That Lie, Episode 6

Model: the disease affects 1 person in 1,000; the test catches 99% of sick people (sensitivity) and wrongly flags 1% of healthy people (false-positive rate). "99% accurate" means both of these here.

| Claim | Status |
|---|---|
| "A ninety-nine percent accurate test says you're sick. You're probably not." | True under this model: P(sick given positive) = (0.001 × 0.99) / (0.001 × 0.99 + 0.999 × 0.01) = 0.00099 / 0.01098 ≈ 9.0% |
| "Last time: fifty percent plus fifty percent is not a hundred." | Recap of Episode 5 |
| "Say a disease affects one person in a thousand. Line up a thousand people." | The natural-frequency version of Bayes' theorem |
| "One of them is sick, and the test catches them. Nine hundred and ninety-nine are healthy." | Rounded: the sick person is caught 99% of the time |
| "But the test is wrong one time in a hundred. So about ten healthy people also test positive." | True: 1% of 999 = 9.99 ≈ 10 |
| "Now count the positives: eleven. And only one of them is actually sick. That's about nine percent!" | True: 1/11 ≈ 9.1% (exact model value 9.0%) |
| "This is Bayes' theorem. How rare the disease is matters just as much as how good the test is." | True: P(D given +) = P(+ given D) P(D) / P(+); the prior P(D) matters as much as the test (Class 12: Bayes' theorem) |
| "If the disease hit one person in a hundred instead, would a positive test be more worrying, or less?" / "More worrying! Now about half of the positives are really sick." | True: (0.01 × 0.99) / (0.01 × 0.99 + 0.99 × 0.01) = 50% (per 1,000 people: about 10 sick positives and 10 false alarms) |
| "Next, the finale: the casino never needs to cheat." | Setup for Episode 7 |

Not medical advice: the episode explains base rates; a real positive result means talking to a doctor, who will usually order a second test.

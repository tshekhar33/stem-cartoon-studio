# Fact check: Odds That Lie, Episode 1

| Claim | Status |
|---|---|
| "Roll two dice: seven comes up the most." | True for two fair six-sided dice: P(7) = 6/36 = 1/6, more than any other total |
| The hook's chart (1,000 rolls) | A real simulation (`numpy` generator, seed 2026), not drawn to order: 2: 27, 3: 45, 4: 84, 5: 114, 6: 132, **7: 164**, 8: 142, 9: 125, 10: 82, 11: 53, 12: 32. Expected for 7: about 167 |
| "Seven bits of chance that fool almost everyone." | Series framing (seven episodes) |
| "Each die has six faces. So two dice can land six times six... thirty-six different ways. And every one of them is equally likely." | True: 36 ordered outcomes (first die, second die), each 1/36 for fair dice. The grid keeps the dice distinguishable (cream and teal), which is why 1+6 and 6+1 count separately |
| "A total of two? Only one way: one and one. Twelve? Only six and six." | True |
| "But seven? One and six, two and five, three and four... and the same again, the other way round. Six ways!" | True: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) |
| "Seven stands tallest: six out of thirty-six. One roll in every six. Two or twelve? Just one in thirty-six." | True |
| "Which is more likely: a total of six, or a total of eight?" / "Neither! Five ways each." | True: 6 = (1,5), (2,4), (3,3), (4,2), (5,1); 8 = (2,6), (3,5), (4,4), (5,3), (6,2) |
| "Is six heads in a row really rarer than a random mix?" | Setup for Episode 2 (any one exact sequence of six fair flips has probability 1/64) |

# Fact check: This Fraction Fakes π to 6 Decimal Places (film 2)

Every claim in `script_source.py`, checked on 6 Dec 2026, before recording. Numbers are computed in
`verify_fraction.py` (17 checks, all PASS).

| Line | Claim | Verdict | Source |
|---|---|---|---|
| h1, g5 | 355/113 fakes π to six decimal places (seven digits right, counting the 3) | true: 3.1415929… against 3.1415926… | `verify_fraction.py` |
| h1, l2 | no fraction can ever equal π | true: π is irrational (Lambert) | below |
| h2 | the machine's fractions converge on π, each closer than the last | true: the convergents 3, 22/7, 333/106, 355/113 get 1, 3, 5, 7 digits right, and each is closer | `verify_fraction.py` |
| g2–g6 | the measuring game: π holds the stick 3 times; the stick holds the leftover 7 times; then 15, then 1, then 292 | true: π's simple continued fraction begins 3; 7, 15, 1, 292, 1, 1, 1, 2, 1, 3 | `verify_fraction.py`; [OEIS A001203](https://oeis.org/A001203) |
| g3 | stopping after 7 gives 22/7 | true: 3 + 1/7 | `verify_fraction.py` |
| g7 | a piece that fits 292 times is tiny, so stopping before it leaves almost nothing | true: the piece is 0.0000301 of the stick; 355/113's error, 0.000000267, is about 1 / (113 × 113 × 292) | `verify_fraction.py` |
| g8 | the game is called a continued fraction | true | [Wikipedia, continued fraction](https://en.wikipedia.org/wiki/Continued_fraction) |
| z1 | Zu Chongzhi found 355/113 in China about 1,500 years ago and called it the close ratio | true: Zu Chongzhi (429–500); 355/113 is his milü, "close ratio" (22/7 is his yuelü, "approximate ratio") | [MacTutor, Zu Chongzhi](https://mathshistory.st-andrews.ac.uk/Biographies/Zu_Chongzhi.html); [Wikipedia, Milü](https://en.wikipedia.org/wiki/Mil%C3%BC) |
| z2 | a fence round the whole Earth using 355/113 instead of π is off by less than 3.5 m | true: Earth's mean diameter 12,742 km × 0.000000267 = 3.40 m | `verify_fraction.py`; [NASA Earth fact sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html) (mean radius 6,371 km) |
| z3 | to beat it, a fraction needs a bottom number over sixteen thousand | true: the first fraction closer than 355/113 is 52163/16604 | `verify_fraction.py` (searched every bottom number up to 20,000) |
| p2, p2b | a real fraction's game always ends; 355/113 gives 3, 7, 16 and stops | true: Euclid's algorithm ends for whole numbers (each leftover is a whole number of steps, and they shrink) | `verify_fraction.py` |
| p3–p5 | on a square, the diagonal holds the side once; after that every leftover fits twice, and each leftover square is a copy of the first, forever: the diagonal is never a fraction of the side | true: √2 = 1; 2, 2, 2, …; the side over the leftover stays 1 + √2 at every step | `verify_fraction.py`; the classic picture proof that √2 is irrational |
| l1 | in 1761 Lambert proved π's game never ends | true: Lambert proved π irrational in 1761 (published 1768); an irrational number's continued fraction never ends | [MacTutor, a history of pi](https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_through_the_ages/); [Wikipedia, proof that π is irrational](https://en.wikipedia.org/wiki/Proof_that_%CF%80_is_irrational) |
| l2 | π's numbers have no known pattern: 7, 15, 1, 292, 1, 1, 1, 2 | true and kept modest: no pattern is known in π's simple continued fraction (the script does not claim one is impossible) | [Wikipedia, π (continued fractions)](https://en.wikipedia.org/wiki/Pi#Continued_fractions) |
| x2 | on a five-hour clock, 2 is the square root of −1, and π is half a turn | true: 2 × 2 = 4 = −1 on a clock of 5; π radians is half a turn (film 3) | arithmetic mod 5 |

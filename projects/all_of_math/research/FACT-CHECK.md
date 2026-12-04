# Fact check: the hub film's narration (4 Dec 2026)

Every factual claim in `script_source.py`, against sources searched on 4 Dec 2026. The numbers are also checked by
`verify_hub.py` (all pass).

| Line | Claim as spoken | Status | Source |
|---|---|---|---|
| g6, g7 | In a grid city the "circle" of radius 4 is a diamond: around 32 blocks, across 8, so pi = 4 | true (taxicab geometry) | `verify_hub.py` |
| g8 | The "staircase" proof that pi = 4 is a mistake | true: the staircase length does not converge to the circle's length | standard |
| n2, n3 | 22/7 right to 2 decimals, 333/106 to 4, 355/113 to 6 | true | `verify_hub.py` |
| n3 | 355/113 found by Zu Chongzhi in China about 1,500 years ago | true: Zu Chongzhi (429–500) called it milü | [MacTutor, Zu Chongzhi](https://mathshistory.st-andrews.ac.uk/Biographies/Zu_Chongzhi.html); [Wikipedia, Zu Chongzhi](https://wikipedia.com/wiki/Zu_Chongzhi) |
| n5 | In 1761 Lambert proved pi irrational | true: proved 1761, published 1768. The script says "proved in 1761" | [MacTutor, a history of pi](https://mathshistory.st-andrews.ac.uk/HistTopics/Pi_through_the_ages/); [Wikipedia, proof that pi is irrational](https://en.wikipedia.org/wiki/Proof_that_pi_is_irrational) |
| n7 | NASA steers spacecraft with 15 decimal places | true: JPL uses 3.141592653589793 for its highest-accuracy interplanetary navigation | [JPL, how many decimals of pi do we really need](https://www.jpl.nasa.gov/edu/news/how-many-decimals-of-pi-do-we-really-need/) |
| a3–a6 | Times 2 on five pads: 1, 2, 4, 3, 1; 2 × 2 = 4 = −1 | true (integers mod 5) | `verify_hub.py` |
| a7, a8 | times −1 is a half turn; a quarter turn is i; a half turn is pi radians | true | `verify_hub.py` (e^(i pi) = −1) |
| s3–s5 | rollers of constant width keep a plank level; one full turn rolls out the perimeter, pi × width | true: rolling without slipping rolls out the perimeter (the corners pivot without adding distance) | Barbier's theorem |
| s6 | Barbier (1860): every shape of constant width has perimeter pi × width | true | Barbier's theorem (1860) |
| s7 | Britain's 20p and 50p coins have constant width, so coin machines measure them like round ones | true: Reuleaux heptagons; machines identify coins by width | [Royal Mint, the science behind the 50p](https://www.royalmint.com/collect/decimalisation/the-science-behind-the-shape-of-the-50p/); [Wikipedia, Reuleaux polygon](https://en.wikipedia.org/wiki/Reuleaux_polygon) |
| c2 | 1 + 1/4 + 1/9 + … settles just under 1.65 | true: pi²/6 = 1.6449 | `verify_hub.py` |
| c3 | Mathematicians spent decades on it; Euler cracked it in 1734 | true: posed by Mengoli (1644, published 1650), solved by Euler in 1734, read to the Academy in 1735 | [Wikipedia, Basel problem](https://en.wikipedia.org/wiki/Basel_problem) |
| c4, c5 | the sine wave crosses zero at pi, 2pi, 3pi …; one over each crossing squared adds to exactly 1/6 | true for the positive crossings (the storyboard must show pi, 2pi, 3pi …, not 0) | `verify_hub.py` |
| p2 | 6 and 10 share 2; 9 and 15 share 3; 7 and 10 share nothing | true (the first draft's "8 and 12 share two" was changed: they also share 4) | `verify_hub.py` |
| p3–p7 | the share of pairs with no common factor settles near 61 %, which is 6/pi², the product of (1 − 1/p²) over primes | true (the limiting density; the "survival" argument is the standard heuristic, and the theorem holds) | `verify_hub.py` |
| w5 | six sixths of a turn make a full turn, 2 pi | true | `verify_hub.py` |

**Wording kept deliberately modest:**
- "none of them is about circles", not "not one circle anywhere" (the roller is built from arcs);
- "decades", not a number of years (sources give 1644 or 1650 for the posing);
- "about fifteen hundred years ago" (c. 480).

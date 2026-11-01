# Fact check: What Is Calculus, Really?

**Arithmetic.** `tools/verify_math.py` checks every spoken and displayed number (28 checks, all pass). It covers:
- 20 m/s × 3.6 = 72 km/h;
- the window averages 20.25, 20.025, 20.0025 and 20.00025;
- average = 20 + h/4;
- the strip sums 300/500, 360/440 and 396/404;
- the 400 m;
- the 2 km run (the wobble is zero-mean and only during the cruise);
- the area under t/2 equals t²/4;
- the 2.5 cm/s footnote.

**Model.** The model is a suburban train starting from rest at a steady 0.5 m/s². Suburban electric multiple units accelerate at roughly 0.5–1 m/s², so 0.5 is a modest, realistic value. The script never claims a specific train class.

## History and physical claims

| Claim (as spoken) | Status | Source |
|---|---|---|
| "Nearly two and a half thousand years ago … Zeno froze an arrow in flight" | Zeno of Elea flourished c. 490–430 BC (about 2,450–2,500 years ago). The arrow paradox: an arrow occupying a space equal to itself at every instant is at rest. | Aristotle, *Physics* VI.9, 239b; Stanford Encyclopedia of Philosophy, "Zeno's Paradoxes" |
| "For two thousand years, nobody could turn that into mathematics" | A framing claim. Aristotle replied philosophically; a mathematical treatment of instantaneous rate came with 17th-century calculus and was made rigorous with 19th-century limits. Reasonable as worded ("turn that into mathematics"). | SEP, "Zeno's Paradoxes", §3.3 |
| "Isaac Newton in England, and a few years later Gottfried Leibniz in Paris, found the same answer independently" | Newton: fluxions 1665–66. Leibniz: Paris, 1675 (the first ∫ appears in his manuscript of 29 October 1675). He published in 1684. Independent discovery is the accepted modern view. | MacTutor histories of Newton and Leibniz; Leibniz manuscript, 29 Oct 1675 |
| "… and spent years arguing about who found it first" | The priority dispute ran from about 1699 to after Leibniz's death in 1716. The Royal Society's *Commercium Epistolicum* came out in 1712. | MacTutor, "The Newton–Leibniz calculus controversy" |
| "Leibniz wrote it as a tall, stretched S, for sum" | ∫ is a long s, for *summa*. | Cajori, *A History of Mathematical Notations* |
| "A real speedometer … counts wheel turns over a short window … and divides" | Electronic speedometers derive speed from the pulse rate of a wheel or axle sensor, measured over a sampling window or as the time between pulses. Stated generally; no device-specific window is claimed. | General vehicle-electronics practice |
| "One reason a needle can trail a little behind a hard brake" | Hedged as "one reason … can". Averaging and filtering add lag. | As above |

**Captions.** Captions will be built from the owner's recorded words after forced alignment, not from this text.

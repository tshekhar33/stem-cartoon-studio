# Fact check: What Is Calculus, Really?

**Arithmetic.** `tools/verify_math.py` checks every spoken and displayed number (38 checks, all pass). It covers:
- 20 m/s × 3.6 = 72 km/h;
- the window averages 20.25, 20.025, 20.0025 and 20.00025;
- average = 20 + h/4;
- the strip sums 300/500, 360/440 and 396/404;
- the 400 m;
- the 2 km run. The film draws two zero-mean wobbles: one in the cruise, one across the whole run ("real speed wobbles all the way"). Both are whole sine periods, so they add no distance. The strip totals shown on screen (1,904, 1,970, 1,983, 1,999 and 2,000 m) are checked too;
- the area under t/2 equals t²/4;
- the 2.5 cm/s footnote;
- the close's window readings in km/h (72.9, 72.09, 72.009, 72.0009) and the 200 m over 10 s slope triangle.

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

**Captions.** `captions.srt` is built from the recorded narration's measured word times (`tools/captions_from_timing.py`). It has 122 cues of at most two 42-character lines.

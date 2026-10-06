# Fact check — 42 Folds to the Moon

`tools/verify_math.py` reproduces every spoken and displayed number: **44 checks, all pass**. Physical constants and history are checked against the sources below. The script was checked as written in `script_source.py`.

## Arithmetic (verified in code)

| Claim (as spoken) | Check |
|---|---|
| A sheet is a tenth of a millimetre; folds 1–3 give 2, 4, 8 layers | 0.1 mm × 2ⁿ (80 g/m² office paper is about 0.1 mm) |
| Fold 23 is taller than the tallest building | 0.1 mm × 2²³ = 838.9 m > Burj Khalifa 828 m (fold 22 = 419 m, still shorter) |
| Fold 27 is above the airliners | 13.42 km > typical cruise altitude of 10–12 km |
| Fold 32 passes the Space Station | 429.5 km > ISS orbit of about 400–420 km |
| Fold 42 reaches the Moon | 439,805 km ≥ mean Earth–Moon distance of 384,400 km. Fold 41 = 219,902 km falls short. |
| Sheet to Moon is twelve and a half ticks | log₁₀(3.844 × 10¹²) = 12.585 |
| Ten folds give 1,024; every ten folds adds three zeros | 2¹⁰ = 1024 ≈ 10³ |
| 12.5 × 10/3 is about forty-two | 41.67, against an exact 41.81, so 42 folds |
| Change of base: multiply by about 3.3 | 1/log₁₀2 = 3.3219 |
| log₂8 = 3, log₁₀1000 = 3, log₃81 = 4, log₅5 = 1, log 1 = 0, log₂(1/8) = −3 | exact |
| Logs of 10…10000 are 1…4; 5000 lies between 3 and 4; ten-digit numbers lie between 9 and 10; the whole-number part equals digits − 1 | exact / sampled |
| 3 folds then 2 more: 8 × 4 = 32 = 2⁵, so 3 + 2 | exact |
| Slide rule: 2 × 3 by adding lengths | log 2 + log 3 = log 6 |
| +1 magnitude: ×10 seismograph amplitude, about ×32 energy; two steps ×1000 | 10^1.5 = 31.6; 10³ |
| A trillion in power fits into 120 dB; every 10 dB is ×10 | 10·log₁₀(10¹²) = 120 |
| pH 2 against pH 7: ×100,000 hydrogen ions | 10⁵ |
| Compounding 100 %: yearly 2, twice 2.25, monthly 2.61, daily 2.71, continuous 2.718 | 2.6130, 2.7146, e = 2.71828 |
| ln 2 = 0.693; doubling time at r % is 69.3 / r | exact for continuous growth |
| Rule of 72 is almost exact near 8 %; 9 % doubles in about 8 years | annual compounding gives 9.006 y at 8 % and 8.043 y at 9 %; 72 beats 69.3 across 6–10 % |
| e^x: slope equals height | numeric derivative check |

## Physical facts and history

| Claim | Source |
|---|---|
| Real paper gives up after about a dozen folds | Record: 12 folds, Britney Gallivan, 27 January 2002, using a tissue strip about 1.2 km long ([Guinness World Records](https://guinnessworldrecords.com/world-records/494571-most-times-to-fold-a-piece-of-paper)) |
| Napier published in 1614 after some twenty years of work | *Mirifici Logarithmorum Canonis Descriptio*, 1614. Napier reckoned that his tables took twenty years ([History of logarithms](https://en.wikipedia.org/wiki/History_of_logarithms); [National Library of Scotland](https://digital.nls.uk/scotlandspages/timeline/1614.html)) |
| In 1622 William Oughtred put two log rulers side by side | Gunter's single log scale, 1620; Oughtred's sliding pair, 1622 ([Computing History](https://computinghistory.org.uk/det/5922/William%20Oughtred%20invents%20the%20slide%20rule); [Linda Hall Library](https://lindahall.org/william-oughtred)) |
| The slide rule flew on Apollo | Pickett N600-ES, Apollo 13 rule ([Smithsonian NASM](https://airandspace.si.edu/collection-objects/slide-rule-5-inch-pickett-n600-es-apollo-13/nasm_A19840160000)); Aldrin's rule went to the Moon |
| Each magnitude step: ×10 measured amplitude, about ×31.6 energy | [USGS](https://www.usgs.gov/programs/earthquake-hazards/earthquake-magnitude-energy-release-and-shaking-intensity) |
| Hearing threshold to the threshold of pain is about 10¹² in intensity | 0 dB = 10⁻¹² W/m² (reference intensity); pain at about 120–130 dB (standard acoustics) |
| Lemon juice is near pH 2; pure water is 7 | Lemon juice is about pH 2.0–2.6; neutral water is 7 at 25 °C (standard chemistry) |
| One candle more among a hundred is not noticed | Weber's law: the just-noticeable difference is a roughly constant ratio. A 1 % step is below typical brightness thresholds. |
| Each octave doubles the frequency | Definition of the octave |

## Wording hazards and how the film handles them

1. **Folding 42 times is impossible in reality.** The film says so at 0:30 ("Real paper gives up after about a dozen folds. The arithmetic never does.") so that the hook stays honest.
2. **"Tallest building"** is true today (Burj Khalifa). If a taller building opens, fold 23 still clears anything under 838 m. Re-check before publishing.
3. **"Passes the Space Station"**: the ISS altitude varies (roughly 370–460 km over its history). Fold 32 = 430 km clears its current orbit of about 415–420 km. The visual shows the station's orbit band, not a precise line.
4. **"Ten times the swing on a seismograph"**, not "ten times the shaking": the amplitude statement is about measured amplitude, as USGS words it.
5. **The rule of 72** is introduced as a banker's rounding and checked against exact annual compounding, rather than presented as a law.
6. **"A day of multiplying became a minute of adding"** is an illustrative contrast, not a measured figure. The visual shows the steps, not a stopwatch.

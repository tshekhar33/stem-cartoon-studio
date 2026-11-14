# Odds That Lie, Episode 6: "A ninety-nine percent accurate test says you're sick. You're probably not."

| | |
|---|---|
| Master | `../../../renders/odds_that_lie_ep6_v1_1080x1920_60fps.mp4` (64.4 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (870 characters, 63.3 s); 1.0 s end card. No timing edits needed |
| Presenter | Pip (`../stickman.py`) |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "a 99% accurate test: sick / you're probably not", a test strip showing POSITIVE, a "chance you're sick: 99%" gauge in coral; Pip worried, hand on chin.
- **About 1.9–3.4 s:** the gauge falls to 9% and turns teal.
- **About 3.2 s:** Pip shrugs and grins.

## Beats
| Time | Beat |
|---|---|
| 0–3.9 s | Hook: the gauge falls from 99% to 9% |
| 4.2–8.0 s | Recap: 50% + 50% is not 100% (the Venn diagram) |
| 8.4–12.9 s | A disease hits 1 in 1,000: line up 1,000 people (a grid of dots) |
| 13.2–18.4 s | 1 is sick and the test catches them (coral, ringed); 999 are healthy (teal) |
| 18.7–25.0 s | The test is wrong 1 time in 100: about 10 healthy people light up gold |
| 25.3–31.4 s | Count the positives: 11 step out into a row; only 1 is sick: 1/11 ≈ 9% (Pip jumps) |
| 31.7–37.6 s | Bayes' theorem: how rare it is (1 in 1,000) = how good the test is (99%) |
| 37.9–54.5 s | "your turn!": if it hit 1 in 100, more worrying or less? (a 10 × 10 grid) 3-2-1; more worrying: 10 really sick + 10 false alarms, about half |
| 54.9–64.4 s | The finale: a roulette wheel spins; the casino never cheats, so how does it always win? "PART 7 · TOMORROW" |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 64.350 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −14.9 LUFS, true peak −3.9 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof v4: PASS. Earlier failures: the gauge label, the first countdown number and the "10 sick / 10 false" labels reached the right band (moved and resized) |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheets of the proof and both masters reviewed. Fixed after the proof: the 1,000-person grid read as a barcode (now dots), the Bayes badges overlapped. The first master's "1/11 ≈ 9%" was too small (two-line headline squeeze): single-line, full-size, re-rendered |
| Captions | Burned in (99%, 1 person in 1,000, 999, 1 time in 100, about 10, 11, 9%, 1 person in 100); `captions.srt` |

Not checked: the ElevenLabs take has not been listened to by a human. A maths lesson, not medical advice (see `FACT-CHECK.md`).

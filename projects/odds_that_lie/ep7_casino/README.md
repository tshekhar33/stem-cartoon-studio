# Odds That Lie, Episode 7 (finale): "The casino never cheats. It still wins."

| | |
|---|---|
| Master | `../../../renders/odds_that_lie_ep7_v1_1080x1920_60fps.mp4` (63.1 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (842 characters). The take ran 60.0 s, so five pauses were lengthened in the edit (after the pockets, red, the house edge, the recap and the question) to 62.0 s, plus a 1.0 s end card; no new characters |
| Presenter | Pip (`../stickman.py`) |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "the casino never cheats. it still wins.", the wheel spinning, the ball racing round, chips on RED.
- **About 1.55 s:** the ball drops into the green zero; a "0" badge flashes.
- **About 1.9–2.3 s:** the chips slide off RED into HOUSE; Pip grins and shrugs.

## Beats
| Time | Beat |
|---|---|
| 0–2.2 s | Hook: green zero; the house takes the red bet |
| 2.5–5.9 s | Recap: a positive test, but only 9% sick |
| 6.2–12.6 s | 37 pockets: 18 red, 18 black, 1 green (each lights up as it is named) |
| 13.2–17.2 s | Red wins 18/37 ≈ 48.6%: just under half (bar with a 50% line) |
| 17.8–23.3 s | 1 spin: a noisy 100-spin walk ("who knows?"); millions of spins: the house line climbs straight, counter to 1,000,000 spins, +₹27,027 |
| 23.6–32.9 s | The house keeps about 1 rupee in every 37 (one coin of 37 goes to HOUSE); house edge 1/37 ≈ 2.7%; nobody has to cheat |
| 33.6–46.0 s | Seven lies, one truth: chance has rules; the seven episodes as numbered tiles (1 in 6, 1 in 64, 23 people, 1 in 221, 75%, 9%, 1 in 37); know the rules, the lies stop working (Pip cheers) |
| 46.9–53.7 s | "your turn!": which part fooled you most? Comment a number, 1–7 (no countdown: an opinion) |
| 55.3–63.1 s | Thanks for playing along; "FOLLOW · NEXT SERIES SOON"; share with the friend who says "I'm due a win!" (Pip jumps) |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 63.050 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −14.8 LUFS, true peak −3.6 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof v3: PASS. Earlier failures: the colour legend and the chart's text lines reached the right band (smaller, moved left) |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheets of the proof and the master reviewed. Fixed after the proof: the recap tiles went blank when their outlines were animated (separate outline overlays now), the "18/37" headline was too small, tile labels overflowed |
| Captions | Burned in (37 pockets, 18 red, 18 black, 1 green zero, 18 times in 37, ₹1 in every ₹37, 7 lies); `captions.srt` |

Not checked: the ElevenLabs take has not been listened to by a human.

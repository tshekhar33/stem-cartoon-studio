# Odds That Lie, Episode 1: "Roll two dice: seven comes up the most."

| | |
|---|---|
| Master | `../../../renders/odds_that_lie_ep1_v1_1080x1920_60fps.mp4` (65.7 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (838 characters, 64.8 s); 0.9 s end card. No timing edits needed |
| Presenter | Pip (`../stickman.py`): lip-synced to the voice, nods on stressed words, every gesture keyed to a word |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "roll two dice: 7 comes up most". Pip has just thrown two dice (arm in follow-through); a bar chart of simulated rolls starts racing up.
- **About 0.8–1.0 s:** the dice land and bounce: 3 and 4.
- **About 1.9 s:** 1,000 rolls; the 7 bar is tallest and turns coral; Pip turns to present it.

## Beats
| Time | Beat |
|---|---|
| 0–2.9 s | Hook: the throw; 1,000 simulated rolls; 7 wins |
| 3.2–8.9 s | Series intro: "Odds That Lie", the seven icons (dice, coin, birthday, cards, rain, test, roulette); Pip waves; "number 1: dice" |
| 9.3–18.7 s | Each die has 6 faces (Pip points at each die's column/row); 6 × 6 = 36 ways, every one equally likely |
| 19.0–25.6 s | Write each total; 2 has one way (1 and 1), 12 one way (6 and 6) |
| 25.9–33.5 s | "But 7?" (Pip thinks); 1+6, 2+5, 3+4 and back again light up as he points; "six ways!", a jump and confetti |
| 33.9–42.5 s | The 36 cells fly into columns by total: 7 tallest, 6/36 = 1/6; 2 or 12: 1/36 |
| 42.8–56.1 s | "your turn!" (Pip points at the viewer): 6 or 8? Columns tinted; 3-2-1 (arms crossed); neither: 5 ways each |
| 56.5–65.7 s | Pip flips a coin and catches it; HHHHHH vs HTTHTH: is six heads rarer? "PART 2 · TOMORROW" |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 65.683 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −14.9 LUFS, true peak −3.6 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof: PASS (Pip, the confetti and the held coin are decoration, hidden in that proof). v1 failed: the stacked "12" column sat in the right band (columns moved left) |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheets of the proofs and the master reviewed. Fixed after proof v1: chart labels ran together ("9101112"), the icons, grid and coins were too small for a phone, the 6 and 8 columns did not stand out, a star crowded the "?" marks |
| Captions | Burned in (7, 36, 6 × 6, 1 in 36...); `captions.srt`. The first master showed "a total of 2?" with a lower-case "a" after a full stop: the kit now keeps a sentence's capital, and the master was re-rendered |

`output/proof_540x960_30fps.mp4` predates that caption fix. Not checked: the ElevenLabs take has not been listened to by a human.

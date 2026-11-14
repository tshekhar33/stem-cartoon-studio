# Odds That Lie, Episode 4: "Two aces in a row? One in two hundred and twenty-one."

| | |
|---|---|
| Master | `../../../renders/odds_that_lie_ep4_v1_1080x1920_60fps.mp4` (66.3 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (945 characters, 65.4 s); 0.9 s end card. No timing edits needed |
| Presenter | Pip (`../stickman.py`); starts beside the deck, walks back to centre stage during the recap |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "2 aces in a row? 1 in 221". Pip's hand is on the deck; the first card is mid-flip in the air.
- **About 0.7 s:** the ace of spades lands face up; the second card flips off the deck.
- **About 1.4–2.3 s:** the ace of hearts lands; "1 in 221" appears under them.

## Beats
| Time | Beat |
|---|---|
| 0–3.0 s | Hook: two aces flip off the deck; 1 in 221 |
| 3.3–7.4 s | Recap: 23 people, a match is likely (Pip walks back to centre) |
| 7.7–15.2 s | The whole deck (4 suits × 13): 52 cards, 4 aces glow; first card: 4/52 |
| 15.5–21.2 s | Don't put it back: the ace leaves; 51 cards, only 3 aces; 4/52 → 3/51 (Pip shrugs) |
| 21.5–27.4 s | Conditional probability (Pip thinks): a two-step tree, 1st ace 4/52, 2nd ace 3/51 |
| 27.7–34.1 s | Multiply: 4/52 × 3/51 = 1/221 |
| 34.4–42.6 s | Put it back instead: 4/52 × 4/52 = 1/169; bars: kept out (1 in 221) is rarer |
| 43.0–57.3 s | "your turn!": 2 hearts in a row, no putting back? The heart row lights up; 3-2-1; 1 in 17 = 13/52 × 12/51 |
| 57.7–66.3 s | A weekend: SAT 50%, SUN 50% (rain): "100%?"; "PART 5 · TOMORROW" |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 66.333 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −14.8 LUFS, true peak −3.7 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof v3: PASS. Earlier failures: the hook's "1 in 221" scale-in and the hearts pulse touched the right band (fixed) |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheets of the proofs and both masters reviewed. The first master's headline fractions were too small on a phone (two-line headlines with tall fractions get shrunk by the height cap); they are now single-line and full-size, and the master was re-rendered |
| Captions | Burned in (52 cards, 4/52, 3/51, 1 in 221, 1 in 169, 13/52, 12/51, 1 in 17, 50%, 100%); `captions.srt` |

Not checked: the ElevenLabs take has not been listened to by a human.

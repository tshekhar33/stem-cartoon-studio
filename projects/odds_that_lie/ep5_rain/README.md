# Odds That Lie, Episode 5: "Fifty percent, plus fifty percent... is not a hundred."

| | |
|---|---|
| Master | `../../../renders/odds_that_lie_ep5_v1_1080x1920_60fps.mp4` (70.1 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (917 characters, 69.4 s); 0.7 s end card. No timing edits needed |
| Presenter | Pip (`../stickman.py`) |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "50% + 50% is not 100%", rain already falling on SAT 50% and SUN 50%; "50% + 50% =" under them.
- **About 2.1 s:** "100%" appears.
- **About 2.5 s:** it is struck out in coral; Pip shakes his head and grins.

## Beats
| Time | Beat |
|---|---|
| 0–3.1 s | Hook: rain on both days; "= 100%" struck out |
| 3.4–8.0 s | Recap: keep the card out, 4/52 → 3/51 |
| 8.3–16.7 s | Rain Saturday 50%, Sunday 50% (rain falls on each tile); "100%?" (Pip shrugs); "no way." (head shake, arms crossed) |
| 17.0–26.8 s | If the days are independent: four equally likely weekends, ¼ each (wet-wet, wet-dry, dry-wet, dry-dry), Pip pointing at each |
| 27.1–33.8 s | Only one stays dry (gold); some rain: 3 out of 4 = 75% |
| 34.2–41.2 s | The trick: 1 − P(never) = 1 − ½ × ½ = ¾ |
| 41.5–46.4 s | Adding only works when events can't overlap: a Venn diagram, "both days: 25%", 50% + 50% − 25% = 75% |
| 46.8–62.0 s | "your turn!": FRI, SAT, SUN at 50%: at least one rainy day? 3-2-1; 7/8 (Pip jumps), the 8 combinations with dry-dry-dry dimmed |
| 62.4–70.1 s | A 99% accurate test says POSITIVE: are you sick? "PART 6 · TOMORROW" |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 70.083 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −15.0 LUFS, true peak −3.7 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof v4: PASS. Earlier failures: the hook equation and the Venn sum line ran into the right band (now sized to a fixed width) |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheets of the proof and both masters reviewed. The first master's 7/8 and recap fractions were too small (two-line headline squeeze): single-line, full-size, re-rendered. Also fixed after the proof: small day tiles, "POSITIVE" overlapping the test strip |
| Captions | Burned in (50%, 100%, 3 out of 4, 75%, ½ × ½, 3 days, 7 in 8, 99%); `captions.srt` |

Not checked: the ElevenLabs take has not been listened to by a human. The rain is decoration (hidden in the text-only proof).

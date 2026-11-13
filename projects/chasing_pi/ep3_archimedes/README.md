# Chasing π, Episode 3: "One man trapped pi with no calculator."

| | |
|---|---|
| Master | `../../../renders/chasing_pi_ep3_v1_1080x1920_60fps.mp4` (61.9 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`, same settings; **one generation** (10 lines, 899 characters), cached |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "he trapped π with no calculator", with polygons inside and outside the circle and live bounds.
- **0–1.6 s:** the sides jump 12 → 24 → 48 → 96. At 96 the bounds read 3.1410 < π < 3.1427, with a reveal sound.

## Beats
| Time | Beat |
|---|---|
| 0–2.2 s | Hook: 6 → 96 sides, the bounds close on π |
| 2.4–6.2 s | Recap: a hexagon inside, π > 3 |
| 6.5–14.2 s | Archimedes adds an outside hexagon: inside shorter, outside longer |
| 14.5–19.1 s | "3 < π < 3.46" with a number line |
| 19.4–24.1 s | 12, 24, 48, 96 sides on the spoken numbers |
| 24.4–27.9 s | Both shapes hug the circle; the number line zooms in, and the gap shrinks |
| 28.2–37.2 s | 3 10/71 < π < 3 1/7 (3.1408 … 3.1429); "all by hand, over 2,000 years ago" |
| 37.7–51.1 s | "your turn!": the two shared decimals; 3-2-1; 3.14 boxed |
| 51.6–61.9 s | The edge, then the space inside (rings); a ring peels flat; "follow for part 4" |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 61.867 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −14.9 LUFS, true peak −2.5 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof: PASS. A 1.05× pulse on the full-width decimals line was made colour-only |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheet of the master reviewed |
| Captions | Burned in; `captions.srt`. The caption fix made here (long numbers like "three point one four zero eight" now match before the generic 3.14 rule) is in `fbkit.py` |

Not checked: the ElevenLabs take has not been listened to by a human.

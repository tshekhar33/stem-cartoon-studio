# Chasing π, Episode 6: "A ball fills exactly two thirds of its can."

| | |
|---|---|
| Master | `../../../renders/chasing_pi_ep6_v1_1080x1920_60fps.mp4` (61.5 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (797 characters). The take ran 58.0 s, so six pauses were lengthened in the edit (after the recap, "1, 2, 3", the pour, the label, "twice" and "400 ml") to 60.5 s, plus a 1.0 s end card; no new characters |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "a ball fills exactly ⅔ of its can", with the ball's worth of water already rising in the can.
- **About 1.8 s:** the water stops at ⅔.
- **About 2.2 s:** a dashed ⅔ mark snaps on, with a reveal sound.

## Beats
| Time | Beat |
|---|---|
| 0–3.2 s | Hook: the water stops at ⅔ |
| 3.4–7.2 s | Recap: the cone, three pours fill the can |
| 7.8–11.8 s | A ball fits snugly in the same can: same width, same height |
| 12.0–18.1 s | Cone, ball, can: volumes 1, 2, 3, so ball = ⅔ can |
| 18.9–23.2 s | Pour the ball's worth of water in: it stops at exactly ⅔ |
| 24.0–30.6 s | The skin: peel off the can's label (2πr × 2r = 4πr²), the same area as the ball's skin |
| 31.5–37.4 s | Add the lid and base: 4πr² ÷ 6πr² = ⅔; "⅔ the space, ⅔ the skin" |
| 38.4–50.7 s | "your turn!": a 600 ml can; 3-2-1; the ball holds 400 ml |
| 51.4–61.5 s | Cliffhanger: he asked for it on his tomb; did anyone ever find it? "the finale: part 7" |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 61.533 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −14.7 LUFS, true peak −3.6 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof v2: PASS. v1 failed: two-line headlines with tall ⅔ fractions reached the top band, and the "2r" label sat in the left band. Fixed in the kit (`fit()` caps headline height) and by moving the label rectangle right |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheet of the master reviewed |
| Captions | Burned in (⅔, 1, 2, 3, 600 ml, 400 ml, part 7); `captions.srt` |

`output/proof_540x960_30fps.mp4` is proof v2, rendered before those two safe-zone fixes; the master includes them.

Not checked: the ElevenLabs take has not been listened to by a human.

# Odds That Lie, Episode 2: "Six heads in a row? Just as likely as this."

| | |
|---|---|
| Master | `../../../renders/odds_that_lie_ep2_v1_1080x1920_60fps.mp4` (62.6 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (834 characters, 61.6 s); 1.0 s end card. No timing edits needed |
| Presenter | Pip (`../stickman.py`) |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "6 heads in a row? just as likely as this", twelve coins already in the air, spinning.
- **About 0.3–1.9 s:** they land: HHHHHH on top, HTTHTH below; Pip looks surprised and points.
- **About 2.2 s:** "1 in 64" under each row.

## Beats
| Time | Beat |
|---|---|
| 0–3.4 s | Hook: two rows of coins land; 1 in 64 each |
| 3.7–6.9 s | Recap: two dice, 7 comes up most (the 1-2-3-4-5-6-5-4-3-2-1 chart) |
| 7.3–16.7 s | Pip flips a coin; each flip has 2 outcomes; the tree doubles six times: 2⁶ = 64 sequences |
| 17.0–23.2 s | Every one is 1 in 64: the all-heads path (gold) and HTTHTH (coral) end on equally thin leaves |
| 23.5–34.7 s | Why all heads feels rarer: one special pattern; the 64 leaves regroup by number of heads (1, 6, 15, 20, 15, 6, 1); exactly 3 heads: 20 |
| 35.1–43.0 s | The trap: five heads; is tails "due"? Pip shakes his head: "no!"; the coin has no memory (an empty thought bubble); next flip still 50–50 |
| 43.3–53.6 s | "your turn!": 3 heads in a row? 3-2-1; 1 in 8 = ½ × ½ × ½ |
| 54.0–62.6 s | 23 people in a room; two light up with cakes; "PART 3 · TOMORROW" |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 62.600 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −14.7 LUFS, true peak −3.8 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof v2: PASS. v1 failed: the "64" pulse scaled the whole leaf row into the right band (each leaf now pulses in place) |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheets of the proof and the master reviewed |
| Captions | Burned in (6 heads, 2 × 2 × 2, 64, 1 in 64, 20, 50–50, ½, 1 in 8, 23 people); `captions.srt` |

`output/proof_540x960_30fps.mp4` predates the leaf-pulse fix. Not checked: the ElevenLabs take has not been listened to by a human.

# Odds That Lie, Episode 3: "Just twenty-three people. Two probably share a birthday."

| | |
|---|---|
| Master | `../../../renders/odds_that_lie_ep3_v1_1080x1920_60fps.mp4` (62.6 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (872 characters, 61.5 s); 1.0 s end card. No timing edits needed |
| Presenter | Pip (`../stickman.py`); he walks over to a deck at the end |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "just 23 people: 2 probably share a birthday", eight party-hat people already standing, more popping in; a "match" meter under them.
- **About 1.9 s:** 23 people; the meter crosses 50% and turns coral (50.7%).
- **About 2.0–2.4 s:** two of them light up with cakes, joined by an arc; Pip points.

## Beats
| Time | Beat |
|---|---|
| 0–3.1 s | Hook: the live meter crosses 50% at 23 people |
| 3.4–5.5 s | Recap: the coin has no memory |
| 5.8–12.2 s | A year: 365 days; "you'd need ~180 people?" (half the calendar fills); "you don't." (Pip shakes his head) |
| 12.5–15.9 s | Flip the question: the chance nobody matches |
| 16.2–26.4 s | Person 2 must miss 1 taken day (364/365), person 3 misses 2, person 4 misses 3... (days taken on the calendar) |
| 26.7–34.1 s | Multiply: the "no match" meter falls from 100% to 49.3% at 23 people; below ½; a match is more likely than not: 50.7% (Pip jumps) |
| 34.4–40.8 s | Why so fast: 23 people in a ring, all 253 pairs drawn; every pair is a chance to match |
| 41.2–54.1 s | "your turn!": a class of 40, likely or unlikely? 3-2-1; very likely: about 89% |
| 54.5–62.6 s | Pip walks to a deck and draws two cards (A♠, 7♥); 52 cards → 51 left; "PART 4 · TOMORROW" |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 62.550 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −14.8 LUFS, true peak −3.8 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof v6: PASS. Earlier versions failed on the "× ⋯" after the fractions, the countdown's scale-in and the "52 cards → 51 left" label, all at the right edge (moved in, fractions smaller) |
| Static holds / drift | none ≥ 2.5 s / 0 (proof v1 had one late cue at "the second person": merged into the first play) |
| Layer 3 | 1 fps contact sheets of the proofs and the master reviewed. Fixed after proof v1: the meter's two labels overlapped (now one line), the shrunken calendar crowded the fractions |
| Captions | Burned in (23 people, 365 days, ~180, 364 out of 365, ½, 253 pairs, 40, 89%); `captions.srt` |

Not checked: the ElevenLabs take has not been listened to by a human.

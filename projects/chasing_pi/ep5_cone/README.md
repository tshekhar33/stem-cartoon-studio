# Chasing π, Episode 5: "This cone fills its can exactly three times."

| | |
|---|---|
| Master | `../../../renders/chasing_pi_ep5_v1_1080x1920_60fps.mp4` (67.1 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (850 characters). The take ran 66.4 s, comfortably over the 60 s minimum, so no pauses were changed; 0.7 s end card |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "this cone fills its can exactly 3 times", with the first pour already rising in the can.
- **About 0.3 s, 0.8 s, 1.5 s:** big counters 1, 2, 3 as the water climbs in thirds.
- **About 2.2 s:** the can reads "full".

## Beats
| Time | Beat |
|---|---|
| 0–2.6 s | Hook: three pours fill the can |
| 2.8–6.9 s | Recap: the area of a circle is πr² |
| 7.3–12.6 s | A can and a cone: same circle on the bottom, same height |
| 12.9–19.5 s | Fill the cone, pour it in: one, two, three; exactly full |
| 19.8–24.3 s | So cone = ⅓ can, whatever the size |
| 24.6–32.4 s | Why: slice both into thin coins; the can's are all full size, the cone's shrink to a point |
| 32.7–37.9 s | Their areas shrink faster (bars); on average ⅓ of full size |
| 38.2–42.8 s | can = πr² × h; cone = ⅓ πr²h |
| 43.3–57.0 s | "your turn!": a 300 ml can; 3-2-1; the cone holds 100 ml |
| 57.5–67.1 s | Cliffhanger: a ball in that can, so beautiful he wanted it on his grave; "follow for part 6" |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 67.067 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −14.9 LUFS, true peak −3.2 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof: PASS. The pour pose was turned about the rim so the cone clears the headline; the "on average" headline was shrunk so it clears the top band |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheet of the master reviewed |
| Captions | Burned in (πr², ⅓, 300 ml, 100 ml, part 6); `captions.srt` |

Not checked: the ElevenLabs take has not been listened to by a human.

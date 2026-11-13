# Chasing π, Episode 7 (finale): "This shape was carved on Archimedes' tomb."

| | |
|---|---|
| Master | `../../../renders/chasing_pi_ep7_v1_1080x1920_60fps.mp4` (61.5 s; 1080×1920, 60 fps) |
| Voice | ElevenLabs `FSZ4QLofSALZxepAyq63`; **one generation** (870 characters). The take ran 57.1 s, so eight pauses were lengthened in the edit (after the recap, the death, the tomb, "lost", the discovery, the recap list, the digits and the question) to 60.5 s, plus a 1.0 s end card; no new characters |
| Status | Built and checked. **Not posted.** `PACKAGING.md`, `FACT-CHECK.md`, QA in `output/qa.json` |

## First 3 seconds
- **Frame 0:** "this shape was carved on Archimedes' tomb", with the column and the sphere-in-cylinder already being drawn, stone dust flying.
- **About 1.25 s:** the carving is complete.
- **About 1.3–1.9 s:** the sphere turns gold with a flash and a reveal sound.

## Beats
| Time | Beat |
|---|---|
| 0–2.3 s | Hook: the tomb's sphere-in-cylinder is carved and glows |
| 2.6–5.8 s | Recap: water fills the carved can to ⅔ |
| 6.4–12.9 s | 212 BC: Roman arrows, a flag on Syracuse; a Roman soldier killed Archimedes (his diagram in the sand is scuffed out) |
| 13.6–18.3 s | His tomb, as he asked: the column, then a sphere inside a cylinder |
| 18.9–24.8 s | Brambles grow over it; a year counter runs down from 212 BC; "even Syracuse forgot where it was" |
| 25.6–35.0 s | 75 BC: Cicero searches with a magnifier, near a city gate; the brambles part: the column, with the sphere and cylinder on top |
| 36.0–41.7 s | Recap tiles: C = πd, A = πr², ⅓πr²h, 4/3 πr³ (tagged Part 1–3, 4, 5, 6) |
| 42.3–46.4 s | π; 3.14…; 102 decimals fade away down the screen |
| 47.4–53.0 s | "your turn!": which part surprised you most? Six numbered chips; "comment a number: 1–6" (no countdown: an opinion, not a quiz) |
| 54.2–61.5 s | Thanks for chasing π; "FOLLOW · NEXT SERIES SOON" card; share it with someone who hated maths. No "next part" card: the series ends |

## QA (final master; `output/qa.json`)
| Check | Result |
|---|---|
| Duration | 61.483 s (≥ 61 s gate) |
| Decode | 0 errors |
| Loudness | −14.8 LUFS, true peak −3.8 dBFS |
| Borders | PASS on all four edges |
| Safe zone (text) | Text-only proof v2: PASS. v1 failed: the parted brambles stayed visible out to both side edges (now they fade as they part), and the end card was too wide (now capped at 6.2 units) |
| Static holds / drift | none ≥ 2.5 s / 0 |
| Layer 3 | 1 fps contact sheets of proof v1 and the master reviewed. Proof v1 showed the sand diagram turning into grey discs as it faded (outlines only now) |
| Captions | Burned in (212 BC, ⅔, 100 years, 75 BC, π, 3.14…); `captions.srt` |
| Digits | The 102 decimals of π are computed with Machin's formula and match a published expansion |

Not checked: the ElevenLabs take has not been listened to by a human.
